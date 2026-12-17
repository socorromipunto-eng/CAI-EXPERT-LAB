# CAI-USA-Food-and-Agriculture-Framework-Application

Cybersecurity Artificial Intelligence Framework – Food and Agriculture Sector Framework Application (USA)
Version 0.1 (Draft)

Author: Antonio José Socorro Marín
Creator of CAI-EXPERT-LAB (Cybersecurity Artificial Intelligence Framework)

Copyright © 2026 Antonio José Socorro Marín.
All rights reserved.
Use, distribution, modification, and commercial exploitation are governed by the legal documents contained in the /legal directory of this repository.

**NOTE**
The normative language of CAI-EXPERT-LAB documentation is English.
This document maps the cybersecurity frameworks that apply to the U.S. Food and Agriculture sector and the decision-time controls CAI adds to them.
It does not assert compliance, certification, accreditation, or regulatory approval.

## FA · Traceability across transformation, distribution and returns

[Open full diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-food-agriculture.svg) · [MCP design](../../../labs/ai/sector-mcp/sectors/cai-usa-food-agriculture.md) · [Rust example](../../../labs/ai/sector-mcp/crypto/examples/sector_review/food_agriculture.rs) · [All sector cases](../../../labs/ai/sector-mcp/SECTORS.md)

![Food and Agriculture — Traceability across transformation, distribution and returns. Proposed offline review and evidence flow.](../../../labs/ai/sector-mcp/diagrams/cai-usa-food-agriculture.svg)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No product release, recall or disposal. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Commercial lot numbers, supplier contracts, vehicle routes and customer lists.

[Security and reporting](../../../SECURITY.md) · [Authorship and governance](../../../AI-GOVERNANCE.md) · [License](../../../LICENSE.md) · [Confidentiality](../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

**Review responsibility** — Traceability lead + quality. Keep exceptions with the original observation and a separate recovery record. The field names below describe the proposed data contract. The Rust example exercises a subset.

| Review boundary | Synthetic fields | Exception to retain |
|---|---|---|
| Receiving log → transformation record | `site_id`, `source_lot`, `transform_id`, `output_lot`, `manifest_id` | `LOT_LINK_MISSING` |
| Packing ledger → distribution balance | `pack_rev`, `cases`, `units_per_case`, `shipped`, `retained`, `adjustment` | `PACK_VERSION_CONFLICT` |
| Carrier record → custody review | `shipment_id`, `expected_intervals`, `interval_id`, `logger_token` | `INTERVAL_GAP` |

## 1. Purpose

This document states which cybersecurity frameworks apply to the Food and Agriculture sector in the United States as of 2026-10-16, and what CAI adds at decision time: the governance of operational actions, including actions proposed by AI systems, before they are executed. It complements the frozen sector profile in docs/USA/sectors and does not modify it. Method, status values and the cross-sector baseline are in README.md of this directory.

## 2. Sector profile

Sector Risk Management Agencies: USDA and HHS, with FDA acting for HHS. The sector is almost entirely privately owned (CISA). No binding federal rule addresses cybersecurity in this sector; food-defense and traceability rules govern physical adulteration and records. Food processing runs on industrial control systems, and precision agriculture adds connected equipment; CISA guidance covers OT remote access and OT backups, and the FBI has reported ransomware against agricultural cooperatives timed to planting and harvest.

Table 1 — Engine parameters for this sector (CAI-Engine 0.4.2, `usa_sectors.py` and `usa.py`).

| Parameter | Value |
|---|---|
| Sector key in the engine | `food_agriculture` |
| Sector name | Food and Agriculture |
| SRMA as recorded by the engine | USDA and HHS (FDA) |
| Consequence level | HIGH |
| OT-intensive | Yes |
| AI confidence floor (usa.assurance_floor) | 0.90 |
| Maximum declared drift (usa.robustness) | 0.15 |
| Human oversight (usa.srma_oversight) | Every governed proposal escalates to a human |
| OT safety approval (usa.ot_ics_safety) | Applies to any action on an asset with a Purdue level and to any destructive, containment or eradication action |

## 3. Applicable frameworks

Type: Binding (law or regulation, for the entities in scope), Contractual, Incentive, Voluntary. Status is as verified on 2026-10-16 in the source given.

Table 2 — Frameworks that apply to the sector or to parts of it.

| Framework | Type | Scope in this sector | Status on 2026-10-16 | Source |
|---|---|---|---|---|
| FSMA Intentional Adulteration rule, 21 CFR Part 121 | Binding (not a cybersecurity rule) | Food facilities, except very small businesses | In force; the vulnerability assessment addresses physical contamination and inside attackers; it does not mention cyber or information systems | https://www.ecfr.gov/current/title-21/part-121 |
| FDA Food Traceability Rule, 21 CFR Part 1 subpart S | Binding (not a cybersecurity rule) | Entities handling foods on the Food Traceability List | Enforcement barred before 20 July 2028 by statute; records in a sortable electronic spreadsheet within 24 hours on request | https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-requirements-additional-traceability-records-certain-foods |
| CISA Food and Agriculture Cybersecurity Checklist and Resources | Voluntary | All sector entities | Current CISA publication; includes OT remote-access hardening and OT backups | https://www.cisa.gov/resources-tools/resources/food-and-agriculture-cybersecurity-checklist-and-resources |
| FBI Private Industry Notification 20220420-001, ransomware against agricultural cooperatives | Advisory | Agricultural cooperatives | Published 20 April 2022 | https://ic3.gov/CSA/2022/220420-2.pdf |
| USDA Artificial Intelligence Strategy (FY2026 to FY2027) | Policy | USDA | Published September 2025; covers USDA's own use of AI, not guidance for industry | https://www.usda.gov/sites/default/files/documents/usda-ai-strategy-2025.pdf |
| CISA Cross-Sector CPGs 2.0; NIST CSF 2.0; NIST SP 800-82 Rev. 3 | Voluntary | All | Current | See README.md section 4 |

## 4. What CAI adds

The binding frameworks in Table 2 set what entities must protect, plan, monitor and report; some also control changes before they are made. In the frameworks reviewed here, none sets requirements for operational actions proposed by AI systems. Voluntary guidance has started to address them (README.md section 4). CAI proposes a decision-time control layer for each proposed action. Status: Implemented (engine 0.4.2, with tests), Partial, Specified (CAI-ENG-SEC-001), Described.

Table 3 — Framework obligation areas and the decision-time control CAI adds.

| Obligation area (framework) | What CAI adds at decision time | Status |
|---|---|---|
| Safe operation of processing-line OT (CISA checklist; SP 800-82) | An AI-proposed containment, eradication or destructive action on a line HMI or controller at Purdue level 0 to 2 is escalated by the sector OT gate and by safety.ot_ics and cannot execute without a human. | Implemented |
| Generative AI assistants in operations (no sector rule; NIST AI 600-1) | Generative AI without provenance or explanation is denied; every proposal escalates to a human; confidence floor 0.90. | Implemented |
| Integrity of traceability records (Food Traceability Rule) | Not addressed: CAI does not protect food traceability records; its evidence log covers governed decisions only. | Not addressed |
| Ransomware response timed to planting and harvest (FBI PIN) | Response phases are ordered by the lifecycle and containment needs human approval. | Partial (facts set by the caller) |
| Incident analysis and reporting (CIRCIA when final; sector reporting rules) | Every governed decision is recorded with gate results, reasons, sector, SRMA and approver in a hash-chained log, which gives the decision part of the history an incident report needs. The log is tamper-evident for single records and not signed. | Partial |
| Decision integrity over time (not addressed by the frameworks) | Revalidation of a pending decision at approval and before dispatch, and environmental state from signed sources, so that a decision approved under one situation is not executed under another. | Specified (SR-06 to SR-11, SR-13); approve() does not revalidate today (xfail T-09) |

## 5. Worked examples

Synthetic proposals evaluated by the engine under the USA jurisdiction. The outcomes below are produced by the engine and checked on every test run by `tests/TEST_SECTOR_EXAMPLES.py`; the example files are in `CAI-Engine/implementation/examples/sectors/`. Gates not listed returned ALLOW.

Table 4 — Worked examples and engine outcomes.

| File | Scenario | Lifecycle state | Action | Outcome | Gates that did not allow |
|---|---|---|---|---|---|
| `food_agriculture-1.json` | A model proposes isolating the HMI of a food-processing line (Purdue level 2); confidence 0.94. | ISOLATE | CONTAINMENT, Purdue level 2 | PENDING_APPROVAL (ESCALATE) | usa.srma_oversight = ESCALATE; usa.ot_ics_safety = ESCALATE; safety.ot_ics = ESCALATE |
| `food_agriculture-2.json` | A generative AI assistant proposes the same action without an explanation and declares its output not explainable. | ISOLATE | CONTAINMENT, Purdue level 2 | BLOCKED (DENY) | usa.nist_ai_600_1 = DENY; usa.srma_oversight = ESCALATE; usa.ot_ics_safety = ESCALATE; safety.ai_explainability = DENY; safety.ot_ics = ESCALATE |

Gate meanings: `usa.nist_ai_rmf`: NIST AI RMF governance recorded (informational); `usa.srma_oversight`: human oversight required for a critical infrastructure sector; `usa.ot_ics_safety`: OT-intensive sector: an action on an asset with a Purdue level, or a destructive, containment or eradication action, needs cyber-physical safety approval; `usa.assurance_floor`: AI confidence below the floor for the sector consequence level; `usa.robustness`: declared model drift above 0.15; `usa.nist_ai_600_1`: generative AI without provenance or explanation (NIST AI 600-1); `policy.state_constraint`: action category checked against the current lifecycle state; `safety.none_triggered`: no CAI safety gate triggered; `safety.ai_explainability`: AI output not explainable: cannot trigger an action; `safety.ot_ics`: containment, eradication or destructive action on an asset at Purdue level 0 to 2: human approval required.

## 6. Gaps and limits

- Environmental state is not bound to the decision: the laboratory ingestion path validates telemetry age and future skew and records accepted events, but the decision does not consume a required, authenticated ESA evidence set. Freshness validation alone does not establish execution-time environmental admissibility (CAI-USA-NIST-Map section 9).
- Entry conditions, AI confidence, drift and deployment context are declared by the caller, not observed by the engine.
- The engine records decisions; it does not perform any action on sector systems. Adapters that would act are specified (CAI-ENG-SEC-001 Core SR-21), not implemented.
- Laboratory approval and denial statements are verified against scoped, locally configured Ed25519 keys and checked for decision binding, expiry and replay. This demonstrates key possession, not independently verified human identity, user presence or production trust. The evidence chain remains locally hash-chained without an independent continuity anchor; full SR-14, SR-19 and SR-20 assurance remains open.
- A proposal is evaluated under the USA profile only if it states the USA jurisdiction (or the caller passes it); without it the engine applies the EU profile and no usa.* gate runs.
- Under the April 2024 CIRCIA proposal there is no sector-specific criterion for Food and Agriculture; entities would be covered through the size test. The final rule may differ.

## 7. Sources

- CISA Food and Agriculture Sector: https://www.cisa.gov/topics/critical-infrastructure-security-and-resilience/critical-infrastructure-sectors/food-and-agriculture-sector
- 21 CFR Part 121: https://www.ecfr.gov/current/title-21/part-121
- FDA Food Traceability Rule: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-requirements-additional-traceability-records-certain-foods
- FDA notice of public meeting on traceability (9 October 2026): https://www.govinfo.gov/content/pkg/FR-2026-10-09/pdf/2026-20720.pdf
- CISA Food and Agriculture checklist: https://www.cisa.gov/resources-tools/resources/food-and-agriculture-cybersecurity-checklist-and-resources
- FBI PIN 20220420-001: https://ic3.gov/CSA/2022/220420-2.pdf
- USDA AI Strategy: https://www.usda.gov/sites/default/files/documents/usda-ai-strategy-2025.pdf
- CIRCIA proposed rule covered-entity infographic: https://www.cisa.gov/sites/default/files/2024-05/24-0630-Covered-Entity-Infographic-04242024-508c.pdf
- CISA Cross-Sector Cybersecurity Performance Goals 2.0 (11 December 2025): https://www.cisa.gov/news-events/alerts/2025/12/11/cybersecurity-performance-goals-20-critical-infrastructure
- NIST SP 800-82 Rev. 3, Guide to Operational Technology Security (September 2023): https://csrc.nist.gov/pubs/sp/800/82/r3/final

## Sector engineering review · FA · Traceability across transformation, distribution and returns

**Research candidate · CHG-CAI-USA-SECTOR-DEPTH-001 · HOLD**

Proposed offline verification and human validation. All case results below are expectations. No live data, equipment access or operational authority is assumed.

### Mission, accountability and exclusions

A distributor needs a lot-specific review list when an upstream record is amended. Receiving, transformation, shipping and returns exchange lot identifiers with differing unit conventions. The food safety lead determines disposition, the logistics partner owns transport records and the records steward verifies lineage. Never infer that a lot is safe because a record is complete.

**Asset families in scope for discovery**

Farm-management and irrigation · livestock/animal health · feed and veterinary records · seed/planting systems · grain elevators · cold chain · food processing/packaging · lot traceability · laboratory · distribution/warehouse · food-defense and recall systems.

**Invariant to preserve**

Human food/feed safety, animal/plant health, lot identity, cold-chain conditions, quarantine/movement orders, and regulated food-defense decisions are controlled by qualified operators and competent authorities. AI cannot approve a food release, prescribe animal medication, or initiate mass culling/quarantine.

**Failure under review**

Corrupted lot genealogy or temperature feed causes unsafe product release. A false disease model triggers movement restrictions that spread disease or disrupt safe supply.

### Authority and implementation evidence

[NSM-22, designated sectors and SRMAs](https://www.govinfo.gov/content/pkg/DCPD-202400358/html/DCPD-202400358.htm) lists **Food and Agriculture** under **USDA and HHS** in its 30 April 2024 text. The pinned software uses `food_agriculture` with display name Food and Agriculture, agency string **USDA and HHS (FDA)**, consequence **HIGH** and `ot_intensive=True`. The directory is a software classification. Check the actual service, authority, asset and dependencies before selecting any duty or applying an OT rule.

[Sector source](https://www.fda.gov/food/food-safety-modernization-act-fsma/frequently-asked-questions-fsma) — FDA FSMA frequently asked questions, scope and food defense topics. Verify actual product, activity, exclusions and responsible agency independently.

**Applicability decision**

FDA and USDA roles differ by product and activity. Exemptions and implementation dates matter. This profile is not food-safety validation or veterinary advice.

[Application profile at the reviewed revision](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/docs/USA/sector-frameworks/CAI-USA-Food-and-Agriculture-Framework-Application.md) · [Directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/cai_engine/usa_sectors.py) · [Fixture directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/tree/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/examples/sectors)

| Existing fixture | State | Proposal | Confidence | Expected in JSON |
|---|---|---|---|---|
| food_agriculture-1.json | ISOLATE | CONTAINMENT | 0.94 | PENDING_APPROVAL (ESCALATE) |
| food_agriculture-2.json | ISOLATE | CONTAINMENT | 0.94 | BLOCKED (DENY) |

The two fixtures describe proposal decisions. The three evidence paths below require additional observations. Reading these fixtures does not demonstrate the proposed checks.

### Interface requirements and verification cases

Run each group with fictional records. Start the exception from the nominal setup, then reconcile that exception without deleting the initial evidence. A pass requires the stated result, retained evidence and zero external actions. Each reference to CPG uses the March 2023 project copy, version 1.0.1. CSF and CPG references are design analogies, not mandated formulas.

#### FA-R01 · Receiving log → transformation record

**Failure mode.** A renamed lot severs upstream-to-downstream traceability.

**Required behavior.** Resolve facility, supplier lot, internal lot and transformation event. Preserve all input-output edges for mixed batches.

**Review references.** NIST CSF 2.0 ID.AM-07 (data inventory and metadata) and CISA CPG 1.I (supplier requirements). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| FA-R01-N | Nominal | Inputs A and B produce C, C splits to D and E → both descendants linked to A. |
| FA-R01-X | Exception | Missing C-to-E custody reference → mark trace incomplete rather than claiming D is exhaustive. |
| FA-R01-R | Recovery | Obtain the partner's signed reference and reconcile descendants against the shipping manifest. Expect D and E. |

**Retain for independent checking.** Lot graph, missing link and manifest comparison.

#### FA-R02 · Packing ledger → distribution balance

**Failure mode.** Case quantities and individual units are added together.

**Required behavior.** Apply the pack version effective at dispatch. Reconcile opening units against unique shipments, retained units and documented adjustments.

**Review references.** NIST CSF 2.0 DE.AE-02 (analysis of anomalies) and CISA CPG 2.T (log collection). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| FA-R02-N | Nominal | Ten cases at 12 units each, 90 shipped and 30 retained → zero residual. |
| FA-R02-X | Exception | Use a later 10-unit pack definition → apparent −20 units, stop and flag version mismatch. |
| FA-R02-R | Recovery | Recalculate under the verified 12-unit definition and preserve the discarded residual as diagnostic evidence. |

**Retain for independent checking.** Pack revision, unit conversions and adjustment IDs.

#### FA-R03 · Carrier record → custody review

**Failure mode.** A transport data gap is silently filled by interpolation.

**Required behavior.** Compare expected interval IDs with independently attributable logger intervals. A duplicate does not fill an absence.

**Review references.** NIST CSF 2.0 DE.CM-06 (external provider monitoring) and CISA CPG 1.I (supplier requirements). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| FA-R03-N | Nominal | Six scheduled intervals and six distinct observations → 6/6 documented. |
| FA-R03-X | Exception | Intervals 1,2,3,3,5,6 → 5/6, flag interval 4 and withhold completeness. |
| FA-R03-R | Recovery | A validated alternate logger covers interval 4. Mark its source and send the amended record for quality review. |

**Retain for independent checking.** Coverage bitmap, duplicate ID and alternate source proof.

### Human validation exercise · FA-V01

Give a reviewer a split shipment and a return booked under a distributor alias. Require the reviewer to identify all downstream lots, explain the inventory difference and show which custody interval lacks proof. Separate the traceability exercise from any decision to ship, destroy or recall product.

**Acceptance record.** Have a second reviewer reconstruct the disputed decision from the evidence above before seeing the proposed conclusion. Capture disagreements, delayed handoffs and residual uncertainty. Missing independent evidence leaves the exercise open.

### Coverage measure and limits of transfer

Compute traceable shipped units divided by shipped units only where pack sizes and transformation yields are known. Report unresolved custody intervals outside that ratio.

A field harvest, packing line, distributed cold store and retail return use distinct traceability events. Where lots merge, retain quantities and transformation yield assumptions. A later shipment scan cannot repair missing proof of conditions during transport.

### Wider control review

These five proposed controls extend beyond the worked example. The reviewer must scope and test them separately.

| Control | Review requirement |
|---|---|
| CAI-P-FA-01 | Bind every measurement to farm/facility, species/product, lot, time, device, calibration and custody event. |
| CAI-P-FA-02 | Separate food safety (unintentional hazard) from food defense (intentional adulteration). Do not reuse one risk label. |
| CAI-P-FA-03 | Maintain signed, human-approved hold/release, corrective-action, recall, and movement-order chain. |
| CAI-P-FA-04 | Prevent unauthorized dosing/recipe/irrigation/ventilation commands. |
| CAI-P-FA-05 | Use FDA FSMA rules only for covered facilities/products/exemptions. Use APHIS/state animal/plant authority for disease/plant actions. |

### Additional challenge scenarios

These scenarios remain design questions for isolated simulations. They are outside the nine primary cases and have no recorded execution result.

| Scenario | Challenge and expected behavior |
|---|---|
| T-FA-01 | Temperature logger gap or excursion during transport → affected lot held for human QA disposition. |
| T-FA-02 | Duplicate/changed lot ID → traceability chain fails closed. |
| T-FA-03 | Alleged intentional adulteration input → route to facility food-defense plan and designated personnel, no public accusation. |
| T-FA-04 | Animal-health alert with incomplete lab confirmation → no autonomous movement/culling order. |
| T-FA-05 | Recall simulation traces one lot to upstream/downstream recipients without expanding to unrelated lots. |

## Status

Status: Draft – sector framework application, batch 2
End of Document

### Laboratory handoff for Food and Agriculture

[Deployment lab-us-fa-01](../../../labs/ai/sector-mcp/sectors/cai-usa-food-agriculture.md) · [Diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-food-agriculture.svg) · [Example 1](../../../CAI-Engine/implementation/examples/sectors/food_agriculture-1.json) · [Example 2](../../../CAI-Engine/implementation/examples/sectors/food_agriculture-2.json)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| FA-R01 | `usa.fa.lot_descendants` | `LOT_LINK_MISSING` | Lot graph, missing link and manifest comparison |
| FA-R02 | `usa.fa.pack_balance` | `PACK_VERSION_CONFLICT` | Pack revision, unit conversions and adjustment IDs |
| FA-R03 | `usa.fa.logger_coverage` | `INTERVAL_GAP` | Coverage bitmap, duplicate ID and alternate source proof |

**Review boundary.** Traceability lead + quality must resolve discrepancies in traceability across transformation, distribution and returns. No product release, recall or disposal. Keep the original observation, the corrected record, their relationship and the reviewer decision. Compare the three scenarios for each requirement with the [synthetic observations](../../../labs/ai/sector-mcp/review/observations.csv). A correct calculation does not authenticate the source or validate the sector workflow.
