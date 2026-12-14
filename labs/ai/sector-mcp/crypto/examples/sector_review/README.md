# CHG-CAI-USA16-RUST-003 · Offline calculation design

[16 diagrams and review cases](../../../SECTORS.md) · [Rust calculations](README.md) · [Security and reporting](../../../../../../SECURITY.md) · [Authorship and governance](../../../../../../AI-GOVERNANCE.md) · [License](../../../../../../LICENSE.md) · [Confidentiality](../../../../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

## Contract before implementation

Use the signed PR head 9bcf8e3 as the reference for 48 proposed operations. A local example selects only compiled synthetic observations. No arguments, network, files from callers, persistent keys, external command execution or operating interface. The 16 modules are exercises. They cannot authenticate a user, operate equipment or replace any MCP policy decision.

1. Bind each module to exactly one sector, one operation triple and the deployment already in the routing table. Reject duplicate sectors, mismatched routes and partial sets.
2. Calculate one selected invariant per requirement on three fixed inputs in nominal, exception and recovery order. Preserve uncertainty as a missing observation. Integers use explicit units. Interval unions are half open. Identity comparisons use exact values.
3. Format a bounded observation transcript containing the case ID, operation and reference value. Generate separate in-memory test credentials in every deployment. Seal and reopen each transcript using the existing library, then require exact byte equality. Print the synthetic observations only after the complete run passes.
4. Compare against Python calculations, the catalogue, stage IDs and prior observation table. A changed value, missing or repeated ID, foreign operation or unexpected extra line blocks acceptance. Each language has its own fixtures. Equal outputs establish illustration parity only. They cannot prove equivalent inputs, real source provenance or correct behavior on arbitrary documents.
5. Domain exercises retain NOT RUN. Independent testers must still collect the evidence specified in each application profile. An exception result can equal the nominal result when the invariant preserves the previous state. For example, ES-R03 retains revision 3 after an old closure arrives.

## Reproduce from the sector-mcp directory

Use an approved toolchain and a prepopulated locked dependency cache. Run in an isolated laboratory checkout.

```sh
python -B review/check.py
cd crypto
cargo fmt --check
cargo test --frozen --all-targets
cargo test --frozen --release --all-targets
cargo run --frozen --release --example sector_review | python -B ../review/compare_rust.py
```

The comparer expects all 144 rows. In CI, pipefail must also propagate command failures. No production material is accepted. The executable has no cryptographic export or operational authority. In-memory recovery and matching digests cannot prove external completeness or provide independent key custody.
