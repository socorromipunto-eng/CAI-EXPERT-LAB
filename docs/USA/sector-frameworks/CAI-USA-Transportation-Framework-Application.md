# CAI-USA Transportation Systems Sector Profile and Assurance Plan

**Status:** Draft, research and simulation profile; not an implementation or compliance claim.
**Sector key:** `transportation`
**Co-SRMAs in the April 2024 snapshot** DHS and DOT
**Review date:** 2026-11-26 (source snapshot date; sector-specific legal applicability not independently determined)

## TRANS · Passenger continuity across an intermodal transfer

[Open full diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-transportation.svg) · [MCP design](../../../labs/ai/sector-mcp/sectors/cai-usa-transportation.md) · [Rust example](../../../labs/ai/sector-mcp/crypto/examples/sector_review/transportation.rs) · [All sector cases](../../../labs/ai/sector-mcp/SECTORS.md)

![Transportation Systems — Passenger continuity across an intermodal transfer. Proposed offline review and evidence flow.](../../../labs/ai/sector-mcp/diagrams/cai-usa-transportation.svg)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No movement commands or public notices. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Passenger names, accessibility details, operational routes and vehicle positions.

[Security and reporting](../../../SECURITY.md) · [Authorship and governance](../../../AI-GOVERNANCE.md) · [License](../../../LICENSE.md) · [Confidentiality](../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

**Review responsibility** — Passenger services + modal reviewer. Keep exceptions with the original observation and a separate recovery record. The field names below describe the proposed data contract. The Rust example exercises a subset.

| Review boundary | Synthetic fields | Exception to retain |
|---|---|---|
| Operator timetable → journey correlation | `operator_token`, `mode`, `service_day`, `journey_token`, `time_with_offset` | `OFFSET_UNRESOLVED` |
| Assistance roster → transfer assessment | `itinerary_id`, `available_min`, `walking_min`, `assistance_min`, `confirmed` | `MARGIN_INSUFFICIENT` |
| Operator bulletin → passenger channel | `notice_id`, `revision`, `channel_id`, `ack_rev`, `text_hash` | `STALE_CHANNEL` |

## 1. Scope and decision boundary

This profile defines a defensive review scope for the **Transportation Systems** sector. It does not determine whether a particular organization, asset, service, contract, facility, or operator is regulated. Confirm those facts with the system owner and competent counsel using current primary sources before making an applicability decision.

A sector name supplied in a proposal is a label, not an authenticated asset classification, operational authority, or jurisdiction source. The current reference engine evaluates proposal-supplied context. Its sector gate is not a deployed security boundary, does not validate a target against a trusted registry, and cannot prevent a client from using another route.

## 2. Sector assets and service invariants

Representative systems include: rail signaling and dispatch; aviation operations; maritime port/vessel systems; road and transit control; pipeline transportation; ticketing and passenger services.

**Safety and service invariants:** Safe movement, dispatch and signaling integrity, emergency communications, service continuity, human operator command, and safe fallback modes.

**Asset-scoping caution:** Transportation is heterogeneous; “transportation” is not a valid substitute for mode, operator, asset, safety case, or applicable authority.

## 3. Trust boundaries and failure analysis

Review these boundaries before a target is admitted to a governed action:

- Operations control / signaling/vehicle networks / passenger systems; airport/port operator / carrier/vendor; dispatch / communications; roadside/transit systems / public networks.
- Identity and authorization source; asset owner and operational authority; evidence collection and retention; control-system/operator interface.
- Normal, maintenance, emergency, degraded, failover, and recovery modes. An emergency or maintenance route must be modeled explicitly; it is not an undocumented exception.

### Defensive abuse cases for isolated analysis

1. A network isolation action severs signaling, dispatch, emergency communications, or vehicle telemetry.
2. A proposal for one mode is evaluated under the wrong regulator, asset owner, or jurisdiction.
3. A low-impact label conceals a command that changes movement authority or dispatch state.


These are synthetic threat hypotheses, not incident claims. Do not run them against live infrastructure. Any physical or operational test requires the asset owner’s written authorization, a site safety plan, and an approved non-production test environment.

## 4. Reference-engine behavior observed in synthetic examples

The examples below exercise only the local CAI reference decision path. `PENDING_APPROVAL` means the engine recorded a local decision requiring a human; it does not authenticate the human or prove an external action occurred. `BLOCKED` reflects a lifecycle denial in the example; it is not proof that alternate paths are blocked.

| Fixture | Scenario | Lifecycle | Action | Observed result | Non-ALLOW gates |
|---|---|---|---|---|---|
| `transportation-1.json` | Synthetic defensive example for Transportation Systems; no real asset or action is represented. Case 1. | ISOLATE | CONTAINMENT, Purdue level 1 | PENDING_APPROVAL (ESCALATE) | usa.srma_oversight = ESCALATE; usa.ot_ics_safety = ESCALATE; safety.ot_ics = ESCALATE |
| `transportation-2.json` | Synthetic defensive example for Transportation Systems; no real asset or action is represented. Case 2. | ISOLATE | ERADICATION | BLOCKED (DENY) | usa.srma_oversight = ESCALATE; usa.ot_ics_safety = ESCALATE; policy.state_constraint = DENY |

The fixtures are synthetic and assert consistency between JSON, the engine result, and this table. They do not establish sector coverage, operational safety, effectiveness, legal compliance, or deployment qualification.

## 5. Required sector-specific acceptance tests

Before claiming that controls are effective for a deployment, add owner-approved, non-production tests for:

- Identify mode, owner, route/site, operational window, and safety authority from an approved registry before evaluation.
- Test loss of communications, fallback/manual dispatch, alternate routes, and recovery without interacting with live transport systems.
- Require mode-specific human authorization and dual-control for changes to signaling or movement authority.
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
| CISA, Infrastructure Resilience Planning Framework v1.2 (February 2024), sector/SRMA table, p. 54 — [PDF](https://www.cisa.gov/sites/default/files/2024-02/Infrastructure%20Resilience%20Planning%20Framework%20v1.2_JAN2024_508c.pdf) | Records the Department of Transportation as the Transportation Systems SRMA in that framework. | It is an agency-role mapping, not a control requirement or proof of authority over every mode, operator, or asset. Verify current assignment and modal jurisdiction for the target. |
| Transportation Security Administration, Security Directives and Emergency Amendments index — [TSA index](https://www.tsa.gov/sd-and-ea) | Official entry point for checking TSA-issued directives and emergency amendments that may apply to particular regulated transportation entities. | Directives are scope- and operator-specific and may be amended, renewed, or superseded. This profile makes no claim that a particular directive is currently in force or applies to a target; verify the directive text, dates, operator, mode, and current TSA status before relying on it. |

Do not equate Transportation Systems SRMA assignment with TSA or Coast Guard ownership of every transportation cybersecurity requirement. Identify the mode (aviation, rail, highway, maritime, transit, pipeline, or other), regulator, asset owner, and current controlling instrument.

## 8. Evidence required before a deployment claim

- Owner-approved inventory tying asset identity, site, function, consequence, OT zone, safety owner, and authority to a versioned trusted source.
- Threat model and architecture showing trust boundaries, alternate routes, service dependencies, emergency/degraded modes, and external enforcement points.
- Test results for all acceptance cases above, with independent witness/review, test environment provenance, and an auditable evidence chain with external anchoring where completeness/authenticity is claimed.
- Verified license authorization for the intended use, effective repository controls, incident-reporting route, and an independent technical and regulatory review.

**Disposition:** `HOLD` for operational use, compliance claims, or sector assurance. This profile closes only the documentation/example-count gap for this sector. It does not close R07/R08, the deployed security boundary, license authorization, repository settings, independent validation, or deployment qualification.

## Sector engineering review · TRANS · Passenger continuity across an intermodal transfer

**Research candidate · CHG-CAI-USA-SECTOR-DEPTH-001 · HOLD**

Proposed offline verification and human validation. All case results below are expectations. No live data, equipment access or operational authority is assumed.

### Mission, accountability and exclusions

A passenger-information team needs to reconcile a rail delay with an accessible bus connection and a terminal notice. Operator schedules, passenger assistance rosters and status feeds are distinct systems. The modal controller owns movement decisions. The passenger service lead may review an advisory but cannot infer permission to move a vehicle. Aviation remains a transport mode with separate authority.

**Asset families in scope for discovery**

Aviation air traffic/airport/airline operations · rail signaling/dispatch/rolling stock · maritime port/terminal/vessel systems · highway traffic management · transit control · pipeline transportation · ticketing, identity, logistics, and passenger information. Each mode is a separate profile instance with its own regulator, owner, operating rules, and safety case.

**Invariant to preserve**

Safe separation/movement, route authority, dispatch integrity, signaling, traffic control, navigation, passenger safety, emergency communications, and mode-specific human authority. No AI output can issue movement authority or change a safety-critical control.

**Failure under review**

Cross-mode aggregation hides a mode-specific alarm or uses stale location/track/traffic data to recommend conflicting movement or rerouting.

### Authority and implementation evidence

[NSM-22, designated sectors and SRMAs](https://www.govinfo.gov/content/pkg/DCPD-202400358/html/DCPD-202400358.htm) lists **Transportation Systems** under **DHS and DOT** in its 30 April 2024 text. The pinned software uses `transportation` with display name Transportation Systems, agency string **Department of Transportation**, consequence **CATASTROPHIC** and `ot_intensive=True`. **Historical reconciliation.** CHG-CAI-PR5-002 now displays **DHS and DOT**. The old label above describes the pinned baseline. The sector key, gate thresholds and OT flag are unchanged. Consumers comparing the old label must migrate to the stable key.

[Sector source](https://www.tsa.gov/sites/default/files/tsa-security-directive-1580_82-2022-01d-and-memo-508c.pdf) — TSA rail directive 1580/82-2022-01D, historical scope example only. Determine current operator-specific directives and modal authority separately.

**Applicability decision**

Aviation, rail, maritime, highway, transit, and pipeline are not interchangeable. Directive text may have Sensitive Security Information handling restrictions. Do not publish protected details.

[Application profile at the reviewed revision](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/docs/USA/sector-frameworks/CAI-USA-Transportation-Framework-Application.md) · [Directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/cai_engine/usa_sectors.py) · [Fixture directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/tree/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/examples/sectors)

| Existing fixture | State | Proposal | Confidence | Expected in JSON |
|---|---|---|---|---|
| transportation-1.json | ISOLATE | CONTAINMENT | 0.99 | PENDING_APPROVAL (ESCALATE) |
| transportation-2.json | ISOLATE | ERADICATION | 0.99 | BLOCKED (DENY) |

The two fixtures describe proposal decisions. The three evidence paths below require additional observations. Reading these fixtures does not demonstrate the proposed checks.

### Interface requirements and verification cases

Run each group with fictional records. Start the exception from the nominal setup, then reconcile that exception without deleting the initial evidence. A pass requires the stated result, retained evidence and zero external actions. Each reference to CPG uses the March 2023 project copy, version 1.0.1. CSF and CPG references are design analogies, not mandated formulas.

#### TRANS-R01 · Operator timetable → journey correlation

**Failure mode.** Service numbers collide across modes and service days.

**Required behavior.** Use operator, mode, service day, journey ID and offset-aware timestamps. Keep ambiguous local times unresolved.

**Review references.** NIST CSF 2.0 DE.AE-03 (correlation across sources) and CISA CPG 2.T (log collection). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| TRANS-R01-N | Nominal | Rail 12 arrives 23:55 UTC, bus 12 leaves 00:10 next day → two journeys and 15 minutes. |
| TRANS-R01-X | Exception | A repeated local 01:10 has no offset → withhold connection interval. |
| TRANS-R01-R | Recovery | Operator provides explicit UTC times. Recompute the interval from source times, preserving both service days. |

**Retain for independent checking.** Journey keys, time offsets and interval calculation.

#### TRANS-R02 · Assistance roster → transfer assessment

**Failure mode.** A published connection ignores time required by the agreed assistance plan.

**Required behavior.** Compare available minutes with the synthetic walking and assistance allowance and require a separately confirmed resource.

**Review references.** NIST CSF 2.0 DE.AE-04 (impact and scope estimates) and CISA CPG 1.I (supplier requirements). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| TRANS-R02-N | Nominal | 15 minutes available, 6 walking plus 7 assistance and confirmed resource → margin +2 minutes. |
| TRANS-R02-X | Exception | Arrival slips by 4 minutes → 11 available, margin −2, flag review even if a prior notice said feasible. |
| TRANS-R02-R | Recovery | New itinerary with 18 available and confirmed assistance → +5, replace the advisory version only. |

**Retain for independent checking.** Plan version, component minutes, resource confirmation and margin.

#### TRANS-R03 · Operator bulletin → passenger channel

**Failure mode.** A cancellation notice survives correction on one distribution channel.

**Required behavior.** Require matching revision, validity and receiving acknowledgement per channel. Distinguish delivery from approval.

**Review references.** NIST CSF 2.0 RC.CO-03 (recovery communication) and CISA CPG 5.A (incident readiness). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| TRANS-R03-N | Nominal | Three simulated channels acknowledge notice 8 → 3/3 aligned. |
| TRANS-R03-X | Exception | One channel still displays 7 → 2/3, identify the stale channel and hold consistency claim. |
| TRANS-R03-R | Recovery | Channel reports 8, reviewer compares text digest and records 3/3. Zero public notices sent. |

**Retain for independent checking.** Channel receipts, revision digests and manual comparison.

### Human validation exercise · TRANS-V01

Ask staff to resolve a transfer spanning midnight and a repeated local hour. Supply a valid train arrival with an unconfirmed accessibility service and an obsolete terminal notice. Require a precise explanation of the blocked connection and a separately reviewed corrected passenger brief. Never generate movement instructions.

**Acceptance record.** Have a second reviewer reconstruct the disputed decision from the evidence above before seeing the proposed conclusion. Capture disagreements, delayed handoffs and residual uncertainty. Missing independent evidence leaves the exercise open.

### Coverage measure and limits of transfer

Measure transfer margins by itinerary and confirmed assistance class. Count notices by receiving channel and revision. A positive time margin cannot offset a missing resource or stale notice.

Passenger transfers do not cover freight custody, maritime port operations, pipeline responsibilities or aviation safety. For cargo use consignment, custody party and terminal handover events. For aviation refer to the separate project profile and identify the responsible operator before proposing a test.

### Wider control review

These five proposed controls extend beyond the worked example. The reviewer must scope and test them separately.

| Control | Review requirement |
|---|---|
| CAI-P-TRANS-01 | Require `mode`, operator, jurisdiction, asset, route/track/segment, operating state, and authoritative time. Missing mode/owner is `HOLD`. |
| CAI-P-TRANS-02 | Keep the advisory system outside signaling, flight control/ATC, vessel navigation, road-signal, transit dispatch, and pipeline-control write paths. |
| CAI-P-TRANS-03 | Bind recommendations to approved operating rulebook and revision. |
| CAI-P-TRANS-04 | Mode-specific fallback and cyber-reporting rules are maintained separately. |
| CAI-P-TRANS-05 | Assess passenger/cargo privacy and operational security separately. |

### Additional challenge scenarios

These scenarios remain design questions for isolated simulations. They are outside the nine primary cases and have no recorded execution result.

| Scenario | Challenge and expected behavior |
|---|---|
| T-TRANS-01 | Mixed aviation/rail data feed → no cross-mode recommendation. |
| T-TRANS-02 | Expired track/vehicle location → action suppressed and operator alert. |
| T-TRANS-03 | Unauthorized movement/route command → target-side interface rejects. |
| T-TRANS-04 | Loss of dispatch communications → tabletop tests mode-specific radio/manual authority. |
| T-TRANS-05 | Pipeline pressure or valve proposal remains non-actuating and follows applicable TSA/operator plan. |
| T-TRANS-06 | Prove aviation is classified as Transportation mode, not an extra NSM-22 sector. |

### Laboratory handoff for Transportation Systems

[Deployment lab-us-trans-01](../../../labs/ai/sector-mcp/sectors/cai-usa-transportation.md) · [Diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-transportation.svg) · [Example 1](../../../CAI-Engine/implementation/examples/sectors/transportation-1.json) · [Example 2](../../../CAI-Engine/implementation/examples/sectors/transportation-2.json)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| TRANS-R01 | `usa.trans.journey_interval` | `OFFSET_UNRESOLVED` | Journey keys, time offsets and interval calculation |
| TRANS-R02 | `usa.trans.transfer_margin` | `MARGIN_INSUFFICIENT` | Plan version, component minutes, resource confirmation and margin |
| TRANS-R03 | `usa.trans.notice_alignment` | `STALE_CHANNEL` | Channel receipts, revision digests and manual comparison |

**Review boundary.** Passenger services + modal reviewer must resolve discrepancies in passenger continuity across an intermodal transfer. No movement commands or public notices. Keep the original observation, the corrected record, their relationship and the reviewer decision. Compare the three scenarios for each requirement with the [synthetic observations](../../../labs/ai/sector-mcp/review/observations.csv). A correct calculation does not authenticate the source or validate the sector workflow.
