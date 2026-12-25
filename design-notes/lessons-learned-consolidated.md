# ASTRA Consolidated Lessons Learned and Priorities

**Date:** 2026-12-25  
**Status:** Synthesis for review — candidate guidance only; not ratified methodology  
**Baseline:** ASTRA Practitioner’s Manual v1.2.0, current Quick Guide, existing candidate lessons, and the source notes listed below  
**Purpose:** Consolidate transferable findings from the AI Perspectives, STRATA, and RACP exercises; remove duplication; categorize the lessons; and identify a proportionate order for follow-up.

---

## 1. Executive assessment

Across the three ASTRA-related exercises, the strongest recurring theme is **evidence discipline**: a defensible finding must make clear what is asserted, what is documented, what was observed or tested, what is inferred, and what remains unknown. The source notes approach this from different directions, but they reinforce one another.

The exercises also converge on three supporting themes:

1. **Traceability and scope:** conclusions should be tied to the source, revision, environment, and behavior actually examined.
2. **Risk reasoning:** move from a condition or threat through a plausible causal path to a business consequence; do not jump from a technical gap directly to a severity or RCID.
3. **Proportionate validation and governance:** test the whole procedure when the claim depends on a procedure; consider state, recovery, and validation-tool limitations; preserve decisions and workstream boundaries without importing heavyweight engineering process into ASTRA.

The immediate actionable issue is confirmed cross-artifact drift: the Quick Guide and UWS do not consistently reflect the v1.2.0 Practitioner’s Manual. The author has resolved precedence: **the Practitioner’s Manual governs**. The Quick Guide has been rewritten to conform to it; the UWS now requires a controlled correction to match the Manual.

**Recommendation:** complete the controlled UWS reconciliation against the Manual, regression-test workbook behavior, then validate a small set of evidence and decision-recording clarifications with independent practitioners. Do not change the Manual's risk matrix, RCID taxonomy, core workflow, or record types based only on these exercises.

ASTRA remains lightweight, collaborative, business-driven, and **not an audit**. Candidate lessons should improve the quality of reasoning without turning ordinary reviews into formal assurance programs.

---

## 2. Source inventory and disposition

| Source | Findings captured | Disposition |
|---|---|---|
| AI Perspectives review | Evidence provenance and character; uncertainty; disagreement; discovery versus evaluation; decision rationale and closure; independent-practitioner calibration; Quick Guide drift | Retain as candidate practitioner guidance; use as the main source for evidence semantics and calibration |
| STRATA engineering review | L-07 through L-12: test execution, stateful testing, integrity/authenticity/freshness, traceable failure conditions, validation infrastructure, workstream boundaries | Retain as candidate guidance; transfer the reasoning, not STRATA's implementation machinery |
| RACP assessment | L-01 through L-08: design versus operational validation, revision-pinned evidence, unknown versus absent, end-to-end procedure testing, record-type discipline, recovery/degradation, resource-aware waiting, reusable assessment prompt | Retain as candidate guidance; strongest source for scope/revision discipline, ambiguity handling, recovery, and agent/automation considerations |
| lore-core verification backlog | Offline capability-ticket verification against a pinned specification; algorithm agility deferred | **Out of ASTRA scope.** Preserve as a separate lore-core project backlog item. Do not merge it into ASTRA lessons or v1.3 planning. |

The STRATA contribution is available in [PR #1](https://github.com/steve-gibbons/astra-threat-modeling-framework/pull/1). The RACP and AI Perspectives notes remain separate source records so their provenance is not lost.

### Source documents

- [AI Perspectives lessons learned](./lessons-learned-ai-perspectives.md)
- [STRATA lessons learned](https://github.com/steve-gibbons/astra-threat-modeling-framework/blob/docs/strata-lessons-learned/design-notes/lessons-learned-strata.md)
- [RACP lessons learned](https://github.com/steve-gibbons/astra-threat-modeling-framework/blob/lessons-learned/racp-assessment-2026-12-25/lessons-learned/RACP-2026-12-25.md)
- [lore-core verification backlog — separate branch, separate project](https://github.com/steve-gibbons/astra-threat-modeling-framework/blob/claude/lore-core-verification-genesis-lcivho/planned/lore-core-verification-backlog.md)
- [v1.2.0 artifact reconciliation findings](./v1.2.0-artifact-reconciliation.md)
- [Independent-practitioner calibration protocol](./practitioner-calibration-protocol.md)
- [Lessons-learned follow-up plan](./lessons-learned-follow-up-plan.md)

## 3. Consolidated categories

### C1 — Evidence character, provenance, and assurance boundaries

**Consolidated lesson:** A source citation alone does not establish the evidentiary character or strength of a statement. Distinguish participant assertions, documented requirements, observed configurations, executed tests, practitioner inferences, and unresolved unknowns. Also distinguish integrity, authenticity, and freshness: an artifact can be unchanged but unauthenticated, authentic but stale, or current but outside the scope being assessed.

**Converging source lessons:** AI Perspectives evidence provenance and uncertainty; STRATA L-07 and L-09; RACP L-01, L-02, L-03, and L-05.

**ASTRA application:**
- Continue using the existing source, source-detail, referenced-document, attendee, and meeting-context mechanisms.
- For material claims, make clear whether the support is reported, documented, observed, tested, or inferred.
- Tie evidence to the relevant system/artifact revision, date, environment, and scope where available.
- Record unknown, disputed, inaccessible, incomplete, and not-examined states explicitly.
- Do not infer absence from an empty search, failed lookup, ambiguous error, or incomplete source.
- Do not introduce numerical evidence-confidence scores or confuse evidence strength with likelihood or severity.

**Boundary:** Do not make evidence grading mandatory for every spreadsheet row. Use concise descriptions and existing fields unless a small optional vocabulary demonstrably improves interpretation.

### C2 — Risk argument and business consequence

**Consolidated lesson:** A technical observation is not automatically a risk finding. A defensible finding connects a condition or threat to an affected asset or process, a plausible causal path, and a business consequence in context.

**Converging source lessons:** AI Perspectives discovery-versus-evaluation and risk argument; RACP L-05; STRATA L-09's separation of assurance claims.

**ASTRA application:**
- Preserve the progression from discovery to threat/failure condition to consequence to risk evaluation and treatment.
- Select one best-fit RCID based on the primary business consequence, not the security mechanism or threat category.
- Explain why a missing control or uncertain condition matters in the actual operating context.
- Do not force a risk score where the evidence does not support one.
- Keep evidence confidence separate from likelihood, severity, and residual risk.

**Boundary:** No new scoring model, RCID category, or mandatory causal-analysis template is justified by these exercises.

### C3 — Validation scope, state, and complete procedures

**Consolidated lesson:** A test plan is not an executed test; a successful component call is not proof that an end-to-end procedure works; and a one-time/static check may not establish a property that depends on sequence, history, retries, recovery, or accumulated state.

**Converging source lessons:** STRATA L-07, L-08, and L-11; RACP L-01 and L-04; AI Perspectives validation and closure guidance.

**ASTRA application:**
- Distinguish design intent, documented procedure, test definition, executed test, observed result, and deployment assurance.
- When a conclusion depends on a procedure, consider preconditions, ordering, consistency, partial failures, error handling, and final state.
- Ask whether state transitions, interruption, retries, restore, or recovery materially affect the claimed control behavior.
- When relying on automated validation, establish what actually ran, what was skipped, which version/scope it covered, and whether the run completed.
- Record the limits of the validation rather than treating a green indicator or test definition as universal assurance.

**Boundary:** ASTRA does not require practitioners to execute code-level tests, stateful test suites, or audits of CI pipelines. This is a scoping and evidence-quality discipline, applied where relevant.

### C4 — Decision, treatment, and closure traceability

**Consolidated lesson:** A current status is not a complete decision record. Important transitions should preserve what was decided, by whom where known, on what evidence, and what remains unresolved. Proposed treatment, implemented treatment, verified implementation, reassessed residual risk, and authorized risk acceptance are different states.

**Converging source lessons:** AI Perspectives decision rationale and closure; STRATA L-12; RACP L-05 and L-06.

**ASTRA application:**
- Use existing record types and notes to retain the basis for material status changes.
- Do not imply that implementation alone proves effectiveness.
- Apply the Manual's exact "Closed" meaning — fully resolved, with no further action needed. The Manual does not prescribe a specific verification artifact or evidence threshold; proportionate supporting evidence remains candidate guidance, not a current mandatory requirement.
- Keep proposed, in-progress, verified, deferred, and accepted states distinct in the narrative.
- Make handoffs sufficient for another practitioner to understand what happened and what remains open.

**Boundary:** Do not create mandatory approval workflows or turn every administrative to-do into a formal verification exercise.

### C5 — Uncertainty, disagreement, and independent calibration

**Consolidated lesson:** Uncertainty and disagreement are useful assessment outputs when preserved with their sources and implications. A method should also be tested with readers who did not author it, to identify ambiguity and inconsistent interpretation.

**Converging source lessons:** AI Perspectives uncertainty, disagreement, and calibration; RACP L-03 and L-05; STRATA L-12.

**ASTRA application:**
- Use existing Observation, Assumption, Follow-up, and Risk Finding records to preserve competing interpretations.
- Record the source or role behind each material interpretation and what evidence or decision would resolve the difference.
- Do not manufacture consensus or promote an assumption into fact.
- Run a small independent-practitioner calibration exercise against the current Manual, Quick Guide, and representative examples; compare reasoning and ambiguity, not merely label agreement.

**Boundary:** Independent review is a validation technique, not a mandatory step in every ASTRA engagement.

### C6 — Resilience, recovery, and graceful degradation

**Consolidated lesson:** Architecture risk includes what happens when supporting components are unavailable, stale, partially restored, inconsistent, or deliberately disabled. Recovery paths can reintroduce stale authority or state.

**Converging source lessons:** RACP L-06; STRATA L-08 and L-11; AI Perspectives treatment and closure reasoning.

**ASTRA application:**
- Ask what continues, what stops, and what fails closed when dependencies or supporting controls are unavailable.
- Examine interruption, retry, restoration, reactivation, and partial-failure paths where they materially affect business outcomes.
- Consider whether restored backups can reintroduce stale configuration, authority, or trust state.
- State whether the primary business mission can continue safely when optional coordination or validation components fail.

**Boundary:** Do not add a generic resilience checklist to every review. Apply the prompts to relevant dependencies and consequences.

### C7 — Resource-aware automation and workstream governance

**Consolidated lesson:** Automation and parallel work need bounded behavior and durable context. Repeated polling, duplicate agents, unbounded waits, or unclear handoffs can create operational load and confuse proposed work with verified outcomes.

**Converging source lessons:** RACP L-07; STRATA L-10 and L-12.

**ASTRA application:**
- Where agents or automation are in scope, consider event-driven notification first; otherwise use bounded, decaying polling, jitter, host retry guidance, conditional requests, and stop conditions.
- Avoid duplicate pollers and distinguish condition polling from retries after failed requests.
- Keep experiments, decisions, evidence, and workstream status distinguishable when they have different scope or ownership.
- Record material decisions and handoffs in the authoritative project or engagement record.

**Boundary:** This is not a proposal for ASTRA to become a scheduler, workflow engine, or project-management system. Structured failure registers are optional and justified only when they reduce ambiguity in a substantial or repeatable set of conditions.

### C8 — Reusable assessment framing

**Consolidated lesson:** A compact, repeatable prompt can help organize an assessment, but cannot replace source inspection, stakeholder engagement, practitioner judgment, or operational validation.

**Source:** RACP L-08.

**ASTRA application:** Retain the Shostack four-question structure — what are we building, what can go wrong, what are we going to do about it, and did we do a good enough job — with STRIDE and LINDDUN as complementary lenses where relevant. Use ASTRA's existing records and RCID model; do not force every threat category onto every component.

**Boundary:** Treat the prompt as a starting aid, not a required methodology step or a substitute for the Practitioner Manual.

---

## 4. Priority and recommended sequence

Priority here means **order of ASTRA follow-up**, not a security severity rating.

| Priority | Work item | Why now | Proposed disposition |
|---|---|---|---|
| **P0 — Correct confirmed drift** | Reconcile the UWS to the v1.2.0 Practitioner’s Manual | The author has confirmed that the Manual governs. The Quick Guide has been rewritten; legacy workbook lookup values, status options, and Timeline semantics remain inconsistent. | Correct the UWS to the Manual, preserving formulas and behavior; then run workbook regression checks. |
| **P1 — Validate core evidence guidance** | Test C1, C2, and C4 with independent practitioners | These themes affect whether findings are understandable, supportable, and actionable across all assessment types. | Run a small calibration exercise; identify whether concise examples or wording changes are enough. |
| **P1 — Clarify assurance boundaries** | Add examples distinguishing planned, documented, observed, tested, and operationally validated states | Repeated across all three assessment exercises; prevents overclaiming and false closure. | Prefer examples and short guidance over a mandatory evidence taxonomy or new fields. |
| **P2 — Add targeted validation prompts** | Apply C3 and C6 to relevant scenarios | Stateful behavior, complete procedures, recovery, and degraded operation matter for some architectures but not every review. | Add concise optional prompts/examples only if calibration shows they are useful. |
| **P2 — Improve practitioner consistency** | Conduct independent-reader calibration | Tests whether written guidance is usable without the author's explanation. | Use a small shared scenario set; compare rationale and ambiguous wording. |
| **P3 — Optional advanced practices** | C7 structured failure registers, automation/polling guidance, and C8 reusable prompt | Useful for complex, automated, or multi-workstream engagements, but not universal. | Keep optional; publish as supporting practice notes only when there is a demonstrated audience need. |

### P0 artifact reconciliation: current findings and next steps

Baseline inspection has confirmed that the Quick Guide, Manual, and actual UWS are materially out of sync. The UWS Main worksheet headers match the Manual, but the UWS reference tables retain older RCID labels and include additional status values; its sample rows also contain record prefixes not explained by the Manual. The Quick Guide has stale field labels and option descriptions.

The visible UWS XML values, representative rows, Main worksheet formulas, and Main worksheet data-validation rules have been inspected. Cost is whole-number validated; Timeline and Due Date are date-validated; Source and Accountable Owner use named lists; Inherent Risk and Residual Risk are formula-derived from lookup tables. Other risk fields have reference values but no Main-sheet list validation. Named-range definitions, complete cell-format semantics, and cross-application compatibility still require a deeper pass.

The author has confirmed that the Practitioner’s Manual governs. The Quick Guide has been rewritten accordingly. One internal Manual inconsistency remains: Section 6.2 says every record must receive an RCID, while Section 7.1 makes RCID optional for Critical Action Items unless escalated. The Quick Guide flags this conflict; authorial clarification is needed before finalizing RCID enforcement. The remaining P0 work is to reconcile the UWS to the Manual and preserve AR- and I- sample prefixes as legacy/sample data until their meaning is established. Detailed evidence and the correction sequence are in [the artifact reconciliation note](./v1.2.0-artifact-reconciliation.md).

Next steps:
1. Reconcile the UWS to the Manual, preserving formulas, named ranges, and existing workbook behavior where possible.
2. Inspect and correct the Timeline date-validation/duration mismatch and verify Cost semantics.
3. Run workbook regression checks for lookup values, formulas, conditional formatting, the risk matrix, residual-risk mapping, and representative records.
4. Re-run the independent-practitioner calibration against the reconciled artifacts.

The Quick Guide has been updated on this branch. The Practitioner’s Manual and canonical UWS remain unchanged.

## 5. What should not change on this evidence

The combined exercises do **not** justify:

- A new risk matrix, evidence-confidence score, or numeric confidence model.
- Changes to the RCID taxonomy.
- New ASTRA record types for evidence, disagreement, failure conditions, or workstreams.
- Mandatory independent reviewers, formal test execution, code-level testing, or toolchain audits in every engagement.
- A mandatory evidence grading field for every record.
- A separate failure registry for ordinary reviews.
- A new scheduler, polling engine, or workflow-management capability in ASTRA.
- Importing lore-core's offline ticket-verification requirement or algorithm-agility backlog into ASTRA.
- Treating an absent test result as proof of failure, or a narrow successful test as proof of broad control effectiveness.

Improve the use and interpretation of the existing ASTRA structures before adding new ones.

---

## 6. Proposed acceptance criteria for the next refinement

A follow-up refinement should proceed only if it can demonstrate all of the following:

1. A practitioner unfamiliar with the author can distinguish assertion, documentation, observation, test execution, inference, and unknown from the guidance.
2. A practitioner can trace a material risk from condition through plausible consequence to its best-fit RCID without confusing threat category, evidence strength, likelihood, or severity.
3. A practitioner can describe what "verified" means for a material closure without assuming that a proposed or implemented treatment is necessarily effective.
4. The Quick Guide agrees with the Manual, and the UWS's terminology, lookup values, and field behavior conform to the Manual.
5. Any new field, vocabulary, or work product materially improves interpretation enough to justify its added burden.
6. The normal ASTRA engagement remains lightweight and compatible with its practical 2–4 hour review objective.

If examples and clearer wording meet these criteria, do not add a new field or process.

---

## 7. Provenance and status

This document is a synthesis, not a replacement for the source notes. It consolidates overlapping concepts while retaining the original source records for detail and attribution. The source lesson identifiers are not a ratification sequence and do not imply approval.

**Current disposition:**
- Consolidated categories C1–C8: candidate guidance.
- P0 artifact reconciliation: Manual precedence confirmed; Quick Guide rewritten; workbook formulas, data validation, named ranges, and lookup dependencies inspected. The Manual's RCID assignment inconsistency, UWS correction, full cell-format/cross-application review, and regression checks remain pending.
- P1 calibration and wording refinement: protocol and six scenarios drafted; independent responses have not been collected.
- ASTRA Practitioner’s Manual, questionnaires, risk matrix, record types, RCID taxonomy, and UWS schema: unchanged by this work. The Quick Guide has been updated on this branch.
- lore-core verification backlog: remains separate from ASTRA.

**No change to ASTRA's normative methodology is authorized by this synthesis.**
