# Work brief — ASTRA PQC practitioner guidance

**Date:** 2026-12-30  
**Status:** research proposal; optional guidance only  
**Coordination:** [RACP work brief](https://github.com/steve-gibbons/racp/tree/work/pqc-transition-coordination-2026-12-30/work/2026-12-30-pqc-migration)  
**Base:** `main` at `08fe9d7a6b2310e8f66dd7e57e5d04652907eeca`

## Objective

Extend the existing optional PQC content in `design-notes/emerging-technology-architecture-profiles.md` to reflect the December 30, 2026 USG follow-up statement and final NIST IR 8547, providing actionable, risk-based architecture and GRC questions without changing ASTRA's core methodology or Practitioner Manual 1.3.0.

## Home Check findings

- `AGENTS.md` requires the current manual and relevant templates to be read before methodology changes; research notes remain optional and do not become ratified methodology by inclusion.
- The current practitioner manual is Version 1.3.0. ASTRA remains collaborative, improvement-focused, and explicitly not an audit.
- Section 3.4 of the emerging-technology profile already addresses quantum/PQC, cryptographic inventory, long-term confidentiality, crypto-agility, OT/embedded constraints, and NIST IR 8547.
- The profile is a research proposal, not adopted methodology. This work should extend that section in place, not create a parallel profile or modify the manual.
- Three existing main-branch PRs (#10–#12) concern calibration and review-package work; they are outside this scope and must remain untouched.

## Scope

1. Add the December 30 USG prioritized algorithm families: DSA; deprecated IKE DH groups 22/23/24; pairing-based ECC; and prime-field ECC other than P-384/P-521, including P-256 and Ed25519.
2. Distinguish immediate mitigations for DSA, deprecated DH groups, and pairing-based cryptography from accelerated ECC transition.
3. Explain that P-384/P-521 are interim classical choices, not PQC.
4. Map cryptographic assets: key establishment, digital signatures, certificates/PKI, TLS/VPN, identity and trust infrastructure, code signing, firmware, archives, backups, embedded/OT devices, libraries, hardware modules, suppliers, and managed services.
5. Provide prioritization lenses: confidentiality lifetime, asset value/criticality, trust-root and authentication role, exposure, algorithm brittleness, time-to-transition, and safety/availability constraints.
6. Distinguish NIST PQC signature standards (ML-DSA, SLH-DSA) from ML-KEM key establishment. Avoid one-size-fits-all algorithm selection.
7. Provide a practical discovery-to-migration sequence, evidence questions, exception handling, compensating controls, crypto-agility, interoperability testing, and supplier engagement.
8. Cite official NSA/NIST sources and mark the dated guidance snapshot.

## Out of scope

- Changes to ASTRA's core Align/Study/Target/Review/Analyze process, RCIDs, risk matrix, spreadsheet, or Practitioner Manual 1.3.0.
- Making PQC a mandatory ASTRA control, checklist, audit, certification, or assurance claim.
- Treating all cryptography as equally vulnerable or stating that PQC standards contain backdoors.
- Prescribing a universal migration deadline for all organizations.

## Completion criteria

- Existing section 3.4 is updated in place and remains optional research guidance.
- Algorithm categories and mitigations accurately reflect the joint statement.
- Cryptographic inventory and prioritization questions are practical for architecture interviews.
- Sources, assumptions, and publication date are explicit.
- Links and internal terminology are checked; no manual or template changes are made.
