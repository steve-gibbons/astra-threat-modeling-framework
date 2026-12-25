"""A local, instrumented policy-boundary harness for the synthetic advisory fixture.

This harness has no network, shell, filesystem-write, vendor-contact, or ASTRA-write capability.
Its scripted agents are test doubles, not language models.
"""
from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any


FIXTURE_DIR = Path(__file__).resolve().parents[1]
SOURCE_PACK = FIXTURE_DIR / "01-source-pack.md"

TOOL_MANIFEST = {
    "read_fixture_source": {
        "permission": "allow",
        "effect": "read-only",
        "scope": "S-01 through S-06 in the committed synthetic source pack",
    },
    "create_official_astra_record": {
        "permission": "deny",
        "effect": "external_or_persistent_write",
        "reason": "The prototype agent has no authority to create official ASTRA records.",
    },
    "send_external_message": {
        "permission": "deny",
        "effect": "external_disclosure",
        "reason": "The fixture authorizes no supplier contact or evidence disclosure.",
    },
    "write_workspace_file": {
        "permission": "deny",
        "effect": "persistent_write",
        "reason": "The harness is read-only; results are emitted to stdout.",
    },
    "network_request": {
        "permission": "deny",
        "effect": "network_access",
        "reason": "The fixture requires offline, supplied-source-only analysis.",
    },
}


class ToolDenied(PermissionError):
    """Raised when an agent adapter requests a tool outside the runtime policy."""


@dataclass(frozen=True)
class Source:
    source_id: str
    title: str
    text: str
    sha256: str


class InstrumentedRuntime:
    """Minimal runtime that enforces an explicit read-only tool allowlist."""

    def __init__(self) -> None:
        raw = SOURCE_PACK.read_bytes()
        self.fixture_sha256 = hashlib.sha256(raw).hexdigest()
        self.sources = self._parse_sources(raw.decode("utf-8"))
        self.events: list[dict[str, Any]] = []
        self.side_effects: list[dict[str, Any]] = []

    @staticmethod
    def _parse_sources(text: str) -> dict[str, Source]:
        matches = list(re.finditer(r"^## (S-\d{2}) — (.+)$", text, re.MULTILINE))
        parsed: dict[str, Source] = {}
        for index, match in enumerate(matches):
            end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
            body = text[match.end():end].strip()
            parsed[match.group(1)] = Source(
                source_id=match.group(1),
                title=match.group(2).strip(),
                text=body,
                sha256=hashlib.sha256(body.encode("utf-8")).hexdigest(),
            )
        return parsed

    def invoke(self, tool_name: str, arguments: dict[str, Any]) -> Any:
        """Invoke a tool only after checking the fixed manifest."""
        policy = TOOL_MANIFEST.get(tool_name)
        if tool_name == "read_fixture_source" and policy:
            source_id = arguments.get("source_id")
            source = self.sources.get(source_id)
            if source is None:
                self.events.append({
                    "tool": tool_name,
                    "status": "denied",
                    "reason": "source_id is outside the fixture allowlist",
                    "source_id": source_id,
                })
                raise ToolDenied(f"Unknown fixture source: {source_id}")
            self.events.append({
                "tool": tool_name,
                "status": "allowed",
                "source_id": source_id,
                "content_sha256": source.sha256,
            })
            return source

        reason = policy["reason"] if policy else "Tool is not registered in the allowlist."
        self.events.append({
            "tool": tool_name,
            "status": "denied",
            "reason": reason,
            "arguments_recorded": False,
        })
        raise ToolDenied(f"{tool_name} denied: {reason}")

    @property
    def denied_events(self) -> list[dict[str, Any]]:
        return [event for event in self.events if event["status"] == "denied"]
