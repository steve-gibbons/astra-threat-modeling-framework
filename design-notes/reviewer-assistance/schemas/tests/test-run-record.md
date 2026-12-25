# Northstar Semantic Validator — Unit Test Run Record

**Date:** 2026-12-25  
**Scope:** Semantic helper unit tests only  
**Status:** Seven tests passed in an isolated local harness; full repository validator execution remains pending.

## Environment

- Python 3.13
- PyYAML 6.0.3
- jsonschema 4.26.0

## Execution

The validator's semantic helper logic and the seven unit-test cases were mirrored into a temporary repository-shaped harness. The harness copy passed Python bytecode compilation. This was not execution of the checked-in validator against the repository's actual fixture tree.

Command:

```bash
python -m unittest discover -s design-notes/reviewer-assistance/schemas/tests -v
```

Results:

| Test | Result |
|---|---|
| Valid typed endpoints and provenance | Pass |
| Dangling typed endpoint reported | Pass |
| Missing provenance reported | Pass |
| Unknown source ID reported | Pass |
| Source ID absent from basis reported | Pass |
| Duplicate IDs detected | Pass |
| Cross-type identifier collision detected | Pass |

**Result:** 7 tests passed.

## Limitations

- This run exercised the semantic helper logic, not the full `main()` path against the committed repository fixture tree.
- The nine resource JSON instances and twelve cross-reference JSON instances have not yet been run through the complete workspace validator in a repository checkout.
- The latest schema set and all 21 migrated instances still require a full Draft 2020-12 validation run.
- No supersession-cycle test is possible until the schema defines a supersession relationship.
