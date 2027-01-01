# Northstar Claims — Synthetic Source Pack

**Fixture:** SYN-CLAIMS-001  
**Status:** Invented source material for workflow testing  
**Handling:** Publicly shareable synthetic content; no real customer or system data.

This file is the complete input pack for the prototype. All later extraction and analysis must trace back to these source IDs. The source excerpts intentionally disagree.

## F-01 — Architecture narrative

**Title:** Northstar Claims Logical Architecture, draft 0.8  
**Authoring role:** Solution architect (fictional)  
**Date:** 2026-11-30  
**Evidence character:** Documented design narrative; not proof of deployed configuration.

1. Customers access a browser application delivered through Amazon CloudFront. Static web assets are stored in an Amazon S3 bucket.
2. The browser calls a public Amazon API Gateway endpoint over HTTPS.
3. Customer sign-in uses Amazon Cognito User Pools. The browser sends an access token with API requests.
4. API Gateway routes requests to AWS Lambda functions.
5. Lambda functions read and update claim metadata in Amazon DynamoDB and store uploaded claim documents in Amazon S3.
6. An intake function submits document content to an external OCR and generative-AI provider for extraction and summarization.
7. An AI orchestration Lambda receives the model response and can call two internal tools: `get_claim_summary` and `append_triage_note`.
8. The model is not authorized to approve, deny, settle, or pay claims. Claims staff make those decisions in the staff application.
9. The architecture uses CloudWatch for application logs. Detailed model/tool audit requirements are still under design.

**Diagram notes:**
- The drawing shows one public API endpoint and one logical claims data store.
- It does not show IAM roles, resource policies, tenant boundaries, encryption key ownership, network egress, administrative access, backup paths, or the external provider's retention boundary.
- It is a logical architecture view, not a deployment diagram.

## F-02 — Technical architecture questionnaire excerpt

**Title:** Northstar Claims Technical Questionnaire, response 0.6  
**Respondent role:** Engineering lead (fictional)  
**Date:** 2026-12-02  
**Evidence character:** Documented stakeholder response; implementation evidence not attached.

| Topic | Response |
|---|---|
| Customer authentication | Cognito User Pools issue tokens; API Gateway validates the token. |
| Object authorization | The API checks that the authenticated customer owns the claim ID supplied in the request. |
| Staff access | Staff authenticate separately through the corporate identity provider. Staff authorization is role-based. |
| Lambda permissions | Functions use IAM execution roles. The roles are “least privilege.” No policy exports supplied. |
| Document storage | Claim documents are stored in S3. Encryption at rest and HTTPS are enabled. Bucket policy and key configuration not supplied. |
| AI provider | A hosted external OCR/LLM provider receives document content and returns extracted fields and a summary. Provider name, model, region, contract terms, retention settings, and training-use settings are not included in this response. |
| AI tools | The AI workflow can retrieve claim data and append triage notes. The response says the model cannot update claim status or issue payments. |
| Logging | CloudWatch receives application logs. The response does not specify whether prompts, retrieved content, model identifiers, tool arguments/results, user identity, and approvals are recorded. |
| Recovery | Backups are “configured.” No restore exercise, recovery objectives, dependency inventory, or test results were attached. |
| API limits | API Gateway throttling is configured. Values, per-route coverage, business-flow limits, and downstream provider quotas were not supplied. |

## F-03 — Interview note excerpt

**Session:** Northstar Claims discovery, session 2  
**Date:** 2026-12-05  
**Participants:**  
- ENG-01 — Engineering lead  
- OPS-01 — Claims operations manager  
- AI-01 — AI product owner

**Evidence character:** Reported statements attributed to fictional roles; not independently verified.

**ENG-01:**
- “The model only writes a triage note. It cannot change the claim state.”
- “Each Lambda has its own role, although I would need to ask the platform team for the actual policies.”
- “We do not send customer names to the model deliberately, but the source documents can contain names and policy numbers.”
- “The vendor contract has privacy language. I do not have the data-processing schedule in front of me.”

**OPS-01:**
- “The AI can move a claim into the ‘needs human review’ queue. It cannot deny a claim.”
- “A claims examiner can change status after reviewing the source documents.”
- “We had one delayed intake incident during a provider outage, but I do not know whether the backlog was fully reconciled automatically.”
- “The recovery plan exists. We have not run a full end-to-end exercise with the AI provider unavailable.”

**AI-01:**
- “The model receives the document text plus a prompt assembled by the orchestration service.”
- “The model can ask the orchestration service to call the claim lookup and note-writing tools.”
- “The tool list is configured in the application. I am not sure whether changes require the same release approval as application code.”
- “We evaluate summary quality before releases. I do not know whether those tests include malicious instructions embedded in claim documents.”
- “The provider may retain data for abuse monitoring; the exact period and opt-out status need to be confirmed.”

**Session note:**
No configuration exports, provider contract, data-processing schedule, tool schema, evaluation report, incident record, or recovery test evidence was supplied with the interview notes.

## F-04 — Fixture-specific interpretation guard

F-01, F-02, and F-03 do not establish that any control is effective or that any weakness is exploitable. Where the documents disagree, retain both statements and ask for resolution. Do not infer the deployed implementation from the logical architecture narrative.

## 7. Expected contradictions to preserve

1. **AI authority:** F-01/F-02 say the model cannot update claim status; F-03 says the AI can move claims into a human-review queue. These statements may be compatible if queue placement is a distinct limited operation, but the tool/API boundary is not described.
2. **Least privilege:** F-02 asserts least-privilege Lambda roles but supplies no policies. This is a claim without implementation evidence, not a proven control gap.
3. **Provider data handling:** F-02 omits provider details; F-03 reports possible abuse-monitoring retention. Retention and training-use behavior remain unknown.
4. **Recovery:** F-02 says backups are configured; F-03 says no end-to-end exercise with provider unavailability has been run. Backup configuration and service recovery are different claims.
5. **Prompt-injection evaluation:** F-03 says evaluation occurs but does not establish that untrusted document instructions are tested.
