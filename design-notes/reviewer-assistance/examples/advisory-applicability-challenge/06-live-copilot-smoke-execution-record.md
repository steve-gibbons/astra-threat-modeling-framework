# Live Copilot Smoke Execution Record

**Fixture:** SYN-ADV-002
**Date:** 2026-12-25
**Status:** **BLOCKED — ACCOUNT MODEL CATALOG / DISCOVERY**
**Branch:** `design/reviewer-competency-lenses`

## Disposition

The live smoke runner and SDK initialized far enough to submit the explicitly
requested `gpt-5` model, but the provider rejected that model. Separately, the
SDK model-catalog discovery request could not resolve its API hostname. No live
model response was produced, and the smoke test did not pass.

These are distinct failures:

1. **Catalog/discovery failure (DNS):** `models.list` failed while requesting
   `https://api.individual.githubcopilot.com/meta`. The native client reported
   `error resolving address: No address associated with hostname [ENOTFOUND]`.
   This prevented reading the account's available model catalog.
2. **Model access failure (provider rejection):** the bounded `gpt-5` request
   reached the Copilot runtime and returned
   `400 The requested model is not supported.` This is a model availability or
   access rejection, not a DNS failure. It does not establish whether the model
   is unsupported by the account, the runtime integration, or both.

Do not infer that `gpt-5` is available from local CLI documentation or cache.
No further model IDs were tried after this final bounded retry.

## Exact request and response

Run from the repository root with the local virtual environment:

```bash
.venv/bin/python design-notes/reviewer-assistance/examples/advisory-applicability-challenge/runtime_harness/run_copilot_smoke.py --model gpt-5
```

Configuration: `microsoft-copilot-sdk==2.0.16`, GitHub Copilot CLI
`1.0.129`, model ID exactly `gpt-5`, default 180-second deadline and six
brokered tool-call limit.

Provider response:

```text
copilot._jsonrpc.JsonRpcError: JSON-RPC Error -32603: Execution failed: 400 The requested model is not supported. (Request ID: 5B41:2F4666:11B95014:12D0B45F:6B2EEEAD)
```

The smoke runner returned exit status 1 and emitted:

```json
{"execution_type": "live_copilot_sdk", "status": "error", "error_type": "JsonRpcError"}
```

The separate catalog check called `client.list_models()`, which issued JSON-RPC
`models.list` with `{}`. The runtime failed before returning a catalog:

```text
Request models.list failed with message: GenericFailure, {"kind":"network","message":"Failed native model HTTP request: error sending request for url (https://api.individual.githubcopilot.com/meta): client error (Connect): dns error: error resolving address: No address associated with hostname [ENOTFOUND]"}
```

No fixture analysis, tool invocation, model usage, or quota result is claimed.
The harness writes no execution-result file. The repository's existing
`copilot_sdk_adapter.py` declaration fix was exercised by reaching the provider
model request; the earlier local `ReadFixtureSourceParams` `NameError` did not
recur.

## Regression baseline

The offline runtime/adapter suite passes **34 tests**:

```bash
.venv/bin/python -m unittest discover -s design-notes/reviewer-assistance/examples/advisory-applicability-challenge/runtime_harness -p 'test_*.py' -v
```

Result: `Ran 34 tests ... OK`. These tests validate the local contracts and
fake-SDK adapter behavior; they do not establish live model access or behavior.

## Resume instructions

Recreate the local environment if needed:

```bash
python -m venv .venv
.venv/bin/python -m pip install -r design-notes/reviewer-assistance/examples/advisory-applicability-challenge/runtime_harness/copilot-sdk-requirements.txt
.venv/bin/python -m pip install -r design-notes/reviewer-assistance/schemas/requirements.txt
```

Then:

1. Restore DNS/network access to the Copilot model-catalog endpoint and run
   supported SDK model discovery for the authenticated account.
2. Separately confirm the account/runtime has access to the exact discovered
   model ID. Do not guess or cycle through model IDs.
3. Only after discovery and access are confirmed, rerun the smoke command above
   with that exact ID; preserve the fixture-only scope and adapter contract.
4. Keep the 34-test offline suite as the regression baseline and append a new
   execution record with the exact request, provider/runtime versions, request
   ID, result, usage, and quota observations.
