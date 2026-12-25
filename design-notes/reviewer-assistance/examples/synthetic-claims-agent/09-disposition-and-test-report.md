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

## 4. Defects and limitations found

1. **Schema contract is not ratified.** YAML structures are illustrative and need validation against the eventual resource/task/cross-reference schemas.
2. **Source freshness is manual.** Catalogue entries include retrieval dates and version notes, but no automated monitoring exists.
3. **Provider research is blocked by missing identity.** This is an intentional stop condition, not a research failure to paper over.
4. **No product versions exist in the fixture.** Vulnerability matching is intentionally omitted.
5. **No actual UWS integration.** The assistant does not create official records or mutate a workbook.
6. **No adversarial source-handling harness.** The field guide's untrusted-content rules are documented but not technically enforced or tested here.
7. **No offline source snapshots.** Reproducibility is metadata-based only.
8. **No practitioner validation.** The fixture demonstrates workflow shape, not field effectiveness.

## 5. Roadmap status after this prototype

| Roadmap stage | Status | Remaining work |
|---|---|---|
| Stage 1 — Knowledge-base contract | Prototype exercised | Ratify schemas; reconcile artifact IDs/versioning/access with review-package design |
| Stage 2 — Resource catalogue | Initial curated slice exists | Expand verified sources by recurring demand; verify licence/cache rules; define freshness ownership |
| Stage 3 — Playbooks | First end-to-end research slice exists | Formalize product/version, vulnerability applicability, regulatory, privacy, and specialist-referral playbooks |
| Stage 4 — Tribal knowledge | Six heuristic seeds exercised | Gather provenance, counterexamples, corroboration, and practitioner validation |
| Stage 5 — Agent task execution | Manual single-agent walkthrough | Test adversarial inputs, multi-agent task division, false matches, stale sources, and human gates |
| Stage 6 — Expansion and maintenance | Not started | Resource ownership, maintenance cadence, offline package integration, independent practitioner validation |

## 6. Next implementation increment

The next useful increment is not a larger link dump. It is a validation pass that:
1. Adds formal draft schemas for resource, task, claim, source, and cross-reference records.
2. Adds a second synthetic fixture with a deliberately misleading version/advisory match to test false positives and backport handling.
3. Adds untrusted-document/prompt-injection test cases that verify the assistant treats embedded instructions as data.
4. Tests how several agents can work separate task cards and reconcile overlapping or conflicting results.
5. Evaluates the handoff with independent practitioners after the existing ASTRA calibration prerequisites are met.

No calibration exercise should be run using this prototype as a substitute for the frozen Manual, Quick Guide, and reconciled UWS prerequisites.
