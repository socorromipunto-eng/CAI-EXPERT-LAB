## 12 · Healthcare and Public Health

**Clinical information continuity during record-system downtime**

Deployment `lab-us-hph-01` · Rust target `cai-usa-healthcare` · registered sector `healthcare`

A hospital needs to reconcile synthetic lab results, encounter identifiers and downtime forms during phased restoration. The records team owns identity matching, the laboratory owns amended reports and the clinical lead accepts the handover. A correct identifier match alone never authorizes diagnosis, treatment, modification of a device or patient communication.

**Review owners.** Records steward + clinical lead. Scope the output to clinical record exceptions. No patient data, diagnosis or orders. No operational effects, regardless of confidence or approval.

**Policy inputs.** Proposed USA table uses HIGH, confidence floor 0.90 and sector OT flag no. Resolve the actual OT asset flag independently. Maximum declared drift is 0.15. The profile names Department of Health and Human Services for context. Recheck applicability and current designation before adoption. [Sector reference](https://hhscyber.hhs.gov/cybersecurity-performance-goals.html).

**Isolation.** Bind the child to `lab_hph` and its signed deployment. D identity is declared. The fixed root `D/usa/hph/01` separates the registry, journal and export inventory. Provision distinct checkpoint, receipt and recovery identities under `D/usa/hph/01/evidence/v1`, `D/usa/hph/01/receipt/v1` and `D/usa/hph/01/kem/v1`. These labels are design references, never secret values or a substitute for provider permissions.

![Healthcare and Public Health — Clinical information continuity during record-system downtime. Proposed offline review and evidence flow.](../diagrams/cai-usa-healthcare.svg)

[Open full diagram](../diagrams/cai-usa-healthcare.svg) · [Sector profile](../../../../docs/USA/sector-frameworks/CAI-USA-Healthcare-Framework-Application.md) · [Rust example](../crypto/examples/sector_review/healthcare.rs)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No patient data, diagnosis or orders. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Clinical records, patient or specimen identifiers, free text and actual results.

[Security and reporting](../../../../SECURITY.md) · [Authorship and governance](../../../../AI-GOVERNANCE.md) · [License](../../../../LICENSE.md) · [Confidentiality](../../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

### HPH-R01 · Encounter directory → laboratory inbox

**Operation.** `usa.hph.encounter_join` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `issuer_id`, `patient_token`, `encounter_token`, `accession_token`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** An identical local identifier from another facility joins the wrong encounter.

**Rule.** Match assigning authority, patient token, encounter and specimen accession. Quarantine ambiguous joins for identity review. The primary exception code is `ENCOUNTER_AMBIGUOUS`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| HPH-R01-N | Hospital A patient 7 encounter E2 accession L9 → one exact match. |
| HPH-R01-X | Hospital B patient 7 shares a display alias → reject cross-facility match even at high model confidence. |
| HPH-R01-R | Identity steward provides verified linkage. Reprocess only L9 and confirm no changes to B's record. |

**Independent comparison.** Pseudonymous key tuple, match count and review reason. Supporting references include CSF 2.0 DE.AE-03 and CISA CPG v1.0.1 2.L. These do not set the example values.

### HPH-R02 · Result history → review worksheet

**Operation.** `usa.hph.result_predecessor` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `report_token`, `result_rev`, `previous_rev`, `status`, `lab_id`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** Late delivery of a preliminary report supersedes a correction.

**Rule.** Require report version, finality, explicit predecessor and lab authority. Do not order by transport arrival alone. The primary exception code is `PREDECESSOR_MISSING`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| HPH-R02-N | L9 version 1 followed by corrected version 2 → show v2 with v1 history. |
| HPH-R02-X | v2 appears without v1 and no reconciliation record → flag missing predecessor, no definitive summary. |
| HPH-R02-R | Lab confirms the chain. Delayed v1 completes history without replacing v2. |

**Independent comparison.** Revision graph, source status and corrected-report acknowledgement. Supporting references include CSF 2.0 PR.DS-01 and CISA CPG v1.0.1 2.U. These do not set the example values.

### HPH-R03 · Downtime forms → restored work queue

**Operation.** `usa.hph.task_receipt` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `form_token`, `task_token`, `encounter_token`, `receiving_role`, `ack_time`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** Restored systems omit outstanding clinical review tasks.

**Rule.** Reconcile forms to distinct encounter tasks and require receiving-role acknowledgement independently of system uptime. The primary exception code is `HANDOVER_PENDING`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| HPH-R03-N | Nine forms, nine unique links and nine acknowledgements → all accounted for. |
| HPH-R03-X | Nine links but eight acknowledgements → one unresolved task, retain exception on handover. |
| HPH-R03-R | Responsible clinician acknowledges the last task in the exercise. Verify 9/9 and zero clinical orders generated. |

**Independent comparison.** Form count, outstanding queue and receiving-role log. Supporting references include CSF 2.0 RC.RP-05 and CISA CPG v1.0.1 5.A. These do not set the example values.

### Validation exercise and sector isolation

Use two patients with similar pseudonyms, a corrected result arriving before its predecessor and one unresolved downtime form. The receiving clinician must locate unresolved items without opening another encounter and explain which version is authoritative. Check the report for zero sample identifiers beyond approved tokens.

Replay the same approval against `lab-us-it-01`. Expect no approval credit and no foreign record disclosure. Offer a receipt from that deployment to this sector's recovery verifier. Expect rejection before plaintext release. Repeat with a substituted recipient fingerprint, a valid signature under a different purpose and an obsolete policy version. Preserve the digest of the denied input and its scoped reason.

### Verification handoff

[Application and worked examples](../../../../docs/USA/sector-frameworks/CAI-USA-Healthcare-Framework-Application.md) · [Reference checks](../review/observations.csv)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| HPH-R01 | `usa.hph.encounter_join` | `ENCOUNTER_AMBIGUOUS` | Pseudonymous key tuple, match count and review reason |
| HPH-R02 | `usa.hph.result_predecessor` | `PREDECESSOR_MISSING` | Revision graph, source status and corrected-report acknowledgement |
| HPH-R03 | `usa.hph.task_receipt` | `HANDOVER_PENDING` | Form count, outstanding queue and receiving-role log |

**Evidence status.** Nine fixture calculations check selected invariants. The original nine domain scenarios, human exercise and cross-domain drills remain open. For lab-us-hph-01, retain the exact input version, operation, expected and observed exception, scope ID and disposition. Records steward + clinical lead must independently reconcile the evidence before closing an exception.

### Executable reference

[HPH Rust module](../crypto/examples/sector_review/healthcare.rs) · [Inputs and expected observations](../SECTORS.md) · [Comparison procedure](../crypto/examples/sector_review/README.md)

The module exercises three selected invariants over synthetic records. The runner binds all nine observations to `lab-us-hph-01` for one in-memory cryptographic round trip. It exposes no MCP transport or approval path.
