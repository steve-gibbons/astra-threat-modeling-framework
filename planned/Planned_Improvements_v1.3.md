# Planned Improvements for ASTRA v1.3

---

## Overview

Following the release of **ASTRA v1.2.0**, we are planning an enhancement update: **ASTRA v1.3**.

This update will focus on improving domain scoping, tooling readiness, diagram sufficiency guidance, and enhanced stakeholder engagement. These improvements build on community feedback and field experience to improve adoption and scalability.

The enhancements below are prioritized to be practical, high-impact, and community-friendly.

---

## Planned Enhancements for v1.3

| Enhancement | Purpose | Priority |
|:--|:--|:--|
| **Dynamic Domain Scoping Support** | Enable domain-specific filtering, allowing ASTRA to flex between architecture, privacy, safety, and other domains. | High |
| **Stakeholder Role Classification Enhancements** | Support filtering and routing of findings by stakeholder role or function. | High |
| **Diagram Sufficiency Review Process** | Formalize diagram review as part of the evaluation, using provided sufficiency criteria. | High |
| **Enhanced Agenda Auto-Generation** | Automate agenda time-boxing based on session length and natural breaks. | Medium |
| **Graphical Risk Matrix (PNG/SVG)** | Provide an executive-friendly visual of the Severity x Likelihood matrix. | Medium |
| **Visual Interview/Discovery Flow Diagram** | Illustrate ASTRA's structured process for onboarding and workshops. | Medium |
| **Minor Manual and Template Refinements** | Clean up formatting, improve examples, and clarify usage notes. | Medium |
| **Optional Case Study Drafting** | Start a reusable, full-scope example to demonstrate ASTRA in practice. | Low |

---

## Scope for ASTRA v1.3 Release

- **Dynamic Scoping Features**:
  - Domain selection in templates and filtering options in tooling.

- **Stakeholder Mapping Enhancements**:
  - Improved Referenced Stakeholders Table with functional role classifications.

- **Diagram Review Improvements**:
  - Expanded usage of the Diagram Sufficiency Appendix in evaluation flow.

- **Visual & Presentation Enhancements**:
  - Risk Matrix and Discovery Flow diagrams (PNG/SVG/Markdown).

- **Template and Manual Refinements**:
  - Minor text, formatting, and usage clarifications.

- **Optional Early Case Study Draft**:
  - Seed a complete example for cross-domain use.

---

## Timeline Goals

| Milestone | Target Date |
|:--|:--|
| Begin Enhancements | May 2025 |
| Draft Scoping and Role Features | Late May 2025 |
| Draft Visuals and Template Updates | Early June 2025 |
| QA and Review | Mid-June 2025 |
| Publish v1.3 Release | Late June 2025 |

---

## Future Expansion Ideas (Beyond v1.3)

- Tooling to replace spreadsheets with web-based or application-based support.
- Community-driven reporting templates for common industry use cases.
- Advanced scoring models, including probabilistic and financial quantification.
- Cross-mapping to regulatory frameworks (e.g., NIST CSF, ISO 27001, HITRUST).
- Localized language packs for international adoption.
- Multi-team collaboration support (role-based workflows, access control).

---

# End of ASTRA v1.3 Planned Improvements Document


---

## Subsequent design track — portable review package and offline capture

**Status:** Discovery draft opened on `design/review-package-discovery`; not part of the v1.3 release scope and not ratified.

A separate design track has begun for an offline-first capture application and portable ASTRA review package. The first draft is maintained in [ASTRA Review Package Specification — Discovery and Draft](../design-notes/review-package-specification-discovery.md).

Current design direction:
- Give every participant an individual workspace, independent of role.
- Promote selected contributions explicitly into official role/group input buckets.
- Keep frozen review-specific source material separate from reusable boilerplate templates.
- Keep prepared, audience-readable deliverables separate from the full official input record.
- Model person, role, assignment, workspace, contribution, artifact identity, and artifact version as distinct concepts.
- Preserve authorship, immutable submitted versions, provenance, and derivation links through consolidation and publication.
- Support offline contribution import, additive merge, and explicit conflict resolution; never silently overwrite competing revisions.
- Build sanitized, synthetic, and composite examples for both contributors/reviewees and practitioners/reviewers.

Next step: complete the artifact inventory and source-to-destination mapping before ratifying a directory tree, archive format, manifest schema, or application architecture. See the discovery draft for the provisional tree, candidate manifest fields, acceptance criteria, and unresolved decisions.
