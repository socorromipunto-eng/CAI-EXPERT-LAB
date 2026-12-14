//! Service restoration accounting across operator handoffs. Synthetic records only.
//! EN-R01 service_union — Topology snapshot → customer impact set.
//! EN-R02 interruption_union — Interruption ledger → duration report.
//! EN-R03 supply_confirmation — Priority service register → recovery board.
use super::common::{count, number, union_minutes};
use std::collections::BTreeSet;

// Return R01, R02 and R03 in catalogue order.
pub(super) fn calculate(stage: super::Stage) -> [String; 3] {
    let i = stage as usize;

    let (one, two) = [(1, 1), (1, 2), (2, 2)][i];
    let ids: BTreeSet<_> = (0..8).chain(6..11).collect();
    let a = union_minutes(&[(0, Some(10)), (6, [Some(12), None, Some(12)][i])]);
    let minutes = a.and_then(|v| v.checked_add(union_minutes(&[(2, Some(5))])?));
    let observations = ["normal", "normal", ["backup", "unknown", "normal"][i]];
    [
        number((one == two).then_some(ids.len() as i64)),
        number(minutes),
        format!(
            "({}, {})",
            count(&observations, "normal"),
            count(&observations, "unknown")
        ),
    ]
}
