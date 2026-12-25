# Quick Guide to the ASTRA Unified Working Spreadsheet

## Authority and purpose

Use the **ASTRA Practitioner’s Manual v1.3.0** as the authority for ASTRA methodology, terminology, record types, risk categories, scoring, treatment, and status meanings. This guide is a concise operational aid; it does not introduce alternative definitions or options.

The Unified Working Spreadsheet (UWS) is the working record for observations, assumptions, risks, action items, follow-up questions, and administrative to-dos. ASTRA is a collaborative review, not an audit.

> **Version-alignment note:** The current workbook still contains legacy lookup values and workflow states that do not fully match the Manual. Until the workbook is reconciled, do not treat a conflicting workbook lookup value as an approved ASTRA definition. Use the Manual's definitions and record any workbook limitation in the engagement notes.

## Workbook areas

The current workbook sheets are:

- **Unified Tracking** — primary record of findings and follow-up, corresponding to the Manual's “Main” worksheet description.
- **Logistics** — meeting/session details, corresponding to the Manual's Meeting Logistics guidance.
- **Info Sources** — supporting source and participant/reference information described in the Manual's Interview Attendees, Referenced Stakeholders, and Referenced Documents sections.
- **Tables** — workbook lookup and calculation tables. These support workbook behavior; their contents do not supersede the Manual.

The Manual describes four logical groups in the primary tracking sheet:

| Group | Fields |
|:--|:--|
| **General** | Record ID, Source (Person or Document), Source Detail (Page/Section), Summary & Context |
| **Risk** | Risk Context & Impact Domain (RCID), Severity / Impact, Likelihood / Frequency, Inherent Risk |
| **Remediation** | Treatment, Cost, Timeline, Difficulty, Mitigation Effectiveness, Residual Risk |
| **Resolve** | Accountable Owner, Due Date, Status |

## Record types

Use only the Manual's defined record types and prefixes:

| Record ID prefix | Record type |
|:--|:--|
| `O-xxx` | Observation |
| `A-xxx` | Assumption |
| `R-xxx` | Risk Finding |
| `AI-xxx` | Critical Action Item |
| `TD-xxx` | Administrative To-Do |
| `FU-xxx` | Follow-up Question |

Every record must receive exactly one RCID. Critical Action Items use the best-fit impact domain when one applies; otherwise, use the dedicated **Review Completion / Information Gap** RCID. If an Action Item escalates into a Risk Finding, reassess it and assign the best-fit RCID for the resulting risk.

## Field definitions

### Risk Context & Impact Domains (RCIDs)

Assign exactly one best-fit RCID to every record. Choose the category that explains the relevant consequence or context—not the security mechanism. If no existing impact domain clearly applies to a Critical Action Item (`AI-xxx`), use **Review Completion / Information Gap**. This category is reserved for otherwise uncategorized Critical Action Items only. For other record types with no applicable category, use **Unclassified** and flag the item for follow-up.

- **Customer Safety / Human Harm** — physical injury, adverse health outcomes, or safety violations.
- **Privacy / PII / PHI** — loss or misuse of personal or health data, or breach of privacy expectations.
- **Financial Loss** — direct or indirect monetary harm.
- **Reputation / Trust** — damage to reputation, public confidence, or customer loyalty.
- **Regulatory / Legal Exposure** — violations of laws, contracts, or regulations.
- **Service Continuity / Availability** — downtime, outages, or interruption of core services.
- **Data Integrity / Quality** — tampering, corruption, or errors affecting decisions or operations.
- **Unauthorized Access / Misuse** — improper access, over-permissioning, or abuse of legitimate credentials.
- **Internal Misuse / Insider Threat** — accidental or intentional misuse by employees, contractors, or partners.
- **Supply Chain / Vendor Impact** — issues introduced by third-party tools, services, or relationships.
- **Innovation / Product Roadmap** — delays or disruption to feature development, R&D, or strategic technology plans.
- **Strategic or Mission Disruption** — impacts to long-term goals, competitiveness, or organizational direction.
- **Contextual** — environmental notes, assumptions, or architectural details without direct impact.
- **Review Completion / Information Gap** — reserved for a Critical Action Item whose missing information, documentation, or decision prevents completion of the review and does not fit another RCID. Do not use for other record types or when another impact domain applies.

Security/InfoSec is not a separate RCID. Describe the consequence in the relevant business or mission context.

### Severity and Likelihood

Use the qualitative scales in the Manual:

- **Severity:** Low, Medium, High, Critical — seriousness of the consequences if the risk occurs.
- **Likelihood:** Low, Medium, High — estimated likelihood that the risk could occur.

Do not treat ordinal labels as precise numeric measurements. Use the Manual's risk matrix to derive Inherent Risk:

| Severity / Likelihood | Low | Medium | High |
|:--|:--|:--|:--|
| **Low** | Minimal | Low | Medium |
| **Medium** | Low | Medium | High |
| **High** | Medium | High | Critical |
| **Critical** | High | Critical | Showstopper |

The resulting risk levels are **Minimal (0), Low (1), Medium (2), High (3), Critical (4), and Showstopper (5)**. They support relative prioritization and discussion; they are not mathematically precise measures of risk magnitude.

### Treatment

Select the treatment strategy that best describes the intended response:

- **Avoid** — eliminate the risk entirely.
- **Mitigate (Reduce Likelihood)** — make the risk less likely.
- **Mitigate (Reduce Impact)** — reduce the consequences if it occurs.
- **Mitigate (Partial + Accept Residual)** — address what is feasible and accept the remaining risk.
- **Accept** — acknowledge the risk without immediate action.
- **Transfer (Insurance)** — use insurance or similar financial tools to offset potential damage.
- **Transfer (Contractual)** — assign responsibility to a third party through agreements or SLAs.
- **Monitor Only** — watch the risk while deferring action.
- **Escalate** — refer the matter to leadership or governance for a decision or support.
- **Defer** — delay action temporarily, often pending a dependency or redesign.
- **Retire** — the risk is no longer relevant.

### Cost, Timeline, Difficulty, and Mitigation Effectiveness

These fields support remediation planning:

- **Cost** — rough estimate of the financial or resource cost to address the issue.
- **Timeline** — estimated time needed to implement a fix.
- **Difficulty** — technical or organizational complexity of the fix.
- **Mitigation Effectiveness** — expected effectiveness of the proposed fix in reducing risk.

The Manual does not establish categorical Low/Medium/High option sets for these four estimates. Use meaningful estimates and explain assumptions where needed; do not infer a required scale from legacy workbook values.

The Manual uses both “Mitigation Effectiveness” (in its spreadsheet field listing) and “Mitigation Impact” (in its scoring discussion) for the expected risk-reduction concept. This guide retains the spreadsheet field label and does not create a separate field.

### Residual Risk

Residual Risk is the risk that remains after the proposed fix is applied. Use the Manual's six risk-rating levels—Minimal, Low, Medium, High, Critical, or Showstopper—as a qualitative estimate. Do not use the workbook's legacy “Informational” value as a substitute for a Manual-defined risk level.

### Status

Every record requires one of the Manual's six statuses:

- **Confirm** — needs clarification or verification; common for unconfirmed observations or assumptions.
- **Open** — actively tracked in the working set for follow-up, review, or resolution.
- **In Progress** — someone is working on the item or addressing the issue.
- **Closed** — fully resolved; no further action is needed.
- **Deferred** — still relevant but intentionally postponed for later review.
- **Promoted to Risk** — escalated into a formal Risk Finding; create a new `R-xxx` record.

The workbook's legacy **Not Started** and **Blocked** values are not Manual-defined statuses and should not be used as additional ASTRA statuses.

## How to use the spreadsheet

1. Capture material observations, assumptions, risks, action items, follow-up questions, and administrative to-dos in Unified Tracking.
2. Give each record the appropriate Manual-defined ID prefix and a concise, understandable summary.
3. Record the source and useful page, section, participant, or document detail where available.
4. Assign exactly one best-fit RCID to every record, using Review Completion / Information Gap only for otherwise uncategorized Critical Action Items.
5. Score Risk Findings using the Manual's Severity, Likelihood, and risk matrix. Do not force a score where the available information does not support one.
6. Record the intended treatment and realistic remediation estimates when known. Distinguish proposed treatment from completed work.
7. Assign an accountable owner and due date when applicable; maintain the Manual-defined status.
8. Use Logistics and Info Sources to retain session, participant, stakeholder, and document context.

Keep entries clear and concise. Record material information needed for risk evaluation, decisions, and follow-up rather than turning the spreadsheet into a transcript.

## Known workbook reconciliation items

The current workbook has legacy lookup values that conflict with the Manual, including RCID labels, extra status values, and remediation scales. It also contains sample record prefixes `AR-` and `I-` that are not among the Manual's six record types. Do not silently reinterpret those sample records as new ASTRA record types. They remain under review as legacy/sample data.

Workbook formulas, lookup tables, and data validation will be reconciled in a controlled update. Until then, this guide describes the Manual's authoritative definitions; it does not claim that every workbook dropdown or sample row is already aligned.
