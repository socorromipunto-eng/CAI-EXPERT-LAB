//! Reconciliation of a payment batch after delayed acknowledgements. Synthetic records only.
//! FIN-R01 retry_identity — Payment intake → instruction ledger.
//! FIN-R02 currency_balance — Clearing file → reconciliation worksheet.
//! FIN-R03 finality_review — Settlement status → exception closure.
use super::common::{count, entries, number};

// Return R01, R02 and R03 in catalogue order.
pub(super) fn calculate(stage: super::Stage) -> [String; 3] {
    let i = stage as usize;

    let retry = entries(&[(1, 1250), (1, [1250, 1520, 1250][i])]);
    // Each tuple is one currency bucket in integer minor units. Never net across currencies.
    let buckets = [
        vec![(10000, 8500, 1500)],
        vec![(10000, 8480, 1500), (980, 1000, 0)],
        vec![(10000, 8500, 1500), (980, 980, 0)],
    ];
    let breaks = buckets[i]
        .iter()
        .filter(|(input, posted, rejected)| *input != posted + rejected)
        .count();
    let states = [
        "confirmed",
        "confirmed",
        ["receipt", "preparer", "rejected"][i],
    ];
    [
        number(retry),
        breaks.to_string(),
        format!(
            "({}, {})",
            count(&states, "confirmed"),
            count(&states, "rejected")
        ),
    ]
}
