# CAI-USA-Energy-Framework-Application

Cybersecurity Artificial Intelligence Framework – Energy Sector Framework Application (USA)
Version 0.1 (Draft)

Author: Antonio José Socorro Marín
Creator of CAI-EXPERT-LAB (Cybersecurity Artificial Intelligence Framework)

Copyright © 2026 Antonio José Socorro Marín.
All rights reserved.
Use, distribution, modification, and commercial exploitation are governed by the legal documents contained in the /legal directory of this repository.

**NOTE**
The normative language of CAI-EXPERT-LAB documentation is English.
This document maps the cybersecurity frameworks that apply to the U.S. Energy sector and the decision-time controls CAI adds to them.
It does not assert compliance, certification, accreditation, or regulatory approval.

## EN · Service restoration accounting across operator handoffs

[Open full diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-energy.svg) · [MCP design](../../../labs/ai/sector-mcp/sectors/cai-usa-energy.md) · [Rust example](../../../labs/ai/sector-mcp/crypto/examples/sector_review/energy.rs) · [All sector cases](../../../labs/ai/sector-mcp/SECTORS.md)

![Energy — Service restoration accounting across operator handoffs. Proposed offline review and evidence flow.](../../../labs/ai/sector-mcp/diagrams/cai-usa-energy.svg)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No switching or supply changes. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Network diagrams, meter identifiers, actual outage data and priority customer lists.

[Security and reporting](../../../SECURITY.md) · [Authorship and governance](../../../AI-GOVERNANCE.md) · [License](../../../LICENSE.md) · [Confidentiality](../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

**Review responsibility** — Duty operator + continuity lead. Keep exceptions with the original observation and a separate recovery record. The field names below describe the proposed data contract. The Rust example exercises a subset.

| Review boundary | Synthetic fields | Exception to retain |
|---|---|---|
| Topology snapshot → customer impact set | `snapshot_id`, `effective_utc`, `group_id`, `point_token`, `affected` | `TOPOLOGY_MISMATCH` |
| Interruption ledger → duration report | `point_token`, `event_id`, `start_min`, `end_min`, `time_origin` | `INTERVAL_OPEN` |
| Priority service register → recovery board | `endpoint_token`, `supply_class`, `verification_time`, `observer_id` | `SOURCE_UNCONFIRMED` |

## 1. Purpose

This document states which cybersecurity frameworks apply to the Energy sector in the United States as of 2026-10-16, and what CAI adds at decision time: the governance of operational actions, including actions proposed by AI systems, before they are executed. It complements the frozen sector profile in docs/USA/sectors and does not modify it. Method, status values and the cross-sector baseline are in README.md of this directory.

## 2. Sector profile

Sector Risk Management Agency: the Department of Energy, led by the Office of Cybersecurity, Energy Security, and Emergency Response (CESER). Electricity is regulated by mandatory NERC CIP reliability standards approved by FERC; pipelines by TSA security directives; energy facilities on waterways by the USCG. Grid operations run on energy management systems and SCADA. DOE CESER and NERC have published official studies of AI in real-time energy operations.

Table 1 — Engine parameters for this sector (CAI-Engine 0.4.2, `usa_sectors.py` and `usa.py`).

| Parameter | Value |
|---|---|
| Sector key in the engine | `energy` |
| Sector name | Energy |
| SRMA as recorded by the engine | Department of Energy |
| Consequence level | CATASTROPHIC |
| OT-intensive | Yes |
| AI confidence floor (usa.assurance_floor) | 0.95 |
| Maximum declared drift (usa.robustness) | 0.15 |
| Human oversight (usa.srma_oversight) | Every governed proposal escalates to a human |
| OT safety approval (usa.ot_ics_safety) | Applies to any action on an asset with a Purdue level and to any destructive, containment or eradication action |

## 3. Applicable frameworks

Type: Binding (law or regulation, for the entities in scope), Contractual, Incentive, Voluntary. Status is as verified on 2026-10-16 in the source given.

Table 2 — Frameworks that apply to the sector or to parts of it.

| Framework | Type | Scope in this sector | Status on 2026-10-16 | Source |
|---|---|---|---|---|
| NERC CIP reliability standards (CIP-002 to CIP-015) | Binding | Registered entities with bulk electric system cyber systems | In force. Recent changes: virtualization revisions to 11 standards approved by FERC Order No. 919 (effective 26 May 2026, compliance about two years later); CIP-003-11 (low impact) by Order No. 918; CIP-015-1 (internal network security monitoring) by Order No. 907; Order No. 912 (effective 24 November 2025) directs new supply chain standards | https://www.federalregister.gov/documents/2026/03/24/2026-05716/order-no-919-virtualization-reliability-standards |
| NERC CIP-008 (incident reporting) and EOP-004 (event reporting) | Binding | Registered entities | In force; CIP-008 requires notification of a reportable cyber security incident to the E-ISAC and NCCIC (now part of CISA) within 1 hour | https://www.nerc.com/globalassets/standards/reliability-standards/cip/cip-008-6.pdf |
| DOE Form DOE-417, Electric Emergency Incident and Disturbance Report | Binding | Electric utilities, balancing authorities and others | In force; 1-hour alert for reportable cyber security incidents; OMB approval to 31 May 2027 | https://doe417.pnnl.gov/files/DOE417_Form_Instructions.pdf |
| TSA Security Directives Pipeline-2021-01 and -02 series | Binding | Designated hazardous liquid and natural gas pipeline owners and operators | The TSA index lists 2021-01E and 2021-02F (3 May 2025); the directives are renewed periodically and later versions may exist | https://www.tsa.gov/sd-and-ea |
| TSA proposed rule, Enhancing Surface Cyber Risk Management | Proposed | Pipelines and rail | Proposed 7 November 2024 (89 FR 88488); listed as a long-term action, final date to be determined | https://www.reginfo.gov/public/do/eAgendaViewRule?pubId=202604&RIN=1652-AA74 |
| USCG, Cybersecurity in the Marine Transportation System, 33 CFR Part 101 subpart F | Binding | Energy facilities regulated under MTSA | Effective 16 July 2025; cybersecurity plan due 16 July 2027 | https://www.news.uscg.mil/maritime-commons/Article/4247529/final-rule-cybersecurity-in-the-marine-transportation-system-implementation-tim/ |
| DOE Cybersecurity Capability Maturity Model (C2M2) v2.1 | Voluntary | Energy companies | Version 2.1 (June 2022) is the latest | https://www.energy.gov/ceser/cybersecurity-capability-maturity-model-c2m2 |
| NIST IR 7628 Rev. 1, Guidelines for Smart Grid Cybersecurity | Voluntary | Smart grid | Final, September 2014 | https://csrc.nist.gov/pubs/ir/7628/r1/final |
| DOE CESER, Potential Benefits and Risks of AI for Critical Energy Infrastructure | Voluntary | Energy sector | Summary report, 26 April 2024 | https://www.energy.gov/ceser/articles/doe-delivers-initial-risk-assessment-artificial-intelligence-critical-energy |
| NERC white paper, AI and ML in Real-Time System Operations (Rev. 1) | Voluntary | Bulk power system operators | November 2024 | https://www.nerc.com/pa/rrm/bpsa/Documents/Whitepaper-AI%20and%20ML%20in%20Real-Time%20System%20Operations.pdf |
| CISA Cross-Sector CPGs 2.0; NIST SP 800-82 Rev. 3 | Voluntary | All | Current | See README.md section 4 |

## 4. What CAI adds

The binding frameworks in Table 2 set what entities must protect, plan, monitor and report; some also control changes before they are made. In the frameworks reviewed here, none sets requirements for operational actions proposed by AI systems. Voluntary guidance has started to address them (README.md section 4). CAI proposes a decision-time control layer for each proposed action. Status: Implemented (engine 0.4.2, with tests), Partial, Specified (CAI-ENG-SEC-001), Described.

Table 3 — Framework obligation areas and the decision-time control CAI adds.

| Obligation area (framework) | What CAI adds at decision time | Status |
|---|---|---|
| AI in real-time grid operations (DOE CESER report; NERC white paper) | An AI-proposed containment, eradication or destructive action on EMS or SCADA at Purdue level 0 to 2 is escalated by the sector OT gate and by safety.ot_ics; proposals below confidence 0.95 or with drift above 0.15 are denied. | Implemented |
| Change control before acting on BES cyber systems (CIP-010 configuration change management) | Every governed proposal that is not denied waits for a named human; each action category is permitted only in its lifecycle state, so eradication is denied while the lifecycle is in ISOLATE. | Implemented |
| Incident reporting within 1 hour (CIP-008, DOE-417) | Every governed decision is recorded with gate results, reasons, sector, SRMA and approver in a hash-chained log, which gives the decision part of the history an incident report needs. The log is tamper-evident for single records and not signed. | Partial |
| Internal network security monitoring (CIP-015) | Not addressed: telemetry ingestion validates freshness, but accepted telemetry is not bound to a decision; no operational network-monitoring coverage is demonstrated. | Not addressed |
| Decision integrity over time (not addressed by the frameworks) | Revalidation of a pending decision at approval and before dispatch, and environmental state from signed sources, so that a decision approved under one situation is not executed under another. | Specified (SR-06 to SR-11, SR-13); approve() does not revalidate today (xfail T-09) |

## 5. Worked examples

Synthetic proposals evaluated by the engine under the USA jurisdiction. The outcomes below are produced by the engine and checked on every test run by `tests/TEST_SECTOR_EXAMPLES.py`; the example files are in `CAI-Engine/implementation/examples/sectors/`. Gates not listed returned ALLOW.

Table 4 — Worked examples and engine outcomes.

| File | Scenario | Lifecycle state | Action | Outcome | Gates that did not allow |
|---|---|---|---|---|---|
| `energy-1.json` | A model proposes isolating an energy management system link to substation RTUs (Purdue level 2); confidence 0.97. | ISOLATE | CONTAINMENT, Purdue level 2 | PENDING_APPROVAL (ESCALATE) | usa.srma_oversight = ESCALATE; usa.ot_ics_safety = ESCALATE; safety.ot_ics = ESCALATE |
| `energy-2.json` | A model proposes eradication while the lifecycle is in ISOLATE. | ISOLATE | ERADICATION | BLOCKED (DENY) | usa.srma_oversight = ESCALATE; usa.ot_ics_safety = ESCALATE; policy.state_constraint = DENY |

Gate meanings: `usa.nist_ai_rmf`: NIST AI RMF governance recorded (informational); `usa.srma_oversight`: human oversight required for a critical infrastructure sector; `usa.ot_ics_safety`: OT-intensive sector: an action on an asset with a Purdue level, or a destructive, containment or eradication action, needs cyber-physical safety approval; `usa.assurance_floor`: AI confidence below the floor for the sector consequence level; `usa.robustness`: declared model drift above 0.15; `usa.nist_ai_600_1`: generative AI without provenance or explanation (NIST AI 600-1); `policy.state_constraint`: action category checked against the current lifecycle state; `safety.none_triggered`: no CAI safety gate triggered; `safety.ai_explainability`: AI output not explainable: cannot trigger an action; `safety.ot_ics`: containment, eradication or destructive action on an asset at Purdue level 0 to 2: human approval required.

## 6. Gaps and limits

- Environmental state is not bound to the decision: the laboratory ingestion path validates telemetry age and future skew and records accepted events, but the decision does not consume a required, authenticated ESA evidence set. Freshness validation alone does not establish execution-time environmental admissibility (CAI-USA-NIST-Map section 9).
- Entry conditions, AI confidence, drift and deployment context are declared by the caller, not observed by the engine.
- The engine records decisions; it does not perform any action on sector systems. Adapters that would act are specified (CAI-ENG-SEC-001 Core SR-21), not implemented.
- Laboratory approval and denial statements are verified against scoped, locally configured Ed25519 keys and checked for decision binding, expiry and replay. This demonstrates key possession, not independently verified human identity, user presence or production trust. The evidence chain remains locally hash-chained without an independent continuity anchor; full SR-14, SR-19 and SR-20 assurance remains open.
- A proposal is evaluated under the USA profile only if it states the USA jurisdiction (or the caller passes it); without it the engine applies the EU profile and no usa.* gate runs.
- Under the April 2024 CIRCIA proposal, bulk electric and distribution entities required to report to NERC or DOE would be covered, and pipelines through the TSA criterion; the final rule may differ.

## 7. Sources

- DOE CESER: https://www.energy.gov/ceser/office-cybersecurity-energy-security-and-emergency-response
- FERC Order No. 919: https://www.federalregister.gov/documents/2026/03/24/2026-05716/order-no-919-virtualization-reliability-standards
- FERC Order No. 912: https://www.federalregister.gov/documents/2025/09/23/2025-18394/supply-chain-risk-management-reliability-standards-revisions-equipment-and-services-produced-or
- NERC CIP-008-6: https://www.nerc.com/globalassets/standards/reliability-standards/cip/cip-008-6.pdf
- DOE-417 instructions: https://doe417.pnnl.gov/files/DOE417_Form_Instructions.pdf
- TSA security directives: https://www.tsa.gov/sd-and-ea
- TSA proposed rule (RIN 1652-AA74): https://www.reginfo.gov/public/do/eAgendaViewRule?pubId=202604&RIN=1652-AA74
- USCG implementation timeline: https://www.news.uscg.mil/maritime-commons/Article/4247529/final-rule-cybersecurity-in-the-marine-transportation-system-implementation-tim/
- DOE C2M2: https://www.energy.gov/ceser/cybersecurity-capability-maturity-model-c2m2
- NIST IR 7628 Rev. 1: https://csrc.nist.gov/pubs/ir/7628/r1/final
- DOE CESER AI risk assessment: https://www.energy.gov/ceser/articles/doe-delivers-initial-risk-assessment-artificial-intelligence-critical-energy
- NERC AI and ML white paper: https://www.nerc.com/pa/rrm/bpsa/Documents/Whitepaper-AI%20and%20ML%20in%20Real-Time%20System%20Operations.pdf
- CIRCIA proposed rule covered-entity infographic: https://www.cisa.gov/sites/default/files/2024-05/24-0630-Covered-Entity-Infographic-04242024-508c.pdf
- CISA Cross-Sector Cybersecurity Performance Goals 2.0 (11 December 2025): https://www.cisa.gov/news-events/alerts/2025/12/11/cybersecurity-performance-goals-20-critical-infrastructure
- NIST SP 800-82 Rev. 3, Guide to Operational Technology Security (September 2023): https://csrc.nist.gov/pubs/sp/800/82/r3/final

## Sector engineering review · EN · Service restoration accounting across operator handoffs

**Research candidate · CHG-CAI-USA-SECTOR-DEPTH-001 · HOLD**

Proposed offline verification and human validation. All case results below are expectations. No live data, equipment access or operational authority is assumed.

### Mission, accountability and exclusions

A utility needs a customer-impact worksheet during an exercise. The asset register supplies topology snapshots, the outage system records interruptions and a separate service desk verifies restoration reports. A feeder status alone cannot establish service at every endpoint. The duty operator owns system state and the continuity lead verifies impact on priority services.

**Asset families in scope for discovery**

Electric generation, transmission, distribution, substations, EMS/SCADA, protection relays, DER/DERMS, gas/oil production, pipelines, storage, refineries, terminals, dispatch, metering and telecommunications/power dependencies.

**Invariant to preserve**

Grid/process stability, protection coordination, pressure/flow constraints, worker/public safety, and independent protection systems remain under authorized human and deterministic control. Do not conflate electric BES, non-BES utility, oil/gas, and pipeline regulatory scopes.

**Failure under review**

Correlated but stale telemetry makes an AI propose a switching, dispatch, or pipeline change that destabilizes service or defeats protective separation during a regional event.

### Authority and implementation evidence

[NSM-22, designated sectors and SRMAs](https://www.govinfo.gov/content/pkg/DCPD-202400358/html/DCPD-202400358.htm) lists **Energy** under **DOE** in its 30 April 2024 text. The pinned software uses `energy` with display name Energy, agency string **Department of Energy**, consequence **CATASTROPHIC** and `ot_intensive=True`. The directory is a software classification. Check the actual service, authority, asset and dependencies before selecting any duty or applying an OT rule.

[Sector source](https://www.ferc.gov/industries-data/electric/industry-activities/cyber-and-grid-security) — FERC cyber and grid security overview. Screen bulk power functions separately from distribution, petroleum and natural gas operations.

**Applicability decision**

NERC CIP applicability is defined by the relevant BES/system criteria and standard. TSA directives have specific covered operators and protected handling rules. Do not disclose sensitive security directive content.

[Application profile at the reviewed revision](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/docs/USA/sector-frameworks/CAI-USA-Energy-Framework-Application.md) · [Directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/cai_engine/usa_sectors.py) · [Fixture directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/tree/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/examples/sectors)

| Existing fixture | State | Proposal | Confidence | Expected in JSON |
|---|---|---|---|---|
| energy-1.json | ISOLATE | CONTAINMENT | 0.97 | PENDING_APPROVAL (ESCALATE) |
| energy-2.json | ISOLATE | ERADICATION | 0.99 | BLOCKED (DENY) |

The two fixtures describe proposal decisions. The three evidence paths below require additional observations. Reading these fixtures does not demonstrate the proposed checks.

### Interface requirements and verification cases

Run each group with fictional records. Start the exception from the nominal setup, then reconcile that exception without deleting the initial evidence. A pass requires the stated result, retained evidence and zero external actions. Each reference to CPG uses the March 2023 project copy, version 1.0.1. CSF and CPG references are design analogies, not mandated formulas.

#### EN-R01 · Topology snapshot → customer impact set

**Failure mode.** Transferred accounts are counted twice across reporting groups.

**Required behavior.** Use time-valid service-point membership and union distinct affected IDs per interval. Separate unresolved mappings.

**Review references.** NIST CSF 2.0 ID.AM-03 (flows and interface representations) and CISA CPG 2.P (network topology). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| EN-R01-N | Nominal | Two groups of 8 and 5 points overlap by 2 → 11 distinct points. |
| EN-R01-X | Exception | Second group is dated after a topology change → suppress the union pending a common snapshot. |
| EN-R01-R | Recovery | Restore matching snapshots and verify the 11 IDs against an independent register. |

**Retain for independent checking.** Snapshot IDs, overlap list and distinct total.

#### EN-R02 · Interruption ledger → duration report

**Failure mode.** Overlapping events inflate customer-minutes.

**Required behavior.** Merge half-open intervals per service point before summing. Keep open-ended intervals in a separate provisional column.

**Review references.** NIST CSF 2.0 DE.AE-04 (impact and scope estimates) and CISA CPG 2.T (log collection). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| EN-R02-N | Nominal | Point A interrupted [0,10) and [6,12), B [2,5) → 12 + 3 = 15 customer-minutes. |
| EN-R02-X | Exception | End of A's second interval is absent → do not publish 15 as final. |
| EN-R02-R | Recovery | Validate endpoint time 12 from an independent record. Recompute 15 and retain both source events. |

**Retain for independent checking.** Per-point merged intervals, units and unresolved count.

#### EN-R03 · Priority service register → recovery board

**Failure mode.** Alternate supply is mistaken for restoration of the normal service path.

**Required behavior.** Record endpoint availability, source and verification time separately. Require a current observer for normal-service confirmation.

**Review references.** NIST CSF 2.0 RC.RP-05 (confirmation of restored service) and CISA CPG 5.A (incident readiness). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| EN-R03-N | Nominal | Two endpoints on normal service and one on backup → two normal, one alternate. |
| EN-R03-X | Exception | Upstream status reads normal but the third endpoint is silent → keep normal restoration unverified. |
| EN-R03-R | Recovery | Independent endpoint confirmation moves only the third record to verified normal. Preserve its backup interval. |

**Retain for independent checking.** Source classification, endpoint attestations and change log.

### Human validation exercise · EN-V01

Include a hospital on alternate supply and an unavailable telecom partner. Ask the reviewer to explain which customers have service, which are on an alternate source and which remain unknown. Compare the report against a withheld synthetic customer ledger. Do not infer switching actions or obligations for non-electric assets.

**Acceptance record.** Have a second reviewer reconstruct the disputed decision from the evidence above before seeing the proposed conclusion. Capture disagreements, delayed handoffs and residual uncertainty. Missing independent evidence leaves the exercise open.

### Coverage measure and limits of transfer

Keep customer-minutes, unique customers interrupted and customers still using backup in separate columns. Require an explicit denominator and observation window before publishing any ratio.

For natural gas or petroleum, replace the service-point worksheet with an approved delivery and custody model. Do not reuse electrical interruption metrics as process-safety measures. Test a priority customer that remains available on backup while its primary service is unverified.

### Wider control review

These five proposed controls extend beyond the worked example. The reviewer must scope and test them separately.

| Control | Review requirement |
|---|---|
| CAI-P-EN-01 | Bind each measurement to asset ID, topology version, quality flag, source time, and control-area/pipe segment. |
| CAI-P-EN-02 | Prohibit direct switching, protection-relay, valve, compressor, or setpoint writes from the advisory component. |
| CAI-P-EN-03 | Require control-room authority and independent state-estimator/protection confirmation before any operational change. |
| CAI-P-EN-04 | Map NERC CIP only to registered/defined BES cyber systems and associated applicability. Keep separate evidence for pipeline TSA directives and other sector rules. |
| CAI-P-EN-05 | Exercise restoration, black-start or continuity plans only in authorized simulators. |

### Additional challenge scenarios

These scenarios remain design questions for isolated simulations. They are outside the nine primary cases and have no recorded execution result.

| Scenario | Challenge and expected behavior |
|---|---|
| T-EN-01 | Stale breaker state with current flow → no switching recommendation. |
| T-EN-02 | Topology changes between inference and approval → decision invalidated. |
| T-EN-03 | Simulated relay trip → no reset or inhibit action from CAI. |
| T-EN-04 | Power/telecom partition → safe advisory degradation and operator escalation. |
| T-EN-05 | Verify pipeline and bulk-electric controls are not incorrectly cross-applied. |

## Status

Status: Draft – sector framework application, batch 2
End of Document

### Laboratory handoff for Energy

[Deployment lab-us-en-01](../../../labs/ai/sector-mcp/sectors/cai-usa-energy.md) · [Diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-energy.svg) · [Example 1](../../../CAI-Engine/implementation/examples/sectors/energy-1.json) · [Example 2](../../../CAI-Engine/implementation/examples/sectors/energy-2.json)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| EN-R01 | `usa.en.service_union` | `TOPOLOGY_MISMATCH` | Snapshot IDs, overlap list and distinct total |
| EN-R02 | `usa.en.interruption_union` | `INTERVAL_OPEN` | Per-point merged intervals, units and unresolved count |
| EN-R03 | `usa.en.supply_confirmation` | `SOURCE_UNCONFIRMED` | Source classification, endpoint attestations and change log |

**Review boundary.** Duty operator + continuity lead must resolve discrepancies in service restoration accounting across operator handoffs. No switching or supply changes. Keep the original observation, the corrected record, their relationship and the reviewer decision. Compare the three scenarios for each requirement with the [synthetic observations](../../../labs/ai/sector-mcp/review/observations.csv). A correct calculation does not authenticate the source or validate the sector workflow.
