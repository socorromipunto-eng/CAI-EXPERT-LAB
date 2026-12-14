//! Traceable sampling and continuity across two utility services. Synthetic records only.
//! WATER-R01 service_accession — Sampling calendar → chain of custody.
//! WATER-R02 qualifier_match — Laboratory export → amended observation view.
//! WATER-R03 field_confirmation — Maintenance closure → service continuity report.
use super::common::flag;
use std::collections::BTreeSet;

// Return R01, R02 and R03 in catalogue order.
pub(super) fn calculate(stage: super::Stage) -> [String; 3] {
    let i = stage as usize;

    let service = ["D", "W", "D"][i];
    let distinct: BTreeSet<_> = [(1, "D"), (2, "D"), (3, service), (4, "D"), (4, "D")]
        .into_iter()
        .filter(|(id, s)| *s == "D" && (1..=4).contains(id))
        .map(|(id, _)| id)
        .collect();
    let (qualifier, value) = (["=", "<", "="][i], 500);
    let times = [(1, 2), (3, 4), (5, [6, 4, 7][i])];
    [
        distinct.len().to_string(),
        flag(qualifier == "=" && value == 5 * 1000 / 10),
        times
            .iter()
            .filter(|(end, seen)| end < seen)
            .count()
            .to_string(),
    ]
}
