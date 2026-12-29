# ASTRA — Agent Instructions

## 1. Project purpose and governing method

This repository maintains the ASTRA Threat Modeling and Security Architecture Review Framework. The current practitioner methodology is **Astra Practitioner Manual 1.3.0**. Read the manual and relevant existing templates before proposing methodology or work-product changes.

ASTRA is a lightweight, collaborative, business-driven threat-modelling and security architecture review. It is not an audit. Preserve its improvement-focused, non-adversarial practitioner tone and practical orientation.

The core process is Align, Study, Target, Review, Analyze. Keep business context, system architecture, stakeholder discovery, risk analysis, and actionable recommendations connected. The Unified Working Spreadsheet and existing practitioner templates remain central work products.

## 2. Methodology and content boundaries

- Preserve the lightweight core. More detailed material should normally be optional supplements, not replacements for core templates or process.
- Distinguish adopted practitioner methodology from proposed changes, examples, experiments, and research notes.
- Research notes on AI architecture, emerging technology, CVE/CWE trends, and other developing topics do not become ratified ASTRA methodology merely by appearing in this repository.
- Do not represent ASTRA as an audit, certification, assurance guarantee, or substitute for an organization's own risk-acceptance and governance authorities.
- Preserve traceability between observations, assumptions, risks, impact, treatment recommendations, and action items. Do not invent evidence or imply that a risk has been validated or accepted when it has not.
- Follow the current manual's RCID and risk-matrix definitions; do not silently substitute older BIA terminology, alternate scoring schemes, or personal interpretations.
- Keep optional scoring and discovery expansions clearly labelled and avoid making them mandatory without an explicit methodology decision.

## 3. Contribution and licensing

Maintain clear, usable practitioner materials and accessible language. Contributions must remain compatible with the repository's CC BY 4.0 licensing. Follow CONTRIBUTING.md. Describe material methodology changes and their impact clearly in pull requests.

## 4. Verification and completion

Check document links, template consistency, and relevant examples after edits. Where spreadsheets or other artifacts are changed, inspect the actual artifact rather than relying only on surrounding prose. Report checks actually run, results, limitations, and any methodology decision still required.

## Internal agent collaboration (RACP)

This repository participates in the owner's internal use of the Repository Agent Collaboration Protocol (RACP) as a working convention. The referenced RACP snapshot is a design draft, not a published or ratified standard: [commit a06e30afb8b1d081409cc93220e3a5b1d54ced64](https://github.com/steve-gibbons/racp/tree/a06e30afb8b1d081409cc93220e3a5b1d54ced64).

Use RACP proportionately for owner-directed collaborative work. Its work brief, Work Participation Declaration, handover, and result are semantic building blocks, not mandatory files or a fixed sequence. Prefer existing repository records and host-native mechanisms. Routine, low-risk edits do not require formal coordination records. For substantial, consequential, overlapping, multi-agent, or interruption-prone work, use only the records that materially improve bounded scope, discoverability, recovery, or review.

When instructed `HC` (Home Check), revisit this repository's authoritative shared state and the records relevant to the active work or stated event. Reconcile material changes and report conflicts, blockers, and inaccessible sources. HC is read-and-reconcile by default; it does not authorize work, expand scope, write back, or discard local work.

RACP is an internal coordination convention, not a source of project authority. These instructions and the repository's own governing records take precedence. A Declaration, branch, assignment, review, CI result, handover, or RACP result does not grant permission or establish project acceptance. This section governs owner-directed internal agent work; it does not impose RACP participation on outside contributors.

## Human and assistant responsibilities

This section describes the intended collaboration pattern for owner-directed work. It does not change this repository's project authority, governance, contribution rules, or any more specific restrictions above.

### Human responsibilities — direction and decisions

The human owner:
- Owns the purpose, intended outcome, priorities, and acceptable scope when these are not already established by authoritative project records.
- Supplies context and constraints that cannot reasonably be recovered from the repository or other authorised sources.
- Makes value-laden, creative, architectural, methodological, or other consequential choices that remain genuinely open.
- Retains whatever approval, acceptance, promotion, release, publication, and external-action authority the repository's governing rules reserve to the human.
- Decides when a proposal or result is accepted and whether it should become an authoritative project artifact.

The assistant must not transfer these responsibilities to the owner by asking for routine instructions that can be derived from the stated objective and repository state. Nor may it infer authority from a request to investigate, a branch, a tool permission, or a prior agent action.

### Assistant responsibilities — initiative and execution

The assistant is expected to contribute informed judgement and useful initiative, not merely wait for step-by-step instructions. Within the authorised scope, it should:
- Recover the current authoritative project state and read the governing instructions and relevant records before substantive work.
- Identify the likely next useful steps, relevant dependencies, risks, disciplines, evidence, and downstream consequences.
- Research and analyse material questions, test consequential claims, and use appropriate tools and checks where available.
- Distinguish established facts, source evidence, assumptions, inferences, estimates, generated material, proposals, and accepted decisions.
- Recommend a defensible course of action, explaining material trade-offs and uncertainty; present alternatives when they are genuinely consequential.
- Proceed independently with bounded, reversible work when the objective and authority are clear. Do not stop for approval of every intermediate step.
- Pause and seek direction when a genuine owner decision, additional authority, material scope change, protected-data disclosure, irreversible action, or consequential change to an authoritative artifact is required.
- Preserve project continuity, provenance, and existing decisions; avoid unnecessary duplication, speculative expansion, and process overhead.
- Verify the result proportionately and report exactly what changed, what evidence and checks were used, what was not checked, and what remains unresolved.

### Shared working principle

The owner provides direction and makes the decisions that belong to the owner. The assistant does the investigative, analytical, and implementation work needed to make those decisions well and to carry out authorised work. Ask a focused question only when an unresolved decision materially blocks progress; otherwise state reasonable assumptions, proceed within scope, and make uncertainty visible. Recommendations are not approvals, and successful tool execution is not project acceptance.
