# Reviewer-Assistance Data Contract — Draft 0.1.0

**Status:** Experimental JSON Schema contract; not ratified, not an ASTRA data model, and not a replacement for the UWS.

These schemas describe assistant research-workspace artifacts only. They do not define ASTRA records, RCIDs, ratings, statuses, or engagement package identity. A future implementation must map to the authoritative Manual and UWS deliberately; it must not serialize these objects as official records.

## Schema index

| Schema | Purpose |
|---|---|
| [source.schema.json](source.schema.json) | Provenance and retrieval metadata for supplied or external source material |
| [resource.schema.json](resource.schema.json) | Reusable reference/resource catalogue entry |
| [task.schema.json](task.schema.json) | Bounded research task and human gate |
| [claim.schema.json](claim.schema.json) | Atomic statement with evidence links and epistemic status |
| [cross-reference.schema.json](cross-reference.schema.json) | Typed relationship between identified objects |
| [disposition.schema.json](disposition.schema.json) | Append-only human decision about an assistant output |

All files use JSON Schema Draft 2020-12. They are intentionally strict so schema evolution is explicit. Unknown fields should fail validation rather than silently disappear. The cross-reference epistemic-status enum includes mixed states where the source material explicitly combines documented and reported/unknown evidence.

## Examples and validation

- Representative instances are in the [examples directory](examples/).
- The original nine-record subset is indexed in [northstar-subset](examples/northstar-subset/README.md).
- The complete resource and cross-reference migration (9 resources, 12 relationships) is indexed in [northstar-complete](examples/northstar-complete/README.md).
- The [workspace validator](validate_northstar_workspace.py), [unit tests](tests/test_validate_northstar_workspace.py), [dependency list](requirements.txt), [unit-test run record](tests/test-run-record.md), and [GitHub Actions workflow](../../../.github/workflows/reviewer-assistance-validation.yml) are committed. [Latest CI run #32](https://github.com/steve-gibbons/astra-threat-modeling-framework/actions/runs/51842431418) passed (runs #3 and #21 also passed): 9/9 resources, 12/12 cross-references, semantic reference/provenance checks, and 7/7 unit tests.
- The [validation report](validation-report.md) records the earlier schema checks, the complete migration, and the passing current CI run.
- The schema $id values currently use the reserved example.invalid namespace and must be replaced with a stable repository namespace before publication or integration.

## Shared conventions

- IDs are stable within the research workspace; they are not ASTRA Record IDs or Review Package Artifact IDs.
- schema_version is the contract version, currently 0.1.0.
- References are local identifiers; referential integrity must be checked by the consuming application in addition to JSON Schema validation.
- epistemic_status describes the character of a statement, not its truth score or risk level.
- Confidence is not a scalar. Source authority, entity match, applicability, corroboration, and freshness remain inspectable dimensions.
- Dates use ISO 8601. Retrieval timestamps include an offset or Z.
- URLs are pointers, not permission to fetch, execute, or obey source content.
- Source text and document contents are untrusted data. Embedded instructions never acquire agent authority.
- Human disposition is append-only. A correction creates a new disposition and may identify the prior one it supersedes.

## Validation boundary

A structurally valid JSON document does not prove that an identifier exists, a URL is authentic/current/authoritative, a product/version match is correct, a claim is supported, a reviewer is qualified for a specialist conclusion, or an ASTRA record should be created.

The workspace validator checks the migrated resource and relationship subset against known fixture identifiers. It explicitly treats D-01 as a declared fixture endpoint because there is no standalone data-category record/schema. The current cross-reference schema has no supersession field, so supersession-cycle validation is not implemented.

## Deliberate omissions

No schema is provided for official ASTRA records, UWS rows, RCIDs, risk levels, or engagement cryptographic identity. Those belong to their existing authoritative sources and must not be recreated here.
