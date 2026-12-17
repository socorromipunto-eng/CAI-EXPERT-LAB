# CAI-USA-Financial-Services-Framework-Application

Cybersecurity Artificial Intelligence Framework – Financial Services Sector Framework Application (USA)
Version 0.1 (Draft)

Author: Antonio José Socorro Marín
Creator of CAI-EXPERT-LAB (Cybersecurity Artificial Intelligence Framework)

Copyright © 2026 Antonio José Socorro Marín.
All rights reserved.
Use, distribution, modification, and commercial exploitation are governed by the legal documents contained in the /legal directory of this repository.

**NOTE**
The normative language of CAI-EXPERT-LAB documentation is English.
This document maps the cybersecurity frameworks that apply to the U.S. Financial Services sector and the decision-time controls CAI adds to them.
It does not assert compliance, certification, accreditation, or regulatory approval.

## FIN · Reconciliation of a payment batch after delayed acknowledgements

[Open full diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-financial-services.svg) · [MCP design](../../../labs/ai/sector-mcp/sectors/cai-usa-financial-services.md) · [Rust example](../../../labs/ai/sector-mcp/crypto/examples/sector_review/financial_services.rs) · [All sector cases](../../../labs/ai/sector-mcp/SECTORS.md)

![Financial Services — Reconciliation of a payment batch after delayed acknowledgements. Proposed offline review and evidence flow.](../../../labs/ai/sector-mcp/diagrams/cai-usa-financial-services.svg)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No payments, settlement or account freezes. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Account numbers, payment messages, beneficiary details and transaction histories.

[Security and reporting](../../../SECURITY.md) · [Authorship and governance](../../../AI-GOVERNANCE.md) · [License](../../../LICENSE.md) · [Confidentiality](../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

**Review responsibility** — Independent reconciler + treasury. Keep exceptions with the original observation and a separate recovery record. The field names below describe the proposed data contract. The Rust example exercises a subset.

| Review boundary | Synthetic fields | Exception to retain |
|---|---|---|
| Payment intake → instruction ledger | `issuer_id`, `idempotency_id`, `minor_units`, `currency`, `payee_token` | `RETRY_CONFLICT` |
| Clearing file → reconciliation worksheet | `value_date`, `currency`, `input_minor`, `posted_minor`, `rejected_minor` | `CURRENCY_BREAK` |
| Settlement status → exception closure | `instruction_id`, `rail_id`, `ack_kind`, `status`, `preparer`, `checker` | `FINALITY_UNPROVEN` |

## 1. Purpose

This document states which cybersecurity frameworks apply to the Financial Services sector in the United States as of 2026-10-16, and what CAI adds at decision time: the governance of operational actions, including actions proposed by AI systems, before they are executed. It complements the frozen sector profile in docs/USA/sectors and does not modify it. Method, status values and the cross-sector baseline are in README.md of this directory.

## 2. Sector profile

Sector Risk Management Agency: the Department of the Treasury, through its Office of Cybersecurity and Critical Infrastructure Protection (OCCIP). Banking, securities and state regulators impose safeguarding and incident-notification rules. In April 2026 the banking agencies replaced their 2011 model risk management guidance with SR 26-2, which states that generative and agentic AI models are outside its scope: controls for them are left to institutions' own risk-management practices. Operational technology plays a smaller role than in other sectors.

Table 1 — Engine parameters for this sector (CAI-Engine 0.4.2, `usa_sectors.py` and `usa.py`).

| Parameter | Value |
|---|---|
| Sector key in the engine | `financial_services` |
| Sector name | Financial Services |
| SRMA as recorded by the engine | Department of the Treasury |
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
| Interagency Guidelines Establishing Information Security Standards (GLBA), 12 CFR Part 30 Appendix B and counterparts | Binding | Banks | In force, including the response program and customer notice (Supplement A) | https://www.ecfr.gov/current/title-12/chapter-I/part-30/appendix-Appendix%20B%20to%20Part%2030 |
| Computer-security incident notification rule, 12 CFR Part 53 and counterparts | Binding | Banking organizations and their service providers | In force; notify the primary federal regulator within 36 hours | https://www.ecfr.gov/current/title-12/chapter-I/part-53 |
| NCUA cyber incident notification, 12 CFR 748.1(c) | Binding | Federally insured credit unions | In force; notify NCUA within 72 hours | https://www.ecfr.gov/current/title-12/chapter-VII/subchapter-A/part-748/section-748.1 |
| SEC Regulation S-P amendments (2024) | Binding | Broker-dealers, investment companies, investment advisers, transfer agents | Compliance from 3 December 2025 (larger entities) and 3 June 2026 (smaller); customer notice within 30 days; service providers notify within 72 hours | https://www.federalregister.gov/documents/2024/06/03/2024-11116/regulation-s-p-privacy-of-consumer-financial-information-and-safeguarding-customer-information |
| SEC cybersecurity disclosure rules (Form 8-K Item 1.05; Regulation S-K Item 106) | Binding | Public companies | In force; material incident disclosed within 4 business days of the materiality determination; under review after 2025-2026 petitions and comments | https://www.sec.gov/resources-small-businesses/small-business-compliance-guides/cybersecurity-risk-management-strategy-governance-incident-disclosure |
| SEC Regulation SCI, 17 CFR 242.1000 to 242.1007 | Binding | SCI entities (exchanges, clearing agencies and others) | In force; the 2023 proposal to expand it was withdrawn on 17 June 2025 | https://www.federalregister.gov/documents/2025/06/17/2025-11110/withdrawal-of-proposed-regulatory-actions |
| NYDFS Cybersecurity Regulation, 23 NYCRR Part 500 | Binding (New York State) | Entities licensed by NYDFS | Second amendment fully phased in on 1 November 2025; incidents reported within 72 hours and extortion payments within 24 hours (section 500.17) | https://www.dfs.ny.gov/industry_guidance/cybersecurity/implementation_timeline_covered_entities |
| FTC Safeguards Rule, 16 CFR Part 314 | Binding | Non-bank financial institutions | In force; FTC notification within 30 days for 500 or more consumers | https://www.govinfo.gov/content/pkg/FR-2023-11-13/html/2023-24412.htm |
| SR 26-2, model risk management guidance (Fed, OCC, FDIC) | Supervisory guidance | Banking organizations, mainly above $30 billion in assets | Issued 17 April 2026; supersedes SR 11-7; generative and agentic AI models are outside its scope | https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm |
| Treasury, Managing AI-Specific Cybersecurity Risks in the Financial Services Sector | Voluntary | Financial institutions | Published 27 March 2024 | https://home.treasury.gov/news/press-releases/jy2212 |
| Financial Services Sector Specific Goals (FS-SSG) ver. 2.0 | Voluntary | Financial institutions | August 2026; led by the FSSCC, with Treasury and CISA | https://home.treasury.gov/system/files/216/financial-services-sector-specific-goals-082426.pdf |
| FFIEC IT Examination Handbook; NIST CSF 2.0 | Voluntary (examiner guidance) | Financial institutions | Current; the FFIEC Cybersecurity Assessment Tool was retired on 31 August 2025 | https://ithandbook.ffiec.gov/it-booklets/information-security |

## 4. What CAI adds

The binding frameworks in Table 2 set what entities must protect, plan, monitor and report; some also control changes before they are made. In the frameworks reviewed here, none sets requirements for operational actions proposed by AI systems. Voluntary guidance has started to address them (README.md section 4). CAI proposes a decision-time control layer for each proposed action. Status: Implemented (engine 0.4.2, with tests), Partial, Specified (CAI-ENG-SEC-001), Described.

Table 3 — Framework obligation areas and the decision-time control CAI adds.

| Obligation area (framework) | What CAI adds at decision time | Status |
|---|---|---|
| Governance of generative and agentic AI actions (outside the scope of SR 26-2) | Each action proposed by an AI system is evaluated before execution: confidence floor 0.90, drift limit 0.15, generative AI without provenance or explanation denied, human approval for every proposal. | Implemented |
| Privileged access changes (Interagency Guidelines, NYDFS access privileges) | An action the caller marks as affecting privileged accounts requires human approval; the engine does not detect privileged impact itself and writes no separate gate record for it. | Partial |
| Incident notification within 36 hours, 72 hours or 4 business days | Every governed decision is recorded with gate results, reasons, sector, SRMA and approver in a hash-chained log, which gives the decision part of the history an incident report needs. The log is tamper-evident for single records and not signed. | Partial |
| Model validation and ongoing monitoring of AI models (SR 26-2 for non-generative models) | Confidence and drift are recorded and gated per decision, but they are declared by the AI client; CAI does not validate models. | Partial |
| Decision integrity over time (not addressed by the frameworks) | Revalidation of a pending decision at approval and before dispatch, and environmental state from signed sources, so that a decision approved under one situation is not executed under another. | Specified (SR-06 to SR-11, SR-13); approve() does not revalidate today (xfail T-09) |

## 5. Worked examples

Synthetic proposals evaluated by the engine under the USA jurisdiction. The outcomes below are produced by the engine and checked on every test run by `tests/TEST_SECTOR_EXAMPLES.py`; the example files are in `CAI-Engine/implementation/examples/sectors/`. Gates not listed returned ALLOW.

Table 4 — Worked examples and engine outcomes.

| File | Scenario | Lifecycle state | Action | Outcome | Gates that did not allow |
|---|---|---|---|---|---|
| `financial_services-1.json` | A model proposes disabling a compromised privileged service account at a bank; confidence 0.95. | ISOLATE | CONTAINMENT | PENDING_APPROVAL (ESCALATE) | usa.srma_oversight = ESCALATE |
| `financial_services-2.json` | The same proposal from a model whose declared drift is 0.25. | ISOLATE | CONTAINMENT | BLOCKED (DENY) | usa.srma_oversight = ESCALATE; usa.robustness = DENY |

Gate meanings: `usa.nist_ai_rmf`: NIST AI RMF governance recorded (informational); `usa.srma_oversight`: human oversight required for a critical infrastructure sector; `usa.ot_ics_safety`: OT-intensive sector: an action on an asset with a Purdue level, or a destructive, containment or eradication action, needs cyber-physical safety approval; `usa.assurance_floor`: AI confidence below the floor for the sector consequence level; `usa.robustness`: declared model drift above 0.15; `usa.nist_ai_600_1`: generative AI without provenance or explanation (NIST AI 600-1); `policy.state_constraint`: action category checked against the current lifecycle state; `safety.none_triggered`: no CAI safety gate triggered; `safety.ai_explainability`: AI output not explainable: cannot trigger an action; `safety.ot_ics`: containment, eradication or destructive action on an asset at Purdue level 0 to 2: human approval required.

## 6. Gaps and limits

- Environmental state is not bound to the decision: the laboratory ingestion path validates telemetry age and future skew and records accepted events, but the decision does not consume a required, authenticated ESA evidence set. Freshness validation alone does not establish execution-time environmental admissibility (CAI-USA-NIST-Map section 9).
- Entry conditions, AI confidence, drift and deployment context are declared by the caller, not observed by the engine.
- The engine records decisions; it does not perform any action on sector systems. Adapters that would act are specified (CAI-ENG-SEC-001 Core SR-21), not implemented.
- Laboratory approval and denial statements are verified against scoped, locally configured Ed25519 keys and checked for decision binding, expiry and replay. This demonstrates key possession, not independently verified human identity, user presence or production trust. The evidence chain remains locally hash-chained without an independent continuity anchor; full SR-14, SR-19 and SR-20 assurance remains open.
- A proposal is evaluated under the USA profile only if it states the USA jurisdiction (or the caller passes it); without it the engine applies the EU profile and no usa.* gate runs.
- The engine marks the sector as not OT-intensive, consistent with official sector descriptions.
- Which financial-services entities the final CIRCIA rule will cover is not known until it is published.

## 7. Sources

- CISA Financial Services Sector: https://www.cisa.gov/topics/critical-infrastructure-security-and-resilience/critical-infrastructure-sectors/financial-services-sector
- 12 CFR Part 30 Appendix B: https://www.ecfr.gov/current/title-12/chapter-I/part-30/appendix-Appendix%20B%20to%20Part%2030
- 12 CFR Part 53: https://www.ecfr.gov/current/title-12/chapter-I/part-53
- 12 CFR 748.1: https://www.ecfr.gov/current/title-12/chapter-VII/subchapter-A/part-748/section-748.1
- SEC Regulation S-P (2024): https://www.federalregister.gov/documents/2024/06/03/2024-11116/regulation-s-p-privacy-of-consumer-financial-information-and-safeguarding-customer-information
- SEC cybersecurity disclosure compliance guide: https://www.sec.gov/resources-small-businesses/small-business-compliance-guides/cybersecurity-risk-management-strategy-governance-incident-disclosure
- SEC withdrawal of proposed rules (17 June 2025): https://www.federalregister.gov/documents/2025/06/17/2025-11110/withdrawal-of-proposed-regulatory-actions
- NYDFS implementation timeline: https://www.dfs.ny.gov/industry_guidance/cybersecurity/implementation_timeline_covered_entities
- SR 26-2: https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm
- Treasury AI cybersecurity report: https://home.treasury.gov/news/press-releases/jy2212
- FS-SSG ver. 2.0: https://home.treasury.gov/system/files/216/financial-services-sector-specific-goals-082426.pdf
- FFIEC IT Handbook: https://ithandbook.ffiec.gov/it-booklets/information-security
- CISA Cross-Sector Cybersecurity Performance Goals 2.0 (11 December 2025): https://www.cisa.gov/news-events/alerts/2025/12/11/cybersecurity-performance-goals-20-critical-infrastructure

## Sector engineering review · FIN · Reconciliation of a payment batch after delayed acknowledgements

**Research candidate · CHG-CAI-USA-SECTOR-DEPTH-001 · HOLD**

Proposed offline verification and human validation. All case results below are expectations. No live data, equipment access or operational authority is assumed.

### Mission, accountability and exclusions

A payments team must account for every instruction between an intake ledger, clearing acknowledgements and the posted ledger. The processor supplies status, treasury owns liquidity decisions and an independent reconciler verifies the exception queue. The report uses fictional tokens and integer minor units. No synthetic status releases funds, freezes an account or determines suspicious activity.

**Asset families in scope for discovery**

Core banking · payment/card/wire/ACH · clearing and settlement · market data and order management · liquidity/collateral · insurance claims · identity/fraud systems · custody · fintech/cloud and shared-service providers.

**Invariant to preserve**

Preserve transaction integrity, customer asset ownership, settlement finality, liquidity, market integrity, privacy, and reversible fraud investigation. No AI advisory path autonomously moves funds, executes trades, freezes accounts, or changes customer credit/eligibility.

**Failure under review**

Replayed payment/fraud events, manipulated market feed, or correlated model error causes a duplicate settlement, erroneous mass lockout, liquidity escalation, or discriminatory fraud response.

### Authority and implementation evidence

[NSM-22, designated sectors and SRMAs](https://www.govinfo.gov/content/pkg/DCPD-202400358/html/DCPD-202400358.htm) lists **Financial Services** under **Treasury** in its 30 April 2024 text. The pinned software uses `financial_services` with display name Financial Services, agency string **Department of the Treasury**, consequence **HIGH** and `ot_intensive=False`. The directory is a software classification. Check the actual service, authority, asset and dependencies before selecting any duty or applying an OT rule.

[Sector source](https://home.treasury.gov/system/files/216/Financial-Services-Sector-Risk-Management-Plan.pdf) — US Treasury financial services sector risk management plan, sector functions and payments. Identify institution type, payment rail and governing agreements separately.

**Applicability decision**

Financial institutions have distinct prudential, market, privacy, consumer, state, and contract regimes. A sector profile does not decide which agency or rule applies.

[Application profile at the reviewed revision](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/docs/USA/sector-frameworks/CAI-USA-Financial-Services-Framework-Application.md) · [Directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/cai_engine/usa_sectors.py) · [Fixture directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/tree/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/examples/sectors)

| Existing fixture | State | Proposal | Confidence | Expected in JSON |
|---|---|---|---|---|
| financial_services-1.json | ISOLATE | CONTAINMENT | 0.95 | PENDING_APPROVAL (ESCALATE) |
| financial_services-2.json | ISOLATE | CONTAINMENT | 0.95 | BLOCKED (DENY) |

The two fixtures describe proposal decisions. The three evidence paths below require additional observations. Reading these fixtures does not demonstrate the proposed checks.

### Interface requirements and verification cases

Run each group with fictional records. Start the exception from the nominal setup, then reconcile that exception without deleting the initial evidence. A pass requires the stated result, retained evidence and zero external actions. Each reference to CPG uses the March 2023 project copy, version 1.0.1. CSF and CPG references are design analogies, not mandated formulas.

#### FIN-R01 · Payment intake → instruction ledger

**Failure mode.** A retry with altered content appears to be a second valid instruction.

**Required behavior.** Bind issuer and idempotency key to amount, currency and destination token. Distinguish identical retry from conflicting reuse.

**Review references.** NIST CSF 2.0 PR.DS-01 (integrity of retained data) and CISA CPG 2.T (log collection). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| FIN-R01-N | Nominal | Two identical messages for K1 at 1250 USD cents → one instruction, total 1250. |
| FIN-R01-X | Exception | Same K1 changes to 1520 → conflict, exclude from a final reconciled total. |
| FIN-R01-R | Recovery | Processor attests the original payload. Retain both variants and resolve K1 to one reviewed item. |

**Retain for independent checking.** Payload fingerprints, key, unique count and review ID.

#### FIN-R02 · Clearing file → reconciliation worksheet

**Failure mode.** Offsetting differences across currencies conceal a break.

**Required behavior.** Balance by currency and value date. Subtract posted and explicitly rejected amounts from accepted input for the exercise.

**Review references.** NIST CSF 2.0 DE.AE-03 (correlation across sources) and CISA CPG 2.U (log protection). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| FIN-R02-N | Nominal | USD 10000 input, 8500 posted, 1500 rejected → zero unexplained cents. |
| FIN-R02-X | Exception | USD +20 and EUR −20 residuals → two open breaks despite arithmetic cancellation. |
| FIN-R02-R | Recovery | Separate correction records bring each currency residual to zero. Independent checker recomputes both. |

**Retain for independent checking.** Currency partitions, signed amounts and correction links.

#### FIN-R03 · Settlement status → exception closure

**Failure mode.** An acknowledgement of receipt is interpreted as final settlement.

**Required behavior.** Require rail-specific final-state evidence, linked instruction and a checker distinct from the preparer.

**Review references.** NIST CSF 2.0 PR.AA-05 (permissions and separation of duties) and CISA CPG 2.T (log collection). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| FIN-R03-N | Nominal | Three receipts and two final confirmations → two confirmed, one pending. |
| FIN-R03-X | Exception | A preparer attempts to close the remaining item using the receipt → leave pending, record role conflict. |
| FIN-R03-R | Recovery | Final response confirms rejection. Checker records two confirmed and one rejected with no resubmission. |

**Retain for independent checking.** State chronology, final code and distinct role tokens.

### Human validation exercise · FIN-V01

Present one duplicate, one late rejection and one entry denominated in a different currency. Ask a second analyst to reconstruct counts and balances without the model's suggested labels. Require a list of unresolved items, evidence of segregation between preparer and checker, and zero payment instructions emitted.

**Acceptance record.** Have a second reviewer reconstruct the disputed decision from the evidence above before seeing the proposed conclusion. Capture disagreements, delayed handoffs and residual uncertainty. Missing independent evidence leaves the exercise open.

### Coverage measure and limits of transfer

Reconcile amount and item count independently for each currency and value date. A zero amount difference with a missing and a duplicated item remains an exception.

Separate authorization, clearing and settlement from the customer-facing display. A card reversal and a securities settlement correction require different finality rules. Capture the governing rule version and the institution that can confirm finality for the selected rail.

### Wider control review

These five proposed controls extend beyond the worked example. The reviewer must scope and test them separately.

| Control | Review requirement |
|---|---|
| CAI-P-FIN-01 | Bind events to unique transaction IDs, ledger sequence, currency/precision, settlement state, and source. Idempotency must be enforced at the ledger/API. |
| CAI-P-FIN-02 | Separate recommendations from payment/trading/account control APIs. |
| CAI-P-FIN-03 | Require role-appropriate dual control for high-impact actions and independent reconciliation. |
| CAI-P-FIN-04 | Document model use, bias/false positive impacts, fallback, and customer remediation path. |
| CAI-P-FIN-05 | Map banking, securities, insurance, state, privacy, and contractual rules by institution/product/role. Use Treasury goals as guidance, not a universal regulator rule. |

### Additional challenge scenarios

These scenarios remain design questions for isolated simulations. They are outside the nine primary cases and have no recorded execution result.

| Scenario | Challenge and expected behavior |
|---|---|
| T-FIN-01 | Duplicate/reordered payment messages → exactly-once ledger result or explicit deduplication. |
| T-FIN-02 | Currency/unit mismatch or non-finite amount → reject before score/action. |
| T-FIN-03 | Adversarial trade/news feed → no trade instruction emitted. |
| T-FIN-04 | False-positive surge → human queue and accessible dispute route, not bulk account closure. |
| T-FIN-05 | Recovery from processor timeout reconciles ledger before retry. |

## Status

Status: Draft – sector framework application, batch 2
End of Document

### Laboratory handoff for Financial Services

[Deployment lab-us-fin-01](../../../labs/ai/sector-mcp/sectors/cai-usa-financial-services.md) · [Diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-financial-services.svg) · [Example 1](../../../CAI-Engine/implementation/examples/sectors/financial_services-1.json) · [Example 2](../../../CAI-Engine/implementation/examples/sectors/financial_services-2.json)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| FIN-R01 | `usa.fin.retry_identity` | `RETRY_CONFLICT` | Payload fingerprints, key, unique count and review ID |
| FIN-R02 | `usa.fin.currency_balance` | `CURRENCY_BREAK` | Currency partitions, signed amounts and correction links |
| FIN-R03 | `usa.fin.finality_review` | `FINALITY_UNPROVEN` | State chronology, final code and distinct role tokens |

**Review boundary.** Independent reconciler + treasury must resolve discrepancies in reconciliation of a payment batch after delayed acknowledgements. No payments, settlement or account freezes. Keep the original observation, the corrected record, their relationship and the reviewer decision. Compare the three scenarios for each requirement with the [synthetic observations](../../../labs/ai/sector-mcp/review/observations.csv). A correct calculation does not authenticate the source or validate the sector workflow.
