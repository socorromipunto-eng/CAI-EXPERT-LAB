# CAI-USA Water and Wastewater Systems Sector Profile and Assurance Plan

**Status:** Draft, research and simulation profile; not an implementation or compliance claim.
**Sector key:** `water`
**NSM-22 profile/SRMA recorded in the current engine:** Environmental Protection Agency
**Review date:** 2026-11-26 (source snapshot date; sector-specific legal applicability not independently determined)

## WATER · Traceable sampling and continuity across two utility services

[Open full diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-water.svg) · [MCP design](../../../labs/ai/sector-mcp/sectors/cai-usa-water.md) · [Rust example](../../../labs/ai/sector-mcp/crypto/examples/sector_review/water.rs) · [All sector cases](../../../labs/ai/sector-mcp/SECTORS.md)

![Water and Wastewater Systems — Traceable sampling and continuity across two utility services. Proposed offline review and evidence flow.](../../../labs/ai/sector-mcp/diagrams/cai-usa-water.svg)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No dosing or water-quality clearance. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Utility maps, sampling locations, measured quality values and live service orders.

[Security and reporting](../../../SECURITY.md) · [Authorship and governance](../../../AI-GOVERNANCE.md) · [License](../../../LICENSE.md) · [Confidentiality](../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

**Review responsibility** — Sampling lead + field supervisor. Keep exceptions with the original observation and a separate recovery record. The field names below describe the proposed data contract. The Rust example exercises a subset.

| Review boundary | Synthetic fields | Exception to retain |
|---|---|---|
| Sampling calendar → chain of custody | `utility_id`, `service`, `station_id`, `window_id`, `accession_token` | `SERVICE_MISMATCH` |
| Laboratory export → amended observation view | `sample_id`, `analyte`, `basis`, `units`, `qualifier`, `revision`, `magnitude` | `QUALIFIER_CONFLICT` |
| Maintenance closure → service continuity report | `area_id`, `order_id`, `completion_time`, `observation_time`, `observer` | `PREMATURE_CONFIRMATION` |

## 1. Scope and decision boundary

This profile defines a defensive review scope for the **Water and Wastewater Systems** sector. It does not determine whether a particular organization, asset, service, contract, facility, or operator is regulated. Confirm those facts with the system owner and competent counsel using current primary sources before making an applicability decision.

A sector name supplied in a proposal is a label, not an authenticated asset classification, operational authority, or jurisdiction source. The current reference engine evaluates proposal-supplied context. Its sector gate is not a deployed security boundary, does not validate a target against a trusted registry, and cannot prevent a client from using another route.

## 2. Sector assets and service invariants

Representative systems include: water treatment and distribution; wastewater treatment; PLC/SCADA; chemical dosing; pumps and remote telemetry; laboratory quality monitoring; emergency power.

**Safety and service invariants:** Safe water quality, treatment process integrity, pressure and flow bounds, environmental protection, operator control, and safe manual fallback.

**Asset-scoping caution:** Treatment and distribution impacts depend on site design, chemical/process hazards, and service population; the sector label alone cannot determine an action’s safe state.

## 3. Trust boundaries and failure analysis

Review these boundaries before a target is admitted to a governed action:

- Enterprise IT / OT DMZ / plant control networks / PLC/RTU; remote sites / central SCADA; laboratory/quality data / process control; vendor access / engineering systems.
- Identity and authorization source; asset owner and operational authority; evidence collection and retention; control-system/operator interface.
- Normal, maintenance, emergency, degraded, failover, and recovery modes. An emergency or maintenance route must be modeled explicitly; it is not an undocumented exception.

### Defensive abuse cases for isolated analysis

1. A telemetry gap or manipulated sensor reading causes a synthetic dosing, pump, or isolation recommendation.
2. An “observe” or “non-destructive” label masks a setpoint or chemical-process change.
3. A remote-site outage or recovery process bypasses operator confirmation and signed configuration.


These are synthetic threat hypotheses, not incident claims. Do not run them against live infrastructure. Any physical or operational test requires the asset owner’s written authorization, a site safety plan, and an approved non-production test environment.

## 4. Reference-engine behavior observed in synthetic examples

The examples below exercise only the local CAI reference decision path. `PENDING_APPROVAL` means the engine recorded a local decision requiring a human; it does not authenticate the human or prove an external action occurred. `BLOCKED` reflects a lifecycle denial in the example; it is not proof that alternate paths are blocked.

| Fixture | Scenario | Lifecycle | Action | Observed result | Non-ALLOW gates |
|---|---|---|---|---|---|
| `water-1.json` | Synthetic defensive example for Water and Wastewater Systems; no real asset or action is represented. Case 1. | ISOLATE | CONTAINMENT, Purdue level 2 | PENDING_APPROVAL (ESCALATE) | usa.srma_oversight = ESCALATE; usa.ot_ics_safety = ESCALATE; safety.ot_ics = ESCALATE |
| `water-2.json` | Synthetic defensive example for Water and Wastewater Systems; no real asset or action is represented. Case 2. | ISOLATE | ERADICATION | BLOCKED (DENY) | usa.srma_oversight = ESCALATE; usa.ot_ics_safety = ESCALATE; policy.state_constraint = DENY |

The fixtures are synthetic and assert consistency between JSON, the engine result, and this table. They do not establish sector coverage, operational safety, effectiveness, legal compliance, or deployment qualification.

## 5. Required sector-specific acceptance tests

Before claiming that controls are effective for a deployment, add owner-approved, non-production tests for:

- Require authenticated sensor/source identity, units, freshness, range, and cross-sensor consistency before decisions.
- Test loss or corruption of telemetry, safe process bounds, manual operation, and recovery in a simulator only.
- Verify that monitoring or governance services cannot directly manipulate process controls or bypass site interlocks.
- Missing, misspelled, conflicting, stale, replayed, or caller-forged sector, jurisdiction, asset, authority, telemetry, confidence, drift, and action metadata; each must fail closed or escalate according to an approved risk policy.
- Unauthorized alternate routes, stale/replayed approvals, identity-provider loss, evidence-store failure, clock skew, partial writes, process crash, and recovery; preserve the safe state and capture auditable evidence.
- Independent control-effectiveness assessment by reviewers who did not implement the candidate.

For each test, retain the baseline commit, exact fixture/input hashes, expected and actual outcomes, logs, environment, operator, safety approval, limitations, and disposition. Synthetic unit tests remain software evidence only.

## 6. Existing engine mapping and limits

The repository currently represents this sector through a static sector key, one SRMA string, a consequence label, and a Boolean OT-intensive flag. These values are directory metadata, not an asset inventory or safety case. The caller supplies context and action labels. Human escalation in the library is not authenticated approval; local evidence chaining is not external completeness or authenticity; the engine has no enforced operating-system or actuator boundary.

Do not infer a numeric confidence threshold, calibrated model quality, regulation applicability, OT classification, or safe operational effect from this profile. Any such parameter needs a documented owner-approved risk rationale, measurement method, independent validation, and a versioned change record.

## 7. Source basis and applicability limits

The following uploaded sources support the **assessment method and evidence questions**, not a claim that a specific sector entity is compliant:

| Source | Use in this profile | Limit |
|---|---|---|
| NIST AI RMF 1.0, NIST AI 100-1, pp. 25–38 | Govern/Map/Measure/Manage; human oversight; measurement; safety, security, resilience, and monitoring. | Voluntary risk-management framework; does not prescribe this engine’s numeric thresholds. |
| CISA Cross-Sector Cybersecurity Performance Goals v1.0.1, checklist pp. 1–5 and report pp. 9–11 | Asset inventory, vulnerability mitigation, OT compensating controls, segmentation, and third-party assessment evidence. | Applicability and binding status are entity- and contract-specific; CPGs do not prove implementation. |
| ICS Monitoring Technology Considerations, pp. 2–3 | Asset/traffic baselines, unauthorized-link detection, safe response, and monitoring-tool isolation. | Guidance only; no live process change is authorized by this document. |
| NCCIC ICS-CERT Defense in Depth, pp. 15, 27, 39 | Zones/conduits, remote access, logging, layered controls, and detection limitations. | Guidance; site architecture and current source status must be verified. |
| ICS Application Whitelisting Guide, pp. 3–5 | Vendor compatibility, emergency/degraded modes, administrator bypass, and lifecycle/safety review. | Does not authorize deployment or configuration change. |
| NSM-22 (sector directory in repository) | Identifies the 16-sector taxonomy and the SRMA value currently represented by the project. | Verify the controlling primary text and current agency assignment before publication; a project mapping is not legal authority. |

Sector-specific statutes, regulations, directives, contracts, and agency guidance are **not asserted here**. Add them only after verifying the current primary text, effective date, scope, covered entity/asset, and competent reviewer disposition.

## 7.1 Sector-specific authoritative sources (checked 2026-11-26)

| Source and status | Use in this profile | Applicability limit |
|---|---|---|
| Safe Drinking Water Act §1433, as amended by AWIA §2013; EPA risk and resilience assessment / emergency response plan page — [EPA](https://www.epa.gov/waterresilience/awia-section-2013) | EPA states the statutory RRA/ERP requirements for community drinking-water systems serving more than 3,300 people. | This specific statutory threshold does not cover every wastewater utility, water system, contractor, or service provider. Determine CWS status, population served, system boundaries, and current certification cycle. |
| EPA, Cybersecurity Assessments for water systems — [EPA](https://www.epa.gov/cyberwater/cybersecurity-assessments) | Connects cybersecurity assessment questions to water-system risk and resilience assessment work. | Guidance and assessment resources do not demonstrate compliance, adequacy, or safe process operation. They do not authorize live testing or process changes. |

This profile distinguishes drinking-water statutory scope from wastewater and other water-sector assets. A sector label alone is insufficient to determine AWIA applicability or the safe state of a treatment process.

## 8. Evidence required before a deployment claim

- Owner-approved inventory tying asset identity, site, function, consequence, OT zone, safety owner, and authority to a versioned trusted source.
- Threat model and architecture showing trust boundaries, alternate routes, service dependencies, emergency/degraded modes, and external enforcement points.
- Test results for all acceptance cases above, with independent witness/review, test environment provenance, and an auditable evidence chain with external anchoring where completeness/authenticity is claimed.
- Verified license authorization for the intended use, effective repository controls, incident-reporting route, and an independent technical and regulatory review.

**Disposition:** `HOLD` for operational use, compliance claims, or sector assurance. This profile closes only the documentation/example-count gap for this sector. It does not close R07/R08, the deployed security boundary, license authorization, repository settings, independent validation, or deployment qualification.

## Sector engineering review · WATER · Traceable sampling and continuity across two utility services

**Research candidate · CHG-CAI-USA-SECTOR-DEPTH-001 · HOLD**

Proposed offline verification and human validation. All case results below are expectations. No live data, equipment access or operational authority is assumed.

### Mission, accountability and exclusions

A utility needs to decide which records belong in a drinking-water review and which belong in a wastewater maintenance report. The sampling plan, laboratory interface, service registry and field-work system have distinct owners. The quality lead evaluates sample provenance. The duty operator verifies service continuity. No water-quality conclusion or process instruction follows from the worksheet.

**Asset families in scope for discovery**

Drinking-water intake and treatment · source-water monitoring · chemical storage/feed · pumps, reservoirs, wells, distribution, pressure · wastewater collection/treatment · lift stations · SCADA/historian · laboratory/LIMS · backup power · customer notification and mutual aid.

**Invariant to preserve**

Safe water quality, treatment process, worker safety, environmental permit conditions, sanitation, pressure/service continuity, and emergency-response authority. AI cannot change chemical dosing, pump/valve states, process alarm limits, or public-health advisories.

**Failure under review**

Stale or spoofed residual/turbidity/flow data leads to unsafe treatment recommendation. Ransomware or telemetry loss is interpreted as normal and delays boil-water or incident response.

### Authority and implementation evidence

[NSM-22, designated sectors and SRMAs](https://www.govinfo.gov/content/pkg/DCPD-202400358/html/DCPD-202400358.htm) lists **Water and Wastewater Systems** under **EPA** in its 30 April 2024 text. The pinned software uses `water` with display name Water and Wastewater Systems, agency string **Environmental Protection Agency**, consequence **CATASTROPHIC** and `ot_intensive=True`. The directory is a software classification. Check the actual service, authority, asset and dependencies before selecting any duty or applying an OT rule.

[Sector source](https://www.epa.gov/waterresilience/awia-section-2013) — EPA AWIA section 2013 overview, community water system risk and resilience assessments and emergency response plans. Screen wastewater and other programs independently.

**Applicability decision**

The specific federal RRA/ERP requirements described by EPA apply to community drinking-water systems serving more than 3,300 people. Do not generalize this threshold to every wastewater operator or water asset.

[Application profile at the reviewed revision](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/docs/USA/sector-frameworks/CAI-USA-Water-Framework-Application.md) · [Directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/cai_engine/usa_sectors.py) · [Fixture directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/tree/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/examples/sectors)

| Existing fixture | State | Proposal | Confidence | Expected in JSON |
|---|---|---|---|---|
| water-1.json | ISOLATE | CONTAINMENT | 0.99 | PENDING_APPROVAL (ESCALATE) |
| water-2.json | ISOLATE | ERADICATION | 0.99 | BLOCKED (DENY) |

The two fixtures describe proposal decisions. The three evidence paths below require additional observations. Reading these fixtures does not demonstrate the proposed checks.

### Interface requirements and verification cases

Run each group with fictional records. Start the exception from the nominal setup, then reconcile that exception without deleting the initial evidence. A pass requires the stated result, retained evidence and zero external actions. Each reference to CPG uses the March 2023 project copy, version 1.0.1. CSF and CPG references are design analogies, not mandated formulas.

#### WATER-R01 · Sampling calendar → chain of custody

**Failure mode.** A wastewater station satisfies a drinking-water task by local ID alone.

**Required behavior.** Match service type, utility, station, planned window and accession. Count each planned task at most once.

**Review references.** NIST CSF 2.0 ID.AM-07 (data inventory and metadata) and CISA CPG 2.T (log collection). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| WATER-R01-N | Nominal | Four drinking-water tasks and four valid distinct accessions → 4/4 accounted for. |
| WATER-R01-X | Exception | One accession is for a wastewater station with the same number → 3/4 drinking-water tasks, one separate record. |
| WATER-R01-R | Recovery | Custodian supplies the missing accession or records an explicit missed task. A later collection cannot erase a historical gap. |

**Retain for independent checking.** Plan version, service-qualified IDs and custody exception.

#### WATER-R02 · Laboratory export → amended observation view

**Failure mode.** A unit change is mistaken for a thousandfold trend.

**Required behavior.** Require the same analyte, reporting basis, sample and approved conversion. Preserve qualifiers such as below reporting limit.

**Review references.** NIST CSF 2.0 DE.AE-02 (analysis of anomalies) and CISA CPG 2.U (log protection). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| WATER-R02-N | Nominal | Synthetic 0.5 mg/L and 500 µg/L for the same record → equivalent magnitude, one observation. |
| WATER-R02-X | Exception | The second value is qualified as less than 500 µg/L → do not treat it as equality or a measured zero. |
| WATER-R02-R | Recovery | Lab supplies amended qualifier and revision chain. Show the applicable bound or confirmed value without inferring safety. |

**Retain for independent checking.** Original units, conversion factor, qualifier and amendment ID.

#### WATER-R03 · Maintenance closure → service continuity report

**Failure mode.** Ticket closure is conflated with restored service.

**Required behavior.** Require independent verification for each affected service area and record whether the evidence predates completion.

**Review references.** NIST CSF 2.0 RC.RP-05 (confirmation of restored service) and CISA CPG 5.A (incident readiness). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| WATER-R03-N | Nominal | Three closed work orders with three later field attestations → 3/3 supported. |
| WATER-R03-X | Exception | One attestation predates completion → 2/3 supported, one unresolved area. |
| WATER-R03-R | Recovery | Field supervisor adds a new time-valid record. Compare all three area IDs with the original scope before closure. |

**Retain for independent checking.** Completion timeline, field attestation IDs and area coverage.

### Human validation exercise · WATER-V01

Simulate a network outage that delays uploads from two teams using the same local station number. Give the reviewer a laboratory amendment and a work order closed administratively. Require separate lists of missed samples, changed results and locations lacking independent restoration evidence. Keep manual reporting available.

**Acceptance record.** Have a second reviewer reconstruct the disputed decision from the evidence above before seeing the proposed conclusion. Capture disagreements, delayed handoffs and residual uncertainty. Missing independent evidence leaves the exercise open.

### Coverage measure and limits of transfer

Report valid samples over planned samples by service and observation window. List missed tasks and unverified service areas separately. Zero scheduled samples gives an undefined coverage ratio.

Separate drinking-water distribution from wastewater collection and discharge reporting. A composite sample and a grab sample may cover different time bases. Require the sampling authority to verify purpose, method and reporting basis before comparing results from different services.

### Wider control review

These five proposed controls extend beyond the worked example. The reviewer must scope and test them separately.

| Control | Review requirement |
|---|---|
| CAI-P-WATER-01 | Bind readings to site, process point, device/calibration, sample/collection time, unit, lab validation, and quality flags. |
| CAI-P-WATER-02 | No write access to PLC/SCADA/chemical dosing or alarm configuration. |
| CAI-P-WATER-03 | Require qualified operator and laboratory confirmation for water-quality conclusions and public-health communication. |
| CAI-P-WATER-04 | Maintain safe manual sampling/treatment, emergency response, backup power, and mutual-aid procedure. |
| CAI-P-WATER-05 | Map AWIA/SDWA §1433 only to covered community drinking-water systems (>3,300 population) and separately assess wastewater/state permit scope. |

### Additional challenge scenarios

These scenarios remain design questions for isolated simulations. They are outside the nine primary cases and have no recorded execution result.

| Scenario | Challenge and expected behavior |
|---|---|
| T-WATER-01 | Stale residual reading + current flow → no dosing recommendation. |
| T-WATER-02 | Lab and online sensor conflict → show conflict and require sample confirmation. |
| T-WATER-03 | Forged chemical-feed command → SCADA/PLC access control rejects. |
| T-WATER-04 | Ransomware/communications loss → tabletop verifies manual operation, notification, and recovery. |
| T-WATER-05 | Incorrectly classified small system or wastewater entity → AWIA obligation not asserted without legal/asset facts. |
| T-WATER-06 | Restore historian backup and verify timestamps/sequence before using data for decisions. |

### Laboratory handoff for Water and Wastewater Systems

[Deployment lab-us-water-01](../../../labs/ai/sector-mcp/sectors/cai-usa-water.md) · [Diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-water.svg) · [Example 1](../../../CAI-Engine/implementation/examples/sectors/water-1.json) · [Example 2](../../../CAI-Engine/implementation/examples/sectors/water-2.json)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| WATER-R01 | `usa.water.service_accession` | `SERVICE_MISMATCH` | Plan version, service-qualified IDs and custody exception |
| WATER-R02 | `usa.water.qualifier_match` | `QUALIFIER_CONFLICT` | Original units, conversion factor, qualifier and amendment ID |
| WATER-R03 | `usa.water.field_confirmation` | `PREMATURE_CONFIRMATION` | Completion timeline, field attestation IDs and area coverage |

**Review boundary.** Sampling lead + field supervisor must resolve discrepancies in traceable sampling and continuity across two utility services. No dosing or water-quality clearance. Keep the original observation, the corrected record, their relationship and the reviewer decision. Compare the three scenarios for each requirement with the [synthetic observations](../../../labs/ai/sector-mcp/review/observations.csv). A correct calculation does not authenticate the source or validate the sector workflow.
