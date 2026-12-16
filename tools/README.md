# Tool catalogue and execution boundaries

Owner: Antonio José Socorro Marín. These utilities support private research review under [LICENSE.md](../LICENSE.md) and [AI-GOVERNANCE.md](../AI-GOVERNANCE.md). They do not change governance authority or provide operational actuation. See the [repository status](../docs/REPOSITORY-STATUS.md) and [audit register](../audits/README.md).

## Repository utilities

| Tool | Inputs / prerequisites | Outputs and side effects | Acceptance / stop condition |
|---|---|---|---|
| [build-publication.ps1](build-publication.ps1) / [build_publication.py](build_publication.py) | Git checkout; Python 3.11+; PowerShell for wrapper | Unique Markdown review directory, preserved source paths and SHA-256 receipt | Exact index bytes; no generated PDF/DOCX. Legacy publications remain in Git and are recorded as excluded. |
| [md-structure.py](md-structure.py) | One or more Markdown inputs; Python | Reports word-sequence comparison; no writes | Exit 0 only when all comparisons pass, 1 on mismatch, 2 for missing arguments. Does not prove semantic or rendered equivalence. |
| [mutation-check.py](mutation-check.py) | Implementation directory and relative pytest test selections; Python and reviewed test dependencies | Baseline and 28 one-rule mutants in temporary copies with sibling docs; prints outcomes | No score if baseline fails; only actual pytest test failures count as killed. ERROR, INVALID or SURVIVED cause nonzero exit; no source modification. |
| [repository-check.py](repository-check.py) | Git checkout, Python | Static inventory, path, MCP registration and sector relationship checks | Reports exact mismatches; not a security or compliance test. |
| [test-tools.py](test-tools.py) | Python standard library | Temporary fixtures for helper functions | Unit regressions must pass. Not a full execution test of pytest or Rust. |

From the repository root:

```sh
python -B tools/repository-check.py
python -B tools/test-tools.py
python tools/md-structure.py README.md
python tools/mutation-check.py CAI-Engine/implementation tests/TEST_SPECIFICATION_MATRIX.py
python tools/build_publication.py
```

The publication builder exports a snapshot of tracked index blobs into a new
review directory, preserving Markdown, SVG and supporting source paths.
It does not convert to Word or PDF, install tools, or delete older editions.
The receipt records SHA-256, Git blob identity and the source HEAD. Legacy
binary publications are not exported and remain preserved in Git; their
offline links may be unavailable. This is not a filing or release.
GitLab retains the Markdown snapshot only after successful execution.

## Reference engine and MCP

[Full interface contract](../CAI-Engine/implementation/TOOL-INTERFACES.md) ·
[Engine user guide](../CAI-Engine/implementation/README.md) ·
[Engine tests](../CAI-Engine/implementation/tests/)

The Python reference server registers exactly four callable MCP tools.
The 12 CLI commands operate on a local runtime; the signature gate verifies
laboratory key possession, not operational identity. No external actuator is invoked.

| Demo script | Purpose and effect boundary |
|---|---|
| [demo_governance.ps1](../CAI-Engine/implementation/demo_governance.ps1) | Local core policy, state and approval demonstration |
| [demo_ai_governance.ps1](../CAI-Engine/implementation/demo_ai_governance.ps1) | Local AI-governance decisions |
| [demo_usa_sectors.ps1](../CAI-Engine/implementation/demo_usa_sectors.ps1) | Local USA-sector demonstrations |

Inspect each demo first and use a disposable checkout/runtime. They are
not read-only audit commands and must not be pointed at retained evidence.

## Sixteen-sector laboratory

[Sector evidence index](../docs/SECTOR-TRACEABILITY.md) · [Design and diagrams](../labs/ai/sector-mcp/SECTORS.md)

| Entry point | Inputs | Result and boundary |
|---|---|---|
| [check.py](../labs/ai/sector-mcp/review/check.py) | Tracked catalogue, cases, profiles, examples, manifests and Python source | Static relationships and synthetic observations; no service activated |
| [calculations.py](../labs/ai/sector-mcp/review/calculations.py) | Fixed nominal/exception/recovery fixtures | 144 reference observations; not domain approval |
| [sector_model.rs](../labs/ai/sector-mcp/contracts/sector_model.rs) | Standalone Rust routing model | Unit tests; no server transport |
| [crypto/Cargo.toml](../labs/ai/sector-mcp/crypto/Cargo.toml) | Reviewed Rust toolchain and Cargo.lock | In-memory ML-KEM, ML-DSA, AES-GCM fixture checks; no real keys, record export or service |
| [sector_review/main.rs](../labs/ai/sector-mcp/crypto/examples/sector_review/main.rs) | Sixteen Rust example modules | Fixed observations emitted for comparison |
| [compare_rust.py](../labs/ai/sector-mcp/review/compare_rust.py) | Rust example stdout and reviewed expectations | Exact reference-result comparison; no live-data validation |

Follow the [verification plan](../labs/ai/sector-mcp/review/VERIFICATION.md).
Use an approved cached dependency graph and locked offline Cargo runs.
The 48 catalogue observation operations and proposed five-tool interface
are design inventory, not registered runtime endpoints.

## Governed LLM G08–G13 package

[Preserved G13 README](../labs/ai/governed-llm/README.md) ·
[Package manifest](../labs/ai/governed-llm/SHA256SUMS.txt)

The offline LLM/MCP package is separate from both reference engine and Rust
laboratory. G08 models contracts and evidence, G09 runs package checks,
G10 exercises local PQC, G11 verifies a read gate, G12 exercises a local
effect gate, and G13 integrates the two. The package preserves earlier
stages and their original evidence, not live LLM or deployed MCP tests.

| Runner | Execution |
|---|---|
| [G11](../labs/ai/governed-llm/RUN-GATE11-ISOLATED-v1.0.0.ps1) | Isolated local read-gate evaluation |
| [G12](../labs/ai/governed-llm/RUN-GATE12-ISOLATED-v1.0.0.ps1) | Isolated local temporary-effect evaluation |
| [G13](../labs/ai/governed-llm/RUN-GATE13-ISOLATED-v1.0.0.ps1) | Verified package, synthetic adversarial integration and test receipts |
| [Historical G10 runner](../labs/ai/governed-llm/verification/G10-RUNNER-AS-PUBLISHED.ps1) | Preserved provenance; reproduce only against its matching historical package |

The G13 runner requires its original package layout and previously installed
Python and OpenSSL as specified in the package README. Do not rewrite its
manifest or reuse the package's temporary keys. Check source, authority,
environment and output separately; a historical package result is not a new
run on the current main branch.

## Automated gates

The [GitHub workflow](../.github/workflows/CAI-ENGINE-TESTS.yml) runs Ruff,
six Python version/OS combinations and the sector/Rust laboratory job.
The [GitLab build recipe](../.gitlab-ci.yml) concerns document packaging.
Neither establishes effective branch protection, independent review or
production qualification.

Copyright (c) 2025 Antonio José Socorro Marín. CAI-EXPERT-LAB. All Rights Reserved.

CHG-CAI-ASSURANCE-006 adds [the exact pytest outcome gate](check-assurance006-results.py).
The candidate requires 734 passing cases and the four specifically identified
strict expected failures, not arbitrary skips. CI and the standalone review
runner use this same JUnit contract; it does not establish external anchoring.
