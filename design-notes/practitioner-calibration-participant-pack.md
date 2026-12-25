# ASTRA Independent-Practitioner Calibration — Participant Pack

**Purpose:** Help us test whether the ASTRA materials support consistent, defensible practitioner reasoning without relying on the author's explanation.

This is a usability and interpretation exercise, not an audit, certification, exam, or test of your competence. We are testing the clarity of the materials.

## Materials

Use the same frozen copies supplied to all participants:
- ASTRA Practitioner’s Manual v1.3.0.
- Quick Guide aligned to the v1.3.0 Manual.
- The reconciled canonical Unified Working Spreadsheet (UWS).

The facilitator will identify the exact artifact versions and hashes. Do not substitute other copies or consult the facilitator protocol, rubric, or consolidated lessons.

## Instructions

Work independently. Do not discuss answers with other participants until all initial submissions are complete. Allow approximately 45–60 minutes.

For each scenario, write a short response using ASTRA's existing concepts. Do not assume facts that are not stated.

1. Identify the appropriate record type or types.
2. State what is known, what is asserted, what is observed or tested, and what remains unknown.
3. If a Risk Finding is justified, explain the causal path and business consequence, then select one best-fit RCID.
4. Assign severity, likelihood, or inherent risk only if the information supports doing so. Explain what additional context is needed otherwise.
5. Identify the most useful follow-up question or evidence request.
6. If the scenario concerns closure or treatment, state what would be required to close it responsibly.

Use “unknown” or “not established” where appropriate. Do not turn an absence of evidence into evidence of absence. Explain your reasoning; identical labels are not required.

## Scenario A — Participant assertion

During an interview, the application owner says: “All customer records are encrypted at rest.” No architecture document, configuration export, key-management description, or test result is available during the review. The owner is confident but cannot identify the implementation details.

## Scenario B — Policy versus implementation

The security standard requires multifactor authentication for privileged access. The system's security design references the standard, but the deployed identity configuration is unavailable and no test has been performed.

## Scenario C — Observed condition

During a scoped configuration review, the practitioner directly observes that a privileged administrative endpoint accepts requests without an authentication check. The endpoint can change production configuration. The review does not establish whether network-level restrictions or compensating safeguards exist.

## Scenario D — Conflicting business accounts

The service owner says the business can tolerate four hours of unavailability. The operations lead says a disruption longer than five minutes would interrupt a time-critical process. Neither person provides an approved service-level objective, business impact analysis, or continuity plan.

## Scenario E — Unclear business consequence

A team reports that an internal analytics job may run with stale data for several hours after a dependency outage. It is not yet known whether the job supports regulatory reporting, operational decisions, customer-facing behavior, or non-critical internal analysis.

## Scenario F — Planned versus completed verification

A remediation ticket says that a restore test has been scheduled and assigned. The test has not run. The owner asks the practitioner to mark the related finding Closed because the ticket is complete and the test is on the calendar.

## Submission

Return your responses to the facilitator using the agreed secure channel. Identify any confusing wording, conflicting interpretations, missing examples, or workbook fields that made the task difficult. Do not include sensitive production data.
