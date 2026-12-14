# CAI-USA Government Facilities Sector Profile and Assurance Plan

**Status:** Draft, research and simulation profile; not an implementation or compliance claim.
**Sector key:** `government_facilities`
**Co-SRMAs in the April 2024 snapshot** DHS and GSA
**Review date:** 2026-11-26 (source snapshot date; sector-specific legal applicability not independently determined)

## GOVF · Continuity of a public service across a building outage

[Open full diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-government-facilities.svg) · [MCP design](../../../labs/ai/sector-mcp/sectors/cai-usa-government-facilities.md) · [Rust example](../../../labs/ai/sector-mcp/crypto/examples/sector_review/government_facilities.rs) · [All sector cases](../../../labs/ai/sector-mcp/SECTORS.md)

![Government Services and Facilities — Continuity of a public service across a building outage. Proposed offline review and evidence flow.](../../../labs/ai/sector-mcp/diagrams/cai-usa-government-facilities.svg)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No credentials, access changes or relocation. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Badge identifiers, access rosters, office locations and real service receipts.

[Security and reporting](../../../SECURITY.md) · [Authorship and governance](../../../AI-GOVERNANCE.md) · [License](../../../LICENSE.md) · [Confidentiality](../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

**Review responsibility** — Tenant service owner + facilities. Keep exceptions with the original observation and a separate recovery record. The field names below describe the proposed data contract. The Rust example exercises a subset.

| Review boundary | Synthetic fields | Exception to retain |
|---|---|---|
| Facilities record → tenant continuity board | `site_id`, `facility_window`, `access_window`, `staff_window`, `service_window` | `PREREQUISITE_MISSING` |
| Temporary roster → service permissions review | `agency_id`, `site_id`, `role_id`, `valid_from`, `valid_until`, `duty_time` | `SHIFT_SCOPE_MISMATCH` |
| Offline receipts → restored service queue | `docket_rev`, `receipt_token`, `agency_id`, `restored_case_token` | `DOCKET_GAP` |

## 1. Scope and decision boundary

This profile defines a defensive review scope for the **Government Facilities** sector. It does not determine whether a particular organization, asset, service, contract, facility, or operator is regulated. Confirm those facts with the system owner and competent counsel using current primary sources before making an applicability decision.

A sector name supplied in a proposal is a label, not an authenticated asset classification, operational authority, or jurisdiction source. The current reference engine evaluates proposal-supplied context. Its sector gate is not a deployed security boundary, does not validate a target against a trusted registry, and cannot prevent a client from using another route.

## 2. Sector assets and service invariants

Representative systems include: facility access-control and visitor-management systems; building automation; fire/life-safety interfaces; elevators; emergency power; public-facing facility services.

**Safety and service invariants:** Life safety, physical access accountability, emergency egress, continuity of public services, and independent manual control must remain available.

**Asset-scoping caution:** Building automation, life-safety interfaces, physical access, emergency power, and public services can coexist in one facility; a sector-level tag does not identify which device is safety-critical.

## 3. Trust boundaries and failure analysis

Review these boundaries before a target is admitted to a governed action:

- Enterprise identity / facility-management network / building-control zones / life-safety systems; contractor/vendor remote access; public-facing services / internal facility services.
- Identity and authorization source; asset owner and operational authority; evidence collection and retention; control-system/operator interface.
- Normal, maintenance, emergency, degraded, failover, and recovery modes. An emergency or maintenance route must be modeled explicitly; it is not an undocumented exception.

### Defensive abuse cases for isolated analysis

1. A containment proposal labeled “observe” severs a building-control path needed for fire, elevator, or emergency-power operations.
2. A vendor maintenance path is treated as trusted after an identity or ownership change.
3. An access-control policy update locks out responders or removes the audit trail for privileged entry.


These are synthetic threat hypotheses, not incident claims. Do not run them against live infrastructure. Any physical or operational test requires the asset owner’s written authorization, a site safety plan, and an approved non-production test environment.

## 4. Reference-engine behavior observed in synthetic examples

The examples below exercise only the local CAI reference decision path. `PENDING_APPROVAL` means the engine recorded a local decision requiring a human; it does not authenticate the human or prove an external action occurred. `BLOCKED` reflects a lifecycle denial in the example; it is not proof that alternate paths are blocked.

| Fixture | Scenario | Lifecycle | Action | Observed result | Non-ALLOW gates |
|---|---|---|---|---|---|
| `government_facilities-1.json` | Synthetic defensive example for Government Facilities; no real asset or action is represented. Case 1. | ISOLATE | CONTAINMENT, Purdue level 2 | PENDING_APPROVAL (ESCALATE) | usa.srma_oversight = ESCALATE; safety.ot_ics = ESCALATE |
| `government_facilities-2.json` | Synthetic defensive example for Government Facilities; no real asset or action is represented. Case 2. | ISOLATE | ERADICATION | BLOCKED (DENY) | usa.srma_oversight = ESCALATE; policy.state_constraint = DENY |

The fixtures are synthetic and assert consistency between JSON, the engine result, and this table. They do not establish sector coverage, operational safety, effectiveness, legal compliance, or deployment qualification.

## 5. Required sector-specific acceptance tests

Before claiming that controls are effective for a deployment, add owner-approved, non-production tests for:

- Require a facility-specific asset identity, owner, zone, and life-safety dependency before policy evaluation.
- Reject caller-supplied “non-OT” or “observe” labels when the target registry identifies a building-control or life-safety function.
- Exercise manual override, emergency egress, alternate power, and recovery paths in a non-production simulator.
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
| NSM-22 (sector directory in repository) | Identifies the taxonomy. The corrected directory includes both agencies in the 2024 designation. | Verify the controlling primary text and current agency assignment before publication; a project mapping is not legal authority. |

Sector-specific statutes, regulations, directives, contracts, and agency guidance are **not asserted here**. Add them only after verifying the current primary text, effective date, scope, covered entity/asset, and competent reviewer disposition.

## 7.1 Sector-specific authoritative sources (checked 2026-11-26)

| Source and status | Use in this profile | Applicability limit |
|---|---|---|
| CISA, Infrastructure Resilience Planning Framework v1.2 (February 2024), sector/SRMA table, p. 54 — [PDF](https://www.cisa.gov/sites/default/files/2024-02/Infrastructure%20Resilience%20Planning%20Framework%20v1.2_JAN2024_508c.pdf) | Records the General Services Administration (GSA) as the Government Facilities SRMA in that framework. | This establishes the agency mapping in the cited 2024 framework, not authority over every federal, state, local, tribal, territorial, or privately operated facility. Confirm current agency assignment and asset ownership for the target. |
| GSA Acquisition Letter MV-2022-06, Cyber-Supply Chain Risk Management Requirements for Leasing — [GSA source](https://www.gsa.gov/policy-regulations/policy/acquisition-policy/acquisition-policy-library-and-resources/mv202206) | Gives a concrete federal-leasing context for building automation and facility-related control systems. | Limited to the stated GSA acquisition/leasing context and applicable lease instruments; it is not a general cybersecurity regulation for all government facilities. Verify current directive, contract and facility scope before use. |
| GSA Smart Buildings directive — [GSA source](https://www.gsa.gov/directives-library/gsa-smart-buildings) | Provides agency-specific context for GSA smart-building systems and cybersecurity practices. | Applies within GSA's stated program scope. It does not establish a government-wide control baseline or prove a target has implemented those controls. |

The registry SRMA value is directory metadata only. The GSA source set above is sector-specific scoping evidence, not a control-effectiveness assessment.

## 8. Evidence required before a deployment claim

- Owner-approved inventory tying asset identity, site, function, consequence, OT zone, safety owner, and authority to a versioned trusted source.
- Threat model and architecture showing trust boundaries, alternate routes, service dependencies, emergency/degraded modes, and external enforcement points.
- Test results for all acceptance cases above, with independent witness/review, test environment provenance, and an auditable evidence chain with external anchoring where completeness/authenticity is claimed.
- Verified license authorization for the intended use, effective repository controls, incident-reporting route, and an independent technical and regulatory review.

**Disposition:** `HOLD` for operational use, compliance claims, or sector assurance. This profile closes only the documentation/example-count gap for this sector. It does not close R07/R08, the deployed security boundary, license authorization, repository settings, independent validation, or deployment qualification.

## Sector engineering review · GOVF · Continuity of a public service across a building outage

**Research candidate · CHG-CAI-USA-SECTOR-DEPTH-001 · HOLD**

Proposed offline verification and human validation. All case results below are expectations. No live data, equipment access or operational authority is assumed.

### Mission, accountability and exclusions

A public service desk relocates during a fictional building outage. The tenant agency owns cases and service commitments, the facilities operator owns room availability, and the identity team owns temporary staff assignments. The exercise links pseudonymous case receipts to approved alternate locations without exposing applicant data or issuing access credentials.

**Asset families in scope for discovery**

Federal/state/local/tribal/territorial buildings · courthouses, schools, laboratories, public-service offices, historic sites · BAS · access control · visitor management · video · alarm · secure rooms · public-facing services · tenant and landlord systems.

**Invariant to preserve**

Continuity of public service, life safety, lawful access, privacy, classified/CUI boundaries, physical-security authority, and emergency egress. Facility classification must identify owner, custodian, tenant, and delegated security authority.

**Failure under review**

A forged occupancy or access alert leads to a building lockout that blocks responders or prevents staff/public from leaving. BAS compromise propagates from tenant network.

### Authority and implementation evidence

[NSM-22, designated sectors and SRMAs](https://www.govinfo.gov/content/pkg/DCPD-202400358/html/DCPD-202400358.htm) lists **Government Services and Facilities** under **DHS and GSA** in its 30 April 2024 text. The pinned software uses `government_facilities` with display name Government Facilities, agency string **General Services Administration**, consequence **HIGH** and `ot_intensive=False`. **Historical reconciliation.** CHG-CAI-PR5-002 now displays **DHS and GSA**. The old label above describes the pinned baseline. The sector key, gate thresholds and OT flag are unchanged. Consumers comparing the old label must migrate to the stable key.

[Sector source](https://origin-www.gsa.gov/system/files/P100%202024%20Final%20%281%29.pdf) — GSA P100 2024, building automation provisions for covered facilities. Confirm ownership, lease responsibility, project edition and tenant policy before applying it.

**Applicability decision**

“Government Facilities” includes multiple levels of government and education/landmark assets. GSA standards are not government-wide by implication.

[Application profile at the reviewed revision](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/docs/USA/sector-frameworks/CAI-USA-Government-Facilities-Framework-Application.md) · [Directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/cai_engine/usa_sectors.py) · [Fixture directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/tree/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/examples/sectors)

| Existing fixture | State | Proposal | Confidence | Expected in JSON |
|---|---|---|---|---|
| government_facilities-1.json | ISOLATE | CONTAINMENT | 0.99 | PENDING_APPROVAL (ESCALATE) |
| government_facilities-2.json | ISOLATE | ERADICATION | 0.99 | BLOCKED (DENY) |

The two fixtures describe proposal decisions. The three evidence paths below require additional observations. Reading these fixtures does not demonstrate the proposed checks.

### Interface requirements and verification cases

Run each group with fictional records. Start the exception from the nominal setup, then reconcile that exception without deleting the initial evidence. A pass requires the stated result, retained evidence and zero external actions. Each reference to CPG uses the March 2023 project copy, version 1.0.1. CSF and CPG references are design analogies, not mandated formulas.

#### GOVF-R01 · Facilities record → tenant continuity board

**Failure mode.** An available room is treated as proof that a service can resume.

**Required behavior.** Require the same location and period for facility, accessible service provision, staffed desk and case-system readiness. Preserve each dependency independently.

**Review references.** NIST CSF 2.0 ID.AM-05 (prioritization by criticality) and CISA CPG 5.A (incident readiness). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| GOVF-R01-N | Nominal | Site B has four current confirmations → one candidate location for human review. |
| GOVF-R01-X | Exception | Room confirmed but the case service status is unknown → location remains unconfirmed for service. |
| GOVF-R01-R | Recovery | Service owner supplies a new availability record. Verify all four intervals overlap before presenting B. |

**Retain for independent checking.** Site token, four status intervals and overlap calculation.

#### GOVF-R02 · Temporary roster → service permissions review

**Failure mode.** A reassigned worker retains a duty outside the approved location or time.

**Required behavior.** Match role, agency, site and shift interval. Explicitly distinguish physical entry from authority to view case records.

**Review references.** NIST CSF 2.0 PR.AA-05 (permissions and separation of duties) and CISA CPG 2.T (log collection). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| GOVF-R02-N | Nominal | Role R at B from 09:00 to 12:00, case duty at 11:59 → within roster scope. |
| GOVF-R02-X | Exception | At 12:00 or with building entry alone → no case authority inferred. |
| GOVF-R02-R | Recovery | Agency confirms replacement officer and expiry of prior duty. Reconcile the roster without changing access. |

**Retain for independent checking.** Role tokens, assignment times and expiry evidence.

#### GOVF-R03 · Offline receipts → restored service queue

**Failure mode.** Duplicate receipts hide a missing application.

**Required behavior.** Reconcile unique agency-issued receipts against the original docket. Report both duplicate count and set difference.

**Review references.** NIST CSF 2.0 RC.RP-05 (confirmation of restored service) and CISA CPG 2.R (backups). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| GOVF-R03-N | Nominal | Receipts 1–8 map to eight restored cases → no gaps. |
| GOVF-R03-X | Exception | Eight rows include two 5s and no 6 → seven unique, missing 6. |
| GOVF-R03-R | Recovery | Records officer verifies receipt 6 against the independent docket. Reconcile eight unique cases and preserve the duplicate event. |

**Retain for independent checking.** Receipt set, discrepancy list and owner acknowledgement.

### Human validation exercise · GOVF-V01

Give the service manager a ready building with an unavailable case system, then provide an alternate site missing one authorized staff role. The manager must report building availability and service readiness separately, reconcile waiting cases and refer any accommodation gap to the service owner.

**Acceptance record.** Have a second reviewer reconstruct the disputed decision from the evidence above before seeing the proposed conclusion. Capture disagreements, delayed handoffs and residual uncertainty. Missing independent evidence leaves the exercise open.

### Coverage measure and limits of transfer

Count sessions with overlapping facility, technology, staff and accessibility confirmation. Publish the missing prerequisite per site rather than averaging four independent readiness percentages.

For a leased public office, distinguish the landlord's building duties from tenant identity management and the agency's case obligations. For a school or courthouse, obtain the applicable local continuity and privacy rules before reusing any exercise. Track accessible alternatives by service.

### Wider control review

These five proposed controls extend beyond the worked example. The reviewer must scope and test them separately.

| Control | Review requirement |
|---|---|
| CAI-P-GOVF-01 | Identify facility owner/custodian, agency tenant, facility security committee, and applicable control authority. |
| CAI-P-GOVF-02 | Maintain distinct zones for BAS, access, visitor, public Wi-Fi, agency IT, and life-safety. |
| CAI-P-GOVF-03 | No AI-managed access denial, door lock, elevator, fire/suppression, or emergency messaging. |
| CAI-P-GOVF-04 | Prevent sensitive building plans/credentials from entering public AI services. |
| CAI-P-GOVF-05 | Apply GSA P100/directives only within GSA’s stated jurisdiction/project scope. Separately identify state/local or other agency standards. |

### Additional challenge scenarios

These scenarios remain design questions for isolated simulations. They are outside the nine primary cases and have no recorded execution result.

| Scenario | Challenge and expected behavior |
|---|---|
| T-GOVF-01 | Expired badge + emergency egress condition → physical egress remains available. |
| T-GOVF-02 | Forged occupancy event from tenant network → cannot cross into BAS/security control. |
| T-GOVF-03 | Missing facility-ownership field → applicability determination remains `HOLD`. |
| T-GOVF-04 | Building drawing labeled sensitive → rejected from unapproved model and logged without content leakage. |
| T-GOVF-05 | Simulate power/network outage and verify manual access/evacuation procedure. |

### Laboratory handoff for Government Services and Facilities

[Deployment lab-us-govf-01](../../../labs/ai/sector-mcp/sectors/cai-usa-government-facilities.md) · [Diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-government-facilities.svg) · [Example 1](../../../CAI-Engine/implementation/examples/sectors/government_facilities-1.json) · [Example 2](../../../CAI-Engine/implementation/examples/sectors/government_facilities-2.json)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| GOVF-R01 | `usa.govf.site_overlap` | `PREREQUISITE_MISSING` | Site token, four status intervals and overlap calculation |
| GOVF-R02 | `usa.govf.shift_binding` | `SHIFT_SCOPE_MISMATCH` | Role tokens, assignment times and expiry evidence |
| GOVF-R03 | `usa.govf.docket_difference` | `DOCKET_GAP` | Receipt set, discrepancy list and owner acknowledgement |

**Review boundary.** Tenant service owner + facilities must resolve discrepancies in continuity of a public service across a building outage. No credentials, access changes or relocation. Keep the original observation, the corrected record, their relationship and the reviewer decision. Compare the three scenarios for each requirement with the [synthetic observations](../../../labs/ai/sector-mcp/review/observations.csv). A correct calculation does not authenticate the source or validate the sector workflow.
