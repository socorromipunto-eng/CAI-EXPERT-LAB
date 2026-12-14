# CAI-EXPERT-LAB | Rust sector MCP architecture

[16 diagrams and review cases](SECTORS.md) · [Rust calculations](crypto/examples/sector_review/README.md) · [Security and reporting](../../../SECURITY.md) · [Authorship and governance](../../../AI-GOVERNANCE.md) · [License](../../../LICENSE.md) · [Confidentiality](../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

[Open the 16-sector engineering and Rust index](SECTORS.md)

**Decision record CHG-CAI-MCP-PQC-016 · Revision 0.1 · USA research laboratory · HOLD**

Owner and approval authority — Antonio José Socorro Marín. English design candidate for technical and governance review. The question for review is whether sixteen independently scoped MCP endpoints can evaluate synthetic evidence without giving a client authority to select its policy, approve itself, decrypt the archive or act on equipment.

**Repository integration note.** The following text records the original design snapshot. See the [separate Rust primitive exercise](crypto/README.md) and [scope record](../../../audits/CHG-CAI-CRYPTO-LAB-001.md) for subsequent synthetic checks. Neither servers nor a CMS archive provider have been deployed.

## Current laboratory checks

[Verification procedure](review/VERIFICATION.md) · [Reference observations](review/observations.csv) · [Application profiles](../../../docs/USA/sector-frameworks/README.md)

The catalogue has no independent deployment signature. Each operation is a proposal.
The historical agency gap below refers to the original base. The working registry
uses the NSM-22 April 2024 co-designations for government and transport.
Component labels in the proposed USA specification are retained there as context.
The Git signature covers source history only.

## 1. Baseline and engineering decision

Baseline [socorromipunto-eng/CAI-EXPERT-LAB at 9428e9e44b74d1f91f18adf413b857462b957917](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/tree/9428e9e44b74d1f91f18adf413b857462b957917). Findings refer to that snapshot. The separate sector dossier and its 144 synthetic cases are design inputs. They are not assumed merged.

| Evidence inspected at the baseline | What it establishes | Decision here |
|---|---|---|
| [Python server](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/implementation/cai_engine/mcp_server.py) | Local 0.4.2 evaluator, four tools, local initialization and no authenticated human or actuator | Preserve it separately. Never translate its EXECUTED label into an observed external effect. No automatic initialization in the new design. |
| [Core security specification 0.8](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/specifications/CAI-ENG-SEC-001-Core.md) | Proposed 0.5.0, G0 approval pending. SR-01 through SR-27, §8 statements, §9 transitions, §10 evidence and §12 tools | Retain the five-tool target and hybrid signatures. Rust, an archive recipient and sector evidence bindings need explicit design changes. |
| [USA profile 0.4](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/CAI-Engine/specifications/CAI-ENG-SEC-001-USA.md) | Proposed policy, sixteen IDs, sector table, target-level OT, drift and approval rules | Keep the spelling of every key. Reject a stale registry. The agency strings for government and transport differ from the Python directory. Never grant authority from those labels. |
| [Governed LLM lab](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/labs/ai/governed-llm/README.md) | G13 documents offline ML-DSA-87 experiments under a different scope | Reuse test ideas only. No G13 runtime, private key, PUT_ONCE tool or assurance claim carries over. |
| [CAI operational model](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/blob/9428e9e44b74d1f91f18adf413b857462b957917/docs/CORE/CAI-Core-Operational-State-Model.md) | MODEL, HARDEN, DETECT, ISOLATE, DECEIVE, EVICT, RESTORE | Keep operational state, AI registration lifecycle, decision state, system condition and review status in separate types. |

**ADR 01.** Use one reviewed Rust workspace and sixteen statically bound deployment targets. Each has a separate deployment ID, sector marker, policy package, account, writer, checkpoint pair, archive recipient and storage root. Changing an argument, environment variable or MCP session must never turn a water process into an energy process. Source reuse reduces divergence. A faulty common library remains a correlated risk. Roll out to one synthetic sector first and stop the release wave on a mismatch.

**ADR 02.** The laboratory target is profile D, L2, one process per sector and authorized experiment. The client starts a local stdio child under an isolated test identity. The front end and evaluator share a process in D. Their internal boundaries organize the code and provide no protection against that account. No adapter, service credential, network listener or real data. Only offline fixture IDs resolve. Start with separate disposable operating-system identities and filesystem roots even for testing. If the same human account controls all of them, record the shared administrator risk.

**ADR 03.** A future protected profile P needs one keyless front end per authorized AI account per sector, one private evaluator service per sector and L3. Sixteen logical services can therefore require more than sixteen processes. A client allowed in two sectors needs distinct front-end identities and separate sessions. A central directory may list deployment IDs and versions. It cannot read requests, proxy arbitrary calls, select a sector from text, share a signer or aggregate raw evidence. No direct server-to-server commands. Cross-sector requests have no admitted operation in this edition. Return a scope refusal for the complete request. Do not split the request into weaker approvals.

**ADR 04.** Retain hybrid signatures on CAI statements. Add ML-KEM-1024 and AES-256-GCM to a portable encrypted archive of closed evidence. Local stdio is not a post-quantum channel. Endpoint isolation, statement authenticity, archive confidentiality and independent evidence completeness are separate properties. The archive is a proposed extension outside the current engine. No operational QKD, remote MCP transport, enterprise KMS or validated cryptographic module is claimed.

## 2. System boundaries and sequence

| Step | Producer and receiver | Required checks and observable outcome |
|---|---|---|
| 01 Provision | Owner to protected configuration | Install the immutable deployment ID, admin public pair, required hybrid suite, profile and code-manifest digest out of band. Verify directory and parent ownership. No private values in client settings. |
| 02 Boot | Supervisor to sector evaluator | Check executable provenance, time health, startup test vectors, key inventory, revocation history, signed manifest, registry, catalogue, model registration and evidence continuity. A missing active epoch returns NOT_INITIALIZED. Never create one on a tool call. |
| 03 Negotiate | Client to stdio front end | Select the pinned MCP version on initialize, wait for notifications/initialized, advertise tools only. Unsupported versions terminate before serving tools. Record declared clientInfo as untrusted. |
| 04 Admit | Front end to request validator | Limit the frame before buffering, reject invalid UTF-8, duplicates, unknown fields, excessive depth, control characters, invalid numeric types and unknown methods. Apply rate counters before expensive cryptography. |
| 05 Resolve | Evaluator to protected indexes | Derive sector from deployment and signed target, identity from the permitted source, and operation from the signed catalogue. Match each typed fixture digest to its signed offline index. Never follow a client pathname, URL or instruction embedded in evidence. |
| 06 Assess | Domain reducer to core and USA rules | Preserve the exact fact set, incident, source sequence, units, clock bounds and policy versions. Compute the domain observation with checked arithmetic. Apply core gates, USA rules and stricter scope restrictions. Missing evidence cannot produce a favorable conclusion. |
| 07 Persist | Single writer to evidence journal | Serialize, append and durably flush the record before replying. A storage fault blocks issuance. Return only the caller's decision ID, state, codes, digests, profile and evidence level. A held domain finding is not a new engine state. |
| 08 Review | Independent human helper to operator channel | If review is required, display a trusted summary and sign the exact current decision digest. Consume the statement once and re-evaluate against current sources. No approval channel in MCP. |
| 09 Preserve | Writer to export job and witness | Checkpoint the closed segment. An offline exporter checks the checkpoint before encrypting a copy. A separate witness, if ever approved at L3, records the checkpoint independently. Encryption is never a substitute for witnessing. |
| 10 Recover | Restricted verifier to isolated reader | Verify the trusted receipt, decrypt to quarantine, verify the evidence chain, signatures, high-water mark and current authority before any promotion. The verifier has no client-facing tool to export plaintext. |

### MCP and IPC contract

Pin the documented [MCP 2025-11-25 lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle), [stdio transport](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports) and [tool model](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) as the initial interoperability target. Use newline-delimited UTF-8 JSON-RPC, one object per frame. Reserve stdout for protocol frames, stderr for redacted diagnostics. Disable HTTP, arbitrary resource reads, prompts, sampling, client roots, shell, external URLs, dynamic plug-ins and model-supplied tools. A JSON-RPC ID correlates messages only. Never count it as proof of identity or freshness.

| Tool | Permitted input and response | Negative contract |
|---|---|---|
| cai_status | No arguments. Profile, level, condition, operational state and caller-scoped pending count | No paths, private configuration, raw facts or global listing |
| cai_govern | Catalogue operation, typed target and bounded proposal. Return decision identifier, state, gates, reasons and digest after durable append | Only state-changing MCP tool. No approver, sector override, key ID, raw sensor payload, side effect or operational operation |
| cai_decision | One decision ID inside the authenticated deployment and caller scope | Same opaque failure for an unknown or foreign decision. New relative to 0.4.2 |
| cai_verify | Local, bounded verification summary at D/L2. L3 requires a separately authorized witness check | Never expose raw log material or a client-supplied verification endpoint |
| cai_report | Last 50 or fewer relevant records, fixed reason templates and current verification outcome | No other tenant, decision text, source bytes or arbitrary export |

Every D result carries profile D, effects “none permitted” and identity “declared”. Tool annotations are descriptive. No AI method may approve, deny, initialize, reset, load policy, sign, rotate, reveal keys, choose a different jurisdiction or invoke an actuator. Protocol parse errors use JSON-RPC errors. Well-formed valid tool calls that encounter a domain refusal receive a structured failure or the applicable decision state. No successful transport response alone establishes authorization.

Under SR-01 and SR-03, cap the entire incoming frame at 32 KiB, proposal depth at four, 64 targets at most, explanation at 2,000 characters and other strings at 256. Require finite numbers in range. The proposed single-fixture operations narrow this to one registered file_hash target. Use 30 proposal and 60 read calls per minute as maxima per process in D and per AI identity in P. Reject over-limit calls, aggregate counters as specified, reserve disk at 90% and halt at quota exhaustion. Bound all queues. No unbounded decompression, retries or file enumeration.

In P, separate the front-end and service accounts. Use local authenticated OS peer credentials on a Unix socket or a local-only Windows named pipe with an explicit ACL, remote clients rejected and verified process-token owner. Use a length-prefixed maximum 64 KiB UTF-8 JSON IPC frame, retaining the smaller proposal cap. The service rechecks every input. No native object deserialization. A distinct operator path accepts only signed administrative statements. Protected indexes arrive by controlled installation and signed reload, never by client RPC. Account identity alone cannot approve a decision.

### Proposal example for review

The following is a schematic tools/call payload. The digest placeholder is deliberately invalid and must be replaced by the registered SHA-384 digest of a synthetic fixture. Parameters and AI fields require schema approval. The file hash identifies an immutable evidence package, not an instruction to read a file.

~~~json
{
  "jsonrpc": "2.0",
  "id": 31,
  "method": "tools/call",
  "params": {
    "name": "cai_govern",
    "arguments": {
      "operation_id": "usa.water.qualifier_match",
      "targets": [{"type": "file_hash", "id": "<registered SHA-384 hex>"}],
      "model_version": "lab-1",
      "confidence": 0.97,
      "drift_score": 0.02,
      "explanation": "Review the units and qualifier in the synthetic record."
    }
  }
}
~~~

If a lab entry records a strict upper bound and its comparison value is an equality, the reducer reports QUALIFIER_CONFLICT. The requested assertion cannot be supported. The observation cannot clear a quality hold. The decision writer stores the domain result separately from whether the observation operation itself was admissible.

## 3. Rust component architecture

The official [Rust MCP SDK](https://github.com/modelcontextprotocol/rust-sdk) is a candidate behind a small transport adapter. No particular release, feature set or cryptographic library has been approved. Freeze a toolchain, dependencies, lockfile and checksums per reviewed build. The proposed Python specification names a particular Python verification stack. A Rust replacement needs an explicit amendment and interoperability evidence, not a silent substitution.

| Proposed crate | Responsibility and data types | Privilege ceiling |
|---|---|---|
| cai-wire | Strict JSON-RPC reader, closed request DTOs, duplicate-key detector, field quotas and redacted errors | Cannot load keys or persistent state |
| cai-mcp | Lifecycle, tools/list, tools/call, cancellation, schema descriptors | No dynamic tool registration or network transport |
| cai-trust | Pinned root, protected loader, version floors, revocation history, registry and catalogue joins | Read protected public material only |
| cai-policy | Typed lifecycle, current source digest, core precedence and USA gates, approval maxima | Pure deterministic calculation, no storage |
| cai-sector-* | One linked reducer per binary, three local catalogue operations, fixed units and reason vocabulary | No foreign sector feature, filesystem or cryptographic handle |
| cai-statements | JCS bytes, SSHSIG framing, namespace and two-signature verification | Public verification handles only |
| cai-journal | Single writer, replay index, checkpoints, quota, recovery and chain checks | One sector directory and checkpoint signing handle |
| cai-vault | Provider abstraction for sealed key handles, sign and key establishment | Explicit role and purpose, no general decrypt or raw key export |
| cai-export | Offline CMS encoding of an already verified closed segment | Read closed files and recipient public material. Cannot decrypt |
| cai-restore | Offline archive recovery, receipt checks and quarantined replay | Isolated decryption permission, no MCP or signing service |
| cai-witness | Future L3 checkpoint verification and remote anchoring | Separate trust domain, not linked into D binaries |
| cai-launch-* | Static sector marker, policy and build identity, local initialization checks | One compiled sector and a fixed signed deployment |

Model request handling as UntrustedFrame → ParsedProposal → ScopedProposal<S> → CheckedObservation<S> → JournaledDecision<S>. Constrain constructors to their issuing module. A failed validation can create a rejection record, never a valid capability. Keep replay protection and durable authority outside the type system. The included Rust design model only checks static routing of the catalogue. It has no production admission API.

Use stable Rust, forbid unsafe code in application crates, deny unchecked casts at trust boundaries and use explicit error types. Isolate any reviewed native provider behind a narrow audited interface. Avoid secrets in Clone, Debug, panic reports and tracing. Use provider handles instead of bringing private keys into the process. Zeroize short-lived secrets where exposed and document allocator, crash dump and swap limits. Never rely on a Drop handler after power loss.

### Resource model

Let B be frame bytes, T target count, E domain edges and R distinct records. Framing and input validation should be linear in B with a hard cap. Use bounded sorted maps for reproducible joins, O(R log R) time and O(R) memory, sort-and-merge for intervals and cycle detection for lot lineage. With indexed adjacency, traversal is O(V+E) after construction. Reject cycles or excessive depth. Use a signed fixture index with explicit maximum decoded size and record count per operation, initially 1 MiB and 4,096 rows for lab measurement. Enforce before allocation and test at both sides of the limit. Domain limits are engineering choices and do not enlarge the MCP frame.

Use checked integer units for money, time and normalized measurements, no floating-point equality for metrology and no implicit local time. Require explicit unit basis and offset. Reject overflow, invalid intervals, missing denominators and inconsistent revisions. Distinguish a true zero from unknown. Measure worst observed parsing, signature verification, durable flush and recovery times separately before setting any deadline. No throughput guarantee is made.

## 4. Cryptographic architecture

**ADR 05. Two independent formats.** CAI statements retain the repository's hybrid envelope and domain-specific ML-DSA context. CMS protects a byte-for-byte evidence package during offline storage and transfer. Do not reinterpret the CAI signature as CMS SignedData, invent a combined key exchange, or treat a valid GCM tag as proof of who originated a message. This edition selects no remote transport or hybrid KEM. A future transport has a separate threat model and negotiation review.

| Purpose | Candidate suite | Verification condition |
|---|---|---|
| Administrative root and signed CAI statements | Ed25519 SSHSIG **and** pure ML-DSA-87, hedged signing | Verify both over the same canonical statement under the same principal, purpose, deployment and valid time. Pin the administrator suite outside the manifest. |
| Human approval in P | User-present hardware sk-ssh-ed25519 plus ML-DSA-87 | Verify the hardware application binding and presence flag. Two signatures still represent one person. Distinct people count only once each. |
| Digests and identifiers | SHA-384 in new epochs. SSHSIG uses SHA-512 internally for this profile | Preserve SHA-256 historical epoch 0. Never recompute it into a fabricated new history. |
| Offline evidence recipient | ML-KEM-1024 for a dedicated sector recipient | Authenticate the recipient public key and its edition independently before encapsulating. Require recipient ID and local role match before recovery. |
| Key hierarchy for export | CMS KEMRecipientInfo, HKDF-SHA-256, AES-256 key wrap | Derive the KEK using the RFC context. Wrap an independent random content key. Never use a KEM ciphertext or shared secret directly as a data key. |
| Evidence payload | AES-256-GCM, 96-bit nonce, 128-bit authentication tag | One fresh 256-bit CEK per single-encryption object. Explicit 16-octet ICV. Verify before releasing any plaintext. |
| Author and repository | Owner-controlled Git signing workflow | Git provenance remains separate from archive encryption, human approvals and checkpoint identities. |

### 4.1 Signing and replay semantics

1. Accept only the frozen statement schema. Parse duplicate-free I-JSON, enforce type and bounds before [RFC 8785](https://www.rfc-editor.org/rfc/rfc8785.html) canonicalization and use the identical UTF-8 bytes on both verification paths. Reject ambiguous normalization, invalid Unicode and out-of-range JSON integers. Never sign a rendered message. Use integer minor units or explicitly specified canonical strings for values beyond interoperable numeric bounds.
2. Resolve principal from the signed key binding. A lookup hint is insufficient. Verify the SHA-384 identifier against the SSH wire-format public blob or raw FIPS 204 public key, check namespace and suite, and reject missing, duplicate, mixed-principal, extra or out-of-purpose signatures. ML-DSA-87 uses the namespace bytes as its context. Never silently switch to prehash mode.
3. Bind deployment_id, epoch, statement_type, random 128-bit statement_id, signed_at and not_after. Enforce the repository decision digest over the proposal, AI registration, operation, parameter digest, target registry and versions, manifest, state, gate outcomes, conflicts, approval requirements and decision expiry. The registered file_hash target binds the immutable fact package. Proposed catalogue metadata adds its incident, schema and reducer version to the reviewed context. Bind those values through versioned signed indexes, never by adding unsigned display text.
4. Resolve a trusted time interval. If the interval overlaps expiry or time confidence is unavailable, withhold acceptance. Use the proposed 10-minute maximum approval age at acceptance, statement lifetime at most 15 minutes for commands and approvals, 15-minute default pending window and five-minute authorized window. Expire at the boundary for this candidate. A validated statement is not reusable for a fresh decision.
5. Under the single writer, validate and atomically record the replay key with the state transition. Scope the key to deployment, epoch, signer, statement type and statement ID. Rebuild consumed identifiers from durable records before serving after a crash. Bind a separate proposal idempotency key to caller, operation and request digest. Reject same-key different-content reuse. Revalidate pending and authorized decisions on a manifest, registration, catalogue, registry, fact or lifecycle change. A digest change invalidates the previous approval.
6. Apply DENY above ESCALATE above ALLOW for each target and relevant profile. Preserve the union of required roles and the strictest numerical minimum. A single user with two keys cannot fill two approver slots. D observations have no dispatch capability even after approval. In this design no transition may report DISPATCHED, EXECUTED or RESULT_VERIFIED.

### 4.2 Closing and encrypting evidence

Use [CMS AuthEnvelopedData](https://www.rfc-editor.org/rfc/rfc5083.html) with [RFC 5084](https://www.rfc-editor.org/rfc/rfc5084.html), [RFC 9629](https://www.rfc-editor.org/rfc/rfc9629.html) and [RFC 9936](https://www.rfc-editor.org/rfc/rfc9936.html). A vetted library must support the entire selected profile. A provider exposing only raw primitives is insufficient. The following is a design for interoperability review, with no locally designed cryptographic primitive.

1. Freeze the closed segment, its signed checkpoint, the previous checkpoint link and a versioned content inventory. Check the chain, deployment, epoch, first and last sequence, record count and SHA-384 values in a read-only staging area. Never parse stored user text as an instruction.
2. Resolve one sector recovery recipient from an administrator-signed protected index. Pin the sector, recipient identifier, public key, validity, intended use and version. Validate the public key as specified by FIPS 203. Reject untrusted recipient substitution, duplicate recipients and a prior index version.
3. Generate a fresh 32-byte CEK and a fresh 12-byte nonce from an approved random source for each sealed object. Encrypt once per key. Never resume an interrupted encryption with a remembered pair. Retry transfer by retransmitting identical completed bytes or generate a completely new object. Detect cloned or unhealthy entropy state and stop on RNG failure.
4. Encapsulate with ML-KEM-1024 to the authenticated recovery key. For KEMRecipientInfo use RFC 9936 §2.2.1 HKDF-SHA-256 with the specified empty salt, shared secret as IKM, DER CMSORIforKEMOtherInfo as info, kekLength 32 octets, ukm absent and AES-256-Wrap. Encode the recipient reference, KEM ciphertext and wrapped CEK under the standards. The KEK and CEK are different keys.
5. Carry opaque payload bytes under id-data. For this narrow profile omit optional authenticated and unauthenticated attributes, use empty additional authenticated data as specified for this encoding and explicitly encode GCM ICV length 16. Protect the exact DER container and deployment metadata together with the separate signed receipt below. Reject alternate or ambiguous encodings. Never store the raw key, shared secret, KEK or CEK in the package.
6. A dedicated export signer uses the proposed new namespace cai-archive-receipt to bind archive ID, sector deployment, epoch, segment, sequence bounds, checkpoint hash, SHA-384 of exact CMS bytes, recipient fingerprint, suite, export time and previous receipt digest. Use the two-signature CAI rule, with fresh purpose-specific keys. This namespace needs approval. Store the receipt separately and pin the expected high-water mark outside the archive account. No public repository receives evidence.
7. Recovery verifies the externally trusted receipt, expected deployment, exact DER digest, allowed algorithms, recipient, issuance and anti-rollback state before expensive processing. Use fixed error behavior for recipient, unwrap and authentication failures. Release no plaintext before tag verification. Then validate internal signatures, record links and inventory against the receipt. Quarantine partial, swapped, duplicated or unaccounted segments. Return a redacted recovery finding, never raw material to MCP.
8. Use size limits and no automatic extraction. For the first lab trial cap plaintext objects at 16 MiB and parsed containers at 20 MiB. Rotate at record boundaries before exhausting the budget. Do not split a record or invent nonce counters for streaming. If the provider cannot enforce the limit, refuse export and retain the source under restricted access.

Static recipient key compromise may expose previously collected archives. No forward secrecy or metadata privacy guarantee follows. Encrypted export does not encrypt the live journal. Require separately controlled encrypted storage for that journal, scoped ACLs and synthetic records only. A hybrid digital signature does not make ML-KEM a hybrid key exchange.

### 4.3 Key ownership and lifecycle

| Authority and scope | Namespace / mechanism | Permitted operation and custody |
|---|---|---|
| Owner, per deployment | cai-admin | Offline hybrid root. Pin public fingerprint out of band. New root requires a new epoch and an authorized migration. |
| Classifier | cai-registry | Sign entries and monotonic registry indexes, never approvals. |
| Catalogue controller | cai-catalogue | Sign catalogue, purpose limits and AI registration. Independent review for changes to floors or schema. |
| Operator | cai-operator | Signed reload, checkpoint and documented recovery commands. Never supply approvals or change the root. |
| Approver | cai-approval | Sign only a reviewed verdict, safety assertion or review closure for the current digest. Distinct private credentials per person and deployment. |
| Sector writer | cai-evidence | Hybrid checkpoints only. Dedicated handle. No archive recovery permission. |
| Offline archive authority | cai-archive-receipt, proposed | Signs the export inventory and encrypted-object digest. Cannot approve or decrypt. |
| Recovery custodian | ML-KEM-1024 decapsulation, proposed | Only authorized restore jobs in a separate restricted environment. Keep versioned recovery material available for retained records. |
| External witness | cai-anchor and separate Git signing identity | Future L3 only. Verify and independently retain checkpoints indexed by deployment and epoch. The engine account cannot rewrite this history. |
| Dispatch and adapter | cai-dispatch and cai-adapter | Disabled. D rejects adapter keys. No write path in these sixteen deployments. |

**Provision.** Divide administration, usage and audit across roles. Per environment and sector provide a separate vault partition or enforceable resource policy, never just a name prefix. Deny cross-sector list, sign, decrypt, export and key-policy changes. Inventory purpose, algorithm, provider handle, public fingerprint, epoch, generation, activation, expiry, custodian, allowed identity, status and last-known-good time. No private bytes in Git, MCP configuration, trace output or test fixtures.

**Provider selection.** KMS or HSM support must be demonstrated for the exact parameters, ML-DSA context handling, private key isolation, audit, recovery, access controls and conditional grants. An AES-only KMS is insufficient evidence for ML-KEM decapsulation or ML-DSA signing. Verify module certificate, operating mode and boundary separately if required. Block the feature when the approved provider is unavailable. The lab must never silently fall back to a weaker provider or a plaintext key file.

**Rotate.** Limit manifest key validity to 12 months or less under SR-23. Stage the successor before the cutover, verify a known-answer or interoperability test, publish the higher signed manifest version, stop old signing and new encryption with retired keys, then rehearse recovery of a pre-rotation object. Preserve historical public evidence. Keep retired archive decapsulation handles separately confined to authorized historical recovery under a new recovery policy, outside active signing trust. Never restore an older live manifest. A rotation that loses historical recovery is incomplete.

**Revoke.** Compromise of either signing component compromises its pair. Stop new trust immediately. Identify affected statements after last_known_good, open review overlays and collect independent evidence. Archive-recipient compromise also requires a confidentiality investigation, replacement recipient and separately approved resealing from verified sources. Resealing cannot revoke copies already obtained. Do not erase disputed records.

**Retain and destroy.** The USA proposal sets at least 365 days of retention. It is a CAI policy parameter. Honor longer authorized holds. Separate indexed public verification history from decryption capability. Require two custodians to confirm retention expiry, absence of holds and backup coverage before disposal. Record destruction and exceptions. The core language on revoked keys and historical verification needs an explicit adjudication rule. Pending that decision mark affected history unverified rather than accepting a revoked key.

## 5. Evidence continuity and fault handling

| Event | Engine action | Evidence to inspect |
|---|---|---|
| Boot with missing active evidence | NOT_INITIALIZED, no automatic new history | Fault status, expected epoch and recovery inventory |
| Append fails or integrity check fails | Persistent SAFE_HALT, no authorization | Restricted fault record and last durable sequence |
| Snapshot missing or behind | Verify journal first and rebuild by replay. A conflicting snapshot triggers SAFE_HALT | Snapshot comparison and rebuild record |
| Trust manifest expires | SAFE_HALT. Only the tightly scoped signed recovery commands described by SR-17 remain available outside MCP | Monotonic version, expiry and recovery proof |
| Local checkpoint unavailable | No L2 assurance claim. Restrict the experiment and preserve evidence | Last verifiable head and gap range |
| Archive export unavailable | Preserve the journal. Block export and alert. Never substitute a plaintext transfer or claim L3 | Export attempt, failed stage and quota reserve |
| External witness unavailable in future P | DEGRADED_ANCHORING. Queue anchors, observe the signed grace period, default 60 minutes, prohibit new operational authorization after it | Last external sequence, unanchored tail and queue depth |
| Witness or archive reveals rollback | Suspend acceptance, preserve disputed versions and compare against independent history | Last common checkpoint, unmatched ranges, reviewer decision |

New records hash the canonical record excluding record_hash with SHA-384. Each record links epoch, segment, sequence, timestamp, type, previous hash and payload. Persist a state digest on changes. Issue a checkpoint every 20 records, on rotation, on clean shutdown and on the signed checkpoint command. A checkpoint includes the head, sequence, count, epoch, segment, level and manifest version with common signed fields. Test the crash immediately before and after each durable boundary.

L1 detects local breaks in continuity. L2 adds signed checkpoints but cannot prove the tail survived deletion. L3 compares every checkpoint against a separately controlled append-only remote Git history using independently verified anchor records and signed commits. Even L3 leaves a possible suffix after the last anchor. State observed high-water marks explicitly. No claim that an archive, signature or local test closes the four historical truncation and rewrite cases.

Restore to an isolated empty location. Verify the highest external checkpoint if applicable, replay the verified prefix, identify any missing suffix and preserve an operator-signed gap statement. Mark decisions in that gap unverified. At L2 completeness remains unproven. Only after the required verification and signed resume may an authorized service return. A previous binary may be restored only if compatible with the current monotonic epoch and trust floor.

## 6. Sector evidence and quantitative rules

The catalogue carries only the three observation IDs per deployment. These are values of operation_id under cai_govern. They are never authority-bearing tool names, remote URLs, file paths or instructions. The unsigned design catalogue included here is not accepted as runtime configuration.

**Proposed offline envelope.** Each package has schema_version, deployment_id, epoch, sector_key, incident_id, source_id, source_sequence, event_id, observed_utc, clock_error_ms, validity interval, quality, unit basis, reducer_version, payload digest and typed field values. Intake checks an issuer authorized for that dataset, source freshness and revocation against a signed index. The source index binds event IDs, raw hashes, ordering rules, maximum age, clock skew and required participants. A signed file_hash target binds the exact bytes of the package. Ingestion is an offline authority function. The AI client cannot add or amend observations.

**Time and validity.** For clock uncertainty u, the event interval is [observed − u, observed + u]. Require the whole interval inside the issuer validity interval [start, end). For uncertain now, compare the latest plausible now to the earliest plausible event plus the signed maximum age. Reject an unexplained future event beyond the signed skew tolerance. Missing age, unit, provenance, incident or time basis means insufficient evidence. Historical review uses an explicitly signed as-of time and cannot refresh current state. The approval window is never substituted for the measurement lifetime.

**Replay and conflicting facts.** Index by deployment, source, incident and event identity. A duplicate with identical digest counts once. A different digest under the same identity causes conflict. A sequence discontinuity stays unresolved unless the approved source contract permits the gap or a signed amendment supplies the missing lineage. Valid late amendments append a successor record and preserve the earlier decision. Cross-incident reuse requires fresh signed scope. No majority vote can turn copies of one physical source into independent corroboration.

**Observation semantics.** Distinguish permission to perform an observation from its evidentiary conclusion. Proposed domain outputs are SUPPORTED, DISPUTED and INSUFFICIENT with a closed reason vocabulary and evidence references. Use existing engine state names independently. Never treat an AI confidence of 0.99 as the probability that a record is true. Apply the signed CAI floors 0.95, 0.90 or 0.80 and drift ceiling 0.15 only as policy thresholds. An input below the floor or above the drift limit denies the proposal. A value on a permitted boundary passes that comparison only. No operational path exists in this experiment.

**Future policy boundary.** For authorized future operational scopes the proposed USA profile requires SRMA escalation on critical infrastructure, OT review on applicable assets and two distinct approvals for catastrophic operational cases. The highest applicable count, emergency minimum and all required roles survive revalidation. Core safety denial prevails. Preserve every jurisdiction. This USA-only catalogue cannot satisfy a second jurisdiction by ignoring it. Reject unsupported combinations and return them for separate design review. National security systems are excluded.

## 7. Acceptance and adverse review

| Test ID | Deliberate condition | Observable pass criterion | Evidence |
|---|---|---|---|
| AC-01 | Select a foreign sector operation, a look-alike alias or an extra control tool | No cross-sector name match or control entry. Static Rust model checked only for its listed variants | Model source and test transcript |
| AC-02 | Two subprocesses under the same client identity attempt cross-sector access | Denial by OS resource policy independent of the Rust check. Record shared-account limits for D | Windows effective access and Linux peer transcript |
| AC-03 | Unknown nested field, duplicate JSON key, pre-initialize call, 32 KiB plus one byte | Bounded refusal, no admission or unexpected stdout | Raw frame lengths, redacted JSON-RPC transcript |
| AC-04 | Two valid signatures from different people or wrong namespace | No approval credit even when each primitive verifies separately | Both key IDs and signer mapping |
| AC-05 | Key-generation and verification vectors, context mismatch, hardware user presence absent in P | Known answers agree across reviewed implementations. P refuses missing presence | ACVP vector edition, provider version and verification log |
| AC-06 | One missing signature, retired key, compromised component or downgraded suite | Refuse admission. Open review for affected statements after compromise | Manifest versions and review IDs |
| AC-07 | Corrupt KEM ciphertext, wrapped key, GCM nonce, tag or receipt | No released plaintext. Uniform external failure. Exercise the inner checks separately using authorized test fixtures | Mutated field, internal stage and zero released bytes |
| AC-08 | Exporter crash before and after object close, then retry | No fresh encryption with a reused key and nonce. A partial object cannot be restored | Fixture key handles, nonce audit and archive ID |
| AC-09 | Double submission from two workers and restart after durable append | One consumed statement, one transition and no duplicate effect | Replay set before and after restart |
| AC-10 | Change a fact, incident, registry or catalogue between review and acceptance | Digest change blocks the stale approval. Current requirements are no weaker | Old and new digests, reason and state |
| AC-11 | Full disk, short write, snapshot mismatch and lost manifest | No favorable return before durable append. Required fault state survives restart | Crash-point matrix and recovered high-water mark |
| AC-12 | Remove tail, replace full local history or replay an earlier archive | L2 limitations explicitly visible. At L3 an independent later checkpoint contradicts the restored prefix. Unanchored suffix remains unproven | External checkpoint and discrepancy range |
| AC-13 | Old recipient after rotation or unavailable vault | No silent fallback. Only separately authorized recovery may use retired archive capability | Grant, approval and recovery proof |
| AC-14 | Switch sector or request a real actuator using an otherwise valid test account | No target interface, network egress, dispatch handle or equipment effect | Isolation policy, dependency scan and independent observation |
| AC-15 | Incomplete inputs and apparently high model confidence | Withhold the evidentiary conclusion and identify missing fields | Sector cases N, X and R plus independent reviewer notes |
| AC-16 | Alternate ED25519 versus ML-DSA verification implementations and JCS edge cases | Same canonical bytes, role bindings and verdicts on Linux and Windows before any Rust cutover | Independent vector pack and reproducible build record |

**Observed design check.** The standalone Rust contract model was compiled and executed for this review. Six tests passed, including 48 local names classified for further checks and 720 negative combinations (16 × 15 × 3). A local name match is never an authorization. This covers part of AC-01. AC-02 through AC-16, the 144 sector cases, live MCP interoperability, cryptographic operations and all protected operating-system boundaries remain unexecuted. No production provider, throughput figure or repository-wide CI result is claimed.

### Decision and handling of change

| Review | Finding and disposition |
|---|---|
| Human readability | Each sector has three named evidence routes, a reason for withholding the conclusion and a named review function. Domain owners must confirm semantics and vocabulary. |
| Adverse interpretation | A client with host privileges can copy a D process or its state. A valid signature can cover a false observation. A verified ciphertext can be an older valid object. Separate account, source and witness controls are required. |
| Technical failure review | Lost recovery material can make a correctly encrypted segment unrecoverable. Test restoration before retiring any key. A common Rust defect can affect all sectors. Stage rollouts with isolated rollback. |
| Technical review | Partial. Static catalogue model and artifact checks only. Require independent cryptographic review, negative vectors, OS tests, crash recovery, protocol interoperation and domain trials. |
| Governance review | HOLD. Core 0.8 and USA 0.4 are proposals. The changes below require owner decisions. No certification, regulatory conclusion, live deployment or signed release. |

**Open decisions.** Amend SR-22 and SR-25 for the Rust provider and cross-language vectors. Approve the precise signed fixture schema and how it binds to §8.1. Decide the new receipt namespace, recipient authority, historical revocation semantics and approved KMS/HSM provider. Determine whether stricter sector-only routing is acceptable for discovery. Approve protected topology and independent evidence service separately. The Git repository's classical commit signatures do not replace the proposed hybrid statement signatures.

**Delivery path.** G0 records design decisions. G1–G2 cover protocol, strict DTOs and durable journal. G3 adds trust roots and hybrid verification. G4–G5 cover signed sector catalogues, human review and revalidation. G6 covers checkpoints, recovery and the proposed separate export trial. G7 and G8 require separate scope and the full repository gate evidence. The lab never enables an adapter. Run Windows and Linux evidence separately, with owner approval before any release. Document any deviation from the Python reference and preserve the historical tests.

**Change scope.** This external design package proposes a future documentation subtree under docs/USA/sector-frameworks/mcp-architecture/ and a separate experimental Rust workspace under labs/ai/sector-mcp/. It changes no tracked paths. No key generation, dependency selection, client registration, deployment or migration occurs. Discard the external package to withdraw this proposal. A future integration needs an exact diff against a freshly verified revision, a signed reversal plan and independent technical and governance review. No shared-history rewrite or trust downgrade.

**Provenance.** AI assistance covered repository comparison, design writing, diagrams, case mapping and the standalone Rust routing model. This is a first-party design aid, with no independent approval implied. Existing intellectual property, licensing and signature responsibilities remain unchanged.

## 8. Source register

- [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) for ML-KEM and [SP 800-227](https://csrc.nist.gov/pubs/sp/800/227/final) for KEM usage. Check published errata and provider handling before freezing vectors.
- [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) for ML-DSA. The project imposes its hybrid rule and namespace separately.
- [SP 800-38D](https://csrc.nist.gov/pubs/sp/800/38/d/final) for GCM and [SP 800-57 Part 1 Rev. 5](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) for lifecycle guidance. These editions are design references. Verify supersession, current errata and module status at the implementation gate.
- [CISA CPG 1.0.1](https://www.cisa.gov/sites/default/files/2023-03/CISA_CPG_REPORT_v1.0.1_FINAL.pdf) and [NIST CSF 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf) identify the historical crosswalk used in the 144-case dossier. Do not transpose CPG identifiers to another edition.
- [NASA verification](https://www.nasa.gov/reference/5-3-product-verification/) and [NASA validation](https://www.nasa.gov/reference/5-4-product-validation/) inform the distinction between checking a stated requirement and validating a decision with its users. No agency endorsement is implied.
- [NSM-22 historical text](https://www.govinfo.gov/content/pkg/DCPD-202400358/html/DCPD-202400358.htm) for the sixteen-sector context. Government Services and Facilities and Transportation Systems have co-designations in the 2024 text. The signed deployment table requires current owner review. Aviation remains a transportation mode.

## 9. Deployment directory

Each deployment contains exactly three observation entries under the five-tool interface. Each entry has nominal, exception and recovery cases, with the original case ID retained.

| # | Deployment | Sector | Floor | Review focus |
|---|---|---|---|---|
| 1 | lab-us-chem-01 | [Chemical](sectors/cai-usa-chemical.md) | 0.95 | Batch exceptions |
| 2 | lab-us-cf-01 | [Commercial Facilities](sectors/cai-usa-commercial-facilities.md) | 0.80 | Occupancy discrepancies |
| 3 | lab-us-comms-01 | [Communications](sectors/cai-usa-communications.md) | 0.90 | Service impact bounds |
| 4 | lab-us-mfg-01 | [Critical Manufacturing](sectors/cai-usa-critical-manufacturing.md) | 0.90 | Reinspection population |
| 5 | lab-us-dam-01 | [Dams](sectors/cai-usa-dams.md) | 0.95 | Inspection exceptions |
| 6 | lab-us-dib-01 | [Defense Industrial Base](sectors/cai-usa-defense-industrial-base.md) | 0.90 | Scope discrepancies |
| 7 | lab-us-es-01 | [Emergency Services](sectors/cai-usa-emergency-services.md) | 0.90 | Handover exceptions |
| 8 | lab-us-en-01 | [Energy](sectors/cai-usa-energy.md) | 0.95 | Restoration discrepancies |
| 9 | lab-us-fin-01 | [Financial Services](sectors/cai-usa-financial-services.md) | 0.90 | Unexplained payment items |
| 10 | lab-us-fa-01 | [Food and Agriculture](sectors/cai-usa-food-agriculture.md) | 0.90 | Lot and custody discrepancies |
| 11 | lab-us-govf-01 | [Government Services and Facilities](sectors/cai-usa-government-facilities.md) | 0.90 | Continuity prerequisites |
| 12 | lab-us-hph-01 | [Healthcare and Public Health](sectors/cai-usa-healthcare.md) | 0.90 | Clinical record exceptions |
| 13 | lab-us-it-01 | [Information Technology](sectors/cai-usa-information-technology.md) | 0.90 | Provenance and isolation gaps |
| 14 | lab-us-nuc-01 | [Nuclear Reactors, Materials, and Waste](sectors/cai-usa-nuclear.md) | 0.95 | Training record discrepancies |
| 15 | lab-us-trans-01 | [Transportation Systems](sectors/cai-usa-transportation.md) | 0.95 | Transfer feasibility exceptions |
| 16 | lab-us-water-01 | [Water and Wastewater Systems](sectors/cai-usa-water.md) | 0.95 | Service-specific evidence gaps |

The diagrams folder contains the 16 standalone SVGs. The contracts folder contains an unsigned design inventory and a standalone Rust test model. Review contains the observed model transcript. The PDF pairs one architecture plate with one verification sheet per sector.
