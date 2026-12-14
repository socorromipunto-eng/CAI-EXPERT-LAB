## 02 · Commercial Facilities

**Venue occupancy reconciliation during a tenant event**

Deployment `lab-us-cf-01` · Rust target `cai-usa-commercial-facilities` · registered sector `commercial_facilities`

A mixed-use venue needs a zone-level discrepancy report during a simulated event handover. Ticket validation, tenant counters and facilities maintenance report different populations. Separate public admissions from staff, repeat scans and people already present. The venue duty manager decides how to investigate. Only the event safety lead can accept a continuity plan.

**Review owners.** Venue duty lead + facilities. Scope the output to occupancy discrepancies. No locks, egress or HVAC commands. No operational effects, regardless of confidence or approval.

**Policy inputs.** Proposed USA table uses MODERATE, confidence floor 0.80 and sector OT flag no. Resolve the actual OT asset flag independently. Maximum declared drift is 0.15. The profile names CISA (DHS) for context. Recheck applicability and current designation before adoption. [Sector reference](https://www.cisa.gov/sites/default/files/2023-04/nipp-ssp-commercial-facilities-2015-508.pdf#page=12).

**Isolation.** Bind the child to `lab_cf` and its signed deployment. D identity is declared. The fixed root `D/usa/cf/01` separates the registry, journal and export inventory. Provision distinct checkpoint, receipt and recovery identities under `D/usa/cf/01/evidence/v1`, `D/usa/cf/01/receipt/v1` and `D/usa/cf/01/kem/v1`. These labels are design references, never secret values or a substitute for provider permissions.

![Commercial Facilities — Venue occupancy reconciliation during a tenant event. Proposed offline review and evidence flow.](../diagrams/cai-usa-commercial-facilities.svg)

[Open full diagram](../diagrams/cai-usa-commercial-facilities.svg) · [Sector profile](../../../../docs/USA/sector-frameworks/CAI-USA-Commercial-Facilities-Framework-Application.md) · [Rust example](../crypto/examples/sector_review/commercial_facilities.rs)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No locks, egress or HVAC commands. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Floor plans, entry credentials, tenant identities and live occupancy traces.

[Security and reporting](../../../../SECURITY.md) · [Authorship and governance](../../../../AI-GOVERNANCE.md) · [License](../../../../LICENSE.md) · [Confidentiality](../../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

### CF-R01 · Ticketing feed → admissions ledger

**Operation.** `usa.cf.admission_balance` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `event_id`, `reader_id`, `tx_id`, `direction`, `opening_count`, `window_id`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** Retries inflate attendance and disguise missing exits.

**Rule.** Deduplicate on event, reader and transaction. Reconcile opening population plus unique entries minus exits for one count window. The primary exception code is `SCAN_DIRECTION_CONFLICT`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| CF-R01-N | Opening 30, 12 distinct entries, 4 exits → provisional count 38. |
| CF-R01-X | A thirteenth entry repeats an ID with a different direction → flag conflict and withhold the total. |
| CF-R01-R | Vendor confirms the original direction with a correction ID. Replay yields 38 once. |

**Independent comparison.** Count window, conflicting IDs and recomputation. Supporting references include CSF 2.0 DE.AE-03 and CISA CPG v1.0.1 2.T. These do not set the example values.

### CF-R02 · Tenant floor map → building dashboard

**Operation.** `usa.cf.zone_coverage` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `layout_rev`, `zone_id`, `counter_id`, `effective_from`, `coverage`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** A movable partition changes room names without updating counter coverage.

**Rule.** Use effective layout version and a one-to-one counter-to-zone assignment. Detect unmapped and multiply assigned counters. The primary exception code is `COUNTER_OVERLAP`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| CF-R02-N | Layout L2 maps C1 and C2 to two distinct rooms → two rooms accounted for. |
| CF-R02-X | L3 lists C2 under both rooms → suppress combined estimate, identify C2. |
| CF-R02-R | Facilities supplies an effective map and independent walkthrough record. Restart the interval at the layout change. |

**Independent comparison.** Map versions, coverage exceptions and walkthrough ID. Supporting references include CSF 2.0 ID.AM-03 and CISA CPG v1.0.1 1.A. These do not set the example values.

### CF-R03 · Contractor calendar → maintenance review

**Operation.** `usa.cf.event_overlap` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `work_id`, `zone_id`, `start_utc`, `end_utc`, `event_rev`, `buffer_min`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** A service window overlaps a public event even though its request was approved previously.

**Rule.** Intersect work scope and revised event interval in local civil time with explicit offset. Protect occupied zones from automatic changes. The primary exception code is `OCCUPIED_WINDOW`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| CF-R03-N | Work in Z1 ends 17:00 and event starts 17:00 with no required buffer in the fixture → zero overlap. |
| CF-R03-X | Event moves to 16:45 → report 15 minutes of overlap and request joint review. |
| CF-R03-R | Revised work ticket outside the event window permits review by both parties. No building action follows. |

**Independent comparison.** Offset, zone intersection, revised schedule and acknowledgements. Supporting references include CSF 2.0 GV.SC-07 and CISA CPG v1.0.1 1.I. These do not set the example values.

### Validation exercise and sector isolation

Give the duty manager a ticket vendor outage while facilities staff report a partition change. The team must identify the affected zone and unread interval, keep independent life-safety procedures available and avoid representing a computed total as clearance. Reconcile with an independent manual count before closing the exercise.

Replay the same approval against `lab-us-comms-01`. Expect no approval credit and no foreign record disclosure. Offer a receipt from that deployment to this sector's recovery verifier. Expect rejection before plaintext release. Repeat with a substituted recipient fingerprint, a valid signature under a different purpose and an obsolete policy version. Preserve the digest of the denied input and its scoped reason.

### Verification handoff

[Application and worked examples](../../../../docs/USA/sector-frameworks/CAI-USA-Commercial-Facilities-Framework-Application.md) · [Reference checks](../review/observations.csv)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| CF-R01 | `usa.cf.admission_balance` | `SCAN_DIRECTION_CONFLICT` | Count window, conflicting IDs and recomputation |
| CF-R02 | `usa.cf.zone_coverage` | `COUNTER_OVERLAP` | Map versions, coverage exceptions and walkthrough ID |
| CF-R03 | `usa.cf.event_overlap` | `OCCUPIED_WINDOW` | Offset, zone intersection, revised schedule and acknowledgements |

**Evidence status.** Nine fixture calculations check selected invariants. The original nine domain scenarios, human exercise and cross-domain drills remain open. For lab-us-cf-01, retain the exact input version, operation, expected and observed exception, scope ID and disposition. Venue duty lead + facilities must independently reconcile the evidence before closing an exception.

### Executable reference

[CF Rust module](../crypto/examples/sector_review/commercial_facilities.rs) · [Inputs and expected observations](../SECTORS.md) · [Comparison procedure](../crypto/examples/sector_review/README.md)

The module exercises three selected invariants over synthetic records. The runner binds all nine observations to `lab-us-cf-01` for one in-memory cryptographic round trip. It exposes no MCP transport or approval path.
