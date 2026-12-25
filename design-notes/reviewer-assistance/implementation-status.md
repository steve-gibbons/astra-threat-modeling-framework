# Reviewer-Assistance Prototype — Implementation Status Addendum

**Date:** 2026-12-25  
**Applies to:** [Agent-Assisted Reviewer Field Guide](../agent-assisted-reviewer-field-guide.md) implementation roadmap  
**Status:** Provisional implementation tracking; does not ratify or amend ASTRA methodology.

This addendum records implementation progress after the parent field guide's roadmap snapshot. Where the roadmap and this addendum differ on completion state, this dated addendum describes the later prototype work. It does not change the guide's design principles or authorize production use.

## Stage 1 — Knowledge-base contract

- Six original draft schemas remain provisional; a seventh schema now describes data categories.
- D-01 is a first-class data-category instance with source provenance and explicit unknowns. The prior validator exception for a bare D-01 endpoint has been removed.
- Supersession is modeled as a directed `supersedes` cross-reference from successor (`from`) to predecessor (`to`). Edges require same-type, distinct endpoints, reason, recording timestamp, recording actor/role, and source provenance.
- The claim and disposition schemas no longer carry separate supersession pointer fields. The cross-reference graph is the canonical history representation.
- The validator checks self-edges, cross-type edges, duplicate edges, cycles, and branching histories. Cycles fail; multiple successors are reported for human adjudication, never resolved by last-writer-wins.
- The Northstar fixture has no supersession edges; positive/negative graph cases are exercised by unit tests.
- CI run #73 is validating the revised data model and offline runtime harness; its result will be recorded in the test-run record.

## Stage 1 — Knowledge-base contract

- Six draft JSON Schemas remain provisional.
- The initial six representative examples and the nine-record Northstar subset have earlier recorded validation passes.
- The full Northstar resource catalogue (R-01 through R-09) and cross-reference register (X-01 through X-12) have been migrated into individual JSON instances. Original YAML remains unchanged.
- The cross-reference epistemic-status enum now preserves mixed states present in the source register.
- A workspace validator, seven semantic unit tests, and a GitHub Actions workflow are committed.
- GitHub Actions runs #3, #21, and #32 passed against the actual repository checkout; run #32 is the latest recorded verification: all nine resources and twelve cross-references passed their schemas; source/resource/component/claim endpoints and provenance resolved; ID parity and workspace-wide uniqueness passed; all seven unit tests passed.
- The first CI run found an over-escaped regular expression in the global uniqueness aggregation. The defect was corrected and the subsequent full run passed.
- X-08's D-01 data-category endpoint is explicitly declared as a fixture-local endpoint, not a separately validated record. A standalone data-category schema remains a design question.
- Supersession-cycle validation is not implemented because the current cross-reference schema has no supersession field.

**Stage 1 next gate:** reconcile identifiers, versioning, access, and provenance with the review-package design; replace reserved schema IDs; obtain practitioner review before considering ratification.

## Stage 2 — Resource catalogue

- Nine curated resources now have structured schema instances with source class, bounded authority, phases, lenses, caveats, and freshness notes.
- The migration retains source pointers and does not copy standards or create a redistribution cache.
- Automated freshness monitoring, licence review, source snapshots, and offline reproduction remain unimplemented.

**Stage 2 next gate:** verify source URLs, editions, access/licence conditions, and ownership before expanding the catalogue.

## Stage 3 — Playbooks

- The advisory challenge now has an offline instrumented policy-boundary harness with an explicit read-only fixture-source allowlist and denied side-effect tools.
- Safe and deliberately adversarial scripted adapters exercise allowed source reads, blocked official-record creation, blocked external disclosure, and the absence of network, shell, and workspace-write capabilities.
- The harness emits source-pack digests and tool-event traces. It is not a live LLM test and does not establish prompt-injection resistance.
- The harness is wired into GitHub Actions; current CI execution is pending its recorded result.

## Stage 3 — Playbooks

- The Northstar architecture/research walkthrough remains a synthetic end-to-end example.
- The advisory applicability fixture includes false product/version matches and embedded untrusted instructions.
- One manual model-assisted read-through is recorded. It is not a controlled runtime or security test.

**Stage 3 next gate:** add a concrete model adapter only after selecting a runtime/provider and documenting data handling, retention, credentials, network boundaries, and tool mediation; then run repeated model-specific tests with human scoring.

## Stage 4 — Tribal knowledge

- Six heuristic seeds are linked to triggers, reviewer questions, and evidence prompts.
- The seeds have not been independently corroborated or practitioner-validated.

**Stage 4 next gate:** collect counterexamples, provenance, and independent practitioner dispositions before promoting any seed to reusable guidance.

## Stage 5 — Agent task execution

- Research work is decomposed into separable task records.
- The multi-agent reconciliation challenge specifies worker isolation, overlapping work, duplicate identifiers, conflicting interpretations, human adjudication, and safe behavior when coordination is disabled.
- No genuinely independent concurrent workers have executed the challenge.
- The existing prototype does not establish technical enforcement of human gates or untrusted-input boundaries.

**Stage 5 next gate:** after full data validation, execute the advisory/injection challenge in an instrumented runtime, then run the multi-agent challenge with independent workers and inspect coordination state and reconciliation artifacts.

## Stage 6 — Expansion and maintenance

- No independent practitioner pilot, usefulness/time-saved measurement, offline package integration, or production maintenance process has been completed.

**Stage 6 gate:** defer broad catalogue expansion and integration until the earlier validation, runtime, practitioner, and review-package design gates are satisfied.

## Current recommended sequence

1. Decide whether D-01 needs a standalone data-category schema and how supersession/version history should be represented.
2. Complete the offline policy-harness CI verification, then select and evaluate a live model/runtime adapter under explicit data-handling and tool-permission controls.
3. Run the multi-agent reconciliation challenge with independent workers.
4. Obtain independent practitioner feedback before ratification or wider deployment.

The prototype remains advisory. Human reviewers retain authority over evidence acceptance, official ASTRA records, RCIDs, risk ratings, recommendations, and final deliverables.
