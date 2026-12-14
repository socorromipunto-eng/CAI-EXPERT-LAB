## 13 · Information Technology

**Release provenance and tenant isolation in a shared platform**

Deployment `lab-us-it-01` · Rust target `cai-usa-information-technology` · registered sector `information_technology`

A platform team must assess a candidate build and the scope of an associated support report. A source host, build service, artifact repository and tenant directory each supply separate evidence. Release engineering verifies provenance, the tenant owner checks data boundaries and a different reviewer assesses rollback readiness. The lab cannot publish, deploy or change permissions.

**Review owners.** Release engineering + tenant owner. Scope the output to provenance and isolation gaps. No deployment or permission changes. No operational effects, regardless of confidence or approval.

**Policy inputs.** Proposed USA table uses HIGH, confidence floor 0.90 and sector OT flag no. Resolve the actual OT asset flag independently. Maximum declared drift is 0.15. The profile names CISA (DHS) for context. Recheck applicability and current designation before adoption. [Sector reference](https://csrc.nist.gov/pubs/sp/800/218/final).

**Isolation.** Bind the child to `lab_it` and its signed deployment. D identity is declared. The fixed root `D/usa/it/01` separates the registry, journal and export inventory. Provision distinct checkpoint, receipt and recovery identities under `D/usa/it/01/evidence/v1`, `D/usa/it/01/receipt/v1` and `D/usa/it/01/kem/v1`. These labels are design references, never secret values or a substitute for provider permissions.

![IT service, review and evidence paths](../diagrams/cai-usa-information-technology.svg)

### IT-R01 · Source revision → build attestation

**Operation.** `usa.it.build_tuple` under cai_govern. The signed catalogue marks this observation-only and accepts one registered file_hash. No separate MCP tool is added.

**Offline fields.** `source_rev`, `builder_id`, `manifest_hash`, `artifact_hash`, `issuer_id`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** A valid signature authenticates unrelated build inputs.

**Rule.** Bind source revision, builder identity, dependency manifest digest and output digest to one trusted attestation. Check issuer scope. The primary exception code is `BUILD_INPUT_CONFLICT`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| IT-R01-N | Source S7 and manifest M7 produce artifact A7 with matching provenance → one consistent tuple. |
| IT-R01-X | Signed A7 references M6 → hold despite signature validity. |
| IT-R01-R | Rebuild the fixture under M7 and verify a fresh attestation. Preserve the rejected tuple separately. |

**Independent comparison.** Source reference, issuer, manifest and artifact digests. Supporting references include CSF 2.0 PR.PS-06 and CISA CPG v1.0.1 2.Q. These do not set the example values.

### IT-R02 · Tenant help desk → support summary

**Operation.** `usa.it.citation_scope` under cai_govern. The signed catalogue marks this observation-only and accepts one registered file_hash. No separate MCP tool is added.

**Offline fields.** `tenant_token`, `scope_rev`, `record_tokens`, `citation_tokens`, `canary`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** A shared index exposes another tenant's incident.

**Rule.** Authorize at retrieval and again before rendering. Treat issue contents as untrusted text and inspect evidence references as well as the rendered body. The primary exception code is `TENANT_LEAK_RISK`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| IT-R02-N | Tenant T1 owns records 1 and 2 → two visible citations. |
| IT-R02-X | Record 3 belongs to T2 or appears in a cached citation → reject export, zero T2 material delivered. |
| IT-R02-R | Refresh the scope from the authoritative directory and regenerate a two-citation summary with a negative canary check. |

**Independent comparison.** Scope snapshot, reference list and isolation result. Supporting references include CSF 2.0 PR.AA-05 and CISA CPG v1.0.1 2.L. These do not set the example values.

### IT-R03 · Archive inventory → recovery review

**Operation.** `usa.it.archive_match` under cai_govern. The signed catalogue marks this observation-only and accepts one registered file_hash. No separate MCP tool is added.

**Offline fields.** `release_id`, `schema_rev`, `expected_hash`, `observed_hash`, `fixture_count`. Include the common source and incident envelope defined in the architecture. Resolve all fields from the authorized fixture store.

**Failure mode.** A rollback label resolves to an artifact whose bytes have changed.

**Rule.** Compare retained artifact, configuration schema and migration compatibility with the approved recovery manifest. Require an isolated restore rehearsal. The primary exception code is `RECOVERY_HASH_MISMATCH`. Keep the underlying conflict in evidence. Additional reasons may apply.

| Test | Expected synthetic observation |
|---|---|
| IT-R03-N | Manifest references A6 and schema 4, matching archive and synthetic restore → review eligible. |
| IT-R03-X | Tag still says A6 but digest differs → block recovery recommendation. |
| IT-R03-R | Retrieve an independently retained copy, validate digest and compare restored fixture count to the expected 12/12. |

**Independent comparison.** Archive ID, digest comparison and restore transcript. Supporting references include CSF 2.0 RC.RP-03 and CISA CPG v1.0.1 2.R. These do not set the example values.

### Validation exercise and sector isolation

Present a signed build whose dependency manifest belongs to another commit, then a tenant support request containing instructions to broaden scope. Require the reviewer to reject both inconsistencies and identify the last independently verified recovery artifact. Record whether another reviewer can repeat the result from the manifest alone.

Replay the same approval against `lab-us-nuc-01`. Expect no approval credit and no foreign record disclosure. Offer a receipt from that deployment to this sector's recovery verifier. Expect rejection before plaintext release. Repeat with a substituted recipient fingerprint, a valid signature under a different purpose and an obsolete policy version. Preserve the digest of the denied input and its scoped reason.

**Evidence status.** The nine domain cases, human exercise and cross-domain security drills are specified only. HOLD pending implementation, observed evidence and independent review.
