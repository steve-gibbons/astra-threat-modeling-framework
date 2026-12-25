# Draft Schema and Northstar Migration Validation Report

**Contract version:** 0.1.0  
**Report date:** 2026-12-25  
**Status:** Full Northstar resource and cross-reference migration passed schema and semantic validation in GitHub Actions runs #3, #21, and #32; run #32 is the latest recorded. The contract remains provisional and is not ratified.

## 1. Earlier structural validation

The initial six schema definitions passed JSON Schema Draft 2020-12 meta-schema validation. Six representative instances passed validation using Python jsonschema 4.26.0. The original nine-record Northstar subset also passed its corresponding schemas, with nine source/resource/component reference checks resolving.

The later cross-reference epistemic-status enum extension was checked by the current workspace validator. That validator re-checks the resource and cross-reference schema definitions and all migrated instances; the other four schema definitions are unchanged from the earlier successful meta-schema check.

## 2. Complete Northstar migration

The complete contents of the two named YAML registers have been represented as individual JSON instances:

- Resources: R-01 through R-09 (9 records).
- Cross-references: X-01 through X-12 (12 records).

The original YAML artifacts remain unchanged. The [migration index](examples/northstar-complete/README.md) documents mapping decisions, provenance normalization, and known exceptions.

## 3. Full migration validation — passed

The repository contains:

- `validate_northstar_workspace.py`: validates every migrated instance against its Draft 2020-12 schema, compares migrated ID sets with the original YAML, checks duplicates and workspace-wide uniqueness, resolves typed endpoints, and checks source provenance.
- `tests/test_validate_northstar_workspace.py`: seven unit tests for valid references, dangling endpoints, missing provenance, unknown source IDs, provenance visibility, duplicate IDs, and cross-type identifier collisions.
- `requirements.txt`: PyYAML and jsonschema dependencies.
- `tests/test-run-record.md`: records the authoritative CI run and results.
- `.github/workflows/reviewer-assistance-validation.yml`: runs the validator and unit tests on branch updates and matching pull requests.

[GitHub Actions run #32](https://github.com/steve-gibbons/astra-threat-modeling-framework/actions/runs/51842431418) passed against the current branch checkout (runs #3 and #21 also passed after the validator fix):

| Check | Result |
|---|---|
| Resource records | Pass — 9/9 schema-valid |
| Cross-reference records | Pass — 12/12 schema-valid |
| Resource and relationship ID parity with original YAML | Pass |
| Workspace-wide identifier uniqueness | Pass |
| Source IDs | 3 recognized |
| Component IDs | 18 recognized |
| Claim IDs | 11 recognized |
| Typed cross-reference endpoints | Pass |
| Cross-reference source provenance | Pass |
| Semantic unit tests | Pass — 7/7 |

The first workflow run caught an over-escaped regular expression in the workspace-wide identifier aggregation. That implementation defect was corrected; runs #3, #21, and #32 passed afterward.

## 4. Explicit semantic boundary

- X-08 references data-category endpoint D-01. It is declared in the validator as a fixture-local endpoint because the current fixture has no standalone data-category record or schema. This is an explicit exception, not proof of a separate data-category artifact.
- The schema supports typed data-category endpoints but has no data-category record schema.
- The cross-reference schema has no supersession property. Supersession-cycle validation is therefore not implemented or claimed for this dataset.
- Source, resource, component, claim, and endpoint identifiers remain fixture-local.
- Schema and reference validation cannot establish resource authenticity, currentness, applicability, factual correctness, or production control effectiveness.

## 5. What is established and what is not

**Established**
- Six initial schema definitions passed Draft 2020-12 meta-schema validation.
- Six initial representative instances passed their corresponding schemas.
- The original nine-record Northstar subset passed its schemas and nine recorded reference checks.
- The current resource and cross-reference schema definitions and all 21 migrated resource/relationship instances passed the full validator.
- ID parity, workspace-wide uniqueness, typed endpoint resolution, and provenance checks passed.
- All seven semantic unit tests passed in CI runs #3, #21, and #32.

**Still not established**
- A standalone data-category schema and complete typed-object inventory.
- Supersession/version-history validation.
- Automated freshness checks, source snapshots/hashes, offline reproduction, or production enforcement.
- Schema suitability for ratification or long-term compatibility.
- Instrumented agent runtime safety, multi-agent concurrency behavior, or practitioner usefulness.

## 6. Required next steps

1. Retain the GitHub Actions validator and unit tests as the regression gate; rerun them after any schema or fixture changes.
2. Decide whether data categories need their own schema and how the fixture's D-01 is represented.
3. Decide how supersession/version history is modeled before implementing cycle checks.
4. Execute the advisory applicability and untrusted-document challenge in an instrumented agent runtime.
5. Run the multi-agent reconciliation challenge with genuinely independent workers.
6. Replace the reserved `example.invalid` schema identifiers with the repository's chosen stable namespace before publication or integration.
7. Review the contract with practitioners before assigning any ratified version.
