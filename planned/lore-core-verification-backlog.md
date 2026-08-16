# lore-core — Verification Backlog

> Scope note: This backlog is for **lore-core verification** and is intentionally
> separate from the ASTRA v1.3 roadmap. It captures forward-looking requirements
> distilled from design review; items here are candidates for a future phase, not
> committed release scope.

---

## BL-1 — Publisher as passive standard, not live signer

**Status:** Backlog (future phase)
**Priority:** Medium — adopt when the ticket/contract verification path is next revisited
**Origin:** Design review; the one idea worth banking from that pass.

### Requirement

A validator **MUST** be able to verify a capability ticket against its published
contract **offline**, by resolving the contract to a **pinned specification
version**, without contacting a live publisher service at verification time.

The "publisher" role is a **passive standard** (a versioned, content-addressed
spec that a validator already holds or has pinned) — **not** an active signer or
online oracle that must be reachable to complete a verification.

### Why

The current model verifies against "a published contract with one or more
publishers," which implies a liveness dependency on the publisher at check time.
Any validator that is partitioned, air-gapped, or simply operating when the
publisher is unreachable then cannot verify. Making verification a pure function
of `(ticket, pinned spec)` removes the network from the trust path and lets any
holder validate a ticket anywhere, at any time.

### Acceptance criteria

- Verification succeeds for a valid ticket with **all publisher network access
  disabled** (no outbound calls in the verification path).
- The contract a ticket references resolves to a **specific, immutable spec
  version** (e.g. content hash / version pin), not a mutable "latest" endpoint.
- A ticket that references an **unknown or unpinned** contract version is
  **rejected**, not silently fetched.
- No verification-time code is loaded from the ticket or the publisher; the
  verification algorithm is fixed and local. Tickets are **data, not code**.

### Explicitly out of scope for this item

- Threshold (*m*-of-*n*) mechanics — unchanged here; counted signatures against a
  known roster, not a membership proof.
- Any change to how contracts are authored or published; this item only changes
  the **verification-time dependency** from live service to pinned standard.

---

## Later / roadmap (not scoped now)

- **Algorithm agility with sunset dates.** If tickets must stay verifiable across
  long time gaps, maintain a registry of accepted `(algorithm, params, sunset)`
  so an old ticket does not become unverifiable when the default moves. Only worth
  pursuing if long-lived validity is in scope — deferred until then.
