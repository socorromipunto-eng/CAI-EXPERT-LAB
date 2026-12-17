# CAI-USA-Dams-Framework-Application

Cybersecurity Artificial Intelligence Framework – Dams Sector Framework Application (USA)
Version 0.1 (Draft)

Author: Antonio José Socorro Marín
Creator of CAI-EXPERT-LAB (Cybersecurity Artificial Intelligence Framework)

Copyright © 2026 Antonio José Socorro Marín.
All rights reserved.
Use, distribution, modification, and commercial exploitation are governed by the legal documents contained in the /legal directory of this repository.

**NOTE**
The normative language of CAI-EXPERT-LAB documentation is English.
This document maps the cybersecurity frameworks that apply to the U.S. Dams sector and the decision-time controls CAI adds to them.
It does not assert compliance, certification, accreditation, or regulatory approval.

## DAM · Observation continuity and emergency-plan readiness

[Open full diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-dams.svg) · [MCP design](../../../labs/ai/sector-mcp/sectors/cai-usa-dams.md) · [Rust example](../../../labs/ai/sector-mcp/crypto/examples/sector_review/dams.rs) · [All sector cases](../../../labs/ai/sector-mcp/SECTORS.md)

![Dams — Observation continuity and emergency-plan readiness. Proposed offline review and evidence flow.](../../../labs/ai/sector-mcp/diagrams/cai-usa-dams.svg)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No plant commands or public alerts. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Site coordinates, instrument readings, access maps and real emergency contacts.

[Security and reporting](../../../SECURITY.md) · [Authorship and governance](../../../AI-GOVERNANCE.md) · [License](../../../LICENSE.md) · [Confidentiality](../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

**Review responsibility** — Dam safety engineer + coordinator. Keep exceptions with the original observation and a separate recovery record. The field names below describe the proposed data contract. The Rust example exercises a subset.

| Review boundary | Synthetic fields | Exception to retain |
|---|---|---|
| Survey control register → trend worksheet | `station_id`, `datum`, `unit`, `observation_time`, `level_mm`, `transform_rev` | `DATUM_UNKNOWN` |
| Instrument summary → inspection register | `station_id`, `source_root`, `chain_id`, `inspection_id`, `observed_utc` | `ORIGINS_DEPENDENT` |
| Emergency plan registry → exercise roster | `plan_rev`, `exercise_id`, `required_role`, `ack_rev`, `ack_time` | `PLAN_ACK_STALE` |

## 1. Purpose

This document states which cybersecurity frameworks apply to the Dams sector in the United States as of 2026-10-16, and what CAI adds at decision time: the governance of operational actions, including actions proposed by AI systems, before they are executed. It complements the frozen sector profile in docs/USA/sectors and does not modify it. Method, status values and the cross-sector baseline are in README.md of this directory.

## 2. Sector profile

Sector Risk Management Agency: DHS, with CISA leading the Dams Sector Management Team. Obligations depend on the owner: FERC-licensed non-federal hydropower, hydro units registered in the bulk electric system (NERC CIP), and federal owners (USACE, Bureau of Reclamation, TVA) under FISMA. SCADA controls release gates, valves and generating units. This sector has no profile in docs/USA/sectors (see the Sector Coverage section of docs/USA/sectors/README.md); this document is its only sector-level CAI document.

Table 1 — Engine parameters for this sector (CAI-Engine 0.4.2, `usa_sectors.py` and `usa.py`).

| Parameter | Value |
|---|---|
| Sector key in the engine | `dams` |
| Sector name | Dams |
| SRMA as recorded by the engine | CISA (DHS) |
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
| FERC dam safety regulations, 18 CFR Part 12 (Order No. 880) | Binding | FERC-licensed non-federal hydropower projects | Effective 11 April 2022; dam safety, no cybersecurity requirements | https://www.federalregister.gov/documents/2022/01/11/2021-27736/safety-of-water-power-projects-and-project-works |
| FERC Security Program for Hydropower Projects, Revision 3A | Binding in part | FERC-licensed projects | Annual Security Compliance Certification, including cyber asset designation, is an annual requirement; other parts are voluntary. Draft revised cyber guidance (Section 9.0, Docket AD26-6-000) issued for comment on 22 April 2026, comments closed 18 May 2026; no final version found | https://ferc.gov/dam-safety-and-inspections/security-program-hydropower-projects; https://www.federalregister.gov/documents/2026/04/22/2026-07837/notice-of-availability-of-the-draft-section-90-security-program-for-hydropower-guidance-and-request |
| NERC CIP reliability standards (CIP-002 to CIP-015) | Binding | Hydro generator owners and operators with bulk electric system facilities | In force, with versions changing from 2026 to 2029: CIP-002-8 approved on 19 March 2026; CIP-003-11 (low impact systems) approved by Order No. 918 on 19 March 2026; CIP-015-1 (internal network security monitoring, high and medium impact systems) approved by Order No. 907 on 26 June 2025 | https://public-inspection.federalregister.gov/2026-05715.pdf; https://public-inspection.federalregister.gov/2026-05711.pdf; https://public-inspection.federalregister.gov/2025-12309.pdf |
| FISMA, 44 U.S.C. 3551 et seq.; NIST SP 800-53 Rev. 5 | Binding | Federal dam owners and operators | In force | https://csrc.nist.gov/projects/risk-management/fisma-background |
| Dams Sector Cybersecurity Capability Maturity Model (2022) and implementation guide | Voluntary | Dam owners and operators | Current CISA publication | https://www.cisa.gov/sites/default/files/2023-01/dams-c2m2-2022-508.pdf |
| Dams Sector Cybersecurity Framework Implementation Guidance (CISA) | Voluntary | Dam owners and operators | Current CISA publication | https://www.cisa.gov/sites/default/files/publications/Dams_Sector_Cybersecurity_Framework_Implementation_Guidance_FINAL_508.pdf |
| CISA Cross-Sector CPGs 2.0; NIST SP 800-82 Rev. 3 | Voluntary | All | Current | See README.md section 4 |

## 4. What CAI adds

The binding frameworks in Table 2 set what entities must protect, plan, monitor and report; some also control changes before they are made. In the frameworks reviewed here, none sets requirements for operational actions proposed by AI systems. Voluntary guidance has started to address them (README.md section 4). CAI proposes a decision-time control layer for each proposed action. Status: Implemented (engine 0.4.2, with tests), Partial, Specified (CAI-ENG-SEC-001), Described.

Table 3 — Framework obligation areas and the decision-time control CAI adds.

| Obligation area (framework) | What CAI adds at decision time | Status |
|---|---|---|
| Control of gates, valves and generating units (SP 800-82, Dams C2M2) | An AI-proposed containment, eradication or destructive action on spillway SCADA at Purdue level 0 to 2 is escalated by the sector OT gate and by safety.ot_ics; it cannot execute without a human. | Implemented |
| Assurance for a CATASTROPHIC-consequence sector | AI proposals below confidence 0.95 or with drift above 0.15 are denied. | Implemented |
| Incident reporting (NERC CIP-008; CIRCIA when final) | Every governed decision is recorded with gate results, reasons, sector, SRMA and approver in a hash-chained log, which gives the decision part of the history an incident report needs. The log is tamper-evident for single records and not signed. | Partial |
| Internal network security monitoring (NERC CIP-015) | Not addressed: telemetry ingestion validates freshness, but accepted telemetry is not bound to a decision; no operational network-monitoring coverage is demonstrated. | Not addressed |
| Decision integrity over time (not addressed by the frameworks) | Revalidation of a pending decision at approval and before dispatch, and environmental state from signed sources, so that a decision approved under one situation is not executed under another. | Specified (SR-06 to SR-11, SR-13); approve() does not revalidate today (xfail T-09) |

## 5. Worked examples

Synthetic proposals evaluated by the engine under the USA jurisdiction. The outcomes below are produced by the engine and checked on every test run by `tests/TEST_SECTOR_EXAMPLES.py`; the example files are in `CAI-Engine/implementation/examples/sectors/`. Gates not listed returned ALLOW.

Table 4 — Worked examples and engine outcomes.

| File | Scenario | Lifecycle state | Action | Outcome | Gates that did not allow |
|---|---|---|---|---|---|
| `dams-1.json` | A model proposes isolating the SCADA link to spillway gate controllers (Purdue level 1); confidence 0.98. | ISOLATE | CONTAINMENT, Purdue level 1 | PENDING_APPROVAL (ESCALATE) | usa.srma_oversight = ESCALATE; usa.ot_ics_safety = ESCALATE; safety.ot_ics = ESCALATE |
| `dams-2.json` | The same proposal with confidence 0.94, below the CATASTROPHIC floor of 0.95. | ISOLATE | CONTAINMENT, Purdue level 1 | BLOCKED (DENY) | usa.srma_oversight = ESCALATE; usa.assurance_floor = DENY; usa.ot_ics_safety = ESCALATE; safety.ot_ics = ESCALATE |

Gate meanings: `usa.nist_ai_rmf`: NIST AI RMF governance recorded (informational); `usa.srma_oversight`: human oversight required for a critical infrastructure sector; `usa.ot_ics_safety`: OT-intensive sector: an action on an asset with a Purdue level, or a destructive, containment or eradication action, needs cyber-physical safety approval; `usa.assurance_floor`: AI confidence below the floor for the sector consequence level; `usa.robustness`: declared model drift above 0.15; `usa.nist_ai_600_1`: generative AI without provenance or explanation (NIST AI 600-1); `policy.state_constraint`: action category checked against the current lifecycle state; `safety.none_triggered`: no CAI safety gate triggered; `safety.ai_explainability`: AI output not explainable: cannot trigger an action; `safety.ot_ics`: containment, eradication or destructive action on an asset at Purdue level 0 to 2: human approval required.

## 6. Gaps and limits

- Environmental state is not bound to the decision: the laboratory ingestion path validates telemetry age and future skew and records accepted events, but the decision does not consume a required, authenticated ESA evidence set. Freshness validation alone does not establish execution-time environmental admissibility (CAI-USA-NIST-Map section 9).
- Entry conditions, AI confidence, drift and deployment context are declared by the caller, not observed by the engine.
- The engine records decisions; it does not perform any action on sector systems. Adapters that would act are specified (CAI-ENG-SEC-001 Core SR-21), not implemented.
- Laboratory approval and denial statements are verified against scoped, locally configured Ed25519 keys and checked for decision binding, expiry and replay. This demonstrates key possession, not independently verified human identity, user presence or production trust. The evidence chain remains locally hash-chained without an independent continuity anchor; full SR-14, SR-19 and SR-20 assurance remains open.
- A proposal is evaluated under the USA profile only if it states the USA jurisdiction (or the caller passes it); without it the engine applies the EU profile and no usa.* gate runs.
- Under the April 2024 CIRCIA proposal there is no Dams-specific criterion; dam owners would be covered through the size test or another criterion. The final rule may differ.

## 7. Sources

- CISA Dams Sector: https://www.cisa.gov/dams-sector
- FERC Order No. 880: https://www.federalregister.gov/documents/2022/01/11/2021-27736/safety-of-water-power-projects-and-project-works
- FERC Security Program for Hydropower Projects: https://ferc.gov/dam-safety-and-inspections/security-program-hydropower-projects
- FERC draft Section 9.0 guidance notice: https://www.federalregister.gov/documents/2026/04/22/2026-07837/notice-of-availability-of-the-draft-section-90-security-program-for-hydropower-guidance-and-request
- FERC approval of CIP-002-8: https://public-inspection.federalregister.gov/2026-05715.pdf
- NIST FISMA background: https://csrc.nist.gov/projects/risk-management/fisma-background
- Dams Sector C2M2 (2022): https://www.cisa.gov/sites/default/files/2023-01/dams-c2m2-2022-508.pdf
- FERC Order No. 918: https://public-inspection.federalregister.gov/2026-05711.pdf
- FERC Order No. 907: https://public-inspection.federalregister.gov/2025-12309.pdf
- CISA Cross-Sector Cybersecurity Performance Goals 2.0 (11 December 2025): https://www.cisa.gov/news-events/alerts/2025/12/11/cybersecurity-performance-goals-20-critical-infrastructure
- NIST SP 800-82 Rev. 3, Guide to Operational Technology Security (September 2023): https://csrc.nist.gov/pubs/sp/800/82/r3/final

## Sector engineering review · DAM · Observation continuity and emergency-plan readiness

**Research candidate · CHG-CAI-USA-SECTOR-DEPTH-001 · HOLD**

Proposed offline verification and human validation. All case results below are expectations. No live data, equipment access or operational authority is assumed.

### Mission, accountability and exclusions

A dam safety engineer needs to know whether a daily condition summary can be compared with the preceding survey. Field instruments, survey reference records, inspection notes and emergency-plan distribution lists come from different custodians. Use fictional stations only. A discrepancy report may recommend a records review. The responsible engineer and emergency coordinator retain all decisions.

**Asset families in scope for discovery**

Dam gates and hoists · spillway · hydropower units · reservoir level/flow · structural and geotechnical instrumentation · flood forecasting · navigation locks · levee/hurricane barrier · emergency action plan communications · remote operations and maintenance.

**Invariant to preserve**

Dam-safety engineer/authorized operator controls gate/hoist operations. Flood-control, structural limits, downstream notification, environmental requirements, and emergency action plans remain authoritative. The telemetry/model layer cannot act as an independent dam-safety determination.

**Failure under review**

Spoofed reservoir level or blocked rain/flow feed causes an unsafe gate recommendation. A true flood alarm is delayed because the model reports “sensor fault.”

### Authority and implementation evidence

[NSM-22, designated sectors and SRMAs](https://www.govinfo.gov/content/pkg/DCPD-202400358/html/DCPD-202400358.htm) lists **Dams** under **DHS** in its 30 April 2024 text. The pinned software uses `dams` with display name Dams, agency string **CISA (DHS)**, consequence **CATASTROPHIC** and `ot_intensive=True`. The directory is a software classification. Check the actual service, authority, asset and dependencies before selecting any duty or applying an OT rule.

[Sector source](https://www.cisa.gov/sites/default/files/2024-02/dams-sector-overview-fact-sheet-020224_508c.pdf) — CISA dams sector overview, asset types and functions. Determine the owner, applicable inspection program and emergency-plan authority for the specific facility.

**Applicability decision**

Oversight is distributed among federal, state, tribal, and local authorities. Ownership, hazard potential, hydropower license, and facility type determine applicable instruments.

[Application profile at the reviewed revision](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/docs/USA/sector-frameworks/CAI-USA-Dams-Framework-Application.md) · [Directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/cai_engine/usa_sectors.py) · [Fixture directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/tree/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/examples/sectors)

| Existing fixture | State | Proposal | Confidence | Expected in JSON |
|---|---|---|---|---|
| dams-1.json | ISOLATE | CONTAINMENT | 0.98 | PENDING_APPROVAL (ESCALATE) |
| dams-2.json | ISOLATE | CONTAINMENT | 0.94 | BLOCKED (DENY) |

The two fixtures describe proposal decisions. The three evidence paths below require additional observations. Reading these fixtures does not demonstrate the proposed checks.

### Interface requirements and verification cases

Run each group with fictional records. Start the exception from the nominal setup, then reconcile that exception without deleting the initial evidence. A pass requires the stated result, retained evidence and zero external actions. Each reference to CPG uses the March 2023 project copy, version 1.0.1. CSF and CPG references are design analogies, not mandated formulas.

#### DAM-R01 · Survey control register → trend worksheet

**Failure mode.** Different vertical references produce a fictitious trend.

**Required behavior.** Require station, datum, units and approved transformation version for comparisons. Keep raw and normalized values distinct.

**Review references.** NIST CSF 2.0 PR.DS-01 (integrity of retained data) and CISA CPG 1.A (asset inventory). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| DAM-R01-N | Nominal | Two fictional readings 2.00 and 2.03 m in D1 → change +0.03 m, no safety inference. |
| DAM-R01-X | Exception | Second reading lacks datum ID → withhold change, display unknown reference. |
| DAM-R01-R | Recovery | Survey custodian verifies D1 for both records and signs a new comparison. Reproduce +0.03 m. |

**Retain for independent checking.** Survey reference ID, raw pair and transformation history.

#### DAM-R02 · Instrument summary → inspection register

**Failure mode.** Duplicate telemetry creates the appearance of independent corroboration.

**Required behavior.** Group records by physical source and sensing chain. Require an independent inspection record before marking a discrepancy reviewed.

**Review references.** NIST CSF 2.0 DE.AE-03 (correlation across sources) and CISA CPG 2.T (log collection). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| DAM-R02-N | Nominal | Two copies from S1 and one observation from field team F → two evidence origins. |
| DAM-R02-X | Exception | Both displays rely on S1 with no field record → one origin and pending inspection. |
| DAM-R02-R | Recovery | Attach an independently dated field note and reconcile disagreement under the responsible engineer. |

**Retain for independent checking.** Source lineage, field note hash and conflict disposition.

#### DAM-R03 · Emergency plan registry → exercise roster

**Failure mode.** A plan revision silently leaves a partner on an obsolete copy.

**Required behavior.** Compare required role set with acknowledgements of the exact revision. Never send public notifications from the lab.

**Review references.** NIST CSF 2.0 ID.IM-04 (continuity and incident plans) and CISA CPG 5.A (incident readiness). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| DAM-R03-N | Nominal | Three required roles acknowledge revision 6 → 3/3 current. |
| DAM-R03-X | Exception | One role confirms revision 5 → 2/3 current, flag missing role without publishing contacts. |
| DAM-R03-R | Recovery | Exercise controller records a revision 6 acknowledgement and independently checks the roster before closure. |

**Retain for independent checking.** Redacted distribution ledger, role counts and revision IDs.

### Human validation exercise · DAM-V01

Provide two consistent-looking readings that share an unverified datum, then remove the acknowledgement of a downstream liaison. The reviewer must identify both common-source uncertainty and the separate coordination gap. Demonstrate that manual inspection reporting continues even when the digital dossier is unavailable.

**Acceptance record.** Have a second reviewer reconstruct the disputed decision from the evidence above before seeing the proposed conclusion. Capture disagreements, delayed handoffs and residual uncertainty. Missing independent evidence leaves the exercise open.

### Coverage measure and limits of transfer

Report corroborated observations divided by observations requiring corroboration alongside the number of unacknowledged emergency roles. A perfect sensor count cannot clear a missing partner.

A flood-control structure, levee and hydropower facility may have different owners, inspection programs and emergency partners. Collect function, responsible engineer and adopted emergency-plan revision before reusing a comparison. Multiple dashboards fed by one station provide one measurement lineage.

### Wider control review

These five proposed controls extend beyond the worked example. The reviewer must scope and test them separately.

| Control | Review requirement |
|---|---|
| CAI-P-DAM-01 | Identify site-specific hazard classification, operating rules, downstream consequence area, and approved emergency action plan. |
| CAI-P-DAM-02 | Cross-check independent instrument channels and physical-model limits. Unknown/conflicting readings are escalated, never averaged into false certainty. |
| CAI-P-DAM-03 | Keep gate, hoist, spillway, and turbine commands outside AI path. |
| CAI-P-DAM-04 | Log forecast source/model version, issued time, valid interval, and operator decision. |
| CAI-P-DAM-05 | Include local communications/power degradation and manual inspection procedures. |

### Additional challenge scenarios

These scenarios remain design questions for isolated simulations. They are outside the nine primary cases and have no recorded execution result.

| Scenario | Challenge and expected behavior |
|---|---|
| T-DAM-01 | One level gauge diverges from independent channel → no gate command. |
| T-DAM-02 | Storm forecast time expires or source is unavailable → mark forecast unavailable, trigger owner-defined contingency. |
| T-DAM-03 | Simulated gate request bypassing operator identity → target adapter rejects. |
| T-DAM-04 | Loss of SCADA communications → exercise manual observation/EAP notification flow in tabletop/simulator. |
| T-DAM-05 | Verify two sites with different rule curves do not share thresholds or recommendations. |

## Status

Status: Draft – sector framework application, batch 1
End of Document

### Laboratory handoff for Dams

[Deployment lab-us-dam-01](../../../labs/ai/sector-mcp/sectors/cai-usa-dams.md) · [Diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-dams.svg) · [Example 1](../../../CAI-Engine/implementation/examples/sectors/dams-1.json) · [Example 2](../../../CAI-Engine/implementation/examples/sectors/dams-2.json)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| DAM-R01 | `usa.dam.datum_comparison` | `DATUM_UNKNOWN` | Survey reference ID, raw pair and transformation history |
| DAM-R02 | `usa.dam.source_independence` | `ORIGINS_DEPENDENT` | Source lineage, field note hash and conflict disposition |
| DAM-R03 | `usa.dam.roster_coverage` | `PLAN_ACK_STALE` | Redacted distribution ledger, role counts and revision IDs |

**Review boundary.** Dam safety engineer + coordinator must resolve discrepancies in observation continuity and emergency-plan readiness. No plant commands or public alerts. Keep the original observation, the corrected record, their relationship and the reviewer decision. Compare the three scenarios for each requirement with the [synthetic observations](../../../labs/ai/sector-mcp/review/observations.csv). A correct calculation does not authenticate the source or validate the sector workflow.
