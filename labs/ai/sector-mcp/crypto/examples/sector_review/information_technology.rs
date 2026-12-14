//! Release provenance and tenant isolation in a shared platform. Synthetic records only.
//! IT-R01 build_tuple — Source revision → build attestation.
//! IT-R02 citation_scope — Tenant help desk → support summary.
//! IT-R03 archive_match — Archive inventory → recovery review.
use super::common::flag;

// Return R01, R02 and R03 in catalogue order.
pub(super) fn calculate(stage: super::Stage) -> [String; 3] {
    let i = stage as usize;

    let build = ("S7", ["M7", "M6", "M7"][i], "A7");
    let owners = [vec!["T1", "T1"], vec!["T1", "T1", "T2"], vec!["T1", "T1"]];
    let scoped = if owners[i].iter().all(|o| *o == "T1") {
        owners[i].len()
    } else {
        0
    };
    let archive = ("A6", 4, ["H6", "HX", "H6"][i], 12);
    [
        flag(build == ("S7", "M7", "A7")),
        scoped.to_string(),
        flag(archive == ("A6", 4, "H6", 12)),
    ]
}
