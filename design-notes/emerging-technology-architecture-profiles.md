# Emerging Technology Architecture Profiles

**Status:** Research proposal — optional ASTRA practitioner guidance, not ratified methodology  
**Purpose:** Establish a consistent way to examine major technology shifts without turning ASTRA into a collection of specialist audits.

## 1. Design premise

ASTRA's previous major architectural disruption was cloud computing. Cloud changed where systems ran, who operated infrastructure, how responsibility was divided, and how identity, control planes, data, and dependencies crossed organizational boundaries.

AI is another major shift, but it is not the only one. It changes how systems interpret information, make decisions, and exercise delegated authority. Other technologies alter physical control, cryptographic assumptions, network reach, distributed governance, or the relationship between digital models and physical reality.

The right response is neither a generic “emerging technology” checkbox nor a separate ASTRA methodology for every technology. Use:

1. A stable set of cross-cutting architecture questions.
2. A small catalog of optional technology profiles.
3. Explicit triggers for when a profile is relevant.
4. Existing ASTRA workflow, record types, RCIDs, and risk assessment.

Novelty alone is not risk. A technology merits focused treatment when it changes boundaries, trust, authority, information, dependencies, failure propagation, or consequences.

## 2. Cross-cutting architecture model

For any technology, ask the same questions:

- **Components and planes:** What are the data plane, control plane, management plane, execution plane, and physical plane?
- **Identity and trust:** Which people, services, devices, providers, models, and agents are trusted?
- **Authority:** What can each actor or component do, and on whose behalf?
- **Information:** What inputs, state, context, telemetry, or external data shape behavior?
- **Integrity and provenance:** Who can alter components, code, models, data, firmware, configurations, or updates?
- **Dependencies:** Which providers, networks, suppliers, facilities, energy sources, and shared services are required?
- **Propagation:** How can compromise, error, or outage cross boundaries?
- **Observability:** Can material decisions, control actions, changes, and side effects be reconstructed?
- **Containment and recovery:** Can the system be isolated, stopped, rolled back, or operated safely in degraded mode?
- **Lifecycle and exit:** How are it updated, supported, migrated, replaced, and retired?

These questions are reusable across technologies. Profiles add only the domain-specific questions that the generic model would otherwise miss.

## 3. Technology profiles

### 3.1 Cloud and cloud-native systems

**Why it changed architecture:** Cloud externalized infrastructure operation and introduced provider control planes, shared responsibility, elastic services, managed identities, tenant isolation, service composition, and concentrated dependencies. It remains foundational rather than “emerging,” but its architecture continues to evolve through serverless, managed AI, platform engineering, sovereign/regional services, and multi-cloud patterns.

**Architecture lenses:**
- Provider, tenant, control, management, workload, network, and data planes.
- Shared-responsibility boundaries and service abstraction.
- Identity federation, workload identity, privileged control-plane access, and secrets.
- Tenant isolation, service-to-service trust, and orchestration.
- Data location, provider concentration, regional dependencies, and exit/portability.
- Managed-service visibility, logging ownership, resilience, and recovery dependencies.

**Questions that expose blind spots:**
- Which control plane can alter workloads, identity, network, keys, or data?
- Which responsibilities are assumed to be provider-owned but are actually customer-configured?
- Can compromise of one tenant identity or automation role affect multiple services?
- Can the organization operate or recover if the provider control plane is unavailable?
- Can data and workloads be moved or restored without the provider's cooperation?

**Disposition:** Maintain as a foundational architecture profile. Do not treat cloud as an isolated technology checkbox or assume provider security transfers customer responsibility.

### 3.2 AI and agentic systems

**Why it changes architecture:** AI introduces learned behavior and context-sensitive outputs; agentic systems can plan, select tools, delegate tasks, and cause external side effects.

**Six layers:**
1. Model and learned behavior.
2. Data, knowledge, and context.
3. Orchestration, agency, and delegation.
4. Tools, connectors, and external action.
5. Runtime, infrastructure, and isolation.
6. Evaluation, governance, and lifecycle.

**Distinctive questions:**
- What shapes model behavior, and how is provenance established?
- Can data or retrieved content influence decisions or tool calls?
- What authority is delegated or inherited?
- Is tool authorization enforced independently of model instructions?
- Can evaluation or agent environments reach production credentials or systems?
- What changes trigger re-evaluation, and can the model, data, tool, or credential be revoked?

**Disposition:** Develop as an optional profile. See [AI Architecture Domain Assessment](ai-architecture-domain-assessment.md).

### 3.3 IoT, edge, operational technology, and robotics

**Why it changes architecture:** Computation and control move into devices and physical environments. Digital compromise, loss of availability, or incorrect data can affect physical processes, safety, and equipment.

**Architecture lenses:**
- Device, firmware, sensor, actuator, gateway, edge compute, supervisory, and enterprise layers.
- Device identity, provisioning, secure boot, update and maintenance paths.
- Physical access, exposed interfaces, radio and fieldbus protocols.
- Real-time constraints, safety interlocks, fail-safe states, and manual operation.
- IT/OT segmentation, remote vendor access, fleet management, and long equipment lifecycles.

**Questions that expose blind spots:**
- Which digital components can change physical state?
- What is the safe state when communications, control, timing, or sensors fail?
- Can a compromised device update or influence peers?
- How are firmware and supplier maintenance authenticated and verified?
- Can security changes or cryptographic upgrades disrupt process safety or real-time behavior?

**Disposition:** Treat IoT/edge and OT/robotics as related but distinguishable subprofiles. Use deeper physical-safety expertise where consequences warrant it; ASTRA itself does not certify functional safety.

### 3.4 Quantum technologies and post-quantum cryptography

**Why it changes architecture:** Quantum computing is a potential future challenge to some public-key cryptographic assumptions; quantum sensing and communications are separate technology applications. The near-term architecture work is largely cryptographic discovery and migration, not assuming a cryptographically relevant quantum computer is currently available.

**Architecture lenses:**
- Actual quantum computing, sensing, or communications use cases, if any.
- Inventory of public-key algorithms, key establishment, signatures, certificates, protocols, libraries, devices, and suppliers.
- Confidentiality lifetime and “harvest now, decrypt later” exposure.
- Algorithm agility, interoperability, performance, and hardware constraints.
- Migration dependencies in OT, embedded, long-lived, and supplier-managed systems.

**Questions that expose blind spots:**
- Which information must remain confidential for many years?
- Where is vulnerable public-key cryptography used, including hidden dependencies?
- Can cryptographic algorithms be changed without replacing the system?
- Which long-lived devices, protocols, and suppliers cannot support upgrades?
- Have signatures, certificates, key establishment, and recovery processes all been considered?

### 3.4.1 December 2026 migration priorities

The U.S. Government's 2026-12-30 follow-up statement identifies specific public-key cryptography for accelerated migration. Treat this as a dated government prioritization signal and an input to the organization's risk assessment, not as evidence that a cryptographically relevant quantum computer is currently available or as a universal private-sector compliance deadline.

**Algorithm discovery and treatment**

| Algorithm or family | Architecture-review treatment |
|---|---|
| DSA | Highest urgency in the statement. Identify use in signatures, certificates, code signing, and trust infrastructure; mitigate immediately by replacing or disabling affected uses where feasible, with compensating controls while migration is completed. |
| Finite-field Diffie-Hellman and MQV with FIPS 186-type parameters | NIST's current transition page marks these disallowed now. Identify TLS DHE, IKE and other key-agreement uses; replace or disable affected parameters and verify both ends. |
| Deprecated IKE Diffie-Hellman groups 22, 23, and 24 | Highest urgency in the USG statement. Identify VPN/IKE peers and negotiated groups; configure approved alternatives and verify both ends and operational dependencies. |
| Pairing-based elliptic-curve cryptography | Highest urgency. Identify protocols, libraries, identity systems, and specialist applications using pairings; remove exposure or apply effective compensating controls pending migration. |
| Prime-field ECC other than P-384 or P-521, including P-256 and Ed25519 | Accelerated transition. Inventory ECDH/ECDSA, EdDSA, certificates, signatures, and dependent trust chains; plan migration to suitable PQC standards. |
| P-384 and P-521 | The statement identifies these as interim approved classical choices where appropriate. They are **not post-quantum** and should not be mistaken for completion of PQC migration. |

The statement calls DSA, the deprecated DH groups, and pairing-based cryptography the most vulnerable of the listed categories and recommends immediate mitigation. It calls for rapid transition of ECC in accordance with NSA, NIST, and CISA guidance. Apply the stated urgency proportionately to actual use, exposure, asset value, and migration feasibility.

The statement's examples are illustrative, not an exhaustive inventory. Include **Curve25519/X25519 key agreement** in discovery where present (for example, WireGuard uses Curve25519 for ECDH and SSH defines the `curve25519-sha256` key-exchange method using X25519). These are not named in the statement's examples; classify them against the broader prime-field ECC transition category and current protocol-specific NSA/NIST guidance rather than assuming that an unlisted curve is exempt. Record the actual protocol, provider, negotiated group, and deployment policy before assigning a finding. WireGuard also documents an optional pre-shared symmetric key mixed into its handshake as an additional layer for post-quantum resistance; assess that separately for entropy, provisioning, rotation, and policy rather than treating it as interchangeable with ML-KEM.

**PQC primitive selection is use-case specific**

- **Key establishment:** evaluate ML-KEM (FIPS 203) for key establishment and protocol integration.
- **Digital signatures:** evaluate ML-DSA (FIPS 204) and SLH-DSA (FIPS 205) for signatures, certificates, code/firmware signing, and provenance.
- Do not treat a signature standard as a key-establishment replacement, or vice versa.
- Evaluate hybrid and composite constructions only against current standards, policy, interoperability, and the organization's required end-state. A hybrid construction that retains a classical component is not the same as eliminating that classical dependency.
- Validate implementations, cryptographic-module requirements, parameter sets, protocol profiles, certificate path support, hardware acceleration, and supplier roadmaps before choosing an algorithm.

**Prioritization questions for ASTRA discovery**

1. Which systems, data stores, backups, archives, and communications protect information whose confidentiality must persist for years?
2. Which keys establish trust for identity, authentication, certificate authorities, code signing, firmware, software updates, archives, and recovery?
3. Where are the named algorithms used directly, negotiated dynamically, embedded in libraries, or inherited through suppliers and managed services?
4. Which affected systems are internet-facing, externally reachable, remotely administered, or exposed to high-capability adversaries?
5. Which assets have high business, safety, mission, privacy, or systemic value?
6. What is the time and complexity to migrate, including procurement, certification, protocol negotiation, hardware replacement, interoperability, and operational windows?
7. Which legacy, embedded, OT, medical, or safety-related systems cannot be changed quickly, and what compensating controls genuinely reduce exposure during transition?
8. How will the organization test downgrade resistance, algorithm negotiation, certificate chains, key rotation, recovery, and rollback?
9. Who owns each migration dependency, exception, target date, and evidence of successful deployment?

**Practical work sequence**

1. Establish an authoritative cryptographic inventory across applications, infrastructure, protocols, devices, products, certificates, key stores, and suppliers.
2. Identify vulnerable algorithms and classify each use as key establishment, signature/authentication, or another cryptographic function.
3. Prioritize by confidentiality lifetime, trust-infrastructure importance, asset value, adversarial exposure, algorithm urgency, and transition lead time.
4. Mitigate the highest-urgency uses first; document interim controls, residual exposure, accountable owners, and review dates.
5. Define target PQC profiles and interoperability requirements per protocol and use case; avoid an organization-wide algorithm choice detached from implementation context.
6. Pilot with representative clients, servers, certificates, devices, suppliers, and recovery paths. Test downgrade handling and failure behavior.
7. Track deployment evidence and exceptions through the organization's normal risk governance. Revisit the inventory as systems, standards, and implementation support change.

**Source snapshot (accessed 2026-12-30)**

- U.S. Government, [USG Follow-Up Joint Statement on Post-Quantum Cryptography](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/) (2026-12-30).
- NIST, [NIST IR 8547 — Transition to Post-Quantum Cryptography Standards](https://csrc.nist.gov/pubs/ir/8547/final) (final, 2026-10-27).
- NIST, [Post-Quantum Cryptography project and FIPS 203/204/205](https://csrc.nist.gov/Projects/Post-Quantum-Cryptography).
- NSA, [CNSA 2.0 and PQC transition information](https://www.nsa.gov/Press-Room/Press-Releases-Statements/).

The NIST IR 8547 transition schedule is federal standards guidance. Its dates should not be represented as automatically binding on every private organization; assess applicable regulation, contract, sector direction, and risk.

**Disposition:** Maintain a distinct cryptographic-transition profile. Do not equate PQC migration with adoption of quantum computing. NIST published its first PQC standards in 2024 and its transition guidance NIST IR 8547 in October 2026.

### 3.5 Distributed ledger and decentralized systems

**Why it changes architecture:** Trust and state may be distributed across participants rather than controlled by one operator. Governance, key custody, consensus, and irreversible execution become central.

**Architecture lenses:**
- Nodes, validators, consensus, ledgers, smart contracts, wallets, and custody.
- Key ownership, signing authority, recovery, and separation of duties.
- Oracle data and external event inputs.
- Bridges, cross-chain interfaces, exchanges, and custodians.
- Upgrade governance, contract deployment, dispute handling, and irreversibility.

**Questions that expose blind spots:**
- Who can authorize transactions, upgrades, freezes, or governance changes?
- What happens when keys are lost, stolen, or controlled by one party?
- Which external facts are trusted by smart contracts, and who supplies them?
- What happens when a bridge or oracle is compromised?
- Can erroneous or malicious state be reversed, or only compensated for?

**Disposition:** Optional profile only when distributed consensus, digital assets, or smart-contract execution materially participates in the system. Do not assume blockchain inherently improves trust or integrity.

### 3.6 Space and communications infrastructure

**Why it changes architecture:** Satellite, positioning, timing, ground infrastructure, and undersea cables support services far beyond the space sector. Their failure can affect navigation, timing, connectivity, emergency services, and cloud dependencies.

**Architecture lenses:**
- Space segment, ground segment, user terminals, gateways, terrestrial networks, and provider operations.
- Command and telemetry links, radio-frequency exposure, positioning/navigation/timing (PNT).
- Ground-station access, software updates, supply chain, and physical security.
- Undersea cables, terrestrial landing points, peering, and route concentration.
- Alternate paths, loss of signal, interference, spoofing, and degraded operation.

**Questions that expose blind spots:**
- Which business processes depend on satellite timing, positioning, or connectivity?
- What services fail if a provider, ground station, gateway, or cable route is unavailable?
- How are command links and ground infrastructure authenticated and monitored?
- What alternate timing, navigation, and communications sources exist?
- Can operations continue safely without precise time or position?

**Disposition:** Optional profile for systems with material space, PNT, satellite, or cable dependencies. Do not assume the organization owns the infrastructure to be dependent on it.

### 3.7 Digital twins and synthetic environments

**Why it changes architecture:** A digital representation or simulated environment may shape real-world decisions. Incorrect synchronization, fidelity, or assumptions can lead to unsafe or costly actions, especially when connected to control systems.

**Architecture lenses:**
- Physical asset/process and its digital representation.
- Data ingestion, synchronization, provenance, fidelity, and model assumptions.
- Simulation, synthetic data, test harnesses, and hardware/software-in-the-loop.
- Decision support versus closed-loop operational control.
- Isolation between simulated and production systems.

**Questions that expose blind spots:**
- How is the model's fidelity established and kept current?
- Which real-world actions can be triggered by twin outputs?
- Can synthetic data or test controls reach production?
- How are model drift and incorrect assumptions detected?
- What happens when the twin and physical system disagree?

**Disposition:** Usually an extension of AI, OT, or simulation profiles rather than a separate full profile. Use it separately when the digital representation is a material control or decision authority.

### 3.8 Biotechnology, neurotechnology, and bio-digital systems

**Why it changes architecture:** Digital systems may process highly sensitive biological or neural data, interact with laboratory equipment or medical devices, or influence physical and clinical outcomes.

**Architecture lenses:**
- Data acquisition, lab instruments, medical devices, neural interfaces, and automated workflows.
- Consent, provenance, privacy, integrity, and retention of biological/neural data.
- Research, test, clinical, and production boundaries.
- Physical safety, device control, analytical validity, and specialist oversight.
- Supplier, reagent, firmware, and instrument dependencies.

**Questions that expose blind spots:**
- What biological, clinical, or neural data is collected and for what permitted use?
- Can corrupted data or control signals cause physical or clinical harm?
- How are instruments and devices isolated from general IT?
- What validates the integrity and reproducibility of results?
- Who is qualified and authorized to approve changes affecting safety?

**Disposition:** Specialist-triggered profile. ASTRA can frame architecture and business risk but must not substitute for clinical, biosafety, medical-device, or functional-safety assessment.

## 4. Technology convergence

The most consequential architectures combine profiles. Examples:

- AI + cloud + SaaS integrations: delegated authority, model/provider dependencies, tenant isolation, data leakage.
- AI + robotics/OT: model output becomes physical action; safety envelope and human intervention matter.
- IoT + edge + digital twin: sensor integrity and model synchronization influence operational decisions.
- Quantum transition + OT: cryptographic migration meets legacy hardware, availability, and safety constraints.
- Space + cloud + PNT: provider and infrastructure concentration affects timing, connectivity, and recovery.
- Distributed ledger + IoT: device identity, key custody, oracle trust, and irreversible state changes interact.

Do not simply concatenate every profile. Identify the specific interactions and failure paths that create additional risk.

## 5. Relationship to ASTRA

- Profiles are optional discovery aids, not separate assessment methodologies.
- Use existing ASTRA workflow, record types, source references, and decision rationale.
- Assign existing RCIDs based on business consequences, not technology family or attack technique.
- Keep the existing risk matrix and severity/likelihood approach.
- Do not require specialist testing, evidence scoring, compliance mapping, or exhaustive inventories as a condition of using a profile.
- Escalate to qualified specialists when physical safety, clinical, cryptographic, or other domain expertise is required.
- Preserve the distinction between reported, documented, observed, verified, inferred, and unresolved information where useful.

### 5.1 Domain awareness, practitioner competence, and fitness for purpose

ASTRA's recognition of a domain and its provision of prompts or profile guidance must not be read as a claim that every practitioner is an expert in that domain, or that ASTRA is already fit for purpose for every domain named in this research.

Keep four distinct claims separate:

- **Domain awareness:** ASTRA recognizes the domain, its architectural characteristics, and potentially relevant consequences.
- **Methodological support:** ASTRA offers prompts and analytical lenses to help practitioners identify relevant questions, dependencies, and escalation needs.
- **Practitioner competence:** The practitioner must have sufficient knowledge and experience to conduct the review responsibly. A profile does not confer specialist expertise. Where the review exceeds the practitioner's competence, the practitioner should involve a qualified domain specialist or narrow the review's claims and scope.
- **Fitness for purpose:** Listing or discussing a domain does not establish that ASTRA has been integrated, evaluated, or validated for that domain. ASTRA must not be represented as fit for purpose in a domain until the relevant guidance and workflow have been integrated and appropriately evaluated. Some domains may require specialist methods, assurance, regulatory, safety, clinical, or engineering work beyond ASTRA's intended scope.

Accordingly, profile and sector-catalog inclusion means **recognized and considered**, not **fully supported, validated, certified, or expert-covered**. Be explicit about the boundary between an ASTRA architecture review and any specialist assessment it does not perform.

### 5.2 Complementary analytical lenses and specialist methods

STRIDE and LINDDUN remain ASTRA's core, complementary threat-modeling lenses: STRIDE structures security-threat discovery, while LINDDUN structures privacy-threat discovery. They are not intended to cover every engineering, operational, safety, reliability, or adversary-analysis question that may matter in a particular architecture.

For some systems, ASTRA should identify and use **complementary analytical lenses** alongside STRIDE and LINDDUN. "Lens" is an umbrella term here, not a claim that all methods below are equivalent taxonomies or operate at the same level. Some are risk-assessment standards, some are hazard or failure-analysis methods, and some are threat-behavior knowledge bases. Their outputs answer different questions and should not be forced into STRIDE/LINDDUN categories.

#### Candidate complementary methods and references

| Method or reference | Primary question it helps answer | Appropriate use and boundary |
|---|---|---|
| **ISA/IEC 62443**, particularly 62443-3-2 | How should cybersecurity risk in an industrial automation and control system be assessed and partitioned? | A domain-specific IACS cybersecurity risk-assessment framework, including system-under-consideration definition, zones and conduits, risk assessment, target security levels, and security requirements. It is not a generic ASTRA extension or a substitute for applying the relevant standard. |
| **NIST SP 800-82** | What OT-specific security considerations arise from performance, reliability, and safety requirements? | A broad OT security guide covering systems that monitor or affect the physical environment. Use it to inform architecture discovery and specialist escalation; check the current revision and draft status when applying it. |
| **HAZOP** | What deviations from intended process conditions or operation could occur, and what could cause or follow them? | A structured process-hazard study, particularly relevant to process industries and other engineered operations. It is not a cyber threat taxonomy. |
| **FMEA / FMECA** | How can components, software, processes, or human actions fail, and what are the local and system-level effects? | Failure-mode analysis that can expose accidental, systematic, and interface failures as well as security-relevant failure paths. It does not, by itself, establish that a system is safe. |
| **Fault Tree Analysis (FTA)** | What combinations of events or failures could produce a defined undesirable outcome? | Useful for reasoning about causal combinations and failure propagation. It is not a substitute for a complete hazard or safety assessment. |
| **Layer of Protection Analysis (LOPA)** | Are the credited independent protection layers sufficient for a defined process scenario? | A specialized process-safety analysis, normally performed by practitioners competent in the applicable process-safety discipline. ASTRA should not calculate or validate protection-layer adequacy. |
| **Systems-Theoretic Process Analysis (STPA)** | How could unsafe control actions or inadequate control constraints produce a hazard? | Particularly relevant to complex, software-intensive, autonomous, and highly automated systems where unsafe outcomes can arise from interactions even without a simple component failure. It requires appropriate systems-safety competence. |
| **MITRE ATT&CK for ICS** | How do adversaries behave in and against industrial control environments? | A threat-informed knowledge base of adversary tactics and techniques. It can enrich adversary scenarios and detection discussions, but it is not a risk-assessment method or a complete threat model. |

These examples are a starting reference set, not an exhaustive approved-method catalog. Select the method because its analytical purpose fits the system and question—not because the organization belongs to a particular industry or uses a product labeled SCADA.

#### Selection triggers

Consider one or more complementary methods when the architecture or business context includes:

- Software or connected devices that monitor, control, coordinate, or execute physical operations.
- Automated or autonomous systems whose decisions or control actions can affect people, equipment, facilities, product quality, or the environment.
- Process conditions where deviations from intended operating limits can create material consequences.
- Interacting controllers, feedback loops, timing constraints, operator interventions, or safety interlocks.
- Complex failure propagation, common-cause dependencies, degraded modes, or constrained recovery.
- Safety, clinical, environmental, or other consequences that require engineering analysis beyond cybersecurity threat identification.
- A need to understand adversary behavior specific to an operational technology environment.

**Automation—not SCADA—is the discovery criterion.** SCADA is one supervisory-control architecture. Its absence does not establish that an environment is non-OT, non-industrial, low-automation, or low-consequence. Conversely, the presence of SCADA does not automatically mean every complementary method is required. Discover the actual control, execution, process, and safety architecture before selecting methods.

#### How complementary methods relate to ASTRA

1. Conduct ASTRA's existing business-context and architecture discovery. Identify the physical processes, operational objectives, software-mediated control, authority, dependencies, safety constraints, and consequences.
2. Apply STRIDE and LINDDUN where relevant, retaining their distinct security and privacy purposes.
3. Decide whether the architecture or consequences expose questions that need a complementary method. Record why the method is relevant; do not select it merely because a sector or technology label appears in a catalog.
4. Where a specialist method is needed, involve a practitioner qualified in that discipline. ASTRA may frame the question, capture relevant context, and record the relationship to the review, but should not imply that an ASTRA practitioner has performed a HAZOP, LOPA, STPA, formal FMEA, or ISA/IEC 62443 assessment unless that work was actually conducted by competent personnel.
5. Bring material outcomes back into the existing ASTRA review as sourced findings, assumptions, dependencies, risks, or action items using the existing workflow and record types. Assign existing RCIDs according to business consequences—not according to the name of the method or its terminology.
6. Preserve provenance and scope: identify which method was applied, by whom, to what system boundary, under what assumptions, and whether its outputs were reviewed or verified. Record gaps and specialist work that remains outstanding.

Complementary methods do not create new ASTRA RCIDs, scoring scales, mandatory artifacts, or a parallel ASTRA workflow. They do not replace STRIDE or LINDDUN; they address different analytical questions. Nor does their mention imply that ASTRA itself performs, validates, or certifies those specialist assessments.

This distinction is essential to the domain-awareness and fitness-for-purpose boundary in section 5.1: ASTRA may recognize when a specialist method is relevant without claiming competence to perform it or fitness for purpose in that domain.


### 5.3 Collaborative participation and accessible analysis

ASTRA is intended to make meaningful security analysis accessible to people with relevant business, technical, operational, or domain knowledge—not only to people who already identify as security specialists. The process should help participants contribute what they know, discover what they do not know, recognize potential risks, and involve deeper expertise where needed.

Different participants contribute different forms of knowledge:

- **Business and mission participants** explain purpose, value, affected people, unacceptable outcomes, operational priorities, and risk tolerance.
- **Technical participants** explain components, interfaces, data flows, identity, trust boundaries, dependencies, implementation, and operational behavior.
- **Operators and maintainers** explain real workflows, exceptions, degraded modes, workarounds, maintenance paths, and how the system behaves outside idealized diagrams.
- **Domain specialists** explain discipline-specific constraints and consequences, including safety, clinical, process, cryptographic, legal, or engineering concerns.
- **Security practitioners** help connect these contributions to threat scenarios, safeguards, attack paths, and risk treatment.

These are complementary contributions, not a hierarchy of whose knowledge counts. A participant does not need to know a threat taxonomy to identify an important asset, explain an unusual workflow, challenge an assumption, or describe a credible failure consequence.

**Design principle:** ASTRA provides an accessible, structured process that helps people contribute what they know, identify what they do not know, recognize potential risks, and bring in specialist expertise where needed. It does not require every participant to be a security professional, nor does participation imply specialist competence or assurance.

Design for progressive analytical depth: accessible discovery first, structured threat analysis next, and specialist methods when the architecture or consequences warrant them. Do not move specialist prerequisites into the core process when optional guidance, facilitation, or escalation can preserve rigor without excluding knowledgeable participants.

### 5.4 Agent-assisted discovery and method selection

An automated assistant may act as a facilitator and analytical amplifier. Its purpose is to help participants produce a better first-pass review—not to replace their judgment, certify the architecture, or silently convert inference into fact.

The assistant should use available business-context material, architecture descriptions, diagrams, questionnaires, and interview notes to:

1. Extract candidate system characteristics, control and trust boundaries, actors, dependencies, authority, operating constraints, and consequences.
2. Distinguish source-supported facts from participant reports, inferences, assumptions, conflicts, and unknowns.
3. Identify candidate analytical lenses based on the question to be answered, not merely on technology or sector labels.
4. Explain each suggestion using the specific architecture evidence that triggered it.
5. Identify the uncertainties most likely to change the method selection, scope, or risk understanding.
6. Ask a small number of targeted follow-up questions—normally one to three per material uncertainty cluster—rather than regenerating the questionnaire or asking every conceivable question.
7. Identify competence boundaries and recommend qualified specialist involvement or narrower review claims where necessary.
8. Map resulting observations and findings into ASTRA's existing record types and RCIDs, preserving provenance and uncertainty.

#### Candidate selection logic

| Observed architecture or concern | Candidate lens | What the assistant should establish |
|---|---|---|
| Adversarial compromise, spoofing, tampering, repudiation, information disclosure, denial of service, or elevation of privilege | STRIDE | Relevant actors, assets, boundaries, trust assumptions, and attack paths. |
| Personal or sensitive information, linkability, identifiability, inference, collection, disclosure, or data-use concerns | LINDDUN | Data subjects, information flows, processing purposes, identifiability, and privacy expectations. |
| Software or connected devices monitor, control, coordinate, or execute physical operations | ISA/IEC 62443 and NIST OT guidance | Actual control architecture, zones/conduits, remote access, operational constraints, and the applicable system boundary. |
| Process deviations could create hazardous consequences | HAZOP | Intended operating conditions, deviations, causes, consequences, and existing safeguards. |
| Components, software, processes, or human actions can fail with material effects | FMEA/FMECA | Failure modes, local and system effects, detection, and criticality context. |
| Combinations of conditions or failures could produce a defined undesirable outcome | Fault Tree Analysis | Top event, contributing events, dependencies, and causal combinations. |
| Adequacy of independent protection layers matters to a process-safety scenario | LOPA | Defined scenario, credited independent protection layers, and qualified process-safety ownership. |
| Complex automation, feedback, autonomy, or unsafe control actions could produce hazards | STPA | Controllers, control actions, process models, constraints, feedback, and unsafe interactions. |
| Adversary behavior in industrial environments needs characterization | MITRE ATT&CK for ICS | Relevant adversary tactics and techniques; do not treat the knowledge base as a risk-assessment method. |

This table is a candidate-selection aid, not an automatic one-to-one mapping. Multiple lenses may be appropriate; some may not be. STRIDE and LINDDUN remain the core ASTRA threat-modeling lenses. Complementary methods answer additional engineering, operational, safety, failure, or adversary-analysis questions.

#### Required recommendation record

For each suggested lens, the assistant should provide:

- **Candidate and purpose:** what question the method would help answer.
- **Triggering evidence:** the architecture facts or participant statements that prompted the suggestion, with source references where available.
- **Confidence:** high, medium, or low, with a concise reason. Confidence describes the recommendation, not the system's security or risk.
- **Decision-sensitive unknowns:** missing facts that could change the recommendation.
- **Targeted follow-ups:** the fewest useful questions, prioritized by expected effect on the decision.
- **Competence boundary:** whether the analysis is within the participants' demonstrated competence or needs a qualified specialist.
- **Disposition:** recommend use, ask follow-up, refer to specialist, defer pending evidence, or not applicable.

The assistant should ask a question only when its answer could materially change the method, scope, consequence, or next action. It should not infer that a method has been performed merely because it was suggested, or claim a system is safe because no trigger was detected.

#### Confidence and uncertainty rules

- A technology label alone is weak evidence. Seek the actual component, function, authority, and operating context.
- Absence of documentation is not evidence that a component, control, or safeguard does not exist.
- Distinguish "not identified," "not documented," "reported absent," and "verified absent."
- Do not convert an inference into a verified observation without corroboration.
- If a key fact is unknown, lower recommendation confidence and ask a targeted question rather than filling the gap with a default assumption.
- If consequences exceed the assistant's or practitioner's competence, recommend specialist involvement even when the architecture description appears complete.
- Preserve conflicting accounts and unresolved decisions rather than forcing premature consensus.

A successful first pass is not one that produces the largest number of findings. It is one that identifies the most decision-relevant questions, explains why they matter, and helps participants improve the review with minimal additional burden.

### 5.5 Persistent weakness classes and vulnerability-trend research

New architectures do not necessarily create new weakness classes. They often reproduce established problems through different components, interfaces, trust relationships, execution contexts, and operating assumptions. The persistence of weaknesses such as injection, broken access control, authentication failures, and unsafe handling of untrusted input should be examined alongside genuinely new architectural risks.

A separate research workstream should analyze CVE-to-CWE trends and vulnerability lifetimes. Keep the following dimensions distinct:

- **Weakness prevalence:** how often a root-cause weakness is represented in published vulnerability records.
- **Severity:** the assessed impact of vulnerabilities, using the relevant CVSS version and contextual limitations.
- **Known exploitation:** evidence that vulnerabilities are present in exploitation catalogs or documented incidents.
- **Exploit likelihood:** predictive measures such as EPSS, treated as estimates rather than observed exploitation.
- **CWE mapping quality:** specificity, completeness, consistency, and changes in CNA or downstream mapping practice.
- **Code lifetime:** estimated interval between introduction of the vulnerable code and its removal or correction.
- **Discovery latency:** interval between introduction and discovery, where discovery dates can be credibly established.
- **Disclosure latency:** interval between discovery and public disclosure, where both dates are known.
- **Remediation latency:** interval between disclosure and effective correction or mitigation.
- **Exploitation window:** period during which exploitation occurs, including possible exploitation before public disclosure.

CVE publication dates do not establish when a weakness was introduced or discovered. Vulnerability-lifetime studies based on repository history, disclosure records, and patch analysis answer different questions and have different sampling limitations. Do not collapse these intervals into a single "vulnerability age."

Annual CWE Top 25 rankings are useful signals, but year-over-year rank changes are not a clean prevalence time series when dataset scope, mapping practices, scoring formulas, or exploitation inputs change. Report raw counts and denominators, mapping coverage, method changes, and uncertainty alongside rankings. Separate frequency from severity and exploitation. Treat persistent weakness classes as evidence that foundational secure-design and implementation practices remain relevant in new architectures—not as proof that every instance has the same cause or consequence.

The research scope, data sources, comparison rules, and limitations are specified separately in [CVE/CWE Trends and Vulnerability Lifetime Research](cve-cwe-trend-review.md). Its findings may inform examples and agent prompts; they do not create new RCIDs, scoring, or mandatory assessment steps.


### 5.6 Activity-optimized input formats and card-based analysis

ASTRA should accept contributions in formats suited to the activity that produced them, rather than requiring every participant to translate their work immediately into conventional questionnaire prose. This is particularly relevant to facilitated threat-modeling games and card-based exercises, including Elevation of Privilege and other tools whose prompts are identified by suit, category, letter, number, or card title.

The design goal is **capture once, interpret with context, and map into ASTRA without losing the original prompt or participant reasoning**. A card selection is an input to analysis, not automatically an ASTRA finding, threat, vulnerability, or risk rating.

**Recommended operating model: use an automated agent as the scribe when one is available and suitable; retain a human scribe as a fully supported alternative.** The agent can capture contributions as they occur, preserve the prompt and rationale, organize the session record, and suggest focused clarifying questions. It is a facilitator and recorder, not the authority on participant intent or the truth of an observation. Participants and facilitators must be able to correct, qualify, reject, or mark its interpretation unresolved.

Use the **card's own printed identifier as the shared reference** when one exists: a letter, number, suit/category plus number, title, or other deck-defined key. Qualify it with the exercise/deck and edition when needed, and preserve its printed label and category. Do not impose a second participant-facing identifier scheme when the activity already supplies a usable one. **Cards without unique printed identifiers can be marked or referenced locally**—for example with removable numbered tabs or dots, a session sequence, a stable layout position, a page/image location, a concise visual description, or a digital annotation. Record the locator type and keep it distinct from any publisher-defined identifier. Distinguish source identity from a particular session occurrence; the same card may be discussed more than once. Other internal record identifiers may link responses and follow-ups, but need not become additional participant vocabulary. See [Exercise Adapter Methodology and Candidate Inventory](exercise-adapter-methodology-and-candidates.md) for the capture model, marking options, candidate exercises, and contributor requests.

#### Input adapter model

Treat each game, deck, workshop, or structured exercise as a versioned input source with a small adapter:

- **Activity identity:** exercise name, deck or prompt-set identifier, edition/version, and date.
- **Prompt identity:** publisher-defined card ID or prompt key when available; otherwise, the best available source locator/description. Preserve the printed label and category. If needed, add a session-local locator and record its type; do not present it as a publisher-defined ID or assume source identifiers remain stable across editions.
- **Participant response:** selected, discussed, rejected, not applicable, or unresolved. A selection alone does not establish agreement or likelihood.
- **Reasoning:** the scenario, observation, explanation, or disagreement that led to the response.
- **System context:** relevant component, actor, data, trust boundary, operation, or business process, where known.
- **Provenance:** participant or role, session/group, source material, and whether the response was independently corroborated.
- **Follow-up:** unanswered question, evidence request, owner, or specialist referral, if one emerged.

Keep the original card/prompt reference alongside any normalized ASTRA interpretation. This makes the result traceable to the exercise and allows a future adapter to reinterpret the same input if the deck mapping or ASTRA guidance changes.

#### Three practical capture formats

1. **Card-keyed response list:** best for a facilitated session or quick manual capture. Participants identify the deck/version and list card IDs with a short rationale or scenario.
2. **Structured session log:** best for an agent-scribe or human scribe. Each response is a separate record addressable by its source ID or locator and occurrence; include a session-local locator where needed. Capture response disposition, rationale, system context, provenance, and follow-up. The scribe should capture the discussion in participants' terms before normalizing it into ASTRA language.
3. **Prompt-to-ASTRA mapping sheet:** best for analysis after the exercise. It relates versioned prompts to candidate STRIDE/LINDDUN concerns, complementary methods, architecture questions, and existing ASTRA record types. Mappings are candidate guidance, not equivalence claims.

For example, a compact capture notation could be:

`<exercise/version> | <source ID or locator> | <session locator if needed> | <occurrence> | <response> | <component or process> | <scenario / rationale> | <open question>`

An illustrative entry (using placeholders, not an actual Elevation of Privilege card mapping):

`EoP/<edition> | <source locator> | session:S1/item-07 | occurrence:02 | discussed | payment API | caller may alter another customer's transaction | Which authorization check binds caller, account, and transaction?`

The short form should be sufficient to capture the session. A facilitator or assistant can then ask for missing context only where it changes the interpretation.

#### Agent-assisted normalization

An assistant processing card-based input should:

1. Resolve the activity and deck edition before interpreting a prompt. Resolve a publisher-defined ID where one exists, or use the recorded local locator and locator type. If the edition or source prompt cannot be resolved, ask for the minimum missing information or preserve the input as unresolved; do not guess from a number, letter, or session marker.
2. Retrieve or use the exact prompt wording and preserve its source reference.
3. Separate the card's prompt from the participant's scenario and rationale. The prompt suggests a line of inquiry; the participant supplies system-specific context.
4. Identify candidate architecture elements, actors, boundaries, consequences, and threat concerns from the response.
5. Suggest candidate ASTRA lenses and follow-up questions with evidence and confidence, using the method-selection protocol in section 5.4.
6. Deduplicate repeated observations while preserving distinct scenarios, contributors, and disagreements.
7. Map supported conclusions into existing ASTRA record types and RCIDs only after considering business consequences and source evidence.
8. Retain unclassified, ambiguous, rejected, and unresolved responses where they explain coverage or decisions; do not silently discard them.

#### Mapping and interpretation guardrails

- A game category, suit, color, card number, or prompt is not an ASTRA RCID and must not be converted directly into one.
- A prompt-to-STRIDE or prompt-to-LINDDUN mapping is a navigation aid, not proof that the corresponding threat exists.
- A selected card does not establish exploitability, likelihood, impact, or control failure.
- An unselected card does not prove the associated concern is absent.
- A card deck is not necessarily exhaustive for the system or current architecture.
- Preserve the deck edition and prompt text because card numbering, wording, categories, and licensing can vary.
- Do not reproduce copyrighted card text wholesale in ASTRA materials. Store identifiers and concise references where permitted; use user-provided or appropriately licensed prompt text when an exact prompt is needed.
- Do not require a specific game or deck. ASTRA should support a generic prompt registry so other card decks, workshop canvases, checklists, and structured exercises can use the same capture model.

#### Validation

Test the adapter with at least one card-based threat-modeling exercise and one non-card structured exercise. Check whether a participant can record responses quickly, whether the assistant can resolve publisher IDs or local locators without guessing, whether repeated occurrences remain distinct, whether original reasoning remains traceable, and whether normalized output improves ASTRA discovery without adding a second data-entry burden.

The success criterion is not that every card becomes an ASTRA finding. It is that useful participant thinking survives the transition from game or workshop activity into the formal review, with context, uncertainty, and provenance intact.

## 6. Recommended priority

### 6.1 Prioritize highly automated operational environments, including non-SCADA systems

Prioritize architectures in which software-mediated control, sensing, coordination, or execution materially affects physical operations—even when the environment does not use conventional SCADA. SCADA is one supervisory-control pattern, not a risk-analysis method. For these architectures, consider the complementary analytical methods in section 5.2 alongside STRIDE and LINDDUN when their distinct purposes are relevant. SCADA's absence is not evidence that an environment is non-OT, non-industrial, low-automation, or low-consequence.

Relevant environments include:

- **Advanced and discrete manufacturing:** robotics, CNC and other machine tools, automated assembly, machine vision, semiconductor fabrication, production-line orchestration, and manufacturing execution systems.
- **Warehousing and logistics:** automated storage and retrieval, autonomous mobile robots, sortation, conveyor systems, fleet orchestration, and warehouse execution systems.
- **Food, beverage, and pharmaceutical production:** process and packaging automation, environmental controls, cold-chain systems, laboratory and quality-control equipment.
- **Data centers and telecommunications facilities:** automated power distribution and backup, cooling, environmental monitoring, facility controls, and operational orchestration.
- **Laboratories and life-sciences facilities:** robotic workflows, analytical instruments, laboratory information and execution systems, automated research, and controlled environments.
- **Commercial buildings and campuses:** building-management and automation systems, access control, elevators, energy management, and integrated facilities operations.
- **Agriculture and controlled-environment production:** precision agriculture, autonomous equipment, greenhouse automation, irrigation, and environmental control.

For these environments, discover the actual control and execution architecture: PLCs, robot and machine controllers, motion controllers, embedded systems, sensors and actuators, machine-vision systems, MES/WES, building-management systems, laboratory platforms, orchestration software, remote maintenance, and their IT/cloud dependencies. Do not assume that all are present, or label them SCADA without evidence.

Prioritize based on the degree of automation, the authority software has over operations, the ability of faults or compromise to propagate, recovery constraints, and business or physical consequences—not on sector labels or the presence of a particular control-system product. This is a discovery priority, not a claim that ASTRA replaces OT engineering, functional-safety, process-safety, clinical, or other specialist assessment.

| Priority | Profile | Reason |
|---|---|---|
| Foundational | Cloud and cloud-native | Broadly embedded dependency and control-plane model; revisit continuously. |
| High | AI and agentic systems | New learned-behavior and delegated-action architecture. |
| High where applicable | IoT, edge, OT, and robotics | Digital-to-physical consequence and long-lived device constraints. |
| High transition priority | Quantum/PQC | Migration is an active cryptographic lifecycle issue, even without quantum computing adoption. |
| Context-dependent | Space and communications | Hidden infrastructure dependency with potentially broad service impact. |
| Context-dependent | Distributed ledger | Distinct governance, key custody, and irreversible execution model. |
| Specialized | Digital twins and synthetic environments | Important where representations influence real operations. |
| Specialized | Biotechnology and neurotechnology | High consequence and specialist-dependent, but narrower applicability. |

These priorities are practitioner research judgments, not a universal ranking of threat severity.


### 6.2 Validate the guidance against representative architectures

Before treating the method-selection guidance as mature, test it against a small set of representative architecture descriptions. These are validation fixtures, not mandatory ASTRA profile selections or a new checklist.

| Reference architecture | Questions the first-pass assistant should recognize | Candidate lenses to consider |
|---|---|---|
| Semiconductor fabrication facility | Highly automated production; machine and process control; timing, environmental conditions, yield, and safety; supplier and maintenance dependencies. | STRIDE; ISA/IEC 62443/NIST OT guidance; HAZOP or FMEA where process and equipment consequences warrant; STPA for complex control interactions. |
| Automated distribution warehouse | Fleet orchestration, robots, conveyors, warehouse execution, human/robot interaction, degraded operations, and physical access. | STRIDE; OT guidance; STPA; FMEA. |
| Data center | Power, cooling, facility automation, remote operations, cloud/control-plane dependencies, and service continuity. | STRIDE; OT guidance; FMEA/FTA; STPA where automated control interactions warrant. |
| Automated laboratory | Instrument control, robotic workflows, sample identity and integrity, LIMS/LAS, environmental controls, and research or clinical consequences. | STRIDE; LINDDUN where sensitive data is involved; FMEA; HAZOP or specialist laboratory/clinical methods where warranted. |
| Autonomous robotic production cell | Sensing, motion/control, safety interlocks, human interaction, remote maintenance, and recovery behavior. | STRIDE; ISA/IEC 62443/NIST OT guidance; STPA; FMEA; HAZOP where process hazards apply. |

For each fixture, evaluate whether the assistant:
- Identifies relevant architecture characteristics without relying on sector labels alone.
- Suggests methods for defensible reasons and distinguishes their analytical purposes.
- Asks a few decision-sensitive follow-up questions rather than emitting a generic questionnaire.
- Distinguishes known facts, assumptions, unknowns, and conflicting evidence.
- Recognizes competence boundaries and specialist escalation.
- Maps outcomes into existing ASTRA records and RCIDs without inventing new categories.
- Remains useful when the architecture description is incomplete.
- Avoids claiming that a method was performed or that ASTRA is fit for purpose beyond the validated scope.

The guidance should be revised if the assistant systematically over-selects methods, misses obvious triggers, asks low-value questions, or presents uncertain inferences as facts. Lightweightness is itself a validation criterion.

## 7. Source base

- UK Department for Science, Innovation and Technology, [Emerging technologies and their effect on cyber security](https://www.gov.uk/government/publications/emerging-technology-pairings-and-their-effects-on-cyber-security/emerging-technologies-and-their-effect-on-cyber-security), 8 August 2025. Technology convergence across AI, blockchain, IoT, edge, quantum, 6G, robotics, and related domains.
- World Economic Forum, [Global Cybersecurity Outlook 2026 — The Trends Reshaping Cybersecurity](https://www.weforum.org/publications/global-cybersecurity-outlook-2026/3-the-trends-reshaping-cybersecurity). Survey and analysis of AI, cloud, quantum, robotics, decentralized, and space infrastructure; survey perceptions are not incident-frequency measurements.
- NIST, [Post-Quantum Cryptography](https://csrc.nist.gov/Projects/Post-Quantum-Cryptography) and [NIST IR 8547: Transition to Post-Quantum Cryptography Standards](https://csrc.nist.gov/pubs/ir/8547/final), October 2026.
- NIST, [Cryptographic Algorithm Transitions](https://csrc.nist.gov/Projects/crypto-transitions), updated 30 December 2026.
- IETF, [RFC 7748: Elliptic Curves for Security](https://www.rfc-editor.org/rfc/rfc7748.html) and [RFC 8731: Secure Shell Key Exchange Method Using Curve25519 and Curve448](https://www.rfc-editor.org/rfc/rfc8731.html).
- WireGuard, [Protocol & Cryptography](https://www.wireguard.com/protocol/), documenting Curve25519 ECDH in the WireGuard handshake.
- CISA, [Post-Quantum Considerations for Operational Technology](https://www.cisa.gov/sites/default/files/2024-10/Post-Quantum%20Considerations%20for%20Operational%20Technology%20%28508%29.pdf). OT-specific performance, lifecycle, and safety constraints.
- NSA, [Model Context Protocol: Security Design Considerations](https://www.nsa.gov/Portals/75/documents/Cybersecurity/CSI_MCP_SECURITY.PDF), May 2026. Agentic tool, identity, context, and trust concerns.
- NIST, [AI RMF Generative AI Profile](https://doi.org/10.6028/NIST.AI.600-1). AI lifecycle and generative AI risk considerations.
- MITRE, [ATLAS](https://atlas.mitre.org/). Adversarial techniques involving AI-enabled systems.
- NIST, [SP 800-82 Rev. 3: Guide to Operational Technology (OT) Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final), September 2023. The NIST publication page notes that an initial public draft of Revision 4 was available in September 2026; check current revision status before relying on it.
- IEC, [IEC 62443-3-2:2020](https://webstore.iec.ch/en/publication/30727), Security risk assessment for industrial automation and control systems.
- ISA, [ANSI/ISA-62443-3-2-2020](https://www.isa.org/standard/isa--62443-3-2), summary of IACS risk assessment and zones/conduits.
- IEC, [IEC 61882:2016](https://webstore.iec.ch/en/publication/24321), HAZOP studies — application guide.
- IEC, [IEC 60812:2018](https://webstore.iec.ch/en/publication/26359), Failure modes and effects analysis (FMEA and FMECA).
- MIT, [STPA Handbook](https://psas.mit.edu/get_file1.php?name=STPA_handbook.pdf), systems-theoretic process analysis.
- MITRE, [ATT&CK for ICS](https://attack.mitre.org/tactics/ics/), adversary tactics and techniques for industrial control systems.

Sources vary in authority and evidence type: government guidance, standards, research, and industry analysis. They inform the profile design; they do not imply that every technology is equally mature or equally relevant to every ASTRA review.

## 8. Conclusion

Cloud should remain a foundational profile because its shared-responsibility and control-plane model continues to shape modern systems. AI warrants a distinct profile because learned behavior and delegated agency alter the relationship between information, decisions, and authority. Other technologies warrant profiles when they materially alter physical control, cryptographic assumptions, distributed governance, or infrastructure dependency.

The unifying ASTRA question is:

**What changed in the architecture, what can now be trusted or authorized, what can it cause to happen, and how can the resulting failure or compromise affect the business?**



ASTRA's intended value is not limited to security specialists. It is a collaborative process for turning relevant business, technical, operational, and domain knowledge into structured security analysis. Its questions, records, and optional analytical lenses should make it easier for knowledgeable participants to contribute meaningfully, surface uncertainty, and obtain specialist help where needed. Agent assistance should lower the barrier to a strong first pass while preserving human judgment, provenance, competence boundaries, and explicit uncertainty.

## 9. ISAC and sector-community crosswalk

### 9.1 Why use the ISAC ecosystem

The U.S. National Council of ISACs (NCI) describes sector ISACs as owner/operator-oriented organizations that collect, analyze, and disseminate actionable cyber and physical threat information. NCI coordinates cross-sector exchange. This makes the ISAC ecosystem a useful external signal for identifying established communities of operational risk and specialist knowledge.

It is not a risk taxonomy. An ISAC's existence does not prove that every member or organization in its sector is equally critical, and the absence of an ISAC does not imply low risk. ASTRA should use this crosswalk to improve discovery coverage and identify potential specialist sources—not to assign risk ratings or mandate membership.

**Inventory caveat:** NCI's About page reports 26 organizations while its home page reports 28. The member directory is the best available public inventory, but its entries include a mixture of ISACs, sector information-sharing forums, and related resilience organizations. Treat the count and organizational labels as directory metadata, not a definitive census. The directory was reviewed 25 December 2026.

### 9.2 NCI member-directory inventory

The following is a functional grouping of the organizations displayed in the NCI member directory. Categories overlap because infrastructure and supply chains cross sector boundaries.

| Domain / subsector | Listed organization(s) | ASTRA relevance |
|---|---|---|
| Chemical industry | [ChemITC](https://www.americanchemistry.com/) | Chemical manufacturing, process control, hazardous materials, industrial automation, research/IP, safety and environmental consequences. ChemITC is described as an ACC information-sharing forum focused on IT and cybersecurity. |
| Automotive and commercial vehicles | [Auto-ISAC](https://www.automotiveisac.com/) | Connected vehicles, software-defined vehicles, fleet systems, charging, telematics, suppliers, autonomy, safety and physical effects. |
| Aviation | [Aviation ISAC](https://www.a-isac.com/) | Airlines, airports, aircraft systems, air operations, aviation supply chain, safety and continuity. |
| Communications | [COMM-ISAC](https://www.cisa.gov/resources-tools/programs/communications-information-sharing-and-analysis-center-comm-isac) | Telecom, network operators, emergency communications, routing, shared infrastructure and national continuity. |
| Natural gas distribution | [Downstream Natural Gas ISAC](https://www.dngisac.com/) | Utility operations, distribution networks, OT, physical safety and cross-dependency with electricity. |
| Election infrastructure | [EI-ISAC](https://www.cisecurity.org/ei-isac/) | Election offices, systems, vendors, registration and tabulation infrastructure, integrity, availability and public trust. |
| Electricity | [E-ISAC](https://www.eisac.com/) | Generation, transmission, distribution, grid operations, control systems, OT and cascading infrastructure effects. |
| Financial services | [FS-ISAC](https://www.fsisac.com/) | Payments, financial market infrastructure, banks, insurers, securities, identity, fraud, systemic and third-party risk. |
| Food and agriculture | [Food and Ag-ISAC](https://www.foodandag-isac.org/) | Production, processing, cold chain, distribution, agricultural technology, food safety and public health. |
| Healthcare and life sciences | [Health-ISAC](https://www.h-isac.org/); [Healthcare Ready](https://www.healthcareready.org/) | Care delivery, medical devices, laboratories, blood, pharmaceuticals, health IT, supply continuity and patient safety. Healthcare Ready is a supply-chain resilience partner, not simply another cyber ISAC. |
| Information technology | [IT-ISAC](https://www.it-isac.org/) | Software and hardware providers, technology supply chains, cloud and managed services, platforms and systemic dependency. |
| K-12 education | [K12 SIX](https://www.k12six.org/) | School systems, student and staff data, identity, building systems, service continuity and vulnerable community impact. |
| Maritime | [Maritime ISAC](https://www.maritimesecurity.org/); [MTS-ISAC](https://www.mtsisac.org/) | Ports, terminals, shipping, vessels, cruise operators, logistics, port OT and international supply-chain continuity. The directory lists both; do not collapse them into one entity. |
| State, local, tribal and territorial government | [MS-ISAC](https://www.cisecurity.org/ms-isac/); [Tribal-ISAC](https://www.tribalisac.org/) | Government identity and services, public safety, local infrastructure, sovereign tribal operations, elections and citizen data. |
| Defense industrial base | [ND-ISAC](https://www.ndisac.org/) | Defense suppliers, engineering and manufacturing, sensitive information, export-controlled work, intellectual property and mission supply chain. |
| Oil and natural energy | [ONE-ISAC](https://www.oneisac.org/) | Exploration, production, transportation, refining, delivery, pipelines, OT, physical safety and environmental consequences. |
| Public transportation and over-the-road bus | [PT/OTRB-ISAC](https://pt-isac.org/) | Mass transit, passenger rail, bus operations, signaling, passenger safety and continuity. |
| Commercial facilities and real estate | [RE-ISAC](https://www.reisac.org/) | Buildings, venues, lodging, gaming, physical security, building automation, occupancy and public gathering risks. |
| Research and higher education | [REN-ISAC](https://www.ren-isac.net/) | Research IP, research computing, identity federation, open collaboration, sensitive datasets, laboratories and research supply chains. |
| Retail and hospitality | [RH-ISAC](https://rhisac.org/) | Retail, restaurants, hotels, gaming, consumer data, payment systems, distributed sites, operational technology and supply chains. |
| Small broadband providers | [Small Broadband Provider ISAC / CyberShare](https://www.cyber-share.org/) | Rural broadband, last-mile connectivity, small-provider concentration, communications resilience and limited security resources. |
| Space | [Space ISAC](https://www.spaceisac.org/) | Satellite systems, ground stations, launch and manufacturing supply chains, command links, PNT, space services and dual-use infrastructure. |
| Water and wastewater | [WaterISAC](https://www.waterisac.org/) | Drinking water, wastewater, treatment processes, chemical dosing, OT, public health and environmental impact. |

### 9.3 Additional specialist and adjacent communities

The broader ISAO Standards Organization information-sharing groups browser lists organizations beyond the NCI member directory. It is a useful discovery source, but it is an open directory of ISACs, ISAOs, regional groups, and special-interest communities—not a vetted critical-infrastructure register.

Examples relevant to ASTRA include:

- **OT / ICS:** [ICS-ISAC](https://ics-isac.org/) describes a community for industrial control system operators, integrators, vendors, and researchers. [OTICS-ISAC](https://otics-isac.org/) describes a broader OT and industrial-systems community spanning energy, water, manufacturing, transportation, healthcare facilities, food and agriculture, and smart buildings. These are additional specialist leads, not NCI members based on the NCI directory reviewed.
- **Medical devices:** [Medical Device ISAO](https://isao.org/information-sharing-groups/) is listed as a specialist community. This reinforces the need to treat medical-device security and patient safety as a distinct technical concern within the healthcare profile.
- **Legal services:** [Legal Services ISAO](https://isao.org/information-sharing-groups/) addresses law firms, legal information, and intellectual property. This is a specialized high-value data and professional-services domain, though not one of CISA's 16 critical-infrastructure sectors.
- **Media and entertainment:** [ME-ISAC](https://isao.org/information-sharing-groups/) is listed as a sector community; relevant to content integrity, distribution, production environments, rights, and high-profile event operations.
- **AI and cybersecurity:** [National Artificial Intelligence & Cybersecurity ISAO](https://isao.org/information-sharing-groups/) appears in the broader directory. This is a technology/special-interest community, not a substitute for a sector-specific AI safety or assurance authority.
- **Emergency management:** [EMR-ISAC](https://isao.org/information-sharing-groups/) is listed as a community serving emergency management and response. It is relevant to continuity, incident coordination, and interdependencies.
- **Other specialized groups:** the directory also lists credit-union, political-campaign, faith-based, regional, and multi-sector information-sharing communities. These may be relevant based on the system's stakeholders and operating context.

Verify current status, membership scope, operational remit, and directory listing directly with each organization before relying on it as an active sector authority. Similar names do not establish common governance or shared membership.

### 9.4 Comparison with the 16 U.S. critical-infrastructure sectors

CISA identifies 16 critical-infrastructure sectors. Comparing that list with the NCI member directory reveals both strong coverage and areas where the sharing model is distributed, indirect, or less obvious.

| CISA sector | Publicly visible NCI coverage | ASTRA discovery implication |
|---|---|---|
| Chemical | ChemITC; cross-sector OT and energy communities | Ask about process safety, hazardous materials, OT, environmental consequences, and chemical supply chains. |
| Commercial Facilities | RE-ISAC; RH-ISAC | Ask about building automation, physical security, venues, lodging, retail, and mass gatherings. |
| Communications | COMM-ISAC; Small Broadband Provider ISAC | Include carrier, broadband, emergency communications, routing, and provider dependencies. |
| Critical Manufacturing | ND-ISAC (defense subsector); Auto-ISAC (automotive); cross-sector OT groups | Manufacturing is broader than defense and automotive. Ask about industrial control, engineering, production continuity, and supplier concentration. |
| Dams | No dedicated dam-focused organization evident in the NCI directory reviewed | Ask about operational control, water release, flood consequences, physical safety, and dependencies with electricity and water. |
| Defense Industrial Base | ND-ISAC | Include suppliers, engineering, sensitive technical information, and mission dependencies. |
| Emergency Services | MS-ISAC and EMR-ISAC / adjacent communities | Distinguish government IT from dispatch, emergency communications, response operations, and public safety technology. |
| Energy | E-ISAC, Downstream Natural Gas ISAC, ONE-ISAC; other energy communities | Model electricity, gas, oil, renewables, pipelines, OT, and interdependencies separately where material. |
| Financial Services | FS-ISAC | Include systemic services, payments, market infrastructure, identity, fraud, and third-party concentration. |
| Food and Agriculture | Food and Ag-ISAC; RH-ISAC overlaps retail food | Include production, processing, agricultural OT, food safety, cold chain, and distribution. |
| Government Services and Facilities | MS-ISAC, EI-ISAC, Tribal-ISAC; REN-ISAC for research institutions | Identify federal, state/local, tribal, election, and public-service responsibilities; no single listed group covers all government. |
| Healthcare and Public Health | Health-ISAC; Healthcare Ready; Medical Device ISAO (broader directory) | Include care delivery, devices, labs, pharmaceuticals, public health, patient safety, and supply continuity. |
| Information Technology | IT-ISAC; cloud/OT communities overlap | Include software, cloud, data centers, managed service providers, platform and software supply chains. |
| Nuclear Reactors, Materials, and Waste | No dedicated nuclear ISAC evident in the NCI directory reviewed; nuclear sector coordination and other specialist bodies may exist | Treat nuclear operations, materials, waste, radiological safety, and cyber-physical control as a specialist escalation domain. Do not infer absence of sector coordination from absence of a named NCI ISAC. |
| Transportation Systems | Aviation ISAC, Auto-ISAC, Maritime/MTS-ISAC, PT/OTRB-ISAC; surface transportation communities appear in broader directories | Transportation is a collection of distinct modes. Ask about rail freight, highways, pipelines, postal/shipping, airports, ports, vehicles, and passenger transit. |
| Water and Wastewater | WaterISAC; OT/ICS communities overlap | Include treatment, distribution, wastewater, chemical dosing, OT, public health, and environmental consequences. |

The CISA sector list is a U.S. policy taxonomy, not a claim that every sector has one dedicated ISAC. Transportation is especially fragmented across modes; manufacturing, government, and emergency services also rely on overlapping communities and subsector arrangements.

### 9.5 High-consequence domain coverage implications for ASTRA

The inventory supports a layered domain model rather than one flat list of industries:

**Tier 1 — Direct physical, life-safety, or systemic continuity consequences**
- Energy and utilities: electricity, natural gas, oil, pipelines, renewables.
- Water and wastewater.
- Healthcare, public health, medical devices, pharmaceuticals, blood and laboratory services.
- Nuclear facilities, materials, and waste.
- Chemical processing and hazardous materials.
- Transportation: aviation, maritime, rail, road, public transit, and autonomous vehicles.
- Emergency services and emergency communications.
- Food and agriculture where production, processing, safety, or distribution is material.

**Tier 2 — National, economic, civic, or broad ecosystem dependencies**
- Communications and broadband.
- Financial services and payment infrastructure.
- Defense industrial base and strategic suppliers.
- Information technology, cloud, software, and managed service providers.
- Elections and government services.
- Space infrastructure and positioning, navigation, and timing.
- Critical manufacturing and industrial supply chains.

**Tier 3 — Concentrated sensitive data, intellectual property, public exposure, or high-value operations**
- Research and higher education.
- Legal services.
- Retail and hospitality.
- Commercial facilities, real estate, and major venues.
- Media and entertainment.
- Tribal government and sovereign enterprises.
- Other specialized sectors where a system's business context creates material consequences.

These tiers are a proposed discovery-priority heuristic, not an ASTRA severity scale. An organization in Tier 3 can present critical consequences, while a Tier 1 organization may have a narrowly scoped system with limited impact.

### 9.6 Proposed ASTRA use

1. Add a **sector and subsector** prompt to business-context discovery. Permit multiple selections and a plain-language description; do not force a single industry label.
2. Ask whether the organization operates, supplies, or materially depends on critical infrastructure, and identify the relevant service or asset—not merely its sector label.
3. Use the ISAC crosswalk as a practitioner reference for sector vocabulary, likely dependencies, and potential specialist sources.
4. Record the applicable sector, subsector, and relevant technology profiles as contextual attributes, not RCIDs.
5. Select deeper profiles based on architecture and consequences: for example, a hospital may need healthcare, medical-device, cloud, and AI lenses; a water utility may need water, OT, chemical/process, and communications lenses.
6. Do not require ISAC membership, threat-intelligence subscriptions, or access to restricted ISAC material as a prerequisite for ASTRA.
7. Do not equate sector membership, regulatory designation, or ISAC participation with security assurance.

The ISAC crosswalk should remain a reference appendix or linked catalog. It should not become another mandatory questionnaire section that every practitioner must complete in full.

### 9.7 Sources and inventory limitations

- National Council of ISACs, [About NCI](https://www.nationalisacs.org/about-nci) and [Member ISACs](https://www.nationalisacs.org/members). Primary source for NCI's stated purpose and member directory.
- ISAO Standards Organization, [Information Sharing Groups Browser](https://isao.org/information-sharing-groups/). Broader directory of ISACs, ISAOs, regional groups, and special-interest communities; not limited to NCI members or U.S. critical-infrastructure sectors.
- CISA, [Critical Infrastructure Sectors](https://www.cisa.gov/topics/critical-infrastructure-security-and-resilience/critical-infrastructure-sectors). U.S. 16-sector taxonomy.
- U.S. Department of Defense, [Defense Industrial Base Cybersecurity Strategy 2024](https://dodcio.defense.gov/Portals/0/Documents/Library/DIB-CS-Strategy.pdf). Describes transportation subsector fragmentation and the absence of one all-encompassing transportation ISAC/ISAO.
- [ICS-ISAC](https://ics-isac.org/) and [OTICS-ISAC](https://otics-isac.org/). Self-described specialist OT/ICS communities; not represented here as NCI members.
- [MTS-ISAC](https://www.mtsisac.org/). Current maritime transportation cybersecurity community description.

This is a public-web inventory snapshot, not a formal accreditation or legal determination. Public directories can be incomplete, stale, or inconsistent in how they classify an organization. Reconfirm current status and remit before treating any organization as an authoritative source.
