//! Observation continuity and emergency-plan readiness. Synthetic records only.
//! DAM-R01 datum_comparison — Survey control register → trend worksheet.
//! DAM-R02 source_independence — Instrument summary → inspection register.
//! DAM-R03 roster_coverage — Emergency plan registry → exercise roster.
use super::common::count;
use std::collections::BTreeSet;

// Return R01, R02 and R03 in catalogue order.
pub(super) fn calculate(stage: super::Stage) -> [String; 3] {
    let i = stage as usize;

    let datum = [Some("D1"), None, Some("D1")][i];
    let delta = if datum == Some("D1") {
        format!("Decimal('0.{:02}')", 203 - 200)
    } else {
        "None".into()
    };
    let chains: BTreeSet<_> = ["SSF", "SS", "FS"][i].chars().collect();
    let receipts = [[6, 6, 6], [6, 5, 6], [6, 6, 6]][i];
    [
        delta,
        chains.len().to_string(),
        count(&receipts, 6).to_string(),
    ]
}
