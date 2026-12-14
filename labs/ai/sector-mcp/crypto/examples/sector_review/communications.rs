//! Service-impact attribution across carrier boundaries. Synthetic records only.
//! COMMS-R01 alias_union — Wholesale ticket → retail inventory.
//! COMMS-R02 outage_bounds — Availability probes → duration worksheet.
//! COMMS-R03 endpoint_restore — Service dependency map → incident review.
use super::common::{count, flag, number};
use std::collections::BTreeSet;

// Return R01, R02 and R03 in catalogue order.
pub(super) fn calculate(stage: super::Stage) -> [String; 3] {
    let i = stage as usize;

    let partners = [
        vec![Some('B'), Some('C'), Some('D')],
        vec![Some('B'), Some('C'), Some('D'), None],
        vec![Some('B'), Some('C'), Some('D'), Some('D')],
    ];
    let aliases = &partners[i];
    let services: BTreeSet<_> = "ABC"
        .chars()
        .chain(aliases.iter().flatten().copied())
        .collect();
    let (last_good, first_bad, last_bad, next_good) = (0, 2, 7, [Some(9), None, Some(12)][i]);
    let classes: BTreeSet<_> = ["ab", "a", "abb"][i].chars().collect();
    [
        format!("({}, {})", services.len(), count(aliases, None)),
        format!(
            "({}, {})",
            last_bad - first_bad,
            number(next_good.map(|n| n - last_good))
        ),
        flag(classes == BTreeSet::from(['a', 'b'])),
    ]
}
