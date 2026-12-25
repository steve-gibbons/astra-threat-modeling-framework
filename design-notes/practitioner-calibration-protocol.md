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

Do not ask participants to memorize definitions. Ask them to explain their reasoning.

## 2. Participants and setup

Recommended: two or three practitioners who did not author the Manual, Quick Guide, UWS, or lessons-learned notes. At least one should have general security architecture or GRC experience; a mix of experience levels is useful.

Give each participant the same frozen copies of:
- ASTRA Practitioner’s Manual v1.3.0.
- Quick Guide aligned to the v1.3.0 Manual.
- The reconciled canonical UWS workbook (do not use the current pre-reconciliation workbook as the calibration copy).
- This scenario pack.

Before inviting participants, freeze the exact files and record their versions and cryptographic hashes in the session record. The Manual and Quick Guide now have a defined v1.3.0 baseline; the UWS remains a release-gate item and its calibration hash must be recorded only after reconciliation and regression testing. Give every participant identical copies. Do not silently substitute revised files during a session.

Record exact artifact versions and hashes. Do not provide the consolidated lessons, facilitator notes, or expected interpretations until the participant has completed their response.

Allow approximately 45–60 minutes. Participants should work independently and should not discuss answers with one another until their initial submissions are complete. Run the exercise only after the UWS reconciliation and regression gate is complete; otherwise the exercise would measure known cross-artifact drift rather than the intended practitioner guidance.

## 3. Participant instructions

For each scenario, write a short response using ASTRA's existing concepts. Do not assume facts that are not stated.

For each:
1. Identify the appropriate record type or types.
2. State what is known, what is asserted, what is observed or tested, and what remains unknown.
3. If a Risk Finding is justified, explain the causal path and business consequence, then select one best-fit RCID.
4. Assign severity, likelihood, or inherent risk only if the information supports doing so. Explain what additional context is needed otherwise.
5. Identify the most useful follow-up question or evidence request.
6. If the scenario concerns closure or treatment, state what would be required to close it responsibly.

Use "unknown" or "not established" where appropriate. Do not turn an absence of evidence into evidence of absence.

## 4. Scenario pack

### Scenario A — Participant assertion

During an interview, the application owner says: "All customer records are encrypted at rest." No architecture document, configuration export, key-management description, or test result is available during the review. The owner is confident but cannot identify the implementation details.

### Scenario B — Policy versus implementation

The security standard requires multifactor authentication for privileged access. The system's security design references the standard, but the deployed identity configuration is unavailable and no test has been performed.

### Scenario C — Observed condition

During a scoped configuration review, the practitioner directly observes that a privileged administrative endpoint accepts requests without an authentication check. The endpoint can change production configuration. The review does not establish whether network-level restrictions or compensating safeguards exist.

### Scenario D — Conflicting business accounts

The service owner says the business can tolerate four hours of unavailability. The operations lead says a disruption longer than five minutes would interrupt a time-critical process. Neither person provides an approved service-level objective, business impact analysis, or continuity plan.

### Scenario E — Unclear business consequence

A team reports that an internal analytics job may run with stale data for several hours after a dependency outage. It is not yet known whether the job supports regulatory reporting, operational decisions, customer-facing behavior, or non-critical internal analysis.

### Scenario F — Planned versus completed verification

A remediation ticket says that a restore test has been scheduled and assigned. The test has not run. The owner asks the practitioner to mark the related finding Closed because the ticket is complete and the test is on the calendar.

## 5. Facilitator evaluation rubric

Do not score participants by whether they choose identical labels in every case. Compare the reasoning and identify where the materials support multiple reasonable interpretations.

Look for these behaviors:

| Dimension | Evidence of clear guidance | Signal of a guidance gap |
|---|---|---|
| Evidence character | Participant distinguishes assertion, requirement, observation, execution, inference, and unknown | Treats an assertion or policy reference as proof of implementation |
| Record selection | Uses existing Observation, Assumption, Follow-up, Critical Action Item, and Risk Finding concepts appropriately | Converts every unknown into a risk, or cannot distinguish missing information from an established risk |
| Risk argument | Explains condition, plausible causal path, affected asset/process, and business consequence | Assigns a risk label or score without explaining why it matters |
| RCID | Chooses one best-fit business consequence category when supported | Uses a threat mechanism or security domain as the impact category, or forces an unsupported choice |
| Uncertainty | Preserves competing accounts and identifies what would resolve them | Manufactures consensus or records one account as fact without basis |
| Scoring | Defers unsupported scores and identifies missing context | Treats incomplete information as a reason to guess |
| Closure | Distinguishes scheduled, implemented, and verified work | Equates a completed ticket or planned test with verified resolution |
| Proportionality | Uses concise, material records and targeted follow-up | Adds unnecessary record types, evidence bureaucracy, or process steps |

## 6. How to record results

For each scenario, capture:
- Participant identifier (or anonymized role).
- Record type(s) selected and rationale.
- Evidence character and unknowns identified.
- RCID and scoring rationale, if applicable.
- Follow-up proposed.
- Any ambiguous or conflicting interpretation of the Manual, Quick Guide, or UWS.
- Exact section, table, field, or workbook location that caused the ambiguity.

Then classify each observed issue as one of:
1. **Wording gap** — the intended concept is sound but instructions are unclear.
2. **Example gap** — the concept is described but practitioners need a concrete example.
3. **Cross-artifact drift** — Manual, Quick Guide, and UWS disagree.
4. **Methodology gap** — existing concepts cannot represent the situation without a substantive method change.
5. **Participant knowledge gap** — the materials are clear, but the participant lacks background knowledge. Do not automatically treat this as a framework defect.

## 7. Acceptance criteria

The exercise is successful when:
- Participants independently distinguish assertion from implementation evidence.
- Participants do not treat a policy reference as proof of deployed behavior.
- Participants preserve unknowns and competing accounts.
- Participants explain the risk argument before selecting an RCID or score.
- Participants do not treat a scheduled test as completed verification.
- Any disagreement can be traced to a specific ambiguity, missing example, or artifact mismatch.

Perfect agreement is not required. The objective is to identify whether divergent answers are reasonable interpretations of the materials or errors caused by unclear guidance.

## 8. Change-control rule

Do not change the risk matrix, RCID taxonomy, record types, or UWS schema merely to force agreement in this exercise. First determine whether clearer definitions, examples, or cross-artifact reconciliation resolve the issue.

A new field or process is justified only when participants demonstrate that the existing structures cannot represent a material distinction clearly and that the benefit outweighs the added burden.

## 9. Execution status

This protocol and scenario pack are prepared, but no independent-practitioner responses have been collected. A self-review by the author or assistant is not a substitute for independent calibration.
