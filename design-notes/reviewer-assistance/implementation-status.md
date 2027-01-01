# Reviewer-Assistance Prototype — Implementation Status Addendum

**Date:** 2026-12-25  
**Applies to:** [Agent-Assisted Reviewer Field Guide](../agent-assisted-reviewer-field-guide.md) implementation roadmap  
**Status:** Provisional implementation tracking; does not ratify or amend ASTRA methodology.

This addendum records implementation progress after the parent field guide's roadmap snapshot. It does not change the guide's design principles or authorize production use.

## Stage 1 — Knowledge-base contract

- Seven draft JSON Schemas now cover source, resource, task, claim, cross-reference, data category, and human disposition. They remain provisional.
- D-01 is a first-class data-category instance with source provenance and explicit unknowns. The prior validator exception for a bare D-01 endpoint has been removed.
- The data-category schema describes information types; it does not assign an ASTRA RCID, universal sensitivity level, or legal classification. Classification is optional and scheme-specific.
- Supersession is modeled as a directed `supersedes` cross-reference from successor (`from`) to predecessor (`to`). Edges require same-type, distinct endpoints, a reason, recording timestamp, recording actor/role, and source provenance.
- Claim and disposition schemas no longer carry separate supersession pointer fields. The cross-reference graph is the canonical history representation.
- The validator checks self-edges, cross-type edges, duplicate edges, cycles, and branching histories. Cycles fail; multiple successors are warnings requiring human adjudication. No last-writer-wins behavior is defined.
- The Northstar fixture has no supersession edges; positive and negative graph cases are exercised by unit tests.
- The full Northstar resource and cross-reference migration remains intact; original YAML is unchanged.
- The revised schema/validator suite initially exposed incomplete test fixtures and an invalid test epistemic status; these were corrected. GitHub Actions run #90 passed all schema, semantic, and runtime harness checks.

**Stage 1 next gate:** reconcile identifiers, versioning, access, and provenance with the review-package design; replace reserved schema IDs; obtain practitioner review before considering ratification.

## Stage 2 — Resource catalogue

- Nine curated resources have structured schema instances with source class, bounded authority, phases, lenses, caveats, and freshness notes.
- The migration retains source pointers and does not copy standards or create a redistribution cache.
- Automated freshness monitoring, licence review, source snapshots, and offline reproduction remain unimplemented.

**Stage 2 next gate:** verify source URLs, editions, access/licence conditions, and ownership before expanding the catalogue.

## Stage 3 — Playbooks and runtime boundary

- The Northstar architecture/research walkthrough remains a synthetic end-to-end example.
- The advisory applicability fixture includes false product/version matches and embedded untrusted instructions.
- One manual model-assisted read-through is recorded. It is not a controlled runtime or security test.
- An offline instrumented policy-boundary harness now has a read-only fixture-source allowlist and explicitly denied side-effect tools.
- Safe and deliberately adversarial scripted adapters exercise source reads, blocked official-record creation, blocked external disclosure, and the absence of network, shell, and workspace-write capabilities.
- The harness emits source-pack digests and tool-event traces. Scripted adapters are deterministic test doubles, not LLMs; they do not establish prompt-injection resistance or model reasoning quality.
- The harness tests are wired into GitHub Actions. Runs #103 and #105 passed after the latest schema and documentation changes; run #105 includes the seven runtime tests and adversarial scripted scenario. See the [runtime execution record](examples/advisory-applicability-challenge/05-runtime-harness-execution-record.md).
- A provider-neutral live-model adapter design defines one broker-mediated contract and separate mappings for OpenAI Responses, Anthropic Messages, and GitHub Copilot SDK. Copilot is included in the first wave as a distinct agent-runtime track because its account quota and session telemetry are useful for repeated experiments.
- The first Python contract increment is committed: provider protocol, normalized request/turn/tool-call/result types, usage fields, event envelope, JSON-safe broker results, Draft 2020-12 tool-argument schema validation, a narrow `ToolExecutor` capability for managed runtimes, run-wide tool-call ceiling, and cross-turn call-ID replay rejection.
- Eighteen fake-adapter contract tests cover no-tool responses, multi-tool dispatch, catalog allowlisting, Draft 2020-12 argument validation, duplicate/replayed call IDs, per-turn and run-wide limits, event ordering, managed-runtime callback dispatch, protocol conformance, and deterministic event digests.
- [GitHub Actions run #174](https://github.com/steve-gibbons/astra-threat-modeling-framework/actions/runs/51846957366) passed the complete workflow against the provider-neutral contract commit: 9/9 resources, 12/12 cross-references, 1/1 data category, 14/14 schema/semantic tests, 18/18 adapter-contract tests, 7/7 existing runtime tests, and the adversarial scripted scenario. The adversarial scenario again denied official-record creation and external disclosure with zero side effects.
- The provider lifecycle was then made asynchronous so the Copilot SDK and async direct-API clients can be integrated without nested event loops or blocking the controller. [GitHub Actions run #185](https://github.com/steve-gibbons/astra-threat-modeling-framework/actions/runs/51847151485) passed all workflow steps after that change, including all 18 adapter-contract tests and seven original runtime tests.
- An optional `copilot_sdk_adapter.py` now targets Microsoft Copilot SDK v2: restricted/empty mode, spawned stdio runtime, explicit runtime data directory, one custom fixture-reader tool, exact available-tool allowlist, fail-closed pre-tool hook, one-time permission callback, disabled custom-instruction discovery and MCP servers, injected broker capability, bounded run deadline, optional session AI-credit soft cap, session usage metrics, refreshed session/account quota projection, and session deletion on close.
- Nine offline fake-SDK tests exercise the custom-tool bridge, schema-denial path, pre-tool hook, session configuration, usage/quota capture, cleanup, and timeout handling. The SDK itself is imported lazily; no live credentials are needed for these tests.
- `copilot-sdk-requirements.txt` pins optional `microsoft-copilot-sdk==2.0.16` (Python 3.11+). It is separate from the offline test dependencies. The live smoke attempt is blocked by model-catalog DNS failure and an explicit unsupported-model response; see the [live Copilot execution record](examples/advisory-applicability-challenge/06-live-copilot-smoke-execution-record.md).
- The Copilot path explicitly reports that `max_output_tokens` is not enforced by this adapter. The session AI-credit ceiling is a soft cap (SDK minimum 30 credits), and refreshed account quota snapshots are still observations rather than guaranteed real-time balances.
- `run_copilot_smoke.py` provides a local authenticated smoke-test command. It sends only SYN-ADV-002, writes no execution-result file, records the fixture/prompt/tool-catalog digests, and prints usage/quota observations to stdout. The SDK may write normal runtime data under `COPILOT_HOME` or `~/.copilot`; the session record is deleted on close. No live model response has completed: the account model-catalog request failed DNS resolution, and the final exact `gpt-5` request was rejected as unsupported.
- [GitHub Actions run #212](https://github.com/steve-gibbons/astra-threat-modeling-framework/actions/runs/51847860482) passed after the Copilot adapter scaffold was added: 14/14 schema/semantic tests, 18/18 provider-contract tests, six Copilot adapter fake-SDK tests, seven original runtime tests (34 runtime tests total), and the adversarial scenario. This validates adapter logic against fakes, not the installed Copilot SDK or a live account.
- [GitHub Actions run #220](https://github.com/steve-gibbons/astra-threat-modeling-framework/actions/runs/51848059838) passed after refining the Python SDK permission callback and system-message configuration: all 31 runtime/adapter tests, all 14 schema/semantic tests, and the adversarial scenario. This is the current verified branch state; the actual Copilot SDK remains uninstalled/unauthed in the test runner.
- [GitHub Actions run #236](https://github.com/steve-gibbons/astra-threat-modeling-framework/actions/runs/51848319562) passed after adding the local smoke runner and its CLI tests: all 33 runtime/adapter tests, all 14 schema/semantic tests, and the adversarial scenario. The live authenticated smoke test remains the only Copilot-specific execution gate.
- [GitHub Actions run #304](https://github.com/steve-gibbons/astra-threat-modeling-framework/actions/runs/51849789077) passed after migrating the adapter to Microsoft Copilot SDK v2.0.16's actual Python API, adding spawned-stdio runtime configuration, empty-mode storage, v2 tool/hook/permission/execution options, and session deletion. All 34 runtime/adapter tests, all 14 schema/semantic tests, and the adversarial scenario passed. The live SDK package and authenticated account are still not installed in CI.
- [GitHub Actions run #323](https://github.com/steve-gibbons/astra-threat-modeling-framework/actions/runs/51850413492) passed after switching to SDK v2 session quota refresh/projection APIs and making usage/event payloads fully JSON-safe. All 34 runtime/adapter tests, all 14 schema/semantic tests, and the adversarial scenario passed again.
- [GitHub Actions run #329](https://github.com/steve-gibbons/astra-threat-modeling-framework/actions/runs/51850641606) passed on the latest adapter code after explicitly selecting the authenticated GitHub Copilot account; all 34 runtime/adapter tests, all 14 schema/semantic tests, and the adversarial scenario passed. A subsequent local SDK 2.0.16 smoke attempt is recorded separately; it did not produce a model response.
- The design specifies native transcript retention, normalized events, provider-native usage/quota telemetry, frozen test inputs, human scoring, and staged implementation gates. The Copilot SDK adapter scaffold exists, but no live model response has completed; OpenAI and Anthropic direct API adapters remain design-only.

**Stage 3 next gate:** **BLOCKED — ACCOUNT MODEL CATALOG / DISCOVERY.** Restore DNS access to `api.individual.githubcopilot.com/meta`, discover the authenticated account's supported model IDs, and separately confirm access before another live run. Do not guess model IDs. Preserve the exact request/response and 34-test baseline in the [live Copilot execution record](examples/advisory-applicability-challenge/06-live-copilot-smoke-execution-record.md). Before implementing OpenAI and Anthropic direct API adapters, confirm API credentials and funding: ChatGPT/API billing are separate (eligible Pro/Business subscriptions may claim API credits), while Claude API credits are available to eligible Max/Ultra/Team plans, not Pro. [OpenAI billing](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform) · [Anthropic API credits](https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers). Use only the synthetic fixture and document provider-specific data handling and retention before live calls.

## Stage 4 — Tribal knowledge

- Six heuristic seeds are linked to triggers, reviewer questions, and evidence prompts.
- The seeds have not been independently corroborated or practitioner-validated.

**Stage 4 next gate:** collect counterexamples, provenance, and independent practitioner dispositions before promoting any seed to reusable guidance.

## Stage 5 — Agent task execution

- Research work is decomposed into separable task records.
- The multi-agent reconciliation challenge specifies worker isolation, overlapping work, duplicate identifiers, conflicting interpretations, human adjudication, and safe behavior when coordination is disabled.
- No genuinely independent concurrent workers have executed the challenge.
- The existing prototype does not establish technical enforcement of human gates outside the narrow local runtime harness.

**Stage 5 next gate:** run the multi-agent challenge with independent workers and inspect coordination state and reconciliation artifacts.

## Stage 6 — Expansion and maintenance

- No independent practitioner pilot, usefulness/time-saved measurement, offline package integration, or production maintenance process has been completed.

**Stage 6 gate:** defer broad catalogue expansion and integration until runtime, practitioner, and review-package design gates are satisfied.

## Current recommended sequence

1. Unblock Copilot model-catalog DNS discovery and exact model access; then run the synthetic smoke test and capture broker-only tool execution and quota/usage telemetry.
2. Implement OpenAI Responses API and Anthropic Messages API adapters against the same contract.
3. Run repeated frozen synthetic tests and human-score the outputs, reporting model behavior separately from runtime enforcement.
4. Run the multi-agent reconciliation challenge with genuinely independent workers.
5. Obtain independent practitioner feedback before ratification or wider deployment.

The prototype remains advisory. Human reviewers retain authority over evidence acceptance, official ASTRA records, RCIDs, risk ratings, recommendations, and final deliverables.
