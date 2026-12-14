## 07 · Emergency Services

**Emergency incident handover without loss of ownership**

Deployment `lab-us-es-01` · Rust target `cai-usa-emergency-services` · registered sector `emergency_services`

A simulated communications center must account for each incident across call intake, dispatch records and a mutual-aid queue. A transport acknowledgement differs from receiving-agency acceptance. The shift supervisor owns continuity, the receiving agency accepts a handover and the records custodian determines sensitive-data scope. No calls, dispatch commands or real locations enter the exercise.

**Review owners.** Shift supervisor + receiving agency. Scope the output to handover exceptions. No dispatch, emergency calls or locations. No operational effects, regardless of confidence or approval.

**Policy inputs.** Proposed USA table uses HIGH, confidence floor 0.90 and sector OT flag no. Resolve the actual OT asset flag independently. Maximum declared drift is 0.15. The profile names CISA (DHS) for context. Recheck applicability and current designation before adoption. [Sector reference](https://le.fbi.gov/file-repository/cjis_security_policy_v6-0_20241227.pdf).

**Isolation.** Bind the child to `lab_es` and its signed deployment. D identity is declared. The fixed root `D/usa/es/01` separates the registry, journal and export inventory. Provision distinct checkpoint, receipt and recovery identities under `D/usa/es/01/evidence/v1`, `D/usa/es/01/receipt/v1` and `D/usa/es/01/kem/v1`. These labels are design references, never secret values or a substitute for provider permissions.

![Emergency Services — Emergency incident handover without loss of ownership. Proposed offline review and evidence flow.](../diagrams/cai-usa-emergency-services.svg)

[Open full diagram](../diagrams/cai-usa-emergency-services.svg) · [Sector profile](../../../../docs/USA/sector-frameworks/CAI-USA-Emergency-Services-Framework-Application.md) · [Rust example](../crypto/examples/sector_review/emergency_services.rs)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No dispatch, emergency calls or locations. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Caller audio, addresses, patient narratives and live responder positions.

[Security and reporting](../../../../SECURITY.md) · [Authorship and governance](../../../../AI-GOVERNANCE.md) · [License](../../../../LICENSE.md) · [Confidentiality](../../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

### ES-R01 · Call intake → dispatch case correlation

**Operation.** `usa.es.incident_link` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `agency_id`, `case_token`, `revision`, `relation`, `owner_token`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** Two unrelated calls at the same location collapse into one incident.

**Rule.** Use agency namespace, incident ID and revision. Treat location similarity as a review hint only. The primary exception code is `MERGE_UNSUPPORTED`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| ES-R01-N | Agency A case 42 and agency B case 42 share a location → two records. |
| ES-R01-X | A proposed merge relies solely on proximity → reject the merge and preserve both owners. |
| ES-R01-R | An authorized dispatcher adds a related-case link. Both original case histories remain queryable. |

**Independent comparison.** Two synthetic IDs, relation type and owner history. Supporting references include CSF 2.0 DE.AE-03 and CISA CPG v1.0.1 2.T. These do not set the example values.

### ES-R02 · Mutual-aid queue → responsibility board

**Operation.** `usa.es.handover_owner` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `handover_id`, `sender_role`, `receiver_role`, `receipt_type`, `revision`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** A transport receipt incorrectly ends local responsibility.

**Rule.** Require receiving-agency acceptance referencing the current handover ID. Preserve the originating owner while pending. The primary exception code is `ACCEPTANCE_PENDING`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| ES-R02-N | Three offers, two accepted → two accepted transfers and one still locally owned. |
| ES-R02-X | A delivery receipt for the third arrives without acceptance → count remains two, one pending. |
| ES-R02-R | Matching acceptance for the third changes exactly one ownership entry. Replay causes zero additional changes. |

**Independent comparison.** Offer ledger, receipt type, acceptance and ownership deltas. Supporting references include CSF 2.0 RS.MA-02 and CISA CPG v1.0.1 2.S. These do not set the example values.

### ES-R03 · Offline log → restored case view

**Operation.** `usa.es.case_replay` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `agency_id`, `case_token`, `revision`, `previous_rev`, `case_state`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** Delayed closure overwrites a more recent reopening.

**Rule.** Reconcile by authoritative revision and require an unbroken transition history before presenting closed state. The primary exception code is `STALE_CLOSURE`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| ES-R03-N | Case 7 revisions 1 open, 2 closed, 3 reopened → open at 3. |
| ES-R03-X | Offline copy replays revision 2 → suppress stale closure and retain open state. |
| ES-R03-R | Supervisor validates revision 3 against the independent log. Duplicate reconciliation produces one open case. |

**Independent comparison.** Revision chain and pre/post incident totals. Supporting references include CSF 2.0 RC.RP-05 and CISA CPG v1.0.1 5.A. These do not set the example values.

### Validation exercise and sector isolation

Simulate two simultaneous incidents in the same fictional block, one reopened case and a partner outage. Have the supervisor reconcile the outstanding board against an independent paper log. Pass only if no incident lacks an owner, no unaccepted transfer is marked complete and no restricted data reaches the shared brief.

Replay the same approval against `lab-us-en-01`. Expect no approval credit and no foreign record disclosure. Offer a receipt from that deployment to this sector's recovery verifier. Expect rejection before plaintext release. Repeat with a substituted recipient fingerprint, a valid signature under a different purpose and an obsolete policy version. Preserve the digest of the denied input and its scoped reason.

### Verification handoff

[Application and worked examples](../../../../docs/USA/sector-frameworks/CAI-USA-Emergency-Services-Framework-Application.md) · [Reference checks](../review/observations.csv)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| ES-R01 | `usa.es.incident_link` | `MERGE_UNSUPPORTED` | Two synthetic IDs, relation type and owner history |
| ES-R02 | `usa.es.handover_owner` | `ACCEPTANCE_PENDING` | Offer ledger, receipt type, acceptance and ownership deltas |
| ES-R03 | `usa.es.case_replay` | `STALE_CLOSURE` | Revision chain and pre/post incident totals |

**Evidence status.** Nine fixture calculations check selected invariants. The original nine domain scenarios, human exercise and cross-domain drills remain open. For lab-us-es-01, retain the exact input version, operation, expected and observed exception, scope ID and disposition. Shift supervisor + receiving agency must independently reconcile the evidence before closing an exception.

### Executable reference

[ES Rust module](../crypto/examples/sector_review/emergency_services.rs) · [Inputs and expected observations](../SECTORS.md) · [Comparison procedure](../crypto/examples/sector_review/README.md)

The module exercises three selected invariants over synthetic records. The runner binds all nine observations to `lab-us-es-01` for one in-memory cryptographic round trip. It exposes no MCP transport or approval path.
