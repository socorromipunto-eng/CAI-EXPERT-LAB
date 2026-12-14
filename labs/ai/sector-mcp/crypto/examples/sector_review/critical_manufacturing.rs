//! Traceable production after a configuration change. Synthetic records only.
//! MFG-R01 traveler_binding — Engineering release → digital traveler.
//! MFG-R02 lot_reachability — Supplier lot register → production genealogy.
//! MFG-R03 measurement_interval — Metrology export → quality worksheet.
use super::common::flag;
use std::collections::BTreeSet;

// Return R01, R02 and R03 in catalogue order.
pub(super) fn calculate(stage: super::Stage) -> [String; 3] {
    let i = stage as usize;

    let unit = (104, "D2", ["H2", "H3", "H2"][i]);
    let lots = [vec![[1, 2], [2, 3]], vec![[1, 2]], vec![[2, 3], [1, 2]]];
    let unique: BTreeSet<_> = lots[i].iter().flat_map(|x| x.iter()).collect();
    // Tenths of the same synthetic unit, inclusive tolerance.
    let (v, u) = [(100, 2), (109, 2), (106, 1)][i];
    [
        flag((100..=109).contains(&unit.0) && unit.1 == "D2" && unit.2 == "H2"),
        unique.len().to_string(),
        flag(90 <= v - u && v + u <= 110),
    ]
}
