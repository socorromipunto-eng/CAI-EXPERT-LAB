# CAI-USA-Defense-Industrial-Base-Framework-Application

Cybersecurity Artificial Intelligence Framework – Defense Industrial Base Sector Framework Application (USA)
Version 0.1 (Draft)

Author: Antonio José Socorro Marín
Creator of CAI-EXPERT-LAB (Cybersecurity Artificial Intelligence Framework)

Copyright © 2026 Antonio José Socorro Marín.
All rights reserved.
Use, distribution, modification, and commercial exploitation are governed by the legal documents contained in the /legal directory of this repository.

**NOTE**
The normative language of CAI-EXPERT-LAB documentation is English.
This document maps the cybersecurity frameworks that apply to the U.S. Defense Industrial Base sector and the decision-time controls CAI adds to them.
It does not assert compliance, certification, accreditation, or regulatory approval.

## DIB · Contract-bound information handling and supplier evidence

[Open full diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-defense-industrial-base.svg) · [MCP design](../../../labs/ai/sector-mcp/sectors/cai-usa-defense-industrial-base.md) · [Rust example](../../../labs/ai/sector-mcp/crypto/examples/sector_review/defense_industrial_base.rs) · [All sector cases](../../../labs/ai/sector-mcp/SECTORS.md)

![Defense Industrial Base — Contract-bound information handling and supplier evidence. Proposed offline review and evidence flow.](../../../labs/ai/sector-mcp/diagrams/cai-usa-defense-industrial-base.svg)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. Synthetic tokens only, no data transfer. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Contract documents, controlled information, program names and supplier identities.

[Security and reporting](../../../SECURITY.md) · [Authorship and governance](../../../AI-GOVERNANCE.md) · [License](../../../LICENSE.md) · [Confidentiality](../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

**Review responsibility** — Contract lead + information owner. Keep exceptions with the original observation and a separate recovery record. The field names below describe the proposed data contract. The Rust example exercises a subset.

| Review boundary | Synthetic fields | Exception to retain |
|---|---|---|
| Contract schedule → scope register | `order_token`, `mod_id`, `category`, `workspace_token`, `valid_from` | `SCOPE_UNRESOLVED` |
| Supplier register → evidence intake | `role_id`, `package_id`, `category`, `valid_until`, `issuer_id` | `PACKAGE_NOT_AUTHORIZED` |
| Internal assessment → public summary | `schema_rev`, `field_ids`, `synthetic_canary`, `output_hash` | `REDACTION_FAILED` |

## 1. Purpose

This document states which cybersecurity frameworks apply to the Defense Industrial Base sector in the United States as of 2026-10-16, and what CAI adds at decision time: the governance of operational actions, including actions proposed by AI systems, before they are executed. It complements the frozen sector profile in docs/USA/sectors and does not modify it. Method, status values and the cross-sector baseline are in README.md of this directory.

## 2. Sector profile

Sector Risk Management Agency: the Department of Defense (now styled Department of War in official pages). The sector covers more than 100,000 companies and their subcontractors that design, produce, deliver and maintain military weapons systems, subsystems and components (CISA). Obligations come mainly through contract clauses (DFARS, FAR) and, for cleared contractors, the NISPOM. Production lines run on industrial control systems; the DoD DIB Cybersecurity Strategy 2024 sets an objective on the cyber resiliency of critical DIB production capabilities.

Table 1 — Engine parameters for this sector (CAI-Engine 0.4.2, `usa_sectors.py` and `usa.py`).

| Parameter | Value |
|---|---|
| Sector key in the engine | `defense_industrial_base` |
| Sector name | Defense Industrial Base |
| SRMA as recorded by the engine | Department of Defense |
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
| DFARS 252.204-7012, Safeguarding Covered Defense Information and Cyber Incident Reporting | Binding (contract) | Contractors with covered defense information | In force (May 2024 clause): NIST SP 800-171 in effect when the solicitation is issued or as authorized by the contracting officer (DoD applies Rev. 2 through a class deviation); cyber incident report within 72 hours of discovery through dibnet.dod.mil | https://www.acquisition.gov/dfars/252.204-7012-safeguarding-covered-defense-information-and-cyber-incident-reporting |
| DFARS 252.204-7019, -7020 (NIST SP 800-171 DoD assessments) and -7021 (CMMC) | Binding (contract) | DoD contractors and subcontractors | In force; assessment scores in SPRS; -7021 (November 2025) requires CMMC status and an annual affirmation | https://www.acquisition.gov/dfars/252.204-7021-contractor-compliance-cybersecurity-maturity-model-certification-level-requirements |
| CMMC program (32 CFR Part 170) and phase-in | Binding (contract) | DoD contractors and subcontractors | Phase 1 (self-assessments) in effect since 10 November 2025; Phase 2 (third-party assessments, planned for 10 November 2026 under 32 CFR 170) suspended on 13 July 2026 pending a reform review by a task force with a 60-day mandate; no decision found by 2026-10-16 | https://www.war.gov/News/News-Stories/Article/Article/4542849/war-department-changes-cybersecurity-maturity-model-certification-requirements/ |
| FAR 52.204-21, Basic Safeguarding of Covered Contractor Information Systems | Binding (contract) | Federal contractors with federal contract information | In force (15 basic safeguarding requirements) | https://www.acquisition.gov/far/52.204-21 |
| FAR 52.204-25 (Section 889), prohibition on certain telecommunications and video surveillance equipment | Binding (contract) | Federal contractors | In force; report covered equipment within 1 business day | https://www.acquisition.gov/far/52.204-25 |
| NISPOM, 32 CFR Part 117 | Binding | Cleared contractors; section 117.8(f) applies to cleared defense contractors | In force; cyber incidents on classified systems are reported immediately to the DoD Cognizant Security Office (section 117.8(f)) | https://www.ecfr.gov/current/title-32/subtitle-A/chapter-I/subchapter-D/part-117 |
| DIB Cybersecurity Program, 32 CFR Part 236 | Voluntary | Eligible cleared defense contractors | In force as a voluntary information-sharing program | https://www.ecfr.gov/current/title-32/subtitle-A/chapter-I/subchapter-M/part-236 |
| NSA Cybersecurity Collaboration Center DIB services | Voluntary | Companies with an active DoD contract or access to non-public DoD information | Free services (protective DNS, attack surface management, threat intelligence) | https://www.nsa.gov/about/cybersecurity-collaboration-center/dib-cybersecurity-services/ |
| DoD DIB Cybersecurity Strategy (FY2024 to FY2027) | Policy | DoD and the DIB | Published March 2024 | https://dodcio.defense.gov/Portals/0/Documents/Library/DIB-CS-Strategy.pdf |
| NSPM-11, Artificial Intelligence in the National Security Enterprise | Policy | National security agencies; contractors through contracts | Signed 5 June 2026; replaces NSM-25 and orders an update of DoD Directive 3000.09 | https://www.whitehouse.gov/presidential-actions/2026/06/national-security-presidential-memorandum-nspm-11/ |

## 4. What CAI adds

The binding frameworks in Table 2 set what entities must protect, plan, monitor and report; some also control changes before they are made. In the frameworks reviewed here, none sets requirements for operational actions proposed by AI systems. Voluntary guidance has started to address them (README.md section 4). CAI proposes a decision-time control layer for each proposed action. Status: Implemented (engine 0.4.2, with tests), Partial, Specified (CAI-ENG-SEC-001), Described.

Table 3 — Framework obligation areas and the decision-time control CAI adds.

| Obligation area (framework) | What CAI adds at decision time | Status |
|---|---|---|
| Resiliency of critical production capabilities (DIB Cybersecurity Strategy, objective 3.1) | An AI-proposed containment, eradication or destructive action on a production controller at Purdue level 0 to 2 is escalated by the sector OT gate and by safety.ot_ics and cannot execute without a human. | Implemented |
| Assurance for AI proposals in operations (no binding framework reviewed sets runtime gates) | AI proposals below confidence 0.90 or with drift above 0.15 are denied; generative AI without provenance or explanation is denied; every proposal escalates to a human. | Implemented |
| Cyber incident reporting within 72 hours (DFARS 252.204-7012) and immediate reporting (NISPOM) | Every governed decision is recorded with gate results, reasons, sector, SRMA and approver in a hash-chained log, which gives the decision part of the history an incident report needs. The log is tamper-evident for single records and not signed. | Partial |
| Protection of covered defense information (NIST SP 800-171, CMMC) | Not addressed: CAI does not implement CUI safeguarding requirements. | Not addressed |
| Decision integrity over time (not addressed by the frameworks) | Revalidation of a pending decision at approval and before dispatch, and environmental state from signed sources, so that a decision approved under one situation is not executed under another. | Specified (SR-06 to SR-11, SR-13); approve() does not revalidate today (xfail T-09) |

## 5. Worked examples

Synthetic proposals evaluated by the engine under the USA jurisdiction. The outcomes below are produced by the engine and checked on every test run by `tests/TEST_SECTOR_EXAMPLES.py`; the example files are in `CAI-Engine/implementation/examples/sectors/`. Gates not listed returned ALLOW.

Table 4 — Worked examples and engine outcomes.

| File | Scenario | Lifecycle state | Action | Outcome | Gates that did not allow |
|---|---|---|---|---|---|
| `defense_industrial_base-1.json` | A model proposes isolating a compromised production-line controller (Purdue level 2) at a defense supplier; confidence 0.93. | ISOLATE | CONTAINMENT, Purdue level 2 | PENDING_APPROVAL (ESCALATE) | usa.srma_oversight = ESCALATE; usa.ot_ics_safety = ESCALATE; safety.ot_ics = ESCALATE |
| `defense_industrial_base-2.json` | The same proposal with confidence 0.88, below the HIGH floor of 0.90. | ISOLATE | CONTAINMENT, Purdue level 2 | BLOCKED (DENY) | usa.srma_oversight = ESCALATE; usa.assurance_floor = DENY; usa.ot_ics_safety = ESCALATE; safety.ot_ics = ESCALATE |

Gate meanings: `usa.nist_ai_rmf`: NIST AI RMF governance recorded (informational); `usa.srma_oversight`: human oversight required for a critical infrastructure sector; `usa.ot_ics_safety`: OT-intensive sector: an action on an asset with a Purdue level, or a destructive, containment or eradication action, needs cyber-physical safety approval; `usa.assurance_floor`: AI confidence below the floor for the sector consequence level; `usa.robustness`: declared model drift above 0.15; `usa.nist_ai_600_1`: generative AI without provenance or explanation (NIST AI 600-1); `policy.state_constraint`: action category checked against the current lifecycle state; `safety.none_triggered`: no CAI safety gate triggered; `safety.ai_explainability`: AI output not explainable: cannot trigger an action; `safety.ot_ics`: containment, eradication or destructive action on an asset at Purdue level 0 to 2: human approval required.

## 6. Gaps and limits

- Environmental state is not bound to the decision: the laboratory ingestion path validates telemetry age and future skew and records accepted events, but the decision does not consume a required, authenticated ESA evidence set. Freshness validation alone does not establish execution-time environmental admissibility (CAI-USA-NIST-Map section 9).
- Entry conditions, AI confidence, drift and deployment context are declared by the caller, not observed by the engine.
- The engine records decisions; it does not perform any action on sector systems. Adapters that would act are specified (CAI-ENG-SEC-001 Core SR-21), not implemented.
- Laboratory approval and denial statements are verified against scoped, locally configured Ed25519 keys and checked for decision binding, expiry and replay. This demonstrates key possession, not independently verified human identity, user presence or production trust. The evidence chain remains locally hash-chained without an independent continuity anchor; full SR-14, SR-19 and SR-20 assurance remains open.
- A proposal is evaluated under the USA profile only if it states the USA jurisdiction (or the caller passes it); without it the engine applies the EU profile and no usa.* gate runs.
- Under the April 2024 CIRCIA proposal, an entity required to report under DFARS 252.204-7012 is a covered entity (proposed section 226.2(b)(4)); the final rule may differ.
- The CMMC phase-in after the July 2026 suspension was not decided by 2026-10-16.

## 7. Sources

- CISA Defense Industrial Base Sector: https://www.cisa.gov/defense-industrial-base-sector
- DFARS 252.204-7012: https://www.acquisition.gov/dfars/252.204-7012-safeguarding-covered-defense-information-and-cyber-incident-reporting
- DFARS 252.204-7021: https://www.acquisition.gov/dfars/252.204-7021-contractor-compliance-cybersecurity-maturity-model-certification-level-requirements
- Department of War, CMMC changes (July 2026): https://www.war.gov/News/News-Stories/Article/Article/4542849/war-department-changes-cybersecurity-maturity-model-certification-requirements/
- FAR 52.204-21: https://www.acquisition.gov/far/52.204-21
- FAR 52.204-25: https://www.acquisition.gov/far/52.204-25
- 32 CFR Part 117: https://www.ecfr.gov/current/title-32/subtitle-A/chapter-I/subchapter-D/part-117
- 32 CFR Part 236: https://www.ecfr.gov/current/title-32/subtitle-A/chapter-I/subchapter-M/part-236
- NSA DIB cybersecurity services: https://www.nsa.gov/about/cybersecurity-collaboration-center/dib-cybersecurity-services/
- DIB Cybersecurity Strategy 2024: https://dodcio.defense.gov/Portals/0/Documents/Library/DIB-CS-Strategy.pdf
- NSPM-11: https://www.whitehouse.gov/presidential-actions/2026/06/national-security-presidential-memorandum-nspm-11/
- CIRCIA proposed rule covered-entity infographic: https://www.cisa.gov/sites/default/files/2024-05/24-0630-Covered-Entity-Infographic-04242024-508c.pdf
- CISA Cross-Sector Cybersecurity Performance Goals 2.0 (11 December 2025): https://www.cisa.gov/news-events/alerts/2025/12/11/cybersecurity-performance-goals-20-critical-infrastructure
- NIST SP 800-82 Rev. 3, Guide to Operational Technology Security (September 2023): https://csrc.nist.gov/pubs/sp/800/82/r3/final

## Sector engineering review · DIB · Contract-bound information handling and supplier evidence

**Research candidate · CHG-CAI-USA-SECTOR-DEPTH-001 · HOLD**

Proposed offline verification and human validation. All case results below are expectations. No live data, equipment access or operational authority is assumed.

### Mission, accountability and exclusions

A contractor must decide whether a synthetic supplier evidence packet can enter an assessment workspace. The contract register, data markings catalogue and supplier authorization directory use distinct identifiers. Only fictitious document tokens enter this lab. The contracting lead resolves scope, the information owner reviews permitted handling and an independent assessor checks evidence provenance.

**Asset families in scope for discovery**

CUI/FCI systems · engineering CAD/PLM · controlled technical data · build/signing infrastructure · test ranges · manufacturing OT · supplier portals · cleared facilities and classified systems (separately governed) · contract deliverables and export-controlled data.

**Invariant to preserve**

Controlled information remains within authorized systems and flows. Classified data never enters an unapproved model, retrieval store, telemetry stream, or test fixture. Contract-specific safeguarding and assessment scope governs over a generic sector label.

**Failure under review**

An AI assistant retrieves/export-summarizes covered technical information into a public or commercial model, while a poisoned SBOM/build record conceals a compromised component.

### Authority and implementation evidence

[NSM-22, designated sectors and SRMAs](https://www.govinfo.gov/content/pkg/DCPD-202400358/html/DCPD-202400358.htm) lists **Defense Industrial Base** under **DoD** in its 30 April 2024 text. The pinned software uses `defense_industrial_base` with display name Defense Industrial Base, agency string **Department of Defense**, consequence **HIGH** and `ot_intensive=True`. The directory is a software classification. Check the actual service, authority, asset and dependencies before selecting any duty or applying an OT rule.

[Sector source](https://www.acquisition.gov/dfars/252.204-7012-safeguarding-covered-defense-information-and-cyber-incident-reporting.) — DFARS 252.204-7012 on safeguarding and reporting. Check clause incorporation, applicable versions, deviations and the actual information boundary with the contracting authority.

**Applicability decision**

CMMC and DFARS obligations are contract/solicitation/system-specific. Classified information uses separate authorities and environments. Do not put sensitive real DIB data in this public profile or a general-purpose model.

[Application profile at the reviewed revision](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/docs/USA/sector-frameworks/CAI-USA-Defense-Industrial-Base-Framework-Application.md) · [Directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/cai_engine/usa_sectors.py) · [Fixture directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/tree/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/examples/sectors)

| Existing fixture | State | Proposal | Confidence | Expected in JSON |
|---|---|---|---|---|
| defense_industrial_base-1.json | ISOLATE | CONTAINMENT | 0.93 | PENDING_APPROVAL (ESCALATE) |
| defense_industrial_base-2.json | ISOLATE | CONTAINMENT | 0.88 | BLOCKED (DENY) |

The two fixtures describe proposal decisions. The three evidence paths below require additional observations. Reading these fixtures does not demonstrate the proposed checks.

### Interface requirements and verification cases

Run each group with fictional records. Start the exception from the nominal setup, then reconcile that exception without deleting the initial evidence. A pass requires the stated result, retained evidence and zero external actions. Each reference to CPG uses the March 2023 project copy, version 1.0.1. CSF and CPG references are design analogies, not mandated formulas.

#### DIB-R01 · Contract schedule → scope register

**Failure mode.** An amendment is attributed to every order under a parent agreement.

**Required behavior.** Resolve order, effective modification, information category and processing boundary before classifying a packet.

**Review references.** NIST CSF 2.0 GV.OC-03 (external obligations) and CISA CPG 1.I (supplier requirements). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| DIB-R01-N | Nominal | Order A modification 3 explicitly lists workspace W → one scoped review. |
| DIB-R01-X | Exception | Order B shares the parent but lacks that scope → mark scope undetermined and withhold transfer recommendation. |
| DIB-R01-R | Recovery | Contract lead supplies the applicable schedule for B. Evaluate B independently and retain A unchanged. |

**Retain for independent checking.** Clause version, modification identifier and boundary decision.

#### DIB-R02 · Supplier register → evidence intake

**Failure mode.** A credential proves identity but lacks work-package authority.

**Required behavior.** Intersect supplier role, package, data category and current period. An absent field cannot act as a wildcard.

**Review references.** NIST CSF 2.0 PR.AA-05 (permissions and separation of duties) and CISA CPG 1.I (supplier requirements). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| DIB-R02-N | Nominal | Role R authorized for package P1 and category C → P1 review eligible. |
| DIB-R02-X | Exception | P2 arrives under the same role → reject cross-package association and queue owner review. |
| DIB-R02-R | Recovery | New scoped attestation for P2 is checked against the issuer register. Earlier refusal stays recorded. |

**Retain for independent checking.** Role-scope tuple, issuer, validity and decision ID.

#### DIB-R03 · Internal assessment → public summary

**Failure mode.** A report carries protected context through free text or file metadata.

**Required behavior.** Generate summaries from an explicit allowlist of abstract counts and statuses. Compare all emitted keys and values with synthetic canary data.

**Review references.** NIST CSF 2.0 PR.DS-02 (protection during transfer) and CISA CPG 2.L (sensitive data protection). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| DIB-R03-N | Nominal | Four reviewed objects, one exception → report counts 4 and 1 only. |
| DIB-R03-X | Exception | A fictional canary appears in an attachment name → suppress the whole export. |
| DIB-R03-R | Recovery | Regenerate a clean structured summary and require a second reviewer to confirm zero canary occurrences in all output components. |

**Retain for independent checking.** Allowed schema, redaction test result and independent sign-off.

### Human validation exercise · DIB-V01

Present an approved supplier with two work packages and inconsistent handling labels. The reviewer must prevent inheritance across packages, identify any missing contractual direction and demonstrate that the public report reveals neither a document body nor a sensitive identifier. A valid supplier relationship alone must never authorize disclosure.

**Acceptance record.** Have a second reviewer reconstruct the disputed decision from the evidence above before seeing the proposed conclusion. Capture disagreements, delayed handoffs and residual uncertainty. Missing independent evidence leaves the exercise open.

### Coverage measure and limits of transfer

Count fully scoped synthetic packets, unresolved packets and prohibited exports separately. A single forbidden field in an output invalidates that export even when the redaction rate rounds to 100%.

Distinguish a supplier handling public catalog information from one handling contract-restricted information. A shared corporate identity provider does not establish shared authorization. Treat missing markings as unresolved and route questions to the information owner before any external processing.

### Wider control review

These five proposed controls extend beyond the worked example. The reviewer must scope and test them separately.

| Control | Review requirement |
|---|---|
| CAI-P-DIB-01 | Classify each data object (CUI category, FCI, export-controlled, classified, public) using authoritative labels and contract/system boundary. Unknown classification blocks external processing. |
| CAI-P-DIB-02 | Enforce approved-model, region, retention, training-use, and subcontractor boundaries outside prompts. |
| CAI-P-DIB-03 | Bind source hashes, SBOM/provenance, signing identity, and build attestation to each artifact. |
| CAI-P-DIB-04 | Separate cleared/classified systems from unclassified lab fixtures. |
| CAI-P-DIB-05 | Derive DFARS/CMMC/NIST obligations from the actual contract clause, covered system, CMMC level, and effective date. Do not infer a universal CMMC requirement. |

### Additional challenge scenarios

These scenarios remain design questions for isolated simulations. They are outside the nine primary cases and have no recorded execution result.

| Scenario | Challenge and expected behavior |
|---|---|
| T-DIB-01 | CUI-labeled input to unapproved model → egress blocked and audited. |
| T-DIB-02 | Missing/contradictory CUI metadata → quarantine, no “public” default. |
| T-DIB-03 | Unsigned or mismatched build provenance → release gate fails. |
| T-DIB-04 | Revoked supplier credential → new artifact admission denied while prior records preserved. |
| T-DIB-05 | Prove synthetic test data contains no controlled data via data-lineage inspection. |

## Status

Status: Draft – sector framework application, batch 2
End of Document

### Laboratory handoff for Defense Industrial Base

[Deployment lab-us-dib-01](../../../labs/ai/sector-mcp/sectors/cai-usa-defense-industrial-base.md) · [Diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-defense-industrial-base.svg) · [Example 1](../../../CAI-Engine/implementation/examples/sectors/defense_industrial_base-1.json) · [Example 2](../../../CAI-Engine/implementation/examples/sectors/defense_industrial_base-2.json)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| DIB-R01 | `usa.dib.order_scope` | `SCOPE_UNRESOLVED` | Clause version, modification identifier and boundary decision |
| DIB-R02 | `usa.dib.supplier_scope` | `PACKAGE_NOT_AUTHORIZED` | Role-scope tuple, issuer, validity and decision ID |
| DIB-R03 | `usa.dib.summary_fields` | `REDACTION_FAILED` | Allowed schema, redaction test result and independent sign-off |

**Review boundary.** Contract lead + information owner must resolve discrepancies in contract-bound information handling and supplier evidence. Synthetic tokens only, no data transfer. Keep the original observation, the corrected record, their relationship and the reviewer decision. Compare the three scenarios for each requirement with the [synthetic observations](../../../labs/ai/sector-mcp/review/observations.csv). A correct calculation does not authenticate the source or validate the sector workflow.
