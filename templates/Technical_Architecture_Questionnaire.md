# Technical Architecture Questionnaire

**Status:** Proposed practitioner aid — not ratified ASTRA methodology  
**Purpose:** Understand the system's technical design, architecture boundaries, data flows, dependencies, and security-relevant operating assumptions without duplicating business context.

Use the Emerging Technology and Architecture Change Questionnaire when a technology or change warrants more focused discovery. Select only relevant optional profiles; do not administer every profile by default.

This questionnaire is intended for collaborative technical discovery. Involve the people closest to the relevant components and operations; no single participant is expected to know every layer. Contributors may describe what they know in ordinary language. Record reported facts, documentation, observations, inferences, assumptions, disagreements, and unknowns distinctly, and use targeted follow-ups or specialist input where needed.

---

## 1. System overview

- What is the system's name, internal reference, or service ID?
- What does it do from a technical perspective?
- Is it built in-house, purchased, hosted, operated, or provided by a third party?
- Is it advisory, transactional, autonomous, safety-related, or capable of changing external state?
- What is in scope and explicitly out of scope?

## 2. Architecture, boundaries, and execution

- What are the major components, services, devices, data stores, control planes, and execution environments?
- Where are the system, trust, administrative, tenant, safety, and network boundaries?
- Which components make decisions, enforce policy, or exercise authority?
- What is deployed in production, development, test, evaluation, laboratory, edge, or field environments?
- Are there hidden or indirect paths through shared identity, orchestration, management, update, or support services?

## 3. Data flows and information assets

- What data is ingested, generated, transformed, stored, retrieved, and shared?
- Which data is sensitive, regulated, safety-relevant, proprietary, or long-lived?
- What are the sources, owners, integrity requirements, retention rules, and permitted uses?
- Does data shape system behavior or control decisions?
- Are there cross-tenant, cross-environment, or supplier data flows?

## 4. Identity, trust, and authority

- How do human users, services, devices, workloads, agents, and suppliers authenticate?
- What authorization models are used, and where is authorization actually enforced?
- Are identities delegated, federated, shared, ephemeral, or inherited?
- What can each important identity or component do on behalf of another?
- How are credentials, keys, certificates, tokens, and machine identities provisioned, scoped, rotated, and revoked?
- Can the system distinguish an authenticated instruction from an authorized action?

## 5. Dependencies, integrations, and supply chain

- Which external systems, services, vendors, models, datasets, packages, devices, networks, and infrastructure does the system rely on?
- Which dependencies can change independently of the system's release cycle?
- How are component, model, firmware, data, and configuration provenance established?
- Are APIs, protocols, tool interfaces, update channels, and data exchange interfaces documented and controlled?
- What is the consequence of compromise, withdrawal, outage, or ownership change of a critical supplier?

## 6. Hosting, network, and operational topology

- Where is the system hosted or operated: on-premises, cloud, SaaS, edge, device, facility, satellite, or hybrid?
- What network zones, trust zones, physical locations, and environments are used?
- What segmentation, egress controls, remote access, and management paths exist?
- Are there shared platforms or concentrated providers whose failure could affect multiple functions?
- What local, offline, manual, or degraded operating modes exist?

## 7. Security safeguards, observability, and recovery

- What security safeguards are implemented, and which component enforces each one?
- What events, decisions, identity use, configuration changes, and external actions are logged?
- Can the organization reconstruct the relevant sequence of inputs, decisions, and side effects?
- How are vulnerability, configuration, model, firmware, and dependency changes monitored?
- How are backups, restoration, failover, containment, revocation, rollback, and safe shutdown tested?
- What cannot be safely interrupted or rapidly patched?

## 8. Optional technology profiles

Select profiles only when relevant. Use the Emerging Technology and Architecture Change Questionnaire for the expanded prompts.

### Cloud and cloud-native

- Which provider service models and deployment models are used (SaaS, PaaS, IaaS, serverless, containers, managed services)?
- Who controls the provider, tenant, identity, workload, network, data, and security configuration layers?
- Which responsibilities are provider-managed versus customer-managed?
- How are control-plane access, tenant isolation, workload identity, secrets, service configuration, and administrative paths protected?
- What are the provider concentration, regional dependency, portability, data-location, outage, and exit assumptions?

### AI and machine learning

- Which models, versions, providers, datasets, retrieval sources, prompts, and context stores influence outputs?
- Is the system predictive, generative, assistive, agentic, or multi-agent?
- Can it select tools, delegate work, access sensitive data, or cause external side effects?
- How are model identity, tool authorization, human approvals, bounded execution, and memory isolation enforced?
- How are evaluations, changes, drift, incidents, and rollback managed?

### IoT, edge, operational technology, and robotics

- Which devices sense, compute, communicate, or actuate?
- What are the device identity, secure boot, firmware update, physical access, and remote maintenance arrangements?
- What physical processes or safety functions can be affected?
- What timing, availability, environmental, and lifecycle constraints apply?
- What safe state or manual fallback is available if control or connectivity is lost?

### Quantum and cryptographic transition

- Is quantum computing or sensing actually used, or is the concern migration to post-quantum cryptography?
- Where are public-key cryptography, key establishment, digital signatures, certificates, and cryptographic dependencies used?
- How long must protected data remain confidential?
- Can algorithms and protocols be changed without replacing dependent systems?
- Which legacy, embedded, OT, supplier, or interoperability constraints affect migration?

### Distributed ledger and decentralized systems

- What is distributed and who controls membership, consensus, governance, and upgrades?
- Who holds signing keys, wallet credentials, administrative privileges, and recovery authority?
- What external data or oracles influence smart-contract execution?
- Are bridges, custodians, exchanges, or other cross-domain dependencies involved?
- How are defects, key loss, compromised contracts, and irreversible transactions handled?

### Space and communications infrastructure

- Which space, ground, user, gateway, terrestrial, and provider segments are involved?
- Does the system depend on satellite communications, positioning, navigation, timing, or undersea cable connectivity?
- How are command links, ground stations, terminals, software updates, and supplier access protected?
- What happens during jamming, spoofing, loss of positioning/timing, gateway compromise, or provider outage?
- What alternate communications or operating modes exist?

### Digital twins and synthetic environments

- What physical or operational system does the twin represent?
- How are model fidelity, data synchronization, provenance, and update frequency established?
- Can twin outputs influence operational decisions or control real systems?
- How are simulation assumptions, test environments, and synthetic data validated and isolated?
- What happens when the representation diverges from reality?

### Biotechnology and neurotechnology

- Does the system process genomic, biological, neural, clinical, or other highly sensitive data?
- Are laboratory instruments, medical devices, neural interfaces, or automated processes connected to enterprise systems?
- What consent, provenance, integrity, safety, and specialist oversight requirements apply?
- Could corrupted analysis or control signals cause physical or clinical consequences?
- How are research, test, clinical, and production environments separated?

## 9. Known assumptions, constraints, and planned changes

- What design assumptions remain unverified?
- What architecture decisions were made for business, operational, safety, or cost reasons?
- What technical debt, end-of-life components, unsupported protocols, or supplier constraints exist?
- What migrations, new capabilities, model changes, device deployments, or cryptographic transitions are planned?
- What changes would trigger a fresh review?

## 10. Notes

Use this questionnaire to guide technical interviews and discovery. Record material observations, assumptions, risks, Critical Action Items, and follow-ups using ASTRA's existing record types and provenance mechanisms. A technology profile is a prompt set, not an assurance certification or specialist audit.
