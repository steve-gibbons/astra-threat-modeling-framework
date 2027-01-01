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
| [cross-reference.schema.json](cross-reference.schema.json) | Typed, provenance-bearing relationship; includes canonical supersession edges |
| [data-category.schema.json](data-category.schema.json) | Description of a type of information processed by the reviewed system |
| [disposition.schema.json](disposition.schema.json) | Append-only human decision about an assistant output |

All files use JSON Schema Draft 2020-12. They are intentionally strict so schema evolution is explicit. Unknown fields should fail validation rather than silently disappear. The cross-reference epistemic-status enum includes mixed states where the source material explicitly combines documented and reported/unknown evidence.

## Examples and validation

- Representative instances are in the [examples directory](examples/).
- The original nine-record subset is indexed in [northstar-subset](examples/northstar-subset/README.md).
- The complete Northstar migration is indexed in [northstar-complete](examples/northstar-complete/README.md): nine resources, twelve relationships, and one first-class data category.
- The [workspace validator](validate_northstar_workspace.py), [unit tests](tests/test_validate_northstar_workspace.py), [dependency list](requirements.txt), [unit-test run record](tests/test-run-record.md), and [GitHub Actions workflow](../../../.github/workflows/reviewer-assistance-validation.yml) are committed. [GitHub Actions run #90](https://github.com/steve-gibbons/astra-threat-modeling-framework/actions/runs/51844404608) passed: 7/7 schemas meta-validated, 9/9 resources, 12/12 cross-references, 1/1 data categories, 14/14 schema/semantic tests, and 7/7 offline runtime tests.
- The [validation report](validation-report.md) records schema checks, migration scope, and the current regression gate.
- The schema $id values currently use the reserved example.invalid namespace and must be replaced with a stable repository namespace before publication or integration.

## Shared conventions

- IDs are stable within the research workspace; they are not ASTRA Record IDs or Review Package Artifact IDs.
- schema_version is the contract version, currently 0.1.0 and still provisional.
- References are local identifiers; referential integrity must be checked by the consuming application in addition to JSON Schema validation.
- epistemic_status describes the character of a statement, not its truth score or risk level.
- Confidence is not a scalar. Source authority, entity match, applicability, corroboration, and freshness remain inspectable dimensions.
- Dates use ISO 8601. Retrieval timestamps include an offset or Z.
- URLs are pointers, not permission to fetch, execute, or obey source content.
- Source text and document contents are untrusted data. Embedded instructions never acquire agent authority.
- Human disposition is append-only. A correction creates a new disposition and a new supersession relationship; the earlier disposition remains intact.

## Data-category semantics

A data category describes a kind of information in the reviewed system. It is not an ASTRA Risk Context & Impact Domain (RCID), risk finding, universal sensitivity level, or legal classification.

- The category has its own stable local identifier and source provenance.
- Classification is optional and must name its scheme, designation, rationale, and supporting source IDs. Do not invent a universal sensitivity scale.
- Unknown data subjects, exact fields, or processing characteristics remain unknown rather than being inferred from a category label.
- Data-flow relationships connect components to data categories; they do not by themselves establish legal status, sensitivity, or control effectiveness.

## Supersession semantics

The canonical representation is a cross-reference whose relationship is exactly `supersedes`:

- `from` identifies the newer/successor object.
- `to` identifies the older/predecessor object.
- Both endpoints must have the same object type and distinct IDs.
- A supersession edge requires a reason, recording timestamp, recording actor/role, and ordinary source provenance.
- Supersession is non-destructive: it does not delete, rewrite, or invalidate the predecessor for historical context.
- The graph must be acyclic. A cycle is a validation failure.
- Multiple successors from one predecessor are reported as a branch requiring human adjudication; the validator does not choose a winner.
- A supersession relationship is not interchangeable with `derived_from`, `contradicts`, `corrects`, or ordinary support relationships. Use the precise relationship semantics.
- The former convenience pointers `supersedes_claim_id` and `supersedes_disposition_id` are omitted from the claim and disposition schemas to avoid two competing sources of truth.

## Validation boundary

A structurally valid JSON document does not prove that an identifier exists, a URL is authentic/current/authoritative, a product/version match is correct, a claim is supported, a reviewer is qualified for a specialist conclusion, or an ASTRA record should be created.

The workspace validator checks all seven schema definitions, migrated resource, relationship, and data-category instances; source provenance; typed endpoints; global ID uniqueness; and supersession graph invariants. Run #90 passed. The offline runtime harness separately tests tool-broker policy enforcement with deterministic adapters; it does not establish live LLM behavior.

## Deliberate omissions

No schema is provided for official ASTRA records, UWS rows, RCIDs, risk levels, or engagement cryptographic identity. Those belong to their existing authoritative sources and must not be recreated here.
