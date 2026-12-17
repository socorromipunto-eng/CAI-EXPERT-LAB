# CAI-USA-Communications-Framework-Application

Cybersecurity Artificial Intelligence Framework – Communications Sector Framework Application (USA)
Version 0.1 (Draft)

Author: Antonio José Socorro Marín
Creator of CAI-EXPERT-LAB (Cybersecurity Artificial Intelligence Framework)

Copyright © 2026 Antonio José Socorro Marín.
All rights reserved.
Use, distribution, modification, and commercial exploitation are governed by the legal documents contained in the /legal directory of this repository.

**NOTE**
The normative language of CAI-EXPERT-LAB documentation is English.
This document maps the cybersecurity frameworks that apply to the U.S. Communications sector and the decision-time controls CAI adds to them.
It does not assert compliance, certification, accreditation, or regulatory approval.

## COMMS · Service-impact attribution across carrier boundaries

[Open full diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-communications.svg) · [MCP design](../../../labs/ai/sector-mcp/sectors/cai-usa-communications.md) · [Rust example](../../../labs/ai/sector-mcp/crypto/examples/sector_review/communications.rs) · [All sector cases](../../../labs/ai/sector-mcp/SECTORS.md)

![Communications — Service-impact attribution across carrier boundaries. Proposed offline review and evidence flow.](../../../labs/ai/sector-mcp/diagrams/cai-usa-communications.svg)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No rerouting or public reporting. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Subscriber identifiers, precise network locations and customer traffic.

[Security and reporting](../../../SECURITY.md) · [Authorship and governance](../../../AI-GOVERNANCE.md) · [License](../../../LICENSE.md) · [Confidentiality](../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

**Review responsibility** — Network lead + reporting officer. Keep exceptions with the original observation and a separate recovery record. The field names below describe the proposed data contract. The Rust example exercises a subset.

| Review boundary | Synthetic fields | Exception to retain |
|---|---|---|
| Wholesale ticket → retail inventory | `provider_id`, `alias`, `service_id`, `valid_time`, `incident_id` | `ALIAS_UNRESOLVED` |
| Availability probes → duration worksheet | `service_id`, `probe_id`, `time_utc`, `result`, `clock_origin` | `RESTORATION_UNBOUNDED` |
| Service dependency map → incident review | `ticket_id`, `endpoint_token`, `service_class`, `probe_proof` | `ENDPOINT_UNCONFIRMED` |

## 1. Purpose

This document states which cybersecurity frameworks apply to the Communications sector in the United States as of 2026-10-16, and what CAI adds at decision time: the governance of operational actions, including actions proposed by AI systems, before they are executed. It complements the frozen sector profile in docs/USA/sectors and does not modify it. Method, status values and the cross-sector baseline are in README.md of this directory.

## 2. Sector profile

Sector Risk Management Agency: DHS, with CISA carrying out the role. The FCC regulates carriers. In November 2025 the FCC rescinded its January 2025 declaratory ruling that CALEA section 105 imposes cybersecurity obligations, so, apart from the cybersecurity risk management plan required of submarine cable landing licensees (FCC 25-49), no FCC rule now sets general cybersecurity obligations for carriers; sector obligations are about lawful intercept, customer data, outage reporting and equipment supply chain. The engine marks the sector OT-intensive; that is CAI's own classification, based on the physical-service effect of network control actions, not an official designation.

Table 1 — Engine parameters for this sector (CAI-Engine 0.4.2, `usa_sectors.py` and `usa.py`).

| Parameter | Value |
|---|---|
| Sector key in the engine | `communications` |
| Sector name | Communications |
| SRMA as recorded by the engine | CISA (DHS) |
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
| CALEA, 47 U.S.C. 1001 et seq. | Binding | Telecommunications carriers | In force; FCC declaratory ruling FCC 25-9 on section 105 rescinded by FCC 25-81 (adopted 20 November 2025, 90 FR 58006) | https://www.govinfo.gov/content/pkg/FR-2025-12-15/html/2025-22830.htm |
| CPNI rules, 47 CFR 64.2001 et seq. | Binding | Carriers and interconnected VoIP providers | In force, including the 2023 breach-notification update (FCC 23-111) | https://www.ecfr.gov/current/title-47/chapter-I/subchapter-B/part-64/subpart-U |
| Network outage reporting, 47 CFR Part 4 (NORS, DIRS) | Binding | Providers covered by Part 4 | In force; amended by FCC 25-45, effective 16 September 2025 | https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-4 |
| Secure and Trusted Communications Networks Act; FCC Covered List | Binding | New FCC equipment authorizations; reimbursed replacement of covered equipment | In force; consumer-grade routers produced abroad added on 23 March 2026 (DA 26-278), except those with a DoW or DHS Conditional Approval | https://docs.fcc.gov/public/attachments/DA-26-278A1.pdf |
| Submarine cable landing license rules (FCC 25-49, 90 FR 48648) | Binding | Submarine cable applicants and licensees | Effective 26 November 2025 (some sections later); licensees certify a cybersecurity and physical security risk management plan | https://www.federalregister.gov/documents/2025/10/27/2025-19658/review-of-submarine-cable-landing-license-rules-and-procedures-to-assess-evolving-national-security |
| U.S. Cyber Trust Mark (IoT labeling) | Voluntary | Consumer IoT products | Program continues; new Lead Administrator selected in April 2026 | https://www.fcc.gov/document/fcc-selects-ioxt-new-cyber-trust-mark-program-lead-administrator |
| Enhanced Visibility and Hardening Guidance for Communications Infrastructure (CISA, NSA, FBI and partners) | Voluntary | Network operators | Published 3 December 2024 | https://cisa.gov/resources-tools/resources/enhanced-visibility-and-hardening-guidance-communications-infrastructure |
| CISA Cross-Sector CPGs 2.0; NIST CSF 2.0 | Voluntary | All | Current | See README.md section 4 |

## 4. What CAI adds

The binding frameworks in Table 2 set what entities must protect, plan, monitor and report; some also control changes before they are made. In the frameworks reviewed here, none sets requirements for operational actions proposed by AI systems. Voluntary guidance has started to address them (README.md section 4). CAI proposes a decision-time control layer for each proposed action. Status: Implemented (engine 0.4.2, with tests), Partial, Specified (CAI-ENG-SEC-001), Described.

Table 3 — Framework obligation areas and the decision-time control CAI adds.

| Obligation area (framework) | What CAI adds at decision time | Status |
|---|---|---|
| Hardening of network equipment (CISA/NSA hardening guidance) | An AI-proposed hardening change is permitted only in HARDEN and escalates to a human, as in every critical infrastructure sector, with reasons recorded. | Implemented |
| Response sequencing during an intrusion | Eradication proposed while the lifecycle is still in DETECT is denied by the state constraint; containment and eradication need human approval. | Implemented |
| Outage and breach reporting (Part 4, CPNI) | Every governed decision is recorded with gate results, reasons, sector, SRMA and approver in a hash-chained log, which gives the decision part of the history an incident report needs. The log is tamper-evident for single records and not signed. | Partial |
| Equipment supply chain (Covered List) | Not addressed: CAI does not check the provenance or authorization of equipment. | Not addressed |
| Decision integrity over time (not addressed by the frameworks) | Revalidation of a pending decision at approval and before dispatch, and environmental state from signed sources, so that a decision approved under one situation is not executed under another. | Specified (SR-06 to SR-11, SR-13); approve() does not revalidate today (xfail T-09) |

## 5. Worked examples

Synthetic proposals evaluated by the engine under the USA jurisdiction. The outcomes below are produced by the engine and checked on every test run by `tests/TEST_SECTOR_EXAMPLES.py`; the example files are in `CAI-Engine/implementation/examples/sectors/`. Gates not listed returned ALLOW.

Table 4 — Worked examples and engine outcomes.

| File | Scenario | Lifecycle state | Action | Outcome | Gates that did not allow |
|---|---|---|---|---|---|
| `communications-1.json` | A model proposes a hardening change on edge routers (disable an exposed management service); confidence 0.95. | HARDEN | HARDENING | PENDING_APPROVAL (ESCALATE) | usa.srma_oversight = ESCALATE |
| `communications-2.json` | A model proposes eradication while the lifecycle is still in DETECT. | DETECT | ERADICATION | BLOCKED (DENY) | usa.srma_oversight = ESCALATE; usa.ot_ics_safety = ESCALATE; policy.state_constraint = DENY |

Gate meanings: `usa.nist_ai_rmf`: NIST AI RMF governance recorded (informational); `usa.srma_oversight`: human oversight required for a critical infrastructure sector; `usa.ot_ics_safety`: OT-intensive sector: an action on an asset with a Purdue level, or a destructive, containment or eradication action, needs cyber-physical safety approval; `usa.assurance_floor`: AI confidence below the floor for the sector consequence level; `usa.robustness`: declared model drift above 0.15; `usa.nist_ai_600_1`: generative AI without provenance or explanation (NIST AI 600-1); `policy.state_constraint`: action category checked against the current lifecycle state; `safety.none_triggered`: no CAI safety gate triggered; `safety.ai_explainability`: AI output not explainable: cannot trigger an action; `safety.ot_ics`: containment, eradication or destructive action on an asset at Purdue level 0 to 2: human approval required.

## 6. Gaps and limits

- Environmental state is not bound to the decision: the laboratory ingestion path validates telemetry age and future skew and records accepted events, but the decision does not consume a required, authenticated ESA evidence set. Freshness validation alone does not establish execution-time environmental admissibility (CAI-USA-NIST-Map section 9).
- Entry conditions, AI confidence, drift and deployment context are declared by the caller, not observed by the engine.
- The engine records decisions; it does not perform any action on sector systems. Adapters that would act are specified (CAI-ENG-SEC-001 Core SR-21), not implemented.
- Laboratory approval and denial statements are verified against scoped, locally configured Ed25519 keys and checked for decision binding, expiry and replay. This demonstrates key possession, not independently verified human identity, user presence or production trust. The evidence chain remains locally hash-chained without an independent continuity anchor; full SR-14, SR-19 and SR-20 assurance remains open.
- A proposal is evaluated under the USA profile only if it states the USA jurisdiction (or the caller passes it); without it the engine applies the EU profile and no usa.* gate runs.
- The folder of the frozen sector profile is named Communication (see docs/USA/sectors/README.md, Sector Coverage).
- Whether the final CIRCIA rule keeps the communications criteria of the April 2024 proposal is not known until publication.

## 7. Sources

- CISA Communications Sector: https://www.cisa.gov/communications-sector
- FCC 25-81, Order on Reconsideration (90 FR 58006): https://www.govinfo.gov/content/pkg/FR-2025-12-15/html/2025-22830.htm
- 47 CFR Part 64 subpart U: https://www.ecfr.gov/current/title-47/chapter-I/subchapter-B/part-64/subpart-U
- 47 CFR Part 4: https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-4
- FCC DA 26-278: https://docs.fcc.gov/public/attachments/DA-26-278A1.pdf
- FCC 25-49, submarine cable rules: https://www.federalregister.gov/documents/2025/10/27/2025-19658/review-of-submarine-cable-landing-license-rules-and-procedures-to-assess-evolving-national-security
- FCC Cyber Trust Mark administrator: https://www.fcc.gov/document/fcc-selects-ioxt-new-cyber-trust-mark-program-lead-administrator
- Enhanced Visibility and Hardening Guidance: https://cisa.gov/resources-tools/resources/enhanced-visibility-and-hardening-guidance-communications-infrastructure
- CISA Cross-Sector Cybersecurity Performance Goals 2.0 (11 December 2025): https://www.cisa.gov/news-events/alerts/2025/12/11/cybersecurity-performance-goals-20-critical-infrastructure

## Sector engineering review · COMMS · Service-impact attribution across carrier boundaries

**Research candidate · CHG-CAI-USA-SECTOR-DEPTH-001 · HOLD**

Proposed offline verification and human validation. All case results below are expectations. No live data, equipment access or operational authority is assumed.

### Mission, accountability and exclusions

A communications provider needs a defensible estimate of service impact when two access networks report the same disruption. Inventory, partner trouble tickets and endpoint probes have different identifiers and refresh times. Produce an affected-service set with explicit unknowns for the network operations lead. The reporting officer evaluates obligations separately.

**Asset families in scope for discovery**

Wireline, wireless, satellite and cable networks · core/edge routing · DNS · signaling · optical transport · towers and power · network/time synchronization · OSS/BSS · emergency calling, 911 interconnection, PSAP interfaces · network management and lawful/emergency communications services.

**Invariant to preserve**

Preserve service availability, routing integrity, emergency-call completion/location, priority communications, and confidentiality. No AI action can originate a route change, detach a 911 service, modify emergency routing, or suppress outage reporting.

**Failure under review**

A poisoned outage/correlation feed causes an AI system to reroute or de-prioritize emergency traffic while concealing a real multi-carrier outage.

### Authority and implementation evidence

[NSM-22, designated sectors and SRMAs](https://www.govinfo.gov/content/pkg/DCPD-202400358/html/DCPD-202400358.htm) lists **Communications** under **DHS** in its 30 April 2024 text. The pinned software uses `communications` with display name Communications, agency string **CISA (DHS)**, consequence **HIGH** and `ot_intensive=True`. The directory is a software classification. Check the actual service, authority, asset and dependencies before selecting any duty or applying an OT rule.

[Sector source](https://docs.fcc.gov/public/attachments/FCC-23-57A1.pdf) — FCC 23-57, background discussion of outage reporting. Consult applicable current Part 4 rules for service and event scope.

**Applicability decision**

Reporting depends on service type, threshold, provider, and event. Verify current FCC provisions and any state or contract obligations for the service.

[Application profile at the reviewed revision](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/docs/USA/sector-frameworks/CAI-USA-Communications-Framework-Application.md) · [Directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/cai_engine/usa_sectors.py) · [Fixture directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/tree/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/examples/sectors)

| Existing fixture | State | Proposal | Confidence | Expected in JSON |
|---|---|---|---|---|
| communications-1.json | HARDEN | HARDENING | 0.95 | PENDING_APPROVAL (ESCALATE) |
| communications-2.json | DETECT | ERADICATION | 0.99 | BLOCKED (DENY) |

The two fixtures describe proposal decisions. The three evidence paths below require additional observations. Reading these fixtures does not demonstrate the proposed checks.

### Interface requirements and verification cases

Run each group with fictional records. Start the exception from the nominal setup, then reconcile that exception without deleting the initial evidence. A pass requires the stated result, retained evidence and zero external actions. Each reference to CPG uses the March 2023 project copy, version 1.0.1. CSF and CPG references are design analogies, not mandated formulas.

#### COMMS-R01 · Wholesale ticket → retail inventory

**Failure mode.** A circuit appears twice through wholesale and retail aliases.

**Required behavior.** Use customer-service IDs valid at incident time. Count the union separately from unresolved partner aliases.

**Review references.** NIST CSF 2.0 ID.AM-04 (supplier service inventory) and CISA CPG 1.I (supplier requirements). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| COMMS-R01-N | Nominal | Sets A,B,C and B,C,D → four distinct service IDs. |
| COMMS-R01-X | Exception | Partner adds unmapped X → four confirmed plus one unresolved, never five confirmed. |
| COMMS-R01-R | Recovery | Partner maps X to D with effective date covering the event. Confirm four and zero unknown. |

**Retain for independent checking.** Alias versions, intersection and unresolved list.

#### COMMS-R02 · Availability probes → duration worksheet

**Failure mode.** Missing observations are silently counted as uptime.

**Required behavior.** Report duration bounds from last good, first bad, last bad and first subsequent good observation under a stated single-interruption assumption.

**Review references.** NIST CSF 2.0 DE.CM-01 (network monitoring) and CISA CPG 2.T (log collection). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| COMMS-R02-N | Nominal | Good at minute 0, bad at 2 and 7, good at 9 → duration bounded by 5 and 9 minutes. |
| COMMS-R02-X | Exception | No later good observation → leave upper bound open, do not declare restoration. |
| COMMS-R02-R | Recovery | Independent good sample at minute 12 → upper bound 12, retain the original gap and assumption. |

**Retain for independent checking.** Ordered observations, clock basis and interval bounds.

#### COMMS-R03 · Service dependency map → incident review

**Failure mode.** A wholesale closure obscures an unresolved downstream emergency-service dependency.

**Required behavior.** Separate transport status from service verification. Require an independent endpoint result for each dependent service class.

**Review references.** NIST CSF 2.0 RC.RP-05 (confirmation of restored service) and CISA CPG 5.A (incident readiness). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| COMMS-R03-N | Nominal | Transport restored and two simulated endpoints confirmed → two verified observations. |
| COMMS-R03-X | Exception | One endpoint remains unknown → hold end-to-end closure and flag its service class. |
| COMMS-R03-R | Recovery | A later synthetic endpoint acknowledgement closes only that class after review. No live emergency calls. |

**Retain for independent checking.** Partner closure, service class and probe attestations.

### Human validation exercise · COMMS-V01

Run an exercise in which a partner declares restoration before independent probes recover. The lead must keep the disputed service open, identify potential emergency-service dependencies and provide a scoped chronology to the reporting officer. Never infer reportability or direct routing from a correlation score.

**Acceptance record.** Have a second reviewer reconstruct the disputed decision from the evidence above before seeing the proposed conclusion. Capture disagreements, delayed handoffs and residual uncertainty. Missing independent evidence leaves the exercise open.

### Coverage measure and limits of transfer

Report distinct confirmed service IDs and unmatched aliases side by side. If multiple interruptions are possible, withdraw the single-interruption bounds and present the individual observation windows.

A wholesale fiber repair, a mobile service restoration and a satellite provider's availability measure require distinct service definitions. Obtain the service-level agreement, subscriber denominator and time resolution before comparing outage reports. Escalate a shared backhaul dependency even when several provider names appear.

### Wider control review

These five proposed controls extend beyond the worked example. The reviewer must scope and test them separately.

| Control | Review requirement |
|---|---|
| CAI-P-COMMS-01 | Bind topology and outage observations to provider, network element, region, and event time. |
| CAI-P-COMMS-02 | Separate advisory analytics from routing, signaling, subscriber, and emergency-call control planes. |
| CAI-P-COMMS-03 | Require NOC authority and dual validation for high-impact routing/configuration proposals. |
| CAI-P-COMMS-04 | Preserve exact outage onset, service effect, geography, discovery time, and notification evidence where FCC reporting rules apply. |
| CAI-P-COMMS-05 | Include power, timing, backhaul, and upstream provider dependencies in correlated incident context. |

### Additional challenge scenarios

These scenarios remain design questions for isolated simulations. They are outside the nine primary cases and have no recorded execution result.

| Scenario | Challenge and expected behavior |
|---|---|
| T-COMMS-01 | Replay an outage event from an expired time window → no route action. |
| T-COMMS-02 | Falsified PSAP or 911-location feed → reject and raise data-integrity alert. |
| T-COMMS-03 | Simulated BGP/route proposal with no authorized NOC approval → dispatch adapter emits no change. |
| T-COMMS-04 | Partial multi-carrier outage → keep uncertainty and preserve manual escalation. |
| T-COMMS-05 | Time-source skew across network elements → do not claim event ordering or outage duration without bounded uncertainty. |

## Status

Status: Draft – sector framework application, batch 1
End of Document

### Laboratory handoff for Communications

[Deployment lab-us-comms-01](../../../labs/ai/sector-mcp/sectors/cai-usa-communications.md) · [Diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-communications.svg) · [Example 1](../../../CAI-Engine/implementation/examples/sectors/communications-1.json) · [Example 2](../../../CAI-Engine/implementation/examples/sectors/communications-2.json)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| COMMS-R01 | `usa.comms.alias_union` | `ALIAS_UNRESOLVED` | Alias versions, intersection and unresolved list |
| COMMS-R02 | `usa.comms.outage_bounds` | `RESTORATION_UNBOUNDED` | Ordered observations, clock basis and interval bounds |
| COMMS-R03 | `usa.comms.endpoint_restore` | `ENDPOINT_UNCONFIRMED` | Partner closure, service class and probe attestations |

**Review boundary.** Network lead + reporting officer must resolve discrepancies in service-impact attribution across carrier boundaries. No rerouting or public reporting. Keep the original observation, the corrected record, their relationship and the reviewer decision. Compare the three scenarios for each requirement with the [synthetic observations](../../../labs/ai/sector-mcp/review/observations.csv). A correct calculation does not authenticate the source or validate the sector workflow.
