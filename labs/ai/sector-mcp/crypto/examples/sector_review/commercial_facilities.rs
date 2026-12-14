//! Venue occupancy reconciliation during a tenant event. Synthetic records only.
//! CF-R01 admission_balance — Ticketing feed → admissions ledger.
//! CF-R02 zone_coverage — Tenant floor map → building dashboard.
//! CF-R03 event_overlap — Contractor calendar → maintenance review.
use super::common::{entries, flag, number};

// Return R01, R02 and R03 in catalogue order.
pub(super) fn calculate(stage: super::Stage) -> [String; 3] {
    let i = stage as usize;

    let mut readings: Vec<_> = (0..16)
        .map(|id| (id, if id < 12 { 1 } else { -1 }))
        .collect();
    if i > 0 {
        readings.push((0, if i == 1 { -1 } else { 1 }));
    }
    let assignments = [
        [(1, "A"), (2, "B")],
        [(2, "A"), (2, "B")],
        [(2, "A"), (1, "B")],
    ][i];
    let [a, b] = assignments;
    let occupied_until = 1020_i64;
    [
        number(entries(&readings).and_then(|x| x.checked_add(30))),
        flag(a.0 != b.0 && a.1 != b.1),
        (occupied_until - [1020, 1005, 1030][i]).max(0).to_string(),
    ]
}
