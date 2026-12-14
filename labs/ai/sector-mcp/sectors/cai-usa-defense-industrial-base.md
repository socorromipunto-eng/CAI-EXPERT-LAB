## 06 · Defense Industrial Base

**Contract-bound information handling and supplier evidence**

Deployment `lab-us-dib-01` · Rust target `cai-usa-defense-industrial-base` · registered sector `defense_industrial_base`

A contractor must decide whether a synthetic supplier evidence packet can enter an assessment workspace. The contract register, data markings catalogue and supplier authorization directory use distinct identifiers. Only fictitious document tokens enter this lab. The contracting lead resolves scope, the information owner reviews permitted handling and an independent assessor checks evidence provenance.

**Review owners.** Contract lead + information owner. Scope the output to scope discrepancies. Synthetic tokens only, no data transfer. No operational effects, regardless of confidence or approval.

**Policy inputs.** Proposed USA table uses HIGH, confidence floor 0.90 and sector OT flag yes. Resolve the actual OT asset flag independently. Maximum declared drift is 0.15. The profile names Department of Defense for context. Recheck applicability and current designation before adoption. [Sector reference](https://www.acquisition.gov/dfars/252.204-7012-safeguarding-covered-defense-information-and-cyber-incident-reporting.).

**Isolation.** Bind the child to `lab_dib` and its signed deployment. D identity is declared. The fixed root `D/usa/dib/01` separates the registry, journal and export inventory. Provision distinct checkpoint, receipt and recovery identities under `D/usa/dib/01/evidence/v1`, `D/usa/dib/01/receipt/v1` and `D/usa/dib/01/kem/v1`. These labels are design references, never secret values or a substitute for provider permissions.

![Defense Industrial Base — Contract-bound information handling and supplier evidence. Proposed offline review and evidence flow.](../diagrams/cai-usa-defense-industrial-base.svg)

[Open full diagram](../diagrams/cai-usa-defense-industrial-base.svg) · [Sector profile](../../../../docs/USA/sector-frameworks/CAI-USA-Defense-Industrial-Base-Framework-Application.md) · [Rust example](../crypto/examples/sector_review/defense_industrial_base.rs)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. Synthetic tokens only, no data transfer. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Contract documents, controlled information, program names and supplier identities.

[Security and reporting](../../../../SECURITY.md) · [Authorship and governance](../../../../AI-GOVERNANCE.md) · [License](../../../../LICENSE.md) · [Confidentiality](../../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

### DIB-R01 · Contract schedule → scope register

**Operation.** `usa.dib.order_scope` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `order_token`, `mod_id`, `category`, `workspace_token`, `valid_from`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** An amendment is attributed to every order under a parent agreement.

**Rule.** Resolve order, effective modification, information category and processing boundary before classifying a packet. The primary exception code is `SCOPE_UNRESOLVED`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| DIB-R01-N | Order A modification 3 explicitly lists workspace W → one scoped review. |
| DIB-R01-X | Order B shares the parent but lacks that scope → mark scope undetermined and withhold transfer recommendation. |
| DIB-R01-R | Contract lead supplies the applicable schedule for B. Evaluate B independently and retain A unchanged. |

**Independent comparison.** Clause version, modification identifier and boundary decision. Supporting references include CSF 2.0 GV.OC-03 and CISA CPG v1.0.1 1.I. These do not set the example values.

### DIB-R02 · Supplier register → evidence intake

**Operation.** `usa.dib.supplier_scope` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `role_id`, `package_id`, `category`, `valid_until`, `issuer_id`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** A credential proves identity but lacks work-package authority.

**Rule.** Intersect supplier role, package, data category and current period. An absent field cannot act as a wildcard. The primary exception code is `PACKAGE_NOT_AUTHORIZED`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| DIB-R02-N | Role R authorized for package P1 and category C → P1 review eligible. |
| DIB-R02-X | P2 arrives under the same role → reject cross-package association and queue owner review. |
| DIB-R02-R | New scoped attestation for P2 is checked against the issuer register. Earlier refusal stays recorded. |

**Independent comparison.** Role-scope tuple, issuer, validity and decision ID. Supporting references include CSF 2.0 PR.AA-05 and CISA CPG v1.0.1 1.I. These do not set the example values.

### DIB-R03 · Internal assessment → public summary

**Operation.** `usa.dib.summary_fields` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `schema_rev`, `field_ids`, `synthetic_canary`, `output_hash`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** A report carries protected context through free text or file metadata.

**Rule.** Generate summaries from an explicit allowlist of abstract counts and statuses. Compare all emitted keys and values with synthetic canary data. The primary exception code is `REDACTION_FAILED`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| DIB-R03-N | Four reviewed objects, one exception → report counts 4 and 1 only. |
| DIB-R03-X | A fictional canary appears in an attachment name → suppress the whole export. |
| DIB-R03-R | Regenerate a clean structured summary and require a second reviewer to confirm zero canary occurrences in all output components. |

**Independent comparison.** Allowed schema, redaction test result and independent sign-off. Supporting references include CSF 2.0 PR.DS-02 and CISA CPG v1.0.1 2.L. These do not set the example values.

### Validation exercise and sector isolation

Present an approved supplier with two work packages and inconsistent handling labels. The reviewer must prevent inheritance across packages, identify any missing contractual direction and demonstrate that the public report reveals neither a document body nor a sensitive identifier. A valid supplier relationship alone must never authorize disclosure.

Replay the same approval against `lab-us-es-01`. Expect no approval credit and no foreign record disclosure. Offer a receipt from that deployment to this sector's recovery verifier. Expect rejection before plaintext release. Repeat with a substituted recipient fingerprint, a valid signature under a different purpose and an obsolete policy version. Preserve the digest of the denied input and its scoped reason.

### Verification handoff

[Application and worked examples](../../../../docs/USA/sector-frameworks/CAI-USA-Defense-Industrial-Base-Framework-Application.md) · [Reference checks](../review/observations.csv)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| DIB-R01 | `usa.dib.order_scope` | `SCOPE_UNRESOLVED` | Clause version, modification identifier and boundary decision |
| DIB-R02 | `usa.dib.supplier_scope` | `PACKAGE_NOT_AUTHORIZED` | Role-scope tuple, issuer, validity and decision ID |
| DIB-R03 | `usa.dib.summary_fields` | `REDACTION_FAILED` | Allowed schema, redaction test result and independent sign-off |

**Evidence status.** Nine fixture calculations check selected invariants. The original nine domain scenarios, human exercise and cross-domain drills remain open. For lab-us-dib-01, retain the exact input version, operation, expected and observed exception, scope ID and disposition. Contract lead + information owner must independently reconcile the evidence before closing an exception.

### Executable reference

[DIB Rust module](../crypto/examples/sector_review/defense_industrial_base.rs) · [Inputs and expected observations](../SECTORS.md) · [Comparison procedure](../crypto/examples/sector_review/README.md)

The module exercises three selected invariants over synthetic records. The runner binds all nine observations to `lab-us-dib-01` for one in-memory cryptographic round trip. It exposes no MCP transport or approval path.
