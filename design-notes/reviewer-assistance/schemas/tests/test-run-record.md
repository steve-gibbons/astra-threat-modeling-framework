# Northstar Semantic Validator — Test Run Record

**Date:** 2026-12-25  
**Status:** Full migration validation passed in GitHub Actions runs #3, #21, and #32; run #32 is the latest verification recorded here.

## Authoritative repository run

- Workflow: [Reviewer-assistance prototype validation](../../../../.github/workflows/reviewer-assistance-validation.yml)
- Latest run: [GitHub Actions run #32](https://github.com/steve-gibbons/astra-threat-modeling-framework/actions/runs/51842431418)
- Latest commit: `15680130e5b07465b13061e6cf55a3343139d71f`
- Earlier passing runs after the validator fix: [run #3](https://github.com/steve-gibbons/astra-threat-modeling-framework/actions/runs/51842115862) and [run #21](https://github.com/steve-gibbons/astra-threat-modeling-framework/actions/runs/51842332437)
- Python: 3.12.16
- PyYAML: 6.0.5
- jsonschema: 4.26.0
- Runner: GitHub-hosted Ubuntu 26.04

## Full workspace validation

The workflow installed the declared dependencies and ran the validator against the actual checked-out branch.

| Check | Result |
|---|---|
| Resource records | Pass — 9/9 schema-valid |
| Cross-reference records | Pass — 12/12 schema-valid |
| Resource ID parity with original YAML | Pass |
| Relationship ID parity with original YAML | Pass |
| Resource and relationship duplicate-ID checks | Pass |
| Workspace-wide identifier uniqueness | Pass |
| Source IDs | 3 recognized |
| Component IDs | 18 recognized |
| Claim IDs | 11 recognized |
| Typed cross-reference endpoints | Pass |
| Cross-reference source provenance | Pass |

The validator reported that all cross-reference endpoints and provenance references resolved. D-01 remains an explicitly declared fixture endpoint, not a standalone data-category record.

## Unit tests

**Result:** 7 tests passed.

| Test | Result |
|---|---|
| Valid typed endpoints and provenance | Pass |
| Dangling typed endpoint reported | Pass |
| Missing provenance reported | Pass |
| Unknown source ID reported | Pass |
| Source ID absent from basis reported | Pass |
| Duplicate IDs detected | Pass |
| Cross-type identifier collision detected | Pass |

## Defect found and corrected

The first workflow run failed because the workspace-wide identifier aggregation used over-escaped regular expressions, which yielded empty-string entries. The validator was corrected to aggregate the already-parsed component and claim identifier sets. Runs #3 and #21 passed after that correction; run #21 revalidated the current branch after the status documentation was updated.

## Remaining validation boundaries

- X-08's D-01 data-category endpoint is fixture-local and has no standalone record/schema.
- Supersession-cycle validation is not implemented because schema 0.1.0 has no supersession field.
- Schema/reference validation does not establish source authenticity, freshness, applicability, factual correctness, or production control effectiveness.
- The run does not test an instrumented agent runtime, prompt-injection enforcement, multi-agent concurrency, offline reproducibility, or practitioner usefulness.
