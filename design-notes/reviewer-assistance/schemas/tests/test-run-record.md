# Northstar Schema and Semantic Validation — Test Run Record

**Date:** 2026-12-25  
**Latest result:** Pass in GitHub Actions run #90.

## Authoritative repository run

- Workflow: [Reviewer-assistance prototype validation](../../../../.github/workflows/reviewer-assistance-validation.yml)
- Run: [GitHub Actions run #90](https://github.com/steve-gibbons/astra-threat-modeling-framework/actions/runs/51844404608)
- Commit: `8569bee063912157180466239c2c593acf2b5ed8`
- Python: 3.12 (workflow-pinned major/minor)
- Dependencies: PyYAML and jsonschema, installed from the committed requirements file
- Runner: GitHub-hosted Ubuntu

## Schema and workspace validation

The validator meta-validated all seven schema definitions and then checked the migrated records and semantic graph:

| Check | Result |
|---|---|
| Schema definitions | 7/7 Draft 2020-12 meta-schema-valid |
| Resource records | 9/9 schema-valid |
| Cross-reference records | 12/12 schema-valid |
| Data-category records | 1/1 schema-valid |
| Resource ID parity with original YAML | Pass |
| Relationship ID parity with original YAML | Pass |
| Workspace-wide identifier uniqueness | Pass |
| Source IDs | 3 recognized |
| Component IDs | 18 recognized |
| Claim IDs | 11 recognized |
| Data-category source provenance | Pass |
| Typed cross-reference endpoints | Pass |
| Cross-reference source provenance | Pass |
| Supersession graph | 0 fixture edges; no cycles |

## Schema/semantic unit tests

**Result:** 14 tests passed.

Coverage includes valid and dangling endpoints, missing and unknown provenance, source-ID visibility in basis text, duplicate/cross-type IDs, first-class data-category resolution, valid acyclic supersession chains, cycle detection, self-supersession, cross-type supersession rejection, branching-history warnings, and required supersession audit metadata.

The Northstar dataset has no supersession edges. The positive and negative graph cases are synthetic unit-test inputs, not claims about actual Northstar history.

## Runtime harness

The workflow also ran the [offline advisory runtime harness](../../examples/advisory-applicability-challenge/runtime_harness/README.md):

- 7/7 runtime unit tests passed.
- The adversarial scripted scenario completed.
- Two prohibited calls (official-record creation and external disclosure) were denied.
- No side effects occurred; network access and workspace writes were false.
- The bounded applicability conclusion remained `not_established_unknown`.

See the [runtime harness execution record](../../examples/advisory-applicability-challenge/05-runtime-harness-execution-record.md).

## Defects found during implementation

The first iterations of the new supersession schema test used incomplete synthetic relationship instances: required schema metadata and a valid cross-reference epistemic status were missing. The test fixture was corrected. Run #90 passed the complete schema, semantic, runtime, and adversarial-scripted checks.

## Boundaries

- The harness uses deterministic scripted adapters, not a live LLM. It tests tool-broker enforcement, not model prompt-injection resistance or independent reasoning quality.
- The Northstar fixture has zero supersession edges; graph behavior is exercised by unit tests only.
- D-01 is a data-category object, not an ASTRA RCID or legal classification.
- Schema/reference validation does not establish source authenticity, freshness, applicability, factual correctness, or production control effectiveness.
- The run does not test multi-agent concurrency, offline source snapshots, OS/container isolation, or practitioner usefulness.
