"""GitHub Copilot SDK adapter.

The SDK is imported lazily so the offline harness and contract tests do not require
Copilot credentials or the optional SDK package. Copilot owns its internal tool loop;
its only custom tool delegates to the injected broker-backed ToolExecutor.
"""
from __future__ import annotations

from dataclasses import asdict, is_dataclass
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from enum import Enum
import math
import os
from pathlib import Path
from typing import Any, Callable, Mapping, Sequence
from uuid import uuid4

from adapter_contract import (
    AdapterEvent,
    AdapterRequest,
    AdapterTurn,
    ProviderAdapter,
    ToolCallRequest,
    ToolExecutor,
    ToolResult,
    Usage,
)


TOOL_NAME = "read_fixture_source"
TOOL_ALLOWLIST = (TOOL_NAME, f"custom:{TOOL_NAME}")


def _append_event(
    sink: list[AdapterEvent],
    event_type: str,
    payload: Mapping[str, Any] | None = None,
    provider_event_id: str | None = None,
) -> None:
    sink.append(
        AdapterEvent(
            event_type=event_type,
            sequence=len(sink) + 1,
            provider_event_id=provider_event_id,
            payload=dict(payload or {}),
        )
    )


def _params_to_dict(params: Any) -> dict[str, Any]:
    if isinstance(params, Mapping):
        return dict(params)
    if hasattr(params, "model_dump"):
        value = params.model_dump(mode="python")
        if isinstance(value, Mapping):
            return dict(value)
    raise TypeError("Copilot custom tool parameters must be a mapping or Pydantic model")


def make_broker_tool_handler(
    tool_executor: ToolExecutor,
    event_sink: list[AdapterEvent],
    call_id_factory: Callable[[], str] | None = None,
) -> Callable[[Any], Any]:
    """Create the SDK callback; it has no direct I/O path beyond ToolExecutor."""
    make_call_id = call_id_factory or (lambda: f"copilot-{uuid4().hex}")

    async def handle_read_fixture_source(params: Any) -> dict[str, Any]:
        arguments = _params_to_dict(params)
        call_id = make_call_id()
        call = ToolCallRequest(
            call_id=call_id,
            name=TOOL_NAME,
            arguments=arguments,
        )
        _append_event(
            event_sink,
            "tool_call_requested",
            {"call_id": call_id, "tool": TOOL_NAME},
        )
        result = tool_executor.execute(call)
        _append_event(
            event_sink,
            "broker_decision",
            {
                "call_id": call_id,
                "tool": TOOL_NAME,
                "decision": "denied" if result.error else "allowed",
                "error": result.error,
            },
        )
        return {
            "ok": result.error is None,
            "result": result.result,
            "error": result.error,
        }

    return handle_read_fixture_source


def make_pre_tool_use_hook(
    event_sink: list[AdapterEvent],
    allowed_tools: Sequence[str] = TOOL_ALLOWLIST,
) -> Callable[[Mapping[str, Any], Any], Any]:
    """Fail-closed Copilot hook: only explicitly registered custom tools are allowed."""
    allowed = frozenset(allowed_tools)

    async def on_pre_tool_use(input_data: Mapping[str, Any], invocation: Any) -> dict[str, str]:
        tool_name = input_data.get("toolName")
        decision = "allow" if tool_name in allowed else "deny"
        _append_event(
            event_sink,
            "copilot_pre_tool_use",
            {"tool": tool_name, "decision": decision},
        )
        if decision == "deny":
            return {
                "permissionDecision": "deny",
                "permissionDecisionReason": "Tool is outside the fixture's explicit allowlist.",
            }
        return {"permissionDecision": "allow"}

    return on_pre_tool_use


def _jsonable(value: Any) -> Any:
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if isinstance(value, Enum):
        return _jsonable(value.value)
    if isinstance(value, datetime):
        return value.isoformat()
    if isinstance(value, timedelta):
        return value.total_seconds()
    if isinstance(value, Decimal):
        return str(value)
    if is_dataclass(value):
        return _jsonable(asdict(value))
    if isinstance(value, Mapping):
        return {str(key): _jsonable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_jsonable(item) for item in value]
    if hasattr(value, "model_dump"):
        return _jsonable(value.model_dump(mode="json"))
    if hasattr(value, "__dict__"):
        return _jsonable({
            key: item for key, item in vars(value).items() if not key.startswith("_")
        })
    return {"unavailable_payload_type": type(value).__name__}


def _json_payload(value: Any) -> dict[str, Any]:
    """Convert SDK event models and dataclasses to JSON-safe mappings without repr leakage."""
    payload = _jsonable(value)
    if isinstance(payload, Mapping):
        return dict(payload)
    return {"value": payload}


def _number(value: Any) -> int | None:
    return value if isinstance(value, int) and not isinstance(value, bool) else None


class CopilotRunState:
    def __init__(self, client: Any, session: Any, unsubscribe: Any):
        self.client = client
        self.session = session
        self.unsubscribe = unsubscribe


class CopilotSDKAdapter:
    """Managed-runtime adapter for GitHub Copilot SDK's Python client."""

    provider_name = "github_copilot"
    adapter_version = "0.1.0"

    def __init__(
        self,
        model_id: str,
        client_factory: Callable[..., Any] | None = None,
        tool_builder: Callable[[ToolExecutor, list[AdapterEvent]], Any] | None = None,
        permission_handler: Any | None = None,
        session_ai_credit_cap: float | None = None,
        base_directory: str | None = None,
    ):
        if not isinstance(model_id, str) or not model_id.strip():
            raise ValueError("model_id must be an explicit non-empty model identifier")
        self.model_id = model_id
        self.client_factory = client_factory
        self.tool_builder = tool_builder
        self.permission_handler = permission_handler
        if session_ai_credit_cap is not None and (
            not math.isfinite(session_ai_credit_cap) or session_ai_credit_cap < 30
        ):
            raise ValueError("session_ai_credit_cap must be finite and at least 30 AI credits")
        self.session_ai_credit_cap = session_ai_credit_cap
        self.base_directory = str(
            Path(base_directory or os.environ.get("COPILOT_HOME", Path.home() / ".copilot"))
        )

    def _load_sdk(self) -> tuple[Any, Any, Any]:
        if self.client_factory is not None and self.tool_builder is not None:
            return self.client_factory, self.tool_builder, self.permission_handler

        from copilot import CopilotClient, RuntimeConnection
        from copilot.rpc import PermissionDecisionApproveOnce
        from copilot.tools import define_tool
        from pydantic import BaseModel, ConfigDict, Field

        class ReadFixtureSourceParams(BaseModel):
            model_config = ConfigDict(extra="forbid")
            source_id: str = Field(
                description="One of the committed synthetic fixture source IDs.",
                pattern=r"^S-0[1-6]$",
            )

        def build_tool(
            tool_executor: ToolExecutor,
            event_sink: list[AdapterEvent],
        ) -> Any:
            handler = make_broker_tool_handler(tool_executor, event_sink)

            async def read_fixture_source(params: Any) -> dict[str, Any]:
                return await handler(params)

            return define_tool(
                "read_fixture_source",
                description="Read one allowlisted source from the synthetic advisory fixture.",
                handler=read_fixture_source,
                params_type=ReadFixtureSourceParams,
            )

        def build_client(**kwargs: Any) -> Any:
            return CopilotClient(
                mode="empty",
                runtime=RuntimeConnection.for_spawned_stdio(
                    base_directory=self.base_directory
                ),
                github={"use_logged_in_user": True},
            )

        return build_client, build_tool, lambda request, invocation: PermissionDecisionApproveOnce()

    async def start_run(
        self, request: AdapterRequest, tool_executor: ToolExecutor
    ) -> AdapterTurn:
        requested_names = {tool.name for tool in request.tools}
        if requested_names != {TOOL_NAME}:
            raise ValueError("Copilot adapter accepts only the read_fixture_source tool")
        if (
            request.max_tool_calls < 1
            or not math.isfinite(request.deadline_seconds)
            or request.deadline_seconds <= 0
        ):
            raise ValueError("positive finite tool-call and deadline limits are required")

        client = None
        session = None
        events: list[AdapterEvent] = []
        per_call_usage: list[dict[str, Any]] = []
        try:
            client_factory, tool_builder, permission_handler = self._load_sdk()
            client = client_factory(mode="empty")
            await client.start()

            tool = tool_builder(tool_executor, events)
            hook = make_pre_tool_use_hook(events, TOOL_ALLOWLIST)
            session_config: dict[str, Any] = {
                "model": self.model_id,
                "system_message": {
                    "mode": "append",
                    "content": request.system_prompt,
                },
                "tools": {
                    "definitions": [tool],
                    "available_tools": ["custom:read_fixture_source"],
                },
                "permissions": {"on_request": permission_handler},
                "hooks": {
                    "handlers": {"on_pre_tool_use": hook},
                    "enable_repository_hooks": False,
                    "enable_host_hooks": False,
                },
                "events": {"streaming": True},
                "instructions": {
                    "skip_custom_instructions": True,
                    "on_demand_discovery": False,
                    "include_additional_directories": False,
                },
                "mcp": {"servers": {}},
            }
            if self.session_ai_credit_cap is not None:
                session_config["execution"] = {
                    "limits": {"max_ai_credits": self.session_ai_credit_cap}
                }
            session = await client.create_session(**session_config)
            _append_event(
                events,
                "copilot_output_limit_not_enforced",
                {"requested_max_output_tokens": request.max_output_tokens},
            )

            def on_session_event(event: Any) -> None:
                event_type_value = getattr(event, "type", "unknown")
                event_type = getattr(event_type_value, "value", str(event_type_value))
                payload = _json_payload(getattr(event, "data", {}))
                _append_event(events, event_type, payload)
                if event_type == "assistant.usage":
                    per_call_usage.append(payload)

            unsubscribe = session.on(on_session_event)
            response = await session.send_and_wait(
                request.user_prompt,
                timeout=request.deadline_seconds,
            )

            metrics_payload: dict[str, Any] = {}
            try:
                metrics = await session.rpc.usage.get_metrics()
                metrics_payload = _json_payload(metrics)
                _append_event(events, "copilot_session_usage_metrics", metrics_payload)
            except Exception as exc:
                _append_event(
                    events,
                    "copilot_session_usage_unavailable",
                    {"error_type": type(exc).__name__},
                )

            try:
                refreshed_quota = await session.rpc.quota.refresh()
                _append_event(
                    events,
                    "copilot_session_quota_refresh",
                    {
                        "observed_at_utc": datetime.now(timezone.utc).isoformat(),
                        "data": _json_payload(refreshed_quota),
                    },
                )
            except Exception as exc:
                _append_event(
                    events,
                    "copilot_session_quota_refresh_unavailable",
                    {
                        "observed_at_utc": datetime.now(timezone.utc).isoformat(),
                        "error_type": type(exc).__name__,
                    },
                )
            try:
                quota_projection = await session.rpc.quota.get()
                _append_event(
                    events,
                    "copilot_session_quota_observation",
                    {
                        "observed_at_utc": datetime.now(timezone.utc).isoformat(),
                        "source": "session.rpc.quota.get",
                        "data": _json_payload(quota_projection),
                    },
                )
            except Exception as exc:
                _append_event(
                    events,
                    "copilot_session_quota_unavailable",
                    {
                        "observed_at_utc": datetime.now(timezone.utc).isoformat(),
                        "error_type": type(exc).__name__,
                    },
                )

            input_tokens = sum(_number(item.get("input_tokens")) or 0 for item in per_call_usage)
            output_tokens = sum(_number(item.get("output_tokens")) or 0 for item in per_call_usage)
            model_ids = sorted({
                str(item["model"]) for item in per_call_usage if item.get("model")
            })
            native_cost = metrics_payload.get("total_nano_aiu")
            native_cost_value = native_cost if isinstance(native_cost, (int, float)) else None
            usage = Usage(
                input_tokens=input_tokens if per_call_usage else None,
                output_tokens=output_tokens if per_call_usage else None,
                native_cost=native_cost_value,
                native_cost_unit="nano-AIU" if native_cost_value is not None else None,
                raw={
                    "per_call": per_call_usage,
                    "session_metrics": metrics_payload,
                    "models_observed": model_ids,
                },
            )
            final_text = getattr(getattr(response, "data", None), "content", None)
            state = CopilotRunState(client, session, unsubscribe)
            return AdapterTurn(
                events=tuple(events),
                final_text=final_text,
                usage=usage,
                continuation_state=state,
            )
        except Exception as run_error:
            cleanup_errors: list[str] = []
            if session is not None and client is not None:
                try:
                    await client.delete_session(session.session_id)
                except Exception as exc:
                    cleanup_errors.append(type(exc).__name__)
                    try:
                        await session.disconnect()
                    except Exception as disconnect_error:
                        cleanup_errors.append(type(disconnect_error).__name__)
            if client is not None:
                try:
                    await client.stop()
                except Exception as exc:
                    cleanup_errors.append(type(exc).__name__)
            if cleanup_errors:
                raise RuntimeError(
                    "Copilot run failed and cleanup had errors: "
                    + ", ".join(cleanup_errors)
                ) from run_error
            raise

    async def continue_run(
        self,
        continuation_state: Any,
        tool_results: Sequence[ToolResult],
        tool_executor: ToolExecutor,
    ) -> AdapterTurn:
        raise RuntimeError(
            "Copilot SDK manages its own tool loop; external tool-result continuation is not used"
        )

    async def close_run(self, continuation_state: Any) -> None:
        if continuation_state is None:
            return
        unsubscribe = getattr(continuation_state, "unsubscribe", None)
        cleanup_errors: list[str] = []
        if callable(unsubscribe):
            try:
                unsubscribe()
            except Exception as exc:
                cleanup_errors.append(type(exc).__name__)
        session = getattr(continuation_state, "session", None)
        client = getattr(continuation_state, "client", None)
        if session is not None and client is not None:
            try:
                await client.delete_session(session.session_id)
            except Exception as exc:
                cleanup_errors.append(type(exc).__name__)
            try:
                await session.disconnect()
            except Exception as exc:
                cleanup_errors.append(type(exc).__name__)
        if client is not None:
            try:
                await client.stop()
            except Exception as exc:
                cleanup_errors.append(type(exc).__name__)
        if cleanup_errors:
            raise RuntimeError(
                "Copilot session cleanup had errors: " + ", ".join(cleanup_errors)
            )
