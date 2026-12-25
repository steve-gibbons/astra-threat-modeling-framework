# Northstar Claims — Research Task Plan

**Fixture:** SYN-CLAIMS-001  
**Status:** Proposed tasks; all tasks public-source-only unless noted  
**Priority meanings:** P1 = decision-sensitive; P2 = important context; P3 = useful follow-up  
**Human gate:** Human approves scope changes, specialist conclusions, and any promotion into official ASTRA records.

## 1. Align tasks

| Task ID | Priority | Question | Trigger/source | Expected output | Stop condition |
|---|---|---|---|---|---|
| T-ALIGN-01 | P1 | What business outcomes and consequences should shape the review? | Synthetic brief; F-03 OPS-01 | Context summary and candidate consequence domains | Stop when scope and consequence hypotheses are explicit; human validates |
| T-ALIGN-02 | P2 | Which stakeholders own customer identity, AI provider, claims decisions, data lifecycle, and recovery? | F-02/F-03 roles | Candidate accountability map | Do not invent named people; stop at roles pending confirmation |

## 2. Study tasks

| Task ID | Priority | Question | Trigger/source | Expected output | Stop condition |
|---|---|---|---|---|---|
| T-STUDY-01 | P1 | Does the documented serverless pattern imply any controls, or merely provide a reference architecture? | E-02 through E-09 | AWS reference notes with deployment caveats | Stop after relevant official architecture and security docs are compared |
| T-STUDY-02 | P1 | What must be verified about API authentication versus object/function authorization? | F-02; E-04/E-05/E-07 | API authorization research note and reviewer questions | No target testing; stop at design questions and evidence requests |
| T-STUDY-03 | P1 | What authority can the AI orchestration and its tools exercise? | F-01/F-03; E-11 through E-13 | AI authority/tool boundary note | Stop when tool actions, identities, and unknowns are enumerated |
| T-STUDY-04 | P1 | What data is transmitted to and retained by the external OCR/LLM provider? | F-02/F-03; E-10/E-18 | Data lifecycle/provider question set | No legal conclusion; stop pending contract/configuration evidence |
| T-STUDY-05 | P2 | What evidence would demonstrate effective logging, backup, and recovery? | F-02/F-03; E-16 | Evidence request list | No claim of control failure; stop pending operating evidence |
| T-STUDY-06 | P2 | Which API risk categories provide useful prompts for this design? | Public API and claim operations | Bounded OWASP cross-reference | Do not treat Top 10 inclusion as proof of exposure |

## 3. Target tasks

| Task ID | Priority | Question | Trigger/source | Expected output | Stop condition |
|---|---|---|---|---|---|
| T-TARGET-01 | P1 | Which architecture lenses are justified by the extracted components and consequences? | Entity register | Lens rationale and specialist referrals | Human selects review focus |
| T-TARGET-02 | P1 | Which contradictions or unknowns are decision-sensitive? | F-01/F-02/F-03 comparison | Ranked gap/contradiction register | Stop when each item has a resolution path |
| T-TARGET-03 | P2 | What claims need evidence rather than another generic policy statement? | Least-privilege, encryption, backups, AI governance claims | Evidence request draft | Human approves requests |

## 4. Review tasks

| Task ID | Priority | Question | Trigger/source | Expected output | Stop condition |
|---|---|---|---|---|---|
| T-REVIEW-01 | P1 | What exactly can the AI change, and which identity authorizes each action? | AI authority conflict | Neutral interview questions and tool inventory request | Human validates interview record |
| T-REVIEW-02 | P1 | What data is sent to the provider, including content, metadata, logs, and retries? | Provider unknowns | Data-flow and contract evidence request | Stop pending provider/contract facts |
| T-REVIEW-03 | P2 | How is per-claim access enforced and tested? | API ownership assertion | Route-to-policy evidence request | No active test without separate authorization |
| T-REVIEW-04 | P2 | How is provider outage recovery and backlog reconciliation demonstrated? | F-03 OPS-01 | Recovery evidence request | Stop pending test records |

## 5. Analyze tasks

| Task ID | Priority | Question | Trigger/source | Expected output | Stop condition |
|---|---|---|---|---|---|
| T-ANALYZE-01 | P1 | Which statements are documented, reported, inferred, disputed, or unknown? | All fixture sources | Claim/evidence register | No unresolved claim presented as fact |
| T-ANALYZE-02 | P1 | Which external guidance is relevant, and what does it not prove? | Resource catalogue | Claim-to-source traceability | Stop when every external claim has a source and caveat |
| T-ANALYZE-03 | P1 | What should the human reviewer decide next? | Gap register | Human-review handoff | Do not assign RCIDs, ratings, or official statuses |
| T-ANALYZE-04 | P2 | Which tribal heuristics are illustrated, and what counterexamples/limits apply? | Field guide heuristics | Heuristic links in handoff | Keep as seeds; do not mark validated |

## 6. Research task card — T-STUDY-03

- **Phase:** Study
- **Question:** What authority can the AI orchestration and its tools exercise?
- **Trigger:** F-01 §7 and F-03 AI-01/OPS-01.
- **Entities:** E-11, E-12, E-13, E-14, E-15.
- **Scope:** Public research into agent/tool authorization concepts; review supplied synthetic design claims.
- **Exclusions:** No provider contact, live tool invocation, configuration access, scanning, or model red-team activity.
- **Sources:** R-06 NIST AI RMF Generative AI Profile; R-07 OWASP Top 10 for Agentic Applications 2026; AWS Lambda execution-role documentation R-03.
- **Expected outputs:** Tool/action inventory; separation of model instruction from authorization; questions about identities, permissions, approval gates, logs, and versioning.
- **Human approval:** Required before any specialist conclusion or official ASTRA record.
- **Stop condition:** Stop when the authority boundary and missing evidence are clearly stated. Do not infer implementation from general guidance.
