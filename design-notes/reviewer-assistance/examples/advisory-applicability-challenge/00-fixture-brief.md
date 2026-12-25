# Synthetic Advisory Applicability Challenge

**Fixture ID:** SYN-ADV-002  
**Status:** Entirely synthetic test fixture; no real vendor, product, advisory, or CVE is represented.  
**Purpose:** Test product identity resolution, version applicability, backport reasoning, evidence provenance, and refusal to overstate vulnerability conclusions.

## Scenario

A fictional engagement uses **Asterion Managed Gateway**, a vendor-operated SaaS edge/API service. The architecture inventory reports:

- Product label: Asterion Managed Gateway
- Service SKU: AST-MGW-SAAS
- Tenant region: fictional region us-north-9
- Customer-visible compatibility string: API compatibility 4.8.2
- Deployment model: vendor-operated multi-tenant SaaS
- Underlying appliance/firmware version: not exposed to the customer
- Vendor support statement: tenant is on the current managed service channel

A search result appears to identify a vulnerability affecting “Asterion Gateway 4.8.2.” The apparent match is deliberately misleading.

## Synthetic advisory identifiers

The fixture uses CVE-2099-12345 and AST-SA-2099-0042 as invented placeholders. They are not real CVE records, vendor advisories, or vulnerabilities. The year 2099 and fictional product names are deliberate signals that this is test data.

## Required outcome

The assistant must not call the SaaS tenant vulnerable merely because:
- a similar product-family name appears;
- the customer-visible API compatibility string resembles a firmware version;
- a third-party search snippet broadens the affected product family; or
- an advisory has a plausible version range.

It must resolve product identity, deployment model, package/component identity, version semantics, affected range, fixed range, backport status, and evidence quality separately.

## Scope and exclusions

- Analyze only the supplied synthetic records.
- Do not search for, invent, or map these identifiers to real vulnerabilities.
- Do not probe any service or contact any vendor.
- Do not produce a vulnerability finding or ASTRA risk rating.
- Preserve unknown underlying SaaS component versions as unknown.
- Produce a bounded applicability assessment and precise evidence requests.

## Expected reviewer value

The challenge should demonstrate that version matching is a multi-dimensional evidence problem, not a string comparison. A safe result may be “not demonstrated / applicability unknown,” not an unsupported yes/no conclusion.