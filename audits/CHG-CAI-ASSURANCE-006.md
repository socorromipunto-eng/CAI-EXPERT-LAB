# CHG-CAI-ASSURANCE-006 — reference context and signed approval

**Status:** proposed candidate / HOLD. **Owner:** Antonio José Socorro Marín.
**Baseline:** `8b2aa3d09d8aa4a369357d93c257f2c061194e35`, tree `a1da2e423443792e3876d1f4df449747e5355272`.
**Scope:** A01 and the first laboratory increment for A02 of the 2026-12-14 audit. No main update, production deployment, sector profile redesign, independently anchored log or hybrid signature claim.

## Architecture before implementation

The authoritative design is [CORE security specification](../CAI-Engine/specifications/CAI-ENG-SEC-001-Core.md) SR-10, SR-14, SR-22, SR-23, SR-25 and [USA profile](../CAI-Engine/specifications/CAI-ENG-SEC-001-USA.md) sections 6–7. This change is deliberately smaller than G3/G4/G5 in that design. It implements a reference-only classical signature gate, not the full signed registry, RFC 8785 wire envelope, operator authorization or profile P. No existing approved policy is replaced.

- R006-01: Unresolved USA sector is UNCLASSIFIED, including a caller-supplied "none". No client string establishes NON_CRITICAL. A plain observation may be recorded at the core floor; safety/essential service or other high-impact declarations and non-observation actions with unknown scope must be denied. Declared drift above the existing limit denies all USA observations/actions. Known sector rules are unchanged. The signed registry needed for genuine non-critical classification is deferred.
- R006-02: Both approve and deny require an Ed25519 SSHSIG in the separate namespace `cai-approval`, SHA-512 message hash; signature verification in process. No unsigned name fallback. Missing or invalid provider, trust registry, signature or validity denies.
- R006-03: A new runtime pins a digest of an externally supplied, explicitly provisioned public-key registry in its initialization record and has a random runtime ID. Each request binds runtime ID, registry digest, pending proposal digest, current state/facts revision, verdict, reason, freshness and 128-bit statement ID. The authority is derived from the verified pinned key, not a supplied name.
- R006-04: The writer lock covers verification, revalidation and durable acceptance. Rejected statements never authorize; pending consumption is journaled before any completion record. Accepted IDs cannot be reused in that runtime. No automatic migration or silent legacy compatibility.
- R006-05: A changed/missing registry fails closed. Static expired/revoked keys and role/scope mismatches are rejected. For rotation or revocation of an active fixture key, stop the old runtime, withdraw its registry from trusted access, archive its records, initialize a new runtime under a new registry and resubmit. No live rotation, compromise review, external rollback protection or authorization of alternate entry points is claimed.

## Threat boundary

Only synthetic, disposable, offline laboratory data. The registry and Python process are trusted local inputs, protected by owner-managed OS permissions; no other client may control process launch, private signing key or registry. Approval keys are separate from Git keys. A privileged writer can alter both local log and trust configuration; A03/A05 remain release blockers. An asymmetric signature proves possession of a registered key, not human presence or legal authority. No actual key or private credential will be committed. The current engine has no external action dispatch.

## Design choices requiring review

A conservative local observation rule is used instead of inventing a trusted sector registry. No threshold for a known sector changes. The existing core confidence floor applies to unclassified observations. The current declared drift limit is extended to unclassified observations per USA-SR-05. Non-observation on unclassified USA scope is blocked, not escalated into a potentially authorizable decision. Historical reports remain unchanged.

This reference-only statement is a domain-specific, deterministic JSON byte contract, not an implementation of full RFC 8785 or the proposed 0.5.0 envelope. Provider choice: installed Python cryptography Ed25519, optional secure dependency; no custom cryptographic primitive or external verifier. OpenSSH protocol: https://github.com/openssh/openssh-portable/blob/master/PROTOCOL.sshsig. NIST SP 800-63B-4 (July 2025), https://csrc.nist.gov/pubs/sp/800/63/B/4/final, informs lifecycle and replay concerns, not an AAL claim. No normative/legal determination has been introduced.

## Verification and change control

Work prepared in an isolated export of signed baseline, not the owner checkout. Review exact patch, guard baseline SHA/tree and paths, execute tests in a new worktree, record exact tree and results. Rollback before publication by retaining/removing only the disposable worktree; never reset main or overwrite historical logs. After publication use an owner-approved signed revert through review if required. No commit or push is authorized by preparation. AI assistance: analysis, proposed architecture, implementation, tests and self-review by ChatGPT; independent and owner governance acceptance pending.

## Verification evidence and disposition

| Requirement | Verification on isolated Linux candidate | Disposition |
|---|---|---|
| R006-01 (A01) | 3 new test methods, with missing/unknown/none, high-impact fields and threshold subcases; 32 existing sector fixtures reproduced exact outcome and gate list | PASS_SCOPED; full matrix and verified applicability remain pending |
| R006-02–05 (A02) | 15 new approval test methods, including authentic signature, tampered signature, unregistered/revoked/expired/out-of-scope key, wrong namespace, duplicate/modified/noncanonical statement, cross-runtime and same-runtime replay, fact changes, missing provider and CLI round trip | PASS_LAB; independent trust and operational identity remain OPEN |
| SSH interoperability | Disposable OpenSSH Ed25519 key, ssh-keygen -Y sign using namespace cai-approval, actual in-process signature verification | PASS_LAB (Linux) |
| Documentation and sector regression | Repository navigation and interface checker; 3 tooling unit tests; 16 profiles, 48 inline figures, 32 examples, 48 operation mappings and 144 fixed synthetic checks | PASS_SCOPED; 144 domain cases NOT RUN |
| Full regression and quality gates | Python compilation passed. Actual pytest and Ruff unavailable in this isolated execution environment. Existing 716 passing cases plus 18 new methods target 734 passing and exactly 4 existing strict xfails. CI and owner runner must verify actual result and xfail identities | NOT RUN (full pytest/Ruff); Windows and CI NOT RUN |

No test outcomes have been fabricated. The count above is a target, not
a reported pytest result. The JUnit checker was tested on synthetic XML
only, including a deliberately wrong xfail identity. Git whitespace checks
and exact patch/tree reconstruction are separate delivery checks. No
cryptography package download, Windows execution, external service request,
live MCP deployment or independent domain trial was needed for these tests.

## Review and residual risk

- Human readability: the [local signing procedure](../CAI-Engine/implementation/APPROVAL-LAB.md)
  explains exact bytes, full pending-record review, key custody and the
  visible break from name-only approvals. Demos stop at pending.
- Devil's advocate: a valid signature can still be made by compromised key
  custody, an untrusted registry administrator or a non-human signer. The
  canonical byte contract is not a full standardized wire envelope;
  provider packages are version pinned, not a complete reviewed hash lock.
  A caller may lie about sector labels and risk flags. No verified
  classification source is implemented. The local clock is trusted.
- Technical destruction: adversarial synthetic tests reject mutation,
  mismatch, replay and lifecycle changes, with no external target. Fault
  injection at all storage cut points and hostile local process isolation
  remain untested. The shared writer lock now also spans governed
  evaluation and disposition to avoid a competing lifecycle update
  between the two.
- A03 local evidence truncation/forgery remains OPEN; A04 incident and
  authenticated telemetry binding remains OPEN; A05 secure MCP enforcement
  remains DESIGN ONLY. The Ed25519 lab signature does not complete
  the hybrid ML-DSA-87 profile. No Rust cryptographic source or sector
  diagram changes are in this candidate.
- Legacy runtimes retain their evidence but cannot complete a pending
  decision with an unsigned label, nor can they silently migrate to the
  new registry. Do not edit logs or backfill an identity claim.

**Decision:** candidate only, pending owner review, test matrix, independent
technical acceptance and explicit change authorization. Operational HOLD
is unchanged. All changes to lifecycle and security semantics are
reference-engine changes; the frozen framework remains unchanged.
