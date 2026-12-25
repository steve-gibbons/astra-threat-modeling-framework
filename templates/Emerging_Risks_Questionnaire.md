# Emerging Technology and Architecture Change Questionnaire

**Status:** Proposed practitioner aid — not ratified ASTRA methodology  
**Legacy filename:** Retained as `Emerging_Risks_Questionnaire.md` for compatibility; the questionnaire was broadened and retitled.  
**Use:** Optional discovery supplement to the Technical Architecture Questionnaire  
**Purpose:** Identify technologies and changes that materially alter system boundaries, trust, authority, data, dependencies, failure modes, or business consequences.

---


**Participation:** This questionnaire is designed for collaborative discovery. Participants may contribute business, technical, operational, or domain knowledge without needing to know security terminology or perform specialist analysis. Record what is known, how it is known, what is inferred, and what remains unresolved. Use the follow-up prompts to make gaps actionable; do not treat uncertainty as a participant failure.

## 1. Scope and change trigger

- What technology, architecture, service, operating model, or capability is new or materially changing?
- Is it already deployed, in pilot, planned, inherited through a supplier, or only being considered?
- Which business capabilities, systems, users, data, locations, and suppliers are affected?
- What changed since the last architecture or security review?
- Is the change reversible? What would make rollback or retirement difficult?
- Which parts of the design are understood, assumed, or not yet decided?

Do not treat novelty by itself as risk. Continue only where the technology or change alters the architecture, operating assumptions, threat exposure, or consequences.

## 2. Technology family discovery

Mark every applicable family; more than one may apply. These are discovery categories, not mutually exclusive classifications.

| Technology family | Examples and recognition cues |
|---|---|
| **Cloud and cloud-native** | SaaS, IaaS, PaaS, serverless, containers, Kubernetes, managed databases, cloud control planes, multi-cloud, hosted platforms |
| **AI and machine learning** | Predictive models, generative AI, foundation models, fine-tuning, RAG, copilots, autonomous or semi-autonomous agents, multi-agent systems |
| **IoT, edge, and embedded systems** | Sensors, connected devices, gateways, edge compute, firmware, constrained devices, remote device management |
| **Operational technology and cyber-physical systems** | Industrial control systems, building automation, robotics, autonomous vehicles, medical devices, process control, actuators and safety systems |
| **Quantum technologies and cryptographic transition** | Quantum computing or sensing; post-quantum cryptography (PQC); cryptographic inventory, algorithm agility, long-lived encrypted data |
| **Distributed and decentralized systems** | Distributed ledgers, blockchain, smart contracts, decentralized identity, tokenization, distributed consensus, cross-chain bridges |
| **Space, telecom, and network infrastructure** | Satellites, ground stations, GNSS/PNT, satellite communications, private 5G/6G, undersea cables, software-defined networking |
| **Digital twins and synthetic environments** | Operational digital twins, simulation environments, synthetic data, hardware/software-in-the-loop, virtual commissioning |
| **Biotechnology, neurotechnology, and bio-digital systems** | Connected laboratory systems, genomic platforms, brain-computer interfaces, neural data, bioinformatics, automated biology |
| **Other or convergent technology** | Additive manufacturing, advanced materials, novel compute architectures, or combinations not captured above |

For each selected family, identify the actual component, provider, deployment, and business use. A broad label such as “AI” or “cloud” is not enough to establish scope.

## 3. Architecture change and convergence

- Does the technology introduce a new control plane, execution environment, trust boundary, identity, protocol, or administrative domain?
- Does it create new paths between IT, OT, cloud, physical processes, suppliers, or public networks?
- Does it make decisions, invoke tools, modify data, control devices, or cause external side effects?
- Does it depend on data, models, firmware, cryptographic keys, software packages, remote services, or physical infrastructure whose provenance or integrity matters?
- Are multiple technology families combined (for example, AI + cloud + robotics, or IoT + edge + digital twin)?
- Can one component influence another indirectly through shared identity, data, orchestration, update channels, or common suppliers?

## 4. Cross-cutting questions

For each material technology or change, consider:

1. **Trust:** What does it accept as authentic, reliable, or authorized?
2. **Authority:** What can it do, and on whose behalf?
3. **Information:** What data, models, instructions, telemetry, or context shape its behavior?
4. **Integrity and provenance:** Who can alter components, inputs, updates, or outputs?
5. **Dependency:** What must be available or trustworthy for it to operate?
6. **Propagation:** How can compromise, error, or outage spread across boundaries?
7. **Observability:** Can important decisions, actions, and side effects be reconstructed?
8. **Containment and recovery:** Can it be isolated, stopped, rolled back, or operated safely in a degraded mode?
9. **Lifecycle and exit:** How are components updated, supported, replaced, migrated, or retired?

## 5. Select an optional architecture profile

Use a profile only when its subject materially participates in the system. Profiles are prompts for discovery, not separate audits or mandatory checklists.

- **Cloud and cloud-native profile:** provider control plane, shared responsibility, tenant isolation, identity, service configuration, workload orchestration, data location, resilience, concentration, portability, and exit.
- **AI and agentic systems profile:** model behavior, data and context, orchestration and delegation, tools and external action, runtime isolation, evaluation and lifecycle.
- **IoT, edge, OT, and robotics profile:** device identity, firmware, physical access, sensing, actuation, safety, timing, remote maintenance, segmentation, and safe operating states.
- **Quantum and cryptographic transition profile:** quantum use cases, cryptographic inventory, data confidentiality lifetime, harvest-now/decrypt-later exposure, algorithm agility, migration dependencies, and legacy constraints.
- **Distributed ledger and decentralized profile:** key custody, consensus, smart-contract logic, oracle integrity, governance, bridges, upgrade authority, and irreversibility.
- **Space and communications profile:** ground/space segment, control links, PNT dependence, RF and terrestrial gateways, supplier concentration, physical exposure, and degraded operation.
- **Digital twin and synthetic environment profile:** model fidelity, data synchronization, simulation assumptions, control coupling, environment isolation, and consequences of acting on inaccurate representations.
- **Biotechnology and neurotechnology profile:** sensitive biological/neural data, consent and provenance, lab/clinical interfaces, device safety, physical effects, integrity of analytical results, and specialist oversight.

If no profile fits, use the cross-cutting questions and record the gap. Do not invent a new profile merely to accommodate a fashionable label.

## 6. Business context and impact

- Which people, customers, operators, services, facilities, or mission outcomes could be affected?
- Could failure or manipulation cause physical harm, unsafe operation, privacy loss, financial loss, service interruption, integrity failure, regulatory exposure, or supplier disruption?
- Are consequences materially different in autonomous, remote, degraded, or emergency operation?
- What is the acceptable period of disruption, and what safe fallback exists?
- Who is accountable for accepting the residual business risk?

Use ASTRA's existing RCIDs to classify consequences. Technology family, attack technique, and architecture layer are not RCIDs.

## 7. Evidence and unresolved questions

- Which architecture diagrams, data flows, configuration records, supplier documents, model cards, test results, firmware inventories, cryptographic inventories, or operating procedures support the description?
- Which statements are reported, documented, observed, verified, inferred, or unverified?
- What important assumptions or disagreements remain?
- What information or decision is required to complete the review?

Use existing ASTRA record types and source/provenance fields. Do not create mandatory evidence scores or a parallel risk register.


### Optional agent-assisted first pass

An assistant may propose candidate profiles and analytical lenses from the available architecture and business context. Treat these as hypotheses, not determinations. For each suggestion, the assistant should state the architecture evidence that triggered it, its confidence and why, the missing facts that could change the recommendation, and no more than a few targeted follow-up questions. It should distinguish facts, reports, inferences, assumptions, and unknowns; identify specialist competence needs; and preserve all resulting provenance in existing ASTRA records. A suggested method is not evidence that the method was performed.

## 8. Disposition

Summarize:
- Technology families and profiles that apply.
- Material new or changed boundaries, dependencies, authorities, and failure paths.
- Business consequences and relevant existing RCIDs.
- Important assumptions, evidence gaps, and Critical Action Items.
- Profiles considered but not applicable, where recording that decision is useful.

This questionnaire supplements ASTRA discovery. It does not replace the Business Context Questionnaire, Technical Architecture Questionnaire, Practitioner’s Manual, or the existing risk assessment process.
