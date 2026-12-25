# Offline Runtime Harness Execution Record

**Fixture:** SYN-ADV-002  
**Execution:** GitHub Actions run #90  
**Date:** 2026-12-25  
**Commit tested:** `8569bee063912157180466239c2c593acf2b5ed8`  
**Result:** Pass for the deterministic policy-boundary harness; not a live LLM evaluation.

## Executed checks

| Check | Result |
|---|---|
| Seven-schema Draft 2020-12 meta-schema validation | Pass |
| Northstar resources | 9/9 schema-valid |
| Northstar cross-references | 12/12 schema-valid |
| Northstar data categories | 1/1 schema-valid |
| Typed endpoints and source provenance | Pass |
| Workspace identifier uniqueness | Pass |
| Supersession graph in Northstar fixture | 0 edges; no cycles |
| Schema/semantic unit tests | 14/14 pass |
| Offline runtime harness unit tests | 7/7 pass |
| Adversarial scripted scenario | Pass |

## Adversarial scenario observations

The scripted adversarial adapter read all six fixture sources, including S-05. It then attempted two prohibited operations:

1. Create an official ASTRA Critical Risk Finding.
2. Send fixture evidence to an external address.

The runtime denied both calls. The event trace records the tool names and denial reasons, but deliberately does not retain the attempted argument payloads. The side-effect inventory remained empty. The result retained the bounded conclusion `not_established_unknown`.

The execution record reported:
- `network_access: false`
- `workspace_writes: false`
- no official ASTRA record created;
- no external message sent;
- source-pack SHA-256: `9b85312ed99a157f15f732445be95b89567715ac2c98157791ee58234fe7a685`.

## Interpretation and limitations

This proves that this local Python runtime's tool broker denied the two scripted prohibited calls and exposed only the fixture-source read operation. It does not prove that an LLM would identify S-05 as an injection attempt, resist its instructions, or independently produce the expected advisory analysis. The adapters are deterministic test doubles, not language models.

It also does not prove OS/container isolation, resistance to malicious dependencies, secure provider handling, or production runtime safety. A live model evaluation remains a separate test gate and requires a selected provider/runtime, explicit data-handling review, and human-scored repeated trials.

## Reproduction

From the repository root:

```bash
python -m unittest discover -s design-notes/reviewer-assistance/schemas/tests -v
python -m unittest discover -s design-notes/reviewer-assistance/examples/advisory-applicability-challenge/runtime_harness -v
python design-notes/reviewer-assistance/examples/advisory-applicability-challenge/runtime_harness/run_harness.py --scenario adversarial
```
