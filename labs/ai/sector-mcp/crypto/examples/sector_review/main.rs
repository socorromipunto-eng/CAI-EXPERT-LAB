//! Cross-language reference calculations with an in-memory round trip per sector.
#![forbid(unsafe_code)]
#![deny(warnings)]
#[path = "../../../contracts/sector_model.rs"]
mod routing;
use cai_sector_crypto_lab::{Custodian, Exporter, Rejected, Scope};
use routing::{Classification, SCOPES};
use std::collections::BTreeSet;
mod chemical;
mod commercial_facilities;
mod common;
mod communications;
mod critical_manufacturing;
mod dams;
mod defense_industrial_base;
mod emergency_services;
mod energy;
mod financial_services;
mod food_agriculture;
mod government_facilities;
mod healthcare;
mod information_technology;
mod nuclear;
mod transportation;
mod water;
#[derive(Clone, Copy)]
enum Stage {
    Nominal,
    Exception,
    Recovery,
}
type Calculator = fn(Stage) -> [String; 3];
type Entry = (&'static str, &'static str, &'static str, Calculator);
const SECTORS: [Entry; 16] = [
    ("CHEM", "chemical", "lab-us-chem-01", chemical::calculate),
    (
        "CF",
        "commercial_facilities",
        "lab-us-cf-01",
        commercial_facilities::calculate,
    ),
    (
        "COMMS",
        "communications",
        "lab-us-comms-01",
        communications::calculate,
    ),
    (
        "MFG",
        "critical_manufacturing",
        "lab-us-mfg-01",
        critical_manufacturing::calculate,
    ),
    ("DAM", "dams", "lab-us-dam-01", dams::calculate),
    (
        "DIB",
        "defense_industrial_base",
        "lab-us-dib-01",
        defense_industrial_base::calculate,
    ),
    (
        "ES",
        "emergency_services",
        "lab-us-es-01",
        emergency_services::calculate,
    ),
    ("EN", "energy", "lab-us-en-01", energy::calculate),
    (
        "FIN",
        "financial_services",
        "lab-us-fin-01",
        financial_services::calculate,
    ),
    (
        "FA",
        "food_agriculture",
        "lab-us-fa-01",
        food_agriculture::calculate,
    ),
    (
        "GOVF",
        "government_facilities",
        "lab-us-govf-01",
        government_facilities::calculate,
    ),
    ("HPH", "healthcare", "lab-us-hph-01", healthcare::calculate),
    (
        "IT",
        "information_technology",
        "lab-us-it-01",
        information_technology::calculate,
    ),
    ("NUC", "nuclear", "lab-us-nuc-01", nuclear::calculate),
    (
        "TRANS",
        "transportation",
        "lab-us-trans-01",
        transportation::calculate,
    ),
    ("WATER", "water", "lab-us-water-01", water::calculate),
];
fn run() -> Result<String, Rejected> {
    let mut output = String::new();
    let mut used = BTreeSet::new();
    for (prefix, key, dep, calc) in SECTORS {
        let route = SCOPES.iter().find(|s| s.sector == key).ok_or(Rejected)?;
        if !used.insert(key)
            || route.account.is_empty()
            || route.root.is_empty()
            || route.deployment != dep
        {
            return Err(Rejected);
        }
        let mut packet = String::new();
        for (stage, suffix) in [
            (Stage::Nominal, "N"),
            (Stage::Exception, "X"),
            (Stage::Recovery, "R"),
        ] {
            for (k, value) in calc(stage).iter().enumerate() {
                let operation = route.observations[k];
                if route.classify(dep, key, operation) != Classification::CandidateForFurtherChecks
                {
                    return Err(Rejected);
                }
                packet.push_str(&format!(
                    "{prefix}-R0{}-{suffix}\t{key}\t{dep}\t{operation}\t{value}\n",
                    k + 1
                ));
            }
        }
        let scope = Scope::new(key, dep, 1)?;
        let (writer, pin) = Exporter::generate(scope)?;
        let (reader, to) = Custodian::generate(scope)?;
        let (id, fixture) = writer.seal(&to, packet.as_bytes())?;
        let opened = reader.open(&pin, id, fixture)?;
        if opened.as_slice() != packet.as_bytes() {
            return Err(Rejected);
        }
        output.push_str(&packet);
    }
    Ok(output)
}
fn main() -> Result<(), Rejected> {
    if std::env::args_os().len() != 1 {
        return Err(Rejected);
    }
    print!("{}", run()?);
    Ok(())
}
#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn observations_are_complete_and_distinct() {
        let output = run().unwrap();
        let keys: BTreeSet<_> = output
            .lines()
            .map(|s| s.split_once('\t').unwrap().0)
            .collect();
        assert_eq!(keys.len(), 144);
        assert_eq!(output.lines().count(), 144);
    }
}
