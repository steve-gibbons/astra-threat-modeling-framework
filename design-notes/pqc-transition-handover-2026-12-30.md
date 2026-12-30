# Handover — ASTRA PQC practitioner guidance

**Date:** 2026-12-30  
**Branch:** `research/pqc-practitioner-guidance-2026-12-30`  
**Base:** `main` at `08fe9d7a6b2310e8f66dd7e57e5d04652907eeca`  
**Current branch head:** `2f6010188f922fd3a2cf891dbb53cad1a3dbd761`  
**Work brief:** [pqc-transition-work-brief-2026-12-30.md](pqc-transition-work-brief-2026-12-30.md)  
**Coordination:** [RACP work package](https://github.com/steve-gibbons/racp/tree/work/pqc-transition-coordination-2026-12-30/work/2026-12-30-pqc-migration)

## Completed

- Performed Home Check: read ASTRA `AGENTS.md`, README, Practitioner Manual 1.3.0 opening/process context, CONTRIBUTING, and the existing emerging-technology profile.
- Confirmed section 3.4 already established an optional PQC architecture profile. Kept the work in that section rather than creating a competing profile.
- Updated `design-notes/emerging-technology-architecture-profiles.md` with the 2026-12-30 USG algorithm priorities, immediate mitigation distinction, P-384/P-521 interim classical caveat, FIPS 203/204/205 role separation, inventory prompts, prioritization, practical migration sequence, and official sources.
- Added `design-notes/pqc-transition-work-brief-2026-12-30.md`.

## Current state and constraints

- This remains optional research guidance, not adopted methodology.
- No Practitioner Manual, RCID, risk matrix, spreadsheet, template, or core ASTRA process was changed.
- No universal private-sector deadline or algorithm choice is prescribed.
- No tests or automated link checker were run. The official source URLs were checked against the published NSA and NIST pages during research.

## Next steps

1. Review the inserted section for editorial consistency with the rest of the profile.
2. Check internal links and source URLs in a local checkout.
3. Consider a follow-up practitioner worksheet only if the author wants a separate implementation aid; do not expand the core questionnaire.
4. Open a draft PR for review; do not merge or describe the research proposal as adopted.

## Limitations

This was a documentation-only update via the GitHub contents interface. No local ASTRA validation, spreadsheet inspection, or full manual regression was performed. The base branch may advance; re-check main before any future merge.
