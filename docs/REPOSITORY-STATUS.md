# Repository state — post-PR #6 observation

Observation date: 2026-12-16. Reviewed source: `main` at `88e834b6d28f2f5c6df805bb81ce93cb2280692c`; candidate `b4575eeb649cedf36dc68157b34b446289717423`. The candidate and merge have the same repository tree `c7d40b791d028114cc5f19f70db74ca94a27b3af`. Both commits have GitHub-verified signatures. This is a dated observation, not a release, a new normative freeze, or an independent review.

| Item | Observed post-PR #6 state |
|---|---|
| CI | Workflow run 38: 8/8 successful checks, including six Python OS/version environments each reporting 734 passes and 4 strict XFAIL cases |
| Inventory | 624 tracked files, 394 Markdown files at the reviewed commit; counts exclude this proposed reconciliation |
| Interfaces | 12 CLI commands, 4 MCP tools; local reference engine only |
| Sector scope | 16 draft application profiles; 14 historical sector overlay directories plus separate aviation profile; [crosswalk](USA/README.md) |
| Sector evidence | 144 synthetic observations; 144 domain trials NOT RUN; 48 proposed observation operations, not operational MCP services |
| Laboratory approval | Scoped Ed25519 SSHSIG verification, local decision binding, expiry and replay checks; no independently verified human identity or production trust |
| Evidence continuity | Four strict XFAIL cases: three tail-truncation variants and one whole-chain rewrite; no independent external continuity anchor |
| Final assurance | HOLD: independent review evidence and domain/operational qualification are unresolved; no deployment or certification authorization |

The previous dated main observation and candidate description below are preserved as historical records. The change register must record any subsequent owner authorization and independently reviewed corrective candidate against its own exact commit; this note does not manufacture a historical approval.

---

# Repository state — post-PR #5

Owner: Antonio José Socorro Marín. Observation date: 2026-12-14.
Reviewed source: `main` at `ee1c1b2aa1c7f2af4e1b60844360816340e7e67f`.
Research preview remains v0.1. The version numbers below identify distinct
artifacts, not a coordinated release or a verified compatibility warranty.

## Configuration and evidence

| Component | Published configuration | Evidence / unresolved gate |
|---|---|---|
| Core and regional baselines | v0.1 research preview; historical freeze/adoption records retained | [Core](CORE/README.md), [USA](USA/), [EU](EU/); no semantic change from this reconciliation |
| Reference engine | Python cai-engine 0.4.2 | [Implementation](../CAI-Engine/implementation/); 716 local-policy tests pass in the pinned CI configuration, 4 expected failures |
| Security specifications | Proposed design, separate from executable interface | [Specifications](../CAI-Engine/specifications/); no deployed enforcement claim |
| USA sector applications | 16 profiles, 32 synthetic engine examples | [Sector index](SECTOR-TRACEABILITY.md); sources and applicability require review for adoption |
| Sector MCP design | 16 deployment labels, 48 proposed observation operations, 16 diagrams | [Unsigned catalogue](../labs/ai/sector-mcp/contracts/sector-catalogue.json); no sector servers running |
| Rust cryptography | cai-sector-crypto-lab 0.1.0; locked dependency graph | [Library](../labs/ai/sector-mcp/crypto/README.md); in-process ML-KEM-1024, ML-DSA-87, AES-256-GCM exercises only |
| Rust/Python comparison | 16 Rust modules; 144 synthetic observations | [Cases](../labs/ai/sector-mcp/review/sector-cases.csv), [results](../labs/ai/sector-mcp/review/observations.csv); 144 domain trials not run |
| Governed LLM | G13 v0.3.5 offline package with G08–G12 lineage | [Package](../labs/ai/governed-llm/README.md); original manifest, historical builder results; no new live LLM or owner Windows G13 validation |
| Interfaces and tools | 11 CLI commands, 4 registered MCP tools; repository and lab scripts | [Interfaces](../CAI-Engine/implementation/TOOL-INTERFACES.md), [tool register](../tools/README.md) |
| Release / legal | License and owner authority unchanged | [License](../LICENSE.md), [governance](../AI-GOVERNANCE.md); no operational authorization or certification established |

The published tree before this correction contained 604 tracked files
including 383 Markdown files. These counts are a pinned baseline, not a
moving inventory or a measure of quality. See the [publication
reconciliation](../audits/PUBLICATION-RECONCILIATION-2026-12-14.md) for the
commit-level record and [change records](../audits/README.md) for scope.

## Functional boundary

```mermaid
flowchart TD
    A["Synthetic fixture or proposal"] --> B["Local Python CLI / MCP"]
    B --> C["State, policy, safety and oversight"]
    C --> D["Local disposition and evidence"]
    A --> E["Separate Rust sector exercises"]
    E --> F["Reference comparison and lab cryptography"]
    D --> G["Human review"]
    F --> G
    G --> H["Operational integration: HOLD"]
```

The design also describes future authenticated approval, independent
witnessing, trusted data stores and deployment isolation. They are not
implicitly implemented by the connections above.

## Verification and remaining debt

The [main CI run](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/actions/runs/49310180677)
reported 8/8 successful jobs. It covers lint, six Python platform/version
combinations and the sector reference/Rust lab job. Its expected suite
result is 716 pass and four strict xfail. The badge represents main,
not every proposed change. The tool-correction candidate must be checked
separately.

| Debt | Evidence required for closure | Status |
|---|---|---|
| Authenticated operator and approval | Verified identity, scoped authorization, revocation, negative and replay tests through enforced boundary | OPEN |
| Evidence integrity | Independent checkpoint trust domain; detect tail truncation and whole-chain rewrite, interruptions and recovery | OPEN |
| Telemetry-to-decision binding | Authenticated source, incident binding, freshness and replay constraints, missing/conflicting fact tests | OPEN |
| MCP boundary | Approved interface, external least-privilege enforcement, alternate-path controls and failure containment | OPEN / DESIGN ONLY |
| Sector domain assurance | 144 witnessed domain observations with qualified reviewer and retained evidence, no actuation in lab | NOT RUN |
| Rust production integration | Approved protocol, key custody, durable replay protection, independent crypto review, recovery and interoperability | OPEN |
| GitHub controls | Direct evidence of required checks, branch protections, bypass principals, private reporting and monitoring | NOT VERIFIED |
| Authority and independent review | Written authorization for intended use, independent technical and regulatory review, deployment qualification | HOLD |
| Documentation/tool reconciliation | Reviewed candidate, reproducible tool regressions, signed publication and CI for the exact resulting commit | CANDIDATE |

This is an as-published reconciliation, not a claim that every historical
statement in all 383 Markdown sources is current, or that obsolete reports
should be overwritten. Their original dates and claims remain available for
audit. New regulatory assertions require official current-source verification
and applicability decisions; none are introduced by this correction.

## CHG-CAI-ASSURANCE-006 candidate (not a main observation)

The [change record](../audits/CHG-CAI-ASSURANCE-006.md) tracks the correction
against the signed 005 candidate. The candidate adds one CLI command (12
total) and retains four MCP tools. It blocks high-impact unclassified USA
proposals and verifies scoped, fresh Ed25519 SSHSIG statements in the
laboratory. The independent trust registry, hybrid signatures, external
evidence anchor, incident-bound telemetry, deployed MCP boundary and all
release gates remain open. The dated main baseline above is preserved.
