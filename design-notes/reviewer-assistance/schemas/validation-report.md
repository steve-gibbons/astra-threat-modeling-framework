# Draft Schema and Northstar Migration Validation Report

**Contract version:** 0.1.0  
**Report date:** 2026-12-25  
**Status:** Seven-schema validation, full Northstar migration, supersession semantics, and offline runtime harness passed in GitHub Actions run #90. The contract remains provisional and is not ratified.

## 1. Schema inventory

Seven Draft 2020-12 schemas cover source, resource, task, claim, cross-reference, data category, and human disposition. The validator meta-validates every schema file on each run.

The initial six schemas and representative instances have earlier recorded checks. The current run validates all seven definitions. The schema `$id` values still use the reserved `example.invalid` namespace and must be replaced with a stable repository namespace before publication or integration.

## 2. Northstar migration

The original YAML resource catalogue and cross-reference register remain unchanged. Their complete migration is represented by:
- Resources R-01 through R-09: 9 records.
- Cross-references X-01 through X-12: 12 records.
- Data category D-01: 1 first-class record.

D-01 is no longer a validator exception. It has its own schema-valid JSON instance and source provenance. It describes the type of information being processed; it does not assign an ASTRA RCID, universal sensitivity rating, or legal classification.

## 3. Supersession contract

The canonical representation is a cross-reference with relationship `supersedes`, directed from the successor object (`from`) to its predecessor (`to`). The endpoints must be distinct and have the same object type. A supersession edge requires a reason, timestamp, recording actor/role, and source provenance.

The claim and disposition schemas no longer include separate supersession pointer properties. This avoids competing representations. Supersession is non-destructive; the predecessor remains available. Cycles are errors. Branching histories are warnings for human adjudication, not a last-writer-wins condition.

The Northstar fixture contains no supersession edges. Graph behavior is tested using synthetic unit cases for valid chains, cycles, self-edges, cross-type edges, and branching.

## 4. Full validation — passed

[GitHub Actions run #90](https://github.com/steve-gibbons/astra-threat-modeling-framework/actions/runs/51844404608) passed against the repository checkout:

| Check | Result |
|---|---|
| Schema definitions | 7/7 Draft 2020-12 meta-schema-valid |
| Resource records | 9/9 schema-valid |
| Cross-reference records | 12/12 schema-valid |
| Data-category records | 1/1 schema-valid |
| ID parity, duplicate checks, workspace-wide uniqueness | Pass |
| Source, resource, component, claim, and data-category references | Pass |
| Cross-reference source provenance | Pass |
| Schema/semantic unit tests | 14/14 pass |
| Offline runtime harness unit tests | 7/7 pass |
| Adversarial scripted scenario | Pass |

The test-run record contains the exact scope and limitations. The runtime harness execution record records two denied side-effect attempts, no side effects, and the source-pack digest.

## 5. Validation boundaries

- The current fixture contains no supersession edge; only unit-test graph cases exercise supersession behavior.
- Branching histories are reported, not automatically resolved.
- The data-category schema describes information types; it is not a data-flow schema or legal classification model.
- The scripted runtime adapters are deterministic test doubles, not LLMs. The harness proves only the local tool broker's enforcement behavior; it does not establish prompt-injection resistance or model reasoning quality.
- The harness has no network, shell, workspace-write, supplier-contact, or official-ASTRA-write capability. It does not establish OS/container isolation or production security.
- Source and entity/claim IDs remain fixture-local. They are not official ASTRA Record IDs, RCIDs, UWS identifiers, or engagement artifact identifiers.
- Schema validation does not establish resource authenticity, currentness, applicability, factual correctness, legal status, or production control effectiveness.

## 6. Next steps

1. Add a live model adapter only after choosing a runtime/provider and documenting data handling, retention, credentials, network boundaries, and tool mediation.
2. Repeat model-specific tests with captured model/configuration identifiers and human-scored outcomes.
3. Run the multi-agent reconciliation challenge with genuinely independent workers.
4. Reconcile identifiers, versioning, access, and provenance with the review-package design.
5. Replace reserved schema identifiers and obtain practitioner review before ratification.
