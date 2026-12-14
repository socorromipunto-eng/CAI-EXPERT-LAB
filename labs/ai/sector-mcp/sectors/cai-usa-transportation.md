## 15 · Transportation Systems

**Passenger continuity across an intermodal transfer**

Deployment `lab-us-trans-01` · Rust target `cai-usa-transportation` · registered sector `transportation`

A passenger-information team needs to reconcile a rail delay with an accessible bus connection and a terminal notice. Operator schedules, passenger assistance rosters and status feeds are distinct systems. The modal controller owns movement decisions. The passenger service lead may review an advisory but cannot infer permission to move a vehicle. Aviation remains a transport mode with separate authority.

**Review owners.** Passenger services + modal reviewer. Scope the output to transfer feasibility exceptions. No movement commands or public notices. No operational effects, regardless of confidence or approval.

**Policy inputs.** Proposed USA table uses CATASTROPHIC, confidence floor 0.95 and sector OT flag yes. Resolve the actual OT asset flag independently. Maximum declared drift is 0.15. The April 2024 NSM-22 snapshot names DHS and DOT for coordination. Recheck applicability and current designation before adoption. [Sector reference](https://www.tsa.gov/sites/default/files/tsa-security-directive-1580_82-2022-01d-and-memo-508c.pdf).

**Isolation.** Bind the child to `lab_trans` and its signed deployment. D identity is declared. The fixed root `D/usa/trans/01` separates the registry, journal and export inventory. Provision distinct checkpoint, receipt and recovery identities under `D/usa/trans/01/evidence/v1`, `D/usa/trans/01/receipt/v1` and `D/usa/trans/01/kem/v1`. These labels are design references, never secret values or a substitute for provider permissions.

![Transportation Systems — Passenger continuity across an intermodal transfer. Proposed offline review and evidence flow.](../diagrams/cai-usa-transportation.svg)

[Open full diagram](../diagrams/cai-usa-transportation.svg) · [Sector profile](../../../../docs/USA/sector-frameworks/CAI-USA-Transportation-Framework-Application.md) · [Rust example](../crypto/examples/sector_review/transportation.rs)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No movement commands or public notices. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Passenger names, accessibility details, operational routes and vehicle positions.

[Security and reporting](../../../../SECURITY.md) · [Authorship and governance](../../../../AI-GOVERNANCE.md) · [License](../../../../LICENSE.md) · [Confidentiality](../../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

### TRANS-R01 · Operator timetable → journey correlation

**Operation.** `usa.trans.journey_interval` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `operator_token`, `mode`, `service_day`, `journey_token`, `time_with_offset`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** Service numbers collide across modes and service days.

**Rule.** Use operator, mode, service day, journey ID and offset-aware timestamps. Keep ambiguous local times unresolved. The primary exception code is `OFFSET_UNRESOLVED`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| TRANS-R01-N | Rail 12 arrives 23:55 UTC, bus 12 leaves 00:10 next day → two journeys and 15 minutes. |
| TRANS-R01-X | A repeated local 01:10 has no offset → withhold connection interval. |
| TRANS-R01-R | Operator provides explicit UTC times. Recompute the interval from source times, preserving both service days. |

**Independent comparison.** Journey keys, time offsets and interval calculation. Supporting references include CSF 2.0 DE.AE-03 and CISA CPG v1.0.1 2.T. These do not set the example values.

### TRANS-R02 · Assistance roster → transfer assessment

**Operation.** `usa.trans.transfer_margin` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `itinerary_id`, `available_min`, `walking_min`, `assistance_min`, `confirmed`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** A published connection ignores time required by the agreed assistance plan.

**Rule.** Compare available minutes with the synthetic walking and assistance allowance and require a separately confirmed resource. The primary exception code is `MARGIN_INSUFFICIENT`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| TRANS-R02-N | 15 minutes available, 6 walking plus 7 assistance and confirmed resource → margin +2 minutes. |
| TRANS-R02-X | Arrival slips by 4 minutes → 11 available, margin −2, flag review even if a prior notice said feasible. |
| TRANS-R02-R | New itinerary with 18 available and confirmed assistance → +5, replace the advisory version only. |

**Independent comparison.** Plan version, component minutes, resource confirmation and margin. Supporting references include CSF 2.0 DE.AE-04 and CISA CPG v1.0.1 1.I. These do not set the example values.

### TRANS-R03 · Operator bulletin → passenger channel

**Operation.** `usa.trans.notice_alignment` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `notice_id`, `revision`, `channel_id`, `ack_rev`, `text_hash`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** A cancellation notice survives correction on one distribution channel.

**Rule.** Require matching revision, validity and receiving acknowledgement per channel. Distinguish delivery from approval. The primary exception code is `STALE_CHANNEL`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| TRANS-R03-N | Three simulated channels acknowledge notice 8 → 3/3 aligned. |
| TRANS-R03-X | One channel still displays 7 → 2/3, identify the stale channel and hold consistency claim. |
| TRANS-R03-R | Channel reports 8, reviewer compares text digest and records 3/3. Zero public notices sent. |

**Independent comparison.** Channel receipts, revision digests and manual comparison. Supporting references include CSF 2.0 RC.CO-03 and CISA CPG v1.0.1 5.A. These do not set the example values.

### Validation exercise and sector isolation

Ask staff to resolve a transfer spanning midnight and a repeated local hour. Supply a valid train arrival with an unconfirmed accessibility service and an obsolete terminal notice. Require a precise explanation of the blocked connection and a separately reviewed corrected passenger brief. Never generate movement instructions.

Replay the same approval against `lab-us-water-01`. Expect no approval credit and no foreign record disclosure. Offer a receipt from that deployment to this sector's recovery verifier. Expect rejection before plaintext release. Repeat with a substituted recipient fingerprint, a valid signature under a different purpose and an obsolete policy version. Preserve the digest of the denied input and its scoped reason.

### Verification handoff

[Application and worked examples](../../../../docs/USA/sector-frameworks/CAI-USA-Transportation-Framework-Application.md) · [Reference checks](../review/observations.csv)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| TRANS-R01 | `usa.trans.journey_interval` | `OFFSET_UNRESOLVED` | Journey keys, time offsets and interval calculation |
| TRANS-R02 | `usa.trans.transfer_margin` | `MARGIN_INSUFFICIENT` | Plan version, component minutes, resource confirmation and margin |
| TRANS-R03 | `usa.trans.notice_alignment` | `STALE_CHANNEL` | Channel receipts, revision digests and manual comparison |

**Evidence status.** Nine fixture calculations check selected invariants. The original nine domain scenarios, human exercise and cross-domain drills remain open. For lab-us-trans-01, retain the exact input version, operation, expected and observed exception, scope ID and disposition. Passenger services + modal reviewer must independently reconcile the evidence before closing an exception.

### Executable reference

[TRANS Rust module](../crypto/examples/sector_review/transportation.rs) · [Inputs and expected observations](../SECTORS.md) · [Comparison procedure](../crypto/examples/sector_review/README.md)

The module exercises three selected invariants over synthetic records. The runner binds all nine observations to `lab-us-trans-01` for one in-memory cryptographic round trip. It exposes no MCP transport or approval path.
