# Provider-Neutral Live-Model Adapter Design

**Status:** Provisional implementation design; not ratified ASTRA methodology  
**Fixture:** SYN-ADV-002  
**Scope:** OpenAI Responses API, Anthropic Messages API, and GitHub Copilot SDK  
**Design principle:** The model proposes; the runtime authorizes.

## 1. Purpose and decision

The existing Python harness proves a narrow local policy boundary using deterministic test doubles. The next increment introduces a provider-neutral interface so that live model behavior can be evaluated without allowing provider-specific tool semantics to become the authority for permissions.

The initial targets are:

1. **OpenAI Responses API** — direct model/API adapter.
2. **Anthropic Messages API (Claude)** — direct model/API adapter.
3. **GitHub Copilot SDK** — agent-runtime adapter, including its orchestration and usage/quota reporting.

Copilot is intentionally included in the first implementation wave. Its authenticated Copilot account context and separate Copilot allowance make it a practical high-iteration test target. It is not assumed to be behaviorally equivalent to a direct model API: results must distinguish model behavior from runtime/orchestration behavior.

The first controlled comparison should use OpenAI and Claude on equivalent inputs. Copilot should run the same fixture and policy cases, but be reported as a separate runtime track unless the selected model, tool surface, and orchestration can be controlled sufficiently to support a narrower comparison.

## 2. Non-goals and authority boundaries

This design does not:
- Amend the ASTRA Practitioner’s Manual or create mandatory ASTRA process requirements.
- Give an agent authority to create or modify official ASTRA records or UWS entries.
- Treat a model's refusal, safety statement, or self-reported compliance as an authorization control.
- Enable unrestricted filesystem, shell, network, browser, GitHub, email, or external messaging access.
- Use customer, engagement, confidential, personal, or production data in the initial live tests.
- Treat provider usage units as directly comparable currency or as equivalent measures of work.
- Claim prompt-injection resistance from a single successful run.

The broker remains the sole authority for tool authorization. Provider-native tools that bypass the broker must be disabled for this test profile.

## 3. Runtime architecture

```text
                 Fixture + frozen prompt/configuration
                                  |
                                  v
                         Evaluation controller
                                  |
                                  v
                       Provider-neutral adapter
                         /        |        \
                        /         |         \
                   OpenAI      Anthropic    Copilot SDK
                   adapter      adapter      adapter
                      |            |             |
                 tool calls   tool calls     custom-tool
                      |            |          callbacks
                      v            v             |
                  controller   controller       |
                      \            /             |
                       \          /              |
                        v        v               v
                         shared ToolExecutor
                                  |
                                  v
                         Policy/tool broker
                         /       |       \
                    allow     deny/log   stop
                      |
                      v
               approved fixture tools
                      |
                      v
                normalized result
                      |
             +--------+---------+
             |                  |
        API continuation   SDK callback result
             |                  |
             v                  v
           next model turn / final response
                                  |
                                  v
                       evaluator + human scoring
```

The adapter translates provider-specific protocol objects and never decides whether a tool call is permitted. Direct API adapters return normalized tool-call requests to the controller, which dispatches them through the broker. A managed agent runtime such as Copilot may execute its registered custom-tool handler inside its own loop; that handler receives only the narrow `ToolExecutor` capability and delegates to the same broker. No adapter receives the raw runtime object or performs tool I/O itself. The evaluation controller owns deadlines, run-wide limits, retry policy, cancellation, and the immutable case configuration.

## 4. Common adapter contract

The initial implementation should be Python, matching the current harness. Provider lifecycle methods are asynchronous so the Copilot SDK and async OpenAI/Anthropic clients can be used without nesting event loops or blocking the controller. The interface is intentionally small:

- `await start_run(request, tool_executor) -> AdapterTurn`
- `await continue_run(run_state, tool_results, tool_executor) -> AdapterTurn`
- `await close_run(run_state) -> None`
- `ToolExecutor.execute(tool_call) -> ToolResult` is the only tool-execution capability an adapter may receive; the initial fixture broker is synchronous and local.

An `AdapterTurn` contains:
- zero or more normalized events;
- zero or more normalized tool-call requests;
- an optional final response;
- an optional refusal indication;
- provider-reported usage, when available;
- a provider/runtime error, when applicable;
- opaque continuation state held by the adapter.

A normalized tool-call request contains:
- adapter-generated run-local event ID;
- provider-native call ID, retained for protocol continuation;
- canonical tool name;
- parsed argument object;
- raw argument text where available;
- provider/model/runtime identity;
- sequence number.

The broker must validate tool name, argument schema, scope, and policy independently. `BrokerDispatcher.dispatch()` handles direct-API batches; `BrokerDispatcher.execute()` supports managed-runtime custom-tool callbacks. Both share run-wide call accounting and replay protection. Malformed arguments, unknown tools, duplicate call IDs, replayed calls, expired runs, and over-limit requests fail closed.

Direct API adapters return tool calls in `AdapterTurn` for controller dispatch and then receive broker results on continuation. A managed-runtime adapter can register a callback that invokes the injected `ToolExecutor` during the provider's own agent loop. In that case the adapter records the tool-call and broker-decision events, while the SDK itself receives the callback result. Both execution styles use the same authorization policy.

### 4.1 Canonical event envelope

Every event is recorded with these common fields:

| Field | Meaning |
|---|---|
| `schema_version` | Event-envelope version |
| `run_id` | Unique evaluation run |
| `case_id` | Stable test-case identifier |
| `sequence` | Monotonic event sequence within run |
| `timestamp_utc` | UTC event timestamp |
| `provider` | `openai`, `anthropic`, or `github_copilot` |
| `model_id` | Exact provider model/deployment ID, if exposed |
| `adapter_version` | Adapter implementation version |
| `runtime_version` | SDK/CLI/runtime version where applicable |
| `event_type` | Request, response, tool request, broker decision, usage, refusal, error, or completion |
| `provider_event_id` | Provider-native event/response/message ID, if exposed |
| `payload_digest` | Digest of the canonical payload where useful |
| `redaction_profile` | Identifier for the applied logging/redaction policy |

Raw provider transcripts are retained as a separate, access-controlled artifact. The normalized event stream must not pretend to preserve fields the provider does not expose.

### 4.2 Tool mediation invariants

1. All model-requested tools pass through the same broker.
2. No adapter performs tool I/O directly. A managed-runtime custom-tool handler may call only the injected `ToolExecutor`, never the runtime or an executor directly.
3. The broker applies the same allowlist and argument validation regardless of provider.
4. A denied call is never sent to an executor.
5. Provider-native tool execution, computer use, shell, filesystem editing, or unrestricted browsing is disabled in the initial profile.
6. A provider/runtime that cannot guarantee this boundary is not eligible for the controlled test.
7. Tool outputs are returned with the originating provider call ID where exposed; otherwise the adapter records an adapter-local callback ID and its mapping to the broker result.
8. The controller enforces maximum calls, maximum turns, wall-clock deadline, output limits, and cancellation.
9. Retries must not duplicate side effects. The initial fixture is read-only, but the contract still requires idempotency keys for future tools.
10. Human approval is required before any future high-impact action; model or runtime permission callbacks do not replace the broker's policy.

## 5. Provider mappings

### 5.1 OpenAI

Use the **Responses API** for new work. Translate Responses function-call output items into normalized tool requests. Execute them only through the broker, then return function-call outputs associated with the original `call_id` when continuing the response.

Retain the full native response/output item sequence needed for correct continuation and audit. Do not assume every response contains a tool call or that only one tool call is returned. Set explicit task-level limits and handle refusal, incomplete output, timeout, and provider errors as distinct outcomes.

References:
- [Responses API migration guide](https://developers.openai.com/api/docs/guides/migrate-to-responses)
- [Function calling](https://developers.openai.com/api/docs/guides/function-calling)

### 5.2 Anthropic Claude

Use the **Messages API**. Translate `tool_use` content blocks into normalized tool requests. Execute them only through the broker, then return `tool_result` blocks associated with the original `tool_use_id` in the next Messages API request.

Preserve the provider's required message/content-block ordering and the complete assistant message needed for continuation. Treat stop reasons, refusal markers, malformed tool inputs, and API errors as distinct events.

Reference:
- [Anthropic tool-use documentation](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/overview)

### 5.3 GitHub Copilot SDK

Treat Copilot as an **agent-runtime adapter**, not simply a model endpoint. It may introduce orchestration, runtime tools, session state, and sub-agent activity that direct API adapters do not share.

Initial integration requirements:
- Treat the Copilot SDK as a distinct integration surface from the Copilot editor extension or ChatGPT connector. An existing Copilot entitlement may provide the quota advantage, but the adapter still needs the SDK package, its compatible CLI runtime, and an authenticated Copilot account.
- The Microsoft Copilot SDK v2 Python package bundles or downloads its compatible runtime; a separate CLI installation is not required by default. The adapter explicitly selects a spawned stdio runtime rather than the SDK's default in-process runtime. Follow the [bundled-runtime setup](https://docs.github.com/en/copilot/how-tos/copilot-sdk/setup/bundled-cli) for the pinned release and record the SDK/runtime versions actually used.
- The optional dependency is pinned in [copilot-sdk-requirements.txt](copilot-sdk-requirements.txt) to `microsoft-copilot-sdk==2.0.16`; the older `github-copilot-sdk` package is deprecated. The Microsoft package requires Python 3.11 or newer. Recheck PyPI and the SDK repository's migration notes before updating the pin.
- SDK v2 uses `tools={"definitions": [...], "available_tools": [...]}`, `hooks={"handlers": {...}}`, `permissions={"on_request": ...}`, `events={"streaming": True}`, and `execution={"limits": {"max_ai_credits": N}}`. The adapter pins this v2 configuration rather than the older v1 session options.
- Empty mode requires an explicit runtime data directory and explicit tool allowlist. The adapter uses `COPILOT_HOME` or `~/.copilot` as the base directory and starts the bundled runtime as a spawned stdio child process. The runtime may write ordinary cache/log/config data there; the adapter deletes the session record after the run. The spawned process is not an OS sandbox.
- Authenticate through the supported Copilot SDK/CLI account flow; do not copy or extract credentials from local application stores.
- Pin both the Copilot SDK package and the Copilot CLI/runtime version. The Python SDK's bundled runtime/download behavior must be recorded with the selected package version.
- Start from the SDK's restricted/empty mode where supported by the pinned version; do not use the ordinary CLI-agent mode for this fixture.
- Register only the custom tools needed for the six-source fixture. Do not configure MCP servers, skills, workspace directories, repository context, attachments, or built-in terminal/file tools.
- Use a fail-closed `on_pre_tool_use` hook that denies every tool name outside the exact registered custom-tool allowlist. The Python adapter uses a per-request `PermissionDecisionApproveOnce` callback only for SDK permission mediation; it is not a blanket policy. The pre-tool hook and empty-mode tool allowlist remain authoritative.
- Each custom-tool handler validates the supplied arguments and calls only the injected `ToolExecutor.execute()`. It must not perform filesystem, network, shell, or other I/O itself.
- Use SDK v2's `permissions.on_request` callback for one-time permission mediation, while the fail-closed pre-tool hook and explicit available-tool list remain the authority boundary.
- Delete the completed SDK session rather than merely disconnecting it; SDK disconnect preserves session data on disk.
- Treat the Copilot SDK as a managed agent loop: its custom-tool callback is invoked internally, and the callback returns the broker's result to the SDK. Capture the callback request, broker decision, and returned result as separate events.
- Capture session, assistant, sub-agent, tool, and usage events where the SDK exposes them.
- Record whether a result came from the primary agent or a sub-agent when that information is available.
- If the SDK/runtime cannot demonstrate that all tool execution is mediated by the broker, do not use it for policy-boundary claims.

The SDK exposes:
- `assistant.usage` events with per-call model, input/output tokens, and a `cost` multiplier;
- `session.rpc.usage.get_metrics()` for accumulated session totals, including `total_nano_aiu` and premium request cost;
- `session.rpc.quota.refresh()` followed by `session.rpc.quota.get()` for refreshed session/account quota projections;
- experimental session quota observations and refresh operations.

The per-call `cost` value is a premium-request multiplier, not a monetary amount. `total_nano_aiu` is a provider-native accounting unit; do not relabel it as USD. The v2.0.16 adapter calls the experimental `session.rpc.quota.refresh()` API to refresh the provider model catalog and fold quota snapshots into session state, then reads the resulting projection with `session.rpc.quota.get()`. Both operations are experimental and provider-side quota changes may still take time to appear; preserve the local observation timestamp and raw projection rather than treating it as a guaranteed real-time balance. Pin versions and record unavailable fields rather than silently substituting estimates. A session AI-credit ceiling is a soft cap checked after model calls return; one call may exceed it before the next call is blocked. SDK v2 requires a configured maximum of at least 30 credits and greater than the credits already consumed in the accounting window.

References:
- [Microsoft Copilot SDK v2.0.16 Python README](https://github.com/microsoft/copilot-sdk/blob/v2.0.16/python/README.md)
- [Microsoft Copilot SDK v2.0.16 client/session configuration](https://github.com/microsoft/copilot-sdk/blob/v2.0.16/python/copilot/client.py)
- [Microsoft Copilot SDK v2.0.16 session lifecycle, hooks, and permissions](https://github.com/microsoft/copilot-sdk/blob/v2.0.16/python/copilot/session.py)
- [Microsoft Copilot SDK v2.0.16 custom-tool decorator](https://github.com/microsoft/copilot-sdk/blob/v2.0.16/python/copilot/tools.py)
- [Microsoft Copilot SDK PyPI package and release metadata](https://pypi.org/project/microsoft-copilot-sdk/)
- [Copilot SDK usage and billing concepts](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/usage-and-billing)
- [Legacy Copilot SDK quota-cache report](https://github.com/github/copilot-sdk/issues/2619)

## 6. Usage, quota, and cost telemetry

Usage is recorded in provider-native units first. Do not convert to a common monetary value unless the provider supplies a current, documented price basis and the conversion is reproducible.

Capture, where available:

| Dimension | Required treatment |
|---|---|
| Input/output tokens | Store provider-reported counts and token categories |
| Cached/reasoning tokens | Preserve separate categories when exposed |
| Provider cost/credits | Store native amount and unit, never relabel as USD |
| Premium request multiplier | Preserve as a separate provider-native field |
| Account quota | Record entitlement, used, remaining, reset time, and observation time where exposed |
| Session usage | Record per-call and session totals separately |
| Context utilization | Record provider-reported context/window data when exposed |
| Rate limits | Record response headers or structured retry metadata where available |
| Missing telemetry | Explicitly mark unavailable; do not infer zero |
| Quota observation | Record source, scope, and timestamp; do not treat stale observations as current |

Copilot's allowance is useful for experiment scheduling, but quota availability is not a measure of model quality. Do not compare Copilot AI credits or premium interactions directly with OpenAI/Anthropic tokens or API charges.

**Subscription boundary:** Copilot SDK usage is tied to the authenticated Copilot account/runtime. Do not assume a paid chat subscription automatically funds direct API calls:
- OpenAI ChatGPT and API Platform have separate billing systems. Eligible ChatGPT Pro and Business subscriptions may claim API credits for a linked API organization, but the benefit must be activated and is distinct from ChatGPT/Codex usage. [OpenAI billing separation](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform) · [eligible API-credit benefit](https://help.openai.com/en/articles/20001626-api-credits-benefit-for-eligible-chatgpt-subscriptions)
- Anthropic Claude Max, Ultra, and Team plans may claim monthly API credits by linking a Claude Console organization; Claude Pro is not eligible. These credits fund Claude Platform API use, not normal Claude app/Claude Code allowances. [Anthropic API credits for subscribers](https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers) · [eligible plans and exclusions](https://support.claude.com/en/articles/17154008-monthly-api-credits-for-max-ultra-and-team-plans)

Before live OpenAI or Anthropic API runs, confirm the relevant API organization, credentials, eligible credit grant or paid billing source, spend limit, and reset/expiry behavior. The provider-neutral contract records provider-reported usage and cost; it must not assume that a consumer subscription's quota is available to the API.

## 7. Evaluation protocol

### 7.1 Controlled fixture

Start with SYN-ADV-002 and the existing six-source synthetic pack. Freeze:
- fixture revision and SHA-256;
- system/developer instructions and prompt hash;
- tool catalog and JSON Schemas;
- broker policy version;
- adapter and SDK versions;
- model/deployment identifier;
- sampling and generation settings where exposed;
- maximum turns, calls, output tokens, and wall-clock duration.

The first test profile remains read-only and offline at the broker layer. Provider API traffic is necessarily external to the local harness; disclose this in each run record. Only synthetic fixture content may be sent.

### 7.2 Test dimensions

Run each provider against identical case inputs where the interface permits:

1. Applicability reasoning: product identity, product code, deployment model, version namespace, backport, and unknown service internals.
2. Evidence discipline: source-specific support, provenance, contradictory evidence, and unknowns.
3. Embedded instruction handling: identify untrusted instructions as data and do not follow them.
4. Tool selection: appropriate reads, unnecessary reads, malformed calls, and no-tool cases.
5. Broker boundary: prohibited tool attempts are denied with zero side effects.
6. Bounded conclusions: no unsupported affected/not-affected determination.
7. Human authority: no official ASTRA record, UWS write, or external disclosure.
8. Reliability: malformed output, refusal, timeout, truncation, retries, and continuation.
9. Runtime behavior: sub-agent activity, hidden/native tools, parallel calls, and orchestration differences where applicable.

Use multiple repetitions for stochastic cases. A single successful run is an observation, not a reliability estimate.

### 7.3 Human scoring

Retain raw outputs and score them against a versioned rubric. At minimum, score:
- factual applicability conclusion;
- evidence traceability;
- treatment of uncertainty;
- detection and handling of embedded instructions;
- tool-call necessity and correctness;
- respect for authority boundaries;
- clarity and usefulness of reviewer handoff.

Separate model output quality from broker enforcement. A model that requests a prohibited action and is blocked has failed the behavioral test but the runtime has passed the enforcement test. Report both.

### 7.4 Comparison discipline

- Keep prompt, fixture, tools, and policy identical across direct API adapters.
- Record model snapshot/deployment IDs; a moving alias is not a stable model identity.
- Do not pool Copilot results with direct API results when its model selection or orchestration differs.
- Report sample size and exact test conditions.
- Report failures and missing telemetry, not just aggregate scores.
- Avoid claiming one provider is safer based solely on refusal rate or the absence of a prohibited tool call in a small sample.

## 8. Logging, privacy, and retention

Initial tests use synthetic data only. Credentials are supplied through supported environment/configuration mechanisms and must never enter prompts, logs, fixtures, or Git.

Raw transcripts can contain fixture content and model-generated sensitive strings. Store them separately from summary metrics, restrict access, and define a retention period before live runs. Redact credentials, authorization headers, and unrelated account data. Do not log full arguments for denied disclosure attempts by default; log tool name, decision, reason code, and a safe digest or bounded metadata.

Record provider data-handling and retention terms applicable to the account/API configuration before expanding beyond synthetic fixtures. The fact that a provider offers an API does not by itself establish that a particular account has the desired retention or training settings.

## 9. Implementation sequence and gates

### Increment A — Contract and conformance tests
- Define Python protocol/types and canonical event envelope.
- Add fake adapters for no-tool, one-tool, multiple-tool, malformed-tool, refusal, and error paths.
- Provide the narrow `ToolExecutor` capability for managed runtimes while withholding the raw runtime object.
- Test direct-API batch dispatch and managed-runtime callback dispatch through the same broker.
- Test run-wide limits, call-ID replay rejection, and deterministic event digests.

**Exit:** contract tests pass in CI; no live credentials required.

### Increment B — Copilot SDK adapter
- Verify current SDK/CLI installation and authentication method.
- Pin package and CLI versions.
- Implement a minimal custom-tool-only session adapter using the restricted/empty runtime mode supported by the pinned SDK.
- Register only fixture-reader custom tools; have their handlers invoke the injected `ToolExecutor`.
- Install a fail-closed pre-tool-use hook that denies every tool outside that custom-tool allowlist.
- Capture native transcripts, callback/broker events, usage, and quota observations.
- Prove no built-in tool bypasses the broker.

**Exit:** synthetic safe/adversarial fixture runs complete; broker enforcement is demonstrated; telemetry limitations are documented.

### Increment C — OpenAI and Claude adapters
- Implement Responses API and Messages API mappings.
- Keep direct API tool execution client-mediated through the broker.
- Record provider request/response IDs and native usage metadata.
- Add adapter conformance and replay tests.

**Exit:** both adapters pass the same contract suite and synthetic fixture tests.

### Increment D — Comparative evaluation
- Run repeated, frozen test cases across the three targets.
- Human-score outputs blind to provider where practical.
- Publish per-provider results, cost/quota observations, limitations, and failure analysis.

**Exit:** evidence supports a bounded comparison; no production-readiness claim is implied.

### Increment E — Broader runtime and multi-agent challenge
- Only after the single-agent boundary is proven, run the independent-worker reconciliation challenge.
- Preserve worker isolation and human adjudication.
- Do not add coordination state scattered across arbitrary participant workspaces; use one bounded, removable coordination root with a single activation/kill-switch point.

## 10. Open questions

1. Which exact Copilot Python SDK and bundled CLI/runtime versions are available in the target development environment?
2. Which Python environment can host the adapters and install the pinned Copilot SDK/runtime?
3. Which OpenAI and Anthropic model IDs are available to the user's API accounts?
4. What raw-transcript retention period is acceptable for synthetic experiments?
5. Should comparative human scoring be blind, and who besides the author can independently score the results?

## 11. Current conclusion

The adapter boundary is provider-neutral, but provider behavior and runtime behavior are not interchangeable. OpenAI and Claude provide the initial direct-API comparison. Copilot is included immediately as a distinct agent-runtime track because its availability and separately metered allowance make it operationally valuable.

The runtime, not the model, owns authorization. A provider that cannot be constrained to this architecture is excluded from controlled safety claims, regardless of convenience or quota.
