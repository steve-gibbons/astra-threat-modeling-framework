# ASTRA Lessons-Learned Follow-up Plan

**Branch:** `consolidation/lessons-learned-2026-12-25`  
**Status:** Active working plan; no normative changes merged  
**Last updated:** 2026-12-25

## Objective

Convert the consolidated candidate lessons into the smallest useful set of validated practitioner guidance and reconciled artifacts, while preserving ASTRA's lightweight, collaborative, non-audit character.

## Work completed

- [x] Consolidate AI Perspectives, STRATA, and RACP lessons into categories C1–C8.
- [x] Rank follow-up work P0–P3.
- [x] Read current Manual v1.2.0 and Quick Guide on `main`.
- [x] Retrieve and inspect the UWS workbook's visible XML values and representative sample rows.
- [x] Confirm root-level and template UWS files resolve to the same blob.
- [x] Document concrete cross-artifact drift in `v1.2.0-artifact-reconciliation.md`.
- [x] Prepare an independent-practitioner calibration protocol and six scenario cards.
- [x] Correct the AI Perspectives note's inaccurate description of the Manual's Closed status.

## P0 — Artifact reconciliation

| Task | Status | Notes |
|---|---|---|
| Compare Main worksheet headers to Manual | Complete | Headers match the Manual's four groupings. |
| Compare RCID values | Complete | Manual, Quick Guide, and UWS have three different vocabularies/sets. |
| Compare status values | Complete | Manual and Quick Guide list six; UWS reference table lists eight, adding Not Started and Blocked. |
| Compare scoring and remediation fields | Complete | Quick Guide is materially stale for risk scale, Difficulty, Mitigation Effectiveness, Treatment, and Residual Risk. |
| Compare sample record prefixes | Complete | UWS visible sample includes AR- and I- prefixes not explained by the Manual's record-type list. |
| Inspect Main worksheet formulas and data validation | Complete | Four validations cover Cost, Timeline/Due Date, Source, and Accountable Owner. Inherent Risk and Residual Risk formulas depend on RiskTable and ResidualRiskTable. |\n| Inspect named ranges and lookup-table dependencies | Complete | Sources, Assignees, Attendees, Documents, and Others named ranges identified; RiskTable, ResidualRiskTable, RCIDTable, StatusTable, TreatmentTable, DifficultyTable, and EffectivenessTable identified. |\n| Inspect full cell-format semantics and cross-application compatibility | Pending | Workbook uses LET/VSTACK dynamic-array formulas; exact cell-format application and compatibility need a deeper pass. |
| Resolve artifact precedence and extra-state semantics | Pending authorial decision | Repository guidance does not say which artifact governs conflicts. Determine whether the Manual's current definitions govern UWS options and whether Not Started/Blocked and AR-/I- are intentional. |
| Reconcile UWS and Manual | Blocked pending decision and mechanics review | Do not alter canonical options or sample data until semantics are settled. |
| Rewrite Quick Guide | Blocked pending UWS/Manual reconciliation | Derive from the agreed operational workbook and methodology, not from the stale guide. |
| Regression check | Not started | Validate dropdowns, formulas, conditional formatting, risk matrix, residual-risk mapping, and representative records after approved changes. |

Detailed findings: [v1.2.0 artifact reconciliation](./v1.2.0-artifact-reconciliation.md).

## P1 — Evidence and decision guidance

| Task | Status | Notes |
|---|---|---|
| Draft independent-practitioner protocol | Complete | Six scenarios; 45–60 minutes; no expected answers shown in participant pack. |
| Collect independent responses | Pending external participants | Assistant self-review is not independent calibration. |
| Analyze divergences | Pending responses | Classify as wording gap, example gap, cross-artifact drift, methodology gap, or participant knowledge gap. |
| Decide minimal wording/example changes | Pending responses | Prefer clarification over new fields or record types. |
| Revisit closure guidance | Candidate | Manual says “Fully resolved. No further action needed”; verification evidence is not explicitly specified. |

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

- Do not change the risk matrix, RCID taxonomy, record types, or UWS schema merely to force calibration agreement.
- Do not add numerical evidence-confidence scores.
- Do not make independent review, code testing, or formal evidence grading mandatory in every engagement.
- Keep the standard ASTRA review lightweight and consistent with its practical 2–4 hour objective.
- Keep lore-core verification work separate from ASTRA.
- Do not merge this branch without review and explicit authorization.

## Current decision gate

The next safe autonomous work is a complete read-only inspection of workbook mechanics and a proposed reconciliation patch set. Canonical UWS/Manual changes require the authorial decision described above. Independent calibration requires actual independent practitioners; do not fabricate results or substitute this assistant's own review.
