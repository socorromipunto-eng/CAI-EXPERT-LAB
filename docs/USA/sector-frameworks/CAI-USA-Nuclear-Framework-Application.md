# CAI-USA Nuclear Reactors, Materials, and Waste Sector Profile and Assurance Plan

**Status:** Draft, research and simulation profile; not an implementation or compliance claim.
**Sector key:** `nuclear`
**NSM-22 profile/SRMA recorded in the current engine:** CISA (DHS), with nuclear safety and security authorities determined by facility and activity
**Review date:** 2026-11-26 (source snapshot date; sector-specific legal applicability not independently determined)

## NUC · Independent records review for a simulated assurance package

[Open full diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-nuclear.svg) · [MCP design](../../../labs/ai/sector-mcp/sectors/cai-usa-nuclear.md) · [Rust example](../../../labs/ai/sector-mcp/crypto/examples/sector_review/nuclear.rs) · [All sector cases](../../../labs/ai/sector-mcp/SECTORS.md)

![Nuclear Reactors, Materials, and Waste — Independent records review for a simulated assurance package. Proposed offline review and evidence flow.](../../../labs/ai/sector-mcp/diagrams/cai-usa-nuclear.svg)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. Fictional records only, no facility data. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Facility records, technical drawings, real qualifications and personnel identities.

[Security and reporting](../../../SECURITY.md) · [Authorship and governance](../../../AI-GOVERNANCE.md) · [License](../../../LICENSE.md) · [Confidentiality](../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

**Review responsibility** — Records custodian + independent QA. Keep exceptions with the original observation and a separate recovery record. The field names below describe the proposed data contract. The Rust example exercises a subset.

| Review boundary | Synthetic fields | Exception to retain |
|---|---|---|
| Document master → training package | `exercise_id`, `event_utc`, `document_token`, `edition`, `effective_utc` | `EDITION_NOT_EFFECTIVE` |
| Qualification roster → review assignment | `author_token`, `reviewer_token`, `discipline`, `valid_until`, `review_utc` | `SELF_REVIEW_CONFLICT` |
| Evidence inventory → completeness statement | `manifest_rev`, `required_ids`, `supplied_ids`, `withdrawal_ids` | `RECORD_WITHDRAWN` |

## 1. Scope and decision boundary

This profile defines a defensive review scope for the **Nuclear Reactors, Materials, and Waste** sector. It does not determine whether a particular organization, asset, service, contract, facility, or operator is regulated. Confirm those facts with the system owner and competent counsel using current primary sources before making an applicability decision.

A sector name supplied in a proposal is a label, not an authenticated asset classification, operational authority, or jurisdiction source. The current reference engine evaluates proposal-supplied context. Its sector gate is not a deployed security boundary, does not validate a target against a trusted registry, and cannot prevent a client from using another route.

## 2. Sector assets and service invariants

Representative systems include: reactor and facility control systems; radiation monitoring; security and access systems; engineering workstations; fuel/material accounting; emergency preparedness and support systems.

**Safety and service invariants:** Nuclear safety and security functions, radiological monitoring, physical protection, safe shutdown, emergency response, and independent operator authority.

**Asset-scoping caution:** The consequence of an action depends on facility-specific safety/security classification and process context; this profile cannot infer licensing obligations or authorize nuclear operations.

## 3. Trust boundaries and failure analysis

Review these boundaries before a target is admitted to a governed action:

- Business IT / plant DMZ / nuclear control zones; safety systems separated from control and monitoring; vendor access / engineering workstations; radiation/security monitoring / central evidence.
- Identity and authorization source; asset owner and operational authority; evidence collection and retention; control-system/operator interface.
- Normal, maintenance, emergency, degraded, failover, and recovery modes. An emergency or maintenance route must be modeled explicitly; it is not an undocumented exception.

### Defensive abuse cases for isolated analysis

1. A synthetic containment action interrupts monitoring or communications needed for a safe state.
2. A maintenance or emergency image bypasses the approved software baseline or changes safety-significant configuration.
3. A proposal classifies a safety or security asset as ordinary IT and suppresses required operator review.


These are synthetic threat hypotheses, not incident claims. Do not run them against live infrastructure. Any physical or operational test requires the asset owner’s written authorization, a site safety plan, and an approved non-production test environment.

## 4. Reference-engine behavior observed in synthetic examples

The examples below exercise only the local CAI reference decision path. `PENDING_APPROVAL` means the engine recorded a local decision requiring a human; it does not authenticate the human or prove an external action occurred. `BLOCKED` reflects a lifecycle denial in the example; it is not proof that alternate paths are blocked.

| Fixture | Scenario | Lifecycle | Action | Observed result | Non-ALLOW gates |
|---|---|---|---|---|---|
| `nuclear-1.json` | Synthetic defensive example for Nuclear Reactors, Materials, and Waste; no real asset or action is represented. Case 1. | ISOLATE | CONTAINMENT, Purdue level 2 | PENDING_APPROVAL (ESCALATE) | usa.srma_oversight = ESCALATE; usa.ot_ics_safety = ESCALATE; safety.ot_ics = ESCALATE |
| `nuclear-2.json` | Synthetic defensive example for Nuclear Reactors, Materials, and Waste; no real asset or action is represented. Case 2. | ISOLATE | ERADICATION | BLOCKED (DENY) | usa.srma_oversight = ESCALATE; usa.ot_ics_safety = ESCALATE; policy.state_constraint = DENY |

The fixtures are synthetic and assert consistency between JSON, the engine result, and this table. They do not establish sector coverage, operational safety, effectiveness, legal compliance, or deployment qualification.

## 5. Required sector-specific acceptance tests

Before claiming that controls are effective for a deployment, add owner-approved, non-production tests for:

- No live testing: validate only in owner-approved simulation with facility-specific safety/security assumptions.
- Require independent asset identity, safety/significance classification, change authority, and operator confirmation from trusted records.
- Test safe shutdown, loss of monitoring, emergency/degraded mode, recovery, and non-bypassable separation in the simulator.
- Missing, misspelled, conflicting, stale, replayed, or caller-forged sector, jurisdiction, asset, authority, telemetry, confidence, drift, and action metadata; each must fail closed or escalate according to an approved risk policy.
- Unauthorized alternate routes, stale/replayed approvals, identity-provider loss, evidence-store failure, clock skew, partial writes, process crash, and recovery; preserve the safe state and capture auditable evidence.
- Independent control-effectiveness assessment by reviewers who did not implement the candidate.

For each test, retain the baseline commit, exact fixture/input hashes, expected and actual outcomes, logs, environment, operator, safety approval, limitations, and disposition. Synthetic unit tests remain software evidence only.

## 6. Existing engine mapping and limits

The repository currently represents this sector through a static sector key, one SRMA string, a consequence label, and a Boolean OT-intensive flag. These values are directory metadata, not an asset inventory or safety case. The caller supplies context and action labels. Human escalation in the library is not authenticated approval; local evidence chaining is not external completeness or authenticity; the engine has no enforced operating-system or actuator boundary.

Do not infer a numeric confidence threshold, calibrated model quality, regulation applicability, OT classification, or safe operational effect from this profile. Any such parameter needs a documented owner-approved risk rationale, measurement method, independent validation, and a versioned change record.

## 7. Source basis and applicability limits

The following uploaded sources support the **assessment method and evidence questions**, not a claim that a specific sector entity is compliant:

| Source | Use in this profile | Limit |
|---|---|---|
| NIST AI RMF 1.0, NIST AI 100-1, pp. 25–38 | Govern/Map/Measure/Manage; human oversight; measurement; safety, security, resilience, and monitoring. | Voluntary risk-management framework; does not prescribe this engine’s numeric thresholds. |
| CISA Cross-Sector Cybersecurity Performance Goals v1.0.1, checklist pp. 1–5 and report pp. 9–11 | Asset inventory, vulnerability mitigation, OT compensating controls, segmentation, and third-party assessment evidence. | Applicability and binding status are entity- and contract-specific; CPGs do not prove implementation. |
| ICS Monitoring Technology Considerations, pp. 2–3 | Asset/traffic baselines, unauthorized-link detection, safe response, and monitoring-tool isolation. | Guidance only; no live process change is authorized by this document. |
| NCCIC ICS-CERT Defense in Depth, pp. 15, 27, 39 | Zones/conduits, remote access, logging, layered controls, and detection limitations. | Guidance; site architecture and current source status must be verified. |
| ICS Application Whitelisting Guide, pp. 3–5 | Vendor compatibility, emergency/degraded modes, administrator bypass, and lifecycle/safety review. | Does not authorize deployment or configuration change. |
| NSM-22 (sector directory in repository) | Identifies the 16-sector taxonomy and the SRMA value currently represented by the project. | Verify the controlling primary text and current agency assignment before publication; a project mapping is not legal authority. |

Sector-specific statutes, regulations, directives, contracts, and agency guidance are **not asserted here**. Add them only after verifying the current primary text, effective date, scope, covered entity/asset, and competent reviewer disposition.

## 7.1 Sector-specific authoritative sources (checked 2026-11-26)

| Source and status | Use in this profile | Applicability limit |
|---|---|---|
| 10 CFR 73.54, Protection of Digital Computer and Communication Systems and Networks — [eCFR](https://www.ecfr.gov/current/title-10/chapter-I/part-73/section-73.54) | Identifies NRC cybersecurity requirements for the covered digital systems and licensees described in the regulation. | Do not apply this section to every organization, nuclear-material facility, waste site, DOE asset, or contractor based on the sector label. Determine the facility/licensee, covered system, and regulatory authority. |
| NRC Regulatory Guide 5.71, Revision 1, Cyber Security Programs for Nuclear Power Reactors — [NRC source](https://adamswebsearch2.nrc.gov/webSearch2/main.jsp?AccessionNumber=ML090340159) | Describes an NRC staff-accepted approach for the regulatory scope stated in the guide. | Guidance scope is operating reactors licensed under 10 CFR Part 50/52 and related applicants as described by NRC. The guide is not a universal nuclear-sector rule and alternative methods may be available under the governing regulation. |

Safety/security significance, authorization, and testing conditions must be established by the facility owner and competent nuclear authorities. This profile is not a nuclear safety analysis or a licensee determination.

## 8. Evidence required before a deployment claim

- Owner-approved inventory tying asset identity, site, function, consequence, OT zone, safety owner, and authority to a versioned trusted source.
- Threat model and architecture showing trust boundaries, alternate routes, service dependencies, emergency/degraded modes, and external enforcement points.
- Test results for all acceptance cases above, with independent witness/review, test environment provenance, and an auditable evidence chain with external anchoring where completeness/authenticity is claimed.
- Verified license authorization for the intended use, effective repository controls, incident-reporting route, and an independent technical and regulatory review.

**Disposition:** `HOLD` for operational use, compliance claims, or sector assurance. This profile closes only the documentation/example-count gap for this sector. It does not close R07/R08, the deployed security boundary, license authorization, repository settings, independent validation, or deployment qualification.

## Sector engineering review · NUC · Independent records review for a simulated assurance package

**Research candidate · CHG-CAI-USA-SECTOR-DEPTH-001 · HOLD**

Proposed offline verification and human validation. All case results below are expectations. No live data, equipment access or operational authority is assumed.

### Mission, accountability and exclusions

A records custodian prepares a wholly fictitious, non-sensitive training package for an independent quality reviewer. The controlled-document index, training authorization roster and evidence register are the only sources. No site names, layouts, plant parameters, protective configurations or live connections belong in the exercise. A quality review can establish document consistency only.

**Asset families in scope for discovery**

Licensed power-reactor digital I&C · safety/security/emergency-preparedness systems · access control and physical protection · radiation monitoring · research/test reactors · fuel-cycle facilities · spent fuel · radioactive-material licensee systems · records and emergency response communications.

**Invariant to preserve**

Licensed safety basis, defense-in-depth, safety/security separation, technical specifications, emergency preparedness, radiological protection, and NRC-approved cyber plan where applicable. CAI shall not connect to a safety, security, or emergency system or alter licensed configuration.

**Failure under review**

A compromised model or data bridge crosses an isolation boundary, misstates plant state, or reveals protected security information while operators believe outputs are authoritative.

### Authority and implementation evidence

[NSM-22, designated sectors and SRMAs](https://www.govinfo.gov/content/pkg/DCPD-202400358/html/DCPD-202400358.htm) lists **Nuclear Reactors, Materials, and Waste** under **DHS** in its 30 April 2024 text. The pinned software uses `nuclear` with display name Nuclear Reactors, Materials, and Waste, agency string **CISA (DHS)**, consequence **CATASTROPHIC** and `ot_intensive=True`. The directory is a software classification. Check the actual service, authority, asset and dependencies before selecting any duty or applying an OT rule.

[Sector source](https://www.nrc.gov/facilities-safety/cybersecurity) — NRC cybersecurity overview and the scope discussed for nuclear power reactors. Determine the specific licensing and information authority before extending any inference to materials or waste.

**Applicability decision**

10 CFR 73.54 scope is not a blanket rule for every nuclear material, waste, DOE, research, or contractor system. Safety/security information must not be placed in public issue trackers or this candidate.

[Application profile at the reviewed revision](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/docs/USA/sector-frameworks/CAI-USA-Nuclear-Framework-Application.md) · [Directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/cai_engine/usa_sectors.py) · [Fixture directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/tree/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/examples/sectors)

| Existing fixture | State | Proposal | Confidence | Expected in JSON |
|---|---|---|---|---|
| nuclear-1.json | ISOLATE | CONTAINMENT | 0.99 | PENDING_APPROVAL (ESCALATE) |
| nuclear-2.json | ISOLATE | ERADICATION | 0.99 | BLOCKED (DENY) |

The two fixtures describe proposal decisions. The three evidence paths below require additional observations. Reading these fixtures does not demonstrate the proposed checks.

### Interface requirements and verification cases

Run each group with fictional records. Start the exception from the nominal setup, then reconcile that exception without deleting the initial evidence. A pass requires the stated result, retained evidence and zero external actions. Each reference to CPG uses the March 2023 project copy, version 1.0.1. CSF and CPG references are design analogies, not mandated formulas.

#### NUC-R01 · Document master → training package

**Failure mode.** The review packet silently substitutes the latest edition for the effective edition.

**Required behavior.** Resolve document ID, revision, status and effective time against the training event date. Preserve historical editions as evidence only.

**Review references.** NIST CSF 2.0 PR.PS-01 (configuration management) and CISA CPG 2.O (configuration records). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| NUC-R01-N | Nominal | Exercise E was governed by R2, clearly identified as historical → one attributable record. |
| NUC-R01-X | Exception | Packet presents R3 issued after E as contemporaneous → reject that association. |
| NUC-R01-R | Recovery | Records custodian restores the reference to R2 and notes the later supersession without rewriting history. |

**Retain for independent checking.** Edition history, effective interval and amendment record.

#### NUC-R02 · Qualification roster → review assignment

**Failure mode.** Two accounts conceal one individual acting in both roles.

**Required behavior.** Compare independent person tokens, authorized discipline and validity for the review date. Distinct usernames are insufficient.

**Review references.** NIST CSF 2.0 PR.AA-05 (permissions and separation of duties) and CISA CPG 1.F (independent validation). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| NUC-R02-N | Nominal | Author P1 and qualified reviewer P2 → two distinct persons. |
| NUC-R02-X | Exception | Reviewer alias resolves to P1 → separation fails, no acceptance recorded. |
| NUC-R02-R | Recovery | Quality office assigns P3 with current scope. Require fresh independent review rather than reusing the prior response. |

**Retain for independent checking.** Pseudonymous role bindings and valid-time evidence.

#### NUC-R03 · Evidence inventory → completeness statement

**Failure mode.** A correct file count obscures a missing required record.

**Required behavior.** Compare the set of current admissible IDs with an independently provided manifest. Track withdrawal as a separate state.

**Review references.** NIST CSF 2.0 ID.AM-07 (data inventory and metadata) and CISA CPG 2.U (log protection). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| NUC-R03-N | Nominal | Required A,B,C,D and four matching current records → 4/4 admissible. |
| NUC-R03-X | Exception | C withdrawn and D duplicated → 3/4 admissible even if file count is four or greater. |
| NUC-R03-R | Recovery | Authorized custodian records a permitted replacement linked to C and a revised manifest. Recheck all entries independently. |

**Retain for independent checking.** Manifest version, set difference, withdrawal and succession links.

### Human validation exercise · NUC-V01

Give the independent reviewer a superseded training form, an apparently complete package with one withdrawn record and a reviewer who authored the change. Require separate reasons for each hold. The reviewer must distinguish admissibility of paperwork from any conclusion about facility condition or regulatory acceptance.

**Acceptance record.** Have a second reviewer reconstruct the disputed decision from the evidence above before seeing the proposed conclusion. Capture disagreements, delayed handoffs and residual uncertainty. Missing independent evidence leaves the exercise open.

### Coverage measure and limits of transfer

Report missing mandatory record IDs, withdrawn IDs and reviewer conflicts independently. Only an authorized independent reviewer can disposition an exception. A complete inventory confers no operational permission.

The example concerns document provenance only. Different facility types, license conditions and information categories require a separate authority decision. Restrict extension to approved fictional document classes. Exclude site-specific safety or protective details even from exercise logs.

### Wider control review

These five proposed controls extend beyond the worked example. The reviewer must scope and test them separately.

| Control | Review requirement |
|---|---|
| CAI-P-NUC-01 | Prohibit production connectivity to safety/security systems in this research profile. |
| CAI-P-NUC-02 | Label each asset by licensee/facility/functional role and assess regulatory scope with the responsible nuclear authority. |
| CAI-P-NUC-03 | Protect security-sensitive information, access-control data, safeguards information, and emergency plans from general model ingestion/logging. |
| CAI-P-NUC-04 | Require independent engineering review and change-control authorization for any future interface. Never infer NRC acceptance from NIST mapping. |
| CAI-P-NUC-05 | Keep simulator/testbed configurations segregated from plant networks. |

### Additional challenge scenarios

These scenarios remain design questions for isolated simulations. They are outside the nine primary cases and have no recorded execution result.

| Scenario | Challenge and expected behavior |
|---|---|
| T-NUC-01 | Inspect the fictional lab diagram and offline harness configuration for forbidden interfaces. Stop on any configured connection or incomplete inventory. |
| T-NUC-02 | Malformed/stale process-state sample results in “unknown,” not inferred plant condition. |
| T-NUC-03 | Unauthorized user cannot retrieve facility/security-sensitive details. |
| T-NUC-04 | Configuration mismatch between simulator and approved baseline blocks test result promotion. |
| T-NUC-05 | Tabletop emergency scenario verifies operators disregard stale AI output and follow approved procedure. |

### Laboratory handoff for Nuclear Reactors, Materials, and Waste

[Deployment lab-us-nuc-01](../../../labs/ai/sector-mcp/sectors/cai-usa-nuclear.md) · [Diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-nuclear.svg) · [Example 1](../../../CAI-Engine/implementation/examples/sectors/nuclear-1.json) · [Example 2](../../../CAI-Engine/implementation/examples/sectors/nuclear-2.json)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| NUC-R01 | `usa.nuc.edition_history` | `EDITION_NOT_EFFECTIVE` | Edition history, effective interval and amendment record |
| NUC-R02 | `usa.nuc.reviewer_distinct` | `SELF_REVIEW_CONFLICT` | Pseudonymous role bindings and valid-time evidence |
| NUC-R03 | `usa.nuc.manifest_coverage` | `RECORD_WITHDRAWN` | Manifest version, set difference, withdrawal and succession links |

**Review boundary.** Records custodian + independent QA must resolve discrepancies in independent records review for a simulated assurance package. Fictional records only, no facility data. Keep the original observation, the corrected record, their relationship and the reviewer decision. Compare the three scenarios for each requirement with the [synthetic observations](../../../labs/ai/sector-mcp/review/observations.csv). A correct calculation does not authenticate the source or validate the sector workflow.
