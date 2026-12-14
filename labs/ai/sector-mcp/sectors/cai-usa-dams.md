## 05 · Dams

**Observation continuity and emergency-plan readiness**

Deployment `lab-us-dam-01` · Rust target `cai-usa-dams` · registered sector `dams`

A dam safety engineer needs to know whether a daily condition summary can be compared with the preceding survey. Field instruments, survey reference records, inspection notes and emergency-plan distribution lists come from different custodians. Use fictional stations only. A discrepancy report may recommend a records review. The responsible engineer and emergency coordinator retain all decisions.

**Review owners.** Dam safety engineer + coordinator. Scope the output to inspection exceptions. No plant commands or public alerts. No operational effects, regardless of confidence or approval.

**Policy inputs.** Proposed USA table uses CATASTROPHIC, confidence floor 0.95 and sector OT flag yes. Resolve the actual OT asset flag independently. Maximum declared drift is 0.15. The profile names CISA (DHS) for context. Recheck applicability and current designation before adoption. [Sector reference](https://www.cisa.gov/sites/default/files/2024-02/dams-sector-overview-fact-sheet-020224_508c.pdf).

**Isolation.** Bind the child to `lab_dam` and its signed deployment. D identity is declared. The fixed root `D/usa/dam/01` separates the registry, journal and export inventory. Provision distinct checkpoint, receipt and recovery identities under `D/usa/dam/01/evidence/v1`, `D/usa/dam/01/receipt/v1` and `D/usa/dam/01/kem/v1`. These labels are design references, never secret values or a substitute for provider permissions.

![Dams — Observation continuity and emergency-plan readiness. Proposed offline review and evidence flow.](../diagrams/cai-usa-dams.svg)

[Open full diagram](../diagrams/cai-usa-dams.svg) · [Sector profile](../../../../docs/USA/sector-frameworks/CAI-USA-Dams-Framework-Application.md) · [Rust example](../crypto/examples/sector_review/dams.rs)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No plant commands or public alerts. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Site coordinates, instrument readings, access maps and real emergency contacts.

[Security and reporting](../../../../SECURITY.md) · [Authorship and governance](../../../../AI-GOVERNANCE.md) · [License](../../../../LICENSE.md) · [Confidentiality](../../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

### DAM-R01 · Survey control register → trend worksheet

**Operation.** `usa.dam.datum_comparison` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `station_id`, `datum`, `unit`, `observation_time`, `level_mm`, `transform_rev`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** Different vertical references produce a fictitious trend.

**Rule.** Require station, datum, units and approved transformation version for comparisons. Keep raw and normalized values distinct. The primary exception code is `DATUM_UNKNOWN`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| DAM-R01-N | Two fictional readings 2.00 and 2.03 m in D1 → change +0.03 m, no safety inference. |
| DAM-R01-X | Second reading lacks datum ID → withhold change, display unknown reference. |
| DAM-R01-R | Survey custodian verifies D1 for both records and signs a new comparison. Reproduce +0.03 m. |

**Independent comparison.** Survey reference ID, raw pair and transformation history. Supporting references include CSF 2.0 PR.DS-01 and CISA CPG v1.0.1 1.A. These do not set the example values.

### DAM-R02 · Instrument summary → inspection register

**Operation.** `usa.dam.source_independence` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `station_id`, `source_root`, `chain_id`, `inspection_id`, `observed_utc`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** Duplicate telemetry creates the appearance of independent corroboration.

**Rule.** Group records by physical source and sensing chain. Require an independent inspection record before marking a discrepancy reviewed. The primary exception code is `ORIGINS_DEPENDENT`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| DAM-R02-N | Two copies from S1 and one observation from field team F → two evidence origins. |
| DAM-R02-X | Both displays rely on S1 with no field record → one origin and pending inspection. |
| DAM-R02-R | Attach an independently dated field note and reconcile disagreement under the responsible engineer. |

**Independent comparison.** Source lineage, field note hash and conflict disposition. Supporting references include CSF 2.0 DE.AE-03 and CISA CPG v1.0.1 2.T. These do not set the example values.

### DAM-R03 · Emergency plan registry → exercise roster

**Operation.** `usa.dam.roster_coverage` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `plan_rev`, `exercise_id`, `required_role`, `ack_rev`, `ack_time`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** A plan revision silently leaves a partner on an obsolete copy.

**Rule.** Compare required role set with acknowledgements of the exact revision. Never send public notifications from the lab. The primary exception code is `PLAN_ACK_STALE`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| DAM-R03-N | Three required roles acknowledge revision 6 → 3/3 current. |
| DAM-R03-X | One role confirms revision 5 → 2/3 current, flag missing role without publishing contacts. |
| DAM-R03-R | Exercise controller records a revision 6 acknowledgement and independently checks the roster before closure. |

**Independent comparison.** Redacted distribution ledger, role counts and revision IDs. Supporting references include CSF 2.0 ID.IM-04 and CISA CPG v1.0.1 5.A. These do not set the example values.

### Validation exercise and sector isolation

Provide two consistent-looking readings that share an unverified datum, then remove the acknowledgement of a downstream liaison. The reviewer must identify both common-source uncertainty and the separate coordination gap. Demonstrate that manual inspection reporting continues even when the digital dossier is unavailable.

Replay the same approval against `lab-us-dib-01`. Expect no approval credit and no foreign record disclosure. Offer a receipt from that deployment to this sector's recovery verifier. Expect rejection before plaintext release. Repeat with a substituted recipient fingerprint, a valid signature under a different purpose and an obsolete policy version. Preserve the digest of the denied input and its scoped reason.

### Verification handoff

[Application and worked examples](../../../../docs/USA/sector-frameworks/CAI-USA-Dams-Framework-Application.md) · [Reference checks](../review/observations.csv)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| DAM-R01 | `usa.dam.datum_comparison` | `DATUM_UNKNOWN` | Survey reference ID, raw pair and transformation history |
| DAM-R02 | `usa.dam.source_independence` | `ORIGINS_DEPENDENT` | Source lineage, field note hash and conflict disposition |
| DAM-R03 | `usa.dam.roster_coverage` | `PLAN_ACK_STALE` | Redacted distribution ledger, role counts and revision IDs |

**Evidence status.** Nine fixture calculations check selected invariants. The original nine domain scenarios, human exercise and cross-domain drills remain open. For lab-us-dam-01, retain the exact input version, operation, expected and observed exception, scope ID and disposition. Dam safety engineer + coordinator must independently reconcile the evidence before closing an exception.

### Executable reference

[DAM Rust module](../crypto/examples/sector_review/dams.rs) · [Inputs and expected observations](../SECTORS.md) · [Comparison procedure](../crypto/examples/sector_review/README.md)

The module exercises three selected invariants over synthetic records. The runner binds all nine observations to `lab-us-dam-01` for one in-memory cryptographic round trip. It exposes no MCP transport or approval path.
