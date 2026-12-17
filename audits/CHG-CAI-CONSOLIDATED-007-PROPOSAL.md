# Consolidated correction candidate — 005 + 006 + Markdown-first reconciliation

**Status: HOLD / proposed change.** Owner: Antonio José Socorro Marín.
Baseline main: `ee1c1b2aa1c7f2af4e1b60844360816340e7e67f`.
The provisional 007 identifier does not override a registered change ID.
AI assistance: ChatGPT prepared the combined diff, tools, regression checks
and delivery runner; human approval and independent acceptance are pending.

## Scope and architecture

The exact combined patch is the implementation boundary. Changes from
[005](CHG-CAI-REPOSITORY-DOCS-005.md) and [006](CHG-CAI-ASSURANCE-006.md)
are reused. Those records describe their earlier individual candidates;
their baselines, observations and test counts are historical, not a new
assertion of publication or approval. A common reference-engine boundary
is retained; no change to seven-state CORE semantics, license, original
historical evidence, sector assets, or original Rust lab bytes is intended.

| Finding / requirement | Actual candidate | Acceptance / outstanding gate |
|---|---|---|
| A01 context downgrade | Harden unclassified USA scope and drift | 006 regression cases; trusted classification remains open |
| A02 approval labels | Local Ed25519 SSHSIG verification with pinned public registry and scoped statements | 006 signature/replay tests; external identity, authority and hybrid signature remain OPEN |
| A03 evidence completeness | Existing strict expected failures retained | External independent anchoring + recovery OPEN |
| A04 authenticated incident facts | Not implemented | Trusted incident-bound input and freshness OPEN |
| A05 MCP enforcement | Refuse missing/invalid runtime, do not auto-initialize | Added negative regression to MCP test; 16 separate deployed runtimes and actuator boundary NOT IMPLEMENTED |
| A06 sector-specific domain engineering | Preserve original Rust synthetic examples and 16 profiles | 144 domain scenarios NOT RUN; no domain-grade parsers asserted |
| A07 sector mappings | Preserve source/edition limits; no new normative regulatory claims | Current official source applicability and control-outcome verification remain OPEN |
| A08 numerical qualification | Preserve approved thresholds; 006 unclassified scope handling | Calibration, independent data and false acceptance/rejection evidence OPEN |
| A09 assurance language | Clarify METHODOLOGY: local reference evaluation and independence not established | Document review; independent IV&V OPEN |
| A10/A11 tools and documentation | 005 indexes, fail-closed tooling, exact index-based Markdown/SVG review export | Repository checker and tooling regression; no DOCX/PDF output |
| A12 crypto and operational prerequisites | Preserve the shared Rust crypto lab; local signature increment only | Independently reviewed protocol deployment, isolation, keys, recovery remain OPEN |

## Markdown standard

The earlier 005 candidate generated a DOCX review compilation. This
consolidation replaces that proposed builder and GitLab recipe with an
index-blob Markdown review snapshot. Original Markdown/SVG paths and bytes
are preserved. The historical `labs/ai/sector-mcp/CAI-MCP-16-Technical-Atlas.pdf`
remains unchanged in Git and original manifests, not a canonical source.
The builder only records its hash as an excluded historical publication.
No Word/PDF generation, conversion, deletion or history rewrite is performed.
The old 005 report remains evidence of that earlier candidate, not a claim
that Word is the current documentation standard.

## Controls and review

- Separate worktree, exact approved starting tree and SHA-256 patch manifest.
- No automatic dependency installs, no changes to main, no activation of real MCP
  services or OT action. User approves candidate preparation and tests; signed
  commit and push require separate confirmations. Use owner-managed signing
  configuration; no private keys or signer identity substitutions.
- Technical review: exact patch/tree validation; structural checks; test
  receipts; retain the four known strict evidence xfails until independent
  anchor integration closes them. Full CI and Windows validation pending.
- Governance review: local key possession is not authenticated human identity;
  fixed examples are not operational verification; references are not
  certification. No independent reviewer acceptance is claimed.
- Human readability: Markdown index, traceability and explicit scope limits.
- Devil's advocate: signed local log/registry may still be manipulated by a
  privileged writer; a valid Git signature does not establish runtime trust.
- Technical destruction: check rejected wrong baseline, tampered patch,
  missing/invalid MCP runtime and unstaged/untracked document exclusion.
- Rollback: leave the original checkout untouched, retain the candidate and
  evidence. Before merge abandon the separate review worktree after owner
  inspection; post-publication use an approved signed revert via PR.

**Decision:** HOLD for complete target-platform verification and human review.
This candidate is a genuine bounded correction, not a completed 16-sector
operational deployment. No claim of regulatory compliance is made.
