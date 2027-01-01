# ASTRA Independent-Practitioner Calibration — Participant Pack

**Purpose:** Test whether the ASTRA materials support consistent, defensible practitioner reasoning without relying on the author's explanation.

This is a usability and interpretation exercise, not an audit, certification, exam, or test of your competence. We are testing the clarity of the materials.

## Materials

Use the same frozen copies supplied to all participants:
- ASTRA Practitioner’s Manual v1.3.0.
- Quick Guide aligned to the v1.3.0 Manual.
- The reconciled canonical Unified Working Spreadsheet (UWS).
- The one-page response template supplied with this pack.

The facilitator will identify the exact artifact versions and hashes. Do not substitute other copies or consult the facilitator protocol, rubric, or consolidated lessons.

## Instructions

Work independently. Do not discuss answers with other participants until all initial submissions are complete.

**Target time: 30–40 minutes.** This is a design target to be checked in a pilot, not a measured completion time. Read the six short scenarios and complete one row per scenario in the response template. Use ASTRA terminology and the supplied materials; do not assume facts that are not stated.

For each scenario, provide only:

1. **Record type(s):** Select the existing ASTRA type or types that fit.
2. **Evidence character:** Mark what is asserted, documented, observed, tested, inferred, or unknown. Select only what the scenario supports.
3. **Risk Finding:** Say whether a Risk Finding is justified, not justified, or cannot yet be determined.
4. **RCID:** If a Risk Finding is justified, select one best-fit impact domain. Do not force a choice when the business consequence is not established.
5. **Scoring:** Indicate whether the available information supports scoring now or whether scoring should be deferred. Do not guess.
6. **Next step:** Give the single most useful follow-up question or evidence request in one sentence.

For Scenario F, also state the minimum evidence or condition needed before the item can responsibly be closed. For other scenarios, leave the closure field blank unless closure is directly relevant.

Use short phrases. A rationale is optional; add one only where it explains a material judgment or identifies confusing guidance. “Unknown,” “not established,” and “not enough information” are valid answers. Do not turn an absence of evidence into evidence of absence.

Do not write a narrative report, score yourself, research the scenarios, or prepare recommendations for ASTRA. The facilitator will perform the comparison and analysis.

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

Return the completed response template to the facilitator using the agreed secure channel. Identify any confusing wording or workbook field only when it materially affected your answer. Do not include sensitive production data.
