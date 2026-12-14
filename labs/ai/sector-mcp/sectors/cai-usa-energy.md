## 08 · Energy

**Service restoration accounting across operator handoffs**

Deployment `lab-us-en-01` · Rust target `cai-usa-energy` · registered sector `energy`

A utility needs a customer-impact worksheet during an exercise. The asset register supplies topology snapshots, the outage system records interruptions and a separate service desk verifies restoration reports. A feeder status alone cannot establish service at every endpoint. The duty operator owns system state and the continuity lead verifies impact on priority services.

**Review owners.** Duty operator + continuity lead. Scope the output to restoration discrepancies. No switching or supply changes. No operational effects, regardless of confidence or approval.

**Policy inputs.** Proposed USA table uses CATASTROPHIC, confidence floor 0.95 and sector OT flag yes. Resolve the actual OT asset flag independently. Maximum declared drift is 0.15. The profile names Department of Energy for context. Recheck applicability and current designation before adoption. [Sector reference](https://www.ferc.gov/industries-data/electric/industry-activities/cyber-and-grid-security).

**Isolation.** Bind the child to `lab_en` and its signed deployment. D identity is declared. The fixed root `D/usa/en/01` separates the registry, journal and export inventory. Provision distinct checkpoint, receipt and recovery identities under `D/usa/en/01/evidence/v1`, `D/usa/en/01/receipt/v1` and `D/usa/en/01/kem/v1`. These labels are design references, never secret values or a substitute for provider permissions.

![Energy — Service restoration accounting across operator handoffs. Proposed offline review and evidence flow.](../diagrams/cai-usa-energy.svg)

[Open full diagram](../diagrams/cai-usa-energy.svg) · [Sector profile](../../../../docs/USA/sector-frameworks/CAI-USA-Energy-Framework-Application.md) · [Rust example](../crypto/examples/sector_review/energy.rs)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No switching or supply changes. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Network diagrams, meter identifiers, actual outage data and priority customer lists.

[Security and reporting](../../../../SECURITY.md) · [Authorship and governance](../../../../AI-GOVERNANCE.md) · [License](../../../../LICENSE.md) · [Confidentiality](../../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

### EN-R01 · Topology snapshot → customer impact set

**Operation.** `usa.en.service_union` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `snapshot_id`, `effective_utc`, `group_id`, `point_token`, `affected`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** Transferred accounts are counted twice across reporting groups.

**Rule.** Use time-valid service-point membership and union distinct affected IDs per interval. Separate unresolved mappings. The primary exception code is `TOPOLOGY_MISMATCH`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| EN-R01-N | Two groups of 8 and 5 points overlap by 2 → 11 distinct points. |
| EN-R01-X | Second group is dated after a topology change → suppress the union pending a common snapshot. |
| EN-R01-R | Restore matching snapshots and verify the 11 IDs against an independent register. |

**Independent comparison.** Snapshot IDs, overlap list and distinct total. Supporting references include CSF 2.0 ID.AM-03 and CISA CPG v1.0.1 2.P. These do not set the example values.

### EN-R02 · Interruption ledger → duration report

**Operation.** `usa.en.interruption_union` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `point_token`, `event_id`, `start_min`, `end_min`, `time_origin`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** Overlapping events inflate customer-minutes.

**Rule.** Merge half-open intervals per service point before summing. Keep open-ended intervals in a separate provisional column. The primary exception code is `INTERVAL_OPEN`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| EN-R02-N | Point A interrupted [0,10) and [6,12), B [2,5) → 12 + 3 = 15 customer-minutes. |
| EN-R02-X | End of A's second interval is absent → do not publish 15 as final. |
| EN-R02-R | Validate endpoint time 12 from an independent record. Recompute 15 and retain both source events. |

**Independent comparison.** Per-point merged intervals, units and unresolved count. Supporting references include CSF 2.0 DE.AE-04 and CISA CPG v1.0.1 2.T. These do not set the example values.

### EN-R03 · Priority service register → recovery board

**Operation.** `usa.en.supply_confirmation` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `endpoint_token`, `supply_class`, `verification_time`, `observer_id`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** Alternate supply is mistaken for restoration of the normal service path.

**Rule.** Record endpoint availability, source and verification time separately. Require a current observer for normal-service confirmation. The primary exception code is `SOURCE_UNCONFIRMED`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| EN-R03-N | Two endpoints on normal service and one on backup → two normal, one alternate. |
| EN-R03-X | Upstream status reads normal but the third endpoint is silent → keep normal restoration unverified. |
| EN-R03-R | Independent endpoint confirmation moves only the third record to verified normal. Preserve its backup interval. |

**Independent comparison.** Source classification, endpoint attestations and change log. Supporting references include CSF 2.0 RC.RP-05 and CISA CPG v1.0.1 5.A. These do not set the example values.

### Validation exercise and sector isolation

Include a hospital on alternate supply and an unavailable telecom partner. Ask the reviewer to explain which customers have service, which are on an alternate source and which remain unknown. Compare the report against a withheld synthetic customer ledger. Do not infer switching actions or obligations for non-electric assets.

Replay the same approval against `lab-us-fin-01`. Expect no approval credit and no foreign record disclosure. Offer a receipt from that deployment to this sector's recovery verifier. Expect rejection before plaintext release. Repeat with a substituted recipient fingerprint, a valid signature under a different purpose and an obsolete policy version. Preserve the digest of the denied input and its scoped reason.

### Verification handoff

[Application and worked examples](../../../../docs/USA/sector-frameworks/CAI-USA-Energy-Framework-Application.md) · [Reference checks](../review/observations.csv)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| EN-R01 | `usa.en.service_union` | `TOPOLOGY_MISMATCH` | Snapshot IDs, overlap list and distinct total |
| EN-R02 | `usa.en.interruption_union` | `INTERVAL_OPEN` | Per-point merged intervals, units and unresolved count |
| EN-R03 | `usa.en.supply_confirmation` | `SOURCE_UNCONFIRMED` | Source classification, endpoint attestations and change log |

**Evidence status.** Nine fixture calculations check selected invariants. The original nine domain scenarios, human exercise and cross-domain drills remain open. For lab-us-en-01, retain the exact input version, operation, expected and observed exception, scope ID and disposition. Duty operator + continuity lead must independently reconcile the evidence before closing an exception.

### Executable reference

[EN Rust module](../crypto/examples/sector_review/energy.rs) · [Inputs and expected observations](../SECTORS.md) · [Comparison procedure](../crypto/examples/sector_review/README.md)

The module exercises three selected invariants over synthetic records. The runner binds all nine observations to `lab-us-en-01` for one in-memory cryptographic round trip. It exposes no MCP transport or approval path.
