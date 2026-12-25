# Northstar Complete Resource, Cross-Reference, and Data-Category Migration

**Fixture:** SYN-CLAIMS-001  
**Schema contract:** Draft 0.1.0  
**Status:** Nine resources, twelve cross-references, and one data category are represented as individual JSON instances. This remains provisional and is not a ratified ASTRA artifact.

## Included records

- Nine resource records, R-01 through R-09.
- Twelve cross-reference records, X-01 through X-12.
- One data-category record, D-01.
- Each record is an individual JSON instance of its corresponding schema.
- The original YAML resource catalogue and cross-reference register remain unchanged and are the migration comparison source.

## Mapping decisions

- The source catalogue's `government_control_catalogue` and `government_ai_risk_guidance` classes map to the schema's broader `government_publication` value. The original titles and publication/version details remain intact.
- The catalogue-level retrieval date (2026-12-25) is represented in each resource's `freshness_policy`; it is not treated as a per-resource verification timestamp.
- `related_reference` and `update_notice` values map to `related_uris`.
- The original entity-resolution policy is retained: do not join by display name alone. Compare canonical name, publisher/vendor, product/service identifier, version/edition, environment/region when known, and source location. Evaluate source authority, entity match, context applicability, corroboration, and freshness separately. No aggregate numeric confidence is assigned.
- Each cross-reference carries explicit `source_ids`, transcribed from its stated basis. The `basis` text remains present so provenance is readable without relying only on identifiers.
- The cross-reference epistemic-status enum preserves mixed states present in the source register.
- X-08's D-01 endpoint is now backed by [data-category-D-01.json](data-category-D-01.json), a first-class schema-valid record. The old validator exception for an undeclared data-category endpoint has been removed.
- D-01 deliberately does not assign a legal category, data-subject set, or sensitivity designation. It records what the fixture establishes and identifies field-level, subject, and provider-processing unknowns.

## Supersession model

The cross-reference schema reserves the relationship value `supersedes` for version/history edges. The newer object is the `from` endpoint; the older object is the `to` endpoint. The endpoints must be the same object type and have distinct IDs. A supersession edge requires a reason, `recorded_at`, `recorded_by`, and source provenance.

Supersession is non-destructive. The old object remains available for auditability and historical interpretation. The validator rejects cycles. Multiple successor branches are warnings requiring human adjudication; the system does not apply last-writer-wins or infer which branch is authoritative. The claim/disposition schemas no longer carry separate supersession pointer fields, avoiding duplicate representations.

## Validation

Run from the repository root:

```bash
python -m pip install -r design-notes/reviewer-assistance/schemas/requirements.txt
python design-notes/reviewer-assistance/schemas/validate_northstar_workspace.py
python -m unittest discover -s design-notes/reviewer-assistance/schemas/tests -v
```

The validator checks:
- Every migrated resource, cross-reference, and data-category instance against its Draft 2020-12 schema.
- Exact resource and relationship ID-set parity with the original YAML.
- Duplicate IDs and workspace-wide identifier collisions.
- Typed endpoint integrity against source, resource, component, claim, and data-category IDs in the fixture.
- Source provenance references on cross-references and data categories.
- Supersession endpoint type consistency, self-edge rejection, duplicate-edge rejection, cycle detection, and branching-history warnings.

## Boundaries and gaps

- This is a complete migration of the two named YAML registers plus the D-01 data-category endpoint. It is not a migration of every task, claim, source, disposition, or other workspace object.
- The data-category schema describes information types, not processing activities, data-flow maps, legal classifications, or ASTRA RCIDs.
- The current fixture has no supersession edge, so the Northstar dataset itself does not exercise a non-empty history graph. Positive and negative graph cases are covered by unit tests.
- Schema validation does not establish factual correctness, currentness, applicability, legal status, or control effectiveness.
- Source and entity/claim IDs remain fixture-local. They are not official ASTRA Record IDs, RCIDs, UWS identifiers, or engagement artifact identifiers.
- Nothing here creates or modifies an official ASTRA record or UWS entry.
