# PR 5 review and repository audit

**CHG-CAI-PR5-002 · 14 December 2026 · Laboratory candidate · HOLD**

Owner and decision authority — Antonio José Socorro Marín. This is an AI-assisted engineering review. Independent technical review, governance acceptance and owner signature on this update are pending at preparation. Keep the pull request open for review. Do not merge or authorize deployment from this record.

## Review target and outcome

[PR 5](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/pull/5) was open against main at `9428e9e44b74d1f91f18adf413b857462b957917`. The reviewed head was `7c88540e6e16c7692b844315db0bcce2a6feafbe` on `review/chg-cai-usa16-mcp-pqc-001`. The original change contained 67 files. [Seven successful jobs](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/actions/runs/49195722265) covered Python lint and six OS and Python combinations. They did not build Rust. No independent PR review was recorded at inspection. This candidate needs a new CI run tied to the new head.

### Findings for reviewers

| Priority | Evidence and risk | Disposition in this change | Acceptance still needed |
|---|---|---|---|
| High | Green engine CI did not exercise the sector router, cryptography or case mappings. A broken lab could pass. | Proposed separate Ubuntu CI job for catalogue checks, both manifests, six routing tests and frozen Rust tests in debug and release. | Inspect CI on the signed update. Verify the new check is required under effective rules. |
| High | Sector descriptions called a design catalogue signed. A reader could infer runtime authority. | All 16 endpoint sheets now state the proposed trust conditions. The checker rejects a changed design scope or effects flag. | Demonstrate independently provisioned identity, signed policy, expiry and revocation before integration. |
| High | A local hash chain can verify after deletion of a suffix or total reconstruction. | Preserve four strict expected failures. No new external witness or authenticity claim. | Retrieve a trusted latest checkpoint independently. Test loss of 1, 2 and 4 records, rewrite, unavailable witness, restart and recovery. |
| Medium | The government and transport registry labels omitted joint agencies in the named source snapshot. | Align registry, profile references, catalogue and tests to the April 2024 designations. Preserve sector keys, consequence, OT flags, thresholds and lifecycle. | Review downstream consumers comparing display labels. Check later authority before current use. |
| Medium | Five G10/G11/G13 verification CSV files changed bytes on LF checkouts. | Define package line endings in labs/ai/.gitattributes. The existing 75 historical digests now reproduce on a clean checkout. | Repeat on native Windows. A pre-existing checkout may retain earlier line endings. Never rewrite historical manifests to hide drift. |
| Medium | Narrative examples could diverge from deployment, operation, exception and evidence definitions. | Cross-link the 16 profiles, 16 endpoint sheets, 16 existing SVGs and 32 engine examples. Check 48 requirements and record 144 synthetic observations. | Perform the 144 original exercises with qualified reviewers, actual records and independent adjudication. |
| Medium | An older engine summary mixed different baselines and xfail counts. | Current entry points distinguish the engine snapshot from proposals and separate lab results. | Keep dated reviews tied to their original commits. Avoid transferring results between branches. |

The agency reference is the [US Government Publishing Office text of NSM-22, designated sectors and SRMAs](https://www.govinfo.gov/content/pkg/DCPD-202400358/html/DCPD-202400358.htm). It lists DHS with GSA for Government Services and Facilities and DHS with DOT for Transportation Systems. The display values are historical labels for the model. Proposed component descriptions in the specification remain subject to separate reconciliation. No 2026 legal standing or authorization is inferred.

## Technical audit

The original tree inventory covered all 574 tracked paths. Checks included SHA-256, case collisions, UTF-8 where applicable, conflict and private key markers, relative inline Markdown file destinations outside code fences, JSON duplicate keys, Python ASTs, YAML and TOML syntax, table widths and SVG XML including active reference checks. The original PDF has 34 pages. Eight tracked PowerShell files passed parser inspection under PowerShell 7. File inspection does not establish semantic correctness, absence of secrets, link availability outside the repository or the correctness of diagrams. No Windows execution, production traffic, operational data, KMS calls or infrastructure changes were part of this review.

| Local check | Observed on Linux | Interpretation |
|---|---|---|
| Engine, Python 3.12 | Ruff and compileall passed. Pytest reported 716 passed, 4 xfailed. | The four failures remain open. |
| Offline G13 | 413 passed with 22 of 22 inherited source and test hashes matching. | Separate laboratory, no live IdP, firewall or MCP transport. |
| Routing, Rust 1.100.1 | 6 passed | Design classifier only. |
| Rust primitive exercise | Formatting passed. 11 passed in debug and the same 11 in release with frozen dependencies. | Local primitive tests do not demonstrate an interoperable protocol, validated module or protected key custody. |
| Sector reference checks | 16 profiles, 32 examples, 48 operations, 144 synthetic checks passed | One selected invariant per stage. Every original domain row retains NOT RUN. |
| Package reproduction | 75 G13 entries and 51 sector lab entries matched on fresh checkout | Digests need a trusted reference. Git signatures cover the tree, not the authority of a running service. |

See the [procedure](../labs/ai/sector-mcp/review/VERIFICATION.md), [per-sector evidence index](../docs/USA/sector-frameworks/README.md) and [reference observations](../labs/ai/sector-mcp/review/observations.csv). A false value in an exception row can be the expected observation. Recovery is evaluated separately. Reject a missing operation, duplicate sector identity, mismatched exception code, changed result or orphan case. The calculation exercises are separate from CAI engine execution. The Rust interfaces remain laboratory components. No sixteen live MCP services are claimed.

### Regression and dependency review

The new job uses read-only contents, disables checkout credential persistence and keeps the existing action pins. It obtains a fixed Rust toolchain and locked crates on the hosted runner before frozen builds. Review those external fetches before accepting the workflow. No dependencies are installed by the owner publication script. Future work includes independent dependency advisory review, toolchain provenance, target-platform tests and an explicit update process for the pinned versions. The current engine CI checks exact totals. Four different failures could have the same count, so compare node IDs as well.

## Governance audit and outstanding decisions

| Prior finding | Remaining evidence or decision |
|---|---|
| H-01 | The owner Git signature does not authenticate runtime approvers. Require a verified identity bound to action, state, expiry and revocation. |
| H-02 and H-05 | Keep the four evidence failures visible. Require external checkpoint retention and recovery tests. |
| H-03 | Existing expiry and freshness checks need an incident-specific link between accepted observations and each dependent decision, including replay handling. |
| H-04 and H-06 | Verify service isolation, target-side enforcement, denied alternate paths and key separation outside the client. The offline classifier cannot establish these properties. |
| H-07 | The complete key set and examples are checked. Missing context oversight and sector-specific operational adequacy require separate evidence. |
| H-08 and H-09 | Pin the PR and CI run for review. A main badge alone cannot establish this head's result. A cross-version compatibility qualification remains open. |
| H-10 | Mapping to a framework establishes a reference. Require independent applicability review, written permission as applicable and deployment qualification before any change of use. |

Check effective branch rules, bypass permissions, required reviewers, private reporting channel and monitored ownership separately. The presence of a policy file is insufficient. No change to CORE, EU, legal, original policy, archived audits or frozen sector definitions is proposed. Earlier unmerged branches, local-only files and untracked evidence are outside this Git snapshot. Their contents cannot be counted as delivered by this update.

## Change control and rollback

The owner requested the review, corrections and publication on the review branch. AI assisted with inventory, analysis, edits, synthetic calculations, testing and preparation of the publication script. The owner retains the signing key. This record does not supply human approval. No prior authorship or approval is inferred.

Scope includes the root and implementation READMEs, the engine USA registry and two tests, the engine workflow, this audit, the sector-frameworks index and 16 applications, the AI lab attributes, and the sector lab README, catalogue, 16 endpoint sheets, verification material and digests. Compare the exact binary-capable patch and per-file SHA-256 inventory before signing. The tree must have the reviewed head as its only parent. The commit identifier is assigned on signing and must be confirmed against the remote PR head.

Before merge, an owner can withdraw the proposal or sign a reverting commit against this update on a clean review branch. Preserve the original history. Re-run the engine, G13, sector checks and both Rust builds on the resulting tree. An unexpected head, hash mismatch, missing check, conflicting scope or missing independent review keeps the release on HOLD.
