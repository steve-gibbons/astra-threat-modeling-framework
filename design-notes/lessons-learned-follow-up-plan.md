# ASTRA Lessons-Learned Follow-up Plan

**Branch:** `main` (PR #2 merged 2026-12-25; post-merge follow-up)  
**Status:** Active post-merge execution plan; Practitioner’s Manual and Quick Guide updates are integrated; UWS reconciliation and regression remain pending  
**Last updated:** 2026-12-25

## Release version

The author selected **1.3.0** as the target release version. The change is additive and narrowly scoped; it does not warrant a 2.0.0 major release. Treat 1.3.0 as a candidate until the UWS is reconciled and regression-tested.

## Objective

Convert the consolidated candidate lessons into the smallest useful set of validated practitioner guidance and reconciled artifacts, while preserving ASTRA's lightweight, collaborative, non-audit character.

## Work completed

- [x] Consolidate AI Perspectives, STRATA, and RACP lessons into categories C1–C8.
- [x] Rank follow-up work P0–P3.
- [x] Read Manual v1.2.0 and Quick Guide on `main`; prepared v1.3.0 updates on this branch.
- [x] Retrieve and inspect the UWS workbook's visible XML values and representative sample rows.
- [x] Confirm root-level and template UWS files resolve to the same blob.
- [x] Inspect Unified Tracking formulas, data validation, named ranges, and lookup-table dependencies.
- [x] Document cross-artifact drift in `v1.3.0-artifact-reconciliation.md`.
- [x] Prepare an independent-practitioner calibration protocol and six scenario cards.
- [x] Correct the AI Perspectives note's inaccurate description of the Manual's Closed status.
- [x] Record the author's precedence decision: the Practitioner’s Manual governs the Quick Guide and UWS.
- [x] Update the Manual and Quick Guide to define Review Completion / Information Gap for otherwise uncategorized Critical Action Items.
- [x] Run static Quick Guide consistency checks against the Manual: RCID taxonomy, six statuses, six risk levels/matrix, treatment strategies, six record types, and the dedicated AI fallback rule are present; the stale Closed definition is absent.
- [x] Redesign the participant exercise for lower burden: one structured response row per scenario, short selections/phrases, optional rationale, and facilitator-owned analysis.
- [x] Add a reusable six-scenario response-template CSV; it is a calibration aid, not a new UWS field set or ASTRA workflow.
- [x] Reduce the proposed participant time target from 45–60 to 30–40 minutes; mark it explicitly as unpiloted.

## P0 — Artifact reconciliation

| Task | Status | Notes |
|---|---|---|
| Compare primary worksheet headers to Manual | Complete | The field groupings align; the workbook tab is named Unified Tracking while the Manual calls it Main. |
| Compare RCID values | Complete | Manual defines 13 impact domains plus Review Completion / Information Gap for otherwise uncategorized AI records; UWS retains older labels and lacks the new category. |
| Compare status values | Complete | Manual defines six; UWS lookup also contains Not Started and Blocked, which are not Manual statuses. |
| Compare scoring and remediation fields | Complete | Quick Guide was materially stale; UWS lookup values and date/number validation need reconciliation. |
| Compare sample record prefixes | Complete | UWS sample includes AR- and I- prefixes not defined by the Manual. |
| Inspect formulas and data validation | Complete | 132 formulas use RiskTable and ResidualRiskTable. Four validations cover Cost, Timeline, Due Date, Source, and Accountable Owner. |
| Inspect named ranges and lookup dependencies | Complete | Sources, Assignees, Attendees, Documents, Others and relevant lookup tables identified. |
| Record artifact authority | Complete | Manual v1.3.0 governs. Conflicting UWS values are defects/legacy data, not alternate ASTRA definitions. |
| Rewrite Quick Guide to Manual authority | Complete | Updated guide reflects the Manual's dedicated Review Completion / Information Gap RCID for otherwise uncategorized Critical Action Items. |
| Inspect full cell-format semantics and cross-application compatibility | Pending | LET/VSTACK dynamic-array formulas are present; cell-format behavior and compatibility still need testing. |
| Reconcile UWS to Manual | Pending implementation | Add the dedicated AI RCID, align all 14 RCID entries and Unclassified handling, update statuses/reference values, and preserve dependent formulas; verify Cost and Timeline semantics. |
| Resolve AR-/I- sample prefix semantics | Pending | Preserve as legacy/sample data until source meaning is established; do not create new record types. |
| Regression check | Not started | Validate formulas, named ranges, validation, conditional formatting, risk matrix, residual-risk mapping, and representative records. |

Detailed findings: [v1.3.0 artifact reconciliation](./v1.3.0-artifact-reconciliation.md).

### Controlled UWS correction sequence

1. Add Review Completion / Information Gap to the UWS RCID lookup and ensure Unclassified remains the fallback for non-AI records.
2. Inspect remaining workbook formatting, formula dependencies, and cross-application behavior.
3. Align the RCID lookup to the Manual's 14 categories; reserve Review Completion / Information Gap for otherwise uncategorized AI records and retain Unclassified for other records needing follow-up.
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
| Draft independent-practitioner protocol | Complete | Six scenarios; now structured for a 30–40 minute target; time target awaits pilot. |
| Prepare participant response template | Complete | One response row per scenario; concise selections and short phrases; optional rationale. |
| Pilot participant burden | Pending | Record actual elapsed time and friction before inviting external participants. |
| Collect independent responses | Pending external participants | Assistant self-review is not independent calibration. |
| Analyze divergences | Pending responses | Classify as wording gap, example gap, cross-artifact drift, methodology gap, or participant knowledge gap. |
| Decide minimal wording/example changes | Pending responses | Prefer clarification over new fields or record types. |
| Revisit closure guidance | Candidate | Manual says “Fully resolved. No further action needed”; verification evidence is not an explicit current requirement. |

Protocol: [independent-practitioner calibration](./practitioner-calibration-protocol.md).  
Participant response template: [calibration response template](./practitioner-calibration-response-template.csv).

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
- Structured failure-register guidance for complex engagements.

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

PR #2 merged the Manual, Quick Guide, reconciliation findings, calibration protocol, and this follow-up plan into `main` on 2026-12-25. The precedence decision and RCID rule are aligned: every record receives exactly one RCID, and otherwise uncategorized Critical Action Items use Review Completion / Information Gap.

**Execution update (2026-12-25):** PR #1 merged the STRATA candidate lessons note. PR #5 superseded the stale-base PR #3 and merged the emerging-technology profiles, AI architecture assessment, CVE/CWE research plan, exercise-adapter note, questionnaire updates, and README links. PR #6 aligned the independent-practitioner calibration protocol to Manual v1.3.0 and explicitly gated participant sessions on UWS reconciliation and regression. PR #8 separated the participant-facing scenario pack from the facilitator protocol and rubric, so independent participants can receive a clean handout. PR #3 was closed as superseded. These merges add candidate guidance only; they do not ratify it or authorize release.

**Calibration burden reduction (2026-12-25):** The participant pack now targets 30–40 minutes, uses one structured response row per scenario, limits free text to one useful follow-up/evidence request, makes rationale optional, and leaves comparison, issue classification, and recommendations to the facilitator. A CSV response template is supplied. This target is unpiloted and must not be represented as measured. No external participants have completed calibration.

The next substantive work is to reconcile the canonical UWS lookup and dependent workbook behavior, then run regression checks. Only after that gate should the streamlined calibration be piloted and independent participants invited. Do not fabricate results or substitute this assistant's own review.
