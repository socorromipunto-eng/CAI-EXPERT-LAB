# CHG-CAI-SEMANTIC-001 — Controlled semantic reconciliation

**Record date:** 2026-12-16  
**Project owner:** Antonio José Socorro Marín  
**Repository:** socorromipunto-eng/CAI-EXPERT-LAB  
**Category:** Corrective documentation and provenance clarification; no operational behavior change.  
**Status:** HOLD — owner directed registration and upload; remote branch creation was rejected. Local registration only; NOT published to GitHub.

## Authorization and scope

The project owner directed registration and immediate upload in the conversation after presentation of the exact 23-file patch and its applicable/reversible validation. This records the user's direction, not an independently authenticated signature or independent review. The approved operational intent is publication of the corrective candidate for review, not direct modification of main or operational deployment. The GitHub integration does not have the required write permission.

## Verified baseline

- Main: `88e834b6d28f2f5c6df805bb81ce93cb2280692c`
- Tree: `c7d40b791d028114cc5f19f70db74ca94a27b3af`
- Main signature: verified by GitHub.
- Proposed branch: `review/chg-cai-semantic-001-20261216`.
- Previous validation: 8/8 checks for the merged baseline, 734 passing tests and four strict XFAIL per Python environment. No new candidate CI has run.

## Evidence and immutable scope

The following files accompany this change record as separately retained evidence. The baseline and published patch are unchanged.

| Artifact | SHA-256 |
|---|---|
| `CAI-SEMANTIC-CORRECTIVE-2026-12-16.patch` | `d93946c216996869afea4fe63363ffd281b9d9cf98d37ff008203dbb4eba954b` |
| `CAI-SEMANTIC-CORRECTIVE-AUDIT-2026-12-16.md` | `d383811a5bff6874da0fdef9cb2fbf6fadcc41c9360ba0f2970205fd65fdfa6e` |
| `CAI-SEMANTIC-EVIDENCE-REGISTER-2026-12-16.md` | `60269f567ddb739eb56dc69ac27edd0c3b2df8263486c687e588b0b19d9d36b4` |

### Exact 23 affected paths

- `CAI-Engine/CAI-Engine-Component-Responsibilities.md`
- `CAI-Engine/CAI-Engine-Evidence-and-Audit-Model.md`
- `CAI-Engine/CAI-Engine-Orchestration-and-Action-Execution.md`
- `CAI-Engine/CAI-Engine-Policy-and-Governance-Enforcement.md`
- `CAI-Engine/CAI-Engine-Safety-Gates-and-Human-Oversight.md`
- `CAI-Engine/CAI-Engine-State-Machine-Execution.md`
- `CAI-Engine/CAI-Engine-Telemetry-Ingest-and-Validation.md`
- `README.md`
- `docs/README.md`
- `docs/REPOSITORY-STATUS.md`
- `docs/USA/CAI-USA-NIST-Map.md`
- `docs/USA/README.md`
- `docs/USA/sector-frameworks/CAI-USA-Chemical-Framework-Application.md`
- `docs/USA/sector-frameworks/CAI-USA-Commercial-Facilities-Framework-Application.md`
- `docs/USA/sector-frameworks/CAI-USA-Communications-Framework-Application.md`
- `docs/USA/sector-frameworks/CAI-USA-Critical-Manufacturing-Framework-Application.md`
- `docs/USA/sector-frameworks/CAI-USA-Dams-Framework-Application.md`
- `docs/USA/sector-frameworks/CAI-USA-Defense-Industrial-Base-Framework-Application.md`
- `docs/USA/sector-frameworks/CAI-USA-Emergency-Services-Framework-Application.md`
- `docs/USA/sector-frameworks/CAI-USA-Energy-Framework-Application.md`
- `docs/USA/sector-frameworks/CAI-USA-Financial-Services-Framework-Application.md`
- `docs/USA/sector-frameworks/CAI-USA-Food-and-Agriculture-Framework-Application.md`
- `labs/ai/sector-mcp/review/compare_rust.py`

The record itself is a separately prepared governance artifact. Its proposed repository destination is `audits/CHG-CAI-SEMANTIC-001.md` and it is not one of the 23 patch paths. No historical frozen Core, USA overlay, EU, legal, runtime logic, tests, or dependencies are changed by the patch.

## Technical and governance dispositions

- Technical preimage hash validation: 23/23 PASS.
- Patch forward check, application, postimage comparison, reverse check and exact rollback: PASS on isolated copies.
- Human readability, Devil's Advocate and Technical Destruction: AI-assisted review of the candidate and boundary limitations, not independent IV&V.
- No production, deployment, compliance, or domain qualification claim.
- The four strict XFAIL cases and all residual operational limitations remain open, as do independent review, 144 field/domain trials, and candidate CI.
- Proposed rollback before commit: reverse the exact patch only after context check; after publication, use a separately authorized evidence-preserving revert. Never rewrite history.
- AI assistance: automated corpus screening, targeted semantic review, draft patch, and evidence records. Human review and independent adjudication remain required.

## Publication and CI follow-up — 2026-12-17

The owner-operated signed review branch was published and verified:

- Branch: `review/chg-cai-semantic-001-20261216`.
- PR: #7; candidate commit `692975b2fa56065340c122c5f889c2b34b7464b2`.
- Parent is baseline `88e834b6d28f2f5c6df805bb81ce93cb2280692c`; `main` remained unchanged at that baseline during publication.
- GitHub verified the candidate's ED25519 signature. The 24-file PR scope matched the authorized correction and its change record.
- First PR workflow run 39 (ID `49947104915`): lint and all six Python OS/version checks succeeded. The sector-reference/Rust job failed in `labs/ai/sector-mcp/review/check.py:193-198` because the PR changed ten application-profile documents but left their candidate SHA-256 entries in `review/sector-profile-hashes.tsv` stale. Execution stopped before the Rust exercises.
- The job also verifies `labs/ai/sector-mcp/SHA256SUMS.txt`; the changed `review/compare_rust.py` and updated `review/sector-profile-hashes.tsv` require refreshed entries there.
- Corrective scope: update those two manifests and this change record only. New manifest values are calculated from the exact published candidate files. No application, design, code, test, policy or scope change is required for this CI defect.
- Corrective commit and rerun status: pending. No new CI pass, independent review, merge or deployment is claimed.

## Remaining release gate

After the manifest correction is signed and pushed to the same review branch, confirm a new run passes all eight required checks, including the sector reference/hash checks and Rust exercises, while retaining the four strict XFAIL cases. Independent review and separate explicit owner merge authorization remain required.

**Disposition: HOLD — CI correction and independent review pending. No merge authorized.**
