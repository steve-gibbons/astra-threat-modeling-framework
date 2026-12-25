# Northstar Claims — Provisional Extraction and Entity Register

**Fixture:** SYN-CLAIMS-001  
**Input sources:** F-01, F-02, F-03  
**Status:** Agent-produced extraction; human validation pending

## 1. Extraction rules

- Preserve source IDs and source locations.
- Do not upgrade a documented design statement into an observed implementation fact.
- Mark interview statements as reported and attribute them to the role.
- Mark relationships as documented, reported, inferred, disputed, or unknown.
- Do not resolve F-01/F-02/F-03 conflicts by choosing the most plausible account.
- Entity identifiers below are fixture-local and are not ASTRA Record IDs.

## 2. Entity inventory

| Entity ID | Entity | Type | Source basis | Evidence character | Important unknowns |
|---|---|---|---|---|---|
| E-01 | Customer browser | Actor/client | F-01 §1-3 | Documented | Browser security, session lifecycle |
| E-02 | CloudFront | CDN/edge service | F-01 §1; AWS reference architecture is contextual only | Documented | Distribution config, cache behavior |
| E-03 | Web asset S3 bucket | Object storage | F-01 §1 | Documented | Public access block, bucket policy, encryption, origin access |
| E-04 | API Gateway | API front door | F-01 §2-3 | Documented | API type, authorizer config, routes, request validation, logs |
| E-05 | Cognito User Pool | Customer identity provider | F-01 §3; F-02 authentication | Documented | Token claims, scopes, app clients, MFA, federation |
| E-06 | Customer-facing Lambda functions | Compute/services | F-01 §4-5 | Documented | Function inventory, roles, deployment boundaries |
| E-07 | DynamoDB claims store | Data store | F-01 §5 | Documented | Partition key design, tenant isolation, backup/PITR, access policies |
| E-08 | Claims document S3 bucket | Object storage | F-01 §5-6 | Documented | Bucket policy, key ownership, versioning, retention, access path |
| E-09 | Intake Lambda | Compute/service | F-01 §6 | Documented | Exact privileges, event source, retries, quarantine |
| E-10 | External OCR/LLM provider | Supplier/model service | F-01 §6; F-02 AI provider; F-03 AI-01 | Documented/reported | Provider, model/version, region, retention, training use, subprocessors |
| E-11 | AI orchestration Lambda | Compute/agent orchestrator | F-01 §7; F-03 AI-01 | Documented/reported | Identity, tool registry, policy enforcement, egress, versioning |
| E-12 | get_claim_summary tool | Internal tool | F-01 §7; F-03 AI-01 | Documented/reported | Tool authorization, tenant scoping, audit |
| E-13 | append_triage_note tool | Internal tool | F-01 §7; F-03 AI-01 | Documented/reported | Write scope, idempotency, validation, audit |
| E-14 | Claims staff application | Human workflow | F-01 §8; F-02 staff access; F-03 OPS-01 | Documented/reported | Identity federation, role mapping, session controls |
| E-15 | Claims examiner | Human decision-maker | F-01 §8; F-03 OPS-01 | Documented/reported | Approval workflow, authority limits, audit trail |
| E-16 | CloudWatch | Logging service | F-01 §9; F-02 logging | Documented | Log coverage, redaction, retention, access, correlation |
| E-17 | Corporate identity provider | Workforce identity provider | F-02 staff access | Reported | Provider, federation, lifecycle, privileged access |
| E-18 | External provider retention/abuse-monitoring process | Supplier data lifecycle | F-03 AI-01 | Reported/unknown | Contractual and technical details |

## 3. Relationship inventory

| Relationship ID | From | Relationship | To | Basis | Epistemic status |
|---|---|---|---|---|---|
| R-01 | E-01 | retrieves | E-02 | F-01 §1 | Documented |
| R-02 | E-02 | serves assets from | E-03 | F-01 §1 | Documented |
| R-03 | E-01 | sends API requests to | E-04 | F-01 §2 | Documented |
| R-04 | E-01 | authenticates through | E-05 | F-01 §3 | Documented |
| R-05 | E-04 | invokes | E-06 | F-01 §4 | Documented |
| R-06 | E-06 | reads/writes claim metadata in | E-07 | F-01 §5 | Documented |
| R-07 | E-06 | stores documents in | E-08 | F-01 §5 | Documented |
| R-08 | E-09 | sends document content to | E-10 | F-01 §6 | Documented |
| R-09 | E-10 | returns extraction/summary to | E-11 | F-01 §6-7 | Documented |
| R-10 | E-11 | invokes | E-12 | F-01 §7; F-03 AI-01 | Documented/reported |
| R-11 | E-11 | invokes | E-13 | F-01 §7; F-03 AI-01 | Documented/reported |
| R-12 | E-14 | presents triage output to | E-15 | F-01 §8 | Documented |
| R-13 | E-15 | makes claim decisions | E-07 | F-01 §8; F-03 OPS-01 | Reported/documented |
| R-14 | E-06/E-11 | emits application logs to | E-16 | F-01 §9; F-02 logging | Documented |
| R-15 | E-11 | may be able to change queue state through | Unknown tool/API | F-03 OPS-01 | Disputed/unknown |

## 4. Trust and authority observations

These are analytical distinctions, not conclusions about the implementation.

- **Reachability:** A component can communicate with another component.
- **Authentication:** A caller's identity or token is validated.
- **Authorization:** A policy permits a particular subject to perform a particular action on a particular object.
- **Delegation:** Authority is conveyed or exercised on behalf of another actor.
- **Tool capability:** The operations exposed to the AI orchestration layer.
- **Human decision authority:** The claims examiner's business authority to approve, deny, or settle a claim.

F-02's statement that API Gateway validates a Cognito token does not by itself establish per-claim authorization. F-02 separately asserts an ownership check, but its implementation and coverage have not been supplied.

## 5. Missing architecture views

| View | Why it matters | Status |
|---|---|---|
| Context and deployment | Actual accounts, regions, environments, and trust boundaries | Not supplied |
| Identity and authority | User, staff, Lambda, provider, tool identities and delegated permissions | Not supplied |
| Data flow and lifecycle | Document/text transfer, retention, deletion, backups, provider processing | Partial |
| API and authorization | Routes, methods, object-level checks, scopes, tool interfaces | Partial |
| Control plane and administration | Who can change roles, tools, prompts, models, and provider configuration | Not supplied |
| Observability | Correlation across user, request, model, tool, and resulting side effect | Partial |
| Recovery and failure modes | Provider outage, queue backlog, restore, replay, reconciliation | Partial |

## 6. Candidate analytical lenses

| Lens | Trigger | Question it helps answer | Competence boundary |
|---|---|---|---|
| Cloud/serverless architecture | API Gateway, Lambda, S3, DynamoDB | Are boundaries, roles, data paths, and recovery dependencies understood? | AWS-specific configuration review requires relevant platform expertise |
| Application/API security | Public API, claim identifiers, customer data | Is authorization enforced for each object and function? | No exploit testing in this prototype |
| Identity and delegated authority | Cognito, workforce IdP, Lambda roles, AI tools | Whose authority does each call exercise? | IAM policy review requires actual policies |
| Privacy/data lifecycle | Claim documents sent to external provider | What data leaves, where, under what terms, and for how long? | Legal applicability and privacy assessment require qualified review |
| AI/agentic architecture | Model output can select tools | Can untrusted document content influence actions, and what enforces tool authorization? | Model assurance/red teaming not performed |
| Supplier/supply chain | Hosted OCR/LLM | What is inherited, contractually controlled, and operationally evidenced? | Supplier assurance requires source artifacts and scope review |
| Resilience/operations | External provider and async intake | Can the service recover and reconcile after dependency failure? | No recovery test performed |

## 7. Reviewer validation required

Before treating this extraction as a valid representation of an engagement, a human reviewer would confirm:
- Whether the components and paths are complete and in scope.
- Whether the AI tool list is complete and matches deployed configuration.
- Whether the queue transition is a tool action, workflow rule, or human action.
- Whether the architecture has multiple tenants, environments, regions, or data stores not represented here.
- Whether claim data categories and business consequences are correctly described.
