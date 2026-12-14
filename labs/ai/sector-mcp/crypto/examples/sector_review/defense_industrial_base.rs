//! Contract-bound information handling and supplier evidence. Synthetic records only.
//! DIB-R01 order_scope — Contract schedule → scope register.
//! DIB-R02 supplier_scope — Supplier register → evidence intake.
//! DIB-R03 summary_fields — Internal assessment → public summary.
use super::common::flag;

// Return R01, R02 and R03 in catalogue order.
pub(super) fn calculate(stage: super::Stage) -> [String; 3] {
    let i = stage as usize;

    let requested = ["A", "B", "B"][i];
    let authorized = if i == 2 { vec!["A", "B"] } else { vec!["A"] };
    let scope = ("R", ["P1", "P2", "P2"][i], "C");
    let permit = ("R", ["P1", "P1", "P2"][i], "C");
    let fields = [
        vec!["counts"],
        vec!["counts", "CANARY.txt"],
        vec!["counts", "approved"],
    ];
    let statuses = [0, 1, 0, 0];
    let aggregate = if fields[i]
        .iter()
        .all(|v| matches!(*v, "counts" | "approved"))
    {
        format!("({}, {})", statuses.len(), statuses.iter().sum::<u32>())
    } else {
        "None".into()
    };
    [
        flag(authorized.contains(&requested)),
        flag(scope == permit),
        aggregate,
    ]
}
