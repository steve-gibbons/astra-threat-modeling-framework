# ASTRA Reviewer Competency and Analytical Lens Matrix

**Status:** Design scaffold and working inventory; not ratified ASTRA methodology, qualification standard, or practitioner certification  
**Baseline:** ASTRA Practitioner’s Manual v1.3.0 and current repository design guidance  
**Purpose:** Establish a practical model for reviewer roles, baseline competencies, specialist capabilities, analytical lenses, evidence expectations, competence boundaries, and market-facing terminology.

> This document is deliberately broader than the current Manual. It is a discovery and design artifact. It does not amend the ASTRA process, create mandatory reviewer qualifications, add RCIDs, prescribe specialist methods, or imply that ASTRA practitioners are qualified to perform every method named here.

## 1. Executive intent

ASTRA is a collaborative, business-driven security architecture and risk review methodology. Its value is not limited to threat enumeration. A credible review connects business purpose, system architecture, trust and authority, threats, privacy, evidence, uncertainty, operational realities, and actionable risk treatment.

The reviewer model should make that breadth visible without turning every practitioner into a universal specialist.

This document separates five things:

1. **Reviewer competencies:** capabilities needed to perform a sound ASTRA review.
2. **Professional roles:** the kinds of people who may lead, contribute to, or advise a review.
3. **Analytical lenses:** methods and bodies of knowledge that help answer particular questions.
4. **Evidence and competence boundaries:** what supports a conclusion and when a specialist is needed.
5. **Market vocabulary:** terms used by employers, practitioners, and buyers to describe related work.

The governing principle is:

> ASTRA reviewers must recognize relevant domains, ask useful questions, preserve evidence and uncertainty, and know when the question exceeds their competence. They do not need to personally perform every specialist analysis.

## 2. Design principles

### 2.1 Baseline competence is not universal specialization

A reviewer should be able to recognize common architecture and risk concerns, facilitate discovery, reason about trust boundaries and business consequences, and record defensible results. Specialist methods require demonstrated competence appropriate to the consequence and complexity.

### 2.2 Recognition is not performance

Recognizing that a system may require HAZOP, STPA, a penetration test, a privacy impact assessment, a formal safety case, or a cloud control assessment does not mean ASTRA has performed that work.

A suggested lens is a referral or planning decision until appropriately qualified people apply it and produce evidence.

### 2.3 Methods are selected by the question

Do not turn the lens catalogue into a checklist that is applied indiscriminately. Select methods based on architecture facts, operating context, plausible consequences, and unresolved questions. Multiple lenses may be complementary; some may be irrelevant.

### 2.4 Preserve epistemic distinctions

Keep documented facts, reported facts, direct observations, inferences, assumptions, disagreements, and unknowns distinct. Do not use confidence language to disguise missing evidence. Record source and source detail where available.

### 2.5 ASTRA remains an assessment and analysis framework, not an audit

The reviewer can identify control objectives, apparent gaps, design weaknesses, evidence limitations, and recommended treatment. That does not automatically constitute formal control testing, compliance attestation, certification, penetration testing, safety assurance, or risk acceptance.

### 2.6 Business consequences remain the organizing context

Use the existing Risk Context & Impact Domains (RCIDs) to explain why a concern matters. A technology, attack technique, framework, or analytical method is not itself an RCID.

### 2.7 Recommended practices do not silently become mandates

Only requirements established by the governing Manual should be represented as ASTRA requirements. This document's matrices are guidance candidates until explicitly reviewed and adopted.

## 3. Reviewer competency model

The following competencies describe capabilities, not job titles. A review team may distribute them across several people.

| Competency | Baseline reviewer capability | Specialist depth may include | Evidence of capability |
|---|---|---|---|
| Business and mission context | Understand purpose, stakeholders, criticality, constraints, and intended outcomes | Enterprise architecture, business architecture, mission analysis, product strategy | Can explain the system's purpose and material business dependencies without substituting assumptions for stakeholder input |
| Architecture literacy | Read system context, component, deployment, sequence, and data-flow views; identify boundaries and dependencies | Distributed systems, cloud-native architecture, OT/CPS, embedded systems, telecom, aerospace, medical systems | Can reconstruct relevant actors, components, interfaces, trust boundaries, and operating context |
| Threat analysis | Identify assets, actors, attack surfaces, trust assumptions, threats, abuse, and plausible attack paths | STRIDE, LINDDUN, attack trees, adversary emulation, specialized domain threat modeling | Can explain a threat scenario and its assumptions, not merely name a technique |
| Risk analysis | Connect technical conditions to business consequences; distinguish likelihood, impact, inherent and residual risk | Quantitative risk analysis, FAIR, safety/risk engineering, enterprise risk | Can explain prioritization and uncertainty within ASTRA's defined risk model |
| Evidence evaluation and provenance | Trace statements to people, documents, diagrams, tests, or observations; distinguish evidence character | Digital forensics, assurance evidence, data lineage, formal verification | Can identify what is known, reported, inferred, assumed, disputed, or unknown |
| Governance and assurance | Understand accountability, control objectives, risk ownership, regulatory context, and treatment decisions | NIST RMF, ISO management systems, SOC reporting, regulated-industry assurance | Can identify relevant obligations and limits without claiming an audit or attestation |
| Identity, trust, and authority | Analyze actors, identities, authentication, authorization, delegation, privilege, and accountability | IAM/PAM, federation, PKI, workload identity, authorization engineering | Can trace who or what can perform which action, on whose behalf, and under what policy |
| Data and privacy literacy | Trace sensitive information, purposes, flows, retention, access, and disclosure | Privacy engineering, DPIA, data governance, records management, privacy threat modeling | Can identify data subjects, information flows, processing context, and privacy questions |
| Operational and resilience literacy | Understand deployment, operations, monitoring, incident response, dependencies, continuity, and recovery | SRE, reliability engineering, business continuity, disaster recovery, safety engineering | Can identify operational assumptions, failure propagation, recovery dependencies, and evidence gaps |
| Supply-chain literacy | Identify suppliers, services, components, software dependencies, build and update paths | TPRM, software supply-chain assurance, hardware/firmware provenance | Can map inherited trust and dependencies, including who provides evidence |
| Facilitation and communication | Conduct constructive interviews, challenge assumptions, resolve ambiguity, and explain findings to mixed audiences | Executive facilitation, conflict resolution, organizational change | Can obtain useful information without adversarial or leading questioning |
| Decision support | Produce prioritized, traceable, feasible recommendations; distinguish advice from decision authority | Architecture governance, portfolio risk, investment and remediation planning | Can state options, trade-offs, residual concerns, accountable owners, and decisions needed |

### 3.1 Suggested capability descriptors

Use these descriptors when documenting reviewer coverage. They are not grades, certifications, or a substitute for evidence.

- **Awareness:** recognizes the domain and knows when it may matter.
- **Working:** can conduct ordinary discovery and analysis within a bounded scope.
- **Specialist:** has demonstrated depth to apply the relevant specialist method or make domain-specific conclusions.
- **Not established:** capability has not been demonstrated or cannot be relied upon for this engagement.

Do not infer capability from job title, years of service, certification acronyms, or self-description alone. Record the basis for a material competence claim when it affects scope or reliance.

### 3.2 Team composition

A lead reviewer need not personally hold every specialist capability. The engagement should identify:
- who leads and facilitates the ASTRA process;
- who supplies architecture and domain knowledge;
- who performs any specialist analysis;
- who owns business risk and treatment decisions; and
- which questions remain outside the team's competence or evidence.

The same person may fill several capacities. A role assignment does not automatically establish authorization, independence, or technical competence.

## 4. Professional role families

These are role families for recruitment, team composition, and audience discovery. They are not fixed ASTRA roles or mandatory staffing slots.

| Role family | Typical contribution to an ASTRA review | Common market vocabulary | Boundary to preserve |
|---|---|---|---|
| Security architect / security architecture reviewer | Architecture security, design trade-offs, trust boundaries, reference patterns, security requirements | Security architecture assessment, design review, architecture assurance, secure by design | A design review is not automatically penetration testing or formal certification |
| Threat modeling / product security practitioner | Threat scenarios, abuse cases, attack surfaces, secure SDLC integration | Threat modeling, product security, application security, abuse-case analysis | A model is not proof that all vulnerabilities were found |
| GRC / technology risk advisor | Business context, governance, control objectives, risk analysis, treatment and reporting | Technology risk, cyber risk, GRC, risk assessment, control effectiveness | ASTRA does not become an audit or compliance attestation |
| Application / software security specialist | Application, API, identity, code, dependency, and deployment concerns | AppSec, API security, secure SDLC, SAST, DAST, SCA, DevSecOps | Tool outputs need interpretation and context |
| Cloud / platform / infrastructure architect | Cloud control planes, network, workload, identity, container, and operational architecture | Cloud security, cloud architecture, Kubernetes, infrastructure as code, zero trust | Provider certifications do not establish the security of a particular deployment |
| Privacy / data protection specialist | Personal data, processing purposes, privacy risks, lifecycle, disclosure, and data-subject impact | Privacy engineering, data protection, DPIA, privacy by design | A privacy lens does not itself satisfy jurisdiction-specific legal obligations |
| Third-party / supply-chain risk specialist | Supplier dependencies, inherited controls, service providers, software and hardware provenance | TPRM, supplier assurance, SBOM, software supply-chain security | Supplier questionnaires and attestations are evidence inputs, not proof of effective controls |
| Operations / resilience / reliability specialist | Failure modes, operational dependencies, monitoring, recovery, continuity, and degraded modes | Operational resilience, SRE, reliability engineering, BC/DR, high availability | Reliability and availability analysis is not interchangeable with safety analysis |
| OT / CPS / functional safety specialist | Industrial, embedded, autonomous, and cyber-physical architecture; hazards and unsafe control | OT security, ICS/SCADA, CPS, functional safety, safety engineering | Requires domain competence; ASTRA must not imply it performs formal safety assurance |
| AI / ML / autonomous-systems specialist | Model, data, context, agent authority, tool use, evaluation, and lifecycle | AI security, ML security, LLM security, AI risk, agentic systems, model risk | AI governance, model evaluation, and safety claims need explicit scope and evidence |
| Business / product / service owner | Mission, intended use, operating constraints, impact, risk tolerance, and acceptance decisions | Product risk, business continuity, service ownership, product governance | Technical reviewers do not assume business risk ownership |

## 5. Analytical lens catalogue

This catalogue is a discovery aid. It should eventually be cross-referenced to the existing emerging-technology profiles and AI architecture assessment rather than duplicating their detailed prompts.

For each lens, distinguish:
- **Trigger:** evidence or architecture context that makes the lens relevant.
- **Question answered:** what the method contributes.
- **Evidence:** what would support a meaningful result.
- **Competence boundary:** what ASTRA reviewers may do versus what requires specialist performance.

### 5.1 Core ASTRA lenses

| Lens | Trigger / purpose | Candidate evidence | Boundary |
|---|---|---|---|
| STRIDE | Threats involving spoofing, tampering, repudiation, information disclosure, denial of service, or elevation of privilege | Architecture, actors, trust boundaries, data flows, threat scenarios | Core threat-modeling lens; does not replace implementation testing |
| LINDDUN | Privacy threats involving linkability, identifiability, non-repudiation, detectability, disclosure, unawareness, or non-compliance | Data flows, data subjects, purposes, retention, sharing, processing context | Core privacy threat-modeling lens; not legal advice or a complete DPIA |
| Business-context and RCID analysis | Determine why a technical or operational condition matters | Business Context Questionnaire, stakeholder interviews, criticality, constraints, impact context | Use the existing RCIDs; do not invent a new category for each technology |

### 5.2 Application, software, and API security

| Lens / reference | Trigger / purpose | Candidate evidence | Boundary |
|---|---|---|---|
| OWASP Top 10 | Common web application risk discovery | Application architecture, data flows, authentication and authorization design | Awareness and mapping aid; not a complete test plan |
| OWASP ASVS | Structured application security requirements and verification criteria | Requirements, design evidence, test results, implementation evidence | Formal verification requires defined scope and competent testing |
| OWASP API Security Top 10 | APIs expose data or operations across trust boundaries | API inventory, schemas, authorization model, rate limits, logs, test evidence | A checklist does not establish that every API was tested |
| SAST / DAST / SCA | Code, runtime, or dependency analysis is relevant | Tool configuration, scope, findings, triage, build artifacts | ASTRA may review results and coverage; tool execution and validation are separate activities |
| Secure SDLC / DevSecOps | Security decisions span design, development, build, deployment, and operations | Pipeline design, gates, repositories, secrets, build provenance, release process | Do not equate tool presence with effective lifecycle integration |

### 5.3 Cloud, infrastructure, and platform architecture

| Lens / reference | Trigger / purpose | Candidate evidence | Boundary |
|---|---|---|---|
| Cloud security architecture | Hosted services, shared responsibility, control planes, multi-tenancy, or cloud migration | Account/subscription layout, IAM, network, logging, encryption, configuration, provider responsibilities | Provider compliance reports do not prove customer configuration |
| Container and Kubernetes security | Container orchestration, cluster control planes, workload identity, admission, secrets, or service mesh | Cluster topology, namespaces, RBAC, network policy, image provenance, admission controls | Cluster-specific validation requires platform expertise |
| Infrastructure as Code (IaC) | Infrastructure is defined, reviewed, and deployed through code | Repositories, modules, state, policy checks, pipeline permissions, drift records | Static checks do not establish runtime state |
| Zero Trust Architecture | Explicit resource access, dynamic policy, identity and device context, segmentation | Identity flows, policy decision/enforcement points, device posture, resource boundaries | Do not use “zero trust” as a synonym for MFA or a product category |
| Network/security architecture | Segmentation, routing, remote access, gateways, and trust boundaries matter | Network diagrams, rulesets, ingress/egress paths, remote access design | A diagram is not proof of effective deployed configuration |

### 5.4 Identity, trust, and cryptography

| Lens / reference | Trigger / purpose | Candidate evidence | Boundary |
|---|---|---|---|
| IAM / PAM | Human, service, administrative, or privileged identities | Identity lifecycle, role/attribute policy, privileged workflows, access reviews | A role list alone does not establish least privilege |
| Federation and delegated identity | Cross-domain trust, delegated access, impersonation, or identity brokering | Protocol flows, claims, audiences, token lifetime, trust configuration | Protocol expertise may be required to validate implementation |
| Workload / machine identity | Services, agents, devices, and automation act without a human session | Identity issuance, binding, rotation, credential storage, authorization | Do not treat a shared secret as a robust workload identity model |
| PKI and certificate lifecycle | Certificates establish identity, trust, signing, or encryption | Trust anchors, issuance, renewal, revocation, key custody, validation paths | Cryptographic design and implementation require specialist review when consequential |
| Secrets management | Credentials and keys are stored, injected, used, rotated, and recovered | Secret stores, access paths, logs, rotation, incident procedures | Presence of a vault does not establish correct use |
| Cryptographic architecture | Encryption, signatures, key management, or protocol design are security-critical | Data classification, algorithms, key hierarchy, custody, recovery, lifecycle | ASTRA should identify questions and evidence; do not invent or certify cryptographic designs |

### 5.5 Privacy, data governance, and information lifecycle

| Lens / reference | Trigger / purpose | Candidate evidence | Boundary |
|---|---|---|---|
| Privacy engineering / privacy threat modeling | Personal or sensitive information is collected, inferred, linked, shared, or retained | Data-flow maps, purposes, data subject groups, retention, consent/authority, sharing | Legal interpretation belongs to qualified counsel/privacy officers |
| DPIA / PIA | Processing may create material privacy impacts or a formal assessment is required | Processing inventory, necessity, proportionality, risks, mitigations, consultation | ASTRA may identify the trigger; it does not automatically constitute a DPIA |
| Data governance and lineage | Data ownership, authority, quality, movement, or derivation affects decisions | Data catalogues, lineage, source systems, stewardship, quality rules | Do not assume a diagram is complete lineage evidence |
| Records and information lifecycle | Retention, legal hold, archival, deletion, residency, or disposition matters | Retention schedules, data maps, legal holds, deletion evidence, contracts | Jurisdiction-specific requirements need appropriate legal/compliance expertise |
| Data integrity and provenance | Decisions depend on trustworthy, complete, timely, or attributable data | Source records, transformations, validation, reconciliation, audit trails | Integrity checks do not prove that source data is truthful |

### 5.6 Third-party, software, and hardware supply chain

| Lens / reference | Trigger / purpose | Candidate evidence | Boundary |
|---|---|---|---|
| Third-party risk management (TPRM) | A supplier or service provider participates in delivery or operation | Contracts, SOC reports, certifications, due diligence, service architecture, incidents | Supplier assertions are not independent verification |
| Software supply-chain security | External packages, build systems, registries, or deployment pipelines affect trust | SBOM, dependency graph, signing, provenance, build attestations, update process | An SBOM is inventory, not proof of safety or integrity |
| Hardware / firmware provenance | Firmware, device components, hardware roots of trust, or updates matter | Bill of materials, firmware inventory, supplier evidence, signing and update controls | Hardware assurance may require specialized lab or vendor evidence |
| Supplier concentration and exit risk | Critical functions depend on a small number of suppliers or difficult-to-replace services | Dependency maps, concentration analysis, exit plans, portability tests | Business and procurement owners must validate feasibility |

### 5.7 Operational resilience, reliability, and continuity

| Lens / reference | Trigger / purpose | Candidate evidence | Boundary |
|---|---|---|---|
| SRE / service reliability | Service objectives, error budgets, operational dependencies, or failure behavior matter | SLOs/SLIs, incident history, monitoring, capacity, dependency maps | Reliability metrics do not establish security |
| Reliability engineering | Component failure, cascading failure, redundancy, or degraded operation matters | Failure data, architecture, failure analysis, redundancy and recovery tests | Quantitative reliability claims require defensible data and assumptions |
| Business continuity / disaster recovery | Critical services need recovery under disruption | BIA, RTO/RPO, recovery plans, exercise results, backup evidence | Plan existence is not evidence of recoverability |
| Operational resilience | Important services must remain within tolerable disruption | Service maps, impact tolerances, dependency tests, scenario exercises | Formal regulatory resilience obligations need domain-specific interpretation |
| Incident response and detection engineering | Detection, containment, response, or evidence reconstruction is material | Logging architecture, alert logic, playbooks, exercise results, telemetry coverage | ASTRA review is not a penetration test or incident-response exercise |

### 5.8 OT, cyber-physical systems, safety, and hazard analysis

This is a high-consequence specialist area. The repository's [emerging-technology architecture profiles](emerging-technology-architecture-profiles.md) already identify complementary methods including ISA/IEC 62443, HAZOP, FMEA/FMECA, Fault Tree Analysis, LOPA, STPA, and MITRE ATT&CK for ICS. This matrix should remain the reviewer/competency index and avoid creating a competing method catalogue.

| Lens / reference | Trigger / purpose | Candidate evidence | Boundary |
|---|---|---|---|
| OT / ICS security; ISA/IEC 62443 | Software or connected devices monitor or control physical processes | OT topology, zones/conduits, remote access, safety/security separation, operating constraints | Specialist OT expertise; do not assume enterprise IT controls transfer unchanged |
| HAZOP | Process deviations could create hazardous consequences | Process design intent, parameters, deviations, causes, consequences, safeguards | Formal HAZOP requires trained facilitation and appropriate process expertise |
| FMEA / FMECA | Component, process, or human failure may have material effects | Failure modes, local/system effects, detection, criticality assumptions | Do not present a casual checklist as a formal FMEA |
| Fault Tree Analysis | Combinations of failures or events could produce an undesirable top event | Defined top event, causal logic, dependencies, supporting reliability data | Quantitative claims require defensible probabilities and assumptions |
| LOPA | Independent protection layers are credited to reduce process risk | Scenario definition, initiating event, independent protection layers, evidence | Requires process-safety competence; independence assumptions matter |
| STPA | Complex control, feedback, autonomy, or unsafe control actions may create hazards | Controllers, control actions, process models, feedback, constraints | Requires systems-theoretic safety competence |
| MITRE ATT&CK for ICS | Characterize adversary behavior in industrial environments | System architecture, relevant tactics/techniques, incident or threat intelligence | Knowledge base, not a risk assessment or safety method |
| Functional safety / safety case | Safety-related functions or assurance claims are in scope | Safety requirements, lifecycle evidence, hazard logs, validation, safety case | ASTRA must not claim functional-safety certification or safety assurance |

**Important distinction:** an RCID for Customer Safety / Human Harm captures consequence context. It does not establish that the reviewer can perform hazard analysis or demonstrate a system is acceptably safe.

### 5.9 AI, ML, LLM, and autonomous systems

The repository already contains a separate [AI architecture domain assessment](ai-architecture-domain-assessment.md) with six candidate layers: model and learned behavior; data, knowledge, and context; orchestration, agency, and delegation; tools, connectors, and external action; runtime, infrastructure, and isolation; and evaluation, governance, and lifecycle.

Use that assessment as the detailed source. This matrix adds reviewer capability and referral framing, not a duplicate AI checklist.

| Lens / reference | Trigger / purpose | Candidate evidence | Boundary |
|---|---|---|---|
| AI/ML architecture and model risk | A model materially influences decisions, predictions, or outputs | Model cards, training/evaluation data provenance, model version, deployment and monitoring | Model-risk conclusions require relevant ML competence |
| LLM application security | LLMs process untrusted input, retrieve data, or generate content used by people or systems | Prompt/context construction, retrieval permissions, output handling, evaluation results | Prompt filters alone are not a security boundary |
| Agentic systems and delegated authority | Agents plan, select tools, delegate, maintain memory, or take consequential actions | Agent identity, tool registry, authorization enforcement, approvals, logs, limits, rollback | Model instructions do not replace independent authorization |
| AI supply chain | Models, datasets, weights, tool servers, frameworks, or hosted inference are dependencies | Provenance, publisher, version, signatures, update/rollback, contracts | A model name or vendor assertion is insufficient provenance |
| AI evaluation and red teaming | Release decisions depend on model behavior or safeguards | Test design, configuration, evaluation results, limitations, deployment correspondence | A passing evaluation is bounded by the tested model/configuration |
| Human-AI interaction and oversight | People rely on, supervise, override, or are affected by AI decisions | User research, workflow, escalation, override, accountability, incident records | Human oversight claims must be tested against actual authority and operating practice |

### 5.10 Human factors, organizational, and socio-technical analysis

| Lens / reference | Trigger / purpose | Candidate evidence | Boundary |
|---|---|---|---|
| Human factors engineering | User behavior, workload, interface design, or operator error affects outcomes | Task analysis, usability tests, operational observations, error reports | Requires appropriate human-factors methods for high-consequence claims |
| Organizational change and operating model | Controls depend on roles, procedures, training, or handoffs | RACI/ownership, procedures, training, change records, escalation paths | A documented process may not match actual practice |
| Insider risk | Authorized users can misuse, exceed, or accidentally exercise authority | Privilege maps, separation of duties, monitoring, workflow, case patterns | Avoid assuming malicious intent from ordinary errors or anomalies |
| Safety culture and escalation | Staff may be unable or unwilling to report unsafe or insecure conditions | Reporting channels, escalation records, interviews, near-miss practices | Sensitive organizational findings require careful handling and context |
| Automation bias and over-reliance | Automated recommendations or decisions are trusted without sufficient challenge | Human review workflow, override rates, user studies, decision records | Do not treat a nominal human approval step as meaningful oversight |

## 6. Cross-cutting concepts that deserve explicit reviewer vocabulary

These concepts recur across multiple lenses and should not be buried inside one technology profile.

| Concept | Reviewer question |
|---|---|
| Authority | What can this person, service, device, model, or agent cause to happen? |
| Delegation | Whose authority is being exercised, and can it be transferred or expanded? |
| Trust boundary | What changes when information, identity, control, or execution crosses this boundary? |
| Provenance | Where did this artifact, model, dataset, instruction, configuration, or assertion originate? |
| Integrity | What prevents or detects unauthorized change to behavior-shaping inputs and outputs? |
| Freshness | Is the information, model, policy, credential, or dependency current? |
| Observability | Can the organization reconstruct important actions, decisions, failures, and side effects? |
| Reversibility | Can an action be stopped, undone, contained, or compensated for? |
| Boundedness | Are scope, privilege, time, cost, concurrency, retries, and side effects constrained? |
| Resilience | What degrades, fails, propagates, recovers, or remains unavailable? |
| Accountability | Who owns the outcome and has authority to accept residual risk? |
| Human impact | Who may be harmed, excluded, misled, surveilled, or deprived of service? |
| Concentration | What critical capability or information depends on one provider, identity, location, or component? |
| Exit and portability | Can the organization migrate, replace, recover, or terminate the dependency? |

## 7. Marketing and discovery vocabulary

### 7.1 Primary positioning candidate

**Business-driven security architecture assessment**

Supporting description:

> Threat modeling, architecture assurance, technical risk assessment, privacy analysis, and evidence-based recommendations—grounded in business context and designed to produce practical decisions.

This language is intended to make ASTRA discoverable to both technical and GRC audiences without claiming equivalence to audits, penetration tests, certifications, or specialist safety assessments.

### 7.2 High-value search terms

| Term | Marketing value | Use carefully because |
|---|---|---|
| Security architecture assessment / review | Directly describes the work and matches architect role vocabulary | Define scope and avoid implying formal certification |
| Architecture assurance | Communicates scrutiny of design assumptions and properties | May imply a formal assurance case in some industries |
| Threat modeling | Established, recognizable core term | Too narrow if used as the only description |
| Technical risk assessment | Connects architecture issues to business risk | Do not imply quantitative analysis unless performed |
| Product security | Reaches engineering and product organizations | ASTRA is not a product-security program by itself |
| Application security / API security | Searchable, concrete technical domains | Distinguish design review from code testing |
| Secure by design / security by design | Connects early architecture decisions to security | Avoid claiming a certification or regulatory status |
| GRC / technology risk | Reaches governance and enterprise-risk practitioners | Preserve ASTRA's non-audit boundary |
| Privacy engineering / privacy threat modeling | Surfaces the privacy dimension | Do not imply legal advice or complete DPIA |
| Third-party / supplier / software supply-chain risk | Makes dependency and inherited trust visible | Do not imply supplier certification |
| Cloud security architecture | High-value architecture vocabulary | Be precise about provider versus customer responsibility |
| DevSecOps / secure SDLC | Connects architecture review to delivery lifecycle | Do not equate pipeline tools with secure outcomes |
| Operational resilience / reliability | Broadens the conversation beyond confidentiality | Distinguish resilience from safety and security |
| AI security / AI architecture risk | Makes the emerging AI work discoverable | State exact coverage and evidence limits |
| Evidence-based assessment / traceability | Highlights defensibility and provenance | Do not imply independent audit assurance |

### 7.3 Differentiators to emphasize

- Business-contextualized architecture and threat analysis.
- Connection between technical conditions and real-world consequences.
- Explicit distinction among facts, reports, observations, inferences, assumptions, disagreements, and unknowns.
- Traceability from findings and recommendations to supporting evidence.
- Cross-functional review that includes business, technology, operations, privacy, and governance.
- Actionable risk treatment without assuming risk-acceptance authority.
- Lightweight and adaptable process using familiar work products.
- Recognition of specialist methods and competence boundaries.
- Tool-independent methodology and offline-capable workflow direction (once the application/package design is implemented and validated).

### 7.4 Terms not to claim without additional substantiation

| Claim / term | Why it is constrained |
|---|---|
| Certified ASTRA practitioner | Requires a defined qualification, assessment, governance, and maintenance program |
| Security audit / compliance audit | Conflicts with ASTRA's stated non-audit purpose |
| Compliance certification / attestation | Requires formal scope, criteria, evidence, independence, and authority |
| Penetration test / vulnerability assessment | Requires technical testing scope and execution not implied by architecture review |
| Safety assurance / safety certification | Requires qualified safety methods, evidence, and often independent assurance |
| Quantitative risk analysis | Requires a defined quantitative method and defensible data |
| Continuous assurance / continuous control monitoring | Requires an operating capability and ongoing evidence collection |
| Zero Trust assessment | Requires defined criteria and a specific assessment approach |
| AI assurance / model certification | Requires bounded criteria, model/configuration-specific evidence, and competent evaluation |
| Privacy compliance assessment | Requires jurisdictional and legal scope beyond generic privacy threat discovery |

## 8. Current repository coverage and candidate gaps

This section prevents the new matrix from duplicating or contradicting existing work.

| Topic | Existing repository coverage | Matrix treatment / remaining work |
|---|---|---|
| STRIDE and LINDDUN | Core ASTRA lenses and Manual context | Preserve as core; map reviewer competencies and evidence expectations |
| Emerging technology and architecture profiles | [Existing design note](emerging-technology-architecture-profiles.md) includes candidate lens selection, including OT, HAZOP, FMEA/FMECA, FTA, LOPA, STPA, and ATT&CK for ICS | Cross-link and align terminology; do not recreate its detailed trigger logic |
| AI architecture | [Existing AI domain assessment](ai-architecture-domain-assessment.md) with six layers and cross-cutting properties | Cross-link; add role competence, evidence, and specialist boundaries |
| Business context, RCIDs, records | Manual v1.3.0 | Preserve existing method and vocabulary; no new RCIDs |
| GRC, controls, assurance | Manual and ASTRA philosophy address governance and non-audit review | Clarify control-effectiveness vocabulary and boundary from audit/attestation |
| Privacy | LINDDUN and RCID coverage | Expand privacy engineering, data governance, DPIA referral, lifecycle vocabulary |
| Cloud, application, API, DevSecOps | Present in emerging-technology and architecture context to varying degrees | Normalize into searchable role/lens matrix; verify depth before claiming coverage |
| Identity, authority, delegation | Present in technical discovery and AI guidance | Make workload identity, non-human identity, authorization, and delegated authority explicit |
| Supply chain / TPRM | Core ASTRA principle and architecture discovery | Expand software, hardware, firmware, build, model, and supplier provenance |
| Resilience / reliability | RCID and architecture questionnaire context | Add failure analysis, recovery, operational resilience, and SRE vocabulary |
| Human factors / organizational | Collaboration and interviews are established; specific analytical treatment is less explicit | Develop prompts and examples; avoid turning general facilitation into specialist human-factors claims |
| Functional safety | Consequence category exists; complementary safety lenses appear in emerging-technology guidance | Clarify referral triggers and specialist boundary; do not imply ASTRA safety assurance |
| Reviewer qualification | No formal certification/qualification model established | Define competency evidence and team composition guidance; avoid credential gatekeeping |

## 9. Candidate blind spots to investigate

These are candidate gaps, not findings that ASTRA currently fails in every area.

### 9.1 Safety consequence versus safety analysis

ASTRA can record Customer Safety / Human Harm as an impact domain. It must also help reviewers recognize when software or architecture risks require hazard analysis, functional safety, or a safety case. This is a particularly important boundary for autonomous vehicles, robotics, aerospace, medical devices, industrial systems, and automated physical processes.

### 9.2 Reliability and resilience beyond availability labels

Availability is an impact domain; reliability and resilience are disciplines. Consider cascading failure, degraded modes, dependency concentration, recoverability, recovery testing, and operational tolerance.

### 9.3 Authority beyond conventional human IAM

Non-human identities, agents, workload identity, delegated authority, service accounts, automation, and cross-system authorization deserve explicit treatment. Authentication, authorization, delegation, and accountability must remain distinct.

### 9.4 Information governance beyond confidentiality

Data ownership, authoritative sources, lineage, quality, retention, disposition, residency, legal hold, and data stewardship may create material enterprise risk even when confidentiality is not the primary concern.

### 9.5 Build, update, and model supply chains

Supplier risk should include code repositories, build services, CI/CD, package registries, SBOM, firmware, signed updates, model weights, datasets, tool servers, and inference services.

### 9.6 Human factors and operating reality

A documented approval step may not represent meaningful oversight. A control may be unusable under operational pressure. A system may depend on training, handoffs, escalation, or human intervention that is not realistically available.

### 9.7 Concentration, exit, and dependency resilience

Architecture review should ask whether a critical capability depends on a single supplier, region, identity provider, model provider, data source, administrator, or recovery path—and whether the organization can replace or exit it.

### 9.8 Evidence quality and assurance semantics

The framework should distinguish design intent, implementation evidence, operating evidence, test results, independent assurance, supplier assertion, and management representation. A document's existence is not proof that the described control operates.

## 10. Reviewer workflow integration

The matrix should support the existing ASTRA phases without changing them.

| ASTRA phase | Competency / lens use |
|---|---|
| Align | Identify business purpose, stakeholders, criticality, constraints, applicable domains, and likely specialist needs |
| Study | Read architecture and evidence; identify trust boundaries, dependencies, data, authority, operations, and unknowns |
| Target | Select relevant analytical lenses; explain why they apply; scope specialist participation where necessary |
| Review | Facilitate discovery, challenge assumptions, capture attribution, preserve disagreements, and request evidence |
| Analyze | Connect evidence to scenarios and RCIDs; distinguish conclusions from limitations; prioritize recommendations and specialist referrals |

A lens recommendation should record, at minimum:

- Candidate lens and question it answers.
- Triggering architecture fact or source statement.
- Why the question matters to this engagement.
- Decision-sensitive unknowns.
- Expected evidence.
- Required competence and whether it is available.
- Disposition: apply, refer to specialist, ask follow-up, defer, or not applicable.
- Resulting ASTRA record references, if analysis produces records.

A suggested lens must not be recorded as performed work. A missing trigger in incomplete documentation must not be treated as proof that the domain is absent.

## 11. Suggested companion artifacts

The matrix is the parent index. The following artifacts can be developed incrementally, only where they add practical value.

| Artifact | Purpose | Priority |
|---|---|---|
| Reviewer role cards | One-page role summaries, contributions, baseline capabilities, specialist boundaries | High |
| Competency self/peer assessment worksheet | Record demonstrated capability and evidence for a particular engagement | High |
| Lens selection decision guide | Select relevant methods from architecture facts and consequences | High; reuse existing emerging-tech logic |
| Specialist referral record/template | Capture trigger, question, required competence, evidence, result, and limitations | High |
| Evidence quality and assurance vocabulary | Distinguish design, implementation, operational, test, supplier, and independent evidence | High |
| Marketing message map | Audience, problem, recognized search terms, ASTRA value, and claim boundaries | Medium |
| Role-to-lens coverage matrix | Show which roles can lead, contribute, or provide specialist assurance for each lens | Medium |
| Sanitized examples | Show how contributors and reviewers apply lenses and preserve evidence | Medium |
| Calibration scenarios | Test whether practitioners recognize triggers, limits, and appropriate referrals | Later; coordinate with the existing calibration gate |

## 12. Open questions

| ID | Question | Why it matters | Next evidence |
|---|---|---|---|
| RC-01 | Which competencies are genuinely baseline for every lead reviewer? | Avoid both underqualification and an unrealistic universal expert model | Compare role descriptions and independent practitioner feedback |
| RC-02 | Which competencies may be distributed across the review team? | Define minimum viable team composition | Test representative engagement scenarios |
| RC-03 | How should capability be evidenced without creating credential gatekeeping? | Job titles and certifications are imperfect proxies | Develop evidence-based self/peer assessment examples |
| RC-04 | Which lens-selection logic already exists in emerging-technology profiles and AI guidance? | Avoid duplicate or conflicting guidance | Cross-reference exact triggers and disposition rules |
| RC-05 | What are the referral thresholds for safety, privacy, quantitative risk, cryptography, and AI? | High-consequence analysis must not exceed competence | Define examples and specialist review criteria |
| RC-06 | Which control frameworks should be named as examples versus maintained as mappings? | Avoid an unbounded compliance catalogue | Identify recurring use cases and maintenance burden |
| RC-07 | How much cloud, application, API, and DevSecOps depth should ASTRA claim? | Marketing must match actual practitioner guidance and evidence | Review questionnaire coverage and example scenarios |
| RC-08 | How should evidence quality be described consistently? | Prevent supplier assertions or design documents being overstated | Align with existing provenance and epistemic distinctions |
| RC-09 | Should ASTRA define role profiles for lead reviewer, co-reviewer, contributor, specialist, and risk owner? | Clarify responsibilities without conflating role and competence | Test a multi-person review |
| RC-10 | What marketing language is supported by current methodology versus future application plans? | Avoid implying implemented capabilities that remain design work | Maintain claim-to-evidence map |

## 13. Proposed next steps

1. Reconcile this inventory against the existing emerging-technology architecture profiles and AI architecture assessment.
2. Review the Manual v1.3.0 and current questionnaires for explicit competency assumptions and evidence expectations.
3. Create role cards for lead reviewer, reviewer/co-reviewer, domain specialist, contributor/SME, and business risk owner.
4. Build a role-to-lens coverage matrix with baseline, working, specialist, and not-established descriptors.
5. Create a small set of scenarios that trigger different lenses, including a simple cloud application, a supplier-dependent platform, a privacy-intensive data service, an agentic AI workflow, and a cyber-physical system.
6. Validate the model with independent practitioners; do not use the existing calibration protocol until its prerequisites are met.
7. Derive a concise public-facing marketing message map only after the claim boundaries and current capabilities are confirmed.

## 14. Current status

- [x] Establish distinction among competency, role, analytical lens, evidence, and market vocabulary.
- [x] Draft baseline reviewer competency model.
- [x] Draft professional role-family inventory.
- [x] Draft cross-domain analytical lens catalogue.
- [x] Identify specialist competence and claim boundaries.
- [x] Draft market vocabulary and prohibited/qualified claims.
- [x] Identify existing repository coverage for AI and complementary analytical methods.
- [ ] Reconcile lens triggers against the complete emerging-technology architecture profile.
- [ ] Reconcile AI reviewer competencies against the full AI architecture assessment.
- [ ] Review all Manual and questionnaire prompts for competency assumptions.
- [ ] Develop role cards and role-to-lens coverage matrix.
- [ ] Develop evidence-quality vocabulary and specialist referral template.
- [ ] Validate with independent practitioners.
- [ ] Revise marketing claims against demonstrated methodology and practitioner capability.

**Current conclusion:** The scaffold is broad enough to support reviewer role definition, lens selection, specialist referral, and marketing development. It is not yet a qualification standard or a ratified expansion of ASTRA methodology. The highest-value next work is reconciliation with existing domain guidance, followed by role cards and scenario-based validation.
