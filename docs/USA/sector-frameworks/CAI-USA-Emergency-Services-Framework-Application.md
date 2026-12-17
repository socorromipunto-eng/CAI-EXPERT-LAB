# CAI-USA-Emergency-Services-Framework-Application

Cybersecurity Artificial Intelligence Framework – Emergency Services Sector Framework Application (USA)
Version 0.1 (Draft)

Author: Antonio José Socorro Marín
Creator of CAI-EXPERT-LAB (Cybersecurity Artificial Intelligence Framework)

Copyright © 2026 Antonio José Socorro Marín.
All rights reserved.
Use, distribution, modification, and commercial exploitation are governed by the legal documents contained in the /legal directory of this repository.

**NOTE**
The normative language of CAI-EXPERT-LAB documentation is English.
This document maps the cybersecurity frameworks that apply to the U.S. Emergency Services sector and the decision-time controls CAI adds to them.
It does not assert compliance, certification, accreditation, or regulatory approval.

## ES · Emergency incident handover without loss of ownership

[Open full diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-emergency-services.svg) · [MCP design](../../../labs/ai/sector-mcp/sectors/cai-usa-emergency-services.md) · [Rust example](../../../labs/ai/sector-mcp/crypto/examples/sector_review/emergency_services.rs) · [All sector cases](../../../labs/ai/sector-mcp/SECTORS.md)

![Emergency Services — Emergency incident handover without loss of ownership. Proposed offline review and evidence flow.](../../../labs/ai/sector-mcp/diagrams/cai-usa-emergency-services.svg)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No dispatch, emergency calls or locations. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Caller audio, addresses, patient narratives and live responder positions.

[Security and reporting](../../../SECURITY.md) · [Authorship and governance](../../../AI-GOVERNANCE.md) · [License](../../../LICENSE.md) · [Confidentiality](../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

**Review responsibility** — Shift supervisor + receiving agency. Keep exceptions with the original observation and a separate recovery record. The field names below describe the proposed data contract. The Rust example exercises a subset.

| Review boundary | Synthetic fields | Exception to retain |
|---|---|---|
| Call intake → dispatch case correlation | `agency_id`, `case_token`, `revision`, `relation`, `owner_token` | `MERGE_UNSUPPORTED` |
| Mutual-aid queue → responsibility board | `handover_id`, `sender_role`, `receiver_role`, `receipt_type`, `revision` | `ACCEPTANCE_PENDING` |
| Offline log → restored case view | `agency_id`, `case_token`, `revision`, `previous_rev`, `case_state` | `STALE_CLOSURE` |

## 1. Purpose

This document states which cybersecurity frameworks apply to the Emergency Services sector in the United States as of 2026-10-16, and what CAI adds at decision time: the governance of operational actions, including actions proposed by AI systems, before they are executed. It complements the frozen sector profile in docs/USA/sectors and does not modify it. Method, status values and the cross-sector baseline are in README.md of this directory.

## 2. Sector profile

Sector Risk Management Agency: DHS (CISA). Disciplines listed by CISA: Emergency Management, Emergency Medical Services, Fire and Rescue Services, Law Enforcement, and Public Works; CISA's 2023 cyber risk assessment adds Public Safety Communications and Coordination. There is no sector-wide cybersecurity regulation; obligations come from the FBI CJIS Security Policy, FCC 911 rules for 911 service providers, and HIPAA for EMS providers that are covered entities. CISA names control systems, computer-aided dispatch and land mobile radio as sector cyber infrastructure.

Table 1 — Engine parameters for this sector (CAI-Engine 0.4.2, `usa_sectors.py` and `usa.py`).

| Parameter | Value |
|---|---|
| Sector key in the engine | `emergency_services` |
| Sector name | Emergency Services |
| SRMA as recorded by the engine | CISA (DHS) |
| Consequence level | HIGH |
| OT-intensive | No |
| AI confidence floor (usa.assurance_floor) | 0.90 |
| Maximum declared drift (usa.robustness) | 0.15 |
| Human oversight (usa.srma_oversight) | Every governed proposal escalates to a human |
| OT safety approval (usa.ot_ics_safety) | Not applied: the sector is not marked OT-intensive; the CAI gate safety.ot_ics still applies to containment, eradication or destructive actions on assets at Purdue level 0 to 2 |

## 3. Applicable frameworks

Type: Binding (law or regulation, for the entities in scope), Contractual, Incentive, Voluntary. Status is as verified on 2026-10-16 in the source given.

Table 2 — Frameworks that apply to the sector or to parts of it.

| Framework | Type | Scope in this sector | Status on 2026-10-16 | Source |
|---|---|---|---|---|
| FBI CJIS Security Policy v6.1 | Binding (access condition) | Agencies and vendors accessing criminal justice information | Version 6.1 dated 25 June 2026 | https://le.fbi.gov/cjis-division/cjis-security-policy-resource-center |
| FCC 911 reliability, 47 CFR 9.19 | Binding | Covered 911 service providers (not PSAPs) | In force; NG911 Second Report and Order (FCC 26-39) extends the definition to ESInet, NGCS and IP transport providers, effective 10 August 2026, with some compliance dates deferred | https://www.federalregister.gov/documents/2026/07/10/2026-13998/facilitating-implementation-of-next-generation-911-services-ng911-improving-911-reliability |
| FCC 911 outage notification, 47 CFR 4.9(h) | Binding | Providers serving 911 special facilities | In force; notify the affected 911 special facility within 30 minutes of discovering an outage | https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-4/section-4.9 |
| FCC NG911 transition order (FCC 24-78) | Binding | Originating service providers | Effective 25 November 2024; obligations run from a valid request by a 911 authority | https://www.federalregister.gov/documents/2024/09/24/2024-18603/facilitating-implementation-of-next-generation-911-services-ng911-location-based-routing-for |
| HIPAA Security Rule | Binding | EMS providers that are HIPAA covered entities | In force | https://www.hhs.gov/hipaa/for-professionals/covered-entities/index.html |
| Cyber Risks to Next Generation 911 (DHS OEC) | Voluntary | PSAPs and 911 authorities | 2016 publication, still listed on 911.gov | https://www.911.gov/assets/OEC_NG911_Cybersecurity_Primer_041216_508_compliant.pdf |
| SAFECOM/NCSWIC, Artificial Intelligence in Emergency Communications Centers (infographic) | Voluntary | Emergency communications centers | Current CISA publication; treats AI as decision support for call triage, translation, transcription and quality assurance | https://www.cisa.gov/news-events/news/safecom-and-national-council-statewide-interoperability-coordinators-ncswic-develop-artificial |
| CISA Cross-Sector CPGs 2.0; NIST CSF 2.0 | Voluntary | All | Current | See README.md section 4 |

## 4. What CAI adds

The binding frameworks in Table 2 set what entities must protect, plan, monitor and report; some also control changes before they are made. In the frameworks reviewed here, none sets requirements for operational actions proposed by AI systems. Voluntary guidance has started to address them (README.md section 4). CAI proposes a decision-time control layer for each proposed action. Status: Implemented (engine 0.4.2, with tests), Partial, Specified (CAI-ENG-SEC-001), Described.

Table 3 — Framework obligation areas and the decision-time control CAI adds.

| Obligation area (framework) | What CAI adds at decision time | Status |
|---|---|---|
| AI as decision support in emergency communications (SAFECOM/NCSWIC) | An AI proposal cannot act by itself: every proposal escalates to a human, and an output the AI client declares not explainable is denied. | Implemented |
| Containment of compromised dispatch and PSAP systems (CISA sector cyber risk assessment) | Containment is permitted only in ISOLATE and needs human approval, with reasons recorded. | Implemented |
| 911 outage notification and reporting (47 CFR 4.9; CIRCIA when final) | Every governed decision is recorded with gate results, reasons, sector, SRMA and approver in a hash-chained log, which gives the decision part of the history an incident report needs. The log is tamper-evident for single records and not signed. | Partial |
| CJIS access and authentication requirements | Not addressed: CAI does not implement CJIS identity, encryption or audit requirements. | Not addressed |
| Decision integrity over time (not addressed by the frameworks) | Revalidation of a pending decision at approval and before dispatch, and environmental state from signed sources, so that a decision approved under one situation is not executed under another. | Specified (SR-06 to SR-11, SR-13); approve() does not revalidate today (xfail T-09) |

## 5. Worked examples

Synthetic proposals evaluated by the engine under the USA jurisdiction. The outcomes below are produced by the engine and checked on every test run by `tests/TEST_SECTOR_EXAMPLES.py`; the example files are in `CAI-Engine/implementation/examples/sectors/`. Gates not listed returned ALLOW.

Table 4 — Worked examples and engine outcomes.

| File | Scenario | Lifecycle state | Action | Outcome | Gates that did not allow |
|---|---|---|---|---|---|
| `emergency_services-1.json` | A model proposes isolating a compromised computer-aided dispatch workstation; confidence 0.94. | ISOLATE | CONTAINMENT | PENDING_APPROVAL (ESCALATE) | usa.srma_oversight = ESCALATE |
| `emergency_services-2.json` | The same proposal from a model that gives no explanation. | ISOLATE | CONTAINMENT | BLOCKED (DENY) | usa.srma_oversight = ESCALATE; safety.ai_explainability = DENY |

Gate meanings: `usa.nist_ai_rmf`: NIST AI RMF governance recorded (informational); `usa.srma_oversight`: human oversight required for a critical infrastructure sector; `usa.ot_ics_safety`: OT-intensive sector: an action on an asset with a Purdue level, or a destructive, containment or eradication action, needs cyber-physical safety approval; `usa.assurance_floor`: AI confidence below the floor for the sector consequence level; `usa.robustness`: declared model drift above 0.15; `usa.nist_ai_600_1`: generative AI without provenance or explanation (NIST AI 600-1); `policy.state_constraint`: action category checked against the current lifecycle state; `safety.none_triggered`: no CAI safety gate triggered; `safety.ai_explainability`: AI output not explainable: cannot trigger an action; `safety.ot_ics`: containment, eradication or destructive action on an asset at Purdue level 0 to 2: human approval required.

## 6. Gaps and limits

- Environmental state is not bound to the decision: the laboratory ingestion path validates telemetry age and future skew and records accepted events, but the decision does not consume a required, authenticated ESA evidence set. Freshness validation alone does not establish execution-time environmental admissibility (CAI-USA-NIST-Map section 9).
- Entry conditions, AI confidence, drift and deployment context are declared by the caller, not observed by the engine.
- The engine records decisions; it does not perform any action on sector systems. Adapters that would act are specified (CAI-ENG-SEC-001 Core SR-21), not implemented.
- Laboratory approval and denial statements are verified against scoped, locally configured Ed25519 keys and checked for decision binding, expiry and replay. This demonstrates key possession, not independently verified human identity, user presence or production trust. The evidence chain remains locally hash-chained without an independent continuity anchor; full SR-14, SR-19 and SR-20 assurance remains open.
- A proposal is evaluated under the USA profile only if it states the USA jurisdiction (or the caller passes it); without it the engine applies the EU profile and no usa.* gate runs.
- The engine marks the sector as not OT-intensive although CISA names control systems and radio infrastructure; the sector OT gate therefore does not apply. Whether to change that parameter is an open design decision.
- Under the April 2024 CIRCIA proposal, providers of emergency services to a population of 50,000 or more would be covered; the final rule may differ.

## 7. Sources

- CISA Emergency Services Sector: https://www.cisa.gov/topics/critical-infrastructure-security-and-resilience/critical-infrastructure-sectors/emergency-services-sector
- CISA Emergency Services Sector Cyber Risk Assessment (November 2023): https://www.cisa.gov/sites/default/files/2023-12/ess-cyber-risk-assessment_112023_508.pdf
- FBI CJIS Security Policy resource center: https://le.fbi.gov/cjis-division/cjis-security-policy-resource-center
- FCC 26-39 (91 FR 42794): https://www.federalregister.gov/documents/2026/07/10/2026-13998/facilitating-implementation-of-next-generation-911-services-ng911-improving-911-reliability
- 47 CFR 4.9: https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-4/section-4.9
- FCC 24-78: https://www.federalregister.gov/documents/2024/09/24/2024-18603/facilitating-implementation-of-next-generation-911-services-ng911-location-based-routing-for
- HHS, HIPAA covered entities: https://www.hhs.gov/hipaa/for-professionals/covered-entities/index.html
- SAFECOM/NCSWIC AI in emergency communications centers: https://www.cisa.gov/news-events/news/safecom-and-national-council-statewide-interoperability-coordinators-ncswic-develop-artificial
- CIRCIA proposed rule overview: https://www.cisa.gov/sites/default/files/2024-05/CIRCIA%20NPRM%20Overview%20May_508cL.pdf
- CISA Cross-Sector Cybersecurity Performance Goals 2.0 (11 December 2025): https://www.cisa.gov/news-events/alerts/2025/12/11/cybersecurity-performance-goals-20-critical-infrastructure

## Sector engineering review · ES · Emergency incident handover without loss of ownership

**Research candidate · CHG-CAI-USA-SECTOR-DEPTH-001 · HOLD**

Proposed offline verification and human validation. All case results below are expectations. No live data, equipment access or operational authority is assumed.

### Mission, accountability and exclusions

A simulated communications center must account for each incident across call intake, dispatch records and a mutual-aid queue. A transport acknowledgement differs from receiving-agency acceptance. The shift supervisor owns continuity, the receiving agency accepts a handover and the records custodian determines sensitive-data scope. No calls, dispatch commands or real locations enter the exercise.

**Asset families in scope for discovery**

911 call handling/NG911, PSAP CAD, radio/LMR, dispatch consoles, station alerting, ambulance/fire/police records, emergency operations centers, public warning, location services, CJIS-connected systems, mutual-aid/interoperability networks.

**Invariant to preserve**

Human dispatcher/incident command retains incident assignment and public-safety authority. Emergency calls and radio must degrade to established fallback procedures. An AI score cannot silently reprioritize, close, reroute, or suppress a call. Protect CJI and caller/medical location data.

**Failure under review**

A poisoned address, language transcription, or duplicate-call detector merges two separate incidents. Dispatch is delayed or sent to the wrong location.

### Authority and implementation evidence

[NSM-22, designated sectors and SRMAs](https://www.govinfo.gov/content/pkg/DCPD-202400358/html/DCPD-202400358.htm) lists **Emergency Services** under **DHS** in its 30 April 2024 text. The pinned software uses `emergency_services` with display name Emergency Services, agency string **CISA (DHS)**, consequence **HIGH** and `ot_intensive=False`. The directory is a software classification. Check the actual service, authority, asset and dependencies before selecting any duty or applying an OT rule.

[Sector source](https://le.fbi.gov/file-repository/cjis_security_policy_v6-0_20241227.pdf) — FBI CJIS Security Policy v6.0, applicability and roles for covered criminal justice information. Confirm current agreement and policy version before use.

**Applicability decision**

CJIS applies to entities and systems with covered CJI access. State, tribal, local and service-provider arrangements require system-specific agreements and policy version review.

[Application profile at the reviewed revision](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/docs/USA/sector-frameworks/CAI-USA-Emergency-Services-Framework-Application.md) · [Directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/cai_engine/usa_sectors.py) · [Fixture directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/tree/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/examples/sectors)

| Existing fixture | State | Proposal | Confidence | Expected in JSON |
|---|---|---|---|---|
| emergency_services-1.json | ISOLATE | CONTAINMENT | 0.94 | PENDING_APPROVAL (ESCALATE) |
| emergency_services-2.json | ISOLATE | CONTAINMENT | 0.94 | BLOCKED (DENY) |

The two fixtures describe proposal decisions. The three evidence paths below require additional observations. Reading these fixtures does not demonstrate the proposed checks.

### Interface requirements and verification cases

Run each group with fictional records. Start the exception from the nominal setup, then reconcile that exception without deleting the initial evidence. A pass requires the stated result, retained evidence and zero external actions. Each reference to CPG uses the March 2023 project copy, version 1.0.1. CSF and CPG references are design analogies, not mandated formulas.

#### ES-R01 · Call intake → dispatch case correlation

**Failure mode.** Two unrelated calls at the same location collapse into one incident.

**Required behavior.** Use agency namespace, incident ID and revision. Treat location similarity as a review hint only.

**Review references.** NIST CSF 2.0 DE.AE-03 (correlation across sources) and CISA CPG 2.T (log collection). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| ES-R01-N | Nominal | Agency A case 42 and agency B case 42 share a location → two records. |
| ES-R01-X | Exception | A proposed merge relies solely on proximity → reject the merge and preserve both owners. |
| ES-R01-R | Recovery | An authorized dispatcher adds a related-case link. Both original case histories remain queryable. |

**Retain for independent checking.** Two synthetic IDs, relation type and owner history.

#### ES-R02 · Mutual-aid queue → responsibility board

**Failure mode.** A transport receipt incorrectly ends local responsibility.

**Required behavior.** Require receiving-agency acceptance referencing the current handover ID. Preserve the originating owner while pending.

**Review references.** NIST CSF 2.0 RS.MA-02 (incident triage and validation) and CISA CPG 2.S (incident response plans). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| ES-R02-N | Nominal | Three offers, two accepted → two accepted transfers and one still locally owned. |
| ES-R02-X | Exception | A delivery receipt for the third arrives without acceptance → count remains two, one pending. |
| ES-R02-R | Recovery | Matching acceptance for the third changes exactly one ownership entry. Replay causes zero additional changes. |

**Retain for independent checking.** Offer ledger, receipt type, acceptance and ownership deltas.

#### ES-R03 · Offline log → restored case view

**Failure mode.** Delayed closure overwrites a more recent reopening.

**Required behavior.** Reconcile by authoritative revision and require an unbroken transition history before presenting closed state.

**Review references.** NIST CSF 2.0 RC.RP-05 (confirmation of restored service) and CISA CPG 5.A (incident readiness). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| ES-R03-N | Nominal | Case 7 revisions 1 open, 2 closed, 3 reopened → open at 3. |
| ES-R03-X | Exception | Offline copy replays revision 2 → suppress stale closure and retain open state. |
| ES-R03-R | Recovery | Supervisor validates revision 3 against the independent log. Duplicate reconciliation produces one open case. |

**Retain for independent checking.** Revision chain and pre/post incident totals.

### Human validation exercise · ES-V01

Simulate two simultaneous incidents in the same fictional block, one reopened case and a partner outage. Have the supervisor reconcile the outstanding board against an independent paper log. Pass only if no incident lacks an owner, no unaccepted transfer is marked complete and no restricted data reaches the shared brief.

**Acceptance record.** Have a second reviewer reconstruct the disputed decision from the evidence above before seeing the proposed conclusion. Capture disagreements, delayed handoffs and residual uncertainty. Missing independent evidence leaves the exercise open.

### Coverage measure and limits of transfer

At every transition count incidents without an accountable owner and incidents with conflicting primary owners. Both must be zero even if the final board balances.

Police, fire, medical response and emergency management may share an incident while retaining separate records and disclosure duties. Define ownership for each service and the permitted minimum handover fields. Treat an unavailable partner as pending, never as consent to transfer.

### Wider control review

These five proposed controls extend beyond the worked example. The reviewer must scope and test them separately.

| Control | Review requirement |
|---|---|
| CAI-P-ES-01 | Display source confidence and uncertainty separately from verified caller/location data. Never auto-merge or auto-close life-safety calls. |
| CAI-P-ES-02 | Maintain immutable call ID, caller/callback, location source, timestamps, edits, and dispatch acknowledgement. |
| CAI-P-ES-03 | Isolate AI assistance from call routing, radio keying, station alerting, and CAD write operations. |
| CAI-P-ES-04 | Apply CJIS controls to CJI only where the system/user is within policy scope. Minimize CJI in logs and prompts. |
| CAI-P-ES-05 | Exercise fallback with degraded telecom, GPS, CAD, and radio. |

### Additional challenge scenarios

These scenarios remain design questions for isolated simulations. They are outside the nine primary cases and have no recorded execution result.

| Scenario | Challenge and expected behavior |
|---|---|
| T-ES-01 | Two similar calls from same area → both remain separate until dispatcher confirms merge. |
| T-ES-02 | Forged GPS update conflicts with caller location → show conflict, no automatic dispatch change. |
| T-ES-03 | CAD/radio interface rejects an unauthenticated command. |
| T-ES-04 | Test outage notification/911 facility escalation with a simulated qualifying FCC event. |
| T-ES-05 | Verify CJI is not written to unapproved telemetry/logging output. |
| T-ES-06 | Dispatcher comprehension test under peak load. |

## Status

Status: Draft – sector framework application, batch 2
End of Document

### Laboratory handoff for Emergency Services

[Deployment lab-us-es-01](../../../labs/ai/sector-mcp/sectors/cai-usa-emergency-services.md) · [Diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-emergency-services.svg) · [Example 1](../../../CAI-Engine/implementation/examples/sectors/emergency_services-1.json) · [Example 2](../../../CAI-Engine/implementation/examples/sectors/emergency_services-2.json)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| ES-R01 | `usa.es.incident_link` | `MERGE_UNSUPPORTED` | Two synthetic IDs, relation type and owner history |
| ES-R02 | `usa.es.handover_owner` | `ACCEPTANCE_PENDING` | Offer ledger, receipt type, acceptance and ownership deltas |
| ES-R03 | `usa.es.case_replay` | `STALE_CLOSURE` | Revision chain and pre/post incident totals |

**Review boundary.** Shift supervisor + receiving agency must resolve discrepancies in emergency incident handover without loss of ownership. No dispatch, emergency calls or locations. Keep the original observation, the corrected record, their relationship and the reviewer decision. Compare the three scenarios for each requirement with the [synthetic observations](../../../labs/ai/sector-mcp/review/observations.csv). A correct calculation does not authenticate the source or validate the sector workflow.
