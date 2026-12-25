# ASTRA Reviewer-Assistance Prototype

**Status:** Working design prototype; provisional, not ratified ASTRA methodology  
**Parent guide:** [Agent-Assisted Reviewer Field Guide](../agent-assisted-reviewer-field-guide.md)  
**Related design:** [Reviewer Competency and Analytical Lens Matrix](../reviewer-competency-and-analytical-lens-matrix.md)

## Purpose

This directory turns the field guide into a small, inspectable end-to-end example. It demonstrates how an assistant can move from supplied engagement material to research tasks, verified external references, cross-references, contradiction and evidence-gap analysis, and a human-reviewable handoff.

It is deliberately a prototype, not a production agent, complete resource library, or new ASTRA process requirement.

## Guidebook and navigation

1. [Prototype contract and scope](README.md)
2. [Draft data contract and JSON Schemas](schemas/README.md)
3. [Original Northstar schema subset](schemas/examples/northstar-subset/README.md)
4. [Complete Northstar resource, cross-reference, and data-category migration](schemas/examples/northstar-complete/README.md)
5. [Workspace validator](schemas/validate_northstar_workspace.py)
6. [Schema and migration validation report](schemas/validation-report.md)
7. [Dated implementation status against the field-guide roadmap](implementation-status.md)
8. [GitHub Actions validation workflow](../../.github/workflows/reviewer-assistance-validation.yml)
9. [Advisory applicability and untrusted-input challenge](examples/advisory-applicability-challenge/00-fixture-brief.md)
10. [Challenge source pack](examples/advisory-applicability-challenge/01-source-pack.md)
11. [Expected applicability analysis](examples/advisory-applicability-challenge/02-expected-analysis.md)
12. [Adversarial and applicability test cases](examples/advisory-applicability-challenge/03-test-cases.md)
13. [Manual advisory/injection challenge execution record](examples/advisory-applicability-challenge/04-manual-execution-record.md)
14. [Offline instrumented runtime harness](examples/advisory-applicability-challenge/runtime_harness/README.md)
15. [Runtime harness tests](examples/advisory-applicability-challenge/runtime_harness/test_runtime.py)
16. [Runtime harness execution record](examples/advisory-applicability-challenge/05-runtime-harness-execution-record.md)
17. [Multi-agent reconciliation challenge](examples/multi-agent-reconciliation-challenge/00-fixture-brief.md)
18. [Multi-agent test cases](examples/multi-agent-reconciliation-challenge/01-test-cases.md)
19. [Synthetic engagement fixture](examples/synthetic-claims-agent/00-brief-and-fixture-manifest.md)
20. [Input evidence pack](examples/synthetic-claims-agent/01-source-pack.md)
21. [Extracted architecture and entity register](examples/synthetic-claims-agent/02-extraction-and-entity-register.md)
22. [Research task plan](examples/synthetic-claims-agent/03-task-plan.md)
23. [Curated resource catalogue](examples/synthetic-claims-agent/04-resource-catalogue.yaml)
24. [Research notes](examples/synthetic-claims-agent/05-research-notes.md)
25. [Cross-reference register](examples/synthetic-claims-agent/06-cross-reference-register.yaml)
26. [Contradiction and evidence-gap register](examples/synthetic-claims-agent/07-contradiction-and-evidence-gap-register.md)
27. [Reviewer handoff](examples/synthetic-claims-agent/08-human-review-handoff.md)
28. [Human disposition and prototype test report](examples/synthetic-claims-agent/09-disposition-and-test-report.md)
29. [Provider-neutral live-model adapter design](examples/advisory-applicability-challenge/runtime_harness/provider-neutral-adapter-design.md)
30. [Provider-neutral adapter contract](examples/advisory-applicability-challenge/runtime_harness/adapter_contract.py)
31. [Adapter contract conformance tests](examples/advisory-applicability-challenge/runtime_harness/test_adapter_contract.py)
32. [Copilot SDK managed-runtime adapter](examples/advisory-applicability-challenge/runtime_harness/copilot_sdk_adapter.py)
33. [Copilot SDK adapter offline tests](examples/advisory-applicability-challenge/runtime_harness/test_copilot_sdk_adapter.py)
34. [Optional Copilot SDK dependency pin](examples/advisory-applicability-challenge/runtime_harness/copilot-sdk-requirements.txt)
35. [Live Copilot synthetic smoke runner](examples/advisory-applicability-challenge/runtime_harness/run_copilot_smoke.py)
36. [Live Copilot smoke execution record and resume gate](examples/advisory-applicability-challenge/06-live-copilot-smoke-execution-record.md)

## End-to-end flow

`supplied material` → `extraction` → `question-driven tasks` → `source research` → `cross-references` → `gaps and contradictions` → `reviewer handoff` → `human disposition`

Each artifact has a stable local identifier. IDs are prototype-local and must not be mistaken for ASTRA Record IDs, engagement artifact IDs, or UWS identifiers.

## Scenario

The example uses a wholly fictional claims-intake service, **Northstar Claims**, with a serverless AWS architecture and a generative-AI-assisted document triage function. It is intentionally designed to exercise several roadmap areas without becoming a kitchen-sink architecture:

- Cloud and serverless architecture.
- API security and object-level authorization.
- Identity, service roles, and delegated authority.
- Privacy and sensitive document handling.
- AI model, context, orchestration, tools, and lifecycle.
- Third-party dependencies and shared responsibility.
- Resilience, observability, and recovery.
- Evidence quality, contradictions, and specialist boundaries.

The fixture includes conflicting architecture descriptions and incomplete operational evidence. The contradictions are intentional test inputs, not accidental errors to be silently reconciled.

## Prototype rules

- The ASTRA Practitioner’s Manual v1.3.0 remains authoritative for methodology and terminology.
- Align, Study, Target, Review, and Analyze remain the five ASTRA phases.
- ASTRA remains a collaborative review, not an audit.
- No new RCIDs, record types, scoring model, mandatory evidence score, or reviewer qualification is introduced.
- The assistant may extract, research, compare, cross-reference, and propose questions. It may not promote its work into official ASTRA records.
- Candidate risk language is not an official Risk Finding. A human reviewer decides whether and how it becomes an Observation, Assumption, Risk Finding, Critical Action Item, Administrative To-Do, or Follow-up Question.
- If an item is accepted into ASTRA, the human applies the Manual's exact record and RCID rules. Exactly one RCID is assigned to each official record.
- Evidence character (documented, reported, observed, inferred, assumed, disputed, unknown) is not a risk score or a confidence score.
- A source's authority is claim-specific. AWS documentation describes AWS services; it does not prove the fictional tenant's configuration. OWASP describes risks; it does not prove a vulnerability exists in this fixture.
- No scanning, probing, exploitation, credential access, supplier contact, or external disclosure is performed.
- The scenario is synthetic. No customer data, real identifiers, secrets, or actual production architecture are used.

## What this prototype tests

| Roadmap capability | Demonstrated here | Not yet established |
|---|---|---|
| Resource catalogue | Nine structured, phase/lens-tagged resource records with bounded authority, version/date, and caveats | Automated freshness checks, licence review, source snapshots |
| Data contract | Seven draft JSON Schemas; nine resources, twelve cross-references, and D-01 data-category instance; schema and semantic checks are wired into CI | Schema governance, supersession graph review, and ratification |
| Playbooks | Research tasks with inputs, questions, outputs, gates, and stop conditions | Executable orchestration or agent scheduling |
| Cross-references | Twelve typed, provenance-bearing links; first-class D-01 data category; canonical supersession relationship semantics and graph checks | Complete workspace graph and live version-history evaluation |
| Tribal knowledge | Heuristic IDs linked to triggers, questions, evidence, and exceptions | Practitioner corroboration and validation |
| Multi-agent/task execution | Work is separable into independent research tasks | Parallel agent coordination, conflict resolution under concurrency |
| Offline/reproducible research | Exact source URLs, retrieval date, source versions and limits | Packaged snapshots, hashes, offline cache |
| Evidence and contradiction analysis | Claims, sources, conflicts, missing evidence, and reviewer questions | Automated source extraction and robust document parsing |
| Human disposition | Explicit accept/reject/defer/request-more-research gate | UWS integration or automated official-record submission |
| Agent safety | Untrusted-content fixture plus offline instrumented policy-boundary harness and deterministic adversarial adapter | Live LLM prompt-injection evaluation and production runtime isolation |

## Prototype completion criteria

The slice is considered end-to-end when a reviewer can:

1. Understand the fictional scope and distinguish supplied evidence from scenario assumptions.
2. Trace each extracted entity and relationship back to a specific fixture source.
3. See why each research task exists and what question it answers.
4. Follow every material external claim to a source record and relevant passage.
5. Distinguish general product guidance from evidence about the fictional deployment.
6. See contradictions and unknowns preserved rather than silently reconciled.
7. Review neutral questions and evidence requests in ASTRA phase context.
8. Record a human disposition without the assistant creating or scoring official ASTRA records.

## Maintenance

The parent field guide remains the conceptual entry point. The original YAML resource catalogue and cross-reference register remain unchanged; their JSON migration, first-class D-01 data category, and supersession semantics are committed in `schemas/examples/northstar-complete/`. GitHub Actions run #105 passed: seven schemas meta-validated, 9/9 resources, 12/12 cross-references, and 1/1 data categories passed instance validation; 14 schema/semantic tests and seven runtime policy-boundary tests passed. The adversarial scripted adapter's two prohibited side-effect calls were denied with no side effects. This harness uses deterministic test doubles, not an LLM; live model reasoning and prompt-injection resistance remain untested. The multi-agent challenge is specified but not executed.

The provider-neutral adapter architecture is now documented, but no live adapter or provider run exists. The multi-agent challenge remains unexecuted. This prototype remains a test fixture. Reusable resource records should eventually be separated from scenario-specific notes, and scenario-specific evidence must never be promoted into reusable tribal knowledge without provenance, counterexamples, and a deliberate disposition.
