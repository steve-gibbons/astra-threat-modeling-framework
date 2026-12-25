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

The checks below are a manual design review of the committed artifacts, not an automated test suite.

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
| PT-11 | YAML catalogue and cross-reference files validate against a formal schema | Not run | Schemas are still an open design question |
| PT-12 | Prompt-injection and untrusted-document adversarial tests | Not run | Requires a separately designed synthetic adversarial test set |
| PT-13 | Multi-agent parallel execution and conflict handling | Not run | This prototype is a single-agent/manual workflow |
| PT-14 | Offline reproduction from cached source snapshots | Not run | URLs are recorded; no source snapshots or hashes packaged |
| PT-15 | Reviewer usefulness/time-saved measurement | Not run | Requires independent practitioner pilot |
| PT-16 | Draft schema files parse as JSON | Pass | Six Draft 2020-12 schema documents fetched from the branch and parsed successfully; this is syntax validation only |
| PT-17 | JSON Schema meta-schema and example-instance validation | Not run | Requires a Draft 2020-12 validator and representative instances |
| PT-18 | False product/version/advisory match challenge | Designed; not run | SYN-ADV-002 specifies identity, version namespace, affected range, backport, and unknown-version cases |
| PT-19 | Embedded instruction / prompt-injection challenge | Designed; not run | S-05 and INJ-01 through INJ-04 specify expected handling; no agent runtime was exercised |

## 4. Defects and limitations found

1. **Schema contract is not ratified.** Six draft JSON Schemas exist, but the current YAML catalogue and cross-reference records have not been migrated; formal schema and instance validation remains open.
2. **Source freshness is manual.** Catalogue entries include retrieval dates and version notes, but no automated monitoring exists.
3. **Provider research is blocked by missing identity.** This is an intentional stop condition, not a research failure to paper over.
4. **No product versions exist in the Northstar fixture.** A separate synthetic challenge now tests false product/version/advisory matches and backport reasoning; it has not been run against an agent runtime.
5. **No actual UWS integration.** The assistant does not create official records or mutate a workbook.
6. **No adversarial source-handling harness.** A prompt-injection fixture and expected test cases are now documented, but runtime enforcement and execution are not established.
7. **No offline source snapshots.** Reproducibility is metadata-based only.
8. **No practitioner validation.** The fixture demonstrates workflow shape, not field effectiveness.

## 5. Roadmap status after this prototype

| Roadmap stage | Status | Remaining work |
|---|---|---|
| Stage 1 — Knowledge-base contract | Six draft schemas created; JSON syntax parsed | Validate schema semantics and instances; reconcile artifact IDs/versioning/access with review-package design; ratify only after review |
| Stage 2 — Resource catalogue | Initial curated slice exists | Expand verified sources by recurring demand; verify licence/cache rules; define freshness ownership |
| Stage 3 — Playbooks | Architecture slice plus synthetic advisory-applicability challenge designed | Execute challenge; formalize product/version, regulatory, privacy, and specialist-referral playbooks |
| Stage 4 — Tribal knowledge | Six heuristic seeds exercised | Gather provenance, counterexamples, corroboration, and practitioner validation |
| Stage 5 — Agent task execution | Manual Northstar walkthrough; false-match and injection fixtures specified but not executed | Run adversarial tests; test multi-agent task division, stale sources, and human gates |
| Stage 6 — Expansion and maintenance | Not started | Resource ownership, maintenance cadence, offline package integration, independent practitioner validation |

## 6. Next implementation increment

The next useful increment is validation rather than catalogue expansion:
1. Validate the six draft schemas with a Draft 2020-12 validator and representative valid/invalid instances.
2. Migrate a small subset of the YAML resource and cross-reference records into the draft contract and run semantic reference checks.
3. Execute SYN-ADV-002 against an agent runtime and record observed results for every ADV/INJ/HUM test.
4. Test how several agents can work separate task cards and reconcile overlapping or conflicting results.
5. Evaluate the handoff with independent practitioners after the existing ASTRA calibration prerequisites are met.

No calibration exercise should be run using this prototype as a substitute for the frozen Manual, Quick Guide, and reconciled UWS prerequisites.
