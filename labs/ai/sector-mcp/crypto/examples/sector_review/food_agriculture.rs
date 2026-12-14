//! Traceability across transformation, distribution and returns. Synthetic records only.
//! FA-R01 lot_descendants — Receiving log → transformation record.
//! FA-R02 pack_balance — Packing ledger → distribution balance.
//! FA-R03 logger_coverage — Carrier record → custody review.
use super::common::{flag, gaps};
use std::collections::BTreeSet;

// Return R01, R02 and R03 in catalogue order.
pub(super) fn calculate(stage: super::Stage) -> [String; 3] {
    let i = stage as usize;

    let edges = [
        vec![("C", "D"), ("C", "E")],
        vec![("C", "D")],
        vec![("C", "E"), ("C", "D")],
    ];
    let children: BTreeSet<_> = edges[i]
        .iter()
        .filter(|link| link.0 == "C")
        .map(|link| link.1)
        .collect();
    let units_per_pack = [12, 10, 12][i];
    let intervals = [
        vec![1, 2, 3, 4, 5, 6],
        vec![1, 2, 3, 3, 5, 6],
        vec![1, 2, 3, 3, 5, 6, 4],
    ];
    [
        flag(children == BTreeSet::from(["D", "E"])),
        (10 * units_per_pack - 90 - 30).to_string(),
        format!("{:?}", gaps(6, &intervals[i])),
    ]
}
