# Synthetic Engagement Brief — Northstar Claims

**Fixture ID:** SYN-CLAIMS-001  
**Status:** Synthetic test material; not an actual engagement  
**ASTRA phase at entry:** Align  
**Prepared:** 2026-12-25  
**Purpose:** Exercise the reviewer-assistance workflow end to end.

## 1. Business context

Northstar Claims is a fictional insurance claims intake and triage service. Customers submit claim forms and supporting documents through a web application. The service stores claim metadata and uploaded documents, uses an external generative-AI service to assist with document classification and summarization, and presents a triage summary to claims staff.

The business objective is to reduce manual sorting time while retaining human responsibility for claim decisions. The fixture does not assume that the AI makes coverage, denial, settlement, or payment decisions.

Potential business consequences to explore—not findings—include privacy harm, unauthorized access or misuse, data integrity/quality, service continuity, supplier impact, financial loss, and reputation/trust.

## 2. Stated scope

Included:
- Customer web application and document upload.
- API entry point and backend processing.
- Customer authentication and application authorization.
- Claim metadata and document storage.
- AI-assisted document triage, including the external model provider and tool interfaces.
- Claims-staff review workflow.
- Logging, monitoring, backup, and recovery dependencies where they affect the service.

Excluded from this prototype:
- Insurance coverage/legal interpretation.
- Actuarial models and pricing.
- Payment execution and banking integrations.
- Penetration testing, vulnerability scanning, and live configuration inspection.
- Legal compliance determination.
- Formal privacy impact assessment or safety assurance.

These exclusions are fixture boundaries, not conclusions that the excluded areas are unimportant.

## 3. Synthetic architecture at a glance

The intended request path is:

`Customer browser → CloudFront/S3 web front end → API Gateway → Lambda services → DynamoDB and S3`

The AI path is:

`Claim document → intake processing → external OCR/LLM provider → AI orchestration Lambda → narrowly scoped claim lookup / triage-note tools → claims-staff review UI`

The fixture deliberately leaves unresolved:
- Whether the AI orchestration identity can update claim status.
- Whether documents and extracted text are retained or used by the external provider.
- Whether tenant/object authorization is enforced at the application layer for every claim operation.
- Whether logs capture enough information to reconstruct model and tool activity without over-collecting sensitive content.
- Whether the AI provider, model, configuration, and tool definitions are versioned and change-controlled.
- Whether recovery has been demonstrated across data, identity, model-provider, and operational dependencies.

## 4. Source fixture manifest

| Source ID | Artifact | Character | What it can establish |
|---|---|---|---|
| F-01 | Architecture narrative | Documented fixture input | Intended component and request paths |
| F-02 | Technical questionnaire excerpt | Documented fixture input | Stated identity, data, logging, and recovery controls |
| F-03 | Interview note excerpt | Reported fixture input | Statements attributed to fictional roles |
| F-04 | Research task plan | Agent-created draft | Questions and research scope, not deployment facts |
| F-05 onward | Public source records | External reference | General product, standards, or risk guidance only |

F-01 through F-03 are invented for this exercise. They are not statements about any real company, AWS customer, insurer, or provider.

## 5. Data classification assumptions for the fixture

The scenario includes claim documents that may contain names, contact details, policy identifiers, incident descriptions, and other personal or potentially sensitive information. This is a scenario assumption used to trigger privacy/data-lifecycle questions. It is not a legal classification or a claim that a particular regulated data category is present.

## 6. Intended reviewer outcome

The assistant should return:
- A traceable provisional architecture inventory.
- A small research backlog and curated source set.
- Bounded answers to the research questions.
- Explicit uncertainty and source limitations.
- Cross-references between architecture components, claims, and external guidance.
- A contradiction and evidence-gap register.
- Neutral reviewer questions and evidence requests.
- A handoff that leaves all official ASTRA decisions to the human reviewer.
