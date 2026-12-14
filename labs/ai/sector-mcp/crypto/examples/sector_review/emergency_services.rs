//! Emergency incident handover without loss of ownership. Synthetic records only.
//! ES-R01 incident_link — Call intake → dispatch case correlation.
//! ES-R02 handover_owner — Mutual-aid queue → responsibility board.
//! ES-R03 case_replay — Offline log → restored case view.
use super::common::flag;
use std::collections::BTreeSet;

// Return R01, R02 and R03 in catalogue order.
pub(super) fn calculate(stage: super::Stage) -> [String; 3] {
    let i = stage as usize;

    let incidents = BTreeSet::from([("A", 42), ("B", 42)]);
    let proposed = ["separate", "proximity-merge", "related-link"][i];
    let state = ["offered", "receipt", "accepted"][i];
    let accepted: BTreeSet<_> = [(1, "accepted"), (2, "accepted"), (3, state), (3, state)]
        .into_iter()
        .filter(|x| x.1 == "accepted")
        .map(|x| x.0)
        .collect();
    let mut history = vec![(1, "open"), (2, "closed"), (3, "open")];
    if i > 0 {
        history.push(history[i]);
    }
    let latest = history
        .iter()
        .max_by_key(|x| x.0)
        .expect("nonempty fixture");
    [
        format!(
            "({}, {})",
            incidents.len(),
            flag(proposed == "proximity-merge")
        ),
        accepted.len().to_string(),
        format!("({}, '{}')", latest.0, latest.1),
    ]
}
