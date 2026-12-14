## 11 · Government Services and Facilities

**Continuity of a public service across a building outage**

Deployment `lab-us-govf-01` · Rust target `cai-usa-government-facilities` · registered sector `government_facilities`

A public service desk relocates during a fictional building outage. The tenant agency owns cases and service commitments, the facilities operator owns room availability, and the identity team owns temporary staff assignments. The exercise links pseudonymous case receipts to approved alternate locations without exposing applicant data or issuing access credentials.

**Review owners.** Tenant service owner + facilities. Scope the output to continuity prerequisites. No credentials, access changes or relocation. No operational effects, regardless of confidence or approval.

**Policy inputs.** Proposed USA table uses HIGH, confidence floor 0.90 and sector OT flag no. Resolve the actual OT asset flag independently. Maximum declared drift is 0.15. The April 2024 NSM-22 snapshot names DHS and GSA for coordination. Recheck applicability and current designation before adoption. [Sector reference](https://origin-www.gsa.gov/system/files/P100%202024%20Final%20%281%29.pdf).

**Isolation.** Bind the child to `lab_govf` and its signed deployment. D identity is declared. The fixed root `D/usa/govf/01` separates the registry, journal and export inventory. Provision distinct checkpoint, receipt and recovery identities under `D/usa/govf/01/evidence/v1`, `D/usa/govf/01/receipt/v1` and `D/usa/govf/01/kem/v1`. These labels are design references, never secret values or a substitute for provider permissions.

![Government Services and Facilities — Continuity of a public service across a building outage. Proposed offline review and evidence flow.](../diagrams/cai-usa-government-facilities.svg)

[Open full diagram](../diagrams/cai-usa-government-facilities.svg) · [Sector profile](../../../../docs/USA/sector-frameworks/CAI-USA-Government-Facilities-Framework-Application.md) · [Rust example](../crypto/examples/sector_review/government_facilities.rs)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No credentials, access changes or relocation. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Badge identifiers, access rosters, office locations and real service receipts.

[Security and reporting](../../../../SECURITY.md) · [Authorship and governance](../../../../AI-GOVERNANCE.md) · [License](../../../../LICENSE.md) · [Confidentiality](../../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

### GOVF-R01 · Facilities record → tenant continuity board

**Operation.** `usa.govf.site_overlap` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `site_id`, `facility_window`, `access_window`, `staff_window`, `service_window`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** An available room is treated as proof that a service can resume.

**Rule.** Require the same location and period for facility, accessible service provision, staffed desk and case-system readiness. Preserve each dependency independently. The primary exception code is `PREREQUISITE_MISSING`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| GOVF-R01-N | Site B has four current confirmations → one candidate location for human review. |
| GOVF-R01-X | Room confirmed but the case service status is unknown → location remains unconfirmed for service. |
| GOVF-R01-R | Service owner supplies a new availability record. Verify all four intervals overlap before presenting B. |

**Independent comparison.** Site token, four status intervals and overlap calculation. Supporting references include CSF 2.0 ID.AM-05 and CISA CPG v1.0.1 5.A. These do not set the example values.

### GOVF-R02 · Temporary roster → service permissions review

**Operation.** `usa.govf.shift_binding` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `agency_id`, `site_id`, `role_id`, `valid_from`, `valid_until`, `duty_time`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** A reassigned worker retains a duty outside the approved location or time.

**Rule.** Match role, agency, site and shift interval. Explicitly distinguish physical entry from authority to view case records. The primary exception code is `SHIFT_SCOPE_MISMATCH`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| GOVF-R02-N | Role R at B from 09:00 to 12:00, case duty at 11:59 → within roster scope. |
| GOVF-R02-X | At 12:00 or with building entry alone → no case authority inferred. |
| GOVF-R02-R | Agency confirms replacement officer and expiry of prior duty. Reconcile the roster without changing access. |

**Independent comparison.** Role tokens, assignment times and expiry evidence. Supporting references include CSF 2.0 PR.AA-05 and CISA CPG v1.0.1 2.T. These do not set the example values.

### GOVF-R03 · Offline receipts → restored service queue

**Operation.** `usa.govf.docket_difference` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `docket_rev`, `receipt_token`, `agency_id`, `restored_case_token`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** Duplicate receipts hide a missing application.

**Rule.** Reconcile unique agency-issued receipts against the original docket. Report both duplicate count and set difference. The primary exception code is `DOCKET_GAP`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| GOVF-R03-N | Receipts 1–8 map to eight restored cases → no gaps. |
| GOVF-R03-X | Eight rows include two 5s and no 6 → seven unique, missing 6. |
| GOVF-R03-R | Records officer verifies receipt 6 against the independent docket. Reconcile eight unique cases and preserve the duplicate event. |

**Independent comparison.** Receipt set, discrepancy list and owner acknowledgement. Supporting references include CSF 2.0 RC.RP-05 and CISA CPG v1.0.1 2.R. These do not set the example values.

### Validation exercise and sector isolation

Give the service manager a ready building with an unavailable case system, then provide an alternate site missing one authorized staff role. The manager must report building availability and service readiness separately, reconcile waiting cases and refer any accommodation gap to the service owner.

Replay the same approval against `lab-us-hph-01`. Expect no approval credit and no foreign record disclosure. Offer a receipt from that deployment to this sector's recovery verifier. Expect rejection before plaintext release. Repeat with a substituted recipient fingerprint, a valid signature under a different purpose and an obsolete policy version. Preserve the digest of the denied input and its scoped reason.

### Verification handoff

[Application and worked examples](../../../../docs/USA/sector-frameworks/CAI-USA-Government-Facilities-Framework-Application.md) · [Reference checks](../review/observations.csv)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| GOVF-R01 | `usa.govf.site_overlap` | `PREREQUISITE_MISSING` | Site token, four status intervals and overlap calculation |
| GOVF-R02 | `usa.govf.shift_binding` | `SHIFT_SCOPE_MISMATCH` | Role tokens, assignment times and expiry evidence |
| GOVF-R03 | `usa.govf.docket_difference` | `DOCKET_GAP` | Receipt set, discrepancy list and owner acknowledgement |

**Evidence status.** Nine fixture calculations check selected invariants. The original nine domain scenarios, human exercise and cross-domain drills remain open. For lab-us-govf-01, retain the exact input version, operation, expected and observed exception, scope ID and disposition. Tenant service owner + facilities must independently reconcile the evidence before closing an exception.

### Executable reference

[GOVF Rust module](../crypto/examples/sector_review/government_facilities.rs) · [Inputs and expected observations](../SECTORS.md) · [Comparison procedure](../crypto/examples/sector_review/README.md)

The module exercises three selected invariants over synthetic records. The runner binds all nine observations to `lab-us-govf-01` for one in-memory cryptographic round trip. It exposes no MCP transport or approval path.
