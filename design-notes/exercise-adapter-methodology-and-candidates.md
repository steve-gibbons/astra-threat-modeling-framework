# Exercise Adapter Methodology and Candidate Inventory

**Status:** Research and contributor-collaboration note — proposed input capability, not ratified ASTRA methodology  
**Branch:** `research/emerging-technology-profiles-2026-12-25`  
**Relationship:** Supports section 5.6 of [Emerging Technology Architecture Profiles](emerging-technology-architecture-profiles.md).

## 1. Purpose

ASTRA should accept useful contributions from games, card decks, workshops, and structured analytical exercises without requiring participants to translate their work immediately into ASTRA terminology.

The opportunity is not to create another ASTRA game or to standardize every exercise. It is to provide a small, reusable **exercise adapter** that:

- captures what participants actually did and said;
- preserves the source exercise, prompt, and version;
- supports both human and agent scribing;
- retains disagreement, uncertainty, and provenance;
- makes the resulting contributions available for interpretation through existing ASTRA processes.

The adapter is an input and traceability capability. It does not make an exercise an ASTRA assessment, validate the exercise's method, or turn every response into a finding.

## 2. Identifier and marking methodology

### 2.1 Prefer the exercise's own identifier when it has one

Use a card's printed identifier, prompt number, suit/category plus number, title, or other source-defined key when it is present and sufficiently unambiguous. Record the exercise/deck name and edition/version as context; do not assume an identifier is globally unique or stable between editions.

The printed identifier is the shared reference for participants, facilitator, scribe, agent, and later reviewers. Do not invent a second participant-facing identifier scheme when the exercise already supplies a usable one.

### 2.2 A card does not need a pre-existing unique token

When a card or prompt has no unique printed identifier, it can be **marked or referenced locally for the exercise**. The adapter should support several practical alternatives rather than requiring the deck publisher to add identifiers:

- **Removable physical marker:** place a numbered tab, dot, clip, or other removable marker on or beside the card. Keep a simple marker-to-card register.
- **Session sequence:** assign a local sequence when cards are drawn, selected, or first discussed (for example, session item 07). This identifies the occurrence in that session, not a permanent card identity.
- **Layout position:** record a stable position in a deliberately arranged layout (row/column, board location, or numbered slot). Use only while the layout remains fixed and photographed or otherwise recorded.
- **Source location:** identify a page, sheet, image, or panel and its position (for example, page 4, lower-right card). Preserve the source-file or edition reference.
- **Descriptive locator:** use a short title, visible heading, category, or concise distinguishing description where that is enough to identify the prompt reliably.
- **Digital annotation:** use a session overlay, annotation, or local index in a digital deck or shared board, while retaining the underlying source reference.

A local marker is an **adapter-assigned locator**, not a newly discovered publisher identifier. It must not be presented as if it were printed on the original card.

### 2.3 Distinguish source identity, session locator, and occurrence

These are separate concepts and should not be conflated:

1. **Source identity:** the exercise/deck and edition, plus a publisher-defined card ID if one exists. If not, retain the best available source locator and description.
2. **Session locator:** a local marker used to find the relevant card or prompt during this exercise. It may be temporary and need only be unique within the session.
3. **Occurrence:** a particular selection, draw, discussion, vote, or response involving that source item. The same card may be discussed more than once or by multiple groups; each occurrence may need its own record.

For example, a session might identify an unnumbered card as `S1/item-07`, with a source locator of `deck edition X, page 3, second card in row 2`. A later discussion of the same card can retain the same source identity while using a separate occurrence reference.

If a marker is moved, the layout changes, or the locator becomes ambiguous, update the register and preserve the previous reference as an alias where necessary. Do not silently reassign a locator to a different card.

### 2.4 Minimal marking record

For an item without a publisher-defined ID, capture only what is needed to find it again:

- exercise/deck and edition/version, if known;
- session locator or marker;
- locator type (physical marker, sequence, position, page, description, digital annotation);
- source location or concise description;
- image or source reference when available and permitted.

Do not spend more time building an identifier system than the exercise warrants. A removable numbered dot and a small session register may be entirely sufficient.

## 3. Common adapter envelope

The adapter should preserve the exercise's native structure and expose a small common envelope:

| Field | Purpose |
|---|---|
| Exercise identity | Name, publisher/author, deck or method, edition/version, date |
| Source prompt identity | Printed ID or best available source locator; retain original label/category |
| Session locator | Local marker where needed; explicitly distinguish it from a publisher ID |
| Occurrence | Particular draw, selection, vote, discussion, or response |
| Participant response | Exercise-native response plus a neutral disposition such as discussed, selected, rejected, not applicable, unresolved |
| Participant reasoning | Original wording, scenario, observation, rationale, disagreement |
| Architecture context | Component, actor, data, boundary, operation, process, or environment, where known |
| Provenance | Contributor or role, group, scribe, source, and corroboration |
| Follow-up | Question, evidence request, owner, specialist referral, or unresolved issue |

The common envelope is not intended to replace method-specific fields. Preserve native fields and relationships when they carry analytical meaning—for example, individual estimates in a voting exercise, HAZOP guide words and deviations, or STPA control actions and constraints.

## 4. Capture workflow

1. **Identify the exercise.** Record its name, source, edition/version, and session context. Do not infer an edition from a card number.
2. **Inspect its identifiers.** Use publisher-defined identifiers where available. Determine whether they are unique within the deck and edition.
3. **Choose a locator only where needed.** For unnumbered or ambiguous items, use a removable marker, session sequence, stable layout position, source location, descriptive locator, or digital annotation. Record the locator type.
4. **Capture the contribution in the participant's terms.** Preserve the prompt, response, reasoning, and disagreement before normalization.
5. **Record occurrence and provenance.** Distinguish a source card from each time it is selected or discussed.
6. **Add architecture context.** Associate the contribution with relevant system elements only where supported; leave unknown context unknown.
7. **Normalize after capture.** An agent or practitioner may suggest ASTRA interpretations, relevant lenses, and targeted follow-ups. Preserve the original contribution beside each interpretation.
8. **Review and disposition.** Participants/facilitators can correct, qualify, reject, or mark interpretations unresolved. Only supported conclusions proceed into existing ASTRA records.

### 4.1 Scribing

An automated agent is a preferred scribe when available and suitable; a human scribe remains a fully supported alternative. The capture schema should not depend on who is doing the scribing.

The scribe is a facilitator and recorder, not the authority on participant intent or truth. Participants and facilitators must be able to correct, qualify, reject, or mark an interpretation unresolved. The scribe should preserve the participant's language before translating it into ASTRA terminology.

### 4.2 Capture formats

- **Card-/prompt-keyed response list:** compact capture for a facilitated exercise.
- **Structured session log:** one record per occurrence, with source identity, session locator if needed, response, rationale, context, provenance, and follow-up.
- **Prompt-to-ASTRA mapping sheet:** candidate relationships between prompts/method outputs and ASTRA questions or existing records. Mappings are navigation aids, not equivalence claims.

A compact notation may be:

`<exercise/version> | <source ID or locator> | <occurrence> | <response> | <system context> | <rationale> | <open question>`

Example using an unnumbered prompt:

`Security Cards/2013 | session S1/item-07 (removable marker) | occurrence 02 | discussed | payment API | caller may alter another customer's transaction | Which authorization check binds caller, account, and transaction?`

This is an illustrative capture record, not an assertion that the cited deck contains that prompt.

## 5. Agent-assisted interpretation

An assistant processing exercise input should:

1. Resolve the exercise and edition/version before interpreting source prompts. If unavailable, preserve the source as unresolved and ask for the minimum information needed; do not guess.
2. Resolve the source ID or locator using the recorded locator type and source reference. Do not mistake a session marker for a publisher-defined ID.
3. Separate the exercise prompt from the participant's scenario, rationale, and conclusion.
4. Identify candidate architecture elements, actors, boundaries, operations, consequences, and concerns from the contribution.
5. Suggest relevant ASTRA lenses or complementary methods with the architecture evidence that triggered the suggestion.
6. Ask only targeted questions whose answers could materially change interpretation, scope, consequence, or next action.
7. Deduplicate repeated observations without losing distinct scenarios, contributors, votes, or disagreements.
8. Map supported conclusions into existing ASTRA record types and RCIDs only after considering business consequences and source evidence.
9. Retain rejected, ambiguous, not-applicable, and unresolved contributions when they explain coverage or decisions.

### 5.1 Interpretation guardrails

- A game category, suit, color, card number, prompt, or workshop guide word is not an ASTRA RCID.
- A prompt-to-STRIDE/LINDDUN mapping is a navigation aid, not proof that a threat exists.
- A selected card or discussed prompt does not establish exploitability, likelihood, impact, or control failure.
- An unselected or unmentioned prompt does not prove that the associated concern is absent.
- A deck is not necessarily exhaustive for the system or its current architecture.
- Do not import another exercise's scoring or risk model into ASTRA.
- Preserve disagreements and individual contributions when collapsing them would lose useful information.
- Preserve source and edition references; do not reproduce copyrighted prompt text wholesale in ASTRA materials. Use identifiers and concise references where permitted, and use user-provided or appropriately licensed text when exact wording is needed.
- Do not require a particular game, deck, or workshop. The adapter should accommodate other prompt sets and structured exercises without changes to ASTRA's core methodology.

## 6. Candidate inventory

This is a research inventory to help contributors identify, evaluate, and test candidate inputs. It is not an endorsement, a claim that every candidate is current, or a claim that all candidates are equivalent threat-modeling methods. Check the linked primary source for current materials, editions, licensing, and availability before use.

### 6.1 Priority card-based threat-elicitation candidates

| Candidate | Purpose and structure | Why it is useful to ASTRA | Primary source |
|---|---|---|---|
| **Elevation of Privilege (EoP)** | Microsoft-originated threat-modeling card game based on STRIDE; prompts developers, architects, and security practitioners to examine software/system threats. | Baseline adapter; printed card identifiers and a familiar threat taxonomy. | [Microsoft download and license](https://www.microsoft.com/en-us/download/details.aspx?id=20303) |
| **OWASP Cornucopia** | Card game to help software teams identify application-security requirements. Includes Website App, Mobile App, and Companion material; companion suits can add focused topics. | Tests multiple editions/decks, application-security requirements, and extension mechanisms. Companion material includes topics such as cloud, LLMs, and agentic AI. | [Project](https://cornucopia.owasp.org/), [About/licensing](https://cornucopia.owasp.org/about), [Companion Edition announcement](https://cornucopia.owasp.org/news/20250807-owasp-cornucopia-companion-edition), [GitHub](https://github.com/OWASP/cornucopia) |
| **LINDDUN GO** | Lean privacy threat-modeling card game with 33 threat cards across seven LINDDUN threat types; uses a system sketch and structured brainstorming. The redesigned 2024 deck is available. | Strong privacy-oriented contrast to STRIDE; prompts, hotspots, elicitation questions, and consequences are useful for traceable normalization. | [Official game and downloads](https://linddun.org/go/), [Getting started](https://linddun.org/go-getting-started/), [Methods comparison](https://linddun.org/methods/) |
| **The Security Cards (University of Washington)** | 42-card security brainstorming kit across Human Impact, Adversary Motivations, Adversary Resources, and Adversary Methods; includes custom-card templates. | Tests open-ended ideation and dimensions that do not map neatly to a threat taxonomy. | [Official project and license](https://securitycards.cs.washington.edu/) |

**Initial validation recommendation:** use EoP, Cornucopia, and LINDDUN GO as the first three adapters. Add Security Cards to test non-taxonomic brainstorming and locally marked prompts.

**Initial licensing/reuse notes (verify the exact asset before reuse):** Microsoft identifies EoP as CC BY 3.0 US; OWASP Cornucopia states CC BY-SA 4.0 except where otherwise noted; the LINDDUN GO 2024 deck identifies CC BY 4.0; and the University of Washington Security Cards are CC BY-NC-ND 3.0. The last license does not permit derivative adaptations, so use Security Cards to test capture/adapter behavior without copying or modifying its card content. For every other candidate, confirm the current license and any asset-specific exceptions before reproducing, adapting, or redistributing material.

### 6.2 Adjacent security and incident-response games

| Candidate | Purpose and structure | Potential ASTRA use | Primary source / status |
|---|---|---|---|
| **Protection Poker** | Collaborative security risk estimation for agile development requirements; participants estimate asset value and exposure and discuss differing estimates. It has its own risk calculation. | Test individual input, voting, disagreement, convergence, and preservation of a method-specific estimate without importing its score into ASTRA. | [SINTEF description](https://www.sintef.no/en/digital/departments/software-engineering-safety-and-security/sos-agile/sos-agile-blog/protection-poker/). Adjacent method, not a threat-prompt deck. |
| **Backdoors & Breaches** | Cooperative incident-response card game. The official online platform lists a core deck and multiple expansions, including an Industrial Control Systems & Operational Technology deck. | Test scenario, event, detection, inject, decision, and incident-sequence capture; useful for operational and response-readiness exercises rather than design-time threat elicitation alone. | [Official game](https://home.backdoorsandbreaches.com/), [Online game and deck list](https://play.backdoorsandbreaches.com/). |
| **Elevation of Autonomy** | Third-party card-based threat-modeling deck focused on AI, LLM, and agentic systems. Public descriptions differ on card counts; do not rely on a count without checking the current edition. | Candidate for testing AI/agentic architecture prompts and the relationship to EoP-style play. Compare its coverage with Cornucopia Companion rather than assuming either is comprehensive. | [GitHub project](https://github.com/BrettCrawley/elevation-of-autonomy), [publisher/product description](https://cybersecgames.com/collections/ai-machine-learning-threat-modeling/products/elevation-of-autonomy). Third-party project; review maintenance and license before use. |
| **Information Privacy by Design Cards** | University of Nottingham design-oriented cards intended to help designers engage with privacy and data-protection concepts. | Tests contributions from design, legal, and business participants rather than security practitioners alone. | [University of Nottingham project](https://www.nottingham.ac.uk/research/groups/mixedrealitylab/projects/information-privacy-by-design-cards.aspx). Verify current availability and reuse terms. |

### 6.3 Further discovery leads

These are candidates for contributor research, not yet sufficiently evaluated here to support detailed claims or prioritization:

- **OWASP Cumulus** — cloud-focused security gamification/card-game lead.
- **Riskio** — cybersecurity learning/game lead aimed at broader audiences.
- **The Agile App Security Game** — application-development security game lead.
- **Social Engineering Requirements Game** — requirements-elicitation lead focused on social engineering.
- **Control-Alt-Hack** — security and privacy awareness game.
- **OWASP Snakes and Ladders** — security education/gamification lead.
- **Privacy Ideation Cards** — privacy-design prompt lead.
- **Rolls and Responders** — incident-response exercise lead.
- **Oh Noes!** — incident-response role-playing lead.

A useful starting point for discovering additional security games and card formats is [Adam Shostack's security games catalog](https://shostack.org/games). Contributors should verify that each item is a distinct, obtainable exercise and determine its audience, mechanics, source, current status, and reuse conditions before promoting it from this leads list.

## 7. Structured analytical methods: adapters beyond games

These are not card games. They are established methods with their own analytical structures. The adapter may capture their outputs, but must preserve method-specific fields and must not reduce them to generic prompt/response records.

| Method | Native analytical structure to preserve | Reference |
|---|---|---|
| **HAZOP** | Study scope, nodes, design intent, parameters, guide words, deviations, causes, consequences, safeguards, recommendations, and follow-up. | [IEC 61882:2016 — HAZOP application guide](https://webstore.iec.ch/en/publication/24321) |
| **FMEA/FMECA** | Item/function, failure mode, cause, local and system effects, detection, treatment, and any method-specific criticality assessment. | [IEC 60812:2018 — FMEA/FMECA](https://webstore.iec.ch/en/publication/26359) |
| **STPA** | Losses, hazards, safety constraints, control structure, controllers, control actions, feedback, unsafe control actions, and causal scenarios. | [MIT STPA Handbook](https://psas.scripts.mit.edu/home/get_file1.php?name=STPA_Handbook.pdf) |
| **Fault Tree Analysis (FTA)** | Defined top event, contributing events, logical relationships, assumptions, and boundary conditions. | Use the applicable domain/industry standard and qualified practitioner guidance; select a current authoritative reference for the specific application. |
| **Layer of Protection Analysis (LOPA)** | Defined scenario, initiating event, enabling conditions, independent protection layers, assumptions, and qualified process-safety review. | Use the applicable domain/industry standard and qualified practitioner guidance; select a current authoritative reference for the specific application. |

These methods are not interchangeable with STRIDE or LINDDUN. They answer different engineering, operational, safety, failure, or adversary-analysis questions. Their use requires suitable competence and, where warranted, specialist ownership. ASTRA can preserve relevant outputs and business context; it does not claim to perform or certify the specialist analysis.

## 8. Validation plan

Use a deliberately small, contrasting set:

1. **EoP:** source-defined card identifiers and STRIDE-oriented prompts.
2. **Cornucopia:** multiple editions/decks and application-security requirement elicitation.
3. **LINDDUN GO:** privacy prompts, hotspots, and system-sketch context.
4. **Security Cards:** multidimensional brainstorming and locally marked prompts.
5. **Protection Poker:** individual estimates, disagreement, and method-specific scoring.
6. **Backdoors & Breaches:** scenario sequence, incident injects, detection, and response decisions.
7. **One non-card method (HAZOP or STPA):** method-specific structured records and competence boundary.

Evaluate:

- **Capture fidelity:** original prompt, participant language, rationale, and disagreements survive.
- **Locator integrity:** source identity and session locator remain distinct and resolvable, including when the source has no unique card ID.
- **Occurrence integrity:** repeated use of the same card or prompt does not overwrite earlier discussion.
- **Provenance:** reviewers can tell who contributed what, in which session, and from which source.
- **Interpretation quality:** the assistant distinguishes prompt, observation, inference, and conclusion.
- **Participation accessibility:** participants can contribute domain knowledge without first learning ASTRA terminology.
- **Review utility:** normalized output helps identify architecture questions, candidate threats, consequences, evidence needs, and specialist follow-ups.
- **Burden:** capture and normalization do not create a second questionnaire or disproportionate administration work.

Success is not converting every prompt into a finding. Success is preserving useful participant thinking and making it traceable and usable in the existing ASTRA review.

## 9. Contributor requests

Contributors can help by:

- proposing additional games, card decks, workshop formats, or structured methods with primary-source links;
- verifying current editions, availability, maintenance status, and licensing/reuse conditions;
- documenting the mechanics and native identifiers—or practical marking approaches where none exist;
- supplying sample capture records using public, appropriately licensed, or original material;
- testing whether a candidate fits the common adapter envelope without losing method-specific meaning;
- identifying false equivalences, missing provenance, ambiguous locators, or unnecessary capture burden;
- recommending a small number of high-value validation exercises.

For each proposed candidate, please provide: **name and source; intended audience; analytical purpose; format/mechanics; source identifier or marking approach; edition/version; availability; license/reuse constraints; and why it adds a distinct test to the adapter.**

## 10. Guardrails and scope

- This note is a research proposal and contributor inventory, not ratified ASTRA methodology.
- Exercise adapters are optional input mechanisms; they do not create a parallel ASTRA workflow.
- Use existing ASTRA record types, RCIDs, and risk matrix. No new RCIDs, scoring systems, or record types are proposed here.
- A suggested exercise or method is not evidence that it has been performed.
- Exercise completion does not establish ASTRA review completion, security assurance, safety, regulatory compliance, or practitioner competence.
- Preserve original material and method-specific provenance; do not silently normalize away uncertainty or disagreement.
- Check licensing before copying, adapting, redistributing, or incorporating third-party cards or prompts.

