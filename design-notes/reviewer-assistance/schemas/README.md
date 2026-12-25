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

All files use JSON Schema Draft 2020-12. They are intentionally strict so schema evolution is explicit. Unknown fields should fail validation rather than silently disappear.

## Examples and validation

- Representative instances are in the [examples directory](examples/).
- A validated subset migrated from the Northstar walkthrough is indexed in [northstar-subset](examples/northstar-subset/README.md).
- The [validation report](validation-report.md) records Draft 2020-12 meta-schema checks and example-instance validation using Python jsonschema 4.26.0.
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

The prototype needs semantic validators for reference integrity, duplicate IDs, source-to-claim traceability, version applicability, and disposition history before operational use.

## Deliberate omissions

No schema is provided for official ASTRA records, UWS rows, RCIDs, risk levels, or engagement cryptographic identity. Those belong to their existing authoritative sources and must not be recreated here.