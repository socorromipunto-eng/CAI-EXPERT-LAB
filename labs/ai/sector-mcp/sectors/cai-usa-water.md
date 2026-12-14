## 16 · Water and Wastewater Systems

**Traceable sampling and continuity across two utility services**

Deployment `lab-us-water-01` · Rust target `cai-usa-water` · registered sector `water`

A utility needs to decide which records belong in a drinking-water review and which belong in a wastewater maintenance report. The sampling plan, laboratory interface, service registry and field-work system have distinct owners. The quality lead evaluates sample provenance. The duty operator verifies service continuity. No water-quality conclusion or process instruction follows from the worksheet.

**Review owners.** Sampling lead + field supervisor. Scope the output to service-specific evidence gaps. No dosing or water-quality clearance. No operational effects, regardless of confidence or approval.

**Policy inputs.** Proposed USA table uses CATASTROPHIC, confidence floor 0.95 and sector OT flag yes. Resolve the actual OT asset flag independently. Maximum declared drift is 0.15. The profile names Environmental Protection Agency for context. Recheck applicability and current designation before adoption. [Sector reference](https://www.epa.gov/waterresilience/awia-section-2013).

**Isolation.** Bind the child to `lab_water` and its signed deployment. D identity is declared. The fixed root `D/usa/water/01` separates the registry, journal and export inventory. Provision distinct checkpoint, receipt and recovery identities under `D/usa/water/01/evidence/v1`, `D/usa/water/01/receipt/v1` and `D/usa/water/01/kem/v1`. These labels are design references, never secret values or a substitute for provider permissions.

![Water and Wastewater Systems — Traceable sampling and continuity across two utility services. Proposed offline review and evidence flow.](../diagrams/cai-usa-water.svg)

[Open full diagram](../diagrams/cai-usa-water.svg) · [Sector profile](../../../../docs/USA/sector-frameworks/CAI-USA-Water-Framework-Application.md) · [Rust example](../crypto/examples/sector_review/water.rs)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No dosing or water-quality clearance. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Utility maps, sampling locations, measured quality values and live service orders.

[Security and reporting](../../../../SECURITY.md) · [Authorship and governance](../../../../AI-GOVERNANCE.md) · [License](../../../../LICENSE.md) · [Confidentiality](../../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

### WATER-R01 · Sampling calendar → chain of custody

**Operation.** `usa.water.service_accession` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `utility_id`, `service`, `station_id`, `window_id`, `accession_token`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** A wastewater station satisfies a drinking-water task by local ID alone.

**Rule.** Match service type, utility, station, planned window and accession. Count each planned task at most once. The primary exception code is `SERVICE_MISMATCH`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| WATER-R01-N | Four drinking-water tasks and four valid distinct accessions → 4/4 accounted for. |
| WATER-R01-X | One accession is for a wastewater station with the same number → 3/4 drinking-water tasks, one separate record. |
| WATER-R01-R | Custodian supplies the missing accession or records an explicit missed task. A later collection cannot erase a historical gap. |

**Independent comparison.** Plan version, service-qualified IDs and custody exception. Supporting references include CSF 2.0 ID.AM-07 and CISA CPG v1.0.1 2.T. These do not set the example values.

### WATER-R02 · Laboratory export → amended observation view

**Operation.** `usa.water.qualifier_match` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `sample_id`, `analyte`, `basis`, `units`, `qualifier`, `revision`, `magnitude`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** A unit change is mistaken for a thousandfold trend.

**Rule.** Require the same analyte, reporting basis, sample and approved conversion. Preserve qualifiers such as below reporting limit. The primary exception code is `QUALIFIER_CONFLICT`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| WATER-R02-N | Synthetic 0.5 mg/L and 500 µg/L for the same record → equivalent magnitude, one observation. |
| WATER-R02-X | The second value is qualified as less than 500 µg/L → do not treat it as equality or a measured zero. |
| WATER-R02-R | Lab supplies amended qualifier and revision chain. Show the applicable bound or confirmed value without inferring safety. |

**Independent comparison.** Original units, conversion factor, qualifier and amendment ID. Supporting references include CSF 2.0 DE.AE-02 and CISA CPG v1.0.1 2.U. These do not set the example values.

### WATER-R03 · Maintenance closure → service continuity report

**Operation.** `usa.water.field_confirmation` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `area_id`, `order_id`, `completion_time`, `observation_time`, `observer`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** Ticket closure is conflated with restored service.

**Rule.** Require independent verification for each affected service area and record whether the evidence predates completion. The primary exception code is `PREMATURE_CONFIRMATION`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| WATER-R03-N | Three closed work orders with three later field attestations → 3/3 supported. |
| WATER-R03-X | One attestation predates completion → 2/3 supported, one unresolved area. |
| WATER-R03-R | Field supervisor adds a new time-valid record. Compare all three area IDs with the original scope before closure. |

**Independent comparison.** Completion timeline, field attestation IDs and area coverage. Supporting references include CSF 2.0 RC.RP-05 and CISA CPG v1.0.1 5.A. These do not set the example values.

### Validation exercise and sector isolation

Simulate a network outage that delays uploads from two teams using the same local station number. Give the reviewer a laboratory amendment and a work order closed administratively. Require separate lists of missed samples, changed results and locations lacking independent restoration evidence. Keep manual reporting available.

Replay the same approval against `lab-us-chem-01`. Expect no approval credit and no foreign record disclosure. Offer a receipt from that deployment to this sector's recovery verifier. Expect rejection before plaintext release. Repeat with a substituted recipient fingerprint, a valid signature under a different purpose and an obsolete policy version. Preserve the digest of the denied input and its scoped reason.

### Verification handoff

[Application and worked examples](../../../../docs/USA/sector-frameworks/CAI-USA-Water-Framework-Application.md) · [Reference checks](../review/observations.csv)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| WATER-R01 | `usa.water.service_accession` | `SERVICE_MISMATCH` | Plan version, service-qualified IDs and custody exception |
| WATER-R02 | `usa.water.qualifier_match` | `QUALIFIER_CONFLICT` | Original units, conversion factor, qualifier and amendment ID |
| WATER-R03 | `usa.water.field_confirmation` | `PREMATURE_CONFIRMATION` | Completion timeline, field attestation IDs and area coverage |

**Evidence status.** Nine fixture calculations check selected invariants. The original nine domain scenarios, human exercise and cross-domain drills remain open. For lab-us-water-01, retain the exact input version, operation, expected and observed exception, scope ID and disposition. Sampling lead + field supervisor must independently reconcile the evidence before closing an exception.

### Executable reference

[WATER Rust module](../crypto/examples/sector_review/water.rs) · [Inputs and expected observations](../SECTORS.md) · [Comparison procedure](../crypto/examples/sector_review/README.md)

The module exercises three selected invariants over synthetic records. The runner binds all nine observations to `lab-us-water-01` for one in-memory cryptographic round trip. It exposes no MCP transport or approval path.
