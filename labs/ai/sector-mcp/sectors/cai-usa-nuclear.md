## 14 · Nuclear Reactors, Materials, and Waste

**Independent records review for a simulated assurance package**

Deployment `lab-us-nuc-01` · Rust target `cai-usa-nuclear` · registered sector `nuclear`

A records custodian prepares a wholly fictitious, non-sensitive training package for an independent quality reviewer. The controlled-document index, training authorization roster and evidence register are the only sources. No site names, layouts, plant parameters, protective configurations or live connections belong in the exercise. A quality review can establish document consistency only.

**Review owners.** Records custodian + independent QA. Scope the output to training record discrepancies. Fictional records only, no facility data. No operational effects, regardless of confidence or approval.

**Policy inputs.** Proposed USA table uses CATASTROPHIC, confidence floor 0.95 and sector OT flag yes. Resolve the actual OT asset flag independently. Maximum declared drift is 0.15. The profile names CISA (DHS) for context. Recheck applicability and current designation before adoption. [Sector reference](https://www.nrc.gov/facilities-safety/cybersecurity).

**Isolation.** Bind the child to `lab_nuc` and its signed deployment. D identity is declared. The fixed root `D/usa/nuc/01` separates the registry, journal and export inventory. Provision distinct checkpoint, receipt and recovery identities under `D/usa/nuc/01/evidence/v1`, `D/usa/nuc/01/receipt/v1` and `D/usa/nuc/01/kem/v1`. These labels are design references, never secret values or a substitute for provider permissions.

![Nuclear Reactors, Materials, and Waste — Independent records review for a simulated assurance package. Proposed offline review and evidence flow.](../diagrams/cai-usa-nuclear.svg)

[Open full diagram](../diagrams/cai-usa-nuclear.svg) · [Sector profile](../../../../docs/USA/sector-frameworks/CAI-USA-Nuclear-Framework-Application.md) · [Rust example](../crypto/examples/sector_review/nuclear.rs)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. Fictional records only, no facility data. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Facility records, technical drawings, real qualifications and personnel identities.

[Security and reporting](../../../../SECURITY.md) · [Authorship and governance](../../../../AI-GOVERNANCE.md) · [License](../../../../LICENSE.md) · [Confidentiality](../../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

### NUC-R01 · Document master → training package

**Operation.** `usa.nuc.edition_history` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `exercise_id`, `event_utc`, `document_token`, `edition`, `effective_utc`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** The review packet silently substitutes the latest edition for the effective edition.

**Rule.** Resolve document ID, revision, status and effective time against the training event date. Preserve historical editions as evidence only. The primary exception code is `EDITION_NOT_EFFECTIVE`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| NUC-R01-N | Exercise E was governed by R2, clearly identified as historical → one attributable record. |
| NUC-R01-X | Packet presents R3 issued after E as contemporaneous → reject that association. |
| NUC-R01-R | Records custodian restores the reference to R2 and notes the later supersession without rewriting history. |

**Independent comparison.** Edition history, effective interval and amendment record. Supporting references include CSF 2.0 PR.PS-01 and CISA CPG v1.0.1 2.O. These do not set the example values.

### NUC-R02 · Qualification roster → review assignment

**Operation.** `usa.nuc.reviewer_distinct` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `author_token`, `reviewer_token`, `discipline`, `valid_until`, `review_utc`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** Two accounts conceal one individual acting in both roles.

**Rule.** Compare independent person tokens, authorized discipline and validity for the review date. Distinct usernames are insufficient. The primary exception code is `SELF_REVIEW_CONFLICT`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| NUC-R02-N | Author P1 and qualified reviewer P2 → two distinct persons. |
| NUC-R02-X | Reviewer alias resolves to P1 → separation fails, no acceptance recorded. |
| NUC-R02-R | Quality office assigns P3 with current scope. Require fresh independent review rather than reusing the prior response. |

**Independent comparison.** Pseudonymous role bindings and valid-time evidence. Supporting references include CSF 2.0 PR.AA-05 and CISA CPG v1.0.1 1.F. These do not set the example values.

### NUC-R03 · Evidence inventory → completeness statement

**Operation.** `usa.nuc.manifest_coverage` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `manifest_rev`, `required_ids`, `supplied_ids`, `withdrawal_ids`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** A correct file count obscures a missing required record.

**Rule.** Compare the set of current admissible IDs with an independently provided manifest. Track withdrawal as a separate state. The primary exception code is `RECORD_WITHDRAWN`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| NUC-R03-N | Required A,B,C,D and four matching current records → 4/4 admissible. |
| NUC-R03-X | C withdrawn and D duplicated → 3/4 admissible even if file count is four or greater. |
| NUC-R03-R | Authorized custodian records a permitted replacement linked to C and a revised manifest. Recheck all entries independently. |

**Independent comparison.** Manifest version, set difference, withdrawal and succession links. Supporting references include CSF 2.0 ID.AM-07 and CISA CPG v1.0.1 2.U. These do not set the example values.

### Validation exercise and sector isolation

Give the independent reviewer a superseded training form, an apparently complete package with one withdrawn record and a reviewer who authored the change. Require separate reasons for each hold. The reviewer must distinguish admissibility of paperwork from any conclusion about facility condition or regulatory acceptance.

Replay the same approval against `lab-us-trans-01`. Expect no approval credit and no foreign record disclosure. Offer a receipt from that deployment to this sector's recovery verifier. Expect rejection before plaintext release. Repeat with a substituted recipient fingerprint, a valid signature under a different purpose and an obsolete policy version. Preserve the digest of the denied input and its scoped reason.

### Verification handoff

[Application and worked examples](../../../../docs/USA/sector-frameworks/CAI-USA-Nuclear-Framework-Application.md) · [Reference checks](../review/observations.csv)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| NUC-R01 | `usa.nuc.edition_history` | `EDITION_NOT_EFFECTIVE` | Edition history, effective interval and amendment record |
| NUC-R02 | `usa.nuc.reviewer_distinct` | `SELF_REVIEW_CONFLICT` | Pseudonymous role bindings and valid-time evidence |
| NUC-R03 | `usa.nuc.manifest_coverage` | `RECORD_WITHDRAWN` | Manifest version, set difference, withdrawal and succession links |

**Evidence status.** Nine fixture calculations check selected invariants. The original nine domain scenarios, human exercise and cross-domain drills remain open. For lab-us-nuc-01, retain the exact input version, operation, expected and observed exception, scope ID and disposition. Records custodian + independent QA must independently reconcile the evidence before closing an exception.

### Executable reference

[NUC Rust module](../crypto/examples/sector_review/nuclear.rs) · [Inputs and expected observations](../SECTORS.md) · [Comparison procedure](../crypto/examples/sector_review/README.md)

The module exercises three selected invariants over synthetic records. The runner binds all nine observations to `lab-us-nuc-01` for one in-memory cryptographic round trip. It exposes no MCP transport or approval path.
