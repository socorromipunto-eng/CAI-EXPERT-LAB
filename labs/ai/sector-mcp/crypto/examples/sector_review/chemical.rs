//! Batch genealogy and disposition. Synthetic records only.
//! CHEM-R01 calibration_window — Instrument registry → historian extract.
//! CHEM-R02 assay_binding — Sample intake → laboratory result join.
//! CHEM-R03 recipe_history — Recipe history → quality review queue.
use super::common::{covers, flag};

// Return R01, R02 and R03 in catalogue order.
pub(super) fn calculate(stage: super::Stage) -> [String; 3] {
    let i = stage as usize;

    let (start, at, spread, end) = [
        (0, 3598, 1, 3600),
        (0, 3599, 2, 3600),
        (3600, 3605, 1, 7200),
    ][i];
    let assay = ("A", "B7", "S2", "M4", ["mass", "volume", "mass"][i]);
    let (from, to) = [(420, 540), (550, 600), (420, 540)][i];
    [
        flag(covers(start, end, at, spread)),
        flag(assay == ("A", "B7", "S2", "M4", "mass")),
        flag(covers(from, to, 480, 0)),
    ]
}
