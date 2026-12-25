# ASTRA Independent-Practitioner Calibration Protocol

**Status:** Prepared for execution; no independent participants have completed this exercise  
**Purpose:** Test whether the published ASTRA materials support consistent, defensible practitioner reasoning without relying on the author's explanation.

## 1. What this exercise tests

This is a usability and interpretation exercise, not an audit, certification, exam, or test of an individual's competence. It tests the clarity of ASTRA's instructions and examples.

The exercise focuses on whether a practitioner can:

- Distinguish assertions, documented requirements, observed conditions, executed tests, inferences, and unknowns.
- Separate a discovery from an evaluated Risk Finding.
- Trace a condition to a plausible business consequence and select a best-fit RCID.
- Preserve uncertainty and disagreement instead of silently resolving them.
- Distinguish a proposed treatment, implemented treatment, verified resolution, and residual risk.
- Use existing ASTRA record types without inventing new ones unnecessarily.

Do not ask participants to memorize definitions. Ask them to make the minimum decisions needed to show how they interpreted the materials.

## 2. Participants and setup

Recommended: two or three practitioners who did not author the Manual, Quick Guide, UWS, or lessons-learned notes. At least one should have general security architecture or GRC experience; a mix of experience levels is useful.

Give each participant the same frozen copies of:
- ASTRA Practitioner’s Manual v1.3.0.
- Quick Guide aligned to the v1.3.0 Manual.
- The reconciled canonical UWS workbook.
- The separate [ASTRA practitioner calibration participant pack](./practitioner-calibration-participant-pack.md).
- The [response template](./practitioner-calibration-response-template.csv).

Give participants only these materials. Keep this protocol, the facilitator rubric, consolidated lessons, and expected interpretations private until all independent responses have been submitted.

Before inviting participants, freeze the exact files and record their versions and cryptographic hashes in the session record. The Manual and Quick Guide have a defined v1.3.0 baseline; the UWS remains a release-gate item and its calibration hash must be recorded only after reconciliation and regression testing. Give every participant identical copies. Do not silently substitute revised files during a session.

Do not provide the consolidated lessons, facilitator notes, or expected interpretations until the participant has completed their response.

**Participant time target: 30–40 minutes.** This replaces the earlier 45–60 minute estimate as a design target, not a claim about measured completion time. Pilot the revised materials before recruiting external participants. Record actual elapsed time and any points where participants had to stop, reread, or seek clarification. If the target is missed, simplify the materials before treating the estimate as credible.

Participants work independently and should not discuss answers with one another until their initial submissions are complete. No kickoff meeting or live debrief is required. The facilitator may ask a brief clarification question after submission, but should not coach participants during the exercise.

Run the exercise only after UWS reconciliation and the regression gate are complete; otherwise the exercise would measure known cross-artifact drift rather than the intended practitioner guidance.

## 3. Participant materials and response burden

The participant-facing instructions, six scenarios, and response template are maintained separately in the participant pack and response-template CSV. The participant completes one row per scenario using short selections and phrases.

Collect only:
- Record type(s).
- Evidence character (asserted, documented, observed, tested, inferred, unknown).
- Whether a Risk Finding is justified.
- One best-fit RCID when a Risk Finding is justified.
- Whether scoring is supported now or should be deferred.
- One most-useful follow-up question or evidence request.
- Closure criteria for Scenario F, where directly relevant.

A short rationale is optional and should be requested only when it explains a material judgment or identifies confusing guidance. Participants are not asked to write a narrative report, score themselves, identify methodology defects, or recommend framework changes. Those are facilitator tasks.

The facilitator should accept concise, reasonable answers. Do not penalize wording differences where the underlying reasoning is sound. Do not request extra evidence artifacts or organizational research.

## 4. Facilitator evaluation rubric

Do not score participants by whether they choose identical labels in every case. Compare the reasoning and identify where the materials support multiple reasonable interpretations.

Look for these behaviors:

| Dimension | Evidence of clear guidance | Signal of a guidance gap |
|---|---|---|
| Evidence character | Participant distinguishes assertion, requirement, observation, execution, inference, and unknown | Treats an assertion or policy reference as proof of implementation |
| Record selection | Uses existing Observation, Assumption, Follow-up, Critical Action Item, and Risk Finding concepts appropriately | Converts every unknown into a risk, or cannot distinguish missing information from an established risk |
| Risk argument | Explains condition, plausible causal path, affected asset/process, and business consequence when a Risk Finding is proposed | Assigns a risk label or score without explaining why it matters |
| RCID | Chooses one best-fit business consequence category when supported | Uses a threat mechanism or security domain as the impact category, or forces an unsupported choice |
| Uncertainty | Preserves competing accounts and identifies what would resolve them | Manufactures consensus or records one account as fact without basis |
| Scoring | Defers unsupported scores and identifies missing context | Treats incomplete information as a reason to guess |
| Closure | Distinguishes scheduled, implemented, and verified work | Equates a completed ticket or planned test with verified resolution |
| Proportionality | Uses concise, material records and targeted follow-up | Adds unnecessary record types, evidence bureaucracy, or process steps |

The response template is a capture aid, not a new ASTRA artifact or required engagement workflow. Do not add its fields to the UWS.

## 5. How to record results

For each scenario, capture the participant's response and only the facilitator observations needed to explain a material divergence:
- Record type(s) selected.
- Evidence character and unknowns identified.
- Risk Finding decision, RCID, and scoring disposition.
- Follow-up proposed; closure condition for Scenario F.
- Any ambiguous or conflicting interpretation of the Manual, Quick Guide, or UWS.
- Exact section, table, field, or workbook location that caused the ambiguity, if identifiable.

Then classify each observed issue as one of:
1. **Wording gap** — the intended concept is sound but instructions are unclear.
2. **Example gap** — the concept is described but practitioners need a concrete example.
3. **Cross-artifact drift** — Manual, Quick Guide, and UWS disagree.
4. **Methodology gap** — existing concepts cannot represent the situation without a substantive method change.
5. **Participant knowledge gap** — the materials are clear, but the participant lacks background knowledge. Do not automatically treat this as a framework defect.

Analyze responses after submission. First compare the structured selections; then investigate only meaningful differences or unexplained judgments. Do not spend participant time on group consensus or facilitator scoring.

## 6. Acceptance criteria

The exercise is successful when:
- Participants independently distinguish assertion from implementation evidence.
- Participants do not treat a policy reference as proof of deployed behavior.
- Participants preserve unknowns and competing accounts.
- Participants explain the risk argument before selecting an RCID or score.
- Participants do not treat a scheduled test as completed verification.
- Any disagreement can be traced to a specific ambiguity, missing example, or artifact mismatch.

Perfect agreement is not required. The objective is to identify whether divergent answers are reasonable interpretations of the materials or errors caused by unclear guidance.

## 7. Change-control rule

Do not change the risk matrix, RCID taxonomy, record types, or UWS schema merely to force agreement in this exercise. First determine whether clearer definitions, examples, or cross-artifact reconciliation resolve the issue.

A new field or process is justified only when participants demonstrate that the existing structures cannot represent a material distinction clearly and that the benefit outweighs the added burden.

## 8. Execution status

The streamlined participant pack and response template are prepared, but no independent-practitioner responses have been collected. The revised 30–40 minute target has not yet been piloted. A self-review by the author or assistant is not a substitute for independent calibration.
