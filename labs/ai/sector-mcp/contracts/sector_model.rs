//! Executable design check only. No MCP, signature verification, keys or authority.
//! Build with rustc --edition=2021 --test sector_model.rs -o sector_model_test
#![forbid(unsafe_code)]
#![deny(warnings)]
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Classification {
    ScopeMismatch,
    UnknownOperation,
    CandidateForFurtherChecks,
}
#[derive(Debug)]
pub struct Scope {
    pub sector: &'static str,
    pub deployment: &'static str,
    pub account: &'static str,
    pub root: &'static str,
    pub observations: [&'static str; 3],
}
impl Scope {
    /// Inputs must ultimately come from verified sources. No ALLOW transition exists here.
    pub fn classify(&self, deployment: &str, sector: &str, op: &str) -> Classification {
        if deployment != self.deployment || sector != self.sector {
            return Classification::ScopeMismatch;
        }
        if !self.observations.contains(&op) {
            return Classification::UnknownOperation;
        }
        Classification::CandidateForFurtherChecks
    }
}
// The table is a review fixture. A deployment links just one approved scope.
pub static SCOPES: [Scope; 16] = [
    Scope {
        sector: "chemical",
        deployment: "lab-us-chem-01",
        account: "lab_chem",
        root: "D/usa/chem/01",
        observations: [
            "usa.chem.calibration_window",
            "usa.chem.assay_binding",
            "usa.chem.recipe_history",
        ],
    },
    Scope {
        sector: "commercial_facilities",
        deployment: "lab-us-cf-01",
        account: "lab_cf",
        root: "D/usa/cf/01",
        observations: [
            "usa.cf.admission_balance",
            "usa.cf.zone_coverage",
            "usa.cf.event_overlap",
        ],
    },
    Scope {
        sector: "communications",
        deployment: "lab-us-comms-01",
        account: "lab_comms",
        root: "D/usa/comms/01",
        observations: [
            "usa.comms.alias_union",
            "usa.comms.outage_bounds",
            "usa.comms.endpoint_restore",
        ],
    },
    Scope {
        sector: "critical_manufacturing",
        deployment: "lab-us-mfg-01",
        account: "lab_mfg",
        root: "D/usa/mfg/01",
        observations: [
            "usa.mfg.traveler_binding",
            "usa.mfg.lot_reachability",
            "usa.mfg.measurement_interval",
        ],
    },
    Scope {
        sector: "dams",
        deployment: "lab-us-dam-01",
        account: "lab_dam",
        root: "D/usa/dam/01",
        observations: [
            "usa.dam.datum_comparison",
            "usa.dam.source_independence",
            "usa.dam.roster_coverage",
        ],
    },
    Scope {
        sector: "defense_industrial_base",
        deployment: "lab-us-dib-01",
        account: "lab_dib",
        root: "D/usa/dib/01",
        observations: [
            "usa.dib.order_scope",
            "usa.dib.supplier_scope",
            "usa.dib.summary_fields",
        ],
    },
    Scope {
        sector: "emergency_services",
        deployment: "lab-us-es-01",
        account: "lab_es",
        root: "D/usa/es/01",
        observations: [
            "usa.es.incident_link",
            "usa.es.handover_owner",
            "usa.es.case_replay",
        ],
    },
    Scope {
        sector: "energy",
        deployment: "lab-us-en-01",
        account: "lab_en",
        root: "D/usa/en/01",
        observations: [
            "usa.en.service_union",
            "usa.en.interruption_union",
            "usa.en.supply_confirmation",
        ],
    },
    Scope {
        sector: "financial_services",
        deployment: "lab-us-fin-01",
        account: "lab_fin",
        root: "D/usa/fin/01",
        observations: [
            "usa.fin.retry_identity",
            "usa.fin.currency_balance",
            "usa.fin.finality_review",
        ],
    },
    Scope {
        sector: "food_agriculture",
        deployment: "lab-us-fa-01",
        account: "lab_fa",
        root: "D/usa/fa/01",
        observations: [
            "usa.fa.lot_descendants",
            "usa.fa.pack_balance",
            "usa.fa.logger_coverage",
        ],
    },
    Scope {
        sector: "government_facilities",
        deployment: "lab-us-govf-01",
        account: "lab_govf",
        root: "D/usa/govf/01",
        observations: [
            "usa.govf.site_overlap",
            "usa.govf.shift_binding",
            "usa.govf.docket_difference",
        ],
    },
    Scope {
        sector: "healthcare",
        deployment: "lab-us-hph-01",
        account: "lab_hph",
        root: "D/usa/hph/01",
        observations: [
            "usa.hph.encounter_join",
            "usa.hph.result_predecessor",
            "usa.hph.task_receipt",
        ],
    },
    Scope {
        sector: "information_technology",
        deployment: "lab-us-it-01",
        account: "lab_it",
        root: "D/usa/it/01",
        observations: [
            "usa.it.build_tuple",
            "usa.it.citation_scope",
            "usa.it.archive_match",
        ],
    },
    Scope {
        sector: "nuclear",
        deployment: "lab-us-nuc-01",
        account: "lab_nuc",
        root: "D/usa/nuc/01",
        observations: [
            "usa.nuc.edition_history",
            "usa.nuc.reviewer_distinct",
            "usa.nuc.manifest_coverage",
        ],
    },
    Scope {
        sector: "transportation",
        deployment: "lab-us-trans-01",
        account: "lab_trans",
        root: "D/usa/trans/01",
        observations: [
            "usa.trans.journey_interval",
            "usa.trans.transfer_margin",
            "usa.trans.notice_alignment",
        ],
    },
    Scope {
        sector: "water",
        deployment: "lab-us-water-01",
        account: "lab_water",
        root: "D/usa/water/01",
        observations: [
            "usa.water.service_accession",
            "usa.water.qualifier_match",
            "usa.water.field_confirmation",
        ],
    },
];
#[cfg(test)]
mod tests {
    use super::*;
    use std::collections::BTreeSet;
    use Classification::*;
    #[test]
    fn domains_are_unique() {
        for key in [
            |s: &Scope| s.sector,
            |s: &Scope| s.deployment,
            |s: &Scope| s.account,
            |s: &Scope| s.root,
        ] {
            assert_eq!(SCOPES.iter().map(key).collect::<BTreeSet<_>>().len(), 16);
        }
        assert_eq!(
            SCOPES
                .iter()
                .flat_map(|s| s.observations)
                .collect::<BTreeSet<_>>()
                .len(),
            48
        );
    }
    #[test]
    fn all_48_local_names_require_further_checks() {
        for s in &SCOPES {
            for op in s.observations {
                assert_eq!(
                    s.classify(s.deployment, s.sector, op),
                    CandidateForFurtherChecks
                );
            }
        }
    }
    #[test]
    fn reject_720_foreign_operation_pairs() {
        let mut probes = 0;
        for s in &SCOPES {
            for other in &SCOPES {
                if s.sector != other.sector {
                    for op in other.observations {
                        assert_eq!(s.classify(s.deployment, s.sector, op), UnknownOperation);
                        probes += 1;
                    }
                }
            }
        }
        assert_eq!(probes, 720);
    }
    #[test]
    fn mismatched_deployment_or_registry() {
        for s in &SCOPES {
            for other in &SCOPES {
                if s.sector != other.sector {
                    assert_eq!(
                        s.classify(other.deployment, s.sector, s.observations[0]),
                        ScopeMismatch
                    );
                    assert_eq!(
                        s.classify(s.deployment, other.sector, s.observations[0]),
                        ScopeMismatch
                    );
                }
            }
        }
    }
    #[test]
    fn control_operations_are_never_in_the_catalogue() {
        for s in &SCOPES {
            for op in [
                "approve",
                "deny",
                "load_keys",
                "rotate",
                "decrypt",
                "dispatch",
                "reset",
                "cai_approve",
                "*",
                "",
            ] {
                assert_eq!(s.classify(s.deployment, s.sector, op), UnknownOperation);
            }
        }
    }
    #[test]
    fn reject_aliases_and_trailing_bytes() {
        for s in &SCOPES {
            for name in s.observations {
                for t in [
                    name.to_uppercase(),
                    format!("{name} "),
                    format!("{name}\0"),
                    format!("{name}/x"),
                ] {
                    assert_eq!(s.classify(s.deployment, s.sector, &t), UnknownOperation);
                }
            }
        }
    }
}
