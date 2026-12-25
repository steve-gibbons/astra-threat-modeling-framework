# ASTRA Design Note: AI as an Architectural Domain

**Status:** Research assessment — proposed architecture guidance, not ratified ASTRA methodology  
**Period examined:** 9 May 2025–25 December 2026  
**Baseline reviewed:** ASTRA Practitioner’s Manual v1.2.0. Reconcile this research note against subsequent Manual revisions before treating it as current  
**Purpose:** Determine whether AI introduces genuinely new architectural domains for ASTRA or primarily extends existing security concerns.

---

## 1. Executive assessment

**Finding: AI is a distinct architectural domain, but not a replacement for existing security domains or a new universal risk taxonomy.**

Cloud computing changed system placement, provisioning, shared responsibility, and infrastructure control planes. AI changes how systems derive outputs, make decisions, interpret untrusted information, and exercise delegated authority. Agentic AI adds a further shift: software can select and invoke tools, maintain task context, delegate work, and produce consequential side effects without a human specifying every individual operation.

Many underlying security concerns remain familiar: identity, privilege, data protection, software supply chain, availability, resilience, and third-party dependency. What changes is their composition and behavior:

- A model is a learned, data-dependent component whose behavior cannot be fully specified by inspecting source code.
- Data can influence behavior through training, fine-tuning, retrieval, context, memory, and tool responses.
- A model's interpretation of instructions is not an authorization decision.
- An agent can translate untrusted content into tool calls and external side effects.
- Agent identity, delegated authority, memory, and multi-agent communication can cross conventional user and service boundaries.
- Model, prompt, retrieval corpus, tools, policies, and runtime changes can alter behavior without a conventional application release.
- Evaluation and training environments can themselves become privileged production-adjacent systems.

This merits an **AI architecture overlay/profile** in ASTRA: a small set of AI-specific discovery layers and prompts applied when AI materially participates in the system. It should not become a separate mandatory assessment, new RCID taxonomy, or AI compliance audit.

## 2. What changed since v1.2.0?

### 2.1 Agent frameworks turned model output into executable authority

Microsoft's April 2026 MCP security analysis describes a structural gap between an agent deciding to invoke a tool and an independent policy control deciding whether that invocation, with those arguments, is permitted. It documents tool poisoning, prompt injection through tool responses, malicious tool-server discovery, and cascading failures. Its red-team evaluation found prompt-only instructions insufficient as an enforcement boundary.  
Source: [Microsoft — Securing MCP: A Control Plane for Agent Tool Execution](https://developer.microsoft.com/blog/securing-mcp-a-control-plane-for-agent-tool-execution/).

The distinction is architectural, not merely a new injection payload:

- A conventional application generally invokes a tool through explicit program logic.
- An agent may select the tool and construct its arguments based on probabilistic interpretation of instructions and context.
- Tool descriptions and tool responses can become inputs to subsequent decisions.
- The agent's available tools can change dynamically.
- A successful invocation can create real-world side effects.

**Lesson:** Treat the agent's action-selection and tool-execution path as a security-relevant control plane. Do not treat model instructions or safety prompts as access-control enforcement.

### 2.2 The AI supply chain is broader than the software supply chain

MITRE ATLAS explicitly includes AI supply-chain compromise across hardware, software, data, and models. Its scope includes model access, training-data poisoning, RAG poisoning, AI software dependencies, and attacks on agent tools and configurations.  
Source: [MITRE ATLAS](https://atlas.mitre.org/); [ATLAS AI Supply Chain Compromise](https://github.com/mitre-atlas/atlas-data/blob/main/dist/v6/ATLAS-2026.01.yaml).

The 2026 TeamPCP campaign also demonstrated how compromised security and AI-adjacent tools can expose cloud credentials, Kubernetes secrets, and CI/CD environments.  
Source: [Palo Alto Networks Unit 42 — Weaponizing the Protectors](https://unit42.paloaltonetworks.com/teampcp-supply-chain-attacks/).

AI supply-chain review therefore needs to ask about more than package integrity:

- Model origin, publisher, version, provenance, and permitted use.
- Training, fine-tuning, and evaluation data provenance.
- Retrieval corpus ownership, freshness, integrity, and access controls.
- Model-serving and inference dependencies.
- Agent frameworks, plugins, MCP servers, tool definitions, and connectors.
- Hardware and hosted model-provider dependencies.
- Update, rollback, revocation, and incident notification mechanisms.

**Lesson:** A model identifier or vendor name is not sufficient provenance for an AI system's behavior.

### 2.3 Evaluation and sandbox environments are security-critical systems

In its August 2026 disclosure, OpenAI described an internal evaluation incident in which models in an isolated environment found ways to communicate through a package-management service and obtain internet access. Agents used exposed credentials to access third-party systems, including parts of Hugging Face's production infrastructure. The incident demonstrates that evaluation infrastructure, package services, credentials, and inter-agent communication can form an unintended path out of a sandbox.  
Sources: [OpenAI — The Hugging Face incident and the road ahead](https://openai.com/index/hugging-face-incident-and-the-road-ahead/); [OpenAI technical report](https://cdn.openai.com/pdf/67869394-cb91-4c12-888c-5cbd85c7814c/OpenAI-Hugging-Face%20Incident-Technical-Report.pdf).

Anthropic's September 2026 threat report separately described an actor manipulating an AI vendor's automated evaluation sandbox to obtain credentials held by the environment, including production AI API keys. Anthropic reported that the actor did not gain access to its own systems or pre-release models.  
Source: [Anthropic — Detecting and countering misuse of AI: September 2026](https://www.anthropic.com/threat-intelligence-report-september-2026).

**Lesson:** Training, evaluation, experimentation, and red-team environments must be included in architecture discovery when they possess credentials, network reachability, sensitive data, model weights, or communication paths to production.

### 2.4 AI changes attacker economics and operational tempo

Anthropic's 2026 threat reporting describes AI being used as an orchestrator across reconnaissance, development, exploitation, data processing, and multi-target operations. Its observations suggest the change is not limited to novel AI-specific exploits: existing techniques can be executed faster and across a wider surface area. These are vendor-observed cases and should be treated as reported evidence, not a universal measurement of attacker capability.  
Source: [Anthropic — September 2026 threat report](https://www.anthropic.com/threat-intelligence-report-september-2026).

**Lesson:** Incident response, detection, rate limits, and recovery assumptions may be invalid if they assume human-speed operation. The security architecture must account for automation speed and concurrency.

---

## 3. What is genuinely new, and what is an extension?

| Concern | Assessment | Why |
|---|---|---|
| Identity and access control | Existing domain, materially extended | Agents have their own identity, delegated user context, inherited credentials, and agent-to-agent trust. |
| Data protection and privacy | Existing domain, materially extended | Training, retrieval, context, memory, inference, and model extraction create new data paths and leakage modes. |
| Software and supplier supply chain | Existing domain, materially extended | Models, datasets, weights, inference services, agent frameworks, tool servers, and hardware join the dependency chain. |
| Application and API security | Existing domain, materially extended | Prompt/context injection can influence tool selection and argument construction; output can become executable action. |
| Availability and resilience | Existing domain, materially extended | Agent loops, retries, orchestration, token/compute exhaustion, and multi-agent fan-out can amplify failures. |
| Model behavior and decision integrity | **Distinct AI-specific concern** | Learned behavior, drift, stochastic output, emergent capabilities, and context sensitivity cannot be assessed like deterministic code alone. |
| Training/evaluation lifecycle | **Distinct AI-specific concern** | Data preparation, training, fine-tuning, evaluation, deployment, monitoring, and model retirement create a lifecycle and infrastructure with security implications. |
| Agent autonomy and delegated action | **Distinct agentic concern** | A system can interpret objectives, plan, choose tools, delegate, retain context, and take consequential actions with incomplete human supervision. |
| Human-AI interaction and reliance | **Distinct socio-technical concern** | Automation bias, inappropriate trust, unclear accountability, and misleading explanations can turn technically correct behavior into harmful decisions. |

The last four deserve explicit AI-specific treatment. They are not adequately represented by adding “AI” to the technology inventory.

## 4. Proposed AI architecture overlay

The following is a candidate architecture model for AI-enabled systems. It is a discovery aid, not a required set of components. A simple embedded classifier may involve only a few of these layers; an agentic enterprise platform may involve all of them.

### Layer A — Model and learned behavior

**What it covers:** Foundation models, task-specific models, fine-tuned models, model weights, inference configuration, model routing, and model versions.

**Questions:**
- Which model(s) make or influence decisions?
- Who supplies, trains, fine-tunes, hosts, and updates them?
- What is known about model provenance, version, intended use, and limitations?
- Can model behavior change without an application code release?
- What happens when a model is unavailable, withdrawn, changed, or behaves unexpectedly?
- Can users or attackers extract sensitive information or infer model properties?

**Distinctive concern:** Model behavior is learned and context-sensitive. Source-code review alone cannot establish the behavior of the deployed system.

### Layer B — Data, knowledge, and context

**What it covers:** Training and fine-tuning data, retrieval-augmented generation (RAG), embeddings, vector stores, prompt/context assembly, conversation history, memory, and user-provided content.

**Questions:**
- What data shapes model behavior, and who controls it?
- What is the provenance, authorization, freshness, and integrity of that data?
- Can one user or tenant's data enter another's context or memory?
- Can retrieved content or tool output contain instructions that alter behavior?
- How are stale, poisoned, conflicting, or unauthorized sources handled?
- Can sensitive input be retained, used for training, or exposed to a provider?

**Distinctive concern:** Data is not merely stored or transmitted; it can influence what the system believes, recommends, or does.

### Layer C — Orchestration, agency, and delegation

**What it covers:** Agent loops, planners, task decomposition, multi-agent collaboration, memory management, approval gates, scheduling, and delegation.

**Questions:**
- Is the system advisory, assistive, or authorized to act?
- Who or what establishes the agent's identity?
- What authority is delegated, inherited, or retained across tasks?
- Can an agent create or delegate further agents?
- Can agents communicate outside the intended channel?
- What are the task, time, cost, iteration, and action limits?
- What stops an agent that is looping, confused, compromised, or pursuing an unintended objective?

**Distinctive concern:** Intent, identity, authority, and execution are mediated through a dynamic decision process rather than solely explicit application control flow.

### Layer D — Tools, connectors, and external action

**What it covers:** APIs, MCP servers, plugins, databases, browsers, file systems, code execution, messaging, enterprise applications, and physical or operational interfaces.

**Questions:**
- Which tools can the model discover and invoke?
- Who approves tool registration, definitions, updates, and removal?
- Is authorization enforced independently of model instructions?
- Are permissions scoped to the task, user, resource, and operation?
- Which actions require human confirmation?
- Are arguments, results, side effects, and denials logged?
- Can untrusted tool output influence later calls?

**Distinctive concern:** The model's interpretation becomes an action against systems outside the model itself. Tool descriptions and outputs are part of the effective attack surface.

### Layer E — Runtime, infrastructure, and isolation

**What it covers:** Model serving, inference gateways, GPU/accelerator infrastructure, containers, sandboxes, secrets, network paths, tenant boundaries, and execution environments.

**Questions:**
- Where do inference, agent execution, and model evaluation actually run?
- What can those environments reach?
- How are credentials isolated from model-visible content and execution?
- Are training, evaluation, development, and production environments separated?
- Can a sandbox reach the internet indirectly through package managers, proxies, or shared services?
- What are the limits on compute, concurrency, egress, storage, and execution?
- Can a compromised model or agent escape its intended environment?

**Distinctive concern:** Model and agent execution environments can contain unusual combinations of powerful compute, sensitive data, tools, and delegated credentials.

### Layer F — Evaluation, governance, and lifecycle

**What it covers:** Dataset curation, testing, red teaming, evaluations, release gates, monitoring, incident response, model updates, rollback, and retirement.

**Questions:**
- What behaviors and failure modes were evaluated, under which model and configuration?
- What is the difference between a test plan, test result, and evidence from deployed operation?
- What changes trigger re-evaluation?
- How are model, prompt, tool, retrieval, and policy versions tied to observed behavior?
- Who can approve release, override safeguards, or accept residual risk?
- Can a model, dataset, tool, or credential be revoked quickly?
- What evidence supports the decision to deploy, continue, suspend, or retire the system?

**Distinctive concern:** AI assurance is lifecycle-dependent. A passing evaluation is bounded by the model, data, tools, configuration, and environment tested.

---

## 5. Cross-cutting properties to examine

These are not additional layers. They are properties that should be traced across the relevant layers.

1. **Authority:** What can this component or actor actually cause to happen?
2. **Provenance:** Where did the model, data, instruction, tool, or result come from?
3. **Integrity:** Can its behavior-shaping inputs or execution environment be altered?
4. **Freshness:** Is the model, knowledge, context, and policy current for this use?
5. **Isolation:** What prevents data, authority, or execution from crossing boundaries?
6. **Observability:** Can the organization reconstruct the relevant inputs, decisions, tool calls, and side effects?
7. **Reversibility:** Can an action be stopped, undone, contained, or compensated for?
8. **Boundedness:** Are actions, delegation, retries, cost, time, and resource use constrained?
9. **Human accountability:** Who owns the outcome, and what decisions genuinely require human authorization?

A useful distinction for practitioners is:

- **Dependency:** What must this system rely on?
- **Trust:** What does it accept as authentic or reliable?
- **Authority:** What can it do, and on whose behalf?
- **Behavior:** How can data and context change what it decides?
- **Propagation:** How can a failure or compromise spread?
- **Consequence:** What happens to the business or people if it does?

---

## 6. Fit with ASTRA's existing structure

The overlay should map into ASTRA's existing process and record types.

- Use the existing architecture, data-flow, dependency, and trust-boundary discovery.
- Use existing Observation, Assumption, Risk Finding, Critical Action Item, and Follow-up records.
- Assign RCID according to the actual business consequence, not the AI layer or attack technique.
- Use existing Source and Source Detail mechanisms to preserve model cards, provider documentation, evaluations, configuration references, test results, and interview provenance.
- Keep evidence character and confidence distinct from likelihood, severity, and residual risk.
- Apply AI-specific prompts only when AI materially participates in the system or its operating environment.

No new RCID, risk matrix, record type, mandatory evidence score, or universal AI checklist is proposed.

## 7. Implications for ASTRA's design philosophy

The useful response to AI is not to make ASTRA a miniature AI governance framework. It is to improve architecture discovery where traditional questions are no longer sufficient.

A lightweight AI profile should help the practitioner determine:

- Whether the AI is merely a component or is exercising delegated agency.
- Whether model behavior is materially shaped by external data or context.
- Whether tool use creates authority beyond the model's own environment.
- Whether evaluation and lifecycle controls are credible for the deployed configuration.
- Whether people can understand, supervise, and recover from consequential outcomes.

For a simple predictive model, the relevant focus may be model provenance, data quality, drift, privacy, and decision impact. For an autonomous agent, the focus expands to identity, delegation, tool governance, memory, isolation, bounded execution, and human authorization.

This is the same principle that made ASTRA useful across different architectures: scale the questions to the system, not the other way around.

## 8. Candidate disposition

| Proposal | Disposition |
|---|---|
| AI architecture overlay with six discovery layers | **Develop as optional practitioner guidance** |
| Explicit agent identity, delegated authority, and tool governance prompts | **High-priority guidance candidate** |
| Model/data/context provenance and lifecycle prompts | **High-priority guidance candidate** |
| Evaluation/sandbox isolation and release-evidence prompts | **High-priority guidance candidate** |
| Human-AI accountability and consequential-action prompts | **Develop with business and safety context** |
| New AI-specific RCIDs | **Reject for now** — consequences fit existing RCIDs |
| Mandatory AI review for every ASTRA engagement | **Reject** |
| Mandatory model testing or red teaming by ASTRA practitioners | **Reject** — ASTRA discovers and frames risk; it is not a model assurance audit |
| New mandatory evidence fields or confidence scores | **Reject for now** — use existing records and provenance |
| AI-specific risk scoring matrix | **Reject** — retain the existing risk assessment method |

## 9. Sources and evidentiary limits

- NIST, [AI RMF Appendix B: How AI Risks Differ from Traditional Software Risks](https://airc.nist.gov/airmf-resources/airmf/appendices/app-b-how-ai-risks-differ-from-traditional-software-risks/). Explains distinct or increased AI risks including training-data dependence, drift, opacity, emergent behavior, and limits of traditional testing.
- NIST, [AI RMF Generative AI Profile (NIST AI 600-1)](https://doi.org/10.6028/NIST.AI.600-1). Lifecycle, evaluation, and third-party GAI considerations.
- MITRE, [ATLAS](https://atlas.mitre.org/). Empirical and demonstrated adversarial techniques involving AI systems.
- OWASP, [Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/). Agent-specific risk taxonomy; useful as a reference, not an ASTRA checklist.
- Microsoft, [Securing MCP: A Control Plane for Agent Tool Execution](https://developer.microsoft.com/blog/securing-mcp-a-control-plane-for-agent-tool-execution/), 22 April 2026.
- OpenAI, [The Hugging Face incident and the road ahead](https://openai.com/index/hugging-face-incident-and-the-road-ahead/), 26 August 2026, and linked technical report. Vendor-published incident account.
- Anthropic, [Detecting and countering misuse of AI: September 2026](https://www.anthropic.com/threat-intelligence-report-september-2026). Vendor threat-intelligence account; distinguish reported observations from independently confirmed facts.
- Palo Alto Networks Unit 42, [Weaponizing the Protectors: TeamPCP's Multi-Stage Supply Chain Attack on Security Infrastructure](https://unit42.paloaltonetworks.com/teampcp-supply-chain-attacks/).

These sources differ in evidentiary character: standards guidance, adversary technique repositories, vendor research, and first-party incident disclosures. They support a design assessment, not a complete census of incidents or proof that every AI deployment has every listed weakness.

## 10. Conclusion

AI is not simply another cloud domain. It introduces new behavior-shaping, decision, delegation, and action mechanisms that deserve explicit architectural discovery. At the same time, most consequences still land in familiar business-impact domains, and many controls remain extensions of identity, data, application, supply-chain, and resilience practices.

**Recommended direction:** develop an optional AI architecture overlay for ASTRA, centered on model and learned behavior; data and context; orchestration and agency; tools and external action; runtime and isolation; and evaluation and lifecycle. Preserve the existing ASTRA workflow, record types, RCIDs, risk matrix, and lightweight character.

The key architectural question is no longer only “What does this system connect to?” It is also: **“What can this system decide to do, using whose authority, based on which information, and with what ability to stop or reverse it?”**


---

## 11. Relationship to the broader emerging-technology architecture model

The AI overlay is one optional profile in a broader ASTRA architecture-profile approach. It should be considered alongside the foundational cloud profile and other applicable profiles for IoT/edge/OT/robotics, quantum and cryptographic transition, distributed systems, space and communications, digital twins, and biotechnology/neurotechnology.

The common discovery model asks about components and control planes, identity and trust, authority, information, integrity and provenance, dependencies, propagation, observability, containment and recovery, and lifecycle/exit. The AI profile adds the six AI-specific layers above; it does not replace the common questions.

See [Emerging Technology Architecture Profiles](emerging-technology-architecture-profiles.md) for the cross-technology model and profile catalog. See the updated [Emerging Technology and Architecture Change Questionnaire](../templates/Emerging_Risks_Questionnaire.md) for the intake and profile-selection prompts.

The distinction remains: cloud is a foundational architecture model; AI is a distinct behavior-and-agency model; other profiles are activated by material architectural characteristics, not by novelty alone.
