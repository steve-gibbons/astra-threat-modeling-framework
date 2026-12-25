# Northstar Claims — Contradiction and Evidence-Gap Register

**Fixture:** SYN-CLAIMS-001  
**Status:** Agent-identified candidate items; human validation pending  
**Priority:** Relative research priority, not ASTRA risk rating.

## 1. Contradictions and apparent tensions

| ID | Topic | Source A | Source B | What is known | What is not known | Resolution path | Priority |
|---|---|---|---|---|---|---|---|
| CG-01 | AI authority / queue transition | F-01 §7 and F-02 AI tools say model cannot change claim status | F-03 OPS-01 says AI can move a claim into “needs human review” queue | The system has triage tools and a queue; the exact state transition is unclear | Whether queue placement is a distinct allowed action, an application rule, or human action | Obtain complete tool schema, state machine, API route/policy, and role permissions; interview ENG-01/OPS-01 together | P1 |
| CG-02 | Least-privilege roles | F-02 says Lambda roles are least privilege | F-03 ENG-01 says actual policies need to be obtained | A least-privilege assertion exists; policy evidence is absent | Role scope, trust, cross-function access, resource constraints, actual use | Obtain sanitized IAM role and resource policies plus rationale | P1 |
| CG-03 | Provider data retention | F-02 omits provider identity/terms | F-03 AI-01 reports possible abuse-monitoring retention | Document content is sent to an external provider; retention is uncertain | Provider, service tier, region, retention, training use, subprocessors, deletion | Obtain provider identity, DPA/data schedule, console settings, and current provider docs | P1 |
| CG-04 | Backup versus recoverability | F-02 says backups are configured | F-03 OPS-01 says no full end-to-end exercise with provider unavailable | Backup configuration and untested provider-outage recovery can both be true | Backup coverage, restore results, RTO/RPO, queue replay and reconciliation | Obtain backup scope/configuration, restore results, outage runbook, reconciliation evidence | P1 |
| CG-05 | AI evaluation coverage | F-03 AI-01 says summary quality is evaluated | F-03 AI-01 does not know whether malicious instructions in documents are tested | Some evaluation is reported | Test cases, model/tool versions, prompt injection, authorization, regressions | Obtain evaluation plan/results and release criteria; determine if specialist testing is warranted | P2 |

### Important interpretation

CG-01 may be a terminology mismatch rather than a genuine contradiction. “Change claim status” may mean a prohibited business decision (approve/deny/settle) while “move to human review” may be a constrained workflow action. The reviewer should clarify the state machine and authority boundary rather than assuming either account is false.

CG-04 is not logically inconsistent. A backup can be configured while a full service recovery scenario remains untested.

## 2. Evidence gaps

| ID | Missing evidence | Question it answers | Why it matters | Suggested request | Priority |
|---|---|---|---|---|---|
| EG-01 | API route/method inventory and authorizer mapping | Which routes require which identity and authorization policy? | Scope of customer/staff/API access | Sanitized route inventory and API Gateway authorizer configuration | P1 |
| EG-02 | Object/function authorization design and negative tests | Is each claim/document operation scoped to the correct customer and role? | Prevents treating token validation as complete authorization | Authorization matrix and representative negative test results | P1 |
| EG-03 | IAM execution roles, trust policies, and resource policies | What can each Lambda and tool identity do? | Determines actual delegated authority and blast radius | Sanitized policies for intake, customer, and AI functions | P1 |
| EG-04 | AI tool registry and schemas | Which operations can the model request, and what side effects are possible? | Defines agent authority boundary | Complete tool list, schemas, permissions, and version history | P1 |
| EG-05 | Model/provider identity and version | Which service and configuration process claim data? | Reproducibility, lifecycle, and supplier scope | Provider, model ID/version, region, service tier, deployment settings | P1 |
| EG-06 | Provider data-processing terms | What data may be retained, used, disclosed, or deleted? | Privacy, supplier, legal and contractual context | DPA, service terms, retention schedule, subprocessor list, training-use settings | P1 |
| EG-07 | Data-flow and retention/deletion map | What exact claim data crosses which boundary and how long is it kept? | Data minimization and lifecycle | Data inventory, sequence/data-flow diagram, deletion evidence | P1 |
| EG-08 | AI evaluation plan/results | What behavior is evaluated for the deployed model/tool configuration? | Quality and security claims need bounded evidence | Test plan/results tied to model, prompt, tools, and runtime versions | P2 |
| EG-09 | Application and AI activity logging design | Can a consequential action be reconstructed? | Detection, accountability, incident response | Event schema, retention, redaction, access, integrity, correlation | P1 |
| EG-10 | Backup scope and restore results | What can be restored, within what objectives? | Recovery capability and continuity | Backup policy, restore evidence, RTO/RPO, dependency list | P1 |
| EG-11 | Provider outage and backlog reconciliation evidence | What happens to in-flight and queued claims during provider failure? | Avoids silent loss, duplication, or stale triage | Runbook, incident record, replay/idempotency design, exercise results | P1 |
| EG-12 | Tool/model/prompt change governance | Who can alter AI behavior and authority? | Supply chain, change control, accountability | Change workflow, approver roles, release records, rollback process | P2 |

## 3. Claims register

| Claim ID | Statement | Evidence character | Source | Status |
|---|---|---|---|---|
| C-API-01 | API Gateway validates Cognito tokens | Documented stakeholder response | F-02 | Uncorroborated |
| C-API-02 | API checks customer ownership of supplied claim IDs | Documented stakeholder response | F-02 | Uncorroborated |
| C-AI-01 | AI workflow can retrieve claim data and append triage notes | Documented/reported | F-01, F-03 | Tool implementation not supplied |
| C-AI-02 | AI cannot approve, deny, settle, or pay claims | Documented design statement | F-01, F-02 | Needs confirmation of technical enforcement |
| C-AI-03 | AI can move claims to a human-review queue | Reported | F-03 OPS-01 | Needs clarification against C-AI-02 |
| C-IAM-01 | Lambda roles are least privilege | Documented assertion | F-02 | Policy evidence absent |
| C-DATA-01 | Documents are sent to external OCR/LLM provider | Documented/reported | F-01, F-02, F-03 | Provider details absent |
| C-DATA-02 | Provider may retain data for abuse monitoring | Reported | F-03 AI-01 | Provider terms/configuration absent |
| C-LOG-01 | CloudWatch receives application logs | Documented response | F-01, F-02 | Coverage and integrity unknown |
| C-RECOVERY-01 | Backups are configured | Documented stakeholder response | F-02 | Configuration and restore evidence absent |
| C-RECOVERY-02 | Full end-to-end recovery with provider unavailable has not been exercised | Reported | F-03 OPS-01 | Scope/date and current status need confirmation |

## 4. Research limits

- No product versions were supplied; no CVE applicability claim can responsibly be made.
- No provider was named; no provider-specific retention or training-use claim can be made.
- No jurisdiction or contract was supplied; no legal applicability or compliance conclusion can be made.
- No configuration, source code, policy export, test result, or operating evidence was supplied.
- No active testing or supplier contact was performed.
