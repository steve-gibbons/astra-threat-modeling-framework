# ASTRA Lessons-Learned Follow-up Plan

**Branch:** `consolidation/lessons-learned-2026-12-25`  
**Status:** Active working plan; proposed documentation corrections are on this branch, not merged  
**Last updated:** 2026-12-25

## Objective

Convert the consolidated candidate lessons into the smallest useful set of validated practitioner guidance and reconciled artifacts, while preserving ASTRA's lightweight, collaborative, non-audit character.

## Work completed

- [x] Consolidate AI Perspectives, STRATA, and RACP lessons into categories C1–C8.
- [x] Rank follow-up work P0–P3.
- [x] Read current Manual v1.2.0 and Quick Guide on `main`.
- [x] Retrieve and inspect the UWS workbook's visible XML values and representative sample rows.
- [x] Confirm root-level and template UWS files resolve to the same blob.
- [x] Inspect Unified Tracking formulas, data validation, named ranges, and lookup-table dependencies.
- [x] Document cross-artifact drift in `v1.2.0-artifact-reconciliation.md`.
- [x] Prepare an independent-practitioner calibration protocol and six scenario cards.
- [x] Correct the AI Perspectives note's inaccurate description of the Manual's Closed status.
- [x] Record the author's precedence decision: the Practitioner’s Manual governs the Quick Guide and UWS.
- [x] Rewrite the Quick Guide to use Manual v1.2.0 terminology and definitions, disclose known workbook conflicts, and flag the Manual's internal RCID requirement conflict.
- [x] Run static Quick Guide consistency checks against the Manual: all 13 RCIDs, six statuses, six risk levels/matrix, treatment strategies, six record types, and the RCID conflict flag are present; the stale Closed definition is absent.

## P0 — Artifact reconciliation

| Task | Status | Notes |
|---|---|---|
| Compare primary worksheet headers to Manual | Complete | The field groupings align; the workbook tab is named Unified Tracking while the Manual calls it Main. |
| Compare RCID values | Complete | Manual defines 13 categories plus an Unclassified follow-up fallback; UWS retains older labels. |
| Compare status values | Complete | Manual defines six; UWS lookup also contains Not Started and Blocked, which are not Manual statuses. |
| Compare scoring and remediation fields | Complete | Quick Guide was materially stale; UWS lookup values and date/number validation need reconciliation. |
| Compare sample record prefixes | Complete | UWS sample includes AR- and I- prefixes not defined by the Manual. |
| Inspect formulas and data validation | Complete | 132 formulas use RiskTable and ResidualRiskTable. Four validations cover Cost, Timeline, Due Date, Source, and Accountable Owner. |
| Inspect named ranges and lookup dependencies | Complete | Sources, Assignees, Attendees, Documents, Others and relevant lookup tables identified. |
| Record artifact authority | Complete | Manual v1.2.0 governs. Conflicting UWS values are defects/legacy data, not alternate ASTRA definitions. |
| Rewrite Quick Guide to Manual authority | Complete | Updated guide flags workbook conflicts, avoids unsupported categorical scales, and identifies the Manual's internal RCID requirement conflict between Sections 6.2 and 7.1. |
| Inspect full cell-format semantics and cross-application compatibility | Pending | LET/VSTACK dynamic-array formulas are present; cell-format behavior and compatibility still need testing. |
| Reconcile UWS to Manual | Pending implementation | Update RCID/status/reference values and dependent formulas while preserving workbook structure; verify Cost and Timeline semantics. Manual's internal RCID rule conflict needs authorial clarification. |
| Resolve AR-/I- sample prefix semantics | Pending | Preserve as legacy/sample data until source meaning is established; do not create new record types. |
| Regression check | Not started | Validate formulas, named ranges, validation, conditional formatting, risk matrix, residual-risk mapping, and representative records. |

Detailed findings: [v1.2.0 artifact reconciliation](./v1.2.0-artifact-reconciliation.md).

### Controlled UWS correction sequence

1. Clarify the Manual's conflicting RCID assignment instructions for Critical Action Items before finalizing RCID enforcement in the UWS.
2. Inspect remaining workbook formatting, formula dependencies, and cross-application behavior.
3. Align the RCID lookup to the Manual's 13 categories; retain Unclassified only as the Manual's stated fallback and flag it for follow-up.
4. Align the Status lookup to the Manual's six statuses; remove Not Started and Blocked as workflow alternatives.
5. Align residual-risk outputs to the Manual's six risk-rating levels; remove legacy Informational where it conflicts.
6. Review Difficulty and Mitigation Effectiveness reference values. The Manual does not prescribe categorical choices for these fields; do not present workbook-only scales as Manual requirements.
7. Resolve the Timeline mismatch: the Manual describes an estimated implementation duration, while the workbook currently applies date validation. Confirm the intended cell semantics and formatting before changing the workbook.
8. Retain numeric Cost entry only if it represents the Manual's rough financial/resource estimate; document units or assumptions rather than inventing a category scale.
9. Preserve the matrix, formulas, named ranges, sample data provenance, and sheet structure where possible. Test every dependent calculation after lookup changes.
10. Keep AR-/I- sample records unchanged until their intended meanings are established; do not reclassify them by guesswork.
11. After workbook reconciliation, make the Quick Guide's version-alignment note reflect the verified state and run independent-practitioner calibration.

## P1 — Evidence and decision guidance

| Task | Status | Notes |
|---|---|---|
| Draft independent-practitioner protocol | Complete | Six scenarios; 45–60 minutes; no expected answers shown in participant pack. |
| Collect independent responses | Pending external participants | Assistant self-review is not independent calibration. |
| Analyze divergences | Pending responses | Classify as wording gap, example gap, cross-artifact drift, methodology gap, or participant knowledge gap. |
| Decide minimal wording/example changes | Pending responses | Prefer clarification over new fields or record types. |
| Revisit closure guidance | Candidate | Manual says “Fully resolved. No further action needed”; verification evidence is not an explicit current requirement. |

Protocol: [independent-practitioner calibration](./practitioner-calibration-protocol.md).

## P2 — Targeted optional guidance

Deferred until P1 findings show a real need:
- End-to-end and stateful validation prompts.
- Recovery, restoration, and graceful-degradation prompts.
- Short worked examples for evidence character and risk argument.

No universal testing checklist is proposed.

## P3 — Optional supporting practices

Deferred:
- Resource-aware polling and automation guidance.
- Reusable Shostack four-question assessment prompt.
- Structured failure-register guidance for complex engagements only.

These remain supporting practices, not ASTRA core workflow requirements.

## Guardrails

- The Practitioner’s Manual governs. Do not change it merely to accommodate conflicting workbook or Quick Guide content.
- Do not change the risk matrix, RCID taxonomy, or record types based solely on calibration results.
- Do not add numerical evidence-confidence scores.
- Do not make independent review, code testing, or formal evidence grading mandatory in every engagement.
- Keep the standard ASTRA review lightweight and consistent with its practical 2–4 hour objective.
- Keep lore-core verification work separate from ASTRA.
- Do not merge this branch without review and explicit authorization.

## Current execution state

The authority decision is resolved and the Quick Guide has been rewritten. The Manual itself has an unresolved RCID requirement conflict: Section 6.2 says every record gets an RCID, while Section 7.1 makes RCID optional for Critical Action Items. The UWS correction must not silently settle that Manual-level conflict. The next autonomous work is the controlled UWS reconciliation and its regression checks. The Manual itself remains unchanged. Independent calibration still requires actual independent practitioners; do not fabricate results or substitute this assistant's own review.
