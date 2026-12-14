## 10 · Food and Agriculture

**Traceability across transformation, distribution and returns**

Deployment `lab-us-fa-01` · Rust target `cai-usa-food-agriculture` · registered sector `food_agriculture`

A distributor needs a lot-specific review list when an upstream record is amended. Receiving, transformation, shipping and returns exchange lot identifiers with differing unit conventions. The food safety lead determines disposition, the logistics partner owns transport records and the records steward verifies lineage. Never infer that a lot is safe because a record is complete.

**Review owners.** Traceability lead + quality. Scope the output to lot and custody discrepancies. No product release, recall or disposal. No operational effects, regardless of confidence or approval.

**Policy inputs.** Proposed USA table uses HIGH, confidence floor 0.90 and sector OT flag yes. Resolve the actual OT asset flag independently. Maximum declared drift is 0.15. The profile names USDA and HHS (FDA) for context. Recheck applicability and current designation before adoption. [Sector reference](https://www.fda.gov/food/food-safety-modernization-act-fsma/frequently-asked-questions-fsma).

**Isolation.** Bind the child to `lab_fa` and its signed deployment. D identity is declared. The fixed root `D/usa/fa/01` separates the registry, journal and export inventory. Provision distinct checkpoint, receipt and recovery identities under `D/usa/fa/01/evidence/v1`, `D/usa/fa/01/receipt/v1` and `D/usa/fa/01/kem/v1`. These labels are design references, never secret values or a substitute for provider permissions.

![Food and Agriculture — Traceability across transformation, distribution and returns. Proposed offline review and evidence flow.](../diagrams/cai-usa-food-agriculture.svg)

[Open full diagram](../diagrams/cai-usa-food-agriculture.svg) · [Sector profile](../../../../docs/USA/sector-frameworks/CAI-USA-Food-and-Agriculture-Framework-Application.md) · [Rust example](../crypto/examples/sector_review/food_agriculture.rs)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No product release, recall or disposal. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Commercial lot numbers, supplier contracts, vehicle routes and customer lists.

[Security and reporting](../../../../SECURITY.md) · [Authorship and governance](../../../../AI-GOVERNANCE.md) · [License](../../../../LICENSE.md) · [Confidentiality](../../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

### FA-R01 · Receiving log → transformation record

**Operation.** `usa.fa.lot_descendants` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `site_id`, `source_lot`, `transform_id`, `output_lot`, `manifest_id`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** A renamed lot severs upstream-to-downstream traceability.

**Rule.** Resolve facility, supplier lot, internal lot and transformation event. Preserve all input-output edges for mixed batches. The primary exception code is `LOT_LINK_MISSING`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| FA-R01-N | Inputs A and B produce C, C splits to D and E → both descendants linked to A. |
| FA-R01-X | Missing C-to-E custody reference → mark trace incomplete rather than claiming D is exhaustive. |
| FA-R01-R | Obtain the partner's signed reference and reconcile descendants against the shipping manifest. Expect D and E. |

**Independent comparison.** Lot graph, missing link and manifest comparison. Supporting references include CSF 2.0 ID.AM-07 and CISA CPG v1.0.1 1.I. These do not set the example values.

### FA-R02 · Packing ledger → distribution balance

**Operation.** `usa.fa.pack_balance` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `pack_rev`, `cases`, `units_per_case`, `shipped`, `retained`, `adjustment`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** Case quantities and individual units are added together.

**Rule.** Apply the pack version effective at dispatch. Reconcile opening units against unique shipments, retained units and documented adjustments. The primary exception code is `PACK_VERSION_CONFLICT`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| FA-R02-N | Ten cases at 12 units each, 90 shipped and 30 retained → zero residual. |
| FA-R02-X | Use a later 10-unit pack definition → apparent −20 units, stop and flag version mismatch. |
| FA-R02-R | Recalculate under the verified 12-unit definition and preserve the discarded residual as diagnostic evidence. |

**Independent comparison.** Pack revision, unit conversions and adjustment IDs. Supporting references include CSF 2.0 DE.AE-02 and CISA CPG v1.0.1 2.T. These do not set the example values.

### FA-R03 · Carrier record → custody review

**Operation.** `usa.fa.logger_coverage` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `shipment_id`, `expected_intervals`, `interval_id`, `logger_token`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** A transport data gap is silently filled by interpolation.

**Rule.** Compare expected interval IDs with independently attributable logger intervals. A duplicate does not fill an absence. The primary exception code is `INTERVAL_GAP`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| FA-R03-N | Six scheduled intervals and six distinct observations → 6/6 documented. |
| FA-R03-X | Intervals 1,2,3,3,5,6 → 5/6, flag interval 4 and withhold completeness. |
| FA-R03-R | A validated alternate logger covers interval 4. Mark its source and send the amended record for quality review. |

**Independent comparison.** Coverage bitmap, duplicate ID and alternate source proof. Supporting references include CSF 2.0 DE.CM-06 and CISA CPG v1.0.1 1.I. These do not set the example values.

### Validation exercise and sector isolation

Give a reviewer a split shipment and a return booked under a distributor alias. Require the reviewer to identify all downstream lots, explain the inventory difference and show which custody interval lacks proof. Separate the traceability exercise from any decision to ship, destroy or recall product.

Replay the same approval against `lab-us-govf-01`. Expect no approval credit and no foreign record disclosure. Offer a receipt from that deployment to this sector's recovery verifier. Expect rejection before plaintext release. Repeat with a substituted recipient fingerprint, a valid signature under a different purpose and an obsolete policy version. Preserve the digest of the denied input and its scoped reason.

### Verification handoff

[Application and worked examples](../../../../docs/USA/sector-frameworks/CAI-USA-Food-and-Agriculture-Framework-Application.md) · [Reference checks](../review/observations.csv)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| FA-R01 | `usa.fa.lot_descendants` | `LOT_LINK_MISSING` | Lot graph, missing link and manifest comparison |
| FA-R02 | `usa.fa.pack_balance` | `PACK_VERSION_CONFLICT` | Pack revision, unit conversions and adjustment IDs |
| FA-R03 | `usa.fa.logger_coverage` | `INTERVAL_GAP` | Coverage bitmap, duplicate ID and alternate source proof |

**Evidence status.** Nine fixture calculations check selected invariants. The original nine domain scenarios, human exercise and cross-domain drills remain open. For lab-us-fa-01, retain the exact input version, operation, expected and observed exception, scope ID and disposition. Traceability lead + quality must independently reconcile the evidence before closing an exception.

### Executable reference

[FA Rust module](../crypto/examples/sector_review/food_agriculture.rs) · [Inputs and expected observations](../SECTORS.md) · [Comparison procedure](../crypto/examples/sector_review/README.md)

The module exercises three selected invariants over synthetic records. The runner binds all nine observations to `lab-us-fa-01` for one in-memory cryptographic round trip. It exposes no MCP transport or approval path.
