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

## 6. Recommended priority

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

## 7. Source base

- UK Department for Science, Innovation and Technology, [Emerging technologies and their effect on cyber security](https://www.gov.uk/government/publications/emerging-technology-pairings-and-their-effects-on-cyber-security/emerging-technologies-and-their-effect-on-cyber-security), 8 August 2025. Technology convergence across AI, blockchain, IoT, edge, quantum, 6G, robotics, and related domains.
- World Economic Forum, [Global Cybersecurity Outlook 2026 — The Trends Reshaping Cybersecurity](https://www.weforum.org/publications/global-cybersecurity-outlook-2026/3-the-trends-reshaping-cybersecurity). Survey and analysis of AI, cloud, quantum, robotics, decentralized, and space infrastructure; survey perceptions are not incident-frequency measurements.
- NIST, [Post-Quantum Cryptography](https://csrc.nist.gov/Projects/Post-Quantum-Cryptography) and [NIST IR 8547: Transition to Post-Quantum Cryptography Standards](https://csrc.nist.gov/pubs/ir/8547/final), October 2026.
- CISA, [Post-Quantum Considerations for Operational Technology](https://www.cisa.gov/sites/default/files/2024-10/Post-Quantum%20Considerations%20for%20Operational%20Technology%20%28508%29.pdf). OT-specific performance, lifecycle, and safety constraints.
- NSA, [Model Context Protocol: Security Design Considerations](https://www.nsa.gov/Portals/75/documents/Cybersecurity/CSI_MCP_SECURITY.PDF), May 2026. Agentic tool, identity, context, and trust concerns.
- NIST, [AI RMF Generative AI Profile](https://doi.org/10.6028/NIST.AI.600-1). AI lifecycle and generative AI risk considerations.
- MITRE, [ATLAS](https://atlas.mitre.org/). Adversarial techniques involving AI-enabled systems.

Sources vary in authority and evidence type: government guidance, standards, research, and industry analysis. They inform the profile design; they do not imply that every technology is equally mature or equally relevant to every ASTRA review.

## 8. Conclusion

Cloud should remain a foundational profile because its shared-responsibility and control-plane model continues to shape modern systems. AI warrants a distinct profile because learned behavior and delegated agency alter the relationship between information, decisions, and authority. Other technologies warrant profiles when they materially alter physical control, cryptographic assumptions, distributed governance, or infrastructure dependency.

The unifying ASTRA question is:

**What changed in the architecture, what can now be trusted or authorized, what can it cause to happen, and how can the resulting failure or compromise affect the business?**
