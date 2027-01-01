# Northstar Claims — Research Notes

**Fixture:** SYN-CLAIMS-001  
**Research date:** 2026-12-25  
**Research mode:** Public-source research against synthetic architecture inputs  
**Status:** Advisory research notes; human disposition pending

## RN-01 — Serverless reference architecture is a pattern, not deployment evidence

**Task:** T-STUDY-01  
**Question:** What does authoritative AWS guidance say about the documented API Gateway/Lambda/DynamoDB pattern, and what does it not establish?

### Bounded answer

AWS's Serverless Applications Lens describes a reference architecture in which customers call API Gateway, API Gateway routes requests to Lambda business logic, and Lambda uses DynamoDB for persistence. AWS describes API Gateway capabilities including authorization, throttling, request/response mapping, and logging in that pattern. This supports the plausibility of the component flow described in F-01; it does not establish Northstar's deployed settings, coverage, or effectiveness.

### Source support

- **R-01 — AWS Serverless Applications Lens.** The reference architecture section describes customer HTTP calls to API Gateway, API Gateway's security and throttling capabilities, Lambda business logic, and DynamoDB persistence. Relevant location: reference architecture, Figure 1 and accompanying component descriptions (PDF page 15 in the linked copy).
- **R-02 — AWS API security guidance.** AWS documents API authorization options including IAM, Cognito user pools, and Lambda authorizers, and describes throttling/rate limits. Relevant location: “API authorization” and “Access restrictions.”

### Applicability and limits

- F-01's logical component pattern is consistent with AWS's documented example.
- The AWS reference describes available patterns and capabilities, not Northstar's actual API type, authorizer, routes, policies, or deployed configuration.
- No evidence establishes whether every route is protected or whether customer-to-claim ownership is enforced on every read/write path.

### Reviewer questions

1. Which API type and routes are deployed, and which authorizer is attached to each route?
2. Where is claim ownership checked, and does the check cover reads, writes, exports, attachments, and administrative functions?
3. Which throttling and quota limits apply per route, customer, and sensitive business flow?

### Disposition

Use as architecture research and question generation only. Do not record a control as implemented because AWS supports it.

---

## RN-02 — Authentication is not a substitute for object/function authorization

**Task:** T-STUDY-02  
**Question:** What should the reviewer verify beyond successful Cognito token validation?

### Bounded answer

OWASP API Security Top 10 (2023) distinguishes broken object-level authorization, broken authentication, broken object-property authorization, and broken function-level authorization. AWS documentation describes Cognito as one supported API Gateway authorization option. Those facts support a focused inquiry into both token validation and authorization at the application/resource/action level.

F-02 states that the API checks customer ownership of a claim ID, but no route matrix, authorization policy, code evidence, or test evidence is supplied. This is a reported/documented design claim awaiting validation—not proof of a weakness.

### Source support

- **R-04 — OWASP API Security Top 10 (2023).** API1:2023 addresses object-level authorization for functions that access a data source using an identifier supplied by the caller; API3:2023 covers object-property authorization; API5:2023 covers function-level authorization.
- **R-02 — AWS API security guidance.** Documents Cognito user pools, IAM, and Lambda authorizers as API Gateway authorization approaches. The existence of an authorizer does not itself establish per-object authorization.
- **R-08 — AWS Cognito data protection.** Describes AWS's shared-responsibility framing and recommends IAM, MFA, TLS, and activity logging in relevant contexts. It does not describe Northstar's application policy.

### Applicability and limits

- Customer claim identifiers create a clear reason to ask about object-level authorization.
- No live testing or source-code review was performed.
- The OWASP categories are prompts, not findings.

### Reviewer questions

1. Is claim ownership checked server-side on every operation, including document retrieval and AI tool access?
2. Are property-level and function-level permissions distinct from login/session validation?
3. How are staff roles, customer identities, and service identities separated?
4. What negative tests demonstrate that one customer cannot access another customer's claims or invoke staff-only actions?

### Disposition

Request route-to-authorization evidence and representative test results. Any live validation requires separate authorization and scope.

---

## RN-03 — Lambda execution roles make identity and privilege a per-function architecture question

**Task:** T-STUDY-03 (supporting)  
**Question:** What does AWS documentation establish about Lambda roles, and what evidence is needed for Northstar?

### Bounded answer

AWS documents that a Lambda function assumes an execution role to access other AWS resources and recommends reducing permissions to those required for the function's task. The Northstar questionnaire's “least privilege” statement is therefore testable against concrete function roles, trust policies, resource policies, and actual access needs. No such evidence is present in the fixture.

### Source support

- **R-03 — AWS Lambda documentation.** Explains execution roles, resource permissions, and least-privilege guidance. Relevant location: “Permissions for functions to access other AWS resources” and “Best practices for Lambda permissions.”
- **R-09 — AWS CloudTrail security best practices.** Provides guidance on restricting access to log storage and protecting the integrity of log records. This is useful for the logging/administration inquiry, not proof of application log coverage.

### Applicability and limits

- F-02 asserts each function has an execution role; F-03 ENG-01 says the platform team would need to provide actual policies.
- A separate role per function is not, by itself, proof of least privilege.
- An IAM policy export is design/configuration evidence; observed use and operational review may still be needed.

### Reviewer questions

1. What are the execution roles and trust policies for intake, customer API, and AI orchestration functions?
2. Can the AI orchestrator read only the intended claim data and write only triage notes?
3. Does any role permit claim-state changes, broad table access, bucket-wide reads, or unrelated administrative actions?
4. Which principals can change the tool registry, prompts, model endpoint, IAM roles, or function code?

### Disposition

Request sanitized IAM identity/resource policies and an explanation of each permission's business purpose. Refer detailed policy analysis to a qualified AWS/IAM practitioner if required.

---

## RN-04 — Agent tool authority requires more than a prompt-level prohibition

**Task:** T-STUDY-03  
**Question:** What should be established about the AI system's authority, tools, and lifecycle?

### Bounded answer

NIST's Generative AI Profile describes risks that vary across the AI lifecycle and deployment context. OWASP's 2026 Top 10 for Agentic Applications provides a more specific taxonomy, including agent goal hijack (ASI01), tool misuse and exploitation (ASI02), identity and privilege abuse (ASI03), memory and context poisoning (ASI06), and cascading failures (ASI08). ASI02, ASI03, and ASI06 are especially relevant prompts for this fixture. These sources support examining model, context, orchestration, tools, runtime, and evaluation as distinct but connected architectural concerns.

The fixture describes two tools—claim lookup and triage-note append—but does not include tool schemas, service identities, enforcement policies, or release controls. The statement that the model “cannot” update claim status is therefore not yet substantiated at the enforcement layer.

### Source support

- **R-06 — NIST AI RMF Generative AI Profile (AI 600-1).** Describes GAI risk across design, development, deployment, operation, and decommissioning, and notes that risks vary by scope and context.
- **R-07 — OWASP Top 10 for Agentic Applications 2026.** Provides an agent-specific risk taxonomy. The official index names ASI01 (Agent Goal Hijack), ASI02 (Tool Misuse and Exploitation), ASI03 (Identity and Privilege Abuse), ASI06 (Memory & Context Poisoning), and ASI08 (Cascading Failures), among others. These are risk prompts, not claims that Northstar has any of these vulnerabilities.
- **R-03 — AWS Lambda documentation.** Supports inquiry into the identity and permissions of the orchestration function's execution role.

### Applicability and limits

- The AI orchestration layer can call tools; this makes tool identity, authorization, argument validation, and side effects relevant.
- The fixture does not establish whether model output is directly executable, whether tools are independently policy-checked, or whether queue placement is a tool action.
- No adversarial testing, model evaluation, or provider configuration inspection was performed.

### Reviewer questions

1. What is the complete tool registry and schema, including hidden/internal functions?
2. Which identity is used for each tool call, and is authorization enforced independently of model instructions?
3. Can a tool call update claim state, change assignment, access documents, or trigger downstream actions?
4. Can document text or OCR output influence tool selection or arguments?
5. Are tool calls logged with caller identity, claim scope, arguments (safely redacted), result, and side effect?
6. Which changes to model, prompt, tools, retrieval context, and policy require approval and regression evaluation?

### Disposition

Treat the model/tool authority boundary as a P1 review question. Specialist AI security work is a referral candidate, not a conclusion from this desk research.

---

## RN-05 — Provider data handling cannot be inferred from “we use an external model”

**Task:** T-STUDY-04  
**Question:** What must be established about claim data sent to the external OCR/LLM provider?

### Bounded answer

The fixture says document content is sent to an external provider and that the provider may retain data for abuse monitoring. The actual provider, service tier, region, contract, data-processing terms, retention period, training-use policy, subprocessors, deletion process, and incident notification terms are unknown.

NIST AI 600-1 is useful lifecycle and risk-management guidance, but it cannot answer provider-specific contractual or configuration questions. AWS Cognito documentation is not evidence about the separate OCR/LLM provider.

### Source support

- **R-06 — NIST AI RMF Generative AI Profile.** Supports considering data and third-party lifecycle risks in GAI deployments.
- **F-02 and F-03.** The fixture's own statements are the only sources for the fact that content is sent to an unspecified provider and possible retention is mentioned. These are not independent provider evidence.

### Reviewer questions

1. What exact fields, document content, OCR output, prompts, metadata, and tool results are transmitted?
2. Which provider, model, service tier, region, and subprocessors process the data?
3. What retention applies to request content, abuse-monitoring records, backups, and support access?
4. Is customer content used for model training or service improvement, and what contractual/configuration setting controls that?
5. How are deletion, legal hold, incident notification, and provider exit handled?
6. Is there a minimized/redacted processing path, and what information must remain local?

### Disposition

Request the contract/data-processing schedule, provider configuration, data-flow inventory, and deletion/retention evidence. Legal and privacy applicability require qualified review; no compliance conclusion is made.

---

## RN-06 — CloudTrail, application logs, and AI activity records answer different questions

**Task:** T-STUDY-05  
**Question:** What should be established about observability and recoverability?

### Bounded answer

AWS CloudTrail guidance addresses governance and protection of CloudTrail event logs and their S3 storage. That is not equivalent to application-level traceability of customer requests, prompts, retrieved content, model/version, tool calls, human approvals, and resulting business actions. The fixture only states that CloudWatch receives application logs; it does not establish coverage, retention, redaction, access, correlation, or integrity.

F-02 says backups are configured. F-03 reports no full end-to-end recovery exercise with the AI provider unavailable. Those statements are not necessarily contradictory: backups can exist while dependency recovery and backlog reconciliation remain untested.

### Source support

- **R-09 — AWS CloudTrail security best practices.** Discusses least-privilege access to log storage and log integrity considerations.
- **R-01 — AWS Serverless Applications Lens.** Describes API Gateway logging as a way to understand service-consumer access behavior in the reference architecture.
- **F-02/F-03.** Provide the only Northstar-specific statements about logs, backups, and outage experience.

### Reviewer questions

1. Can one trace a claim from customer request through document intake, provider request, model response, tool calls, staff review, and status change?
2. Which sensitive fields are excluded or redacted from logs?
3. Who can alter or delete application, model, and tool audit records?
4. What are the recovery objectives and tested restoration steps for data, identity, queues, model provider, and staff operations?
5. How is work reconciled after provider outage, duplicate retry, or delayed response?
6. What evidence shows a complete restore and backlog reconciliation rather than merely a successful backup job?

### Disposition

Request log-field/retention design, access controls, backup configuration, restore test results, outage runbook, and reconciliation evidence. Do not claim a recovery failure without evidence.

---

## RN-07 — Standards mapping is a follow-on, not the first move

**Task:** T-ANALYZE-02  
**Question:** What role should NIST SP 800-53 play in this prototype?

### Bounded answer

NIST SP 800-53 Release 5.2.0 is a control catalogue with updates published on 2025-08-27. It can support a later, scoped mapping to access control, audit/accountability, contingency planning, system and communications protection, system integrity, and supply-chain topics. It does not establish which baseline applies to Northstar, whether a control is required by contract or law, or whether a control is implemented.

### Source support

- **R-05 — NIST SP 800-53 publication page and release notice.** The NIST page identifies Release 5.2.0 and summarizes affected controls and supplemental material.

### Disposition

Do not produce a broad control checklist in this prototype. First establish the architecture facts and decision questions; then ask the human reviewer whether a control mapping is useful and what criteria apply.
