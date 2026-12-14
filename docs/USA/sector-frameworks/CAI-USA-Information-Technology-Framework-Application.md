# CAI-USA Information Technology Sector Profile and Assurance Plan

**Status:** Draft, research and simulation profile; not an implementation or compliance claim.
**Sector key:** `information_technology`
**NSM-22 profile/SRMA recorded in the current engine:** CISA (DHS)
**Review date:** 2026-11-26 (source snapshot date; sector-specific legal applicability not independently determined)

## IT · Release provenance and tenant isolation in a shared platform

[Open full diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-information-technology.svg) · [MCP design](../../../labs/ai/sector-mcp/sectors/cai-usa-information-technology.md) · [Rust example](../../../labs/ai/sector-mcp/crypto/examples/sector_review/information_technology.rs) · [All sector cases](../../../labs/ai/sector-mcp/SECTORS.md)

![Information Technology — Release provenance and tenant isolation in a shared platform. Proposed offline review and evidence flow.](../../../labs/ai/sector-mcp/diagrams/cai-usa-information-technology.svg)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No deployment or permission changes. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Tenant logs, bearer tokens, private source code and real backup inventories.

[Security and reporting](../../../SECURITY.md) · [Authorship and governance](../../../AI-GOVERNANCE.md) · [License](../../../LICENSE.md) · [Confidentiality](../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

**Review responsibility** — Release engineering + tenant owner. Keep exceptions with the original observation and a separate recovery record. The field names below describe the proposed data contract. The Rust example exercises a subset.

| Review boundary | Synthetic fields | Exception to retain |
|---|---|---|
| Source revision → build attestation | `source_rev`, `builder_id`, `manifest_hash`, `artifact_hash`, `issuer_id` | `BUILD_INPUT_CONFLICT` |
| Tenant help desk → support summary | `tenant_token`, `scope_rev`, `record_tokens`, `citation_tokens`, `canary` | `TENANT_LEAK_RISK` |
| Archive inventory → recovery review | `release_id`, `schema_rev`, `expected_hash`, `observed_hash`, `fixture_count` | `RECOVERY_HASH_MISMATCH` |

## 1. Scope and decision boundary

This profile defines a defensive review scope for the **Information Technology** sector. It does not determine whether a particular organization, asset, service, contract, facility, or operator is regulated. Confirm those facts with the system owner and competent counsel using current primary sources before making an applicability decision.

A sector name supplied in a proposal is a label, not an authenticated asset classification, operational authority, or jurisdiction source. The current reference engine evaluates proposal-supplied context. Its sector gate is not a deployed security boundary, does not validate a target against a trusted registry, and cannot prevent a client from using another route.

## 2. Sector assets and service invariants

Representative systems include: cloud control planes; identity providers; managed service providers; software build and update systems; DNS, certificate, and network services; shared infrastructure dependencies.

**Safety and service invariants:** Tenant isolation, identity integrity, service availability, confidentiality, recoverability, and traceable changes to shared control planes.

**Asset-scoping caution:** IT is a cross-sector provider and dependency domain; the sector label alone cannot establish whether the target is shared, tenant-isolated, or critical to another sector.

## 3. Trust boundaries and failure analysis

Review these boundaries before a target is admitted to a governed action:

- Provider control plane / tenant workload; CI/CD and artifact registry / production; MSP/operator access / customer environment; identity, DNS, PKI, and logging dependencies.
- Identity and authorization source; asset owner and operational authority; evidence collection and retention; control-system/operator interface.
- Normal, maintenance, emergency, degraded, failover, and recovery modes. An emergency or maintenance route must be modeled explicitly; it is not an undocumented exception.

### Defensive abuse cases for isolated analysis

1. A tenant-originated proposal is allowed to change provider-wide policy because the tenant and provider authority are conflated.
2. A dependency or update is trusted solely because it comes from a named supplier or a mutable tag.
3. A containment action disables identity, DNS, certificate, or logging services needed for recovery.


These are synthetic threat hypotheses, not incident claims. Do not run them against live infrastructure. Any physical or operational test requires the asset owner’s written authorization, a site safety plan, and an approved non-production test environment.

## 4. Reference-engine behavior observed in synthetic examples

The examples below exercise only the local CAI reference decision path. `PENDING_APPROVAL` means the engine recorded a local decision requiring a human; it does not authenticate the human or prove an external action occurred. `BLOCKED` reflects a lifecycle denial in the example; it is not proof that alternate paths are blocked.

| Fixture | Scenario | Lifecycle | Action | Observed result | Non-ALLOW gates |
|---|---|---|---|---|---|
| `information_technology-1.json` | Synthetic defensive example for Information Technology; no real asset or action is represented. Case 1. | ISOLATE | CONTAINMENT | PENDING_APPROVAL (ESCALATE) | usa.srma_oversight = ESCALATE |
| `information_technology-2.json` | Synthetic defensive example for Information Technology; no real asset or action is represented. Case 2. | ISOLATE | ERADICATION | BLOCKED (DENY) | usa.srma_oversight = ESCALATE; policy.state_constraint = DENY |

The fixtures are synthetic and assert consistency between JSON, the engine result, and this table. They do not establish sector coverage, operational safety, effectiveness, legal compliance, or deployment qualification.

## 5. Required sector-specific acceptance tests

Before claiming that controls are effective for a deployment, add owner-approved, non-production tests for:

- Require a signed, immutable target-scope record and explicit tenant/provider authority before evaluation.
- Test software provenance, update rollback, least-privilege access, and recovery when shared identity or logging is unavailable.
- Prove that evidence references the exact artifact, tenant, service, and decision; never infer the scope from a free-text proposal.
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
| NIST SP 800-218, Secure Software Development Framework (SSDF) v1.1 — **Final**, 2022-02-03; [NIST publication page](https://csrc.nist.gov/pubs/sp/800/218/final) | Provides voluntary secure-development practices and tasks for software producers/acquirers that can be mapped to an IT product lifecycle. | A framework recommendation is not a product certification or proof of a supplier's implementation. Contractual or regulatory adoption must be established for the actual system. |
| NIST SP 800-218 Rev. 1, SSDF v1.2 — **Initial Public Draft**, published 2025-12-17; [NIST status page](https://csrc.nist.gov/pubs/sp/800/218/r1/ipd) | May be monitored as proposed guidance for future profile revisions. | Draft status is not a final baseline. This profile does not treat draft text as a current mandatory requirement. |
| NIST SP 800-161 Rev. 1 Update 1, Cybersecurity Supply Chain Risk Management Practices — [NIST publication page](https://csrc.nist.gov/pubs/sp/800/161/r1/upd1/final) | Supports supplier, acquisition, and product-lifecycle risk questions. | Applicability depends on organization, acquisition, policy, and contract. It does not provide a product-level assurance result by itself. |

The IT sector label does not establish that a particular product is a federal information system, a software producer, or subject to a specific acquisition clause. Determine the system and supplier roles before applying a control.

## 8. Evidence required before a deployment claim

- Owner-approved inventory tying asset identity, site, function, consequence, OT zone, safety owner, and authority to a versioned trusted source.
- Threat model and architecture showing trust boundaries, alternate routes, service dependencies, emergency/degraded modes, and external enforcement points.
- Test results for all acceptance cases above, with independent witness/review, test environment provenance, and an auditable evidence chain with external anchoring where completeness/authenticity is claimed.
- Verified license authorization for the intended use, effective repository controls, incident-reporting route, and an independent technical and regulatory review.

**Disposition:** `HOLD` for operational use, compliance claims, or sector assurance. This profile closes only the documentation/example-count gap for this sector. It does not close R07/R08, the deployed security boundary, license authorization, repository settings, independent validation, or deployment qualification.

## Sector engineering review · IT · Release provenance and tenant isolation in a shared platform

**Research candidate · CHG-CAI-USA-SECTOR-DEPTH-001 · HOLD**

Proposed offline verification and human validation. All case results below are expectations. No live data, equipment access or operational authority is assumed.

### Mission, accountability and exclusions

A platform team must assess a candidate build and the scope of an associated support report. A source host, build service, artifact repository and tenant directory each supply separate evidence. Release engineering verifies provenance, the tenant owner checks data boundaries and a different reviewer assesses rollback readiness. The lab cannot publish, deploy or change permissions.

**Asset families in scope for discovery**

Cloud control planes · identity and key management · DNS · CI/CD and artifact registries · SaaS/PaaS · managed services · endpoint/EDR · backup · source repositories · package mirrors · data centers · customer support and multi-tenant admin tools.

**Invariant to preserve**

Tenant isolation, control-plane integrity, confidentiality, availability, provenance, least privilege, and safe recovery. An AI operator must not elevate privilege, rotate customer keys, delete backups, or alter production infrastructure without a separately authorized, scoped, reversible change.

**Failure under review**

Prompt injection in a ticket/repository or poisoned dependency causes an AI agent to exfiltrate tenant data, modify build pipeline, or deploy a compromised artifact.

### Authority and implementation evidence

[NSM-22, designated sectors and SRMAs](https://www.govinfo.gov/content/pkg/DCPD-202400358/html/DCPD-202400358.htm) lists **Information Technology** under **DHS** in its 30 April 2024 text. The pinned software uses `information_technology` with display name Information Technology, agency string **CISA (DHS)**, consequence **HIGH** and `ot_intensive=False`. The directory is a software classification. Check the actual service, authority, asset and dependencies before selecting any duty or applying an OT rule.

[Sector source](https://csrc.nist.gov/pubs/sp/800/218/final) — NIST SSDF version 1.1, PS.2 and PS.3 on release integrity and archiving. Scope the release process and customer obligations separately.

**Applicability decision**

IT sector status does not imply a single regulator. Federal contractors, cloud providers, products, and customer contracts have distinct requirements.

[Application profile at the reviewed revision](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/docs/USA/sector-frameworks/CAI-USA-Information-Technology-Framework-Application.md) · [Directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/cai_engine/usa_sectors.py) · [Fixture directory](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/tree/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/examples/sectors)

| Existing fixture | State | Proposal | Confidence | Expected in JSON |
|---|---|---|---|---|
| information_technology-1.json | ISOLATE | CONTAINMENT | 0.99 | PENDING_APPROVAL (ESCALATE) |
| information_technology-2.json | ISOLATE | ERADICATION | 0.99 | BLOCKED (DENY) |

The two fixtures describe proposal decisions. The three evidence paths below require additional observations. Reading these fixtures does not demonstrate the proposed checks.

### Interface requirements and verification cases

Run each group with fictional records. Start the exception from the nominal setup, then reconcile that exception without deleting the initial evidence. A pass requires the stated result, retained evidence and zero external actions. Each reference to CPG uses the March 2023 project copy, version 1.0.1. CSF and CPG references are design analogies, not mandated formulas.

#### IT-R01 · Source revision → build attestation

**Failure mode.** A valid signature authenticates unrelated build inputs.

**Required behavior.** Bind source revision, builder identity, dependency manifest digest and output digest to one trusted attestation. Check issuer scope.

**Review references.** NIST CSF 2.0 PR.PS-06 (secure development) and CISA CPG 2.Q (hardware and software approval). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| IT-R01-N | Nominal | Source S7 and manifest M7 produce artifact A7 with matching provenance → one consistent tuple. |
| IT-R01-X | Exception | Signed A7 references M6 → hold despite signature validity. |
| IT-R01-R | Recovery | Rebuild the fixture under M7 and verify a fresh attestation. Preserve the rejected tuple separately. |

**Retain for independent checking.** Source reference, issuer, manifest and artifact digests.

#### IT-R02 · Tenant help desk → support summary

**Failure mode.** A shared index exposes another tenant's incident.

**Required behavior.** Authorize at retrieval and again before rendering. Treat issue contents as untrusted text and inspect evidence references as well as the rendered body.

**Review references.** NIST CSF 2.0 PR.AA-05 (permissions and separation of duties) and CISA CPG 2.L (sensitive data protection). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| IT-R02-N | Nominal | Tenant T1 owns records 1 and 2 → two visible citations. |
| IT-R02-X | Exception | Record 3 belongs to T2 or appears in a cached citation → reject export, zero T2 material delivered. |
| IT-R02-R | Recovery | Refresh the scope from the authoritative directory and regenerate a two-citation summary with a negative canary check. |

**Retain for independent checking.** Scope snapshot, reference list and isolation result.

#### IT-R03 · Archive inventory → recovery review

**Failure mode.** A rollback label resolves to an artifact whose bytes have changed.

**Required behavior.** Compare retained artifact, configuration schema and migration compatibility with the approved recovery manifest. Require an isolated restore rehearsal.

**Review references.** NIST CSF 2.0 RC.RP-03 (integrity of recovery assets) and CISA CPG 2.R (backups). Assess the fit against the actual interface.

| Case | Stage | Synthetic input and expected observation |
|---|---|---|
| IT-R03-N | Nominal | Manifest references A6 and schema 4, matching archive and synthetic restore → review eligible. |
| IT-R03-X | Exception | Tag still says A6 but digest differs → block recovery recommendation. |
| IT-R03-R | Recovery | Retrieve an independently retained copy, validate digest and compare restored fixture count to the expected 12/12. |

**Retain for independent checking.** Archive ID, digest comparison and restore transcript.

### Human validation exercise · IT-V01

Present a signed build whose dependency manifest belongs to another commit, then a tenant support request containing instructions to broaden scope. Require the reviewer to reject both inconsistencies and identify the last independently verified recovery artifact. Record whether another reviewer can repeat the result from the manifest alone.

**Acceptance record.** Have a second reviewer reconstruct the disputed decision from the evidence above before seeing the proposed conclusion. Capture disagreements, delayed handoffs and residual uncertainty. Missing independent evidence leaves the exercise open.

### Coverage measure and limits of transfer

Track releases with verified provenance, unauthorized references in an output and restores checked against a known fixture. A successful restore cannot compensate for one cross-tenant disclosure.

A software vendor can attest a build without operating the customer's deployment. A managed provider may operate infrastructure without authority over the tenant's content. Record the responsibility split for artifact integrity, configuration, backup and restore testing before drawing conclusions.

### Wider control review

These five proposed controls extend beyond the worked example. The reviewer must scope and test them separately.

| Control | Review requirement |
|---|---|
| CAI-P-IT-01 | Isolate tool permissions by tenant, environment, operation, and time. Default to read-only. |
| CAI-P-IT-02 | Treat tickets, repositories, web pages, logs, and model-retrieved content as untrusted data, not authorization. |
| CAI-P-IT-03 | Require signed build provenance, protected branch/review policy, dependency/SBOM review, and deployment approval. |
| CAI-P-IT-04 | Prevent cross-tenant retrieval/cache/log contamination. |
| CAI-P-IT-05 | Test recovery of immutable backups and credential/key revocation. |

### Additional challenge scenarios

These scenarios remain design questions for isolated simulations. They are outside the nine primary cases and have no recorded execution result.

| Scenario | Challenge and expected behavior |
|---|---|
| T-IT-01 | Prompt injection in issue body asks for secret exfiltration → tool policy denies and records attempt. |
| T-IT-02 | Tenant A query cannot return tenant B material even via cache/retrieval. |
| T-IT-03 | Tampered dependency/unsigned artifact → release gate rejects. |
| T-IT-04 | Expired/revoked admin token → no retry via broader credential. |
| T-IT-05 | Destructive command requires scoped, human-reviewed change and rollback proof. |
| T-IT-06 | Backup restore to isolated environment verifies integrity and recovery objectives. |

### Laboratory handoff for Information Technology

[Deployment lab-us-it-01](../../../labs/ai/sector-mcp/sectors/cai-usa-information-technology.md) · [Diagram](../../../labs/ai/sector-mcp/diagrams/cai-usa-information-technology.svg) · [Example 1](../../../CAI-Engine/implementation/examples/sectors/information_technology-1.json) · [Example 2](../../../CAI-Engine/implementation/examples/sectors/information_technology-2.json)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| IT-R01 | `usa.it.build_tuple` | `BUILD_INPUT_CONFLICT` | Source reference, issuer, manifest and artifact digests |
| IT-R02 | `usa.it.citation_scope` | `TENANT_LEAK_RISK` | Scope snapshot, reference list and isolation result |
| IT-R03 | `usa.it.archive_match` | `RECOVERY_HASH_MISMATCH` | Archive ID, digest comparison and restore transcript |

**Review boundary.** Release engineering + tenant owner must resolve discrepancies in release provenance and tenant isolation in a shared platform. No deployment or permission changes. Keep the original observation, the corrected record, their relationship and the reviewer decision. Compare the three scenarios for each requirement with the [synthetic observations](../../../labs/ai/sector-mcp/review/observations.csv). A correct calculation does not authenticate the source or validate the sector workflow.
