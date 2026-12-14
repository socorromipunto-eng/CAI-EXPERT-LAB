//! Passenger continuity across an intermodal transfer. Synthetic records only.
//! TRANS-R01 journey_interval — Operator timetable → journey correlation.
//! TRANS-R02 transfer_margin — Assistance roster → transfer assessment.
//! TRANS-R03 notice_alignment — Operator bulletin → passenger channel.
use super::common::count;

// Return R01, R02 and R03 in catalogue order.
pub(super) fn calculate(stage: super::Stage) -> [String; 3] {
    let i = stage as usize;

    // Minutes relative to the fixture service day. An ambiguous offset has no UTC value.
    let (a, b): (Option<i64>, Option<i64>) = [
        (Some(1435), Some(1450)),
        (None, None),
        (Some(370), Some(385)),
    ][i];
    let gap = a
        .zip(b)
        .and_then(|(x, y)| y.checked_sub(x))
        .filter(|v| *v >= 0);
    let available = [15, 11, 18][i];
    let channels = [[8, 8, 8], [8, 7, 8], [8, 8, 8]][i];
    [
        gap.map_or_else(|| "None".into(), |v| format!("{v}.0")),
        (available - 6 - 7).to_string(),
        count(&channels, 8).to_string(),
    ]
}
