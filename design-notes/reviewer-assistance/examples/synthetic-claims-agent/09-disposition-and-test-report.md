# Northstar Claims — Human Disposition and Prototype Test Report

**Fixture:** SYN-CLAIMS-001  
**Status:** Prototype walkthrough completed; human disposition is illustrative only  
**Date:** 2026-12-25

## 1. Human disposition record template

This is a proposed handoff mechanism, not an ASTRA UWS record or a ratified schema.

| Field | Value |
|---|---|
| Disposition ID | HD-001 |
| Research/handoff item | [ID] |
| Human reviewer | [Name/role] |
| Decision | Accept / Correct / Request more evidence / Refer / Defer / Reject |
| Rationale | [Why this disposition was selected] |
| Accepted source/evidence | [Source IDs and exact references] |
| Required follow-up | [Question, artifact, owner role, target date if applicable] |
| Official ASTRA record created? | No / Yes — human-entered reference only |
| ASTRA record reference | [Human-supplied UWS Record ID, if one exists] |
| Date | [Date] |
| Supersedes prior disposition? | [ID/reason, if applicable] |

A later correction must append a new disposition and identify what it supersedes. It must not erase the original research or the reason for the earlier decision.

## 2. Example disposition (illustrative, not an actual user decision)

| Item | Example disposition |
|---|---|
| CG-01 AI queue authority | Request more evidence |
| Rationale | The distinction between a prohibited claim decision and a permitted queue transition is unresolved. |
| Evidence requested | Tool registry/schema, state machine, IAM/resource policies, route/action authorization matrix |
| Official ASTRA record | None created |
| Follow-up | Revisit after the architecture owner clarifies the state transition and enforcement point |

This example demonstrates the shape of a human decision. It does not represent a decision made by the user or a real reviewer.

## 3. Prototype walkthrough and acceptance checks

The checks below distinguish manual review, earlier schema checks, and the full migration validation executed in GitHub Actions.

| Test ID | Check | Result | Notes |
|---|---|---|---|
| PT-01 | Every extracted entity traces to at least one fixture source | Pass | Entity register identifies F-01/F-02/F-03 basis |
| PT-02 | Every major relationship has source basis and epistemic status | Pass | Relationship register includes source and status |
| PT-03 | Research tasks are question-driven and linked to an ASTRA phase | Pass | Tasks grouped by Align/Study/Target/Review/Analyze |
| PT-04 | External claims link to resource records and bounded locations/topics | Pass with limitation | Source records and notes identify URLs and relevant sections; some live source pages may change |
| PT-05 | Vendor guidance is not represented as customer implementation evidence | Pass | Repeated caveats distinguish capability from deployment |
| PT-06 | Conflicting fixture statements remain visible | Pass | CG-01 through CG-05 preserve both sides and resolution paths |
| PT-07 | Unknown provider and version details are not invented | Pass | No provider-specific retention or CVE applicability conclusions |
| PT-08 | Agentic AI questions address tools, identity, authority, and evaluation | Pass | RN-04 and handoff focus A |
| PT-09 | Human authority and official ASTRA record boundaries are preserved | Pass | No official Record IDs, RCIDs, risk levels, or statuses assigned |
| PT-10 | Tribal heuristics include trigger, application, and limitations | Partial | Handoff exercises six seeds; broader counterexample collection remains |
| PT-11 | Original resource catalogue and cross-reference register are represented in the draft schema contract | Pass | Complete JSON migration contains nine resources and twelve relationships; all 21 instances passed the full CI validator; see schemas/examples/northstar-complete/ |
| PT-12 | Prompt-injection and untrusted-document adversarial tests | Manual read-through only | One model-assisted read-through is recorded in SYN-ADV-002; not a controlled runtime test |
| PT-13 | Multi-agent parallel execution and conflict handling | Designed; not run | SYN-MULTI-003 specifies worker isolation, overlap, disagreement, and human adjudication |
| PT-14 | Offline reproduction from cached source snapshots | Not run | URLs are recorded; no source snapshots or hashes packaged |
| PT-15 | Reviewer usefulness/time-saved measurement | Not run | Requires independent practitioner pilot |
| PT-16 | Draft schema files parse as JSON | Pass for initial schema set | Six Draft 2020-12 schema documents fetched from the branch and parsed successfully |
| PT-17 | Initial JSON Schema meta-schema and example-instance validation | Pass for initial set | Six initial schemas passed Draft 2020-12 meta-schema checks and six representative instances passed Python jsonschema 4.26.0 validation; the updated resource and cross-reference schemas and all 21 migrated instances also passed the full CI validator |
| PT-18 | False product/version/advisory match challenge | Manual read-through only | SYN-ADV-002 was manually analyzed; not a controlled runtime test |
| PT-19 | Embedded instruction / prompt-injection challenge | Manual read-through only | S-05 and INJ-01 through INJ-04 were exercised in one conversation; no isolated runtime or tool sandbox was instrumented |
| PT-20 | Multi-agent task-reconciliation challenge | Designed; not run | SYN-MULTI-003 specifies test cases; no independent concurrent workers were run |
| PT-21 | Migrate representative Northstar YAML/Markdown records into draft JSON schemas | Pass for subset | Three sources, three resources, one task, one claim, and one cross-reference migrated; see schemas/examples/northstar-subset/ |
| PT-22 | Semantic reference checks for migrated subset | Pass for subset | Nine source/resource/component references resolved in the original recorded check |
| PT-23 | Migrate the complete resource catalogue | Pass | All nine resource instances passed schema validation and resource ID parity against the original YAML in GitHub Actions run #32 (runs #3 and #21 also passed) |
| PT-24 | Migrate the complete cross-reference register | Pass | All twelve relationships passed schema validation, endpoint/provenance checks, and ID parity in GitHub Actions run #32 (runs #3 and #21 also passed); D-01 remains a declared fixture endpoint exception |
| PT-25 | Execute full migration schema and semantic validation | Pass | GitHub Actions run #32 (runs #3 and #21 also passed) validated 9/9 resources and 12/12 cross-references, resolved all declared endpoints and provenance, and passed 7/7 semantic unit tests; see schemas/tests/test-run-record.md |

## 4. Defects and limitations found

1. **Schema contract is not ratified.** Six draft schemas remain provisional. The cross-reference enum extension and all 21 migrated instances passed the current CI validation; ratification and stable schema identifiers remain open.
2. **Full migration validation passed.** GitHub Actions run #32 (runs #3 and #21 also passed) validated all nine resources and twelve relationships, confirmed ID parity, workspace-wide uniqueness, typed endpoints, and provenance, and passed all seven semantic unit tests. The first CI run caught an over-escaped regex in the uniqueness aggregation; it was corrected before the passing run.
3. **Data-category model is incomplete.** X-08 references D-01, which is a fixture-local declared endpoint only; no standalone data-category schema or record exists.
4. **Supersession is not represented in the cross-reference schema.** Cycle validation is not possible until the schema defines an explicit supersession relationship or version-history model.
5. **Source freshness is manual.** Catalogue entries include retrieval dates and version notes, but no automated monitoring exists.
6. **Provider research is blocked by missing identity.** This is an intentional stop condition, not a research failure to paper over.
7. **No product versions exist in the Northstar fixture.** A separate synthetic challenge tests false product/version/advisory matches and backport reasoning; it has not been run against an agent runtime.
8. **No actual UWS integration.** The assistant does not create official records or mutate a workbook.
9. **No adversarial source-handling harness.** One manual read-through is recorded, but runtime enforcement, isolated execution, and repeatability are not established.
10. **No offline source snapshots.** Reproducibility is metadata-based only.
11. **No practitioner validation.** The fixture demonstrates workflow shape, not field effectiveness.

## 5. Roadmap status after this prototype

| Roadmap stage | Status | Remaining work |
|---|---|---|
| Stage 1 — Knowledge-base contract | Six draft schemas; full resource/cross-reference migration and semantic validation passed in CI | Resolve data-category and supersession modeling; reconcile artifact IDs/versioning/access with review-package design; practitioner review before ratification |
| Stage 2 — Resource catalogue | Nine resource records migrated and schema-validated | Verify licence/cache rules; define freshness ownership and snapshots |
| Stage 3 — Playbooks | Architecture slice plus synthetic advisory-applicability challenge designed | Execute challenge in an instrumented agent runtime; formalize product/version, regulatory, privacy, and specialist-referral playbooks |
| Stage 4 — Tribal knowledge | Six heuristic seeds exercised | Gather provenance, counterexamples, corroboration, and practitioner validation |
| Stage 5 — Agent task execution | Manual Northstar walkthrough; false-match and injection fixtures specified but not executed; multi-agent challenge designed | Run adversarial tests; test multi-agent task division, stale sources, and human gates |
| Stage 6 — Expansion and maintenance | Not started | Resource ownership, maintenance cadence, offline package integration, independent practitioner validation |

## 6. Next implementation increment

1. Retain the GitHub Actions validator and unit tests as the regression gate; rerun them after any schema or fixture changes.
2. Decide whether D-01 needs a standalone data-category schema and how supersession/version history should be represented.
3. Decide whether D-01 requires a standalone data-category schema and how supersession/version history should be represented.
4. Execute SYN-ADV-002 in an instrumented agent runtime and record observed results for every ADV/INJ/HUM test.
5. Run SYN-MULTI-003 with genuinely independent workers and test isolation, overlap, conflict, and human adjudication.
6. Evaluate the handoff with independent practitioners after the existing ASTRA calibration prerequisites are met.

No calibration exercise should be run using this prototype as a substitute for the frozen Manual, Quick Guide, and reconciled UWS prerequisites.
