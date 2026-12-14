//! Clinical information continuity during record-system downtime. Synthetic records only.
//! HPH-R01 encounter_join — Encounter directory → laboratory inbox.
//! HPH-R02 result_predecessor — Result history → review worksheet.
//! HPH-R03 task_receipt — Downtime forms → restored work queue.
use super::common::{flag, gaps, number};

// Return R01, R02 and R03 in catalogue order.
pub(super) fn calculate(stage: super::Stage) -> [String; 3] {
    let i = stage as usize;

    let accession = (["A", "B", "A"][i], 7, "E2", "L9");
    let reports = [vec![1, 2], vec![2], vec![2, 1]];
    let latest = reports[i]
        .iter()
        .copied()
        .max()
        .filter(|v| gaps(*v, &reports[i]).is_empty());
    let acks: Vec<u16> = (1..=[9, 8, 9][i]).collect();
    [
        flag(accession == ("A", 7, "E2", "L9")),
        number(latest.map(i64::from)),
        gaps(9, &acks).len().to_string(),
    ]
}
