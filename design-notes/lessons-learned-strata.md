# ASTRA Design Note: Lessons from the STRATA Engineering Review

**Status:** Candidate lessons — not yet ratified  
**Scope:** Reusable practitioner and project-governance guidance; no change to ASTRA methodology or artifacts is authorized by this note  
**Origin:** Transferable lessons from the STRATA repository's conformance, failure-registry, persistence, and validation work  
**Relationship to other notes:** This note complements, but does not replace, the [AI Perspectives lessons note](./lessons-learned-ai-perspectives.md). The identifiers continue a cross-project candidate sequence; they do not imply that earlier lessons have been ratified or that this note is a complete master register.

---

## 1. Executive assessment

The STRATA work surfaced lessons about the difference between specifying a test and executing it, the need to test stateful behavior as stateful behavior, the distinct assurances provided by integrity, authenticity, and freshness, and the importance of making failure conditions and validation evidence traceable.

These lessons transfer to ASTRA primarily as guidance for how practitioners frame assurance claims, record evidence, and manage review work. They do **not** justify importing STRATA's engineering mechanisms, test infrastructure, or implementation-specific terminology into ASTRA.

ASTRA should remain lightweight, collaborative, business-driven, and **not an audit**. Apply these lessons proportionately: improve the quality of reasoning and evidence without turning every review into a software verification project.

## 2. Candidate lessons

### L-07 — Test-defined is not test-executed

**Lesson:** The existence of a test case, checklist, procedure, or acceptance criterion does not establish that the test was run or passed.

**Why it matters:** A documented verification plan can create an impression of assurance that the available evidence does not support. In the STRATA work, fixture definitions and static references were useful evidence of intended coverage, but they did not establish runtime behavior. The same distinction applies in an architecture review: a test plan, control description, or procedure is not evidence of execution.

**ASTRA application:**
- Distinguish a described control or planned test from an observed execution.
- When verification matters to a finding, identify the evidence that demonstrates the check actually occurred.
- Record execution status and outcome only to the extent supported by the available source.
- Treat unavailable execution evidence as an evidence gap, not as proof of failure or success.

**Boundary:** ASTRA does not require practitioners to execute technical tests. The lesson is about accurately characterizing the evidence available to the review.

### L-08 — Stateful security properties require stateful testing

**Lesson:** A property that depends on history, sequence, recovery, or accumulated state cannot be established solely by checking isolated inputs or static artifacts.

**Why it matters:** Some failures appear only across transitions: interruption followed by retry, a prior operation affecting a later one, partial persistence, or a change in trust state. STRATA's work highlighted the difference between a single-operation check and a test that exercises the relevant sequence and resulting state.

**ASTRA application:**
- Ask whether a control's claimed behavior depends on prior events, recovery, retries, lifecycle transitions, or accumulated state.
- Where it does, avoid treating a static configuration review or one successful transaction as complete evidence.
- Capture the relevant scenario and the limits of what was observed or tested.
- Consider recovery and failure handling as part of the control's security and resilience properties.

**Boundary:** This is a scoping prompt, not a requirement to perform stateful testing in every ASTRA engagement. Use it when state transitions materially affect business or security outcomes.

### L-09 — Integrity, authenticity, and freshness are different assurances

**Lesson:** Evidence that data has not changed is not necessarily evidence of who produced it, and neither property alone establishes that it is current.

**Why it matters:** These assurances answer different questions:
- **Integrity:** Has the content changed since the relevant integrity reference was established?
- **Authenticity:** Is the source or origin what it is claimed to be?
- **Freshness:** Is the evidence current and applicable to the state being assessed?

A checksum, signature, trusted source, or recent timestamp may support one or more of these claims, but they are not interchangeable.

**ASTRA application:**
- When relying on technical artifacts, identify whether the review needs confidence in content integrity, source authenticity, freshness, or some combination.
- Check that a document or test record applies to the version, environment, and period under review.
- Avoid describing an artifact as verified merely because it is signed, hashed, or recently supplied.
- Record material limitations where provenance or currency cannot be established.

**Boundary:** Do not introduce mandatory cryptographic validation or a new evidence-scoring scheme. Apply the distinctions only where they materially affect the conclusion.

### L-10 — Failure conditions deserve traceable, machine-readable treatment where useful

**Lesson:** Repeated or material failure conditions are easier to reason about when their definitions, impact, evidence, and disposition can be traced consistently.

**Why it matters:** STRATA used a structured failure registry to connect conditions to fixtures, implementation gaps, and documentation. That made omissions and partial coverage more visible than scattered narrative notes alone.

**ASTRA application:**
- For recurring or systemic issues, use consistent terminology and stable references across related findings.
- Where an engagement produces a substantial set of repeatable failure conditions, consider a structured appendix or register that links each condition to evidence, affected boundaries, business consequences, and disposition.
- Keep the UWS as the engagement's primary record; do not create a parallel register for ordinary small reviews.
- Preserve the distinction between a failure condition, a test case, an observed result, and a risk finding.

**Boundary:** Machine-readable registries are optional and should be used only when they reduce ambiguity or support repeatable analysis. They are not a new ASTRA deliverable requirement.

### L-11 — Validation infrastructure must itself be validated

**Lesson:** A validation pipeline, checklist, script, or automated workflow is itself a source of possible error and should not be treated as infallible evidence.

**Why it matters:** A green workflow can establish only what its configured checks actually execute. Missing triggers, skipped tests, incomplete platform coverage, stale fixtures, or checks that never ran can make a result look stronger than it is.

**ASTRA application:**
- When relying on automated reports or dashboards, establish what was checked, against which version or scope, and whether the relevant run completed.
- Distinguish a successful run from an absent run, a skipped check, or a check that does not cover the relevant condition.
- Treat tool output as evidence with scope and limitations, not as an unqualified conclusion.
- Where the validation mechanism is material to a decision, confirm that it is operating as intended.

**Boundary:** ASTRA does not prescribe toolchain audits. The practitioner should make only claims supported by the scope and status of the validation evidence.

### L-12 — Preserve workstream boundaries and durable execution history

**Lesson:** Parallel work is safer and easier to govern when each workstream has a clear scope, durable record of decisions and results, and explicit boundaries around shared artifacts.

**Why it matters:** STRATA work involved separate experiments, implementation changes, validation blockers, and open review items. Keeping those streams distinct prevented an unverified experiment or unfinished change from being mistaken for an accepted result. Durable records also made it possible to resume work after interruption without relying on conversational context.

**ASTRA application:**
- Keep separate review questions, experiments, and remediation activities distinguishable when they have different owners, evidence, or approval states.
- Record material decisions, assumptions, open questions, and validation outcomes in the engagement's authoritative records.
- Do not treat a proposed change, open action, or incomplete validation as a completed control improvement.
- Make handoffs explicit enough that another practitioner can understand what was done, what remains open, and what evidence supports the current status.

**Boundary:** Do not impose software-project ceremony on a small review. Use the minimum durable record needed to preserve accountability and avoid confusing proposals with verified outcomes.

## 3. Reinforcement of existing candidate themes

These lessons reinforce several themes already identified in the separate AI Perspectives note and the broader candidate lessons work:

| Existing theme | Reinforcement from STRATA |
|---|---|
| Assurance-level separation | L-07 and L-09 distinguish planned checks, executed checks, and the specific assurance an artifact supports. |
| Evidence provenance and revision scope | L-09 and L-11 emphasize source, scope, version, and currency. |
| Unknown is not absent | L-07 and L-11 treat missing execution or unavailable validation as evidence gaps, not as proof either way. |
| Recovery is a security property | L-08 makes lifecycle transitions, interruption, and retry behavior explicit review considerations. |
| Graceful degradation | L-08 and L-11 encourage examination of behavior when dependencies, validation, or normal operating conditions are unavailable. |
| Resource-aware automation | L-10 and L-11 support bounded, purposeful automation rather than assuming more tooling creates stronger assurance. |

This table records conceptual reinforcement only. It does not merge separate source notes or change their status.

## 4. What not to import into ASTRA

The STRATA experience does **not** justify:
- Requiring code-level tests, automated pipelines, fuzzing, or conformance suites in ordinary ASTRA engagements.
- Treating a test registry or CI result as a substitute for business-context analysis.
- Adding mandatory evidence grades, confidence scores, or new risk dimensions.
- Creating a separate failure register for every review.
- Expanding ASTRA's core workflow or record taxonomy merely to mirror software engineering practices.
- Treating an absent test result as evidence that a control failed, or a successful narrow test as proof that the broader control is effective.

The transferable value is disciplined reasoning about evidence and scope—not adoption of STRATA's implementation machinery.

## 5. Recommended disposition

Retain L-07 through L-12 as **candidate lessons** for practitioner discussion. Do not incorporate them into the Practitioner Manual, Quick Guide, questionnaires, or UWS until they have been reviewed and explicitly ratified.

The most immediately useful candidates are:
1. **L-07:** prevent test plans and test execution from being conflated.
2. **L-08:** prompt practitioners to consider state transitions and recovery where relevant.
3. **L-09:** distinguish integrity, authenticity, and freshness when evaluating technical evidence.

L-10 through L-12 are useful governance and evidence-management practices, but should remain optional and proportional to engagement complexity.

## 6. Source and provenance

These lessons are derived from the STRATA repository's engineering and validation work, including:
- The work plan and its explicit separation of planned work, acceptance criteria, and recorded activity.
- The machine-readable failure registry and its references to conformance conditions and fixtures.
- The publication/conformance test documentation distinguishing documented coverage from executed validation.
- The handling of stateful history, interrupted persistence, retry behavior, and validation workflow availability.

The source work demonstrates engineering practices and evidence limitations in a software project. The ASTRA lessons are interpretations of what may transfer to architecture and risk review practice; they are not claims that ASTRA itself has been tested or that these practices are already part of its approved methodology.

---

**Disposition:** Candidate only. No change to ASTRA's current methodology, risk matrix, record types, Manual, Quick Guide, or UWS.
