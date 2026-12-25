# Northstar Complete Resource and Cross-Reference Migration

**Fixture:** SYN-CLAIMS-001  
**Schema contract:** Draft 0.1.0  
**Status:** All nine resource records and all twelve cross-reference records migrated; semantic validation is defined by the companion validator and report. This remains provisional and is not a ratified ASTRA artifact.

## Included records

- Nine resource records, R-01 through R-09.
- Twelve cross-reference records, X-01 through X-12.
- Each record is an individual JSON instance of the existing resource or cross-reference schema.
- The original YAML files remain unchanged and are the migration comparison source.

## Mapping decisions

- The source catalogue's `government_control_catalogue` and `government_ai_risk_guidance` classes map to the schema's broader `government_publication` value. The original titles and publication/version details remain intact.
- The catalogue-level retrieval date (2026-12-25) is represented in each resource's `freshness_policy`; it is not treated as a per-resource verification timestamp.
- `related_reference` and `update_notice` values map to `related_uris`.
- The original entity-resolution policy is retained here: do not join by display name alone. Compare canonical name, publisher/vendor, product/service identifier, version/edition, environment/region when known, and source location. Evaluate source authority, entity match, context applicability, corroboration, and freshness separately. No aggregate numeric confidence is assigned.
- Each cross-reference now carries explicit `source_ids`, transcribed from its stated basis. The `basis` text remains present so the provenance is readable without relying only on identifiers.
- The draft cross-reference enum was extended with `documented_plus_unknown` and `documented_and_reported` so mixed epistemic states in the source register are not collapsed into a single status.
- The X-08 `data_category` endpoint D-01 is present in the source cross-reference register but has no separate data-category record or schema in this prototype. The validator treats D-01 as an explicitly declared fixture endpoint only; this does not validate a separate data-category artifact.

## Validation

Run from the repository root:

```bash
python -m pip install -r design-notes/reviewer-assistance/schemas/requirements.txt
python design-notes/reviewer-assistance/schemas/validate_northstar_workspace.py
python -m unittest discover -s design-notes/reviewer-assistance/schemas/tests -v
```

The validator checks:
- Every migrated instance against its Draft 2020-12 schema.
- Exact resource and relationship ID-set parity with the original YAML.
- Duplicate IDs.
- Typed endpoint integrity against source, resource, component, and claim IDs in the fixture.
- The explicit D-01 fixture endpoint declaration.
- Non-empty, resolvable source provenance for every cross-reference, with source IDs also visible in the basis text.

## Boundaries and gaps

- This is a complete migration of the two named YAML registers, not a migration of every task, claim, source, disposition, or other workspace object.
- The schema's endpoint vocabulary includes data categories, but the prototype has no standalone data-category schema.
- The current cross-reference schema has no supersession field. Supersession-cycle validation therefore cannot be claimed for these records; it requires a future schema decision and test.
- Schema validation does not establish the factual correctness, currentness, applicability, or authority of any resource.
- The source and entity/claim IDs remain fixture-local. They are not official ASTRA Record IDs, RCIDs, UWS identifiers, or engagement artifact identifiers.
- Nothing here creates or modifies an official ASTRA record or UWS entry.
