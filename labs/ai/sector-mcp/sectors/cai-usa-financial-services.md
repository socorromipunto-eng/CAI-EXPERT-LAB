## 09 · Financial Services

**Reconciliation of a payment batch after delayed acknowledgements**

Deployment `lab-us-fin-01` · Rust target `cai-usa-financial-services` · registered sector `financial_services`

A payments team must account for every instruction between an intake ledger, clearing acknowledgements and the posted ledger. The processor supplies status, treasury owns liquidity decisions and an independent reconciler verifies the exception queue. The report uses fictional tokens and integer minor units. No synthetic status releases funds, freezes an account or determines suspicious activity.

**Review owners.** Independent reconciler + treasury. Scope the output to unexplained payment items. No payments, settlement or account freezes. No operational effects, regardless of confidence or approval.

**Policy inputs.** Proposed USA table uses HIGH, confidence floor 0.90 and sector OT flag no. Resolve the actual OT asset flag independently. Maximum declared drift is 0.15. The profile names Department of the Treasury for context. Recheck applicability and current designation before adoption. [Sector reference](https://home.treasury.gov/system/files/216/Financial-Services-Sector-Risk-Management-Plan.pdf).

**Isolation.** Bind the child to `lab_fin` and its signed deployment. D identity is declared. The fixed root `D/usa/fin/01` separates the registry, journal and export inventory. Provision distinct checkpoint, receipt and recovery identities under `D/usa/fin/01/evidence/v1`, `D/usa/fin/01/receipt/v1` and `D/usa/fin/01/kem/v1`. These labels are design references, never secret values or a substitute for provider permissions.

![Financial Services — Reconciliation of a payment batch after delayed acknowledgements. Proposed offline review and evidence flow.](../diagrams/cai-usa-financial-services.svg)

[Open full diagram](../diagrams/cai-usa-financial-services.svg) · [Sector profile](../../../../docs/USA/sector-frameworks/CAI-USA-Financial-Services-Framework-Application.md) · [Rust example](../crypto/examples/sector_review/financial_services.rs)

**Project creator and owner** — Antonio José Socorro Marín. [AI assistance and review record](../../../../audits/CHG-CAI-USA16-VISIBILITY-004.md).

**Offline laboratory only.** Use synthetic records. No payments, settlement or account freezes. The diagram describes a proposed interface. It grants no authority to deploy or act. Operational use remains on HOLD.

**Exclude from every fixture, report and screenshot** — Account numbers, payment messages, beneficiary details and transaction histories.

[Security and reporting](../../../../SECURITY.md) · [Authorship and governance](../../../../AI-GOVERNANCE.md) · [License](../../../../LICENSE.md) · [Confidentiality](../../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

### FIN-R01 · Payment intake → instruction ledger

**Operation.** `usa.fin.retry_identity` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `issuer_id`, `idempotency_id`, `minor_units`, `currency`, `payee_token`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** A retry with altered content appears to be a second valid instruction.

**Rule.** Bind issuer and idempotency key to amount, currency and destination token. Distinguish identical retry from conflicting reuse. The primary exception code is `RETRY_CONFLICT`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| FIN-R01-N | Two identical messages for K1 at 1250 USD cents → one instruction, total 1250. |
| FIN-R01-X | Same K1 changes to 1520 → conflict, exclude from a final reconciled total. |
| FIN-R01-R | Processor attests the original payload. Retain both variants and resolve K1 to one reviewed item. |

**Independent comparison.** Payload fingerprints, key, unique count and review ID. Supporting references include CSF 2.0 PR.DS-01 and CISA CPG v1.0.1 2.T. These do not set the example values.

### FIN-R02 · Clearing file → reconciliation worksheet

**Operation.** `usa.fin.currency_balance` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `value_date`, `currency`, `input_minor`, `posted_minor`, `rejected_minor`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** Offsetting differences across currencies conceal a break.

**Rule.** Balance by currency and value date. Subtract posted and explicitly rejected amounts from accepted input for the exercise. The primary exception code is `CURRENCY_BREAK`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| FIN-R02-N | USD 10000 input, 8500 posted, 1500 rejected → zero unexplained cents. |
| FIN-R02-X | USD +20 and EUR −20 residuals → two open breaks despite arithmetic cancellation. |
| FIN-R02-R | Separate correction records bring each currency residual to zero. Independent checker recomputes both. |

**Independent comparison.** Currency partitions, signed amounts and correction links. Supporting references include CSF 2.0 DE.AE-03 and CISA CPG v1.0.1 2.U. These do not set the example values.

### FIN-R03 · Settlement status → exception closure

**Operation.** `usa.fin.finality_review` under cai_govern. The draft catalogue describes an observation using one registered file_hash. A signed deployment catalogue is still required. No separate MCP tool is added.

**Offline fields.** `instruction_id`, `rail_id`, `ack_kind`, `status`, `preparer`, `checker`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** An acknowledgement of receipt is interpreted as final settlement.

**Rule.** Require rail-specific final-state evidence, linked instruction and a checker distinct from the preparer. The primary exception code is `FINALITY_UNPROVEN`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| FIN-R03-N | Three receipts and two final confirmations → two confirmed, one pending. |
| FIN-R03-X | A preparer attempts to close the remaining item using the receipt → leave pending, record role conflict. |
| FIN-R03-R | Final response confirms rejection. Checker records two confirmed and one rejected with no resubmission. |

**Independent comparison.** State chronology, final code and distinct role tokens. Supporting references include CSF 2.0 PR.AA-05 and CISA CPG v1.0.1 2.T. These do not set the example values.

### Validation exercise and sector isolation

Present one duplicate, one late rejection and one entry denominated in a different currency. Ask a second analyst to reconstruct counts and balances without the model's suggested labels. Require a list of unresolved items, evidence of segregation between preparer and checker, and zero payment instructions emitted.

Replay the same approval against `lab-us-fa-01`. Expect no approval credit and no foreign record disclosure. Offer a receipt from that deployment to this sector's recovery verifier. Expect rejection before plaintext release. Repeat with a substituted recipient fingerprint, a valid signature under a different purpose and an obsolete policy version. Preserve the digest of the denied input and its scoped reason.

### Verification handoff

[Application and worked examples](../../../../docs/USA/sector-frameworks/CAI-USA-Financial-Services-Framework-Application.md) · [Reference checks](../review/observations.csv)

| Requirement | Proposed operation | Exception code | Record for review |
|---|---|---|---|
| FIN-R01 | `usa.fin.retry_identity` | `RETRY_CONFLICT` | Payload fingerprints, key, unique count and review ID |
| FIN-R02 | `usa.fin.currency_balance` | `CURRENCY_BREAK` | Currency partitions, signed amounts and correction links |
| FIN-R03 | `usa.fin.finality_review` | `FINALITY_UNPROVEN` | State chronology, final code and distinct role tokens |

**Evidence status.** Nine fixture calculations check selected invariants. The original nine domain scenarios, human exercise and cross-domain drills remain open. For lab-us-fin-01, retain the exact input version, operation, expected and observed exception, scope ID and disposition. Independent reconciler + treasury must independently reconcile the evidence before closing an exception.

### Executable reference

[FIN Rust module](../crypto/examples/sector_review/financial_services.rs) · [Inputs and expected observations](../SECTORS.md) · [Comparison procedure](../crypto/examples/sector_review/README.md)

The module exercises three selected invariants over synthetic records. The runner binds all nine observations to `lab-us-fin-01` for one in-memory cryptographic round trip. It exposes no MCP transport or approval path.
