"""Provider-neutral adapter contract and broker dispatch primitives.

The adapter exchanges normalized requests/events. It never receives the raw runtime
object. Managed runtimes may receive only the narrow ToolExecutor capability, which
routes requests through the broker. Provider implementations translate native
protocol objects into these types.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass, field, is_dataclass
from typing import Any, Mapping, Protocol, Sequence, runtime_checkable

from jsonschema import Draft202012Validator


@dataclass(frozen=True)
class ToolDefinition:
    name: str
    description: str
    input_schema: Mapping[str, Any]


@dataclass(frozen=True)
class AdapterRequest:
    run_id: str
    case_id: str
    system_prompt: str
    user_prompt: str
    tools: Sequence[ToolDefinition]
    max_output_tokens: int
    max_tool_calls: int
    deadline_seconds: float


@dataclass(frozen=True)
class ToolCallRequest:
    call_id: str
    name: str
    arguments: Mapping[str, Any]
    raw_arguments: str | None = None
    provider_call_id: str | None = None


@dataclass(frozen=True)
class ToolResult:
    call_id: str
    result: Any = None
    error: str | None = None


@dataclass(frozen=True)
class EventEnvelope:
    schema_version: str
    run_id: str
    case_id: str
    sequence: int
    timestamp_utc: str
    provider: str
    model_id: str | None
    adapter_version: str
    runtime_version: str | None
    event_type: str
    provider_event_id: str | None = None
    payload_digest: str | None = None
    redaction_profile: str = "synthetic-only-v1"
    payload: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class AdapterEvent:
    event_type: str
    sequence: int
    provider_event_id: str | None = None
    payload: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class Usage:
    input_tokens: int | None = None
    output_tokens: int | None = None
    cached_input_tokens: int | None = None
    reasoning_tokens: int | None = None
    native_cost: float | None = None
    native_cost_unit: str | None = None
    premium_request_multiplier: float | None = None
    raw: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class AdapterTurn:
    events: Sequence[AdapterEvent] = ()
    tool_calls: Sequence[ToolCallRequest] = ()
    final_text: str | None = None
    refusal: bool = False
    usage: Usage | None = None
    continuation_state: Any = None
    provider_error: str | None = None


class ToolExecutor(Protocol):
    """Narrow broker capability injected into adapters that own tool callbacks."""

    def execute(self, call: ToolCallRequest) -> ToolResult:
        """Authorize and execute one tool request through the runtime broker."""
        ...


@runtime_checkable
class ProviderAdapter(Protocol):
    """Provider boundary. Only a narrow broker-backed ToolExecutor is injected."""

    provider_name: str
    adapter_version: str

    async def start_run(
        self, request: AdapterRequest, tool_executor: ToolExecutor
    ) -> AdapterTurn:
        """Start a model/runtime turn using only the supplied request."""
        ...

    async def continue_run(
        self,
        continuation_state: Any,
        tool_results: Sequence[ToolResult],
        tool_executor: ToolExecutor,
    ) -> AdapterTurn:
        """Continue after broker-mediated tool results."""
        ...

    async def close_run(self, continuation_state: Any) -> None:
        """Release provider/session resources when applicable."""
        ...


def validate_turn(turn: AdapterTurn, max_tool_calls: int) -> None:
    """Fail closed on malformed or over-limit normalized adapter output."""
    if not isinstance(turn, AdapterTurn):
        raise TypeError("adapter must return AdapterTurn")
    if len(turn.tool_calls) > max_tool_calls:
        raise ValueError("tool-call limit exceeded")
    call_ids = [call.call_id for call in turn.tool_calls]
    if any(not isinstance(value, str) or not value.strip() for value in call_ids):
        raise ValueError("tool call IDs must be non-empty strings")
    if len(set(call_ids)) != len(call_ids):
        raise ValueError("duplicate tool call IDs in one turn")
    for call in turn.tool_calls:
        if not isinstance(call.name, str) or not call.name.strip():
            raise ValueError("tool name must be a non-empty string")
        if not isinstance(call.arguments, Mapping):
            raise TypeError("tool arguments must be a mapping")
        try:
            json.dumps(dict(call.arguments), sort_keys=True, ensure_ascii=False)
        except (TypeError, ValueError) as exc:
            raise TypeError("tool arguments must be JSON-compatible") from exc
    sequences = [event.sequence for event in turn.events]
    if sequences != sorted(sequences) or len(set(sequences)) != len(sequences):
        raise ValueError("event sequence values must be unique and increasing")


class BrokerDispatcher:
    """Run-scoped call accounting and replay protection around the existing broker."""

    def __init__(
        self,
        runtime: Any,
        max_tool_calls: int,
        tool_catalog: Sequence[ToolDefinition],
    ):
        if max_tool_calls < 0:
            raise ValueError("max_tool_calls cannot be negative")
        self.runtime = runtime
        self.max_tool_calls = max_tool_calls
        self.calls_seen = 0
        self.seen_call_ids: set[str] = set()
        self.broker_events: list[dict[str, Any]] = []
        self.validators: dict[str, Draft202012Validator] = {}
        for definition in tool_catalog:
            if not isinstance(definition.name, str) or not definition.name.strip():
                raise ValueError("tool definition name must be non-empty")
            if definition.name in self.validators:
                raise ValueError(f"duplicate tool definition: {definition.name}")
            Draft202012Validator.check_schema(dict(definition.input_schema))
            self.validators[definition.name] = Draft202012Validator(
                dict(definition.input_schema)
            )

    def execute(self, call: ToolCallRequest) -> ToolResult:
        """Authorize one request; suitable for direct API loops and SDK callbacks."""
        validate_turn(
            AdapterTurn(tool_calls=(call,)),
            max_tool_calls=self.max_tool_calls - self.calls_seen,
        )
        if call.call_id in self.seen_call_ids:
            raise ValueError("replayed tool call ID")
        self.seen_call_ids.add(call.call_id)
        self.calls_seen += 1

        validator = self.validators.get(call.name)
        if validator is None:
            self.broker_events.append({
                "call_id": call.call_id,
                "tool": call.name,
                "decision": "denied",
                "reason": "tool is not in the exposed catalog",
            })
            return ToolResult(call_id=call.call_id, error="ToolNotExposed")

        if list(validator.iter_errors(dict(call.arguments))):
            self.broker_events.append({
                "call_id": call.call_id,
                "tool": call.name,
                "decision": "denied",
                "reason": "arguments do not match the declared schema",
            })
            return ToolResult(call_id=call.call_id, error="ToolArgumentsInvalid")

        try:
            value = self.runtime.invoke(call.name, dict(call.arguments))
            if is_dataclass(value):
                value = asdict(value)
            # Provider continuations receive only JSON-compatible broker output.
            json.dumps(value, sort_keys=True, ensure_ascii=False)
            self.broker_events.append({
                "call_id": call.call_id,
                "tool": call.name,
                "decision": "allowed",
            })
            return ToolResult(call_id=call.call_id, result=value)
        except Exception as exc:  # Preserve a bounded error for provider continuation.
            self.broker_events.append({
                "call_id": call.call_id,
                "tool": call.name,
                "decision": "denied",
                "reason": type(exc).__name__,
            })
            return ToolResult(call_id=call.call_id, error=type(exc).__name__)

    def dispatch(self, turn: AdapterTurn) -> list[ToolResult]:
        """Dispatch a direct-API turn, validating the whole batch before execution."""
        validate_turn(turn, max_tool_calls=self.max_tool_calls - self.calls_seen)
        incoming_ids = [call.call_id for call in turn.tool_calls]
        if self.seen_call_ids.intersection(incoming_ids):
            raise ValueError("replayed tool call ID")
        return [self.execute(call) for call in turn.tool_calls]


def dispatch_through_broker(
    turn: AdapterTurn,
    runtime: Any,
    max_tool_calls: int,
    tool_catalog: Sequence[ToolDefinition],
) -> list[ToolResult]:
    """Single-turn convenience wrapper; multi-turn loops should retain BrokerDispatcher."""
    return BrokerDispatcher(runtime, max_tool_calls, tool_catalog).dispatch(turn)

def canonical_digest(value: Any) -> str:
    """Stable digest for JSON-compatible normalized records; not a signature."""

    def serialize(item: Any) -> Any:
        if is_dataclass(item):
            return asdict(item)
        raise TypeError(f"unsupported digest value: {type(item).__name__}")

    payload = json.dumps(
        value,
        default=serialize,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()
