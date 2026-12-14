//! Continuity of a public service across a building outage. Synthetic records only.
//! GOVF-R01 site_overlap — Facilities record → tenant continuity board.
//! GOVF-R02 shift_binding — Temporary roster → service permissions review.
//! GOVF-R03 docket_difference — Offline receipts → restored service queue.
use super::common::{covers, flag, gaps};

// Return R01, R02 and R03 in catalogue order.
pub(super) fn calculate(stage: super::Stage) -> [String; 3] {
    let i = stage as usize;

    let mut windows = vec![(0, 5); 3];
    if i != 1 {
        windows.push(if i == 0 { (0, 5) } else { (4, 6) });
    }
    let overlap = windows
        .iter()
        .fold((i32::MIN, i32::MAX), |(lo, hi), &(a, b)| {
            (lo.max(a), hi.min(b))
        });
    let (start, at, end) = [(540, 719, 720), (540, 720, 720), (720, 720, 900)][i];
    let receipts = [
        vec![1, 2, 3, 4, 5, 6, 7, 8],
        vec![1, 2, 3, 4, 5, 5, 7, 8],
        vec![1, 2, 3, 4, 5, 5, 7, 8, 6],
    ];
    [
        flag(windows.len() == 4 && overlap.0 < overlap.1),
        flag(covers(start, end, at, 0)),
        format!("{:?}", gaps(8, &receipts[i])),
    ]
}
