## 03 · Communications

**Service-impact attribution across carrier boundaries**

Deployment `lab-us-comms-01` · Rust target `cai-usa-communications` · registered sector `communications`

A communications provider needs a defensible estimate of service impact when two access networks report the same disruption. Inventory, partner trouble tickets and endpoint probes have different identifiers and refresh times. Produce an affected-service set with explicit unknowns for the network operations lead. The reporting officer evaluates obligations separately.

**Review owners.** Network lead + reporting officer. Scope the output to service impact bounds. No rerouting or public reporting. No operational effects, regardless of confidence or approval.

**Policy inputs.** Proposed USA table uses HIGH, confidence floor 0.90 and sector OT flag yes. Resolve the actual OT asset flag independently. Maximum declared drift is 0.15. The profile names CISA (DHS) for context. Recheck applicability and current designation before adoption. [Sector reference](https://docs.fcc.gov/public/attachments/FCC-23-57A1.pdf).

**Isolation.** Bind the child to `lab_comms` and its signed deployment. D identity is declared. The fixed root `D/usa/comms/01` separates the registry, journal and export inventory. Provision distinct checkpoint, receipt and recovery identities under `D/usa/comms/01/evidence/v1`, `D/usa/comms/01/receipt/v1` and `D/usa/comms/01/kem/v1`. These labels are design references, never secret values or a substitute for provider permissions.

![Communications — Service-impact attribution across carrier boundaries. Proposed offline review and evidence flow.](../diagrams/cai-usa-communications.svg)

[Open full diagram](../diagrams/cai-usa-communications.svg) · [Sector profile](../../../../docs/USA/sector-frameworks/CAI-USA-Communications-Framework-Application.md) · [Rust example](../crypto/examples/sector_review/communications.rs)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No rerouting or public reporting. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Subscriber identifiers, precise network locations and customer traffic.

[Security and reporting](../../../../SECURITY.md) · [Authorship and governance](../../../../AI-GOVERNANCE.md) · [License](../../../../LICENSE.md) · [Confidentiality](../../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

### COMMS-R01 · Wholesale ticket → retail inventory

**Operation.** `usa.comms.alias_union` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `provider_id`, `alias`, `service_id`, `valid_time`, `incident_id`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** A circuit appears twice through wholesale and retail aliases.

**Rule.** Use customer-service IDs valid at incident time. Count the union separately from unresolved partner aliases. The primary exception code is `ALIAS_UNRESOLVED`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| COMMS-R01-N | Sets A,B,C and B,C,D → four distinct service IDs. |
| COMMS-R01-X | Partner adds unmapped X → four confirmed plus one unresolved, never five confirmed. |
| COMMS-R01-R | Partner maps X to D with effective date covering the event. Confirm four and zero unknown. |

**Independent comparison.** Alias versions, intersection and unresolved list. Supporting references include CSF 2.0 ID.AM-04 and CISA CPG v1.0.1 1.I. These do not set the example values.

### COMMS-R02 · Availability probes → duration worksheet

**Operation.** `usa.comms.outage_bounds` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `service_id`, `probe_id`, `time_utc`, `result`, `clock_origin`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** Missing observations are silently counted as uptime.

**Rule.** Report duration bounds from last good, first bad, last bad and first subsequent good observation under a stated single-interruption assumption. The primary exception code is `RESTORATION_UNBOUNDED`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| COMMS-R02-N | Good at minute 0, bad at 2 and 7, good at 9 → duration bounded by 5 and 9 minutes. |
| COMMS-R02-X | No later good observation → leave upper bound open, do not declare restoration. |
| COMMS-R02-R | Independent good sample at minute 12 → upper bound 12, retain the original gap and assumption. |

**Independent comparison.** Ordered observations, clock basis and interval bounds. Supporting references include CSF 2.0 DE.CM-01 and CISA CPG v1.0.1 2.T. These do not set the example values.

### COMMS-R03 · Service dependency map → incident review

**Operation.** `usa.comms.endpoint_restore` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `ticket_id`, `endpoint_token`, `service_class`, `probe_proof`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** A wholesale closure obscures an unresolved downstream emergency-service dependency.

**Rule.** Separate transport status from service verification. Require an independent endpoint result for each dependent service class. The primary exception code is `ENDPOINT_UNCONFIRMED`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| COMMS-R03-N | Transport restored and two simulated endpoints confirmed → two verified observations. |
| COMMS-R03-X | One endpoint remains unknown → hold end-to-end closure and flag its service class. |
| COMMS-R03-R | A later synthetic endpoint acknowledgement closes only that class after review. No live emergency calls. |

**Independent comparison.** Partner closure, service class and probe attestations. Supporting references include CSF 2.0 RC.RP-05 and CISA CPG v1.0.1 5.A. These do not set the example values.

### Validation exercise and sector isolation

Run an exercise in which a partner declares restoration before independent probes recover. The lead must keep the disputed service open, identify potential emergency-service dependencies and provide a scoped chronology to the reporting officer. Never infer reportability or direct routing from a correlation score.

Replay the same approval against `lab-us-mfg-01`. Expect no approval credit and no foreign record disclosure. Offer a receipt from that deployment to this sector's recovery verifier. Expect rejection before plaintext release. Repeat with a substituted recipient fingerprint, a valid signature under a different purpose and an obsolete policy version. Preserve the digest of the denied input and its scoped reason.

### Verification handoff

[Application and worked examples](../../../../docs/USA/sector-frameworks/CAI-USA-Communications-Framework-Application.md) · [Reference checks](../review/observations.csv)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| COMMS-R01 | `usa.comms.alias_union` | `ALIAS_UNRESOLVED` | Alias versions, intersection and unresolved list |
| COMMS-R02 | `usa.comms.outage_bounds` | `RESTORATION_UNBOUNDED` | Ordered observations, clock basis and interval bounds |
| COMMS-R03 | `usa.comms.endpoint_restore` | `ENDPOINT_UNCONFIRMED` | Partner closure, service class and probe attestations |

**Evidence status.** Nine fixture calculations check selected invariants. The original nine domain scenarios, human exercise and cross-domain drills remain open. For lab-us-comms-01, retain the exact input version, operation, expected and observed exception, scope ID and disposition. Network lead + reporting officer must independently reconcile the evidence before closing an exception.

### Executable reference

[COMMS Rust module](../crypto/examples/sector_review/communications.rs) · [Inputs and expected observations](../SECTORS.md) · [Comparison procedure](../crypto/examples/sector_review/README.md)

The module exercises three selected invariants over synthetic records. The runner binds all nine observations to `lab-us-comms-01` for one in-memory cryptographic round trip. It exposes no MCP transport or approval path.
