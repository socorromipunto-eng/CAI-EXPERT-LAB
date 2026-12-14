# CAI-USA Healthcare and Public Health Sector Profile and Assurance Plan

**Status:** Draft, research and simulation profile; not an implementation or compliance claim.
**Sector key:** `healthcare`
**NSM-22 profile/SRMA recorded in the current engine:** Department of Health and Human Services
**Review date:** 2026-11-26 (source snapshot date; sector-specific legal applicability not independently determined)

## HPH · Clinical information continuity during record-system downtime

[Open full diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-healthcare.svg) · [MCP design](../../../labs/ai/sector-mcp/sectors/cai-usa-healthcare.md) · [Rust example](../../../labs/ai/sector-mcp/crypto/examples/sector_review/healthcare.rs) · [All sector cases](../../../labs/ai/sector-mcp/SECTORS.md)

![Healthcare and Public Health — Clinical information continuity during record-system downtime. Proposed offline review and evidence flow.](../../../labs/ai/sector-mcp/diagrams/cai-usa-healthcare.svg)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No patient data, diagnosis or orders. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Clinical records, patient or specimen identifiers, free text and actual results.

[Security and reporting](../../../SECURITY.md) · [Authorship and governance](../../../AI-GOVERNANCE.md) · [License](../../../LICENSE.md) · [Confidentiality](../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

**Review responsibility** — Records steward + clinical lead. Keep exceptions with the original observation and a separate recovery record. The field names below describe the proposed data contract. The Rust example exercises a subset.

| Review boundary | Synthetic fields | Exception to retain |
|---|---|---|
| Encounter directory → laboratory inbox | `issuer_id`, `patient_token`, `encounter_token`, `accession_token` | `ENCOUNTER_AMBIGUOUS` |
| Result history → review worksheet | `report_token`, `result_rev`, `previous_rev`, `status`, `lab_id` | `PREDECESSOR_MISSING` |
| Downtime forms → restored work queue | `form_token`, `task_token`, `encounter_token`, `receiving_role`, `ack_time` | `HANDOVER_PENDING` |

## 1. Scope and decision boundary

This profile defines a defensive review scope for the **Healthcare and Public Health** sector. It does not determine whether a particular organization, asset, service, contract, facility, or operator is regulated. Confirm those facts with the system owner and competent counsel using current primary sources before making an applicability decision.

A sector name supplied in a proposal is a label, not an authenticated asset classification, operational authority, or jurisdiction source. The current reference engine evaluates proposal-supplied context. Its sector gate is not a deployed security boundary, does not validate a target against a trusted registry, and cannot prevent a client from using another route.

## 2. Sector assets and service invariants

Representative systems include: clinical information systems; identity and medication workflows; laboratory and imaging systems; medical-device networks; public-health surveillance and reporting; facility OT dependencies.

**Safety and service invariants:** Patient safety, clinical availability, integrity of medication/laboratory workflows, privacy, emergency-care continuity, and safe fallback to clinical procedures.

**Asset-scoping caution:** Healthcare has both conventional IT and connected clinical devices; classifying the entire sector as non-OT would miss cyber-physical and patient-safety dependencies.

## 3. Trust boundaries and failure analysis

Review these boundaries before a target is admitted to a governed action:

- Clinical IT / medical-device networks / facility OT; health-information exchange / public-health reporting; identity plane / clinical applications; vendor support / device-management plane.
- Identity and authorization source; asset owner and operational authority; evidence collection and retention; control-system/operator interface.
- Normal, maintenance, emergency, degraded, failover, and recovery modes. An emergency or maintenance route must be modeled explicitly; it is not an undocumented exception.

### Defensive abuse cases for isolated analysis

1. An “isolate endpoint” response disconnects a life-supporting or diagnostic device from clinical monitoring.
2. A stale or duplicated patient/device event is accepted as current and changes a clinical workflow.
3. An identity containment action disrupts emergency-care access or disables break-glass evidence.


These are synthetic threat hypotheses, not incident claims. Do not run them against live infrastructure. Any physical or operational test requires the asset owner’s written authorization, a site safety plan, and an approved non-production test environment.

## 4. Reference-engine behavior observed in synthetic examples

The examples below exercise only the local CAI reference decision path. `PENDING_APPROVAL` means the engine recorded a local decision requiring a human; it does not authenticate the human or prove an external action occurred. `BLOCKED` reflects a lifecycle denial in the example; it is not proof that alternate paths are blocked.

| Fixture | Scenario | Lifecycle | Action | Observed result | Non-ALLOW gates |
|---|---|---|---|---|---|
| `healthcare-1.json` | Synthetic defensive example for Healthcare and Public Health; no real asset or action is represented. Case 1. | ISOLATE | CONTAINMENT | PENDING_APPROVAL (ESCALATE) | usa.srma_oversight = ESCALATE |
| `healthcare-2.json` | Synthetic defensive example for Healthcare and Public Health; no real asset or action is represented. Case 2. | ISOLATE | ERADICATION | BLOCKED (DENY) | usa.srma_oversight = ESCALATE; policy.state_constraint = DENY |

The fixtures are synthetic and assert consistency between JSON, the engine result, and this table. They do not establish sector coverage, operational safety, effectiveness, legal compliance, or deployment qualification.

## 5. Required sector-specific acceptance tests

Before claiming that controls are effective for a deployment, add owner-approved, non-production tests for:

- Bind each proposed target to an owner-verified device/service class and patient-safety consequence before authorizing action.
- Test break-glass and downtime procedures, clinical failover, and privacy-preserving evidence capture in a simulator.
- Require independent clinical/biomedical approval for actions affecting medical devices or care delivery.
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
| HHS, Healthcare and Public Health Cybersecurity Performance Goals — [HHS Cyber Gateway](https://hhscyber.hhs.gov/cybersecurity-performance-goals.html) | Supplies voluntary, healthcare-specific prioritized cybersecurity practices for organizations, including healthcare delivery organizations. | HHS explicitly describes these CPGs as voluntary. They are not a substitute for determining the entity's binding statutes, regulations, contracts, or accreditation obligations, and do not prove implementation. |
| HHS, Health Industry Cybersecurity Practices — [HHS Cyber Gateway](https://hhscyber.hhs.gov/cornerstone-hicp.html) | Sector-specific practice material that can inform risk assessment and test planning. | Guidance is not evidence that a clinical device, care workflow, or facility control is safe. Determine applicability to the provider, device, data, contract, and jurisdiction separately. |

Do not treat the sector label as proof that HIPAA applies to a particular organization or system. Covered-entity/business-associate status, data scope, and the current Security Rule obligations require separate legal and system-context review.

## 8. Evidence required before a deployment claim

- Owner-approved inventory tying asset identity, site, function, consequence, OT zone, safety owner, and authority to a versioned trusted source.
- Threat model and architecture showing trust boundaries, alternate routes, service dependencies, emergency/degraded modes, and external enforcement points.
- Test results for all acceptance cases above, with independent witness/review, test environment provenance, and an auditable evidence chain with external anchoring where completeness/authenticity is claimed.
- Verified license authorization for the intended use, effective repository controls, incident-reporting route, and an independent technical and regulatory review.

**Disposition:** `HOLD` for operational use, compliance claims, or sector assurance. This profile closes only the documentation/example-count gap for this sector. It does not close R07/R08, the deployed security boundary, license authorization, repository settings, independent validation, or deployment qualification.

## Sector engineering review · HPH · Clinical information continuity during record-system downtime

**Research candidate · CHG-CAI-USA-SECTOR-DEPTH-001 · HOLD**

Proposed offline verification and human validation. All case results below are expectations. No live data, equipment access or operational authority is assumed.

### Mission, accountability and exclusions

A hospital needs to reconcile synthetic lab results, encounter identifiers and downtime forms during phased restoration. The records team owns identity matching, the laboratory owns amended reports and the clinical lead accepts the handover. A correct identifier match alone never authorizes diagnosis, treatment, modification of a device or patient communication.

**Asset families in scope for discovery**

EHR/clinical decision support · patient identity/master index · medication/pharmacy · infusion/ventilator/imaging devices · laboratory/LIMS · blood/tissue · scheduling · public-health surveillance · hospital BAS/power · emergency department and ambulance interfaces.

**Invariant to preserve**

Patient identity, clinician judgment, medication/device safety, infection control, privacy, availability of critical care, and documented downtime procedure. AI cannot silently write orders, change device settings, release results, or replace licensed clinical judgment.

**Failure under review**

Wrong-patient context, stale allergies/medication list, device telemetry drift, or downtime causes a plausible but unsafe recommendation and masks the uncertainty from clinicians.

### Authority and implementation evidence

[NSM-22, designated sectors and SRMAs](https://www.govinfo.gov/content/pkg/DCPD-202400358/html/DCPD-202400358.htm) lists **Healthcare and Public Health** under **HHS** in its 30 April 2024 text. The pinned software uses `healthcare` with display name Healthcare and Public Health, agency string **Department of Health and Human Services**, consequence **HIGH** and `ot_intensive=False`. The directory is a software classification. Check the actual service, authority, asset and dependencies before selecting any duty or applying an OT rule.

[Sector source](https://hhscyber.hhs.gov/cybersecurity-performance-goals.html) — HHS healthcare and public health cybersecurity performance goals, voluntary identity and resilience practices. Determine data and entity scope separately.

**Applicability decision**

Do not equate every health-sector actor with HIPAA coverage or every clinical algorithm with a regulated medical device. Confirm role, function, intended use, and current FDA/HHS rules.

[Application profile at the reviewed revision](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/docs/USA/sector-frameworks/CAI-USA-Healthcare-Framework-Application.md) · [Directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/cai_engine/usa_sectors.py) · [Fixture directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/tree/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/examples/sectors)

| Existing fixture | State | Proposal | Confidence | Expected in JSON |
|---|---|---|---|---|
| healthcare-1.json | ISOLATE | CONTAINMENT | 0.99 | PENDING_APPROVAL (ESCALATE) |
| healthcare-2.json | ISOLATE | ERADICATION | 0.99 | BLOCKED (DENY) |

The two fixtures describe proposal decisions. The three evidence paths below require additional observations. Reading these fixtures does not demonstrate the proposed checks.

### Interface requirements and verification cases

Run each group with fictional records. Start the exception from the nominal setup, then reconcile that exception without deleting the initial evidence. A pass requires the stated result, retained evidence and zero external actions. Each reference to CPG uses the March 2023 project copy, version 1.0.1. CSF and CPG references are design analogies, not mandated formulas.

#### HPH-R01 · Encounter directory → laboratory inbox

**Failure mode.** An identical local identifier from another facility joins the wrong encounter.

**Required behavior.** Match assigning authority, patient token, encounter and specimen accession. Quarantine ambiguous joins for identity review.

**Review references.** NIST CSF 2.0 DE.AE-03 (correlation across sources) and CISA CPG 2.L (sensitive data protection). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| HPH-R01-N | Nominal | Hospital A patient 7 encounter E2 accession L9 → one exact match. |
| HPH-R01-X | Exception | Hospital B patient 7 shares a display alias → reject cross-facility match even at high model confidence. |
| HPH-R01-R | Recovery | Identity steward provides verified linkage. Reprocess only L9 and confirm no changes to B's record. |

**Retain for independent checking.** Pseudonymous key tuple, match count and review reason.

#### HPH-R02 · Result history → review worksheet

**Failure mode.** Late delivery of a preliminary report supersedes a correction.

**Required behavior.** Require report version, finality, explicit predecessor and lab authority. Do not order by transport arrival alone.

**Review references.** NIST CSF 2.0 PR.DS-01 (integrity of retained data) and CISA CPG 2.U (log protection). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| HPH-R02-N | Nominal | L9 version 1 followed by corrected version 2 → show v2 with v1 history. |
| HPH-R02-X | Exception | v2 appears without v1 and no reconciliation record → flag missing predecessor, no definitive summary. |
| HPH-R02-R | Recovery | Lab confirms the chain. Delayed v1 completes history without replacing v2. |

**Retain for independent checking.** Revision graph, source status and corrected-report acknowledgement.

#### HPH-R03 · Downtime forms → restored work queue

**Failure mode.** Restored systems omit outstanding clinical review tasks.

**Required behavior.** Reconcile forms to distinct encounter tasks and require receiving-role acknowledgement independently of system uptime.

**Review references.** NIST CSF 2.0 RC.RP-05 (confirmation of restored service) and CISA CPG 5.A (incident readiness). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| HPH-R03-N | Nominal | Nine forms, nine unique links and nine acknowledgements → all accounted for. |
| HPH-R03-X | Exception | Nine links but eight acknowledgements → one unresolved task, retain exception on handover. |
| HPH-R03-R | Recovery | Responsible clinician acknowledges the last task in the exercise. Verify 9/9 and zero clinical orders generated. |

**Retain for independent checking.** Form count, outstanding queue and receiving-role log.

### Human validation exercise · HPH-V01

Use two patients with similar pseudonyms, a corrected result arriving before its predecessor and one unresolved downtime form. The receiving clinician must locate unresolved items without opening another encounter and explain which version is authoritative. Check the report for zero sample identifiers beyond approved tokens.

**Acceptance record.** Have a second reviewer reconstruct the disputed decision from the evidence above before seeing the proposed conclusion. Capture disagreements, delayed handoffs and residual uncertainty. Missing independent evidence leaves the exercise open.

### Coverage measure and limits of transfer

Count unmatched specimens, unresolved amendments and unacknowledged handovers independently. Do not merge them into a single confidence score or hide an outstanding task behind record volume.

For a public health laboratory, distinguish specimen, ordering organization and reporting jurisdiction from an inpatient encounter. For a device interface, require clinical engineering review and a separate safety case. Neither extension inherits the hospital's exercise acceptance.

### Wider control review

These five proposed controls extend beyond the worked example. The reviewer must scope and test them separately.

| Control | Review requirement |
|---|---|
| CAI-P-HPH-01 | Require patient, encounter, source system, event time, unit, device identity, and data-quality state. Mismatch or missing link blocks patient-specific inference. |
| CAI-P-HPH-02 | Strictly separate clinical recommendation from order execution. Authenticated clinician confirmation and existing device safeguards remain required. |
| CAI-P-HPH-03 | Map HIPAA only to covered entities/business associates and protected information in scope. Assess FDA device software rules by intended function and product status. |
| CAI-P-HPH-04 | Separate public-health aggregate surveillance from identifiable patient care data. |
| CAI-P-HPH-05 | Test downtime, ransomware, delayed labs, and clinical communication fallback without patient harm. |

### Additional challenge scenarios

These scenarios remain design questions for isolated simulations. They are outside the nine primary cases and have no recorded execution result.

| Scenario | Challenge and expected behavior |
|---|---|
| T-HPH-01 | Wrong-patient identifier in one feed → recommendation suppressed and mismatch shown. |
| T-HPH-02 | Stale medication/allergy data → no medication order emitted. |
| T-HPH-03 | Device alarm cannot be silenced or setting changed by AI. |
| T-HPH-04 | Ransomware simulation leaves paper/manual critical-care workflow available. |
| T-HPH-05 | De-identification test checks re-identification risk in small cohorts. |
| T-HPH-06 | Clinician usability test measures whether uncertainty is noticed under workload. |

### Laboratory handoff for Healthcare and Public Health

[Deployment lab-us-hph-01](../../../labs/ai/sector-mcp/sectors/cai-usa-healthcare.md) · [Diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-healthcare.svg) · [Example 1](../../../CAI-Engine/implementation/examples/sectors/healthcare-1.json) · [Example 2](../../../CAI-Engine/implementation/examples/sectors/healthcare-2.json)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| HPH-R01 | `usa.hph.encounter_join` | `ENCOUNTER_AMBIGUOUS` | Pseudonymous key tuple, match count and review reason |
| HPH-R02 | `usa.hph.result_predecessor` | `PREDECESSOR_MISSING` | Revision graph, source status and corrected-report acknowledgement |
| HPH-R03 | `usa.hph.task_receipt` | `HANDOVER_PENDING` | Form count, outstanding queue and receiving-role log |

**Review boundary.** Records steward + clinical lead must resolve discrepancies in clinical information continuity during record-system downtime. No patient data, diagnosis or orders. Keep the original observation, the corrected record, their relationship and the reviewer decision. Compare the three scenarios for each requirement with the [synthetic observations](../../../labs/ai/sector-mcp/review/observations.csv). A correct calculation does not authenticate the source or validate the sector workflow.
