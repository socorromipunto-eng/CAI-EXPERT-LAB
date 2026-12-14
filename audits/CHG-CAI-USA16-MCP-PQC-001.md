# CHG-CAI-USA16-MCP-PQC-001 | Sector documentation and Rust routing review

**Owner** — Antonio José Socorro Marín

**Decision** — HOLD for operational use, assurance and release

**Source revision** — `9428e9e44b74d1f91f18adf413b857462b957917`

## Scope and authority

The owner requested local and GitHub publication of the completed work on a review branch. The owner signs Git commits. The decision to merge, enable executable services, amend security requirements, deploy or release remains separate. This record describes the candidate prior to signature. Use the enclosing signed commit and subsequent CI results for publication evidence.

- CHG-CAI-USA-SECTOR-DEPTH-001 updates the [USA framework index](../docs/USA/sector-frameworks/README.md) and 16 application profiles. [Before and after hashes](../labs/ai/sector-mcp/review/sector-profile-hashes.tsv) identify the exact paths.
- CHG-CAI-MCP-PQC-016 includes the [architecture dossier](../labs/ai/sector-mcp/README.md), [34-page atlas](../labs/ai/sector-mcp/CAI-MCP-16-Technical-Atlas.pdf), 16 SVG diagrams, 16 Markdown designs, [catalogue](../labs/ai/sector-mcp/contracts/sector-catalogue.json), [144 proposed cases](../labs/ai/sector-mcp/review/sector-cases.csv), Rust contract model and design review material. [Repository package hashes](../labs/ai/sector-mcp/SHA256SUMS.txt) cover 39 payload files. The CSV uses LF and the test transcript loses one empty final line. The scoped attributes keep the PDF binary and stabilize text across checkouts. The new profile hash table is a separate integration record.
- The dossier's external-package status describes the earlier design snapshot. This change places that snapshot under labs/ai/sector-mcp and preserves its provenance. The previous design ZIP had SHA-256 `9f8c6de78dd959b1d6b5f55c270c3fb8e77bc9534a67e58b24a57f889f3549e3`. The 48 operation names are proposals. The 144 domain cases are NOT RUN. The design snapshot has a separate [in-memory cryptographic exercise](CHG-CAI-CRYPTO-LAB-001.md) alongside it. No private keys, server binaries or credentials are included.
- The Python engine, frozen profiles, existing governed-LLM lab, CORE, workflows, licensing and Git protection settings remain unchanged. Sector agency metadata gaps for government and transportation remain open in the software. No regulatory or deployment conclusion is made.

## Technical review of the isolated Linux candidate

The approved sector patch passed Git applicability checks and the 32 original JSON example rows remained intact. Eight baseline source checksums and all 39 original dossier hashes matched. The following observations apply to this candidate, prior to owner signature.

| Check | Observation |
|---|---|
| Python 3.12.16, Ruff 0.16.8 on cai_engine and tests | Passed |
| Python compilation of cai_engine and tests | Passed |
| pytest 8.4.2 and mcp 2.2.0, full implementation tests | 716 passed, 4 xfailed. Truncation and whole-history rewrite remain unresolved |
| Rust static model, rustc 1.100.1, edition 2021 | 6 tests passed. 48 local names need further checks and 720 foreign combinations were rejected |
| Server integration, Windows and independent verification | No evidence claimed here |

## Governance review and limitations

AI assistance covered the profile writing, source comparison, architecture, diagrams, Rust routing model, integration and builder checks. Human authorship and repository attribution remain unchanged. Independent technical and governance reviews are pending.

A readable review starts with the atlas, then the linked matrix and the scope model. A name check cannot authenticate a caller. A compromised process can ignore a routing table. No adverse-input result in this model can demonstrate OS isolation, protected key custody or immutable evidence. Do not close the historical evidence-chain findings. Review the authoritative engine proposal and provider selection before any integration of the laboratory code.

## Packaging record

The original SHA-256 values for sector-cases.csv and model-test.txt before line-ending normalization were `c3f776ed8d63a2ab199abbd102984a87b3bfe658bdd50925e2dbe6d5a1114f5b` and `fdcf374172ecac4bc066f740c4461bb04886c7537c27e0c420940b2afcfdcb8b`. Text normalization changes no cases or test outcomes. The atlas bytes remain unchanged. The lab README adds an integration note to the original design (original SHA-256 354ebf9782347cde44812b1f03868678d51285b2fcd6b092dcc747a955450320).

## Reversibility

Prior to merge, keep this work isolated and decline promotion if evidence changes. If later integrated, reverse only the accepted change through a separately approved signed revert and repeat the tests. Preserve superseding work and keep the audit trail. Never rewrite shared history or remove unrelated untracked files.
