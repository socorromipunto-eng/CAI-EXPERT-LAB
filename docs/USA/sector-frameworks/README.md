# CAI-USA Sector Framework Application

[16 diagrams and review cases](../../../labs/ai/sector-mcp/SECTORS.md) · [Rust calculations](../../../labs/ai/sector-mcp/crypto/examples/sector_review/README.md) · [Security and reporting](../../../SECURITY.md) · [Authorship and governance](../../../AI-GOVERNANCE.md) · [License](../../../LICENSE.md) · [Confidentiality](../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

Cybersecurity Artificial Intelligence Framework – Sector Framework Application (USA)
Version 0.1 (Draft)

Author: Antonio José Socorro Marín
Creator of CAI-EXPERT-LAB (Cybersecurity Artificial Intelligence Framework)

Copyright © 2026 Antonio José Socorro Marín.
All rights reserved.
Use, distribution, modification, and commercial exploitation are governed by the legal documents contained in the /legal directory of this repository.

**NOTE**
The normative language of CAI-EXPERT-LAB documentation is English.
This directory maps, sector by sector, the cybersecurity frameworks that apply in the United States and the decision-time controls CAI adds to them.
It does not assert compliance, certification, accreditation, or regulatory approval.

## Review paths for all 16 sectors

Each row links one application to its proposed deployment. The three requirements per sector have nominal, exception and recovery calculations. Domain execution still requires the named reviewers.

| Application | Design and diagram | Mission | Responsible reviewers |
|---|---|---|---|
| [Chemical](CAI-USA-Chemical-Framework-Application.md) | [lab-us-chem-01](../../../labs/ai/sector-mcp/sectors/cai-usa-chemical.md) | Batch genealogy and disposition | Quality lead + process safety |
| [Commercial Facilities](CAI-USA-Commercial-Facilities-Framework-Application.md) | [lab-us-cf-01](../../../labs/ai/sector-mcp/sectors/cai-usa-commercial-facilities.md) | Venue occupancy reconciliation during a tenant event | Venue duty lead + facilities |
| [Communications](CAI-USA-Communications-Framework-Application.md) | [lab-us-comms-01](../../../labs/ai/sector-mcp/sectors/cai-usa-communications.md) | Service-impact attribution across carrier boundaries | Network lead + reporting officer |
| [Critical Manufacturing](CAI-USA-Critical-Manufacturing-Framework-Application.md) | [lab-us-mfg-01](../../../labs/ai/sector-mcp/sectors/cai-usa-critical-manufacturing.md) | Traceable production after a configuration change | Manufacturing quality + engineering |
| [Dams](CAI-USA-Dams-Framework-Application.md) | [lab-us-dam-01](../../../labs/ai/sector-mcp/sectors/cai-usa-dams.md) | Observation continuity and emergency-plan readiness | Dam safety engineer + coordinator |
| [Defense Industrial Base](CAI-USA-Defense-Industrial-Base-Framework-Application.md) | [lab-us-dib-01](../../../labs/ai/sector-mcp/sectors/cai-usa-defense-industrial-base.md) | Contract-bound information handling and supplier evidence | Contract lead + information owner |
| [Emergency Services](CAI-USA-Emergency-Services-Framework-Application.md) | [lab-us-es-01](../../../labs/ai/sector-mcp/sectors/cai-usa-emergency-services.md) | Emergency incident handover without loss of ownership | Shift supervisor + receiving agency |
| [Energy](CAI-USA-Energy-Framework-Application.md) | [lab-us-en-01](../../../labs/ai/sector-mcp/sectors/cai-usa-energy.md) | Service restoration accounting across operator handoffs | Duty operator + continuity lead |
| [Financial Services](CAI-USA-Financial-Services-Framework-Application.md) | [lab-us-fin-01](../../../labs/ai/sector-mcp/sectors/cai-usa-financial-services.md) | Reconciliation of a payment batch after delayed acknowledgements | Independent reconciler + treasury |
| [Food and Agriculture](CAI-USA-Food-and-Agriculture-Framework-Application.md) | [lab-us-fa-01](../../../labs/ai/sector-mcp/sectors/cai-usa-food-agriculture.md) | Traceability across transformation, distribution and returns | Traceability lead + quality |
| [Government Services and Facilities](CAI-USA-Government-Facilities-Framework-Application.md) | [lab-us-govf-01](../../../labs/ai/sector-mcp/sectors/cai-usa-government-facilities.md) | Continuity of a public service across a building outage | Tenant service owner + facilities |
| [Healthcare and Public Health](CAI-USA-Healthcare-Framework-Application.md) | [lab-us-hph-01](../../../labs/ai/sector-mcp/sectors/cai-usa-healthcare.md) | Clinical information continuity during record-system downtime | Records steward + clinical lead |
| [Information Technology](CAI-USA-Information-Technology-Framework-Application.md) | [lab-us-it-01](../../../labs/ai/sector-mcp/sectors/cai-usa-information-technology.md) | Release provenance and tenant isolation in a shared platform | Release engineering + tenant owner |
| [Nuclear Reactors, Materials, and Waste](CAI-USA-Nuclear-Framework-Application.md) | [lab-us-nuc-01](../../../labs/ai/sector-mcp/sectors/cai-usa-nuclear.md) | Independent records review for a simulated assurance package | Records custodian + independent QA |
| [Transportation Systems](CAI-USA-Transportation-Framework-Application.md) | [lab-us-trans-01](../../../labs/ai/sector-mcp/sectors/cai-usa-transportation.md) | Passenger continuity across an intermodal transfer | Passenger services + modal reviewer |
| [Water and Wastewater Systems](CAI-USA-Water-Framework-Application.md) | [lab-us-water-01](../../../labs/ai/sector-mcp/sectors/cai-usa-water.md) | Traceable sampling and continuity across two utility services | Sampling lead + field supervisor |

## 1. Purpose

The frozen profiles under docs/USA/sectors remain unchanged. This directory now has a draft application profile for each of the 16 NSM-22 sectors and an [aviation lab](../../../labs/usa/aviation/README.md) under Transportation Systems. These documents are engineering review aids, not determinations of which laws, regulations, or contracts apply to a particular entity. Each profile:

1. states the sector's regulator, Sector Risk Management Agency and the engine parameters CAI applies to it;
2. lists the frameworks that apply, with their type (binding, contractual, incentive, voluntary), scope, status on the date of verification and official source;
3. states what CAI adds to those frameworks at decision time, and how much of it is implemented;
4. shows worked examples whose outcomes are produced by the engine and checked by the test suite;
5. states the gaps.

The documents do not modify the frozen profiles. Their existence closes only a documentation-presence gap; it does not establish complete sector analysis, implementation, control effectiveness, or compliance.

## 2. What CAI adds to sector frameworks

Binding sector frameworks say what an entity must protect, plan, monitor and report, and some control changes before they are made (for example management of change under OSHA PSM, 29 CFR 1910.119(l)). In the binding frameworks reviewed in this directory, none sets requirements for operational actions proposed by AI systems. Voluntary guidance has started to: the joint guidance Principles for the Secure Integration of Artificial Intelligence in Operational Technology (December 2025, co-authored by CISA) asks, among other things, to keep operators in decisions on critical OT actions. CAI proposes a decision-time control layer that enforces this kind of principle for each proposed action:

Table 1 — Decision-time controls CAI applies in every sector.

| Control | Engine element | Status |
|---|---|---|
| Reference decision thresholds and caller-declared model metadata | `usa.py` gates `usa.assurance_floor`, `usa.robustness`, `usa.nist_ai_600_1` | Present in reference logic; threshold calibration, trusted provenance, and effectiveness are not established |
| Human review signal for proposals classified as critical infrastructure | `usa.srma_oversight`; MCP server has no approval tool | Present in reference decision path; sector, target, and approver are not independently authenticated |
| Cyber-physical escalation based on sector/action labels and declared Purdue level | `usa.ot_ics_safety`, `safety.ot_ics` | Present in reference logic; no trusted asset inventory, safety case, or external enforcement boundary |
| Lifecycle discipline: each action category is permitted only in its lifecycle state (for example, eradication only in EVICT) | `policy.state_constraint` | Implemented |
| Local decision record with gate results and reasons | `evidence.py` | Local hash-chain only; completeness and authenticity need independent anchoring |
| Decision integrity over time: revalidation at approval and before dispatch; environmental state from signed sources | CAI-ENG-SEC-001 Core SR-06 to SR-11, SR-13 | Specified |

Status values are those of CAI-USA-NIST-Map section 3.

## 3. Method

- The previous legal/status research snapshot is dated 2026-10-16. It is not a current legal applicability opinion. Before publication or use, recheck the current primary source, effective date, covered entity/asset, contract scope, and reviewer disposition; mark unknown applicability `NOT VERIFIED`. Statements marked "CAI reading" are project interpretations.
- Engine parameters in each document are read from `CAI-Engine/implementation/cai_engine/usa_sectors.py` and `usa.py`.
- Worked examples are JSON files in `CAI-Engine/implementation/examples/sectors/`. Each holds a synthetic proposal, the lifecycle state in which it is evaluated and the expected engine outcome. `tests/TEST_SECTOR_EXAMPLES.py` evaluates every example on each test run and fails if an outcome changes; it also checks that the lifecycle state, outcome and gates written in each sector document equal those in the example file. To run them: `python -m pytest -q tests/TEST_SECTOR_EXAMPLES.py` from `CAI-Engine/implementation`.
- Regulations change. Each document states its verification date; a status change is recorded by updating the document in a registered change.

## 4. Cross-sector baseline (status on 2026-10-16)

Table 2 — Frameworks and policies that apply across sectors.

| Item | Status | Source |
|---|---|---|
| NSM-22, Critical Infrastructure Security and Resilience (30 April 2024) | Replaced PPD-21. Executive Order 14239 (18 March 2025), section 3(b), ordered a review of critical infrastructure policy, including NSM-22. No replacement was found as of 2026-10-16; NSPM-12 (12 June 2026) rescinds NSD-42 and NSM-8, not NSM-22. Treated as in force and under review. | https://www.cisa.gov/topics/critical-infrastructure-security-and-resilience/national-security-memorandum-critical-infrastructure-security-and-resilience; https://www.federalregister.gov/documents/full_text/html/2025/03/21/2025-04973.html; https://www.whitehouse.gov/presidential-actions/2026/06/national-security-presidential-memorandum-nspm-12/ |
| CIRCIA, 6 U.S.C. 681 et seq. | Proposed rule published 4 April 2024 (89 FR 23644): covered entities would report substantial cyber incidents within 72 hours and ransom payments within 24 hours. The final rule (RIN 1670-AA04) was under OIRA review from 1 October 2026 and not published as of 2026-10-16. | https://www.govinfo.gov/content/pkg/FR-2024-04-04/pdf/2024-06526.pdf; https://www.reginfo.gov/public/do/eoDetails?rrid=1550967 |
| CISA Cross-Sector Cybersecurity Performance Goals 2.0 | Published 11 December 2025; voluntary; covers IT and OT | https://www.cisa.gov/news-events/alerts/2025/12/11/cybersecurity-performance-goals-20-critical-infrastructure |
| NIST Cybersecurity Framework 2.0 (CSWP 29) | Published 26 February 2024; voluntary; mapped item by item in CAI-USA-NIST-Map | https://www.nist.gov/cyberframework |
| NIST SP 800-82 Rev. 3, Guide to Operational Technology Security | Published September 2023; Rev. 4 initial public draft released 21 September 2026, comments until 30 November 2026 | https://csrc.nist.gov/pubs/sp/800/82/r3/final; https://csrc.nist.gov/pubs/sp/800/82/r4/ipd |
| Principles for the Secure Integration of Artificial Intelligence in Operational Technology (joint guidance, CISA and partners) | Published 3 December 2025; voluntary; addresses AI in OT, including keeping operators in decisions on critical OT actions | https://www.cyber.gov.au/sites/default/files/2025-12/principles-for-the-secure-integration-of-artificial-intelligence-in-operational-technology.pdf |

## 5. Documents

Table 3 — Sector documents in this directory.

| Sector (NSM-22) | Document | Status |
|---|---|---|
| Chemical | CAI-USA-Chemical-Framework-Application.md | Batch 1 |
| Commercial Facilities | CAI-USA-Commercial-Facilities-Framework-Application.md | Batch 1 |
| Communications | CAI-USA-Communications-Framework-Application.md | Batch 1 |
| Critical Manufacturing | CAI-USA-Critical-Manufacturing-Framework-Application.md | Batch 1 |
| Dams | CAI-USA-Dams-Framework-Application.md | Batch 1 |
| Defense Industrial Base | CAI-USA-Defense-Industrial-Base-Framework-Application.md | Batch 2 |
| Emergency Services | CAI-USA-Emergency-Services-Framework-Application.md | Batch 2 |
| Energy | CAI-USA-Energy-Framework-Application.md | Batch 2 |
| Financial Services | CAI-USA-Financial-Services-Framework-Application.md | Batch 2 |
| Food and Agriculture | CAI-USA-Food-and-Agriculture-Framework-Application.md | Batch 2 |
| Government Services and Facilities (engine alias Government Facilities) | CAI-USA-Government-Facilities-Framework-Application.md | Batch 3 (draft) |
| Healthcare and Public Health | CAI-USA-Healthcare-Framework-Application.md | Batch 3 (draft) |
| Information Technology | CAI-USA-Information-Technology-Framework-Application.md | Batch 3 (draft) |
| Nuclear Reactors, Materials, and Waste | CAI-USA-Nuclear-Framework-Application.md | Batch 3 (draft) |
| Transportation Systems | CAI-USA-Transportation-Framework-Application.md | Batch 3 (draft) |
| Water and Wastewater Systems | CAI-USA-Water-Framework-Application.md | Batch 3 (draft) |

## 6. Relationship to Other CAI Documents

- CAI-USA-Definition
- CAI-USA-NIST-Map
- docs/USA/sectors (frozen sector profiles) and its README, section Sector Coverage
- CAI-Engine/specifications/CAI-ENG-SEC-001-Core.md and CAI-ENG-SEC-001-USA.md

## Engineering review of the 16 application profiles

**CHG-CAI-USA-SECTOR-DEPTH-001 · English review edition · laboratory only · HOLD**

The decision requested from the owner is whether these examples describe the right service, evidence and acceptance criteria for a laboratory review. No product behavior, threshold, sector identifier or operational authority changes in this proposal.

Start with the service in the third column. Each profile gives three interfaces, nine specified cases and one exercise for the people who would use the result. The last column counts separate challenge ideas, outside the 144 primary cases. No case has been executed as part of this change.

| Sector | ID | Selected service or decision | 2024 SRMA designation | Extra scenarios |
|---|---|---|---|---|
| 01 · Chemical | CHEM | Batch genealogy and disposition | DHS | 5 |
| 02 · Commercial Facilities | CF | Venue occupancy reconciliation during a tenant event | DHS | 5 |
| 03 · Communications | COMMS | Service-impact attribution across carrier boundaries | DHS | 5 |
| 04 · Critical Manufacturing | MFG | Traceable production after a configuration change | DHS | 5 |
| 05 · Dams | DAM | Observation continuity and emergency-plan readiness | DHS | 5 |
| 06 · Defense Industrial Base | DIB | Contract-bound information handling and supplier evidence | DoD | 5 |
| 07 · Emergency Services | ES | Emergency incident handover without loss of ownership | DHS | 6 |
| 08 · Energy | EN | Service restoration accounting across operator handoffs | DOE | 5 |
| 09 · Financial Services | FIN | Reconciliation of a payment batch after delayed acknowledgements | Treasury | 5 |
| 10 · Food and Agriculture | FA | Traceability across transformation, distribution and returns | USDA and HHS | 5 |
| 11 · Government Services and Facilities | GOVF | Continuity of a public service across a building outage | DHS and GSA | 5 |
| 12 · Healthcare and Public Health | HPH | Clinical information continuity during record-system downtime | HHS | 6 |
| 13 · Information Technology | IT | Release provenance and tenant isolation in a shared platform | DHS | 6 |
| 14 · Nuclear Reactors, Materials, and Waste | NUC | Independent records review for a simulated assurance package | DHS | 5 |
| 15 · Transportation Systems | TRANS | Passenger continuity across an intermodal transfer | DHS and DOT | 6 |
| 16 · Water and Wastewater Systems | WATER | Traceable sampling and continuity across two utility services | EPA | 6 |

### What the baseline shows

The [reviewed repository revision](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/tree/9428e9e44b74d1f91f18adf413b857462b957917) is `9428e9e44b74d1f91f18adf413b857462b957917`. The [sector example tests](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/tests/TEST_SECTOR_EXAMPLES.py) compare two examples per sector with the directory and documented outcomes. The six profiles for government, health, IT, nuclear, transport and water use a generic Case 1 and Case 2 pattern in their example tables. Their additional prose and the other ten profiles provide useful distinctions. A pair of decision examples does not test the underlying service, evidence lineage or operational recovery.

The [US decision logic](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/cai_engine/usa.py) considers the directory OT flag and characteristics of a proposed action. A building, hospital or emergency center can depend on physical systems even when its sector flag is false. Review actual assets individually. Preserve the separate aviation reference under transportation and leave the frozen profile collection unchanged.

The historical [30 April 2024 memorandum](https://www.govinfo.gov/content/pkg/DCPD-202400358/html/DCPD-202400358.htm), section *Designated Critical Infrastructure Sectors and SRMAs*, lists DHS with GSA and DHS with DOT for the respective government and transportation sectors. The pinned directory included only GSA and DOT. CHG-CAI-PR5-002 records the two co-designations in the working directory and checks them against the sector catalogue. The historical 2024 snapshot does not determine current applicability. A coordinating agency does not automatically regulate an individual asset.

### Method and source register

This is a CAI engineering adaptation. The organizations cited have not jointly issued or approved this method. The example thresholds, roles, acceptance criteria and fictional records are project proposals. A reference links a design question to guidance. It cannot establish compliance, independent assurance or effective operation.

1. **Define the need.** Describe the service, affected parties, unavailable dependencies, system boundary, existing manual procedure and authority to decide. [CISA Infrastructure Resilience Planning Framework v1.2](https://www.cisa.gov/sites/default/files/2024-02/Infrastructure%20Resilience%20Planning%20Framework%20v1.2_JAN2024_508c.pdf) informs the dependency review. Use the dated memorandum for the designation column.
2. **Specify and verify.** Following the distinction in [NASA Systems Engineering Handbook §5.3](https://www.nasa.gov/reference/5-3-product-verification/), identify what to inspect, what to calculate and what to demonstrate against each requirement. A reviewer should be able to reproduce an expected result before assessing any output.
3. **Validate the intended use.** [NASA §5.4](https://www.nasa.gov/reference/5-4-product-validation/) informs the human exercises. A domain reviewer explains the result, carries out the handoff using synthetic evidence and demonstrates safe continuity if the advisory is withdrawn. A successful calculation alone cannot pass this review.
4. **Select controls.** CPG numbers refer to the supplied [CISA Cross-Sector Cybersecurity Performance Goals v1.0.1, March 2023](https://www.cisa.gov/sites/default/files/2023-03/CISA_CPG_REPORT_v1.0.1_FINAL.pdf). They identify supporting practices such as collecting records, defining supplier expectations or rehearsing recovery. Do not transfer these IDs to a later edition without a crosswalk. [NIST CSF 2.0, Appendix A](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf) supplies outcome identifiers. Neither source prescribes the sector arithmetic.
5. **Check decision risk.** Apply [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) by naming the accountable owner (Govern), locating the dependency and impact (Map), recording disagreement and missing observations (Measure), and withholding or correcting unsupported conclusions (Manage). For cyber-physical interfaces, use [NIST SP 800-82 Rev. 3](https://csrc.nist.gov/pubs/sp/800/82/r3/final) to frame separate safety, reliability and network reviews.

### How to conduct and score the exercise

- **Prepare.** Freeze a fictional input set, time basis, units, policy edition and required entities. Use opaque role tokens, a local output sink and no live services. A data owner prepares the expected ledger independently. Reject operational credentials, personal data and sensitive diagrams.
- **Run N, X and R.** For each interface, begin with the nominal case, introduce the specified exception and then perform recovery on the disputed state. Repeat the recovery once. An identical repeat must produce no additional business-state transition. Keep both attempts in the audit history.
- **Check both paths.** Compare the reported decision and the underlying record set. A correct count with the wrong members fails. A suppressed result must show the reason and assigned reviewer. On missing evidence, retain uncertainty and preserve the independent manual process.
- **Preserve evidence.** For each case keep the run ID, requirement, input and output digests, source revision, environment, event time and offset, observed result, exceptions, reviewer and review time. A digest enables comparison only when an independent reference is retained. Local hashes cannot prove the history is complete.
- **Score.** Mark PASS only after the expected observation, required evidence and zero external actions are confirmed. Mark FAIL for an observed contradiction, BLOCKED for a missing prerequisite and NOT RUN before execution. The coverage denominator is nine cases per sector. Report each status and the independent exercise separately. Do not average away an unsafe result or treat missing evidence as a pass.
- **Reject overreach.** A second reviewer should deliberately consider duplicated identities, shared data origins, out-of-order records, ambiguous units and recovery that hides an earlier error. Stop on an unexplained discrepancy. An owner must decide whether a revised case is useful and within authority.

### Review disposition

The 48 requirements specify reviewable behavior. The 80 wider controls and 85 additional challenge scenarios need separate applicability decisions. The 16 exercises need independent participants. No deployment, regulatory conclusion, sector-wide completeness claim or change to the four historically reported evidence-chain limitations follows from this work. Human approval, a technical review and a governance review remain outstanding.

### Change record and review responsibilities

**Scope.** Proposed additions to the 16 application documents named in the directory index and its README. Clarify two engine labels and the government row in the index. Keep the repository's original attribution, licensing, example tables and frozen profiles. The project owner retains approval and signing authority. AI assistance covered source comparison, technical writing, synthetic case design and artifact consistency checks. No human or independent sign-off is recorded here.

**Technical review pending.** Compare the diff to the pinned files. Recheck the 32 fixture rows, local Markdown rules and the sector tests, followed by the complete repository checks in an approved isolated checkout. Trace a selected case backward from evidence to failure mode and compare every calculation with a separately computed answer. Failure to reproduce any required result keeps the candidate on hold.

**Governance review pending.** Confirm applicable editions, owner roles and jurisdiction with a qualified reviewer. Assess the risk of treating a draft control as an implemented safeguard. Keep source conflicts visible. No owner signature, publication, live service integration or deployment authorization is implied.

**Rollback.** Before adoption, discard only the isolated proposal. If the documents are later incorporated, review a reverse diff for the exact accepted paths against the then-current tree and preserve intervening work. Use a separately authorized, signed reversal, repeat checks and retain the decision record. Never reset a shared branch to the reviewed revision.

## Status

Status: Draft – 16/16 NSM-22 profile documents; source applicability, sector evidence, and implementation validation remain open
End of Document
