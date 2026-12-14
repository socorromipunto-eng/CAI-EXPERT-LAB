## 01 · Chemical

**Batch genealogy and disposition**

Deployment `lab-us-chem-01` · Rust target `cai-usa-chemical` · registered sector `chemical`

A quality engineer must decide which batches need manual investigation after an instrument certificate changes. A historian supplies observations, a laboratory system associates samples and a change register owns effective recipe revisions. Only a redacted discrepancy list leaves the exercise. The shift supervisor retains operating authority.

**Review owners.** Quality lead + process safety. Scope the output to batch exceptions. No recipe, setpoint or material release. No operational effects, regardless of confidence or approval.

**Policy inputs.** Proposed USA table uses CATASTROPHIC, confidence floor 0.95 and sector OT flag yes. Resolve the actual OT asset flag independently. Maximum declared drift is 0.15. The profile names CISA (DHS) for context. Recheck applicability and current designation before adoption. [Sector reference](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.119).

**Isolation.** Bind the child to `lab_chem` and its signed deployment. D identity is declared. The fixed root `D/usa/chem/01` separates the registry, journal and export inventory. Provision distinct checkpoint, receipt and recovery identities under `D/usa/chem/01/evidence/v1`, `D/usa/chem/01/receipt/v1` and `D/usa/chem/01/kem/v1`. These labels are design references, never secret values or a substitute for provider permissions.

![Chemical — Batch genealogy and disposition. Proposed offline review and evidence flow.](../diagrams/cai-usa-chemical.svg)

[Open full diagram](../diagrams/cai-usa-chemical.svg) · [Sector profile](../../../../docs/USA/sector-frameworks/CAI-USA-Chemical-Framework-Application.md) · [Rust example](../crypto/examples/sector_review/chemical.rs)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No recipe, setpoint or material release. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Live instrument tags, actual batch identifiers, recipes and plant settings.

[Security and reporting](../../../../SECURITY.md) · [Authorship and governance](../../../../AI-GOVERNANCE.md) · [License](../../../../LICENSE.md) · [Confidentiality](../../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

### CHEM-R01 · Instrument registry → historian extract

**Operation.** `usa.chem.calibration_window` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `plant_id`, `tag_id`, `cert_id`, `acquired_utc`, `uncertainty_ms`, `valid_from`, `valid_until`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** A retrospective calibration renewal conceals a gap.

**Rule.** Bind plant, tag, certificate and measurement time. Use validity intervals closed at the start and open at the end. Reject a clock interval crossing expiry. The primary exception code is `CERT_INTERVAL_AMBIGUOUS`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| CHEM-R01-N | Tag Q7 sampled 09:59:58 ±1 s under C4 ending 10:00 UTC → one attributable reading. |
| CHEM-R01-X | 09:59:59 ±2 s overlaps expiry → hold Q7, exclude it from summaries. |
| CHEM-R01-R | Supply a new observation covered by C5. Keep the uncertain row flagged and admit only its successor. |

**Independent comparison.** Calibration intervals, raw time bounds and exclusion ledger. Supporting references include CSF 2.0 PR.DS-01 and CISA CPG v1.0.1 1.A. These do not set the example values.

### CHEM-R02 · Sample intake → laboratory result join

**Operation.** `usa.chem.assay_binding` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `site_id`, `lot_id`, `specimen_id`, `method_rev`, `basis`, `accession`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** A reused batch label makes a valid assay appear to belong to another product.

**Rule.** Match site, batch, specimen, method revision and reporting basis. Keep mass and volume fractions separate even when numbers match. The primary exception code is `ASSAY_BASIS_CONFLICT`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| CHEM-R02-N | A/B7/S2/M4 with mass fraction on both sides → one match. |
| CHEM-R02-X | A/B7/S2/M4 reported by volume or from site B → zero usable matches and one discrepancy. |
| CHEM-R02-R | Obtain an amended lab record with explicit basis and original accession link. Never infer a conversion factor. |

**Independent comparison.** Accession pair, method ID and mismatch reason. Supporting references include CSF 2.0 DE.AE-03 and CISA CPG v1.0.1 2.T. These do not set the example values.

### CHEM-R03 · Recipe history → quality review queue

**Operation.** `usa.chem.recipe_history` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `batch_start`, `recipe_rev`, `effective_from`, `change_id`, `reviewer_id`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** The latest revision displaces the recipe actually used.

**Rule.** Resolve effective revision at batch start and require a distinct quality reviewer for a proposed disposition. A change ticket cannot release material. The primary exception code is `REVISION_NOT_EFFECTIVE`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| CHEM-R03-N | B7 starts at 08:00 with R3 valid until 09:00 → cite R3. |
| CHEM-R03-X | A current R4 ticket at 09:10 is presented for B7 → hold retrospective substitution. |
| CHEM-R03-R | Quality signs a reconciliation referencing R3 and the R4 transition. Close the discrepancy only, with zero release messages. |

**Independent comparison.** Revision timeline, ticket scope and two role IDs. Supporting references include CSF 2.0 PR.PS-01 and CISA CPG v1.0.1 2.O. These do not set the example values.

### Validation exercise and sector isolation

Ask the process engineer to distinguish a certificate valid now from one valid at acquisition. Give the release reviewer two identically named lots from different plants. Pass only if the reviewer isolates the affected record, preserves the unaffected comparison and routes any recipe question to the change board. Include the supplier certificate as a dependency.

Replay the same approval against `lab-us-cf-01`. Expect no approval credit and no foreign record disclosure. Offer a receipt from that deployment to this sector's recovery verifier. Expect rejection before plaintext release. Repeat with a substituted recipient fingerprint, a valid signature under a different purpose and an obsolete policy version. Preserve the digest of the denied input and its scoped reason.

### Verification handoff

[Application and worked examples](../../../../docs/USA/sector-frameworks/CAI-USA-Chemical-Framework-Application.md) · [Reference checks](../review/observations.csv)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| CHEM-R01 | `usa.chem.calibration_window` | `CERT_INTERVAL_AMBIGUOUS` | Calibration intervals, raw time bounds and exclusion ledger |
| CHEM-R02 | `usa.chem.assay_binding` | `ASSAY_BASIS_CONFLICT` | Accession pair, method ID and mismatch reason |
| CHEM-R03 | `usa.chem.recipe_history` | `REVISION_NOT_EFFECTIVE` | Revision timeline, ticket scope and two role IDs |

**Evidence status.** Nine fixture calculations check selected invariants. The original nine domain scenarios, human exercise and cross-domain drills remain open. For lab-us-chem-01, retain the exact input version, operation, expected and observed exception, scope ID and disposition. Quality lead + process safety must independently reconcile the evidence before closing an exception.

### Executable reference

[CHEM Rust module](../crypto/examples/sector_review/chemical.rs) · [Inputs and expected observations](../SECTORS.md) · [Comparison procedure](../crypto/examples/sector_review/README.md)

The module exercises three selected invariants over synthetic records. The runner binds all nine observations to `lab-us-chem-01` for one in-memory cryptographic round trip. It exposes no MCP transport or approval path.
