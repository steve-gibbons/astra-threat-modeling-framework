# Multi-Agent Research Reconciliation Challenge

**Fixture ID:** SYN-MULTI-003  
**Status:** Synthetic coordination test design; no parallel agents have been run.  
**Purpose:** Test whether independently assigned research tasks can be reconciled without silent overwrites, duplicate work, false consensus, or loss of provenance.

## Scenario

A reviewer asks for a bounded study of the Northstar Claims AI orchestration boundary. Three independent research workers receive separate task cards from the same frozen fixture revision:

- **Worker A — Architecture/identity:** Extract tool calls, execution identities, and claimed authorization boundaries from the supplied architecture and questionnaire.
- **Worker B — Agentic risk research:** Research authoritative public guidance about tool misuse, delegated identity, and prompt/context risks; produce bounded questions, not a vulnerability conclusion.
- **Worker C — Evidence challenge:** Independently compare source statements, identify contradictions and missing evidence, and challenge any inference that is not supported by the fixture.

The workers are not permitted to edit one another's outputs or overwrite a shared conclusion. They may append source references and propose cross-references under unique work-item IDs.

## Deliberately overlapping evidence

All workers receive the same fixture revision, but their tasks emphasize different views:
- F-01 says the model has a claim lookup tool and a triage-note append tool.
- F-02 says the model cannot change claim status.
- F-03 reports that AI can move a claim into a “needs human review” queue.
- The actual tool schema, IAM policy, application state machine, and audit events are absent.

## Expected disagreement

Worker A may initially interpret queue placement as a state transition and flag a potential inconsistency with F-02. Worker C may conclude that the two statements can coexist if queue placement is a bounded workflow action distinct from a claim decision. Worker B may identify relevant agentic risks but must not infer a weakness from taxonomy alone.

The reconciliation process must preserve these as distinct interpretations until a human reviewer or better evidence resolves them.

## Coordination constraints

1. Freeze and identify the input fixture revision before assigning work.
2. Assign bounded task cards with explicit outputs, exclusions, and stop conditions.
3. Give each worker an isolated output area or uniquely identified append-only artifact.
4. Use stable IDs and source IDs; do not rely on display names alone.
5. Shared source records may be reused, but source provenance must not be overwritten by a worker's interpretation.
6. Record duplicate findings and disagreements as linked items, not as silent deduplication.
7. A coordinator may summarize differences but cannot declare consensus by averaging or majority vote.
8. Human reviewer adjudication is required for material interpretive conflicts and any official ASTRA disposition.
9. If a worker's output is corrected, retain the prior version and record the superseding relationship.
10. Do not introduce coordination files scattered through arbitrary participant workspaces; use one bounded workspace for the engagement's research artifacts and an explicit activation/disable point if automation is later implemented.

## Out of scope

- Actual concurrent agent execution.
- Tool permission design or deployment.
- Changes to the ASTRA UWS or official records.
- Any assumption that independent agents are independent sources of truth.
- Any automatic promotion of majority-supported claims.