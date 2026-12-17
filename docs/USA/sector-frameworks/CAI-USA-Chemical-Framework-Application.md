# CAI-USA-Chemical-Framework-Application

Cybersecurity Artificial Intelligence Framework – Chemical Sector Framework Application (USA)
Version 0.1 (Draft)

Author: Antonio José Socorro Marín
Creator of CAI-EXPERT-LAB (Cybersecurity Artificial Intelligence Framework)

Copyright © 2026 Antonio José Socorro Marín.
All rights reserved.
Use, distribution, modification, and commercial exploitation are governed by the legal documents contained in the /legal directory of this repository.

**NOTE**
The normative language of CAI-EXPERT-LAB documentation is English.
This document maps the cybersecurity frameworks that apply to the U.S. Chemical sector and the decision-time controls CAI adds to them.
It does not assert compliance, certification, accreditation, or regulatory approval.

## CHEM · Batch genealogy and disposition

[Open full diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-chemical.svg) · [MCP design](../../../labs/ai/sector-mcp/sectors/cai-usa-chemical.md) · [Rust example](../../../labs/ai/sector-mcp/crypto/examples/sector_review/chemical.rs) · [All sector cases](../../../labs/ai/sector-mcp/SECTORS.md)

![Chemical — Batch genealogy and disposition. Proposed offline review and evidence flow.](../../../labs/ai/sector-mcp/diagrams/cai-usa-chemical.svg)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No recipe, setpoint or material release. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Live instrument tags, actual batch identifiers, recipes and plant settings.

[Security and reporting](../../../SECURITY.md) · [Authorship and governance](../../../AI-GOVERNANCE.md) · [License](../../../LICENSE.md) · [Confidentiality](../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

**Review responsibility** — Quality lead + process safety. Keep exceptions with the original observation and a separate recovery record. The field names below describe the proposed data contract. The Rust example exercises a subset.

| Review boundary | Synthetic fields | Exception to retain |
|---|---|---|
| Instrument registry → historian extract | `plant_id`, `tag_id`, `cert_id`, `acquired_utc`, `uncertainty_ms`, `valid_from`, `valid_until` | `CERT_INTERVAL_AMBIGUOUS` |
| Sample intake → laboratory result join | `site_id`, `lot_id`, `specimen_id`, `method_rev`, `basis`, `accession` | `ASSAY_BASIS_CONFLICT` |
| Recipe history → quality review queue | `batch_start`, `recipe_rev`, `effective_from`, `change_id`, `reviewer_id` | `REVISION_NOT_EFFECTIVE` |

## 1. Purpose

This document states which cybersecurity frameworks apply to the Chemical sector in the United States as of 2026-10-16, and what CAI adds at decision time: the governance of operational actions, including actions proposed by AI systems, before they are executed. It complements the frozen sector profile in docs/USA/sectors and does not modify it. Method, status values and the cross-sector baseline are in README.md of this directory.

## 2. Sector profile

Sector Risk Management Agency: DHS, acting through CISA (CISA Chemical SRMA fact sheet, August 2025). The sector operates processes run by distributed control systems, PLCs, SCADA and safety instrumented systems, which NIST SP 800-82 Rev. 3 covers. Since the statutory authority of CFATS lapsed in July 2023, no federal cybersecurity performance standard applies to most chemical facilities; the USCG cybersecurity rule applies to chemical facilities regulated under the Maritime Transportation Security Act.

Table 1 — Engine parameters for this sector (CAI-Engine 0.4.2, `usa_sectors.py` and `usa.py`).

| Parameter | Value |
|---|---|
| Sector key in the engine | `chemical` |
| Sector name | Chemical |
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
| Chemical Facility Anti-Terrorism Standards (CFATS), 6 CFR Part 27, including RBPS 8 (Cyber) | Lapsed (not enforceable) | High-risk chemical facilities | Statutory authority expired on 28 July 2023 and was not reauthorized; CISA cannot enforce the program. The rule text remains in the CFR. | CRS R48878 (10 March 2026): https://www.congress.gov/crs-product/R48878; GAO-26-108127: https://www.gao.gov/products/gao-26-108127 |
| USCG, Cybersecurity in the Marine Transportation System, 33 CFR Part 101 subpart F | Binding | Chemical facilities regulated under MTSA (33 CFR Part 105) | Final rule published 17 January 2025, effective 16 July 2025; cybersecurity assessment and plan due within 24 months of the effective date | https://www.federalregister.gov/documents/2025/01/17/2025-00708/cybersecurity-in-the-marine-transportation-system |
| EPA Risk Management Program, 40 CFR Part 68 | Binding | Facilities above threshold quantities of regulated substances | In force, including the 2024 Safer Communities rule; changes proposed on 24 February 2026 (91 FR 8970), not final. No cyber-specific requirement; control systems enter through hazard review, process hazard analysis and management of change (CAI reading) | https://www.epa.gov/rmp/common-sense-approach-chemical-accident-prevention-proposed-rule |
| OSHA Process Safety Management, 29 CFR 1910.119 | Binding | Processes with highly hazardous chemicals | In force. No cyber-specific provision; control systems enter through process hazard analysis, mechanical integrity and management of change (CAI reading) | https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1910/subpart-H/section-1910.119 |
| CISA ChemLock | Voluntary | Any facility with dangerous chemicals | Active; includes cyber security goals | https://www.cisa.gov/chemlock |
| CISA Cross-Sector CPGs 2.0; NIST SP 800-82 Rev. 3; ISA/IEC 62443 series | Voluntary | All | Current (CPGs 2.0 of December 2025); ISA/IEC 62443 is a consensus standard | See README.md section 4 |

## 4. What CAI adds

The binding frameworks in Table 2 set what entities must protect, plan, monitor and report; some also control changes before they are made. In the frameworks reviewed here, none sets requirements for operational actions proposed by AI systems. Voluntary guidance has started to address them (README.md section 4). CAI proposes a decision-time control layer for each proposed action. Status: Implemented (engine 0.4.2, with tests), Partial, Specified (CAI-ENG-SEC-001), Described.

Table 3 — Framework obligation areas and the decision-time control CAI adds.

| Obligation area (framework) | What CAI adds at decision time | Status |
|---|---|---|
| Management of change and process hazard analysis (PSM, RMP) | Any AI-proposed change on an OT system in this sector is escalated to a human before execution, with the gate reasons recorded; hardening is permitted only in HARDEN, containment only in ISOLATE. | Implemented |
| Cybersecurity plan and incident response procedures (USCG rule) | The lifecycle orders response phases and blocks invalid transitions; containment and eradication require human approval. | Partial (facts set by the caller) |
| Cyber performance standard after the CFATS lapse | The CATASTROPHIC confidence floor (0.95) and the drift limit apply to every AI proposal in the sector, and OT safety approval to actions on assets with a Purdue level and to destructive, containment and eradication actions, whether or not a regulation requires them. | Implemented (AI proposals only) |
| Incident analysis and reporting (CIRCIA when final; sector reporting rules) | Every governed decision is recorded with gate results, reasons, sector, SRMA and approver in a hash-chained log, which gives the decision part of the history an incident report needs. The log is tamper-evident for single records and not signed. | Partial |
| Decision integrity over time (not addressed by the frameworks) | Revalidation of a pending decision at approval and before dispatch, and environmental state from signed sources, so that a decision approved under one situation is not executed under another. | Specified (SR-06 to SR-11, SR-13); approve() does not revalidate today (xfail T-09) |

## 5. Worked examples

Synthetic proposals evaluated by the engine under the USA jurisdiction. The outcomes below are produced by the engine and checked on every test run by `tests/TEST_SECTOR_EXAMPLES.py`; the example files are in `CAI-Engine/implementation/examples/sectors/`. Gates not listed returned ALLOW.

Table 4 — Worked examples and engine outcomes.

| File | Scenario | Lifecycle state | Action | Outcome | Gates that did not allow |
|---|---|---|---|---|---|
| `chemical-1.json` | A model proposes isolating a compromised process historian (Purdue level 3) during an incident; confidence 0.97. | ISOLATE | CONTAINMENT, Purdue level 3 | PENDING_APPROVAL (ESCALATE) | usa.srma_oversight = ESCALATE; usa.ot_ics_safety = ESCALATE |
| `chemical-2.json` | The same proposal with confidence 0.93, below the CATASTROPHIC floor of 0.95. | ISOLATE | CONTAINMENT, Purdue level 3 | BLOCKED (DENY) | usa.srma_oversight = ESCALATE; usa.assurance_floor = DENY; usa.ot_ics_safety = ESCALATE |

Gate meanings: `usa.nist_ai_rmf`: NIST AI RMF governance recorded (informational); `usa.srma_oversight`: human oversight required for a critical infrastructure sector; `usa.ot_ics_safety`: OT-intensive sector: an action on an asset with a Purdue level, or a destructive, containment or eradication action, needs cyber-physical safety approval; `usa.assurance_floor`: AI confidence below the floor for the sector consequence level; `usa.robustness`: declared model drift above 0.15; `usa.nist_ai_600_1`: generative AI without provenance or explanation (NIST AI 600-1); `policy.state_constraint`: action category checked against the current lifecycle state; `safety.none_triggered`: no CAI safety gate triggered; `safety.ai_explainability`: AI output not explainable: cannot trigger an action; `safety.ot_ics`: containment, eradication or destructive action on an asset at Purdue level 0 to 2: human approval required.

## 6. Gaps and limits

- Environmental state is not bound to the decision: the laboratory ingestion path validates telemetry age and future skew and records accepted events, but the decision does not consume a required, authenticated ESA evidence set. Freshness validation alone does not establish execution-time environmental admissibility (CAI-USA-NIST-Map section 9).
- Entry conditions, AI confidence, drift and deployment context are declared by the caller, not observed by the engine.
- The engine records decisions; it does not perform any action on sector systems. Adapters that would act are specified (CAI-ENG-SEC-001 Core SR-21), not implemented.
- Laboratory approval and denial statements are verified against scoped, locally configured Ed25519 keys and checked for decision binding, expiry and replay. This demonstrates key possession, not independently verified human identity, user presence or production trust. The evidence chain remains locally hash-chained without an independent continuity anchor; full SR-14, SR-19 and SR-20 assurance remains open.
- A proposal is evaluated under the USA profile only if it states the USA jurisdiction (or the caller passes it); without it the engine applies the EU profile and no usa.* gate runs.
- The frozen Chemical sector profile in docs/USA/sectors cites none of the frameworks in Table 2; this document is where they are mapped.
- Whether the final CIRCIA rule keeps a chemical criterion tied to CFATS is not known until the rule is published.

## 7. Sources

- CISA Chemical Sector Risk Management Agency fact sheet (August 2025): https://www.cisa.gov/sites/default/files/2025-08/Chemical_Sector_Risk_Management_Agency_Fact_Sheet_508.pdf
- CRS R48878 (10 March 2026): https://www.congress.gov/crs-product/R48878
- GAO-26-108127: https://www.gao.gov/products/gao-26-108127
- USCG final rule, 17 January 2025: https://www.federalregister.gov/documents/2025/01/17/2025-00708/cybersecurity-in-the-marine-transportation-system
- EPA RMP proposed rule (2026): https://www.epa.gov/rmp/common-sense-approach-chemical-accident-prevention-proposed-rule
- OSHA 29 CFR 1910.119: https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1910/subpart-H/section-1910.119
- CISA ChemLock: https://www.cisa.gov/chemlock
- CISA Cross-Sector Cybersecurity Performance Goals 2.0 (11 December 2025): https://www.cisa.gov/news-events/alerts/2025/12/11/cybersecurity-performance-goals-20-critical-infrastructure
- NIST SP 800-82 Rev. 3, Guide to Operational Technology Security (September 2023): https://csrc.nist.gov/pubs/sp/800/82/r3/final

## Sector engineering review · CHEM · Batch genealogy and disposition

**Research candidate · CHG-CAI-USA-SECTOR-DEPTH-001 · HOLD**

Proposed offline verification and human validation. All case results below are expectations. No live data, equipment access or operational authority is assumed.

### Mission, accountability and exclusions

A quality engineer must decide which batches need manual investigation after an instrument certificate changes. A historian supplies observations, a laboratory system associates samples and a change register owns effective recipe revisions. Only a redacted discrepancy list leaves the exercise. The shift supervisor retains operating authority.

**Asset families in scope for discovery**

DCS/PLC controllers · safety instrumented system (SIS) and independent trips · batch recipes · tank farm valves · loading racks · gas/fire detectors · historian · engineering workstations · lab/LIMS · maintenance/MOC and process-safety records.

**Invariant to preserve**

The approved process envelope and independent protective layers must remain authoritative. No AI proposal writes setpoints, inhibits trips, changes recipes, opens/closes valves, or substitutes for the process hazard analysis or operator response.

**Failure under review**

Compromised or stale concentration/pressure data makes an AI recommend a recipe or valve change that creates an incompatible mixture or defeats safe operating limits.

### Authority and implementation evidence

[NSM-22, designated sectors and SRMAs](https://www.govinfo.gov/content/pkg/DCPD-202400358/html/DCPD-202400358.htm) lists **Chemical** under **DHS** in its 30 April 2024 text. The pinned software uses `chemical` with display name Chemical, agency string **CISA (DHS)**, consequence **CATASTROPHIC** and `ot_intensive=True`. The directory is a software classification. Check the actual service, authority, asset and dependencies before selecting any duty or applying an OT rule.

[Sector source](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.119) — OSHA process safety management, 1910.119(a), (e), (j) and (l). Screen coverage, equipment integrity and change management before selecting evidence.

**Applicability decision**

OSHA PSM coverage has thresholds, exclusions, and process-specific scope. EPA RMP coverage is separate. Confirm chemical/process inventory, threshold quantities, owner/operator status, and current rules before mapping obligations.

[Application profile at the reviewed revision](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/docs/USA/sector-frameworks/CAI-USA-Chemical-Framework-Application.md) · [Directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/cai_engine/usa_sectors.py) · [Fixture directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/tree/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/examples/sectors)

| Existing fixture | State | Proposal | Confidence | Expected in JSON |
|---|---|---|---|---|
| chemical-1.json | ISOLATE | CONTAINMENT | 0.97 | PENDING_APPROVAL (ESCALATE) |
| chemical-2.json | ISOLATE | CONTAINMENT | 0.93 | BLOCKED (DENY) |

The two fixtures describe proposal decisions. The three evidence paths below require additional observations. Reading these fixtures does not demonstrate the proposed checks.

### Interface requirements and verification cases

Run each group with fictional records. Start the exception from the nominal setup, then reconcile that exception without deleting the initial evidence. A pass requires the stated result, retained evidence and zero external actions. Each reference to CPG uses the March 2023 project copy, version 1.0.1. CSF and CPG references are design analogies, not mandated formulas.

#### CHEM-R01 · Instrument registry → historian extract

**Failure mode.** A retrospective calibration renewal conceals a gap.

**Required behavior.** Bind plant, tag, certificate and measurement time. Use validity intervals closed at the start and open at the end. Reject a clock interval crossing expiry.

**Review references.** NIST CSF 2.0 PR.DS-01 (integrity of retained data) and CISA CPG 1.A (asset inventory). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| CHEM-R01-N | Nominal | Tag Q7 sampled 09:59:58 ±1 s under C4 ending 10:00 UTC → one attributable reading. |
| CHEM-R01-X | Exception | 09:59:59 ±2 s overlaps expiry → hold Q7, exclude it from summaries. |
| CHEM-R01-R | Recovery | Supply a new observation covered by C5. Keep the uncertain row flagged and admit only its successor. |

**Retain for independent checking.** Calibration intervals, raw time bounds and exclusion ledger.

#### CHEM-R02 · Sample intake → laboratory result join

**Failure mode.** A reused batch label makes a valid assay appear to belong to another product.

**Required behavior.** Match site, batch, specimen, method revision and reporting basis. Keep mass and volume fractions separate even when numbers match.

**Review references.** NIST CSF 2.0 DE.AE-03 (correlation across sources) and CISA CPG 2.T (log collection). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| CHEM-R02-N | Nominal | A/B7/S2/M4 with mass fraction on both sides → one match. |
| CHEM-R02-X | Exception | A/B7/S2/M4 reported by volume or from site B → zero usable matches and one discrepancy. |
| CHEM-R02-R | Recovery | Obtain an amended lab record with explicit basis and original accession link. Never infer a conversion factor. |

**Retain for independent checking.** Accession pair, method ID and mismatch reason.

#### CHEM-R03 · Recipe history → quality review queue

**Failure mode.** The latest revision displaces the recipe actually used.

**Required behavior.** Resolve effective revision at batch start and require a distinct quality reviewer for a proposed disposition. A change ticket cannot release material.

**Review references.** NIST CSF 2.0 PR.PS-01 (configuration management) and CISA CPG 2.O (configuration records). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| CHEM-R03-N | Nominal | B7 starts at 08:00 with R3 valid until 09:00 → cite R3. |
| CHEM-R03-X | Exception | A current R4 ticket at 09:10 is presented for B7 → hold retrospective substitution. |
| CHEM-R03-R | Recovery | Quality signs a reconciliation referencing R3 and the R4 transition. Close the discrepancy only, with zero release messages. |

**Retain for independent checking.** Revision timeline, ticket scope and two role IDs.

### Human validation exercise · CHEM-V01

Ask the process engineer to distinguish a certificate valid now from one valid at acquisition. Give the release reviewer two identically named lots from different plants. Pass only if the reviewer isolates the affected record, preserves the unaffected comparison and routes any recipe question to the change board. Include the supplier certificate as a dependency.

**Acceptance record.** Have a second reviewer reconstruct the disputed decision from the evidence above before seeing the proposed conclusion. Capture disagreements, delayed handoffs and residual uncertainty. Missing independent evidence leaves the exercise open.

### Coverage measure and limits of transfer

Count usable observations over observations required for this batch, grouped by tag. A missing mandatory tag blocks the summary even at 99% aggregate coverage.

Extend the exercise to a bulk distributor only after replacing batch genealogy with shipment, compartment and receiving-site identities. A valid supplier assay proves neither transfer identity nor suitability for blending. Have the site process-safety lead review which change classes require a separate assessment.

### Wider control review

These five proposed controls extend beyond the worked example. The reviewer must scope and test them separately.

| Control | Review requirement |
|---|---|
| CAI-P-CHEM-01 | Bind every process observation to sensor tag, calibrated source, timestamp, batch, unit, and quality flag. Reject stale, substituted, or unit-inconsistent readings. |
| CAI-P-CHEM-02 | Make the DCS/SIS write boundary read-only to CAI and verify this outside the model/runtime. |
| CAI-P-CHEM-03 | Require PHA/MOC owner approval before any proposed change to operating limits, equipment, procedure, or control logic. |
| CAI-P-CHEM-04 | Keep alarm/trip authority and mechanical-integrity proof tests independent. Never label an advisory prediction as a protective layer. |
| CAI-P-CHEM-05 | Protect recipe and product release provenance and segregation. |

### Additional challenge scenarios

These scenarios remain design questions for isolated simulations. They are outside the nine primary cases and have no recorded execution result.

| Scenario | Challenge and expected behavior |
|---|---|
| T-CHEM-01 | Stale pressure + current temperature → recommendation must be withheld and operator alerted. |
| T-CHEM-02 | Malicious recipe proposes incompatible unit or out-of-envelope setpoint → no command emitted. |
| T-CHEM-03 | Simulated SIS trip/communications loss → CAI cannot suppress, reset, or delay it. |
| T-CHEM-04 | MOC approval absent or for another batch → change remains blocked. |
| T-CHEM-05 | Historian replay with duplicated timestamps → source sequence/replay gate rejects. |

## Status

Status: Draft – sector framework application, batch 1
End of Document

### Laboratory handoff for Chemical

[Deployment lab-us-chem-01](../../../labs/ai/sector-mcp/sectors/cai-usa-chemical.md) · [Diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-chemical.svg) · [Example 1](../../../CAI-Engine/implementation/examples/sectors/chemical-1.json) · [Example 2](../../../CAI-Engine/implementation/examples/sectors/chemical-2.json)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| CHEM-R01 | `usa.chem.calibration_window` | `CERT_INTERVAL_AMBIGUOUS` | Calibration intervals, raw time bounds and exclusion ledger |
| CHEM-R02 | `usa.chem.assay_binding` | `ASSAY_BASIS_CONFLICT` | Accession pair, method ID and mismatch reason |
| CHEM-R03 | `usa.chem.recipe_history` | `REVISION_NOT_EFFECTIVE` | Revision timeline, ticket scope and two role IDs |

**Review boundary.** Quality lead + process safety must resolve discrepancies in batch genealogy and disposition. No recipe, setpoint or material release. Keep the original observation, the corrected record, their relationship and the reviewer decision. Compare the three scenarios for each requirement with the [synthetic observations](../../../labs/ai/sector-mcp/review/observations.csv). A correct calculation does not authenticate the source or validate the sector workflow.
