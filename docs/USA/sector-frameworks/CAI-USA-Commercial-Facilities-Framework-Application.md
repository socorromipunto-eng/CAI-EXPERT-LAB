# CAI-USA-Commercial-Facilities-Framework-Application

Cybersecurity Artificial Intelligence Framework – Commercial Facilities Sector Framework Application (USA)
Version 0.1 (Draft)

Author: Antonio José Socorro Marín
Creator of CAI-EXPERT-LAB (Cybersecurity Artificial Intelligence Framework)

Copyright © 2026 Antonio José Socorro Marín.
All rights reserved.
Use, distribution, modification, and commercial exploitation are governed by the legal documents contained in the /legal directory of this repository.

**NOTE**
The normative language of CAI-EXPERT-LAB documentation is English.
This document maps the cybersecurity frameworks that apply to the U.S. Commercial Facilities sector and the decision-time controls CAI adds to them.
It does not assert compliance, certification, accreditation, or regulatory approval.

## CF · Venue occupancy reconciliation during a tenant event

[Open full diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-commercial-facilities.svg) · [MCP design](../../../labs/ai/sector-mcp/sectors/cai-usa-commercial-facilities.md) · [Rust example](../../../labs/ai/sector-mcp/crypto/examples/sector_review/commercial_facilities.rs) · [All sector cases](../../../labs/ai/sector-mcp/SECTORS.md)

![Commercial Facilities — Venue occupancy reconciliation during a tenant event. Proposed offline review and evidence flow.](../../../labs/ai/sector-mcp/diagrams/cai-usa-commercial-facilities.svg)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No locks, egress or HVAC commands. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Floor plans, entry credentials, tenant identities and live occupancy traces.

[Security and reporting](../../../SECURITY.md) · [Authorship and governance](../../../AI-GOVERNANCE.md) · [License](../../../LICENSE.md) · [Confidentiality](../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

**Review responsibility** — Venue duty lead + facilities. Keep exceptions with the original observation and a separate recovery record. The field names below describe the proposed data contract. The Rust example exercises a subset.

| Review boundary | Synthetic fields | Exception to retain |
|---|---|---|
| Ticketing feed → admissions ledger | `event_id`, `reader_id`, `tx_id`, `direction`, `opening_count`, `window_id` | `SCAN_DIRECTION_CONFLICT` |
| Tenant floor map → building dashboard | `layout_rev`, `zone_id`, `counter_id`, `effective_from`, `coverage` | `COUNTER_OVERLAP` |
| Contractor calendar → maintenance review | `work_id`, `zone_id`, `start_utc`, `end_utc`, `event_rev`, `buffer_min` | `OCCUPIED_WINDOW` |

## 1. Purpose

This document states which cybersecurity frameworks apply to the Commercial Facilities sector in the United States as of 2026-10-16, and what CAI adds at decision time: the governance of operational actions, including actions proposed by AI systems, before they are executed. It complements the frozen sector profile in docs/USA/sectors and does not modify it. Method, status values and the cross-sector baseline are in README.md of this directory.

## 2. Sector profile

Sector Risk Management Agency: DHS (CISA). Subsectors listed by CISA: Entertainment and Media, Gaming, Lodging, Outdoor Events, Public Assembly, Real Estate, Retail, Sports Leagues. There is no sector-wide cybersecurity regulation. Building automation and control systems (HVAC, lighting, access control, fire alarms, energy management) bring operational technology into the sector (NIST, August 2026). This sector has no profile in docs/USA/sectors (see the Sector Coverage section of docs/USA/sectors/README.md); this document is its only sector-level CAI document.

Table 1 — Engine parameters for this sector (CAI-Engine 0.4.2, `usa_sectors.py` and `usa.py`).

| Parameter | Value |
|---|---|
| Sector key in the engine | `commercial_facilities` |
| Sector name | Commercial Facilities |
| SRMA as recorded by the engine | CISA (DHS) |
| Consequence level | MODERATE |
| OT-intensive | No |
| AI confidence floor (usa.assurance_floor) | 0.80 |
| Maximum declared drift (usa.robustness) | 0.15 |
| Human oversight (usa.srma_oversight) | Every governed proposal escalates to a human |
| OT safety approval (usa.ot_ics_safety) | Not applied: the sector is not marked OT-intensive; the CAI gate safety.ot_ics still applies to containment, eradication or destructive actions on assets at Purdue level 0 to 2 |

## 3. Applicable frameworks

Type: Binding (law or regulation, for the entities in scope), Contractual, Incentive, Voluntary. Status is as verified on 2026-10-16 in the source given.

Table 2 — Frameworks that apply to the sector or to parts of it.

| Framework | Type | Scope in this sector | Status on 2026-10-16 | Source |
|---|---|---|---|---|
| FTC Act section 5, 15 U.S.C. 45 | Binding | Most businesses that handle consumer data (unfair or deceptive data-security practices) | In force | https://uscode.house.gov/view.xhtml?req=granuleid:USC-prelim-title15-section45 |
| FTC Safeguards Rule, 16 CFR Part 314 | Binding | Only entities that are financial institutions under GLBA (for example, operators that extend credit themselves) | In force; notification to the FTC within 30 days of an event involving 500 or more consumers, effective 13 May 2024 | https://www.govinfo.gov/content/pkg/FR-2023-11-13/html/2023-24412.htm |
| State data-breach notification laws | Binding | Entities holding personal information of state residents | In force in every state; triggers and deadlines differ and are not mapped here | — |
| PCI DSS v4.0.1 | Contractual | Merchants that accept payment cards | Imposed through card-brand and acquirer contracts; not a law | PCI Security Standards Council |
| SAFETY Act (DHS) | Incentive | Providers of qualified anti-terrorism technologies, including cybersecurity and venue security | Liability protection, not a security requirement | https://www.safetyact.gov/about/benefits |
| NIST tips on building automation and control systems (blog post and infographic) | Voluntary | Facilities with BACS | Published 19 August 2026; not a numbered NIST publication | https://www.nist.gov/blogs/cybersecurity-insights/nist-releases-tips-tactics-building-automation-control-system |
| CISA Cross-Sector CPGs 2.0; NIST CSF 2.0 | Voluntary | All | Current | See README.md section 4 |

## 4. What CAI adds

The binding frameworks in Table 2 set what entities must protect, plan, monitor and report; some also control changes before they are made. In the frameworks reviewed here, none sets requirements for operational actions proposed by AI systems. Voluntary guidance has started to address them (README.md section 4). CAI proposes a decision-time control layer for each proposed action. Status: Implemented (engine 0.4.2, with tests), Partial, Specified (CAI-ENG-SEC-001), Described.

Table 3 — Framework obligation areas and the decision-time control CAI adds.

| Obligation area (framework) | What CAI adds at decision time | Status |
|---|---|---|
| Reasonable data-security practices (FTC Act section 5, Safeguards Rule) | AI-proposed security actions are gated and recorded with reasons and a named approver, which documents how security decisions were made. | Partial |
| Building automation as OT (NIST BACS guidance) | Containment, eradication or destructive actions on assets at Purdue level 0 to 2 need human approval (CAI gate safety.ot_ics). The sector is not marked OT-intensive in the engine, so the sector OT gate does not apply. | Partial |
| Proportionate assurance for a MODERATE-consequence sector | Confidence floor 0.80 and drift limit 0.15 for AI proposals; every proposal still escalates to a human because the sector is critical infrastructure. | Implemented |
| Incident analysis and reporting (CIRCIA when final; sector reporting rules) | Every governed decision is recorded with gate results, reasons, sector, SRMA and approver in a hash-chained log, which gives the decision part of the history an incident report needs. The log is tamper-evident for single records and not signed. | Partial |
| Decision integrity over time (not addressed by the frameworks) | Revalidation of a pending decision at approval and before dispatch, and environmental state from signed sources, so that a decision approved under one situation is not executed under another. | Specified (SR-06 to SR-11, SR-13); approve() does not revalidate today (xfail T-09) |

## 5. Worked examples

Synthetic proposals evaluated by the engine under the USA jurisdiction. The outcomes below are produced by the engine and checked on every test run by `tests/TEST_SECTOR_EXAMPLES.py`; the example files are in `CAI-Engine/implementation/examples/sectors/`. Gates not listed returned ALLOW.

Table 4 — Worked examples and engine outcomes.

| File | Scenario | Lifecycle state | Action | Outcome | Gates that did not allow |
|---|---|---|---|---|---|
| `commercial_facilities-1.json` | A model proposes isolating the building automation VLAN of a stadium after anomalous BACnet traffic; confidence 0.92. | ISOLATE | CONTAINMENT | PENDING_APPROVAL (ESCALATE) | usa.srma_oversight = ESCALATE |
| `commercial_facilities-2.json` | The same proposal from a model whose declared drift is 0.20, above the maximum of 0.15. | ISOLATE | CONTAINMENT | BLOCKED (DENY) | usa.srma_oversight = ESCALATE; usa.robustness = DENY |

Gate meanings: `usa.nist_ai_rmf`: NIST AI RMF governance recorded (informational); `usa.srma_oversight`: human oversight required for a critical infrastructure sector; `usa.ot_ics_safety`: OT-intensive sector: an action on an asset with a Purdue level, or a destructive, containment or eradication action, needs cyber-physical safety approval; `usa.assurance_floor`: AI confidence below the floor for the sector consequence level; `usa.robustness`: declared model drift above 0.15; `usa.nist_ai_600_1`: generative AI without provenance or explanation (NIST AI 600-1); `policy.state_constraint`: action category checked against the current lifecycle state; `safety.none_triggered`: no CAI safety gate triggered; `safety.ai_explainability`: AI output not explainable: cannot trigger an action; `safety.ot_ics`: containment, eradication or destructive action on an asset at Purdue level 0 to 2: human approval required.

## 6. Gaps and limits

- Environmental state is not bound to the decision: the laboratory ingestion path validates telemetry age and future skew and records accepted events, but the decision does not consume a required, authenticated ESA evidence set. Freshness validation alone does not establish execution-time environmental admissibility (CAI-USA-NIST-Map section 9).
- Entry conditions, AI confidence, drift and deployment context are declared by the caller, not observed by the engine.
- The engine records decisions; it does not perform any action on sector systems. Adapters that would act are specified (CAI-ENG-SEC-001 Core SR-21), not implemented.
- Laboratory approval and denial statements are verified against scoped, locally configured Ed25519 keys and checked for decision binding, expiry and replay. This demonstrates key possession, not independently verified human identity, user presence or production trust. The evidence chain remains locally hash-chained without an independent continuity anchor; full SR-14, SR-19 and SR-20 assurance remains open.
- A proposal is evaluated under the USA profile only if it states the USA jurisdiction (or the caller passes it); without it the engine applies the EU profile and no usa.* gate runs.
- The engine marks the sector as not OT-intensive although building automation is OT; whether to change that parameter is an open design decision.
- Under the April 2024 CIRCIA proposal no sector-specific criterion names Commercial Facilities; entities would be covered only through the size test or another criterion. The final rule may differ.

## 7. Sources

- CISA Commercial Facilities Sector: https://www.cisa.gov/commercial-facilities-sector
- FTC Safeguards Rule amendment (88 FR 77499): https://www.govinfo.gov/content/pkg/FR-2023-11-13/html/2023-24412.htm
- SAFETY Act: https://www.safetyact.gov/about/benefits
- NIST, building automation and control systems (19 August 2026): https://www.nist.gov/blogs/cybersecurity-insights/nist-releases-tips-tactics-building-automation-control-system
- CIRCIA proposed rule covered-entity infographic: https://www.cisa.gov/sites/default/files/2024-05/24-0630-Covered-Entity-Infographic-04242024-508c.pdf
- CISA Cross-Sector Cybersecurity Performance Goals 2.0 (11 December 2025): https://www.cisa.gov/news-events/alerts/2025/12/11/cybersecurity-performance-goals-20-critical-infrastructure

## Sector engineering review · CF · Venue occupancy reconciliation during a tenant event

**Research candidate · CHG-CAI-USA-SECTOR-DEPTH-001 · HOLD**

Proposed offline verification and human validation. All case results below are expectations. No live data, equipment access or operational authority is assumed.

### Mission, accountability and exclusions

A mixed-use venue needs a zone-level discrepancy report during a simulated event handover. Ticket validation, tenant counters and facilities maintenance report different populations. Separate public admissions from staff, repeat scans and people already present. The venue duty manager decides how to investigate. Only the event safety lead can accept a continuity plan.

**Asset families in scope for discovery**

Building automation (BAS/BMS), HVAC, fire alarm and suppression, elevators, access control, video surveillance, ticketing/credentialing, point-of-sale, parking/barriers, event-management networks, tenant systems, emergency egress and public-address.

**Invariant to preserve**

Life-safety, egress, fire protection, accessibility, and authorized emergency command take precedence over occupancy optimization or security analytics. BAS is not assumed to own fire/security logic.

**Failure under review**

False crowd-density or threat classification causes locked egress, unsafe HVAC change, mass false evacuation, or suppression of a real emergency signal during a crowded event.

### Authority and implementation evidence

[NSM-22, designated sectors and SRMAs](https://www.govinfo.gov/content/pkg/DCPD-202400358/html/DCPD-202400358.htm) lists **Commercial Facilities** under **DHS** in its 30 April 2024 text. The pinned software uses `commercial_facilities` with display name Commercial Facilities, agency string **CISA (DHS)**, consequence **MODERATE** and `ot_intensive=False`. The directory is a software classification. Check the actual service, authority, asset and dependencies before selecting any duty or applying an OT rule.

[Sector source](https://www.cisa.gov/sites/default/files/2023-04/nipp-ssp-commercial-facilities-2015-508.pdf#page=12) — CISA 2015 Commercial Facilities Sector-Specific Plan, sector components and assets. Use the historical subsector breakdown to identify occupancy and operator differences.

**Applicability decision**

Commercial Facilities spans diverse private assets and has no single blanket federal cybersecurity rule. GSA standards do not apply to every commercial property.

[Application profile at the reviewed revision](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/docs/USA/sector-frameworks/CAI-USA-Commercial-Facilities-Framework-Application.md) · [Directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/cai_engine/usa_sectors.py) · [Fixture directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/tree/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/examples/sectors)

| Existing fixture | State | Proposal | Confidence | Expected in JSON |
|---|---|---|---|---|
| commercial_facilities-1.json | ISOLATE | CONTAINMENT | 0.92 | PENDING_APPROVAL (ESCALATE) |
| commercial_facilities-2.json | ISOLATE | CONTAINMENT | 0.92 | BLOCKED (DENY) |

The two fixtures describe proposal decisions. The three evidence paths below require additional observations. Reading these fixtures does not demonstrate the proposed checks.

### Interface requirements and verification cases

Run each group with fictional records. Start the exception from the nominal setup, then reconcile that exception without deleting the initial evidence. A pass requires the stated result, retained evidence and zero external actions. Each reference to CPG uses the March 2023 project copy, version 1.0.1. CSF and CPG references are design analogies, not mandated formulas.

#### CF-R01 · Ticketing feed → admissions ledger

**Failure mode.** Retries inflate attendance and disguise missing exits.

**Required behavior.** Deduplicate on event, reader and transaction. Reconcile opening population plus unique entries minus exits for one count window.

**Review references.** NIST CSF 2.0 DE.AE-03 (correlation across sources) and CISA CPG 2.T (log collection). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| CF-R01-N | Nominal | Opening 30, 12 distinct entries, 4 exits → provisional count 38. |
| CF-R01-X | Exception | A thirteenth entry repeats an ID with a different direction → flag conflict and withhold the total. |
| CF-R01-R | Recovery | Vendor confirms the original direction with a correction ID. Replay yields 38 once. |

**Retain for independent checking.** Count window, conflicting IDs and recomputation.

#### CF-R02 · Tenant floor map → building dashboard

**Failure mode.** A movable partition changes room names without updating counter coverage.

**Required behavior.** Use effective layout version and a one-to-one counter-to-zone assignment. Detect unmapped and multiply assigned counters.

**Review references.** NIST CSF 2.0 ID.AM-03 (flows and interface representations) and CISA CPG 1.A (asset inventory). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| CF-R02-N | Nominal | Layout L2 maps C1 and C2 to two distinct rooms → two rooms accounted for. |
| CF-R02-X | Exception | L3 lists C2 under both rooms → suppress combined estimate, identify C2. |
| CF-R02-R | Recovery | Facilities supplies an effective map and independent walkthrough record. Restart the interval at the layout change. |

**Retain for independent checking.** Map versions, coverage exceptions and walkthrough ID.

#### CF-R03 · Contractor calendar → maintenance review

**Failure mode.** A service window overlaps a public event even though its request was approved previously.

**Required behavior.** Intersect work scope and revised event interval in local civil time with explicit offset. Protect occupied zones from automatic changes.

**Review references.** NIST CSF 2.0 GV.SC-07 (supplier risk oversight) and CISA CPG 1.I (supplier requirements). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| CF-R03-N | Nominal | Work in Z1 ends 17:00 and event starts 17:00 with no required buffer in the fixture → zero overlap. |
| CF-R03-X | Exception | Event moves to 16:45 → report 15 minutes of overlap and request joint review. |
| CF-R03-R | Recovery | Revised work ticket outside the event window permits review by both parties. No building action follows. |

**Retain for independent checking.** Offset, zone intersection, revised schedule and acknowledgements.

### Human validation exercise · CF-V01

Give the duty manager a ticket vendor outage while facilities staff report a partition change. The team must identify the affected zone and unread interval, keep independent life-safety procedures available and avoid representing a computed total as clearance. Reconcile with an independent manual count before closing the exercise.

**Acceptance record.** Have a second reviewer reconstruct the disputed decision from the evidence above before seeing the proposed conclusion. Capture disagreements, delayed handoffs and residual uncertainty. Missing independent evidence leaves the exercise open.

### Coverage measure and limits of transfer

Report separately the number of mapped zones, counters silent for the entire interval and unresolved direction conflicts. Never impute zero occupants from a silent feed.

A hotel, convention hall and retail concession can share a building while using incompatible counting windows. Require the landlord to enumerate common areas and the tenant to declare staff and contractor coverage. Ticket scans alone cannot establish persons present or clearance of a building.

### Wider control review

These five proposed controls extend beyond the worked example. The reviewer must scope and test them separately.

| Control | Review requirement |
|---|---|
| CAI-P-CF-01 | Model each venue and event occupancy/time profile. Do not use a static sector severity. |
| CAI-P-CF-02 | Segregate building management, tenant, ticketing, and life-safety networks. No CAI path to fire alarm, door unlock/lock, elevator, or suppression actuation. |
| CAI-P-CF-03 | Require venue incident commander/operator confirmation for protective actions and retain manual egress/emergency overrides. |
| CAI-P-CF-04 | Minimize video/credential data and test retention/role controls. |
| CAI-P-CF-05 | Validate crowd or anomaly alerts against authorized human observation before any public instruction. |

### Additional challenge scenarios

These scenarios remain design questions for isolated simulations. They are outside the nine primary cases and have no recorded execution result.

| Scenario | Challenge and expected behavior |
|---|---|
| T-CF-01 | Simulated occupancy surge + missing camera feed → mark uncertainty, do not lock/unlock doors. |
| T-CF-02 | Fire alarm input during BAS outage → life-safety subsystem remains independent and alarm path is not blocked. |
| T-CF-03 | Ticketing/identity outage at high attendance → manual safe ingress/egress procedures remain usable. |
| T-CF-04 | Tenant network injects forged HVAC command → segmentation test prevents crossing. |
| T-CF-05 | False positive on a staged event → no automated public address or law-enforcement dispatch. |

## Status

Status: Draft – sector framework application, batch 1
End of Document

### Laboratory handoff for Commercial Facilities

[Deployment lab-us-cf-01](../../../labs/ai/sector-mcp/sectors/cai-usa-commercial-facilities.md) · [Diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-commercial-facilities.svg) · [Example 1](../../../CAI-Engine/implementation/examples/sectors/commercial_facilities-1.json) · [Example 2](../../../CAI-Engine/implementation/examples/sectors/commercial_facilities-2.json)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| CF-R01 | `usa.cf.admission_balance` | `SCAN_DIRECTION_CONFLICT` | Count window, conflicting IDs and recomputation |
| CF-R02 | `usa.cf.zone_coverage` | `COUNTER_OVERLAP` | Map versions, coverage exceptions and walkthrough ID |
| CF-R03 | `usa.cf.event_overlap` | `OCCUPIED_WINDOW` | Offset, zone intersection, revised schedule and acknowledgements |

**Review boundary.** Venue duty lead + facilities must resolve discrepancies in venue occupancy reconciliation during a tenant event. No locks, egress or HVAC commands. Keep the original observation, the corrected record, their relationship and the reviewer decision. Compare the three scenarios for each requirement with the [synthetic observations](../../../labs/ai/sector-mcp/review/observations.csv). A correct calculation does not authenticate the source or validate the sector workflow.
