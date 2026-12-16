# Reference engine interface register

Owner: Antonio José Socorro Marín. Scope: cai-engine 0.4.2, local private
research evaluation under [the license](../../LICENSE.md).
The implementation source is authoritative for callable names and argument
validation. This register neither extends permissions nor activates a service.

## CLI contract

Global option: `--home` selects the local runtime directory (default
`cai_runtime`). Global `--approval-registry` selects the pinned public-key registry for laboratory approvals. Use a new disposable path for experiments. The CLI parses
JSON proposal/event files and writes decisions to the local runtime where
required. Existing retained evidence must not be used as a test runtime.

| Command | Input | Result / persistent effect |
|---|---|---|
| init | none | Initializes local state and evidence; refuses existing runtime state/evidence |
| status | none | Returns local state, facts, transitions and evidence count |
| set | fact, true or false | Updates a caller-provided context fact; not verified telemetry |
| ingest | JSON event file | Validates input/freshness and records accepted or rejected event |
| propose | JSON action file | Evaluates state, gates and oversight; records local disposition |
| govern | JSON proposal file; optional --jurisdiction EU/USA | Applies jurisdiction and engine gates; records local disposition |
| approval-request | action_id, APPROVE or DENY, --out new file, optional --reason | Displays pending record and writes exact signing bytes |
| approve | action_id, --statement file, --signature file | Checks scoped signature, expiry, runtime and revision; revalidates policy; records local outcome |
| deny | action_id, --statement file, --signature file | Checks scoped signature, expiry, runtime and revision; records local denial |
| transition | state | Checks entry conditions and records allowed/blocked transition |
| verify | none | Checks the present local evidence chain; cannot establish complete history |
| report | optional --out file | Returns or writes Markdown report; may expose synthetic decision records |

Source: [cli.py](cai_engine/cli.py), [engine.py](cai_engine/engine.py),
[governed_agent.py](cai_engine/governed_agent.py),
[evidence.py](cai_engine/evidence.py).

## Actual MCP registration

Source: [mcp_server.py](cai_engine/mcp_server.py). Transport is stdio,
with optional MCP SDK. CAI_HOME selects the local runtime. Startup and
each tool call require an already initialized runtime. Missing or erroneous
state raises an error; MCP never attempts initialization. Local status
may still acquire a runtime lock; it is not a strict filesystem read-only API.

| Registered tool | Arguments | Return | Boundary |
|---|---|---|---|
| cai_status | none | dict | Local context and state, no external inventory |
| cai_govern | proposal: dict; jurisdiction: str (default empty) | dict | Local EXECUTED/BLOCKED/PENDING_APPROVAL or rejected/error outcome; updates evidence and possibly local state |
| cai_verify | none | dict | Integrity of records present, not authenticity or completeness |
| cai_report | none | str | Local Markdown report; may contain sensitive input if used improperly |

There is no registered MCP approval, denial, execution, shell, network or
plant-control tool. A client with access to any alternate interface is
outside this server's enforcement ability. The local CLI verifies a scoped fixture signature; OS and external identity
controls are still needed.
The Rust sector catalogue's proposed five-tool interface and 48 operations
do not alter the four registered Python tools.

## Evidence and stop conditions

- Invalid input, stale telemetry and expired or stale pending decisions have
  local regression coverage. Caller-supplied facts remain untrusted.
- EXECUTED means completion of the local decision path, not a physical or
  external software action.
- Four strict expected failures cover three tail truncations and a complete
  chain rewrite. A Git signature does not fix that runtime boundary.
- No deployment, authenticated operator, incident-bound trusted telemetry,
  actual external actuator interlock or independently anchored log is
  established here.

[Global tools](../../tools/README.md) · [Security](../../SECURITY.md) ·
[Sector traceability](../../docs/SECTOR-TRACEABILITY.md)
