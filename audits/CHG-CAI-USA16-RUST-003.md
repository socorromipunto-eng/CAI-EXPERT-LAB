# CHG-CAI-USA16-RUST-003 · Sector calculations and review index

**14 December 2026 · Research laboratory · HOLD**

Owner and signature authority — Antonio José Socorro Marín. The owner requested sector detail, Rust code and publication to the review branch. AI assistance covered the example implementation, documentation, fixture comparison, verification and packaging. Independent technical acceptance and governance review are pending. Prior decisions and audit records retain their original dates.

## Published baseline

[PR 5](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/pull/5) head 9bcf8e3d52dcf5b40a5200f8aa22becb8661d057 contains the exact audited tree 63eacdeca48a641aecef783704499f14398506b1. The SSH signature verified against the previously recorded owner fingerprint. [Run 49301050230](https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/actions/runs/49301050230) passed eight jobs including the Rust checks. This evidence applies only to that revision. No review approval was recorded at inspection.

## Technical review

The [index](../labs/ai/sector-mcp/SECTORS.md) ties 16 profiles, MCP designs, diagrams and 32 original engine examples to 16 new Rust modules. See the [calculation contract](../labs/ai/sector-mcp/crypto/examples/sector_review/README.md) for the reproducible procedure. Each module calculates three selected invariants at each of three stages. The driver routes labels through the existing classifier, signs and encrypts one transcript per sector and checks the recovered bytes with ephemeral keys. No cryptographic primitive or dependency was changed.

Linux results on the candidate using Rust 1.100.1 and Python 3.12 include the following.

| Check | Result |
|---|---|
| Engine Ruff, compilation, pytest | Passed with 716 passed and 4 expected failures |
| Rust formatting, frozen debug and release | Passed in each build with 11 library tests and 11 example tests, including the six existing routing tests |
| Cross-language comparison | 144 distinct observations matched on sector, deployment, operation, case ID and value |
| Separate negative trials | Removing a row, duplicating a row, changing sector, substituting an operation and altering a result were each rejected |

The CI workflow retains standalone router checks and adds example coverage and output comparison. A new run is required on the signed head. Do not add inherited tests to the total twice.

## Governance review

Scope is the root README, engine workflow, this record, the sector laboratory index, README, 16 design links, package manifest, Rust example directory and Python result comparer. No edits to CORE, overlays, legal records, operational engine behavior, dependency lock or prior evidence. The main risk is treating fixed-input examples as deployed controls. A shared error in the specification can affect both languages. Require independent data and human validation of the original 144 scenarios. No external witness, live MCP process, actuator, approver identity or production key lifecycle is provided. The four chain limitations remain open. The project release decision remains HOLD.

For review compare the per-file digests and staged Git tree with the signed parent. Stop on changes outside scope or any test disagreement. For rollback before merge, withdraw this change or sign a separate revert on the review branch and repeat the baseline checks. Preserve history and prior evidence. The owner must verify the resulting remote commit before relying on its CI run.
