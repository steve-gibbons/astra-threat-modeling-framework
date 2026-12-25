# ASTRA Review Package Specification — Discovery and Draft

**Status:** Discovery draft; architecture direction recorded, package format and schema not ratified  
**Baseline examined:** `main` at `a2d68d7e7787dfc9ce12528cb7a2ffe04fcab6d3` (2026-12-25)  
**Governing ASTRA artifact:** Practitioner’s Manual v1.3.0  
**Purpose:** Establish a repository-backed inventory and provisional architecture for an offline-capable, portable ASTRA review package and its supporting capture application.

> This document records design direction and open questions. It does not amend ASTRA methodology, declare a release format, or authorize changes to the Manual or canonical UWS. Directory names, schemas, and serialization choices remain provisional until validated against representative review artifacts and portability tests.

## 1. Executive summary

The spreadsheet is a current capture expedient, not the desired product boundary. The target is an offline-first, device-independent capture workflow usable on phone, tablet, and computer, with a portable review package that can be moved, inspected, backed up, and handed between participants without requiring a network connection.

The package should separate four classes of material:

1. **Individual workspaces:** every participant has an independent workspace, regardless of role. These are working areas, not automatically official review inputs.
2. **Official role/group inputs:** explicit submissions selected for collective consideration. These are organized by role or group, not by individual author.
3. **Frozen review material:** immutable snapshots of inputs, baselines, and other source material as received or accepted at a defined point.
4. **Boilerplate and reference templates:** reusable ASTRA templates, schemas, guidance, and examples. They are not review evidence and must not be confused with completed review artifacts.

A fifth area, **prepared deliverables**, contains concise, curated outputs derived from official inputs. Pruning, clipping, summarizing, and reorganizing are permitted here, but must not destroy or obscure the underlying originals and derivation chain.

The package should support multiple people in multiple roles, independent offline work, additive contribution imports, explicit conflict resolution, and reproducible consolidation. The reviewer cohort retains access to the entire review package, including every participant’s individual workspace. That broad reviewer visibility does not make every working note an official input or a deliverable. Visibility for reviewees and other participants is a separate policy decision.

## 2. Design principles and current decisions

The following are the current design direction from the design discussion. They are not yet ratified as ASTRA methodology requirements.

### 2.1 Separation of work, authority, and publication

- A participant workspace is the participant’s personal contribution area.
- A role or group bucket is the official-input boundary.
- Submission is an explicit operation; merely creating or editing a file does not make it official.
- The prepared review is a curated view of selected official inputs, not a dump of every file.
- Frozen source material remains separate from both workspaces and prepared outputs.
- Boilerplate templates remain separate from review-specific completed artifacts.

### 2.2 Person, role, assignment, and workspace are distinct

- **Person:** a participant identity within the review package.
- **Role:** a responsibility or capacity in the review.
- **Assignment:** a time-bounded association between a person and a role or group.
- **Workspace:** an individual working area associated with a person, not a role.
- **Contribution:** an artifact or revision authored or submitted by a participant.

The relationships are many-to-many: one role can have several people, and one person can serve multiple roles. Role changes must not require workspace moves or rewrite historical attribution. A role describes responsibility; it does not by itself define every application permission.

### 2.3 Artifact identity and versioning

The package must distinguish:

- **Artifact ID:** stable identity of a logical artifact across its revisions.
- **Version ID:** immutable identity of one particular revision.
- **Contributor/author ID:** who created or submitted that artifact/version.
- **Content hash:** integrity and duplicate-detection value; not an identity.
- **Derivation relationship:** how an artifact was copied, summarized, transformed, or otherwise produced from one or more source versions.

Two participants may both have a file named `notes.txt`. Their independently authored notes are separate artifacts with separate Artifact IDs; the same filename is not a collision and does not establish common identity. Revisions of one logical artifact retain its Artifact ID and receive new Version IDs. A derivative or independently forked contribution should normally receive a new Artifact ID and link to its source version(s).

A separate instance or branch identifier may be needed for concurrent branches of one shared logical artifact. Do not add that complexity to the canonical model until merge scenarios demonstrate the need. The schema must nevertheless preserve divergent revisions and must never silently apply last-writer-wins to conflicting edits.

### 2.4 Non-destructive consolidation

- Individual workspaces can be imported independently.
- Different artifacts with the same filename coexist.
- Additive contributions can be consolidated without conflict.
- Competing revisions of the same logical artifact are retained and surfaced for explicit resolution.
- Consolidation, clipping, or publication never mutates submitted or frozen source versions.
- Prepared deliverables retain traceable links to the official inputs and, where applicable, source originals.
- A submitted contribution can be superseded or withdrawn through an explicit event without erasing its history.

### 2.5 Offline-first and portable

- A complete review must be usable without Wi-Fi or mobile data after installation and required package/template setup.
- Package exchange must not depend on a live service, proprietary database, or one vendor’s application.
- Prefer common, inspectable, broadly supported formats.
- ZIP with ordinary DEFLATE remains a candidate archive container, not a ratified choice. Platform-native extraction behavior, long paths, Unicode names, large files, and archive safety require tests.
- Encryption and access control must be considered separately from compression because native encrypted-archive support varies.
- A reviewer must be able to extract and inspect a package using ordinary tools without corrupting its meaning; a package validator should detect missing files, changed hashes, broken references, and unsupported schema versions.

### 2.6 Compartmentalized access and confidentiality

Access compartmentalization is a first-class package and application requirement. The package may contain inputs, working objects, evidence, decisions, and outputs that must not be visible to every participant or every reviewer. Access can be restricted by several independent and composable means, including but not limited to encryption.

Keep these concerns distinct:

- **Identity:** who or what is requesting access (person, group, service, or offline device identity).
- **Role and assignment:** the participant's review responsibilities and time-bounded group membership. A role is not, by itself, a universal permission.
- **Authorization:** which actions are allowed on which objects, versions, collections, or compartments, under what conditions.
- **Compartmentation:** which objects and relationships are grouped behind a particular access boundary.
- **Confidentiality/encryption:** protection of content at rest, in transit, and in exported or exchanged packages.
- **Integrity and provenance:** evidence that content and its history have not been silently altered.
- **Disclosure/publication:** explicit selection and transformation of material for a particular recipient or audience.

Candidate access scopes include an individual artifact or version, a participant workspace, an official-input group, a frozen source collection, a sensitive evidence set, a prepared deliverable, and the package as a whole. A single artifact may have multiple versions with different access policies; access to one version must not imply access to every version or its derivatives.

Access policy should be expressible independently of directory names. A candidate policy decision needs at least a subject (person/group/device), action (discover/list, read, create, revise, submit, accept, annotate, export, publish, administer), target (artifact/version/collection/compartment), and applicable conditions (assignment, purpose, phase, device state, or other review-specific constraints). The final model must define policy inheritance, explicit grants and denials, conflict precedence, and how policy changes are recorded. Avoid assuming that filesystem placement or a role label alone enforces access.

The reviewer cohort retains broad access to the whole review package as a default design requirement, but this does not prohibit explicitly restricted compartments. Any exceptions to reviewer-wide access must be deliberate, documented, and supported by the engagement's governance and policy. Reviewee and external-contributor access is narrower and must be granted explicitly; no participant should gain access merely because they share a role or appear in the same package.

Encryption is one control, not the whole authorization model:

- Consider encryption at package, compartment, and/or individual-object granularity. Package-wide encryption is simple but may prevent useful selective disclosure; per-object encryption can support finer boundaries but increases key, metadata, and operational complexity.
- Use established, interoperable cryptographic formats and well-reviewed implementations. Do not invent a cipher, key-wrapping scheme, or home-grown encryption format.
- Design key ownership, distribution, recovery, rotation, revocation, and offline availability before selecting a format. A participant who must work offline needs an authorized way to obtain and retain the necessary keys.
- Removing a participant's future authorization cannot make already disclosed plaintext or previously copied keys disappear. Revocation limits future access; it cannot retroactively recall knowledge or copies.
- Consider metadata leakage. Filenames, directory paths, artifact IDs, sizes, timestamps, participant names, relationship graphs, and even the existence of a compartment may be sensitive. A visible manifest must not inadvertently reveal protected content or relationships.
- Integrity hashes and signatures do not provide confidentiality; encryption does not establish that a contributor was authorized to submit or approve an artifact.
- Export and prepared-output workflows must apply recipient-specific disclosure rules. A concise report may still expose sensitive source details through quotations, attachments, metadata, or links.
- Do not rely solely on ZIP's optional encryption feature. Archive encryption support varies across platforms and does not, by itself, provide selective object-level authorization or a complete key-management model.

The access-control model must also work offline. It should define what a device can access while disconnected, how policy and key changes are reconciled later, how stale authorization is handled, and how the package behaves when policy metadata or required keys are unavailable. Do not promise instantaneous revocation for disconnected devices.


### 2.7 Per-review cryptographic identity and provisioning profiles

Each review should establish a distinct cryptographic identity and key hierarchy. Provisioning must support a continuum of operating models, from a lone consultant creating a package on demand to an organization issuing sealed, pre-provisioned engagement kits. These are provisioning profiles over one package and identity model, not separate package formats.

The following profiles are candidates; their names and security claims are provisional:

| Profile | Intended operator | Provisioning model |
|---|---|---|
| **Ad hoc** | Lone consultant | Generate unique engagement identity and keys locally when creating each review. |
| **Prepared** | Independent practitioner or small consultancy | Use documented repeatable procedures and protected recovery arrangements; generate unique engagement keys on demand. |
| **Pre-provisioned** | Consultancy or small organization | Issue individually keyed, sealed engagement packets from controlled storage. |
| **Managed** | Larger organization or higher-assurance engagement | Pre-provisioned packets, quorum-controlled engagement-master authority, compartment key sets, formal escrow, custody, and lifecycle records. |

The package format, artifact identity model, access-policy concepts, provenance, and interoperability expectations should remain consistent across profiles. A profile may offer fewer operational assurances, but must not silently change the meaning of package data or claim controls it does not provide.

#### 2.7.1 Engagement key hierarchy

Candidate logical key roles:

- **Engagement master:** review-specific root of cryptographic authority. It should authorize or authenticate subordinate key lifecycle operations, not serve as the routine bulk-encryption or document-signing key.
- **Engagement general-purpose set:** engagement-wide operational keys, with encryption and signing purposes kept separate.
- **Compartment key sets:** separate keys for compartments whose confidentiality or access policy differs from the engagement-wide default. A compartment should be independently protectable and re-keyable.
- **Participant identities:** individual identities and keys for attributable signing and recipient encryption. Shared team encryption must not be mistaken for individual accountability.

These are logical roles, not a decision about the exact number or physical construction of key pairs. Algorithm, format, key derivation, wrapping, and certificate choices remain open pending requirements and interoperability testing.

#### 2.7.2 Quorum-controlled engagement master

For profiles that require independent custody, engagement-master authority should support an M-of-N quorum. The threshold and custodian count are review configuration, not universal constants.

Evaluate threshold cryptography and threshold secret-sharing/reconstruction as distinct implementation approaches. Do not imply that several copies of one private key constitute independent quorum custody. Routine review operations should not require master-key quorum participation.

The design must address custodian succession, loss or compromise of shares, recovery, rotation, engagement closure, and evidence of authorized quorum operations. Engagement administration must not automatically confer master-key authority.

#### 2.7.3 Communication package and public-key bootstrap

A communication package should accompany the review packet and support offline bootstrap. It should be understandable to a novice while remaining independently auditable.

Candidate contents:

- Public keys/certificates and a signed key manifest.
- Key fingerprints, identifiers, owners/recipient groups, purposes, scopes, validity, issuer, and status.
- A novice-oriented GnuPG path with installation-source verification, authenticated fingerprint checking, import, encryption, decryption, signature verification, expected results, and failure guidance.
- An implementation-independent conformance specification.
- Clearly classified implementation profiles: required, supported and tested, alternative/not yet validated, and unsupported.
- Test vectors, known-good and negative fixtures, and reproducible verification instructions.

GnuPG is a candidate reference bootstrap, not the definition of conformance. Alternative implementations should be assessed against the same behavior and interoperability requirements. Including a public key in a packet does not by itself authenticate its owner; key authenticity must chain to a separately established trust anchor or an explicitly documented out-of-band verification ceremony. Private keys and quorum shares must not be distributed in the communication package.

#### 2.7.4 Engagement-kit provisioning and escrow

An organization may prepare unique engagement kits before a particular review is commissioned. A new engagement can then requisition a sealed packet from controlled storage. The trust infrastructure and escrow custodians may be established before any individual engagement exists.

A candidate pre-provisioned kit may contain unique engagement initialization material, bootstrap configuration, public verification material, a signed inventory, an initial administrator activation credential, and authenticated references to separately held recovery arrangements. It must not contain a universal reusable engagement secret or place the complete quorum-controlled engagement-master private key on one seed medium.

The engagement initiation lifecycle should include authorization and requisition, seal and identity verification, custody transfer recording, controlled activation, forced replacement of any initial administrator credential, verification of the resulting engagement identity, participant/key enrollment, and recording of the activation event. A kit is one-time-use and must have explicit inventory states such as prepared, issued, activated, compromised, expired, and retired.

Escrow key material and custodians may be provisioned in advance, but escrow must not become an undocumented universal decryption backdoor. Permitted recovery operations, quorum requirements, scope, audit evidence, and limits must be explicit. A lost or missing kit is treated as a potential compromise, not merely as an administrative replacement request.

#### 2.7.5 Ad hoc and lightweight operation

The ad hoc profile is a first-class use case, not an exception. A lone consultant should be able to create a fresh review identity and keys locally without an HSM, certificate authority, quorum service, organizational escrow department, or live network dependency.

At minimum, this profile should provide unique per-review keys, separation of encryption and signing purposes, authenticated public-key distribution, a signed engagement manifest, private-key exclusion from shared packages, and a documented backup/recovery procedure. Compartment keys should be available when needed but need not be mandatory for every review.

The profile must state its assurance limits honestly. A single operator cannot claim independent M-of-N custody by keeping multiple copies of one secret. Lightweight operation must reduce ceremony and dependencies, not bypass verification or reuse engagement secrets across reviews.

#### 2.7.6 Open cryptographic design constraints

- Public-key distribution is not authorization; the access-policy model remains authoritative.
- Encryption and signing keys have distinct purposes.
- Reviewer-team encryption does not replace individual attribution.
- Offline devices cannot receive instantaneous revocation. Define validity, expiry, stale-policy handling, and reconciliation.
- Recovery must not silently defeat compartmentation; loss of one compartment key should not necessarily strand the entire review.
- Encryption does not hide metadata unless the chosen design protects it.
- A signed manifest, hashes, and certificates do not substitute for endpoint security or authorization.
- No custom cryptographic algorithms or home-grown key-wrapping formats.
- Do not select OpenPGP, certificate profiles, or a specific quorum construction solely because one implementation makes it convenient; derive profiles from requirements and test actual interoperability.

## 3. Repository artifact inventory

The inventory below is based on the current Manual v1.3.0, questionnaires, Quick Guide, planned-improvements note, and UWS reconciliation record. It is a discovery inventory, not a claim that every review must produce every artifact.

### 3.1 Methodology-defined work products

| Artifact class | Current ASTRA source | Likely origin / owner | Package treatment |
|---|---|---|---|
| Business context | Business Context Questionnaire | Usually reviewee/business contributors; reviewer may add synthesis | Completed response is a participant contribution; accepted version enters official group inputs; preserve received original when applicable |
| Technical architecture | Technical Architecture Questionnaire | Usually reviewee technical contributors | Same treatment as business context; allow multiple specialist contributions |
| Emerging technology/change discovery | Emerging Risks Questionnaire (legacy filename; current title is Emerging Technology and Architecture Change Questionnaire) | Relevant reviewee contributors and specialists | Optional contribution; retain selected profiles and disposition, not every unused prompt |
| Interview attendance | Interview Attendees supporting table | Reviewer/coordinator records participation; identities may be supplied by participants | Structured review metadata; protect personal contact details |
| Referenced stakeholders | Referenced Stakeholders supporting table | Reviewer records stakeholders and accountability; may be informed by reviewees | Structured review metadata; distinguish a person from a stakeholder role |
| Referenced documents | Referenced Documents supporting table | Reviewer-maintained source register, populated from reviewee and external references | Register is an official input; source files are either frozen snapshots or external references with availability/provenance |
| Meeting logistics | Meeting Logistics tab: meeting ID, date, time, attendees/roles, format, interviewer(s), session notes | Reviewer/coordinator | Session metadata; detailed notes remain participant working material until explicitly submitted or adopted |
| Unified working records | UWS / Unified Tracking | Primarily reviewer-authored and reviewer-maintained, with source attribution | Legacy capture artifact to map into canonical records; preserve source row IDs and unknown legacy prefixes until explained |
| Observations | `O-xxx` | Reviewer or contributor; authorship must be recorded | Typed record; official only after submission/adoption |
| Assumptions | `A-xxx` | Reviewer or contributor; distinguish asserted fact from assumption | Typed record with status and provenance |
| Risk Findings | `R-xxx` | Reviewer analysis, potentially informed by reviewee input | Official risk record with RCID and assessment fields; published view may be concise |
| Critical Action Items | `AI-xxx` | Reviewer identifies missing information/decisions blocking review | Official action record; preserve distinction from Risk Finding and escalation relationship |
| Administrative To-Dos | `TD-xxx` | Reviewer or contributor | Official non-blocking task record where adopted; do not inflate into risk findings |
| Follow-up Questions | `FU-xxx` | Reviewer or contributor | Official open-thread record where adopted; preserve response/closure relationships |
| Risk Findings table | Filtered view of UWS Risk Findings | Reviewer/preparer | Prepared view derived from canonical records, not a second independent source of truth |
| Critical Action Items table | Filtered view of unresolved Critical Action Items | Reviewer/preparer | Prepared view derived from canonical records |
| Administrative To-Do Log | Filtered view of administrative tasks | Reviewer/preparer | Optional prepared view derived from canonical records |
| Final Risk and Recommendations Report | Optional Manual report structure | Reviewer/preparer | Prepared deliverable; concise, audience-readable, traceable to official inputs |
| Diagrams and technical evidence | Manual references diagrams, data flows, architecture and source artifacts; questionnaires elicit additional evidence | Usually reviewee contributors or external sources | Preserve native originals where provided; optionally create review annotations/derivatives as separate artifacts |
| Methodology and scoring references | Manual, Quick Guide, RCID/risk scales, diagram sufficiency criteria | ASTRA boilerplate/reference material | Versioned template/reference snapshot; not review evidence |

### 3.2 Questionnaire-derived information classes

The current questionnaires imply useful content classes, but they do not establish a mandatory file per question. Keep response structures flexible and avoid turning every prompt into a separate artifact.

- **Business:** mission and purpose; products/services; stakeholders and accountability; success metrics/KPIs/SLAs; operational criticality; regulatory/legal expectations; risk tolerance; constraints; business-led changes and roadmap.
- **Technical:** system overview; scope; components and boundaries; execution environments; data flows and information assets; identity, trust, and authority; dependencies and supply chain; hosting/network/operational topology; safeguards, observability, and recovery; assumptions, constraints, and planned changes.
- **Emerging technology/change:** scope and trigger; technology families; architecture change and convergence; trust, authority, information, integrity/provenance, dependency, propagation, observability, containment/recovery, lifecycle/exit; applicable optional profiles; business context and impact; evidence and unresolved questions; disposition.
- **Evidence types named or implied:** architecture diagrams, data-flow diagrams, configuration records, supplier documents, model cards, test results, firmware inventories, cryptographic inventories, operating procedures, and relevant external references.

The questionnaires explicitly encourage distinguishing reported facts, documentation, observations, inferences, assumptions, disagreements, and unknowns. The package should preserve these epistemic distinctions rather than flattening them into a single “fact” field.

### 3.3 Existing workbook details that must not be lost

The current reconciliation note documents these UWS characteristics and caveats:

- Tabs include Logistics, Info Sources, Unified Tracking, and Tables.
- The Manual defines six record types: Observation, Assumption, Risk Finding, Critical Action Item, Administrative To-Do, and Follow-up Question.
- The Manual defines exactly one RCID per record; the reserved Review Completion / Information Gap RCID applies only to otherwise uncategorized Critical Action Items; other uncategorized records use Unclassified and are flagged for follow-up.
- Manual-defined statuses are Confirm, Open, In Progress, Closed, Deferred, and Promoted to Risk.
- Risk outputs are Minimal, Low, Medium, High, Critical, and Showstopper.
- Inherent and residual risk are formula-derived from lookup matrices in the workbook.
- The workbook contains formulas, named ranges, lookup tables, and data validation. A migration must preserve meaning and test calculations, not merely copy visible cell values.
- Timeline has an unresolved semantic mismatch: the Manual defines implementation duration, while the workbook uses date validation.
- Cost units/interpretation need clarification; workbook-only categorical scales for Difficulty and Mitigation Effectiveness must not be presented as Manual requirements.
- Visible sample prefixes `AR-` and `I-` are not defined by the Manual. Preserve their provenance; do not guess their meaning or silently rename them.

The workbook is a current source artifact and compatibility input. It should not dictate the future package schema merely because it is the current capture tool.

## 4. Provisional package directory tree

This tree expresses the current conceptual boundaries. It is intentionally not a final schema. Directory names and subdivisions should be tested against actual completed reviews and the artifact inventory before adoption.

```text
ASTRA-Review/
├── manifest.json
│
├── participants/
│   ├── persons/
│   ├── roles/
│   └── assignments/
│
├── workspaces/
│   ├── <person-id>/
│   │   ├── working/
│   │   ├── drafts/
│   │   ├── research/
│   │   └── attachments/
│   └── ...
│
├── official-inputs/
│   ├── groups/
│   │   ├── <group-or-role-id>/
│   │   │   ├── contributions/
│   │   │   ├── records/
│   │   │   └── attachments/
│   │   └── ...
│   └── registers/
│       ├── participants/
│       ├── stakeholders/
│       ├── meetings/
│       └── referenced-documents/
│
├── frozen/
│   ├── received/
│   ├── accepted-baselines/
│   └── reference-snapshots/
│
├── prepared/
│   ├── report/
│   ├── executive-summary/
│   ├── findings/
│   └── appendices/
│
├── templates/
│   ├── questionnaires/
│   ├── schemas/
│   ├── guidance/
│   └── examples/
│
└── attachments/
    └── ...
```

### 4.1 Tree interpretation

- `workspaces/<person-id>/` is the personal area for every participant. It is not role-named. Two participants can both create `notes.txt` without collision.
- `official-inputs/groups/<group-or-role-id>/` contains explicitly submitted material grouped by the role or group under which it was accepted. The author remains the person who created/submitted it; the group is its official destination, not its author.
- `official-inputs/registers/` contains review-level registers that need a shared authoritative view. A register entry may reference a participant, meeting, stakeholder, or source artifact.
- `frozen/` contains review-specific immutable snapshots. It is not the same as templates. A frozen reference snapshot records the exact template/methodology version used in this review; the reusable template library remains under `templates/`.
- `prepared/` contains audience-ready derivatives. These can be shorter and more readable than the full body of official inputs.
- Root `attachments/` is provisional. Avoid duplicating binaries: prefer one canonical package path per stored blob, with manifest references from artifacts. The final tree may eliminate this directory or assign attachments to typed artifact storage.
- The reviewer team’s broad access to the complete package, including all individual workspaces, is the default design requirement, subject to explicit restricted compartments and engagement governance. This is not an accidental consequence of directory placement. Reviewee visibility into reviewer workspaces or other contributors’ workspaces must not be inferred. Access boundaries may cut across directory boundaries.

### 4.2 Official-input group design

Do not hard-code a fixed taxonomy of roles into the package format. Roles and groups are review-specific and can be defined by the engagement. Examples may include reviewer team, business owners, architecture, operations, privacy, legal, supplier representatives, or other contributor groups. A person may be assigned to several groups/roles; a group may contain several people.

The package should preserve both:
- the participant who authored or submitted the contribution; and
- the role/group context under which the contribution was submitted or accepted.

A contribution may be referenced from more than one official view without copying its bytes. The manifest should represent membership and relationships.

## 5. Artifact manifest and identity model

The manifest is the package index and integrity map. It should describe artifacts and relationships without requiring the directory layout to encode every semantic relationship.

### 5.1 Minimum conceptual fields

| Field | Meaning | Notes |
|---|---|---|
| `package_id` | Stable review-package identity | Independent of archive filename or location |
| `package_schema_version` | Version of package/manifest schema | Separate from ASTRA methodology version |
| `astra_methodology_version` | Manual/version governing this review | Record exact version and reference snapshot |
| `artifact_id` | Stable logical artifact identity | Same across revisions of that artifact |
| `version_id` | Immutable revision identity | New for each distinct revision |
| `path` | Relative package path | Must remain inside package root; validate traversal and collisions |
| `filename` | Original/display filename | Not an identity key |
| `media_type` | Content type | Preserve unknown types rather than reject them |
| `content_hash` | Integrity digest and algorithm | Hash exact stored bytes; algorithm must be explicit |
| `created_by` / `submitted_by` | Person identity | Distinguish creator from submitter when different |
| `role_or_group_context` | Submission capacity/destination | May be multiple, time-bound assignments |
| `artifact_class` | Workspace, official input, frozen, template, prepared, etc. | Classification changes must be explicit events |
| `status` | Draft, submitted, accepted, superseded, withdrawn, published, etc. | Final vocabulary needs lifecycle design |
| `created_at` / `recorded_at` | Relevant timestamps | Preserve source timestamps separately when known |
| `relationships` | Links to related artifacts/versions | Typed, directed edges |
| `source_reference` | External source metadata | URL/URI, locator, owner, access/availability, version evaluated |
| `provenance` | Origin and transformation history | Distinguish reported, observed, documented, inferred, synthetic, sanitized, composite |
| `access_policy_ref` | Reference to the applicable access policy/compartment | Avoid embedding policy only in path names; support per-version restrictions |
| `encryption_metadata_ref` | Reference to encryption envelope/key metadata where applicable | Never place plaintext secrets or raw key material in the manifest |
| `schema/type` | Structured record type/schema | Enables validation and future migration |

These are conceptual fields, not a finalized JSON Schema. Avoid requiring personal contact details in every artifact; use participant references and collect only what the engagement needs.

### 5.2 Identity and relationship semantics

- Two independently authored files named `notes.txt` receive distinct Artifact IDs.
- Revisions of one logical artifact retain its Artifact ID and receive new Version IDs.
- A response created from a questionnaire template is a new artifact linked to the exact template version via `derived_from`.
- A reviewer’s summary of a reviewee contribution is a new artifact linked to the source version(s); it is not an overwrite or revision of the reviewee artifact.
- Identical bytes from different authors may share a content hash but must retain distinct artifact identity and authorship.
- A duplicate relationship may be recorded without merging identity.
- A contribution submitted to more than one group or used in several deliverables should be referenced, not copied.
- A change after official submission creates a new immutable version. The official record must identify which version was considered.
- If concurrent edits represent branches of the same logical artifact, preserve both branches and require explicit merge/resolution. Whether a dedicated branch/instance ID is needed remains open.

Candidate relationship vocabulary for evaluation: `derived_from`, `supersedes`, `duplicates`, `submitted_to`, `accepted_as`, `included_in`, `responds_to`, `supports`, `contradicts`, `references`, `withdraws`, and `merged_from`. This vocabulary is illustrative and must be normalized before schema ratification.

### 5.3 Manifest integrity and edits

The manifest must make package validation possible. At minimum, validation should detect missing files, unexpected files if the manifest is authoritative, changed content hashes, duplicate paths, path traversal, broken artifact/version references, unsupported schema versions, and invalid relationship targets.

A user who edits extracted package content must be able to regenerate or update the manifest using documented tools. Do not make ordinary inspection or text editing dependent on a proprietary application. Decide later whether the manifest itself is signed, whether signatures are optional, and how to handle intentionally untracked scratch files.

## 6. Contribution, submission, consolidation, and publication lifecycle

The following is a candidate workflow, not an ASTRA process amendment.

1. **Create workspace:** provision one independent workspace per person.
2. **Work locally:** participant creates and edits drafts, notes, research, and attachments offline.
3. **Select and submit:** participant explicitly submits selected artifacts/versions to one or more official role/group buckets.
4. **Validate import:** check identity, schema, hashes, paths, and referenced dependencies; preserve the source workspace package and original version.
5. **Reconcile:** additive contributions coexist. Competing versions of the same logical artifact are retained and flagged for explicit resolution.
6. **Accept/adopt:** authorized reviewer/coordinator marks the specific version accepted as an official input. Do not silently equate submission with acceptance.
7. **Analyze and consolidate:** reviewers create or update official records and link them to supporting inputs.
8. **Prepare:** produce audience-specific deliverables by selecting and summarizing official inputs. Each material assertion should be traceable to supporting official artifacts and, where applicable, source originals.
9. **Publish/freeze:** record the exact prepared versions and the official input versions used to create them. Subsequent edits create new versions or a new publication snapshot.

### 6.1 Merge behavior

| Situation | Expected behavior |
|---|---|
| Different people submit different artifacts with the same filename | Both import; no collision |
| Same artifact is revised sequentially | Same Artifact ID, new Version ID |
| Two people independently author similar notes | Distinct Artifact IDs; optional duplicate/similarity relation |
| Two people edit the same logical artifact offline | Preserve both versions/branches; require explicit reconciliation |
| Same contribution is relevant to several groups | Reference one artifact/version from multiple buckets |
| Reviewer summarizes reviewee material | New derivative artifact with source-version links |
| Prepared report omits detail for readability | Omission does not delete source; report retains traceability |
| Contributor withdraws a submitted version | Record withdrawal/supersession; retain historical version and decision trail |

## 7. Sanitized examples and reference library

Examples should be a first-class design deliverable, not an afterthought. They should teach both practitioners/reviewers and review subjects/contributors what useful participation looks like.

Maintain two distinct collections:

- **Reusable ASTRA reference library:** examples shipped with or separately distributed from the application. The package records which library/version was used; it should not automatically copy the entire library into every review.
- **Review-specific artifacts:** actual contributions and outputs created during an engagement. These belong in the review package and must not be confused with training examples.

### 7.1 Example provenance labels

- **Synthetic:** invented for teaching or testing; not derived from a real engagement.
- **Sanitized:** derived from an actual artifact with identifying/confidential details removed or transformed.
- **Composite:** combines multiple situations or sources into one teaching example.

For sanitized and composite examples, document what was transformed, generalized, omitted, or combined, and any limitations introduced. Sanitized examples do not silently replace source evidence. Preserve the source/derivation distinction and keep original evidence only where the engagement has authority and a legitimate need to retain it.

### 7.2 Two audience perspectives

Each example should support both perspectives where relevant:

- **Contributor/reviewee view:** what information is being requested, why it matters, what a useful response can look like, and how to express uncertainty or unavailable information.
- **Practitioner/reviewer view:** how to assess the contribution, record provenance, distinguish fact/report/inference/assumption, identify gaps, and convert appropriate material into ASTRA records.

Show good, incomplete, and problematic examples. Do not turn recommended practices into universal mandatory requirements unless the Manual actually establishes them.

### 7.3 Initial example set

Use one coherent fictional system across examples so the reader can follow a complete review without exposing real customer information.

1. Completed Business Context Questionnaire response.
2. Completed Technical Architecture Questionnaire response.
3. Emerging technology/change questionnaire response with only relevant optional profiles selected.
4. Adequate and inadequate architecture/data-flow diagrams with sufficiency rationale.
5. Interview notes showing attribution and conflicting stakeholder accounts.
6. Referenced Documents register with available, unavailable, and externally linked sources.
7. Observation and Assumption records showing the distinction between known and unverified information.
8. Risk Finding with defensible argument, one best-fit RCID, and traceable support.
9. Critical Action Item demonstrating missing information/decision and its distinct escalation behavior.
10. Administrative To-Do demonstrating a non-blocking item that is not inflated into a risk.
11. Follow-up Question showing uncertainty, response, and disposition.
12. Example consolidation showing two contributors, overlapping claims, and explicit reconciliation.
13. Prepared report excerpt showing concise presentation with links to supporting official inputs and frozen originals.

## 8. Offline application and portability requirements

The application is a separate design effort; this package specification should not prematurely prescribe a platform or implementation stack.

Candidate acceptance requirements:

- Install and initialize without requiring continuous connectivity.
- Complete a representative review with network access disabled.
- Create independent workspaces for several people and import them without filename collisions.
- Export and import the complete package on another supported device.
- Preserve all artifact IDs, Version IDs, authorship, assignments, group membership, relationships, hashes, and timestamps.
- Detect additive imports and conflicting revisions without silent overwrite.
- Inspect and edit supported package files using ordinary tools.
- Revalidate and repackage after external edits.
- Preserve source originals and prepared deliverables as distinct artifacts.
- Operate across phone, tablet, and computer form factors; platform-specific UX and storage limits must be tested.
- Handle interruption safely: local changes and package writes must not leave a partially committed or corrupt review.
- Support backup and recovery without a network dependency.

A local database may be used as an implementation detail, but the exported package must remain the portable interchange boundary. JSON/JSON Schema are candidates for structured records and validation; CSV may be useful for tabular interchange; XLSX/ODS may remain compatibility import/export formats. None is ratified as the sole canonical representation yet.

## 9. Unresolved decisions and discovery tasks

| ID | Question / task | Why it matters | Next evidence or test |
|---|---|---|---|
| RP-01 | Final archive format and profile? | Native support, portability, security, large files | Test ordinary ZIP/DEFLATE on target iOS, Android, Windows, macOS, and Linux workflows |
| RP-02 | Canonical structured data representation? | Long-term interoperability and validation | Model representative records and round-trip through JSON, CSV, and spreadsheet formats |
| RP-03 | Final directory tree and attachment placement? | Avoid unnecessary nesting and duplicated binaries | Map every artifact class from at least one complete review |
| RP-04 | What exactly is frozen, and at what lifecycle event? | Distinguish received original, accepted baseline, and methodology snapshot | Define receive/accept/revise/publish events and examples |
| RP-05 | Submission versus acceptance authority? | Official input must have clear status and provenance | Define coordinator/reviewer actions and group ownership |
| RP-06 | Can contributors edit or withdraw accepted submissions? | Preserve history and avoid silent changes | Define immutable version and supersession rules |
| RP-07 | Role/group taxonomy and dynamic membership? | Multiple people and roles; role changes | Define review-local roles, groups, assignments, and timestamps |
| RP-08 | Reviewer visibility and reviewee privacy? | Reviewers may access full package; not all participants should see all work | Define access policy and sensitive-note handling |
| RP-09 | Shared artifact branches and merge semantics? | Offline concurrent editing | Prototype additive merge, same-artifact divergent edit, and explicit merge |
| RP-10 | Artifact ID and Version ID generation? | Stable IDs across offline devices without collisions | Compare UUID/ULID or equivalent opaque IDs; test offline creation and import |
| RP-11 | Source references versus embedded source files? | Avoid broken links and unauthorized copying | Define source availability, access, version evaluated, and snapshot policy |
| RP-12 | Hash algorithm and optional signatures? | Integrity and tamper evidence | Select supported digest; evaluate signing and key management separately |
| RP-13 | Package schema evolution and migration? | Long-lived reviews and forward/backward compatibility | Define versioning, validation, migration, and unknown-field behavior |
| RP-14 | Reference examples packaging/versioning? | Reusable teaching material without bloating every package | Version the example library and record its version in manifest |
| RP-15 | Sanitization governance? | Prevent leakage and misleading transformations | Define synthetic/sanitized/composite labels, review, and provenance |
| RP-16 | Existing UWS migration boundary? | Preserve current records and workbook semantics | Build a loss-aware mapping and round-trip regression fixture |
| RP-17 | How should whole-package reviewer access be enforced in the application and in exported packages? | Reviewer-wide visibility is the default, with explicit restricted compartments | Define reviewer access, restricted-compartment exceptions, export controls, and what non-reviewers can see |
| RP-18 | What access-control model and compartment granularity are required? | Restrictions may apply across workspaces, official inputs, frozen sources, versions, and outputs | Model subjects, actions, targets, conditions, policy inheritance, grants/denials, and audit events |
| RP-19 | What encryption and key-management model is viable offline? | Selective confidentiality, portability, recovery, and revocation interact | Compare package/compartment/object encryption; test key provisioning, offline use, rotation, recovery, revocation limits, and metadata leakage |
| RP-20 | How are recipient-specific exports and derived outputs sanitized? | Prepared reports and attachments can leak protected source information | Define disclosure review, redaction, link/attachment handling, and traceability without exposing restricted metadata |
| RP-21 | Which provisioning profiles and assurance claims are required? | Support lone consultants through managed organizations without fragmenting package semantics | Define profile requirements, dependencies, limitations, and conformance tests |
| RP-22 | What engagement-master quorum construction and lifecycle are appropriate? | Independent custody, recovery, succession, and offline operation | Compare threshold cryptography and secret-sharing approaches; test operational recovery and custodian succession |
| RP-23 | What belongs in the communication package and how is its trust bootstrap authenticated? | Novice usability must coexist with independent verification and alternative implementations | Specify signed key manifest, GnuPG walkthrough, conformance profile, supported alternatives, and test fixtures |
| RP-24 | How are engagement kits provisioned, stored, issued, activated, and retired? | Pre-provisioning and escrow must be auditable and resistant to reuse or compromise | Define kit inventory states, custody ceremony, activation, forced credential replacement, escrow boundary, and retirement |
| RP-25 | What is the minimum secure ad hoc profile? | A lone consultant must be able to create a engagement without enterprise infrastructure | Define local generation, key separation, public-key authentication, backup/recovery, and explicit assurance limits |

## 10. Proposed execution sequence

1. **Complete source inventory:** inspect all Manual-defined artifacts, questionnaire fields, supporting tables, UWS sheets/columns/metadata, existing sample rows, and any available completed review material. Record evidence and gaps.
2. **Artifact-to-package mapping:** create a mapping table from each existing artifact/field to candidate package location, identity, author, official status, and provenance requirements.
3. **Representative fixture set:** create synthetic examples for one complete review, multiple contributors, two reviewers, same-name files, divergent revisions, frozen sources, and prepared report derivatives.
4. **Manifest/schema prototype:** define minimum manifest and record schemas; validate references, hashes, and lifecycle.
5. **Archive interoperability test:** test extract/edit/repackage/import on target operating systems and devices; evaluate path, Unicode, size, corruption, and encryption handling.
6. **Round-trip and merge tests:** test UWS import, package export/import, additive merge, conflict handling, and prepared-output traceability.
7. **Revise and ratify:** resolve open questions with evidence; only then freeze package tree, archive profile, and schema version.
8. **Security and disclosure prototype:** model access policies and compartments; test encrypted and unencrypted exchange, offline authorization, key lifecycle, metadata leakage, and recipient-specific exports.
9. **Application architecture:** derive local storage, workspace UX, submission, review, consolidation, access enforcement, and export behavior from the validated package model.

## 11. Current status

- [x] Record the distinction between individual workspaces, official role/group inputs, frozen material, templates, and prepared deliverables.
- [x] Record person/role/assignment separation and individual workspace ownership.
- [x] Record artifact identity, immutable version identity, author attribution, hashes, and derivation relationships.
- [x] Inventory the Manual v1.3.0 work products and questionnaire families at a first-pass level.
- [x] Carry forward known UWS mechanics and unresolved semantic mismatches from the existing reconciliation note.
- [ ] Inspect all UWS sheet/column content and representative sample records directly for package mapping.
- [ ] Locate or create a complete synthetic review fixture.
- [ ] Validate the provisional tree against every artifact class and multiple participant scenarios.
- [ ] Prototype and validate manifest/schema.
- [ ] Test archive interoperability and offline workflows.
- [ ] Define compartment/access policy semantics, including reviewer-wide access and explicit exceptions.
- [ ] Evaluate encryption granularity, key lifecycle, offline authorization, metadata leakage, and recipient-specific export controls.
- [ ] Define ad hoc, prepared, pre-provisioned, and managed provisioning profiles and their assurance boundaries.
- [ ] Specify engagement-master quorum options, communication-package contents/conformance, and engagement-kit/escrow lifecycle.
- [ ] Decide unresolved lifecycle, security, and merge semantics.
- [ ] Prepare the reference-example collection.

**Current conclusion:** the architecture direction is coherent enough to guide discovery and prototype work, but not yet precise enough to publish as a stable package specification. The next highest-value activity is the complete artifact inventory and source-to-destination mapping, followed by a synthetic multi-participant fixture.