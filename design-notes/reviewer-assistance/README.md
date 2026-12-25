# ASTRA Reviewer-Assistance Prototype

**Status:** Working design prototype; provisional, not ratified ASTRA methodology  
**Parent guide:** [Agent-Assisted Reviewer Field Guide](../agent-assisted-reviewer-field-guide.md)  
**Related design:** [Reviewer Competency and Analytical Lens Matrix](../reviewer-competency-and-analytical-lens-matrix.md)

## Purpose

This directory turns the field guide into a small, inspectable end-to-end example. It demonstrates how an assistant can move from supplied engagement material to research tasks, verified external references, cross-references, contradiction and evidence-gap analysis, and a human-reviewable handoff.

It is deliberately a prototype, not a production agent, complete resource library, or new ASTRA process requirement.

## Guidebook and navigation

1. [Prototype contract and scope](README.md)
2. [Synthetic engagement fixture](examples/synthetic-claims-agent/00-brief-and-fixture-manifest.md)
3. [Input evidence pack](examples/synthetic-claims-agent/01-source-pack.md)
4. [Extracted architecture and entity register](examples/synthetic-claims-agent/02-extraction-and-entity-register.md)
5. [Research task plan](examples/synthetic-claims-agent/03-task-plan.md)
6. [Curated resource catalogue](examples/synthetic-claims-agent/04-resource-catalogue.yaml)
7. [Research notes](examples/synthetic-claims-agent/05-research-notes.md)
8. [Cross-reference register](examples/synthetic-claims-agent/06-cross-reference-register.yaml)
9. [Contradiction and evidence-gap register](examples/synthetic-claims-agent/07-contradiction-and-evidence-gap-register.md)
10. [Reviewer handoff](examples/synthetic-claims-agent/08-human-review-handoff.md)
11. [Human disposition and prototype test report](examples/synthetic-claims-agent/09-disposition-and-test-report.md)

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
| Resource catalogue | Structured, phase/lens-tagged records with source class, authority, version/date, and caveats | Full schema governance, automated freshness checks, licence review |
| Playbooks | Research tasks with inputs, questions, outputs, gates, and stop conditions | Executable orchestration or agent scheduling |
| Cross-references | Typed, provenance-bearing links between components, claims, risks, and sources | Graph database, automated entity resolution |
| Tribal knowledge | Heuristic IDs linked to triggers, questions, evidence, and exceptions | Practitioner corroboration and validation |
| Multi-agent/task execution | Work is separable into independent research tasks | Parallel agent coordination, conflict resolution under concurrency |
| Offline/reproducible research | Exact source URLs, retrieval date, source versions and limits | Packaged snapshots, hashes, offline cache |
| Evidence and contradiction analysis | Claims, sources, conflicts, missing evidence, and reviewer questions | Automated source extraction and robust document parsing |
| Human disposition | Explicit accept/reject/defer/request-more-research gate | UWS integration or automated official-record submission |
| Agent safety | Untrusted-content and authorization boundaries | Adversarial test suite and runtime enforcement |

## Prototype completion criteria

The slice is considered end-to-end when a reviewer can:

1. Understand the fictional scope and distinguish supplied evidence from scenario assumptions.
2. Trace each extracted entity and relationship back to a specific fixture source.
3. See why each research task exists and what question it answers.
4. Follow every material external claim to a source record and relevant passage.
5. Distinguish general product guidance from evidence about the fictional deployment.
6. See contradictions and unknowns preserved rather than silently resolved.
7. Review neutral questions and evidence requests in ASTRA phase context.
8. Record a human disposition without the assistant creating or scoring official ASTRA records.

## Maintenance

The parent field guide remains the conceptual entry point. This prototype is a test fixture. Reusable resource records should eventually be separated from scenario-specific notes, and scenario-specific evidence must never be promoted into reusable tribal knowledge without provenance, counterexamples, and a deliberate disposition.
