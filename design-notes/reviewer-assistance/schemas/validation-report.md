# Draft Schema Validation Report

**Contract version:** 0.1.0  
**Execution date:** 2026-12-25  
**Validator:** Python jsonschema 4.26.0, Draft 2020-12 validator  
**Scope:** Six draft schemas and six representative example instances  
**Status:** Structural validation passed; semantic/reference validation and ratification remain open.

## Results

| Schema | Meta-schema check | Representative instance | Result |
|---|---|---|---|
| source.schema.json | Pass | source.example.json | Pass |
| resource.schema.json | Pass | resource.example.json | Pass |
| task.schema.json | Pass | task.example.json | Pass |
| claim.schema.json | Pass | claim.example.json | Pass |
| cross-reference.schema.json | Pass | cross-reference.example.json | Pass |
| disposition.schema.json | Pass | disposition.example.json | Pass |

All six schema definitions passed Draft 2020-12 meta-schema validation. All six example instances passed validation against their corresponding draft schema.

## Northstar migration slice

A small subset from the existing Northstar YAML/Markdown walkthrough was migrated into the draft contract and validated:

- Sources F-01, F-02, and F-03.
- Resources R-03, R-06, and R-07.
- Research task T-STUDY-03.
- Evidence claim C-AI-02.
- Cross-reference X-07.

All nine instances passed their corresponding schemas. A semantic reference check confirmed all nine source/resource/component references in this subset resolve to the included source/resource records or the existing E-11 component in the synthetic entity register. See the [migration slice index](examples/northstar-subset/README.md).

This does not validate the full YAML catalogue or the full cross-reference register.

## What this proves

- The draft schema documents are structurally valid JSON Schema Draft 2020-12 documents.
- The representative examples satisfy their corresponding draft schemas.
- Required fields, declared enums, basic types, nested endpoint definitions, and the disposition prohibition on assistant-created official ASTRA records are exercised by the examples.

## What this does not prove

- That the current YAML resource catalogue or cross-reference register conforms; neither has been migrated.
- That references resolve to existing source/task/entity IDs.
- That IDs are unique across a workspace or that version history is append-only.
- That URLs, source authority, product identity, or vulnerability applicability are correct.
- That a production implementation enforces human gates, access controls, untrusted-input handling, or append-only history.
- That the schema is suitable for ratification or long-term compatibility.

## Follow-up validation

1. Validate migrated YAML examples and representative invalid instances.
2. Add semantic checks for reference integrity, uniqueness, supersession cycles, and source provenance.
3. Test schema evolution and compatibility against the engagement review-package artifact/version model.
4. Review with practitioners and revise before assigning a ratified contract version.

The schema identifiers currently use the reserved example.invalid namespace as placeholders. Replace them with the repository's chosen stable identifier namespace before publishing or integrating the contract.