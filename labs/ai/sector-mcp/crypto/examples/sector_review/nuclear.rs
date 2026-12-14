//! Independent records review for a simulated assurance package. Synthetic records only.
//! NUC-R01 edition_history — Document master → training package.
//! NUC-R02 reviewer_distinct — Qualification roster → review assignment.
//! NUC-R03 manifest_coverage — Evidence inventory → completeness statement.
use super::common::flag;
use std::collections::BTreeSet;

// Return R01, R02 and R03 in catalogue order.
pub(super) fn calculate(stage: super::Stage) -> [String; 3] {
    let i = stage as usize;

    let revision = ["R2", "R3", "R2"][i];
    let token = ["P2", "alias-P1", "P3"][i];
    let reviewer = match token {
        "alias-P1" => "P1",
        id => id,
    };
    let required: BTreeSet<_> = "ABCD".chars().collect();
    let current: BTreeSet<_> = ["ABCD", "ABDD", "ABDC"][i].chars().collect();
    [
        flag(revision == "R2"),
        flag(reviewer != "P1"),
        required.intersection(&current).count().to_string(),
    ]
}
