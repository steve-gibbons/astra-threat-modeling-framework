# Northstar Claims — Human Reviewer Handoff

**Fixture:** SYN-CLAIMS-001  
**Prepared:** 2026-12-25  
**Status:** Draft for human review; no official ASTRA records created

## 1. Executive summary

The supplied synthetic material describes a plausible serverless claims-intake architecture with an external generative-AI document-triage path. Public AWS guidance is consistent with the broad API Gateway/Lambda/DynamoDB pattern, and OWASP/NIST references support targeted inquiry into API authorization, agent tool authority, data lifecycle, and evaluation.

The research does **not** establish a vulnerability, failed control, legal violation, or actual risk rating. The highest-value next step is to resolve the AI authority boundary and obtain the missing identity, provider, data-flow, and recovery evidence.

## 2. What is established by the fixture

- The design narrative describes a browser, CloudFront/S3 web front end, API Gateway, Cognito, Lambda, DynamoDB, document storage, an external OCR/LLM provider, an AI orchestration Lambda, and two named tools.
- The technical questionnaire states that API Gateway validates Cognito tokens and that the application checks customer ownership of claim IDs.
- The questionnaire asserts least-privilege Lambda roles, encryption, logging, throttling, and backups, but does not attach implementation evidence.
- Interview notes report that the model can retrieve claim data and append triage notes; operations also reports that AI can move claims into a human-review queue.
- Interview notes report possible provider retention for abuse monitoring and no full end-to-end recovery exercise with the provider unavailable.

These are statements in the synthetic fixture. Their evidence character and limitations are preserved in the source pack and claims register.

## 3. Highest-priority reviewer focus

### Focus A — Identity, authorization, and AI tool authority

Why: The AI orchestration function can invoke tools that read claim data and write triage notes. The exact identity, permission scope, state-transition behavior, and enforcement boundary are not supplied.

Ask:
1. What are all registered tools and their exact input/output schemas?
2. Which principal executes each tool, and what policy constrains it?
3. Is queue placement a tool action or an application workflow rule?
4. Can the AI change any claim field other than a triage note?
5. Can the model's response or document content select arbitrary tool arguments?
6. What independent authorization check rejects out-of-scope claim IDs and actions?

Evidence request: tool registry/schema, role and resource policies, state machine, route/action authorization matrix, and representative negative test results.

Relevant research: RN-02, RN-03, RN-04; R-02, R-03, R-04, R-07.

### Focus B — External provider data handling

Why: Claim document content is sent to an unspecified provider; provider identity and contractual/technical data-handling terms are missing.

Ask:
1. Which provider, model, service tier, region, and subprocessors are involved?
2. What exact data is sent, including prompts, extracted text, metadata, and logs?
3. What retention applies to request content and abuse-monitoring records?
4. Is content used for training or service improvement?
5. How are deletion, incident notification, and provider exit handled?

Evidence request: provider identity/configuration, DPA/data-processing schedule, retention terms, data-flow map, deletion procedure.

Relevant research: RN-05; R-06.

### Focus C — Recovery and operational traceability

Why: Backup configuration is asserted, but recovery during provider outage and backlog reconciliation are not demonstrated in the fixture. Application logs are mentioned without AI/tool audit detail.

Ask:
1. What are RTO/RPO and which dependencies are in scope?
2. How are in-flight claims, retries, duplicates, and delayed provider responses reconciled?
3. Can a claim be traced across user request, document processing, provider call, model response, tool invocation, and staff decision?
4. What sensitive content is excluded or redacted from logs?
5. When was an end-to-end restore or provider-outage exercise last completed?

Evidence request: backup scope, restore results, outage runbook, reconciliation evidence, logging schema and access/retention policy.

Relevant research: RN-06; R-01, R-09.

## 4. Candidate follow-up questions by ASTRA phase

| Phase | Candidate question | Trigger |
|---|---|---|
| Align | Which business decisions remain exclusively with claims staff, and what is the business meaning of “triage” versus “claim status”? | F-01 §8; F-03 OPS-01 |
| Study | Provide the identity and authorization view showing customer, staff, Lambda, provider, and tool identities. | F-02/F-03 |
| Study | Provide a data-flow view from document upload through provider processing, logs, retention, and deletion. | F-01 §6; F-03 AI-01 |
| Target | Confirm whether the AI queue transition is a bounded workflow action and identify its enforcement point. | CG-01 |
| Review | Walk through a customer request for another customer's claim ID and identify every authorization check. | F-02 ownership assertion |
| Review | Demonstrate, using approved test evidence, that the AI tool cannot perform claim decisions or access out-of-scope claims. | F-01/F-02/F-03 |
| Review | Explain provider outage behavior, queue replay, duplicate suppression, and manual fallback. | F-03 OPS-01 |
| Analyze | Which assertions have configuration or operating evidence, and which remain stakeholder statements? | CG-02/CG-04 |

## 5. Candidate specialist referrals

These are referral triggers, not judgments that a specialist review is necessarily required.

- **AWS/IAM practitioner:** if policy and trust-boundary analysis is needed beyond the review team's demonstrated competence.
- **AI security practitioner:** if the system's tool authorization, prompt/context handling, evaluation, or agentic behavior requires specialist assessment.
- **Privacy/legal counsel or qualified privacy practitioner:** to determine contractual, jurisdictional, retention, and processing obligations.
- **Resilience/operations specialist:** if service recovery, backlog reconciliation, or dependency failure analysis requires deeper operational testing.

ASTRA can identify the need and frame the question; it does not imply that the generalist reviewer has performed those specialist methods.

## 6. Tribal-knowledge prompts exercised

| Heuristic ID | Seed | Application to fixture | Limit |
|---|---|---|---|
| TK-01 | A diagram can be accurate and still be insufficient. | F-01 explicitly omits identity, admin, network, key, and recovery views. | The omissions are not proof that controls are absent. |
| TK-02 | A control can exist without controlling the relevant path. | Cognito token validation does not by itself establish per-claim authorization. | F-02 separately asserts ownership checks; verify them. |
| TK-03 | A supplier report is not proof of the customer's configuration. | No provider assurance or data-processing terms are supplied. | No supplier report was actually presented in this fixture. |
| TK-04 | A human approval step may not be meaningful oversight. | Staff decide claims, but no workflow evidence is supplied. | Do not assume oversight is ineffective; ask about context, authority, and ability to intervene. |
| TK-05 | A recovery plan is not a recovery capability. | Backups are asserted; provider-outage recovery has not been exercised per interview. | Backup and provider continuity are different scopes. |
| TK-06 | Connectivity does not establish trust or authorization. | API and tool calls exist; policies and identities are missing. | Request actual enforcement evidence. |

These remain heuristic seeds, not validated ASTRA rules.

## 7. Candidate ASTRA record considerations — human only

No official record is proposed as already accepted. The reviewer may decide that some items warrant:
- A **Follow-up Question** for the AI queue/state transition, provider terms, object-level authorization, and recovery evidence.
- An **Assumption** only if a provisional assumption is explicitly adopted and recorded under the Manual.
- An **Observation** if the reviewer confirms a factual condition from an accepted source.
- A **Critical Action Item** if missing information prevents completion of the review under the Manual's criteria.
- A **Risk Finding** only when the reviewer has sufficient evidence and has analyzed a risk scenario and its business consequence.

Do not assign an RCID, severity, likelihood, inherent risk, treatment, owner, due date, or status in this research handoff. If an item is accepted into the UWS, apply the Manual's exact definitions and assign exactly one appropriate RCID.

## 8. What was not done

- No scan, penetration test, exploit, configuration inspection, source-code review, or authenticated access.
- No provider contact or external disclosure.
- No legal or regulatory applicability determination.
- No vulnerability applicability determination; no product versions were supplied.
- No formal privacy impact assessment, AI model evaluation, safety analysis, or resilience test.
- No official ASTRA record creation or risk scoring.

## 9. Reviewer decision

The human reviewer should decide whether to:
1. Accept this as a useful research lead and request the evidence above.
2. Correct the extracted architecture or source interpretation.
3. Narrow or expand the review focus.
4. Refer a specific question to a qualified specialist.
5. Discard any research item that is not relevant to the engagement.

The agent should retain the original note and record the human disposition. It should not silently rewrite the source pack or convert the handoff into official findings.
