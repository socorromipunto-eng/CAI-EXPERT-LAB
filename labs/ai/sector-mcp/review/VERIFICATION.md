# CHG-CAI-PR5-002 | Laboratory verification plan

[16 diagrams and review cases](../SECTORS.md) · [Rust calculations](../crypto/examples/sector_review/README.md) · [Security and reporting](../../../../SECURITY.md) · [Authorship and governance](../../../../AI-GOVERNANCE.md) · [License](../../../../LICENSE.md) · [Confidentiality](../../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

The original controlled inputs included the signed PR #5 tree at 7c88540e6e16c7692b844315db0bcce2a6feafbe, the 16 application documents, 32 engine examples, proposed operation catalogue and 144 worksheets. This change separates the checks below so a successful calculation cannot count as approval.

| Layer | Required observation | Stop condition |
|---|---|---|
| Configuration | Match each sector ID, deployment, account, namespace, agency reference, OT flag, floor and operation across Python, Rust and the catalogue | Reject duplicate IDs, orphan records and metadata drift |
| Synthetic reference calculation | For each of 48 requirements, compare three fixed inputs to independently specified expected observations | Fail on any missing ID, wrong result or changed cross-reference |
| Domain validation | A qualified person reviews source authenticity, operating constraints, disagreement, exception disposition and evidence retention | Keep NOT RUN in the original matrix until documented validation |
| Runtime assurance | Independent tests of IPC isolation, key custody, anti-replay, external witness, restoration and operator authority | HOLD for integration with a real service or actuator |

The reference calculations run on synthetic records only. They evaluate selected invariants in the nominal, exception and recovery scenarios. Each recovery input is a separate observation. Passing it does not erase the exception or demonstrate the provenance of a corrected source. The example identifiers and numbers are test data. Do not apply them as plant, financial, health or regulatory thresholds.

From the repository root run the following in a disposable checkout with the pinned dependencies available. Gate 13 uses a separate exported copy of its complete package. Keep the engine and Rust dependencies separate.

```sh
python -B labs/ai/sector-mcp/review/check.py
python -B labs/ai/sector-mcp/review/calculations.py
rustc --edition=2021 --test labs/ai/sector-mcp/contracts/sector_model.rs -o sector_model_test
./sector_model_test
cd labs/ai/sector-mcp/crypto
cargo fmt --check
cargo test --locked --offline
cargo test --locked --offline --release
```

The computation cost for the small fixtures is bounded by their fixed input sizes. For a future variable-size service, set and map comparisons use expected linear work and memory in input count. Sorting intervals takes O(n log n) time. A time-union calculation must use intervals, never one array entry per elapsed minute. Enforce input bounds before allocation. Use exact integer minor units or decimal amounts for the examples. The present exercises accept no untrusted external input and expose no authorization service.

## Reproduction and historical inputs

The profile table compares LF-normalized documents in c4579de43c863b76c4c2de77d9f881c7668f746f with CHG-CAI-USA16-VISIBILITY-004. Each sector must display the correct diagram in its profile, design sheet and index section. The root security policy must be reachable from each view. The sources.sha256 file preserves the historical input digests recorded by the original design at 9428e9e. Its usa_sectors.py entry deliberately predates the agency correction. SHA256SUMS.txt covers the current sector lab except the manifest itself. Compare it with a signed Git tree before relying on its contents. Run the G13 package check from a fresh checkout so the specified line endings take effect.
