# CHG-CAI-USA16-VISIBILITY-004 · Diagrams and sector review boundaries

**14 December 2026 · Laboratory review only · Operational decision HOLD**

## Decision and provenance

Antonio José Socorro Marín requested visible sector diagrams, declarations, documentation and security policy access. The signed [input revision](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/commit/c4579de43c863b76c4c2de77d9f881c7668f746f) already supplied the diagrams and Rust modules. The application profiles and catalogue relied on links. A reviewer could miss the diagram and the limits of the exercise. [CI run 49305622683](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/actions/runs/49305622683) belongs to that input revision alone.

AI assistance covered the navigation, presentation, proposed synthetic-data exclusions, review assertions, packaging and local verification. The project owner retains signing authority. This record conveys no independent approval. Record any subsequent human review and governance disposition against the signed revision in the pull request.

## Change boundary

- The [root directory](../README.md), [USA directory](../docs/USA/README.md) and [application directory](../docs/USA/sector-frameworks/README.md) give access to the sector material. The frozen USA overlays and earlier audit records remain intact.
- Sixteen applications, sixteen MCP design sheets and the [engineering index](../labs/ai/sector-mcp/SECTORS.md) reference one existing SVG per sector. Each application maps the three proposed field sets to their exception codes. Named reviewers describe roles, without conferring system access.
- [SECURITY.md](../SECURITY.md) remains the single reporting policy. The architecture, cryptography, example and verification guides link to it. Data exclusions apply to offline exercises. The original [license](../LICENSE.md), [confidentiality rules](../legal/CAI-Confidentiality-and-Disclosure-Rules.md) and [AI governance](../AI-GOVERNANCE.md) remain authoritative.
- The existing [catalogue check](../labs/ai/sector-mcp/review/check.py) now checks image placement, titles, paths, policy links, disclosure text, Rust links and field mappings. The profile comparison and package checksums are regenerated. No threshold, runtime, key, workflow permission, CI test count, deployment or CORE lifecycle changes are introduced.

## Technical review

Local Linux checks on this candidate covered Ruff, Python compilation, 716 passing engine cases and four expected failures. Three tail truncations and one complete rewrite remain unresolved. Six Rust routing tests passed. Both debug and release runs passed eleven cryptography tests and eleven example tests each. The 144 synthetic Rust observations matched Python. All 144 domain exercises remain unexecuted.

Follow the [verification procedure](../labs/ai/sector-mcp/review/VERIFICATION.md) on a clean checkout. Inspect the staged diff and compare each image with its deployment name. Confirm GitHub renders the reference in its final location. A local Markdown conversion cannot establish the remote rendering or the effective repository settings.

## Governance review and rollback

The published project identity remains unchanged. The diagrams, local signatures and reference results cannot establish deployment approval, external evidence retention, authenticated approvers or legal compliance. Private reporting availability and monitoring require separate evidence. Independent technical and governance acceptance remain pending.

If any profile points to the wrong sector, contains real data or appears to grant operational authority, stop publication. Before signing, preserve the worktree and inspect the exact diff. After publication, use a separately reviewed signed revert of this change on a review branch, restore both manifests with the same change and repeat the checks. Preserve previous evidence and commit history.

## Readability and failure checks

A local GitHub-flavored Markdown conversion resolved 48 image placements to the intended 16 SVG files across applications, design sheets and catalogue sections. The check rejected 80 isolated mutations in memory. For each sector these removed the inline image, broke the policy path, substituted a different image, broke the Rust path or changed a field-table exception code. This challenges presentation errors only. A human reviewer must still inspect diagram meaning and approve the proposed exclusions.
