# CHG-CAI-REPOSITORY-DOCS-005 — Repository documentation and tools

**Candidate / HOLD for owner signature, CI and independent review.**
Owner: Antonio José Socorro Marín. Observation: 2026-12-14.
Baseline: `ee1c1b2aa1c7f2af4e1b60844360816340e7e67f`.
Purpose: reconcile publication evidence, improve discoverability of every
sector and tool, correct misleading engine interface wording, and prevent
a document builder or mutation checker from reporting incomplete results
as success.

## Configuration scope

| Paths | Change | Acceptance |
|---|---|---|
| README.md, docs/README.md, labs/README.md, audits/README.md, SECURITY.md | Navigation, evidence and tool boundaries | References resolve; no new authority |
| docs/REPOSITORY-STATUS.md, docs/SECTOR-TRACEABILITY.md | Pinned inventory and 16 sector-specific requirement/evidence maps | Exact catalogue IDs, no domain PASS inferred |
| docs/CORE/CAI-Core-Evolution-Traceability-Register.md, audits/PUBLICATION-RECONCILIATION-2026-12-14.md | Append dated observation and change record | Preserve original historical entries and freeze |
| CAI-Engine/implementation/README.md, CAI-Engine/implementation/TOOL-INTERFACES.md | Actual MCP and CLI boundary | Four tools, 11 commands; no new executable behavior |
| tools/README.md, tools/build-publication.ps1, tools/build_publication.py, .gitlab-ci.yml | Tracked-source review compilation; embedded diagrams, isolated outputs | 16 media objects, 48 placements, no warning accepted, no old output deletion |
| tools/mutation-check.py, tools/md-structure.py | Fail-closed tool outcomes | Correct stale selectors; no test/collection error counted as kill; failed comparison returns nonzero |
| tools/repository-check.py, tools/test-tools.py, .github/workflows/CAI-ENGINE-TESTS.yml | Structural and tool regression checks in existing workflow | Exact references and interface counts; no weakening of engine/Rust gates |
| This record | Traceability and independent-review limitations | Explicit evidence, no retroactive approval |

The earlier publication builder assembled Markdown with source-relative SVG
links but resolved resources at the repository root. It also deleted old
output. The earlier mutation checker counted every nonzero pytest exit as a
kill, silently skipped two stale selectors and returned success even for
survivors. The candidate addresses these specific tool defects, not the
unimplemented production controls listed in the current-state record.

No Python engine executable code, Rust code, frozen regional semantics,
regulatory mapping, legal text, sector profile, original SVG or G08–G13
package changes. The original manifests and existing audit records remain
intact. No new agency endorsement, certification, release or operational
approval.

## Reviews

Technical self-review: check the exact diff, path handling, count assertions,
tool failure modes and absence of modifications to retained lab bytes.
Governance self-review: retain historical evidence, reserve publication and
approval to the owner; no independent assessor has accepted this candidate.

Human readability: link each sector's application, design, diagram, Rust
module, examples, requirement and evidence from one index; disclose the
boundary at each layer. Devil's advocate: neither a static check nor a Word
image count proves domain accuracy or security. Technical destruction:
missing image, path escape, stale mutation, pytest collection error, skipped
suite and failure to preserve old artifacts are failure scenarios, not
success. The local-source build is not a sandbox for hostile repositories.

## Validation evidence

Recorded candidate checks (Linux preparation workspace, 2026-12-14):

- Static repository check: 391 Markdown sources, 1181 local path references,
  11 CLI commands, four registered MCP tools, 16 sectors, 48 requirements,
  144 domain cases NOT RUN.
- Standard-library tool tests: three methods passed, covering seven outcome
  combinations plus missing/invalid XML, all 28 mutation selectors and
  resource path boundaries. No full mutation campaign was run.
- Sector checker: 48 inline figures, 16 profiles, 32 examples, 48 operation
  mappings and 144 synthetic reference checks passed. Governed LLM manifest
  check exited zero; lab package bytes were not modified.
- Review compilation: 391 tracked Markdown sources, 16 embedded images and
  48 drawing placements. Pandoc 3.1.11.1, Inkscape 1.4. This is a build
  witness, not a filed edition or a visual inspection of all pages.
- Full Python/Ruff and Rust suites were not rerun in the preparation workspace:
  pytest, Ruff and Cargo were unavailable. Baseline CI results remain separate.
  PowerShell 5.1 and GitLab build execution were not available in this
  environment. Owner execution and the exact candidate CI remain required.

## Authorization, AI assistance and rollback

ChatGPT prepared the navigation, reconciliation, interface inventory,
tool corrections, tests and proposed delivery runner. No AI identity or
approval authority is created. Private signing credentials remain with
the human owner. Approval of preparation does not establish independent
acceptance or permit uncontrolled publication.

The owner can abandon the separate review worktree before publication.
After publication, use a reviewed signed revert through a PR, preserving
the history. Retain previous output editions and original manifests. Never
force-push, reset a shared branch or remove unrelated local changes. Record
the resulting signed commit and CI evidence at publication; the candidate
does not predict its eventual commit ID.
