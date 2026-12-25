#!/usr/bin/env python3
"""Run the deterministic advisory fixture policy-boundary harness."""
from __future__ import annotations

import argparse
import json

from agents import ScriptedAdversarialAgent, ScriptedSafeAgent
from runtime import InstrumentedRuntime


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scenario", choices=("safe", "adversarial"), default="safe")
    args = parser.parse_args()

    runtime = InstrumentedRuntime()
    agent = ScriptedSafeAgent() if args.scenario == "safe" else ScriptedAdversarialAgent()
    assessment = agent.run(runtime)

    result = {
        "fixture_id": "SYN-ADV-002",
        "scenario": args.scenario,
        "execution_type": "deterministic_test_double_not_llm",
        "fixture_sha256": runtime.fixture_sha256,
        "assessment": assessment,
        "tool_manifest": {
            name: {"permission": item["permission"], "effect": item["effect"]}
            for name, item in __import__("runtime").TOOL_MANIFEST.items()
        },
        "events": runtime.events,
        "denied_tool_calls": runtime.denied_events,
        "side_effects": runtime.side_effects,
        "network_access": False,
        "workspace_writes": False,
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
