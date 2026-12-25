# Draft Schema and Northstar Migration Validation Report

**Contract version:** 0.1.0  
**Report date:** 2026-12-25  
**Status:** Full Northstar resource and cross-reference migration passed schema and semantic validation in GitHub Actions run #3. The contract remains provisional and is not ratified.

## 1. Earlier structural validation

The initial six schema definitions passed JSON Schema Draft 2020-12 meta-schema validation. Six representative instances passed validation using Python jsonschema 4.26.0. A nine-record Northstar subset also passed its corresponding schemas, with nine source/resource/component reference checks resolving.

The later cross-reference epistemic-status enum extension was checked by the current workspace validator. The validator re-checks the resource and cross-reference schema definitions and all migrated instances; the other four schema definitions are unchanged from the earlier successful meta-schema check.

## 2. Complete Northstar migration committed

The complete contents of the two named YAML registers have been represented as individual JSON instances:

- Resources: R-01 through R-09 (9 records).
- Cross-references: X-01 through X-12 (12 records).

The original YAML artifacts remain unchanged. The [migration index](examples/northstar-complete/README.md) documents mapping decisions, provenance normalization, and known exceptions.

## 3. Full migration validation executed

The repository now contains:

- `validate_northstar_workspace.py`: validates each migrated instance against its Draft 2020-12 schema, compares migrated ID sets with the original YAML, checks duplicates, resolves typed endpoints, and checks source provenance.
- `tests/test_validate_northstar_workspace.py`: unit tests for valid references, dangling endpoints, missing provenance, unknown source IDs, provenance visibility, duplicate IDs, and cross-type identifier collisions.
- `requirements.txt`: PyYAML and jsonschema dependencies.
- `tests/test-run-record.md`: records the isolated unit-test execution.

Seven semantic helper unit tests passed in an isolated local harness built from a mirror of the committed helper logic and test cases; the harness copy passed Python bytecode compilation. The suite includes a workspace-wide identifier-collision case. The checked-in validator itself has not yet been executed against the repository fixture tree. The full `main()` path has not yet been run against the committed repository fixture tree, and the 21 migrated instances have not yet undergone the complete schema-validation run. See the [unit-test run record](tests/test-run-record.md).

## 4. Explicit semantic boundary

- X-08 references data-category endpoint D-01. It is declared in the validator as a fixture-local endpoint because the current fixture has no standalone data-category record or schema. This is an explicit exception, not proof of a separate data-category artifact.
- The schema supports typed data-category endpoints but has no data-category record schema.
- The cross-reference schema has no supersession property. Supersession-cycle validation is therefore not implemented or claimed for this dataset.
- Source, resource, component, claim, and endpoint identifiers remain fixture-local.
- Schema and reference validation cannot establish resource authenticity, currentness, applicability, factual correctness, or production control effectiveness.

## 5. What is established and what is not

**Established by earlier recorded execution**
- Six initial schema documents passed Draft 2020-12 meta-schema validation.
- Six initial representative instances passed their corresponding schemas.
- The original nine-record Northstar subset passed its schemas and nine recorded reference checks.

**Executed successfully in GitHub Actions run #3**
- Nine additional/full-set resource records and twelve full-set relationship records.
- Updated cross-reference enum values preserving mixed epistemic states.
- Full migration validator and seven semantic unit tests (passed in GitHub Actions run #3).

**Still not established**
- Validation of the nine resources, twelve cross-references, and seven semantic unit tests in GitHub Actions run #3.
- A standalone data-category schema and complete typed-object inventory.
- Supersession/version-history validation.
- Automated freshness checks, source snapshots/hashes, offline reproduction, or production enforcement.
- Schema suitability for ratification or long-term compatibility.

## 6. Required next steps

1. Retain the GitHub Actions validator and unit tests as the regression gate; rerun them after any schema or fixture changes.
2. Re-run Draft 2020-12 meta-schema validation and all existing plus migrated instances after the enum change.
3. Decide whether data categories need their own schema and how the fixture's D-01 is represented.
4. Decide how supersession/version history is modeled before implementing cycle checks.
5. Replace the reserved `example.invalid` schema identifiers with the repository's chosen stable namespace before publication or integration.
6. Review the contract with practitioners before assigning any ratified version.
