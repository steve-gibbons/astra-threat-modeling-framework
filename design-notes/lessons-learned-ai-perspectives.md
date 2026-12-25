# ASTRA Design Note: Lessons from the AI Perspectives Review

**Status:** Proposed guidance — not yet ratified  
**Scope:** Practitioner guidance and possible future UWS refinements  
**Baseline reviewed:** ASTRA Practitioner’s Manual v1.2.0 and the current Quick Guide  
**Origin:** Transferable lessons from the AI Perspectives multi-model research and review project

---

## 1. Executive assessment

The AI Perspectives project surfaced several practices that can strengthen ASTRA: distinguish assertions from evidence, preserve uncertainty and disagreement, make validation explicit, and retain the reasoning behind decisions.

These are refinements to ASTRA's existing approach, not a new methodology. ASTRA is deliberately lightweight, collaborative, business-driven, and **not an audit**. Any change must preserve that character and its practical 2–4 hour review objective.

The central lesson is:

> A finding is an argument supported by evidence and context—not merely a row in a spreadsheet.

ASTRA should make it easier to see what is known, how it is known, what is inferred, and what remains unresolved.

## 2. What the review teaches ASTRA

### 2.1 Evidence provenance is more than naming a source

ASTRA v1.2.0 already provides useful provenance mechanisms:

- The Referenced Documents table identifies documents and artifacts, including version and reference information.
- Interview Attendees and Meeting Logistics preserve the human and session context.
- Main-tab Source and Source Detail fields connect records to a person or document and a page, section, or other location.

Those mechanisms should remain the primary provenance system. The opportunity is to clarify the *evidentiary character* of what a source contributes.

For example, these statements are not equivalent:

- A participant reports that backups are tested.
- A policy says backups must be tested.
- A runbook describes a test procedure.
- A test record demonstrates a successful restore.
- A practitioner independently observes a restore test.

A source reference tells the reader where information came from. It does not, by itself, say whether the information was reported, documented, observed, tested, or inferred.

**Lesson:** Preserve the existing source model; consider a small, optional evidence-character classification only if it materially improves interpretation.

### 2.2 Preserve uncertainty instead of converting it into fact

A statement can be plausible without being established. An assumption can be reasonable and still need confirmation. A disagreement can expose an important boundary condition rather than a failure to reach consensus.

Practitioners should distinguish:

- What a participant stated.
- What an artifact documents.
- What the review directly observed or tested.
- What the practitioner inferred.
- What remains unknown or disputed.

Unresolved uncertainty is not automatically a risk finding. It may remain an Assumption or Follow-up until its significance and consequences are understood. Where the uncertainty itself creates material exposure, that exposure can be expressed as a Risk Finding.

**Lesson:** Do not silently promote an assertion or assumption into an established fact.

### 2.3 Independent perspectives are useful because they can disagree

Multiple reviewers repeating the same interpretation do not necessarily provide independent validation. Different roles and disciplines may expose different system boundaries, operating assumptions, consequences, and control realities.

ASTRA already supports group interviews and cross-functional participation. The improvement is to preserve meaningful differences in interpretation rather than smoothing them into artificial consensus.

When perspectives conflict, record the competing interpretations, their sources, and what information would resolve the difference. Use existing record types and notes; do not create a new record type solely for disagreement.

**Lesson:** Agreement can be informative; well-grounded disagreement can be even more informative.

### 2.4 Separate discovery from evaluation

A technical observation is not automatically a business risk, and a technical weakness is not automatically a Critical finding.

A defensible progression is:

1. Discover the relevant system, process, dependency, or control.
2. Record the observation, assertion, or assumption.
3. Establish the plausible threat or failure condition.
4. Explain the consequence in the actual business and operational context.
5. Assess likelihood and severity using ASTRA's existing approach.
6. Consider treatment and residual risk.

RCID describes the consequence domain; it is not a technical mechanism or a substitute for explaining the causal path. Exposure, affected assets, architecture, compensating controls, and operating context all matter.

**Lesson:** Do not jump directly from “something is missing” to a severity rating.

### 2.5 Preserve decision rationale and meaningful status transitions

A current status is useful, but it may not explain why a record changed state or what evidence justified the change.

The Manual currently defines Closed as “Fully resolved. No further action needed.” It does not explicitly state what verification evidence must be recorded. For material risks and actions, practitioners should still be able to explain the basis for closure; a proportionate verification example may clarify this without adding a mandatory field.

Distinguish, in the record's notes or supporting references as appropriate:

- A treatment was proposed.
- A treatment was implemented.
- Implementation was verified.
- Residual risk was reassessed.
- Risk was accepted by an authorized owner.

Do not imply that implementation alone proves effectiveness, or that a status change by itself establishes risk acceptance.

**Lesson:** Preserve the reasoning behind important decisions, not just the latest status.

### 2.6 Validate the instructions as well as the results

A completed assessment can look coherent while relying on ambiguous instructions or inconsistent interpretations. A useful method test is to give independent practitioners the same small scenario and compare how they classify and explain it.

This tests whether ASTRA's language and guidance produce reasonably consistent interpretations without requiring identical judgments.

**Lesson:** Test whether practitioners can apply the method from its written guidance—not merely whether an experienced author can use it.

## 3. Changes worth considering

The following are proposals for a later mini-project. They are not approved changes to the current methodology.

### 3.1 Optional evidence-character vocabulary

Consider a short, optional classification for the character of the support behind a material statement:

| Classification | Meaning |
|---|---|
| **Reported** | Stated by a participant or other source; not independently corroborated in the review. |
| **Documented** | Described in an identified document, policy, diagram, or other artifact. |
| **Observed** | Directly observed by the review team. |
| **Verified** | Checked or tested using an identified method or result. |
| **Inferred** | A reasoned conclusion drawn from available information. |
| **Unverified** | Relevant support is absent, incomplete, or has not been checked. |

These labels describe the *basis of a statement*, not its quality score, maturity, confidence percentage, or a mandatory progression. A documented assertion is not necessarily true; an observation may be incomplete; verification is always bounded by what was actually checked.

Use the classification only where it helps a reader interpret a material record. Do not require it for every spreadsheet row.

### 3.2 Keep evidence references in the existing provenance structure

Do not create a second document register or duplicate Meeting Logistics and Referenced Documents.

If a future UWS revision needs a more direct pointer, first assess whether the existing Source and Source Detail fields are sufficient. A narrowly scoped optional reference could point to an existing document code, Meeting ID, test record, diagram element, or other artifact location.

Any proposed field must have a clear purpose that cannot be met cleanly by the existing fields. Avoid adding both an Evidence Reference field and a parallel source register without demonstrated need.

### 3.3 Keep confidence separate from risk

If confidence is made explicit, it must not be folded into the 3×4 risk matrix or confused with likelihood.

- **Risk severity and likelihood** describe the assessed risk.
- **Evidence strength or confidence** describes how well-supported the assessment is.

A high-impact risk can be poorly evidenced and still warrant urgent investigation. A well-verified issue can be low impact. Do not introduce numerical confidence scores or false precision.

The existing risk matrix remains unchanged.

### 3.4 Preserve disagreement in existing records

Use existing Observation, Assumption, Follow-up, and Risk Finding records. Capture:

- The competing interpretations.
- The source or role supporting each interpretation.
- Why the difference matters.
- What evidence or decision would resolve it.

Create a new record type only if actual use demonstrates that the existing types cannot represent the information clearly.

### 3.5 Clarify verification at closure

The Manual's definition of Closed says “Fully resolved. No further action needed.” A future clarification could give practitioners examples of proportionate evidence supporting closure and remind them to reassess residual risk where appropriate.

Do not turn every administrative item into a formal verification exercise. Apply the rigor proportionately to materiality.

### 3.6 Add a small calibration exercise

A short exercise could help validate the Manual and Quick Guide. Give independent practitioners a common set of examples and ask them to classify and explain each one.

Suggested cases:

1. A participant assertion with no supporting artifact.
2. A policy statement whose implementation is unknown.
3. A directly observed configuration condition.
4. A disputed severity where business consequences are unclear.
5. An action item that may or may not warrant promotion to a Risk Finding.

Compare the reasoning, not just the selected labels. Record ambiguous wording and guidance gaps. The objective is better instructions, not forced uniformity.

## 4. What not to import

The lessons do **not** justify importing the full research workflow into ASTRA.

Avoid:

- **Evidence bureaucracy:** mandatory evidence grading for every record would undermine accessibility and the short review cycle.
- **Artificial consensus:** unresolved differences should not be erased to make a report look tidy.
- **Numerical confidence theater:** percentages or precision unsupported by a defined method create misleading authority.
- **Mandatory independent reviewers:** independent review is useful as a validation technique, not a prerequisite for every engagement.
- **Record-type proliferation:** improve the meaning and use of existing O, A, R, AI, TD, and FU records before adding categories.
- **A new risk matrix:** evidence confidence is not likelihood or severity.
- **Duplicated registers:** the existing source, attendee, meeting, and referenced-document structures should remain coherent.

## 5. Baseline observations and documentation follow-up

The reviewed v1.2.0 Practitioner’s Manual already contains several foundations for these lessons: source and source-detail fields, a Referenced Documents table, group interviews, record types for observations and assumptions, and a Closed status defined as fully resolved, with no further action needed.

The Quick Guide reviewed alongside it appears out of sync with the Manual in at least two material ways:

- It still uses **Business Impact Area (BIA)** where the Manual uses **Risk Context & Impact Domain (RCID)**.
- Its field descriptions and main-tab layout do not fully reflect the Manual's current structure.

This is documentation drift, not evidence that the underlying methodology needs redesign. Reconcile the Quick Guide with the authoritative Manual and current UWS before treating its wording as normative.

The UWS itself should be inspected directly before proposing field changes. Do not infer its current columns or formulas solely from prose documentation.

## 6. Proposed mini-project sequence

When this work is picked up, use the following order:

1. **Establish the baseline.** Inspect the current Manual, Quick Guide, UWS workbook, examples, and any other practitioner-facing materials. Identify inconsistencies before proposing edits.
2. **Validate the lessons.** Run the small independent-practitioner calibration exercise against the current materials.
3. **Decide the minimum change.** Determine whether better guidance alone is sufficient or whether one optional UWS field is justified.
4. **Specify semantics.** Define any evidence-character terms precisely, including what they do not mean.
5. **Reconcile artifacts.** Update the Manual, Quick Guide, examples, and UWS together only where the approved change requires it.
6. **Retest usability.** Confirm that a practitioner unfamiliar with the design can use the revised materials without excessive explanation or added process burden.
7. **Record the decision.** Document accepted, rejected, and deferred changes, with rationale.

A change should be rejected if it adds process weight without materially improving interpretation, traceability, or decision quality.

## 7. Overall judgment

| Topic | Recommendation |
|---|---|
| Evidence provenance | Strengthen interpretation; retain existing source structures. |
| Evidence-character labels | Consider optional, narrowly scoped vocabulary. |
| Confidence versus risk | Clarify the distinction; do not alter the matrix. |
| Uncertainty and disagreement | Preserve explicitly using existing record types. |
| Decision rationale | Make important transitions and their basis traceable. |
| Closure and verification | Clarify proportionate evidence of resolution. |
| Practitioner calibration | Add a small independent-reader exercise. |
| RCID taxonomy | No change proposed. |
| Risk matrix | No change proposed. |
| Core workflow and record types | No change proposed. |
| Complexity | Keep ASTRA lightweight and accessible. |

The three most important lessons are:

1. **An assertion is not the same as evidence.**
2. **Uncertainty is not a failure; hiding it is.**
3. **A risk finding needs a traceable argument from condition to consequence.**

The recommended outcome is a small, evidence-led refinement of practitioner guidance and supporting artifacts—not a new ASTRA methodology. The mini-project should validate the need before changing the Manual or UWS.
