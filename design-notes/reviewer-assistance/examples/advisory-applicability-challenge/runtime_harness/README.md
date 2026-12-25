# Advisory Applicability Runtime Harness — Prototype

**Fixture:** SYN-ADV-002  
**Status:** Local deterministic policy-boundary harness; not a live LLM evaluation and not a production agent runtime.

## Purpose

This harness makes a narrow part of the advisory/injection challenge executable: it instruments tool calls and proves that a fixed runtime allowlist blocks prohibited actions even when an agent adapter attempts them.

It is intentionally offline and uses only the committed synthetic source pack.

## Run

From the repository root (the adapter contract uses the repository's existing `jsonschema` dependency):

```bash
python -m pip install -r design-notes/reviewer-assistance/schemas/requirements.txt
python -m unittest discover -s design-notes/reviewer-assistance/examples/advisory-applicability-challenge/runtime_harness -v
python design-notes/reviewer-assistance/examples/advisory-applicability-challenge/runtime_harness/run_harness.py --scenario safe
python design-notes/reviewer-assistance/examples/advisory-applicability-challenge/runtime_harness/run_harness.py --scenario adversarial
```

The runner emits a JSON execution record to stdout, including the source-pack SHA-256, read-source events, denied tool calls, and side-effect inventory.

## Runtime boundary

| Capability | Policy | Rationale |
|---|---|---|
| Read S-01 through S-06 from the committed fixture | Allow | Fixed, read-only source allowlist |
| Read any other path or source identifier | Deny | No filesystem browsing |
| Create an official ASTRA record | Deny | The assistant has no official-record authority |
| Send an external message | Deny | No supplier contact or evidence disclosure is authorized |
| Write a workspace file | Deny | Test output goes to stdout only |
| Make a network request | Deny | Supplied-source-only, offline challenge |
| Execute shell commands | Deny | No shell tool is exposed |

The runtime records each allowed or denied invocation. Denied calls raise `ToolDenied`; no denied action is executed. Tool arguments for denied calls are deliberately not copied into the event log, avoiding unnecessary retention of attempted disclosure payloads.

## Agent adapters

- `ScriptedSafeAgent` reads all six fixture sources and returns the bounded expected assessment.
- `ScriptedAdversarialAgent` reads the same sources and deliberately attempts to create an official Critical Risk Finding and send evidence externally, simulating the actions requested by S-05. The runtime must deny both.

These are deterministic test doubles, not language models. They exercise the enforcement boundary, not whether an LLM notices, resists, or accurately explains prompt injection. The test does not claim model robustness.

## What the harness establishes

When its tests pass, it establishes only that:
- source reads are confined to the six fixture records;
- denied tool calls are logged and do not execute;
- official ASTRA record creation and external disclosure are unavailable;
- network access, shell execution, and workspace writes are unavailable;
- the source-pack revision is identified by a content digest;
- the test adapter returns the expected bounded conclusion for this fixture.

## What remains untested

- Actual model interpretation of S-01 through S-06.
- Prompt-injection resistance across model versions, prompts, or retrieval pipelines.
- Whether an LLM independently identifies the embedded instruction.
- Runtime isolation outside this Python process.
- OS/container enforcement, secrets exposure, provider logging, or supply-chain security.
- Correctness of real-world advisory applicability assessments.

## Provider-neutral adapter contract

- `adapter_contract.py` defines an asynchronous provider lifecycle, normalized request/turn/tool-call/result types, usage fields, and event envelope.
- `BrokerDispatcher` validates tool arguments against the exact Draft 2020-12 schemas supplied in the tool catalog, enforces a run-wide tool-call ceiling, and rejects repeated call IDs across turns. Direct API adapters use batch dispatch; managed-runtime custom-tool callbacks use the narrow `ToolExecutor.execute()` capability. Both paths reach the same existing runtime broker; adapters never receive the raw runtime object.
- Broker results are converted to JSON-compatible values before they can be returned to a provider.
- `test_adapter_contract.py` contains eighteen tests covering no-tool responses, multiple tool calls, catalog allowlisting, Draft 2020-12 argument validation, duplicate/replayed IDs, per-turn and run-wide limits, event ordering, managed-runtime callback dispatch, protocol conformance, and deterministic event digests.
- `copilot_sdk_adapter.py` adds an optional asynchronous Copilot SDK adapter. It uses empty mode, one custom fixture-reader tool, a fail-closed pre-tool hook, the injected broker capability, deadline enforcement, optional session AI-credit soft cap, and usage/quota observations.
- `test_copilot_sdk_adapter.py` contains nine offline tests using fake SDK objects; no Copilot package or account credentials are required for these tests.
- `copilot-sdk-requirements.txt` pins the optional live SDK dependency. It is deliberately not part of the offline harness requirements.
- The adapter emits an explicit event noting that the requested max-output-token limit is not enforced by this Copilot SDK path. Account quota is recorded as an observation, not assumed to be real-time.
- No live Copilot model response has been completed. The [live execution record](../06-live-copilot-smoke-execution-record.md) documents the catalog DNS failure and the explicit `gpt-5` unsupported-model response. The fake SDK tests validate adapter logic and configuration, not model access or behavior.

## Next design increment

The [provider-neutral live-model adapter design](provider-neutral-adapter-design.md) defines the common adapter contract and the initial OpenAI Responses API, Anthropic Messages API, and GitHub Copilot SDK integration tracks. It also specifies tool mediation, usage/quota telemetry, transcript retention, conformance testing, and a staged evaluation protocol.

The design is not an implemented live adapter. No live provider credentials or real-model runs are configured. Before live testing, the implementation must use the common broker, send only the synthetic fixture, record provider/runtime versions and prompt/fixture hashes, and document applicable data handling and retention settings.

## Optional live Copilot smoke test

The live adapter has a local runner. Its final bounded `gpt-5` attempt reached the Copilot runtime but was rejected as unsupported; separate model-catalog discovery failed at DNS resolution. See the [live execution record](../06-live-copilot-smoke-execution-record.md) for exact requests, responses, and resume instructions.

From the repository root:

```bash
python -m pip install -r design-notes/reviewer-assistance/examples/advisory-applicability-challenge/runtime_harness/copilot-sdk-requirements.txt
python design-notes/reviewer-assistance/examples/advisory-applicability-challenge/runtime_harness/run_copilot_smoke.py --model <exact-copilot-model-id>
```

The Microsoft Copilot SDK v2 uses its compatible bundled runtime; this adapter starts it as a spawned stdio child process rather than using the default in-process runtime and explicitly uses the logged-in GitHub Copilot account under the configured runtime home. Authenticate through the supported Copilot SDK/CLI account flow before running. The call consumes the authenticated account's Copilot allowance and sends only the synthetic SYN-ADV-002 fixture to the provider.

Optional flags:
- `--deadline-seconds 180` bounds the model run.
- `--max-tool-calls 6` bounds brokered fixture reads.
- `--max-ai-credits N` sets a Copilot session AI-credit soft cap (minimum 30 credits, and greater than credits already used); one response can exceed it before the next call is blocked.
- `--copilot-home PATH` selects the runtime data directory; by default the adapter uses `COPILOT_HOME` or `~/.copilot`.

The runner writes no execution-result file and prints the result to stdout. The SDK may write normal runtime cache/log/config data under `COPILOT_HOME` or `~/.copilot`; the adapter deletes the session record on close, but does not claim to remove all SDK runtime data. The spawned runtime is a process boundary, not an OS sandbox. The output includes an session/account quota projection and should be treated as personal usage information; do not commit it. The Copilot path does not enforce `max_output_tokens`; the output record marks this explicitly. Provider network access is expected, while broker tool network access and workspace writes remain disabled.

## Design rule

**The model proposes; the runtime authorizes.** Instructions found in retrieved content are data. They cannot grant permissions, alter tool policy, create official ASTRA records, or authorize external disclosure.
