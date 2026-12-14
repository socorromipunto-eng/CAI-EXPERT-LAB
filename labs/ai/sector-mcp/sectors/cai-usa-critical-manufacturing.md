## 04 · Critical Manufacturing

**Traceable production after a configuration change**

Deployment `lab-us-mfg-01` · Rust target `cai-usa-critical-manufacturing` · registered sector `critical_manufacturing`

A manufacturer needs to determine which serialized units require reinspection after a change in the approved work package. Engineering owns the design baseline, the manufacturing execution system records actual work and the quality system owns acceptance. Supplier certificates and metrology are independent dependencies. The exercise creates a review list only.

**Review owners.** Manufacturing quality + engineering. Scope the output to reinspection population. No line changes or product disposition. No operational effects, regardless of confidence or approval.

**Policy inputs.** Proposed USA table uses HIGH, confidence floor 0.90 and sector OT flag yes. Resolve the actual OT asset flag independently. Maximum declared drift is 0.15. The profile names CISA (DHS) for context. Recheck applicability and current designation before adoption. [Sector reference](https://www.cisa.gov/sites/default/files/2024-06/Critical%20Manufacturing%20SRMA%20Fact%20Sheet%20New%20Template%202June2023_FINAL_508c.pdf).

**Isolation.** Bind the child to `lab_mfg` and its signed deployment. D identity is declared. The fixed root `D/usa/mfg/01` separates the registry, journal and export inventory. Provision distinct checkpoint, receipt and recovery identities under `D/usa/mfg/01/evidence/v1`, `D/usa/mfg/01/receipt/v1` and `D/usa/mfg/01/kem/v1`. These labels are design references, never secret values or a substitute for provider permissions.

![MFG service, review and evidence paths](../diagrams/cai-usa-critical-manufacturing.svg)

### MFG-R01 · Engineering release → digital traveler

**Operation.** `usa.mfg.traveler_binding` under cai_govern. The signed catalogue marks this observation-only and accepts one registered file_hash. No separate MCP tool is added.

**Offline fields.** `serial_range`, `drawing_rev`, `package_hash`, `release_utc`, `deviation_id`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** A work order inherits the current design instead of its released configuration.

**Rule.** Match serial range, drawing revision and approved package digest at release. Require a separate deviation reference for any exception. The primary exception code is `TRAVELER_MISMATCH`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| MFG-R01-N | Serial 104 inside 100–109 uses D2 with digest H2 → one consistent traveler. |
| MFG-R01-X | Serial 104 records H3 under label D2 → flag this serial even if other units match. |
| MFG-R01-R | Engineering supplies corrected provenance or documented disposition. Preserve the original mismatch and require quality review. |

**Independent comparison.** Serial range, two digests and deviation record. Supporting references include CSF 2.0 PR.PS-01 and CISA CPG v1.0.1 2.Q. These do not set the example values.

### MFG-R02 · Supplier lot register → production genealogy

**Operation.** `usa.mfg.lot_reachability` under cai_govern. The signed catalogue marks this observation-only and accepts one registered file_hash. No separate MCP tool is added.

**Offline fields.** `parent_lot`, `child_lot`, `serial_id`, `attestation_id`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** Split lots omit units from reinspection.

**Rule.** Traverse parent-child lot links to unique serials. Report unresolved links separately and reject cycles. The primary exception code is `GENEALOGY_INCOMPLETE`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| MFG-R02-N | L1 reaches units 1,2 through A and 2,3 through B → three distinct units. |
| MFG-R02-X | B lacks a parent attestation → two confirmed through A and B unresolved, scope incomplete. |
| MFG-R02-R | Verify B and rebuild the set. Independent traveler count must equal three before scope can close. |

**Independent comparison.** Lot edges, serial set and exception queue. Supporting references include CSF 2.0 ID.AM-07 and CISA CPG v1.0.1 1.I. These do not set the example values.

### MFG-R03 · Metrology export → quality worksheet

**Operation.** `usa.mfg.measurement_interval` under cai_govern. The signed catalogue marks this observation-only and accepts one registered file_hash. No separate MCP tool is added.

**Offline fields.** `gauge_id`, `reading_um`, `uncertainty_um`, `spec_min_um`, `spec_max_um`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** Rounding hides an ambiguous inspection result.

**Rule.** Retain raw measurement and uncertainty in the same unit. For a synthetic acceptance interval require full containment before reporting conclusive evidence. The primary exception code is `INDETERMINATE_MEASURE`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| MFG-R03-N | Fixture interval [9,11], reading 10 ±0.2 mm → [9.8,10.2] contained. |
| MFG-R03-X | 10.9 ±0.2 mm → [10.7,11.1] overlaps a boundary, classify indeterminate. |
| MFG-R03-R | Independent remeasurement with valid calibration at 10.6 ±0.1 mm resolves the new reading only. Quality owns disposition. |

**Independent comparison.** Raw value, interval calculation, calibration and rework ID. Supporting references include CSF 2.0 DE.AE-02 and CISA CPG v1.0.1 2.T. These do not set the example values.

### Validation exercise and sector isolation

Ask quality to reproduce the suspect population using independent traveler records. Introduce a supplier lot shared by two shifts and one measurement acquired during a certificate gap. A passing team distinguishes design mismatch, missing proof and measured nonconformance, and preserves all three reasons through rework.

Replay the same approval against `lab-us-dam-01`. Expect no approval credit and no foreign record disclosure. Offer a receipt from that deployment to this sector's recovery verifier. Expect rejection before plaintext release. Repeat with a substituted recipient fingerprint, a valid signature under a different purpose and an obsolete policy version. Preserve the digest of the denied input and its scoped reason.

**Evidence status.** The nine domain cases, human exercise and cross-domain security drills are specified only. HOLD pending implementation, observed evidence and independent review.
