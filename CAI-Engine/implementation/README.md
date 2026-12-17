# CAI-Engine

An executable implementation of the **CAI-EXPERT-LAB execution engine** — the
operational layer of the Cybersecurity Artificial Intelligence Framework (CAI).

It turns the framework's documented design into a running, auditable program:
the seven-stage lifecycle as a strict **state machine**, with **policy
evaluation**, authoritative **safety gates**, **human oversight**, and a
**hash-chained evidence log** that detects edits to individual records.

> Framework author: **Antonio José Socorro Marín**, Creator of CAI-EXPERT-LAB.
> This program *implements* the documented design; it does not redefine it.

## Requirements

- The core uses **Python 3.11+** and its standard library for basic evaluation. Signed laboratory approval requires the optional pinned cryptography provider; MCP and test tools have separate dependencies.
- Tested on Python 3.11, 3.12 and 3.13.

## Install

As a package, straight from GitHub (adds the `cai-engine` command):

```
pip install "git+https://github.com/socorromipunto-eng/CAI-EXPERT-LAB.git#subdirectory=CAI-Engine/implementation"
cai-engine --help
```

With the optional MCP server:

```
pip install "cai-engine[mcp] @ git+https://github.com/socorromipunto-eng/CAI-EXPERT-LAB.git#subdirectory=CAI-Engine/implementation"
```

From a local copy of the repository:

```
pip install ./CAI-Engine/implementation
```

Use is limited to private, non-commercial evaluation and academic review
(Section 4A of `LICENSE.md` at the repository root).

## The lifecycle (state machine)

```
MODEL → HARDEN → DETECT → ISOLATE ┐
                        → DECEIVE ┘→ EVICT → RESTORE → (back to MODEL)
```

Only these transitions are valid; every other transition is blocked. Each
target state has **entry conditions** that must be true before it can be
entered, and **execution constraints** that limit which action categories are
permitted while in it.

## Guard order (authority)

For every proposed action and every transition:

1. **Policy evaluation** — is this action permissible in the current state?
2. **Safety gates** (authoritative) — OT/ICS level, blast radius, AI
   confidence/explainability, operational impact. Safety gates override policy
   and automation.
3. **Human oversight** — mandatory approval for eviction, OT/ICS containment,
   privileged-account impact, destructive actions, and any escalated gate.

AI is **advisory only**: low-confidence or non-explainable AI output cannot
trigger any action, and AI can never force a state transition.

## Quick start

These commands continue one private evaluation runtime in `./cai_runtime`.
`init` accepts a new runtime only: it refuses existing state or evidence and
does not reset or truncate them. To run another independent evaluation, select
a new directory using `--home <new-directory>` before the subcommand on every
call. Do not remove existing evidence to make initialization succeed.

For repeatable PowerShell examples, run `./demo_governance.ps1`,
`./demo_ai_governance.ps1` or `./demo_usa_sectors.ps1` from this directory.
Each demo creates a unique temporary runtime and report outside the checkout,
checks every native exit and expected decision, and stops on failure.
Demo subprocesses explicitly select UTF-8, including when Python `-E` ignores
environment settings. Validation preserves raw stdout/stderr before decoding;
invalid encoding is a failure with retained evidence, never silently replaced.
Console information is green, notices/pending states orange (DarkYellow on
classic consoles without true-color support), and errors red. Colors do not
change exit codes, approval requirements or acceptance criteria.

An existing Python 3.11+ interpreter is required; `-PythonExecutable` selects it
explicitly. No interpreter or dependency is installed by these scripts.

### E1 / E2-A reconciliation candidate

These changes have not promoted a new release version. Action and telemetry
confidence must be finite numeric values in [0, 1]; booleans are not confidence
values. Facts and documented context flags require actual booleans. Unknown
action fields, malformed telemetry/context and explicit unknown jurisdictions
are rejected rather than coerced. Rejected input is audited without retaining
the full invalid raw object. `TELEMETRY_REJECTED` for an invalid event object
records `event_id` and errors; non-object input has no fabricated event ID.

The engine records an expiry for each new pending approval. Its default
lifetime is 300 seconds. At or after expiry the approval path refuses it.
Revalidation checks the current state, fact revision and saved proposal.
Approval and denial require a scoped SSHSIG signature from a pinned laboratory
registry; `--by` is no longer accepted. An `EXECUTED` record is local to this model.
The ingestion defaults allow 300 seconds of age and 60 seconds of future
clock skew. That check does not bind an authenticated source, incident and
fresh event to every decision. Unclassified USA high-impact contexts are
blocked; plain observations retain the core floor and drift gate. See
[CHG-CAI-ASSURANCE-006](../../audits/CHG-CAI-ASSURANCE-006.md).

The candidate engine gate expects 738 collected cases, with 734 passing and
four strict expected failures. This is an acceptance target, not an observed
full-suite result for this candidate. Removing 1, 2 or 4 trailing records and
rewriting the entire local history remain open. Inspect the test identities
with `python -m pytest -q -rx tests`. Count agreement alone cannot establish
evidence completeness. The historical reports retain their original results.

```
cd CAI-Engine/implementation
python -m cai_engine init
python -m cai_engine status
python -m cai_engine ingest examples/telemetry_good.json
python -m cai_engine ingest examples/telemetry_bad.json      # rejected (non-conformant)
python -m cai_engine propose examples/action_observe.json    # allowed in MODEL
python -m cai_engine propose examples/action_detect_bad.json # blocked by policy
```

Drive a transition (entry conditions enforced):

```
python -m cai_engine set assets_discovered true
python -m cai_engine set telemetry_validated true
python -m cai_engine transition HARDEN
```

Eviction requires signed laboratory approval. Pending proposals are not
completed by the demonstration scripts. See the [laboratory approval
procedure](APPROVAL-LAB.md) for initialization, exact signing bytes and
confirmation.

Audit:

```
python -m cai_engine verify                 # checks the evidence hash chain
python -m cai_engine report --out report.md # Markdown execution/assurance report
```

## Governing an AI (EU AI Act + NIST AI RMF)

The intended governance model requires an AI system to submit a **proposal**.
The reference engine only evaluates proposals actually submitted to it. Each
proposal contains a recommended action plus its confidence, explanation,
provenance, drift indicator and deployment context. Evaluation uses two local
layers:

1. **EU AI Act layer** (Regulation (EU) 2024/1689) — classifies the decision
   into a risk tier and applies the matching articles:
   - **Unacceptable** (Art. 5 prohibited practices) → **denied**.
   - **High** (Art. 6 + Annex III) → obligations Art. 9–15, **human oversight
     mandatory (Art. 14)**, accuracy/robustness threshold (Art. 15),
     transparency (Art. 13), record-keeping (Art. 12).
   - **Limited** (Art. 50) → transparency/disclosure duties.
   - **Minimal** → no specific obligation.
2. **CAI Engine layer** — state constraints, safety gates, human oversight.

The final decision is the **strictest of the two** (DENY wins, then ESCALATE to
human). AI is advisory in the design. For submitted proposals the implemented gates
apply; the engine cannot prevent actions through another route. High-risk
local decisions require the implemented oversight path. Every governed decision is
written to the hash-chained evidence log with full traceability to **EU AI Act
articles** and **NIST AI RMF functions** (GOVERN / MAP / MEASURE / MANAGE).

> Alignment, not compliance: the engine maps to and enforces proportionate
> governance; it does not assert legal compliance, conformity assessment or CE
> marking — those are determined outside the engine.

```
# Continue the runtime initialized in Quick start; do not initialize it again.
python -m cai_engine govern examples/ai_minimal.json          # MINIMAL  -> executed
python -m cai_engine govern examples/ai_highrisk_energy.json  # HIGH     -> pending (Art. 14)
python -m cai_engine govern examples/ai_highrisk_lowconf.json # HIGH     -> blocked (Art. 15)
python -m cai_engine govern examples/ai_prohibited.json       # UNACCEPT.-> blocked (Art. 5)
```

### Jurisdictions: EU and USA

Each proposal carries a `jurisdiction` (or pass `--jurisdiction EU|USA`), and
the regulatory layer is selected accordingly:

- **EU** → EU AI Act risk tiers + article gates (above).
- **USA** → CAI-USA baseline: **NIST AI RMF**, **NIST AI 600-1** (generative AI),
  and the **NSM-22** critical-infrastructure sectors — treated **per sector**.

The USA profile treats each of the 16 NSM-22 sectors on its own terms. The
**SRMA** label records sector coordination metadata. Human escalation is a local policy rule. The
**consequence** level sets the accuracy/assurance floor, and **OT-intensive**
sectors add cyber-physical safety gating:

| consequence | floor | sectors (examples) |
|-------------|------:|--------------------|
| CATASTROPHIC | 0.95 | Energy (DOE), Water (EPA), Chemical, Dams, Nuclear, Transportation |
| HIGH | 0.90 | Healthcare (HHS), Financial Services (Treasury), Communications, IT, Defense Industrial Base (DoD), Critical Manufacturing, Emergency Services, Food & Agriculture, Government Facilities |
| MODERATE | 0.80 | Commercial Facilities; unclassified observation uses core floor 0.80 |

```
python -m cai_engine govern examples/usa_energy.json           # Energy/CATASTROPHIC -> pending (SRMA: DOE)
python -m cai_engine govern examples/usa_energy_lowconf.json   # conf 0.92 < 0.95    -> blocked
python -m cai_engine govern examples/usa_healthcare_genai.json # GenAI + HHS         -> pending (NIST AI 600-1)
python -m cai_engine govern examples/usa_corporate.json        # unclassified observation -> executed
python -m cai_engine govern examples/ai_minimal.json --jurisdiction USA   # force USA
```

## Run it on AI (MCP server)

The engine can run as a **Model Context Protocol (MCP) server**, so an AI
client — Claude Desktop, or another compatible MCP client — can submit
proposals to the local evaluator. It cannot enforce use of this route.
The AI calls `cai_govern`; the engine returns EXECUTED, BLOCKED, or PENDING_APPROVAL and logs the decision.

Tools exposed: `cai_status`, `cai_govern`, `cai_verify`, `cai_report`.

The MCP server has **no approval tool**. The AI client is the party being
governed, so it cannot approve its own proposals. A `PENDING_APPROVAL` decision
can be approved or denied only with a verified laboratory signature through
the separate local CLI. This is proof of key possession, not proof of human
presence or authority in an operational deployment.

The MCP server refuses uninitialized or invalid runtimes; explicitly initialize
a fresh disposable runtime using the CLI before launching the server (see the
[approval laboratory](APPROVAL-LAB.md)). It does not repair or recreate evidence.

The MCP server has a separate optional dependency:

```
pip install "mcp>=2"
python -m cai_engine.mcp_server        # runs over stdio
```

Wire it into Claude Desktop — edit `claude_desktop_config.json`
(Windows: `%APPDATA%\Claude\claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "cai-engine": {
      "command": "python",
      "args": ["-m", "cai_engine.mcp_server"],
      "env": { "CAI_HOME": "C:\\CAI-Engine\\runtime" }
    }
  }
}
```

After authorized configuration, the four local tools can evaluate submitted
proposals. Do not connect this reference runtime to real systems. See the
[interface register](TOOL-INTERFACES.md) for inputs, side effects and limits.

## Layout

```
cai_engine/
  core.py            states, transitions, entry conditions, actions, telemetry
  evidence.py        hash-chained evidence log (+ integrity verify)
  gates.py           policy evaluation, safety gates, human-oversight rules
  engine.py          orchestrator (execution flow + persistence)
  eu_ai_act.py       EU AI Act (2024/1689) risk classification + article gates
  usa_sectors.py     NSM-22 critical-infrastructure sectors (SRMA, consequence)
  usa.py             USA profile: NIST AI RMF / AI 600-1 / per-sector gates
  nist_ai_rmf.py     NIST AI RMF function traceability
  governed_agent.py  the governed-AI layer (jurisdiction-aware: EU + USA)
  mcp_server.py      MCP server — exposes governance as tools for an AI client
  cli.py             command-line interface
examples/            sample telemetry, actions and AI proposals (EU + USA)
```

## Status

Version 0.4.2 — reference implementation of the documented engine. The
thresholds in `gates.py` (blast radius, AI confidence, OT levels) are
deliberately conservative and meant to be made configurable per deployment.

Known limitation: the evidence log is hash-chained but not yet signed or
externally anchored. It detects many edits and non-final deletions, but
someone with write access to the log file could rebuild the whole chain.
Signing and external anchoring are planned.
