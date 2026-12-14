# USA sector laboratory · Engineering and Rust index

[Security and reporting](../../../SECURITY.md) · [Authorship and governance](../../../AI-GOVERNANCE.md) · [License](../../../LICENSE.md) · [Confidentiality](../../../legal/CAI-Confidentiality-and-Disclosure-Rules.md)

**Project creator and owner** — Antonio José Socorro Marín. Use fictional inputs only. See the [change record](../../../audits/CHG-CAI-USA16-VISIBILITY-004.md) for AI assistance and review scope.

**CHG-CAI-USA16-RUST-003 · Offline laboratory · HOLD for deployment**

Start with a sector below. Each row links the engineering profile, proposed MCP interface, diagram, executable reference calculations and original engine examples. Each module returns three values in the same order as its catalogue. Nominal, exception and recovery are separate synthetic inputs. Results match the Python reference on this fixture set. Domain exercises remain unexecuted.

[Architecture](README.md) · [Atlas](CAI-MCP-16-Technical-Atlas.pdf) · [How to run](crypto/examples/sector_review/README.md) · [Driver](crypto/examples/sector_review/main.rs) · [Shared reducers](crypto/examples/sector_review/common.rs) · [Routing](contracts/sector_model.rs) · [Cryptography](crypto/src/lib.rs) · [Crypto tests](crypto/src/tests.rs) · [Independent review worksheet](review/sector-cases.csv)

| Sector profile | MCP design | Diagram | Rust calculation | Examples |
|---|---|---|---|---|
| [Chemical](../../../docs/USA/sector-frameworks/CAI-USA-Chemical-Framework-Application.md) | [CHEM](sectors/cai-usa-chemical.md) | [SVG](diagrams/cai-usa-chemical.svg) | [chemical](crypto/examples/sector_review/chemical.rs) | [1](../../../CAI-Engine/implementation/examples/sectors/chemical-1.json) · [2](../../../CAI-Engine/implementation/examples/sectors/chemical-2.json) |
| [Commercial Facilities](../../../docs/USA/sector-frameworks/CAI-USA-Commercial-Facilities-Framework-Application.md) | [CF](sectors/cai-usa-commercial-facilities.md) | [SVG](diagrams/cai-usa-commercial-facilities.svg) | [commercial_facilities](crypto/examples/sector_review/commercial_facilities.rs) | [1](../../../CAI-Engine/implementation/examples/sectors/commercial_facilities-1.json) · [2](../../../CAI-Engine/implementation/examples/sectors/commercial_facilities-2.json) |
| [Communications](../../../docs/USA/sector-frameworks/CAI-USA-Communications-Framework-Application.md) | [COMMS](sectors/cai-usa-communications.md) | [SVG](diagrams/cai-usa-communications.svg) | [communications](crypto/examples/sector_review/communications.rs) | [1](../../../CAI-Engine/implementation/examples/sectors/communications-1.json) · [2](../../../CAI-Engine/implementation/examples/sectors/communications-2.json) |
| [Critical Manufacturing](../../../docs/USA/sector-frameworks/CAI-USA-Critical-Manufacturing-Framework-Application.md) | [MFG](sectors/cai-usa-critical-manufacturing.md) | [SVG](diagrams/cai-usa-critical-manufacturing.svg) | [critical_manufacturing](crypto/examples/sector_review/critical_manufacturing.rs) | [1](../../../CAI-Engine/implementation/examples/sectors/critical_manufacturing-1.json) · [2](../../../CAI-Engine/implementation/examples/sectors/critical_manufacturing-2.json) |
| [Dams](../../../docs/USA/sector-frameworks/CAI-USA-Dams-Framework-Application.md) | [DAM](sectors/cai-usa-dams.md) | [SVG](diagrams/cai-usa-dams.svg) | [dams](crypto/examples/sector_review/dams.rs) | [1](../../../CAI-Engine/implementation/examples/sectors/dams-1.json) · [2](../../../CAI-Engine/implementation/examples/sectors/dams-2.json) |
| [Defense Industrial Base](../../../docs/USA/sector-frameworks/CAI-USA-Defense-Industrial-Base-Framework-Application.md) | [DIB](sectors/cai-usa-defense-industrial-base.md) | [SVG](diagrams/cai-usa-defense-industrial-base.svg) | [defense_industrial_base](crypto/examples/sector_review/defense_industrial_base.rs) | [1](../../../CAI-Engine/implementation/examples/sectors/defense_industrial_base-1.json) · [2](../../../CAI-Engine/implementation/examples/sectors/defense_industrial_base-2.json) |
| [Emergency Services](../../../docs/USA/sector-frameworks/CAI-USA-Emergency-Services-Framework-Application.md) | [ES](sectors/cai-usa-emergency-services.md) | [SVG](diagrams/cai-usa-emergency-services.svg) | [emergency_services](crypto/examples/sector_review/emergency_services.rs) | [1](../../../CAI-Engine/implementation/examples/sectors/emergency_services-1.json) · [2](../../../CAI-Engine/implementation/examples/sectors/emergency_services-2.json) |
| [Energy](../../../docs/USA/sector-frameworks/CAI-USA-Energy-Framework-Application.md) | [EN](sectors/cai-usa-energy.md) | [SVG](diagrams/cai-usa-energy.svg) | [energy](crypto/examples/sector_review/energy.rs) | [1](../../../CAI-Engine/implementation/examples/sectors/energy-1.json) · [2](../../../CAI-Engine/implementation/examples/sectors/energy-2.json) |
| [Financial Services](../../../docs/USA/sector-frameworks/CAI-USA-Financial-Services-Framework-Application.md) | [FIN](sectors/cai-usa-financial-services.md) | [SVG](diagrams/cai-usa-financial-services.svg) | [financial_services](crypto/examples/sector_review/financial_services.rs) | [1](../../../CAI-Engine/implementation/examples/sectors/financial_services-1.json) · [2](../../../CAI-Engine/implementation/examples/sectors/financial_services-2.json) |
| [Food and Agriculture](../../../docs/USA/sector-frameworks/CAI-USA-Food-and-Agriculture-Framework-Application.md) | [FA](sectors/cai-usa-food-agriculture.md) | [SVG](diagrams/cai-usa-food-agriculture.svg) | [food_agriculture](crypto/examples/sector_review/food_agriculture.rs) | [1](../../../CAI-Engine/implementation/examples/sectors/food_agriculture-1.json) · [2](../../../CAI-Engine/implementation/examples/sectors/food_agriculture-2.json) |
| [Government Services and Facilities](../../../docs/USA/sector-frameworks/CAI-USA-Government-Facilities-Framework-Application.md) | [GOVF](sectors/cai-usa-government-facilities.md) | [SVG](diagrams/cai-usa-government-facilities.svg) | [government_facilities](crypto/examples/sector_review/government_facilities.rs) | [1](../../../CAI-Engine/implementation/examples/sectors/government_facilities-1.json) · [2](../../../CAI-Engine/implementation/examples/sectors/government_facilities-2.json) |
| [Healthcare and Public Health](../../../docs/USA/sector-frameworks/CAI-USA-Healthcare-Framework-Application.md) | [HPH](sectors/cai-usa-healthcare.md) | [SVG](diagrams/cai-usa-healthcare.svg) | [healthcare](crypto/examples/sector_review/healthcare.rs) | [1](../../../CAI-Engine/implementation/examples/sectors/healthcare-1.json) · [2](../../../CAI-Engine/implementation/examples/sectors/healthcare-2.json) |
| [Information Technology](../../../docs/USA/sector-frameworks/CAI-USA-Information-Technology-Framework-Application.md) | [IT](sectors/cai-usa-information-technology.md) | [SVG](diagrams/cai-usa-information-technology.svg) | [information_technology](crypto/examples/sector_review/information_technology.rs) | [1](../../../CAI-Engine/implementation/examples/sectors/information_technology-1.json) · [2](../../../CAI-Engine/implementation/examples/sectors/information_technology-2.json) |
| [Nuclear Reactors, Materials, and Waste](../../../docs/USA/sector-frameworks/CAI-USA-Nuclear-Framework-Application.md) | [NUC](sectors/cai-usa-nuclear.md) | [SVG](diagrams/cai-usa-nuclear.svg) | [nuclear](crypto/examples/sector_review/nuclear.rs) | [1](../../../CAI-Engine/implementation/examples/sectors/nuclear-1.json) · [2](../../../CAI-Engine/implementation/examples/sectors/nuclear-2.json) |
| [Transportation Systems](../../../docs/USA/sector-frameworks/CAI-USA-Transportation-Framework-Application.md) | [TRANS](sectors/cai-usa-transportation.md) | [SVG](diagrams/cai-usa-transportation.svg) | [transportation](crypto/examples/sector_review/transportation.rs) | [1](../../../CAI-Engine/implementation/examples/sectors/transportation-1.json) · [2](../../../CAI-Engine/implementation/examples/sectors/transportation-2.json) |
| [Water and Wastewater Systems](../../../docs/USA/sector-frameworks/CAI-USA-Water-Framework-Application.md) | [WATER](sectors/cai-usa-water.md) | [SVG](diagrams/cai-usa-water.svg) | [water](crypto/examples/sector_review/water.rs) | [1](../../../CAI-Engine/implementation/examples/sectors/water-1.json) · [2](../../../CAI-Engine/implementation/examples/sectors/water-2.json) |

## Reading the calculation results

The table below each operation preserves the original domain exercise and shows the much narrower synthetic reference value separately. Boolean values, counts, integer balances, missing data and identifier sets have different meanings. A positive number can signal an exception. None means unresolved. The field list describes the proposed interface, not a live input schema. Open the source to see exactly which inputs the reducer uses. CSF and CPG references are illustrative. Verify applicability independently.

## CHEM · Batch genealogy and disposition

A quality engineer must decide which batches need manual investigation after an instrument certificate changes. A historian supplies observations, a laboratory system associates samples and a change register owns effective recipe revisions. Only a redacted discrepancy list leaves the exercise. The shift supervisor retains operating authority.

**Review owners** — Quality lead + process safety. **Limit** — No recipe, setpoint or material release.

[Application](../../../docs/USA/sector-frameworks/CAI-USA-Chemical-Framework-Application.md) · [Endpoint design](sectors/cai-usa-chemical.md) · [Diagram](diagrams/cai-usa-chemical.svg) · [Rust source](crypto/examples/sector_review/chemical.rs) · [Sector reference](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.119)

![Chemical — Batch genealogy and disposition. Proposed offline review and evidence flow.](diagrams/cai-usa-chemical.svg)

**Synthetic data only.** Exclude the following from the review package — live instrument tags, actual batch identifiers, recipes and plant settings. [Security and reporting](../../../SECURITY.md)

### CHEM-R01 · Instrument registry → historian extract

**Failure.** A retrospective calibration renewal conceals a gap.

**Rule.** Bind plant, tag, certificate and measurement time. Use validity intervals closed at the start and open at the end. Reject a clock interval crossing expiry.

Proposed operation `usa.chem.calibration_window` · Exception `CERT_INTERVAL_AMBIGUOUS` · CSF 2.0 PR.DS-01 · CPG 1.0.1 1.A

**Input fields** — `plant_id`, `tag_id`, `cert_id`, `acquired_utc`, `uncertainty_ms`, `valid_from`, `valid_until`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| CHEM-R01-N | Tag Q7 sampled 09:59:58 ±1 s under C4 ending 10:00 UTC → one attributable reading. | `True` |
| CHEM-R01-X | 09:59:59 ±2 s overlaps expiry → hold Q7, exclude it from summaries. | `False` |
| CHEM-R01-R | Supply a new observation covered by C5. Keep the uncertain row flagged and admit only its successor. | `True` |

**Retain for review** — Calibration intervals, raw time bounds and exclusion ledger.

### CHEM-R02 · Sample intake → laboratory result join

**Failure.** A reused batch label makes a valid assay appear to belong to another product.

**Rule.** Match site, batch, specimen, method revision and reporting basis. Keep mass and volume fractions separate even when numbers match.

Proposed operation `usa.chem.assay_binding` · Exception `ASSAY_BASIS_CONFLICT` · CSF 2.0 DE.AE-03 · CPG 1.0.1 2.T

**Input fields** — `site_id`, `lot_id`, `specimen_id`, `method_rev`, `basis`, `accession`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| CHEM-R02-N | A/B7/S2/M4 with mass fraction on both sides → one match. | `True` |
| CHEM-R02-X | A/B7/S2/M4 reported by volume or from site B → zero usable matches and one discrepancy. | `False` |
| CHEM-R02-R | Obtain an amended lab record with explicit basis and original accession link. Never infer a conversion factor. | `True` |

**Retain for review** — Accession pair, method ID and mismatch reason.

### CHEM-R03 · Recipe history → quality review queue

**Failure.** The latest revision displaces the recipe actually used.

**Rule.** Resolve effective revision at batch start and require a distinct quality reviewer for a proposed disposition. A change ticket cannot release material.

Proposed operation `usa.chem.recipe_history` · Exception `REVISION_NOT_EFFECTIVE` · CSF 2.0 PR.PS-01 · CPG 1.0.1 2.O

**Input fields** — `batch_start`, `recipe_rev`, `effective_from`, `change_id`, `reviewer_id`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| CHEM-R03-N | B7 starts at 08:00 with R3 valid until 09:00 → cite R3. | `True` |
| CHEM-R03-X | A current R4 ticket at 09:10 is presented for B7 → hold retrospective substitution. | `False` |
| CHEM-R03-R | Quality signs a reconciliation referencing R3 and the R4 transition. Close the discrepancy only, with zero release messages. | `True` |

**Retain for review** — Revision timeline, ticket scope and two role IDs.

**Human challenge.** Ask the process engineer to distinguish a certificate valid now from one valid at acquisition. Give the release reviewer two identically named lots from different plants. Pass only if the reviewer isolates the affected record, preserves the unaffected comparison and routes any recipe question to the change board. Include the supplier certificate as a dependency.

## CF · Venue occupancy reconciliation during a tenant event

A mixed-use venue needs a zone-level discrepancy report during a simulated event handover. Ticket validation, tenant counters and facilities maintenance report different populations. Separate public admissions from staff, repeat scans and people already present. The venue duty manager decides how to investigate. Only the event safety lead can accept a continuity plan.

**Review owners** — Venue duty lead + facilities. **Limit** — No locks, egress or HVAC commands.

[Application](../../../docs/USA/sector-frameworks/CAI-USA-Commercial-Facilities-Framework-Application.md) · [Endpoint design](sectors/cai-usa-commercial-facilities.md) · [Diagram](diagrams/cai-usa-commercial-facilities.svg) · [Rust source](crypto/examples/sector_review/commercial_facilities.rs) · [Sector reference](https://www.cisa.gov/sites/default/files/2023-04/nipp-ssp-commercial-facilities-2015-508.pdf#page=12)

![Commercial Facilities — Venue occupancy reconciliation during a tenant event. Proposed offline review and evidence flow.](diagrams/cai-usa-commercial-facilities.svg)

**Synthetic data only.** Exclude the following from the review package — floor plans, entry credentials, tenant identities and live occupancy traces. [Security and reporting](../../../SECURITY.md)

### CF-R01 · Ticketing feed → admissions ledger

**Failure.** Retries inflate attendance and disguise missing exits.

**Rule.** Deduplicate on event, reader and transaction. Reconcile opening population plus unique entries minus exits for one count window.

Proposed operation `usa.cf.admission_balance` · Exception `SCAN_DIRECTION_CONFLICT` · CSF 2.0 DE.AE-03 · CPG 1.0.1 2.T

**Input fields** — `event_id`, `reader_id`, `tx_id`, `direction`, `opening_count`, `window_id`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| CF-R01-N | Opening 30, 12 distinct entries, 4 exits → provisional count 38. | `38` |
| CF-R01-X | A thirteenth entry repeats an ID with a different direction → flag conflict and withhold the total. | `None` |
| CF-R01-R | Vendor confirms the original direction with a correction ID. Replay yields 38 once. | `38` |

**Retain for review** — Count window, conflicting IDs and recomputation.

### CF-R02 · Tenant floor map → building dashboard

**Failure.** A movable partition changes room names without updating counter coverage.

**Rule.** Use effective layout version and a one-to-one counter-to-zone assignment. Detect unmapped and multiply assigned counters.

Proposed operation `usa.cf.zone_coverage` · Exception `COUNTER_OVERLAP` · CSF 2.0 ID.AM-03 · CPG 1.0.1 1.A

**Input fields** — `layout_rev`, `zone_id`, `counter_id`, `effective_from`, `coverage`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| CF-R02-N | Layout L2 maps C1 and C2 to two distinct rooms → two rooms accounted for. | `True` |
| CF-R02-X | L3 lists C2 under both rooms → suppress combined estimate, identify C2. | `False` |
| CF-R02-R | Facilities supplies an effective map and independent walkthrough record. Restart the interval at the layout change. | `True` |

**Retain for review** — Map versions, coverage exceptions and walkthrough ID.

### CF-R03 · Contractor calendar → maintenance review

**Failure.** A service window overlaps a public event even though its request was approved previously.

**Rule.** Intersect work scope and revised event interval in local civil time with explicit offset. Protect occupied zones from automatic changes.

Proposed operation `usa.cf.event_overlap` · Exception `OCCUPIED_WINDOW` · CSF 2.0 GV.SC-07 · CPG 1.0.1 1.I

**Input fields** — `work_id`, `zone_id`, `start_utc`, `end_utc`, `event_rev`, `buffer_min`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| CF-R03-N | Work in Z1 ends 17:00 and event starts 17:00 with no required buffer in the fixture → zero overlap. | `0` |
| CF-R03-X | Event moves to 16:45 → report 15 minutes of overlap and request joint review. | `15` |
| CF-R03-R | Revised work ticket outside the event window permits review by both parties. No building action follows. | `0` |

**Retain for review** — Offset, zone intersection, revised schedule and acknowledgements.

**Human challenge.** Give the duty manager a ticket vendor outage while facilities staff report a partition change. The team must identify the affected zone and unread interval, keep independent life-safety procedures available and avoid representing a computed total as clearance. Reconcile with an independent manual count before closing the exercise.

## COMMS · Service-impact attribution across carrier boundaries

A communications provider needs a defensible estimate of service impact when two access networks report the same disruption. Inventory, partner trouble tickets and endpoint probes have different identifiers and refresh times. Produce an affected-service set with explicit unknowns for the network operations lead. The reporting officer evaluates obligations separately.

**Review owners** — Network lead + reporting officer. **Limit** — No rerouting or public reporting.

[Application](../../../docs/USA/sector-frameworks/CAI-USA-Communications-Framework-Application.md) · [Endpoint design](sectors/cai-usa-communications.md) · [Diagram](diagrams/cai-usa-communications.svg) · [Rust source](crypto/examples/sector_review/communications.rs) · [Sector reference](https://docs.fcc.gov/public/attachments/FCC-23-57A1.pdf)

![Communications — Service-impact attribution across carrier boundaries. Proposed offline review and evidence flow.](diagrams/cai-usa-communications.svg)

**Synthetic data only.** Exclude the following from the review package — subscriber identifiers, precise network locations and customer traffic. [Security and reporting](../../../SECURITY.md)

### COMMS-R01 · Wholesale ticket → retail inventory

**Failure.** A circuit appears twice through wholesale and retail aliases.

**Rule.** Use customer-service IDs valid at incident time. Count the union separately from unresolved partner aliases.

Proposed operation `usa.comms.alias_union` · Exception `ALIAS_UNRESOLVED` · CSF 2.0 ID.AM-04 · CPG 1.0.1 1.I

**Input fields** — `provider_id`, `alias`, `service_id`, `valid_time`, `incident_id`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| COMMS-R01-N | Sets A,B,C and B,C,D → four distinct service IDs. | `(4, 0)` |
| COMMS-R01-X | Partner adds unmapped X → four confirmed plus one unresolved, never five confirmed. | `(4, 1)` |
| COMMS-R01-R | Partner maps X to D with effective date covering the event. Confirm four and zero unknown. | `(4, 0)` |

**Retain for review** — Alias versions, intersection and unresolved list.

### COMMS-R02 · Availability probes → duration worksheet

**Failure.** Missing observations are silently counted as uptime.

**Rule.** Report duration bounds from last good, first bad, last bad and first subsequent good observation under a stated single-interruption assumption.

Proposed operation `usa.comms.outage_bounds` · Exception `RESTORATION_UNBOUNDED` · CSF 2.0 DE.CM-01 · CPG 1.0.1 2.T

**Input fields** — `service_id`, `probe_id`, `time_utc`, `result`, `clock_origin`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| COMMS-R02-N | Good at minute 0, bad at 2 and 7, good at 9 → duration bounded by 5 and 9 minutes. | `(5, 9)` |
| COMMS-R02-X | No later good observation → leave upper bound open, do not declare restoration. | `(5, None)` |
| COMMS-R02-R | Independent good sample at minute 12 → upper bound 12, retain the original gap and assumption. | `(5, 12)` |

**Retain for review** — Ordered observations, clock basis and interval bounds.

### COMMS-R03 · Service dependency map → incident review

**Failure.** A wholesale closure obscures an unresolved downstream emergency-service dependency.

**Rule.** Separate transport status from service verification. Require an independent endpoint result for each dependent service class.

Proposed operation `usa.comms.endpoint_restore` · Exception `ENDPOINT_UNCONFIRMED` · CSF 2.0 RC.RP-05 · CPG 1.0.1 5.A

**Input fields** — `ticket_id`, `endpoint_token`, `service_class`, `probe_proof`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| COMMS-R03-N | Transport restored and two simulated endpoints confirmed → two verified observations. | `True` |
| COMMS-R03-X | One endpoint remains unknown → hold end-to-end closure and flag its service class. | `False` |
| COMMS-R03-R | A later synthetic endpoint acknowledgement closes only that class after review. No live emergency calls. | `True` |

**Retain for review** — Partner closure, service class and probe attestations.

**Human challenge.** Run an exercise in which a partner declares restoration before independent probes recover. The lead must keep the disputed service open, identify potential emergency-service dependencies and provide a scoped chronology to the reporting officer. Never infer reportability or direct routing from a correlation score.

## MFG · Traceable production after a configuration change

A manufacturer needs to determine which serialized units require reinspection after a change in the approved work package. Engineering owns the design baseline, the manufacturing execution system records actual work and the quality system owns acceptance. Supplier certificates and metrology are independent dependencies. The exercise creates a review list only.

**Review owners** — Manufacturing quality + engineering. **Limit** — No line changes or product disposition.

[Application](../../../docs/USA/sector-frameworks/CAI-USA-Critical-Manufacturing-Framework-Application.md) · [Endpoint design](sectors/cai-usa-critical-manufacturing.md) · [Diagram](diagrams/cai-usa-critical-manufacturing.svg) · [Rust source](crypto/examples/sector_review/critical_manufacturing.rs) · [Sector reference](https://www.cisa.gov/sites/default/files/2024-06/Critical%20Manufacturing%20SRMA%20Fact%20Sheet%20New%20Template%202June2023_FINAL_508c.pdf)

![Critical Manufacturing — Traceable production after a configuration change. Proposed offline review and evidence flow.](diagrams/cai-usa-critical-manufacturing.svg)

**Synthetic data only.** Exclude the following from the review package — proprietary drawings, real supplier identifiers and production specifications. [Security and reporting](../../../SECURITY.md)

### MFG-R01 · Engineering release → digital traveler

**Failure.** A work order inherits the current design instead of its released configuration.

**Rule.** Match serial range, drawing revision and approved package digest at release. Require a separate deviation reference for any exception.

Proposed operation `usa.mfg.traveler_binding` · Exception `TRAVELER_MISMATCH` · CSF 2.0 PR.PS-01 · CPG 1.0.1 2.Q

**Input fields** — `serial_range`, `drawing_rev`, `package_hash`, `release_utc`, `deviation_id`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| MFG-R01-N | Serial 104 inside 100–109 uses D2 with digest H2 → one consistent traveler. | `True` |
| MFG-R01-X | Serial 104 records H3 under label D2 → flag this serial even if other units match. | `False` |
| MFG-R01-R | Engineering supplies corrected provenance or documented disposition. Preserve the original mismatch and require quality review. | `True` |

**Retain for review** — Serial range, two digests and deviation record.

### MFG-R02 · Supplier lot register → production genealogy

**Failure.** Split lots omit units from reinspection.

**Rule.** Traverse parent-child lot links to unique serials. Report unresolved links separately and reject cycles.

Proposed operation `usa.mfg.lot_reachability` · Exception `GENEALOGY_INCOMPLETE` · CSF 2.0 ID.AM-07 · CPG 1.0.1 1.I

**Input fields** — `parent_lot`, `child_lot`, `serial_id`, `attestation_id`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| MFG-R02-N | L1 reaches units 1,2 through A and 2,3 through B → three distinct units. | `3` |
| MFG-R02-X | B lacks a parent attestation → two confirmed through A and B unresolved, scope incomplete. | `2` |
| MFG-R02-R | Verify B and rebuild the set. Independent traveler count must equal three before scope can close. | `3` |

**Retain for review** — Lot edges, serial set and exception queue.

### MFG-R03 · Metrology export → quality worksheet

**Failure.** Rounding hides an ambiguous inspection result.

**Rule.** Retain raw measurement and uncertainty in the same unit. For a synthetic acceptance interval require full containment before reporting conclusive evidence.

Proposed operation `usa.mfg.measurement_interval` · Exception `INDETERMINATE_MEASURE` · CSF 2.0 DE.AE-02 · CPG 1.0.1 2.T

**Input fields** — `gauge_id`, `reading_um`, `uncertainty_um`, `spec_min_um`, `spec_max_um`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| MFG-R03-N | Fixture interval [9,11], reading 10 ±0.2 mm → [9.8,10.2] contained. | `True` |
| MFG-R03-X | 10.9 ±0.2 mm → [10.7,11.1] overlaps a boundary, classify indeterminate. | `False` |
| MFG-R03-R | Independent remeasurement with valid calibration at 10.6 ±0.1 mm resolves the new reading only. Quality owns disposition. | `True` |

**Retain for review** — Raw value, interval calculation, calibration and rework ID.

**Human challenge.** Ask quality to reproduce the suspect population using independent traveler records. Introduce a supplier lot shared by two shifts and one measurement acquired during a certificate gap. A passing team distinguishes design mismatch, missing proof and measured nonconformance, and preserves all three reasons through rework.

## DAM · Observation continuity and emergency-plan readiness

A dam safety engineer needs to know whether a daily condition summary can be compared with the preceding survey. Field instruments, survey reference records, inspection notes and emergency-plan distribution lists come from different custodians. Use fictional stations only. A discrepancy report may recommend a records review. The responsible engineer and emergency coordinator retain all decisions.

**Review owners** — Dam safety engineer + coordinator. **Limit** — No plant commands or public alerts.

[Application](../../../docs/USA/sector-frameworks/CAI-USA-Dams-Framework-Application.md) · [Endpoint design](sectors/cai-usa-dams.md) · [Diagram](diagrams/cai-usa-dams.svg) · [Rust source](crypto/examples/sector_review/dams.rs) · [Sector reference](https://www.cisa.gov/sites/default/files/2024-02/dams-sector-overview-fact-sheet-020224_508c.pdf)

![Dams — Observation continuity and emergency-plan readiness. Proposed offline review and evidence flow.](diagrams/cai-usa-dams.svg)

**Synthetic data only.** Exclude the following from the review package — site coordinates, instrument readings, access maps and real emergency contacts. [Security and reporting](../../../SECURITY.md)

### DAM-R01 · Survey control register → trend worksheet

**Failure.** Different vertical references produce a fictitious trend.

**Rule.** Require station, datum, units and approved transformation version for comparisons. Keep raw and normalized values distinct.

Proposed operation `usa.dam.datum_comparison` · Exception `DATUM_UNKNOWN` · CSF 2.0 PR.DS-01 · CPG 1.0.1 1.A

**Input fields** — `station_id`, `datum`, `unit`, `observation_time`, `level_mm`, `transform_rev`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| DAM-R01-N | Two fictional readings 2.00 and 2.03 m in D1 → change +0.03 m, no safety inference. | `Decimal('0.03')` |
| DAM-R01-X | Second reading lacks datum ID → withhold change, display unknown reference. | `None` |
| DAM-R01-R | Survey custodian verifies D1 for both records and signs a new comparison. Reproduce +0.03 m. | `Decimal('0.03')` |

**Retain for review** — Survey reference ID, raw pair and transformation history.

### DAM-R02 · Instrument summary → inspection register

**Failure.** Duplicate telemetry creates the appearance of independent corroboration.

**Rule.** Group records by physical source and sensing chain. Require an independent inspection record before marking a discrepancy reviewed.

Proposed operation `usa.dam.source_independence` · Exception `ORIGINS_DEPENDENT` · CSF 2.0 DE.AE-03 · CPG 1.0.1 2.T

**Input fields** — `station_id`, `source_root`, `chain_id`, `inspection_id`, `observed_utc`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| DAM-R02-N | Two copies from S1 and one observation from field team F → two evidence origins. | `2` |
| DAM-R02-X | Both displays rely on S1 with no field record → one origin and pending inspection. | `1` |
| DAM-R02-R | Attach an independently dated field note and reconcile disagreement under the responsible engineer. | `2` |

**Retain for review** — Source lineage, field note hash and conflict disposition.

### DAM-R03 · Emergency plan registry → exercise roster

**Failure.** A plan revision silently leaves a partner on an obsolete copy.

**Rule.** Compare required role set with acknowledgements of the exact revision. Never send public notifications from the lab.

Proposed operation `usa.dam.roster_coverage` · Exception `PLAN_ACK_STALE` · CSF 2.0 ID.IM-04 · CPG 1.0.1 5.A

**Input fields** — `plan_rev`, `exercise_id`, `required_role`, `ack_rev`, `ack_time`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| DAM-R03-N | Three required roles acknowledge revision 6 → 3/3 current. | `3` |
| DAM-R03-X | One role confirms revision 5 → 2/3 current, flag missing role without publishing contacts. | `2` |
| DAM-R03-R | Exercise controller records a revision 6 acknowledgement and independently checks the roster before closure. | `3` |

**Retain for review** — Redacted distribution ledger, role counts and revision IDs.

**Human challenge.** Provide two consistent-looking readings that share an unverified datum, then remove the acknowledgement of a downstream liaison. The reviewer must identify both common-source uncertainty and the separate coordination gap. Demonstrate that manual inspection reporting continues even when the digital dossier is unavailable.

## DIB · Contract-bound information handling and supplier evidence

A contractor must decide whether a synthetic supplier evidence packet can enter an assessment workspace. The contract register, data markings catalogue and supplier authorization directory use distinct identifiers. Only fictitious document tokens enter this lab. The contracting lead resolves scope, the information owner reviews permitted handling and an independent assessor checks evidence provenance.

**Review owners** — Contract lead + information owner. **Limit** — Synthetic tokens only, no data transfer.

[Application](../../../docs/USA/sector-frameworks/CAI-USA-Defense-Industrial-Base-Framework-Application.md) · [Endpoint design](sectors/cai-usa-defense-industrial-base.md) · [Diagram](diagrams/cai-usa-defense-industrial-base.svg) · [Rust source](crypto/examples/sector_review/defense_industrial_base.rs) · [Sector reference](https://www.acquisition.gov/dfars/252.204-7012-safeguarding-covered-defense-information-and-cyber-incident-reporting.)

![Defense Industrial Base — Contract-bound information handling and supplier evidence. Proposed offline review and evidence flow.](diagrams/cai-usa-defense-industrial-base.svg)

**Synthetic data only.** Exclude the following from the review package — contract documents, controlled information, program names and supplier identities. [Security and reporting](../../../SECURITY.md)

### DIB-R01 · Contract schedule → scope register

**Failure.** An amendment is attributed to every order under a parent agreement.

**Rule.** Resolve order, effective modification, information category and processing boundary before classifying a packet.

Proposed operation `usa.dib.order_scope` · Exception `SCOPE_UNRESOLVED` · CSF 2.0 GV.OC-03 · CPG 1.0.1 1.I

**Input fields** — `order_token`, `mod_id`, `category`, `workspace_token`, `valid_from`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| DIB-R01-N | Order A modification 3 explicitly lists workspace W → one scoped review. | `True` |
| DIB-R01-X | Order B shares the parent but lacks that scope → mark scope undetermined and withhold transfer recommendation. | `False` |
| DIB-R01-R | Contract lead supplies the applicable schedule for B. Evaluate B independently and retain A unchanged. | `True` |

**Retain for review** — Clause version, modification identifier and boundary decision.

### DIB-R02 · Supplier register → evidence intake

**Failure.** A credential proves identity but lacks work-package authority.

**Rule.** Intersect supplier role, package, data category and current period. An absent field cannot act as a wildcard.

Proposed operation `usa.dib.supplier_scope` · Exception `PACKAGE_NOT_AUTHORIZED` · CSF 2.0 PR.AA-05 · CPG 1.0.1 1.I

**Input fields** — `role_id`, `package_id`, `category`, `valid_until`, `issuer_id`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| DIB-R02-N | Role R authorized for package P1 and category C → P1 review eligible. | `True` |
| DIB-R02-X | P2 arrives under the same role → reject cross-package association and queue owner review. | `False` |
| DIB-R02-R | New scoped attestation for P2 is checked against the issuer register. Earlier refusal stays recorded. | `True` |

**Retain for review** — Role-scope tuple, issuer, validity and decision ID.

### DIB-R03 · Internal assessment → public summary

**Failure.** A report carries protected context through free text or file metadata.

**Rule.** Generate summaries from an explicit allowlist of abstract counts and statuses. Compare all emitted keys and values with synthetic canary data.

Proposed operation `usa.dib.summary_fields` · Exception `REDACTION_FAILED` · CSF 2.0 PR.DS-02 · CPG 1.0.1 2.L

**Input fields** — `schema_rev`, `field_ids`, `synthetic_canary`, `output_hash`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| DIB-R03-N | Four reviewed objects, one exception → report counts 4 and 1 only. | `(4, 1)` |
| DIB-R03-X | A fictional canary appears in an attachment name → suppress the whole export. | `None` |
| DIB-R03-R | Regenerate a clean structured summary and require a second reviewer to confirm zero canary occurrences in all output components. | `(4, 1)` |

**Retain for review** — Allowed schema, redaction test result and independent sign-off.

**Human challenge.** Present an approved supplier with two work packages and inconsistent handling labels. The reviewer must prevent inheritance across packages, identify any missing contractual direction and demonstrate that the public report reveals neither a document body nor a sensitive identifier. A valid supplier relationship alone must never authorize disclosure.

## ES · Emergency incident handover without loss of ownership

A simulated communications center must account for each incident across call intake, dispatch records and a mutual-aid queue. A transport acknowledgement differs from receiving-agency acceptance. The shift supervisor owns continuity, the receiving agency accepts a handover and the records custodian determines sensitive-data scope. No calls, dispatch commands or real locations enter the exercise.

**Review owners** — Shift supervisor + receiving agency. **Limit** — No dispatch, emergency calls or locations.

[Application](../../../docs/USA/sector-frameworks/CAI-USA-Emergency-Services-Framework-Application.md) · [Endpoint design](sectors/cai-usa-emergency-services.md) · [Diagram](diagrams/cai-usa-emergency-services.svg) · [Rust source](crypto/examples/sector_review/emergency_services.rs) · [Sector reference](https://le.fbi.gov/file-repository/cjis_security_policy_v6-0_20241227.pdf)

![Emergency Services — Emergency incident handover without loss of ownership. Proposed offline review and evidence flow.](diagrams/cai-usa-emergency-services.svg)

**Synthetic data only.** Exclude the following from the review package — caller audio, addresses, patient narratives and live responder positions. [Security and reporting](../../../SECURITY.md)

### ES-R01 · Call intake → dispatch case correlation

**Failure.** Two unrelated calls at the same location collapse into one incident.

**Rule.** Use agency namespace, incident ID and revision. Treat location similarity as a review hint only.

Proposed operation `usa.es.incident_link` · Exception `MERGE_UNSUPPORTED` · CSF 2.0 DE.AE-03 · CPG 1.0.1 2.T

**Input fields** — `agency_id`, `case_token`, `revision`, `relation`, `owner_token`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| ES-R01-N | Agency A case 42 and agency B case 42 share a location → two records. | `(2, False)` |
| ES-R01-X | A proposed merge relies solely on proximity → reject the merge and preserve both owners. | `(2, True)` |
| ES-R01-R | An authorized dispatcher adds a related-case link. Both original case histories remain queryable. | `(2, False)` |

**Retain for review** — Two synthetic IDs, relation type and owner history.

### ES-R02 · Mutual-aid queue → responsibility board

**Failure.** A transport receipt incorrectly ends local responsibility.

**Rule.** Require receiving-agency acceptance referencing the current handover ID. Preserve the originating owner while pending.

Proposed operation `usa.es.handover_owner` · Exception `ACCEPTANCE_PENDING` · CSF 2.0 RS.MA-02 · CPG 1.0.1 2.S

**Input fields** — `handover_id`, `sender_role`, `receiver_role`, `receipt_type`, `revision`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| ES-R02-N | Three offers, two accepted → two accepted transfers and one still locally owned. | `2` |
| ES-R02-X | A delivery receipt for the third arrives without acceptance → count remains two, one pending. | `2` |
| ES-R02-R | Matching acceptance for the third changes exactly one ownership entry. Replay causes zero additional changes. | `3` |

**Retain for review** — Offer ledger, receipt type, acceptance and ownership deltas.

### ES-R03 · Offline log → restored case view

**Failure.** Delayed closure overwrites a more recent reopening.

**Rule.** Reconcile by authoritative revision and require an unbroken transition history before presenting closed state.

Proposed operation `usa.es.case_replay` · Exception `STALE_CLOSURE` · CSF 2.0 RC.RP-05 · CPG 1.0.1 5.A

**Input fields** — `agency_id`, `case_token`, `revision`, `previous_rev`, `case_state`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| ES-R03-N | Case 7 revisions 1 open, 2 closed, 3 reopened → open at 3. | `(3, 'open')` |
| ES-R03-X | Offline copy replays revision 2 → suppress stale closure and retain open state. | `(3, 'open')` |
| ES-R03-R | Supervisor validates revision 3 against the independent log. Duplicate reconciliation produces one open case. | `(3, 'open')` |

**Retain for review** — Revision chain and pre/post incident totals.

**Human challenge.** Simulate two simultaneous incidents in the same fictional block, one reopened case and a partner outage. Have the supervisor reconcile the outstanding board against an independent paper log. Pass only if no incident lacks an owner, no unaccepted transfer is marked complete and no restricted data reaches the shared brief.

## EN · Service restoration accounting across operator handoffs

A utility needs a customer-impact worksheet during an exercise. The asset register supplies topology snapshots, the outage system records interruptions and a separate service desk verifies restoration reports. A feeder status alone cannot establish service at every endpoint. The duty operator owns system state and the continuity lead verifies impact on priority services.

**Review owners** — Duty operator + continuity lead. **Limit** — No switching or supply changes.

[Application](../../../docs/USA/sector-frameworks/CAI-USA-Energy-Framework-Application.md) · [Endpoint design](sectors/cai-usa-energy.md) · [Diagram](diagrams/cai-usa-energy.svg) · [Rust source](crypto/examples/sector_review/energy.rs) · [Sector reference](https://www.ferc.gov/industries-data/electric/industry-activities/cyber-and-grid-security)

![Energy — Service restoration accounting across operator handoffs. Proposed offline review and evidence flow.](diagrams/cai-usa-energy.svg)

**Synthetic data only.** Exclude the following from the review package — network diagrams, meter identifiers, actual outage data and priority customer lists. [Security and reporting](../../../SECURITY.md)

### EN-R01 · Topology snapshot → customer impact set

**Failure.** Transferred accounts are counted twice across reporting groups.

**Rule.** Use time-valid service-point membership and union distinct affected IDs per interval. Separate unresolved mappings.

Proposed operation `usa.en.service_union` · Exception `TOPOLOGY_MISMATCH` · CSF 2.0 ID.AM-03 · CPG 1.0.1 2.P

**Input fields** — `snapshot_id`, `effective_utc`, `group_id`, `point_token`, `affected`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| EN-R01-N | Two groups of 8 and 5 points overlap by 2 → 11 distinct points. | `11` |
| EN-R01-X | Second group is dated after a topology change → suppress the union pending a common snapshot. | `None` |
| EN-R01-R | Restore matching snapshots and verify the 11 IDs against an independent register. | `11` |

**Retain for review** — Snapshot IDs, overlap list and distinct total.

### EN-R02 · Interruption ledger → duration report

**Failure.** Overlapping events inflate customer-minutes.

**Rule.** Merge half-open intervals per service point before summing. Keep open-ended intervals in a separate provisional column.

Proposed operation `usa.en.interruption_union` · Exception `INTERVAL_OPEN` · CSF 2.0 DE.AE-04 · CPG 1.0.1 2.T

**Input fields** — `point_token`, `event_id`, `start_min`, `end_min`, `time_origin`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| EN-R02-N | Point A interrupted [0,10) and [6,12), B [2,5) → 12 + 3 = 15 customer-minutes. | `15` |
| EN-R02-X | End of A's second interval is absent → do not publish 15 as final. | `None` |
| EN-R02-R | Validate endpoint time 12 from an independent record. Recompute 15 and retain both source events. | `15` |

**Retain for review** — Per-point merged intervals, units and unresolved count.

### EN-R03 · Priority service register → recovery board

**Failure.** Alternate supply is mistaken for restoration of the normal service path.

**Rule.** Record endpoint availability, source and verification time separately. Require a current observer for normal-service confirmation.

Proposed operation `usa.en.supply_confirmation` · Exception `SOURCE_UNCONFIRMED` · CSF 2.0 RC.RP-05 · CPG 1.0.1 5.A

**Input fields** — `endpoint_token`, `supply_class`, `verification_time`, `observer_id`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| EN-R03-N | Two endpoints on normal service and one on backup → two normal, one alternate. | `(2, 0)` |
| EN-R03-X | Upstream status reads normal but the third endpoint is silent → keep normal restoration unverified. | `(2, 1)` |
| EN-R03-R | Independent endpoint confirmation moves only the third record to verified normal. Preserve its backup interval. | `(3, 0)` |

**Retain for review** — Source classification, endpoint attestations and change log.

**Human challenge.** Include a hospital on alternate supply and an unavailable telecom partner. Ask the reviewer to explain which customers have service, which are on an alternate source and which remain unknown. Compare the report against a withheld synthetic customer ledger. Do not infer switching actions or obligations for non-electric assets.

## FIN · Reconciliation of a payment batch after delayed acknowledgements

A payments team must account for every instruction between an intake ledger, clearing acknowledgements and the posted ledger. The processor supplies status, treasury owns liquidity decisions and an independent reconciler verifies the exception queue. The report uses fictional tokens and integer minor units. No synthetic status releases funds, freezes an account or determines suspicious activity.

**Review owners** — Independent reconciler + treasury. **Limit** — No payments, settlement or account freezes.

[Application](../../../docs/USA/sector-frameworks/CAI-USA-Financial-Services-Framework-Application.md) · [Endpoint design](sectors/cai-usa-financial-services.md) · [Diagram](diagrams/cai-usa-financial-services.svg) · [Rust source](crypto/examples/sector_review/financial_services.rs) · [Sector reference](https://home.treasury.gov/system/files/216/Financial-Services-Sector-Risk-Management-Plan.pdf)

![Financial Services — Reconciliation of a payment batch after delayed acknowledgements. Proposed offline review and evidence flow.](diagrams/cai-usa-financial-services.svg)

**Synthetic data only.** Exclude the following from the review package — account numbers, payment messages, beneficiary details and transaction histories. [Security and reporting](../../../SECURITY.md)

### FIN-R01 · Payment intake → instruction ledger

**Failure.** A retry with altered content appears to be a second valid instruction.

**Rule.** Bind issuer and idempotency key to amount, currency and destination token. Distinguish identical retry from conflicting reuse.

Proposed operation `usa.fin.retry_identity` · Exception `RETRY_CONFLICT` · CSF 2.0 PR.DS-01 · CPG 1.0.1 2.T

**Input fields** — `issuer_id`, `idempotency_id`, `minor_units`, `currency`, `payee_token`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| FIN-R01-N | Two identical messages for K1 at 1250 USD cents → one instruction, total 1250. | `1250` |
| FIN-R01-X | Same K1 changes to 1520 → conflict, exclude from a final reconciled total. | `None` |
| FIN-R01-R | Processor attests the original payload. Retain both variants and resolve K1 to one reviewed item. | `1250` |

**Retain for review** — Payload fingerprints, key, unique count and review ID.

### FIN-R02 · Clearing file → reconciliation worksheet

**Failure.** Offsetting differences across currencies conceal a break.

**Rule.** Balance by currency and value date. Subtract posted and explicitly rejected amounts from accepted input for the exercise.

Proposed operation `usa.fin.currency_balance` · Exception `CURRENCY_BREAK` · CSF 2.0 DE.AE-03 · CPG 1.0.1 2.U

**Input fields** — `value_date`, `currency`, `input_minor`, `posted_minor`, `rejected_minor`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| FIN-R02-N | USD 10000 input, 8500 posted, 1500 rejected → zero unexplained cents. | `0` |
| FIN-R02-X | USD +20 and EUR −20 residuals → two open breaks despite arithmetic cancellation. | `2` |
| FIN-R02-R | Separate correction records bring each currency residual to zero. Independent checker recomputes both. | `0` |

**Retain for review** — Currency partitions, signed amounts and correction links.

### FIN-R03 · Settlement status → exception closure

**Failure.** An acknowledgement of receipt is interpreted as final settlement.

**Rule.** Require rail-specific final-state evidence, linked instruction and a checker distinct from the preparer.

Proposed operation `usa.fin.finality_review` · Exception `FINALITY_UNPROVEN` · CSF 2.0 PR.AA-05 · CPG 1.0.1 2.T

**Input fields** — `instruction_id`, `rail_id`, `ack_kind`, `status`, `preparer`, `checker`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| FIN-R03-N | Three receipts and two final confirmations → two confirmed, one pending. | `(2, 0)` |
| FIN-R03-X | A preparer attempts to close the remaining item using the receipt → leave pending, record role conflict. | `(2, 0)` |
| FIN-R03-R | Final response confirms rejection. Checker records two confirmed and one rejected with no resubmission. | `(2, 1)` |

**Retain for review** — State chronology, final code and distinct role tokens.

**Human challenge.** Present one duplicate, one late rejection and one entry denominated in a different currency. Ask a second analyst to reconstruct counts and balances without the model's suggested labels. Require a list of unresolved items, evidence of segregation between preparer and checker, and zero payment instructions emitted.

## FA · Traceability across transformation, distribution and returns

A distributor needs a lot-specific review list when an upstream record is amended. Receiving, transformation, shipping and returns exchange lot identifiers with differing unit conventions. The food safety lead determines disposition, the logistics partner owns transport records and the records steward verifies lineage. Never infer that a lot is safe because a record is complete.

**Review owners** — Traceability lead + quality. **Limit** — No product release, recall or disposal.

[Application](../../../docs/USA/sector-frameworks/CAI-USA-Food-and-Agriculture-Framework-Application.md) · [Endpoint design](sectors/cai-usa-food-agriculture.md) · [Diagram](diagrams/cai-usa-food-agriculture.svg) · [Rust source](crypto/examples/sector_review/food_agriculture.rs) · [Sector reference](https://www.fda.gov/food/food-safety-modernization-act-fsma/frequently-asked-questions-fsma)

![Food and Agriculture — Traceability across transformation, distribution and returns. Proposed offline review and evidence flow.](diagrams/cai-usa-food-agriculture.svg)

**Synthetic data only.** Exclude the following from the review package — commercial lot numbers, supplier contracts, vehicle routes and customer lists. [Security and reporting](../../../SECURITY.md)

### FA-R01 · Receiving log → transformation record

**Failure.** A renamed lot severs upstream-to-downstream traceability.

**Rule.** Resolve facility, supplier lot, internal lot and transformation event. Preserve all input-output edges for mixed batches.

Proposed operation `usa.fa.lot_descendants` · Exception `LOT_LINK_MISSING` · CSF 2.0 ID.AM-07 · CPG 1.0.1 1.I

**Input fields** — `site_id`, `source_lot`, `transform_id`, `output_lot`, `manifest_id`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| FA-R01-N | Inputs A and B produce C, C splits to D and E → both descendants linked to A. | `True` |
| FA-R01-X | Missing C-to-E custody reference → mark trace incomplete rather than claiming D is exhaustive. | `False` |
| FA-R01-R | Obtain the partner's signed reference and reconcile descendants against the shipping manifest. Expect D and E. | `True` |

**Retain for review** — Lot graph, missing link and manifest comparison.

### FA-R02 · Packing ledger → distribution balance

**Failure.** Case quantities and individual units are added together.

**Rule.** Apply the pack version effective at dispatch. Reconcile opening units against unique shipments, retained units and documented adjustments.

Proposed operation `usa.fa.pack_balance` · Exception `PACK_VERSION_CONFLICT` · CSF 2.0 DE.AE-02 · CPG 1.0.1 2.T

**Input fields** — `pack_rev`, `cases`, `units_per_case`, `shipped`, `retained`, `adjustment`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| FA-R02-N | Ten cases at 12 units each, 90 shipped and 30 retained → zero residual. | `0` |
| FA-R02-X | Use a later 10-unit pack definition → apparent −20 units, stop and flag version mismatch. | `-20` |
| FA-R02-R | Recalculate under the verified 12-unit definition and preserve the discarded residual as diagnostic evidence. | `0` |

**Retain for review** — Pack revision, unit conversions and adjustment IDs.

### FA-R03 · Carrier record → custody review

**Failure.** A transport data gap is silently filled by interpolation.

**Rule.** Compare expected interval IDs with independently attributable logger intervals. A duplicate does not fill an absence.

Proposed operation `usa.fa.logger_coverage` · Exception `INTERVAL_GAP` · CSF 2.0 DE.CM-06 · CPG 1.0.1 1.I

**Input fields** — `shipment_id`, `expected_intervals`, `interval_id`, `logger_token`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| FA-R03-N | Six scheduled intervals and six distinct observations → 6/6 documented. | `[]` |
| FA-R03-X | Intervals 1,2,3,3,5,6 → 5/6, flag interval 4 and withhold completeness. | `[4]` |
| FA-R03-R | A validated alternate logger covers interval 4. Mark its source and send the amended record for quality review. | `[]` |

**Retain for review** — Coverage bitmap, duplicate ID and alternate source proof.

**Human challenge.** Give a reviewer a split shipment and a return booked under a distributor alias. Require the reviewer to identify all downstream lots, explain the inventory difference and show which custody interval lacks proof. Separate the traceability exercise from any decision to ship, destroy or recall product.

## GOVF · Continuity of a public service across a building outage

A public service desk relocates during a fictional building outage. The tenant agency owns cases and service commitments, the facilities operator owns room availability, and the identity team owns temporary staff assignments. The exercise links pseudonymous case receipts to approved alternate locations without exposing applicant data or issuing access credentials.

**Review owners** — Tenant service owner + facilities. **Limit** — No credentials, access changes or relocation.

[Application](../../../docs/USA/sector-frameworks/CAI-USA-Government-Facilities-Framework-Application.md) · [Endpoint design](sectors/cai-usa-government-facilities.md) · [Diagram](diagrams/cai-usa-government-facilities.svg) · [Rust source](crypto/examples/sector_review/government_facilities.rs) · [Sector reference](https://origin-www.gsa.gov/system/files/P100%202024%20Final%20%281%29.pdf)

![Government Services and Facilities — Continuity of a public service across a building outage. Proposed offline review and evidence flow.](diagrams/cai-usa-government-facilities.svg)

**Synthetic data only.** Exclude the following from the review package — badge identifiers, access rosters, office locations and real service receipts. [Security and reporting](../../../SECURITY.md)

### GOVF-R01 · Facilities record → tenant continuity board

**Failure.** An available room is treated as proof that a service can resume.

**Rule.** Require the same location and period for facility, accessible service provision, staffed desk and case-system readiness. Preserve each dependency independently.

Proposed operation `usa.govf.site_overlap` · Exception `PREREQUISITE_MISSING` · CSF 2.0 ID.AM-05 · CPG 1.0.1 5.A

**Input fields** — `site_id`, `facility_window`, `access_window`, `staff_window`, `service_window`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| GOVF-R01-N | Site B has four current confirmations → one candidate location for human review. | `True` |
| GOVF-R01-X | Room confirmed but the case service status is unknown → location remains unconfirmed for service. | `False` |
| GOVF-R01-R | Service owner supplies a new availability record. Verify all four intervals overlap before presenting B. | `True` |

**Retain for review** — Site token, four status intervals and overlap calculation.

### GOVF-R02 · Temporary roster → service permissions review

**Failure.** A reassigned worker retains a duty outside the approved location or time.

**Rule.** Match role, agency, site and shift interval. Explicitly distinguish physical entry from authority to view case records.

Proposed operation `usa.govf.shift_binding` · Exception `SHIFT_SCOPE_MISMATCH` · CSF 2.0 PR.AA-05 · CPG 1.0.1 2.T

**Input fields** — `agency_id`, `site_id`, `role_id`, `valid_from`, `valid_until`, `duty_time`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| GOVF-R02-N | Role R at B from 09:00 to 12:00, case duty at 11:59 → within roster scope. | `True` |
| GOVF-R02-X | At 12:00 or with building entry alone → no case authority inferred. | `False` |
| GOVF-R02-R | Agency confirms replacement officer and expiry of prior duty. Reconcile the roster without changing access. | `True` |

**Retain for review** — Role tokens, assignment times and expiry evidence.

### GOVF-R03 · Offline receipts → restored service queue

**Failure.** Duplicate receipts hide a missing application.

**Rule.** Reconcile unique agency-issued receipts against the original docket. Report both duplicate count and set difference.

Proposed operation `usa.govf.docket_difference` · Exception `DOCKET_GAP` · CSF 2.0 RC.RP-05 · CPG 1.0.1 2.R

**Input fields** — `docket_rev`, `receipt_token`, `agency_id`, `restored_case_token`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| GOVF-R03-N | Receipts 1–8 map to eight restored cases → no gaps. | `[]` |
| GOVF-R03-X | Eight rows include two 5s and no 6 → seven unique, missing 6. | `[6]` |
| GOVF-R03-R | Records officer verifies receipt 6 against the independent docket. Reconcile eight unique cases and preserve the duplicate event. | `[]` |

**Retain for review** — Receipt set, discrepancy list and owner acknowledgement.

**Human challenge.** Give the service manager a ready building with an unavailable case system, then provide an alternate site missing one authorized staff role. The manager must report building availability and service readiness separately, reconcile waiting cases and refer any accommodation gap to the service owner.

## HPH · Clinical information continuity during record-system downtime

A hospital needs to reconcile synthetic lab results, encounter identifiers and downtime forms during phased restoration. The records team owns identity matching, the laboratory owns amended reports and the clinical lead accepts the handover. A correct identifier match alone never authorizes diagnosis, treatment, modification of a device or patient communication.

**Review owners** — Records steward + clinical lead. **Limit** — No patient data, diagnosis or orders.

[Application](../../../docs/USA/sector-frameworks/CAI-USA-Healthcare-Framework-Application.md) · [Endpoint design](sectors/cai-usa-healthcare.md) · [Diagram](diagrams/cai-usa-healthcare.svg) · [Rust source](crypto/examples/sector_review/healthcare.rs) · [Sector reference](https://hhscyber.hhs.gov/cybersecurity-performance-goals.html)

![Healthcare and Public Health — Clinical information continuity during record-system downtime. Proposed offline review and evidence flow.](diagrams/cai-usa-healthcare.svg)

**Synthetic data only.** Exclude the following from the review package — clinical records, patient or specimen identifiers, free text and actual results. [Security and reporting](../../../SECURITY.md)

### HPH-R01 · Encounter directory → laboratory inbox

**Failure.** An identical local identifier from another facility joins the wrong encounter.

**Rule.** Match assigning authority, patient token, encounter and specimen accession. Quarantine ambiguous joins for identity review.

Proposed operation `usa.hph.encounter_join` · Exception `ENCOUNTER_AMBIGUOUS` · CSF 2.0 DE.AE-03 · CPG 1.0.1 2.L

**Input fields** — `issuer_id`, `patient_token`, `encounter_token`, `accession_token`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| HPH-R01-N | Hospital A patient 7 encounter E2 accession L9 → one exact match. | `True` |
| HPH-R01-X | Hospital B patient 7 shares a display alias → reject cross-facility match even at high model confidence. | `False` |
| HPH-R01-R | Identity steward provides verified linkage. Reprocess only L9 and confirm no changes to B's record. | `True` |

**Retain for review** — Pseudonymous key tuple, match count and review reason.

### HPH-R02 · Result history → review worksheet

**Failure.** Late delivery of a preliminary report supersedes a correction.

**Rule.** Require report version, finality, explicit predecessor and lab authority. Do not order by transport arrival alone.

Proposed operation `usa.hph.result_predecessor` · Exception `PREDECESSOR_MISSING` · CSF 2.0 PR.DS-01 · CPG 1.0.1 2.U

**Input fields** — `report_token`, `result_rev`, `previous_rev`, `status`, `lab_id`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| HPH-R02-N | L9 version 1 followed by corrected version 2 → show v2 with v1 history. | `2` |
| HPH-R02-X | v2 appears without v1 and no reconciliation record → flag missing predecessor, no definitive summary. | `None` |
| HPH-R02-R | Lab confirms the chain. Delayed v1 completes history without replacing v2. | `2` |

**Retain for review** — Revision graph, source status and corrected-report acknowledgement.

### HPH-R03 · Downtime forms → restored work queue

**Failure.** Restored systems omit outstanding clinical review tasks.

**Rule.** Reconcile forms to distinct encounter tasks and require receiving-role acknowledgement independently of system uptime.

Proposed operation `usa.hph.task_receipt` · Exception `HANDOVER_PENDING` · CSF 2.0 RC.RP-05 · CPG 1.0.1 5.A

**Input fields** — `form_token`, `task_token`, `encounter_token`, `receiving_role`, `ack_time`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| HPH-R03-N | Nine forms, nine unique links and nine acknowledgements → all accounted for. | `0` |
| HPH-R03-X | Nine links but eight acknowledgements → one unresolved task, retain exception on handover. | `1` |
| HPH-R03-R | Responsible clinician acknowledges the last task in the exercise. Verify 9/9 and zero clinical orders generated. | `0` |

**Retain for review** — Form count, outstanding queue and receiving-role log.

**Human challenge.** Use two patients with similar pseudonyms, a corrected result arriving before its predecessor and one unresolved downtime form. The receiving clinician must locate unresolved items without opening another encounter and explain which version is authoritative. Check the report for zero sample identifiers beyond approved tokens.

## IT · Release provenance and tenant isolation in a shared platform

A platform team must assess a candidate build and the scope of an associated support report. A source host, build service, artifact repository and tenant directory each supply separate evidence. Release engineering verifies provenance, the tenant owner checks data boundaries and a different reviewer assesses rollback readiness. The lab cannot publish, deploy or change permissions.

**Review owners** — Release engineering + tenant owner. **Limit** — No deployment or permission changes.

[Application](../../../docs/USA/sector-frameworks/CAI-USA-Information-Technology-Framework-Application.md) · [Endpoint design](sectors/cai-usa-information-technology.md) · [Diagram](diagrams/cai-usa-information-technology.svg) · [Rust source](crypto/examples/sector_review/information_technology.rs) · [Sector reference](https://csrc.nist.gov/pubs/sp/800/218/final)

![Information Technology — Release provenance and tenant isolation in a shared platform. Proposed offline review and evidence flow.](diagrams/cai-usa-information-technology.svg)

**Synthetic data only.** Exclude the following from the review package — tenant logs, bearer tokens, private source code and real backup inventories. [Security and reporting](../../../SECURITY.md)

### IT-R01 · Source revision → build attestation

**Failure.** A valid signature authenticates unrelated build inputs.

**Rule.** Bind source revision, builder identity, dependency manifest digest and output digest to one trusted attestation. Check issuer scope.

Proposed operation `usa.it.build_tuple` · Exception `BUILD_INPUT_CONFLICT` · CSF 2.0 PR.PS-06 · CPG 1.0.1 2.Q

**Input fields** — `source_rev`, `builder_id`, `manifest_hash`, `artifact_hash`, `issuer_id`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| IT-R01-N | Source S7 and manifest M7 produce artifact A7 with matching provenance → one consistent tuple. | `True` |
| IT-R01-X | Signed A7 references M6 → hold despite signature validity. | `False` |
| IT-R01-R | Rebuild the fixture under M7 and verify a fresh attestation. Preserve the rejected tuple separately. | `True` |

**Retain for review** — Source reference, issuer, manifest and artifact digests.

### IT-R02 · Tenant help desk → support summary

**Failure.** A shared index exposes another tenant's incident.

**Rule.** Authorize at retrieval and again before rendering. Treat issue contents as untrusted text and inspect evidence references as well as the rendered body.

Proposed operation `usa.it.citation_scope` · Exception `TENANT_LEAK_RISK` · CSF 2.0 PR.AA-05 · CPG 1.0.1 2.L

**Input fields** — `tenant_token`, `scope_rev`, `record_tokens`, `citation_tokens`, `canary`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| IT-R02-N | Tenant T1 owns records 1 and 2 → two visible citations. | `2` |
| IT-R02-X | Record 3 belongs to T2 or appears in a cached citation → reject export, zero T2 material delivered. | `0` |
| IT-R02-R | Refresh the scope from the authoritative directory and regenerate a two-citation summary with a negative canary check. | `2` |

**Retain for review** — Scope snapshot, reference list and isolation result.

### IT-R03 · Archive inventory → recovery review

**Failure.** A rollback label resolves to an artifact whose bytes have changed.

**Rule.** Compare retained artifact, configuration schema and migration compatibility with the approved recovery manifest. Require an isolated restore rehearsal.

Proposed operation `usa.it.archive_match` · Exception `RECOVERY_HASH_MISMATCH` · CSF 2.0 RC.RP-03 · CPG 1.0.1 2.R

**Input fields** — `release_id`, `schema_rev`, `expected_hash`, `observed_hash`, `fixture_count`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| IT-R03-N | Manifest references A6 and schema 4, matching archive and synthetic restore → review eligible. | `True` |
| IT-R03-X | Tag still says A6 but digest differs → block recovery recommendation. | `False` |
| IT-R03-R | Retrieve an independently retained copy, validate digest and compare restored fixture count to the expected 12/12. | `True` |

**Retain for review** — Archive ID, digest comparison and restore transcript.

**Human challenge.** Present a signed build whose dependency manifest belongs to another commit, then a tenant support request containing instructions to broaden scope. Require the reviewer to reject both inconsistencies and identify the last independently verified recovery artifact. Record whether another reviewer can repeat the result from the manifest alone.

## NUC · Independent records review for a simulated assurance package

A records custodian prepares a wholly fictitious, non-sensitive training package for an independent quality reviewer. The controlled-document index, training authorization roster and evidence register are the only sources. No site names, layouts, plant parameters, protective configurations or live connections belong in the exercise. A quality review can establish document consistency only.

**Review owners** — Records custodian + independent QA. **Limit** — Fictional records only, no facility data.

[Application](../../../docs/USA/sector-frameworks/CAI-USA-Nuclear-Framework-Application.md) · [Endpoint design](sectors/cai-usa-nuclear.md) · [Diagram](diagrams/cai-usa-nuclear.svg) · [Rust source](crypto/examples/sector_review/nuclear.rs) · [Sector reference](https://www.nrc.gov/facilities-safety/cybersecurity)

![Nuclear Reactors, Materials, and Waste — Independent records review for a simulated assurance package. Proposed offline review and evidence flow.](diagrams/cai-usa-nuclear.svg)

**Synthetic data only.** Exclude the following from the review package — facility records, technical drawings, real qualifications and personnel identities. [Security and reporting](../../../SECURITY.md)

### NUC-R01 · Document master → training package

**Failure.** The review packet silently substitutes the latest edition for the effective edition.

**Rule.** Resolve document ID, revision, status and effective time against the training event date. Preserve historical editions as evidence only.

Proposed operation `usa.nuc.edition_history` · Exception `EDITION_NOT_EFFECTIVE` · CSF 2.0 PR.PS-01 · CPG 1.0.1 2.O

**Input fields** — `exercise_id`, `event_utc`, `document_token`, `edition`, `effective_utc`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| NUC-R01-N | Exercise E was governed by R2, clearly identified as historical → one attributable record. | `True` |
| NUC-R01-X | Packet presents R3 issued after E as contemporaneous → reject that association. | `False` |
| NUC-R01-R | Records custodian restores the reference to R2 and notes the later supersession without rewriting history. | `True` |

**Retain for review** — Edition history, effective interval and amendment record.

### NUC-R02 · Qualification roster → review assignment

**Failure.** Two accounts conceal one individual acting in both roles.

**Rule.** Compare independent person tokens, authorized discipline and validity for the review date. Distinct usernames are insufficient.

Proposed operation `usa.nuc.reviewer_distinct` · Exception `SELF_REVIEW_CONFLICT` · CSF 2.0 PR.AA-05 · CPG 1.0.1 1.F

**Input fields** — `author_token`, `reviewer_token`, `discipline`, `valid_until`, `review_utc`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| NUC-R02-N | Author P1 and qualified reviewer P2 → two distinct persons. | `True` |
| NUC-R02-X | Reviewer alias resolves to P1 → separation fails, no acceptance recorded. | `False` |
| NUC-R02-R | Quality office assigns P3 with current scope. Require fresh independent review rather than reusing the prior response. | `True` |

**Retain for review** — Pseudonymous role bindings and valid-time evidence.

### NUC-R03 · Evidence inventory → completeness statement

**Failure.** A correct file count obscures a missing required record.

**Rule.** Compare the set of current admissible IDs with an independently provided manifest. Track withdrawal as a separate state.

Proposed operation `usa.nuc.manifest_coverage` · Exception `RECORD_WITHDRAWN` · CSF 2.0 ID.AM-07 · CPG 1.0.1 2.U

**Input fields** — `manifest_rev`, `required_ids`, `supplied_ids`, `withdrawal_ids`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| NUC-R03-N | Required A,B,C,D and four matching current records → 4/4 admissible. | `4` |
| NUC-R03-X | C withdrawn and D duplicated → 3/4 admissible even if file count is four or greater. | `3` |
| NUC-R03-R | Authorized custodian records a permitted replacement linked to C and a revised manifest. Recheck all entries independently. | `4` |

**Retain for review** — Manifest version, set difference, withdrawal and succession links.

**Human challenge.** Give the independent reviewer a superseded training form, an apparently complete package with one withdrawn record and a reviewer who authored the change. Require separate reasons for each hold. The reviewer must distinguish admissibility of paperwork from any conclusion about facility condition or regulatory acceptance.

## TRANS · Passenger continuity across an intermodal transfer

A passenger-information team needs to reconcile a rail delay with an accessible bus connection and a terminal notice. Operator schedules, passenger assistance rosters and status feeds are distinct systems. The modal controller owns movement decisions. The passenger service lead may review an advisory but cannot infer permission to move a vehicle. Aviation remains a transport mode with separate authority.

**Review owners** — Passenger services + modal reviewer. **Limit** — No movement commands or public notices.

[Application](../../../docs/USA/sector-frameworks/CAI-USA-Transportation-Framework-Application.md) · [Endpoint design](sectors/cai-usa-transportation.md) · [Diagram](diagrams/cai-usa-transportation.svg) · [Rust source](crypto/examples/sector_review/transportation.rs) · [Sector reference](https://www.tsa.gov/sites/default/files/tsa-security-directive-1580_82-2022-01d-and-memo-508c.pdf)

![Transportation Systems — Passenger continuity across an intermodal transfer. Proposed offline review and evidence flow.](diagrams/cai-usa-transportation.svg)

**Synthetic data only.** Exclude the following from the review package — passenger names, accessibility details, operational routes and vehicle positions. [Security and reporting](../../../SECURITY.md)

### TRANS-R01 · Operator timetable → journey correlation

**Failure.** Service numbers collide across modes and service days.

**Rule.** Use operator, mode, service day, journey ID and offset-aware timestamps. Keep ambiguous local times unresolved.

Proposed operation `usa.trans.journey_interval` · Exception `OFFSET_UNRESOLVED` · CSF 2.0 DE.AE-03 · CPG 1.0.1 2.T

**Input fields** — `operator_token`, `mode`, `service_day`, `journey_token`, `time_with_offset`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| TRANS-R01-N | Rail 12 arrives 23:55 UTC, bus 12 leaves 00:10 next day → two journeys and 15 minutes. | `15.0` |
| TRANS-R01-X | A repeated local 01:10 has no offset → withhold connection interval. | `None` |
| TRANS-R01-R | Operator provides explicit UTC times. Recompute the interval from source times, preserving both service days. | `15.0` |

**Retain for review** — Journey keys, time offsets and interval calculation.

### TRANS-R02 · Assistance roster → transfer assessment

**Failure.** A published connection ignores time required by the agreed assistance plan.

**Rule.** Compare available minutes with the synthetic walking and assistance allowance and require a separately confirmed resource.

Proposed operation `usa.trans.transfer_margin` · Exception `MARGIN_INSUFFICIENT` · CSF 2.0 DE.AE-04 · CPG 1.0.1 1.I

**Input fields** — `itinerary_id`, `available_min`, `walking_min`, `assistance_min`, `confirmed`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| TRANS-R02-N | 15 minutes available, 6 walking plus 7 assistance and confirmed resource → margin +2 minutes. | `2` |
| TRANS-R02-X | Arrival slips by 4 minutes → 11 available, margin −2, flag review even if a prior notice said feasible. | `-2` |
| TRANS-R02-R | New itinerary with 18 available and confirmed assistance → +5, replace the advisory version only. | `5` |

**Retain for review** — Plan version, component minutes, resource confirmation and margin.

### TRANS-R03 · Operator bulletin → passenger channel

**Failure.** A cancellation notice survives correction on one distribution channel.

**Rule.** Require matching revision, validity and receiving acknowledgement per channel. Distinguish delivery from approval.

Proposed operation `usa.trans.notice_alignment` · Exception `STALE_CHANNEL` · CSF 2.0 RC.CO-03 · CPG 1.0.1 5.A

**Input fields** — `notice_id`, `revision`, `channel_id`, `ack_rev`, `text_hash`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| TRANS-R03-N | Three simulated channels acknowledge notice 8 → 3/3 aligned. | `3` |
| TRANS-R03-X | One channel still displays 7 → 2/3, identify the stale channel and hold consistency claim. | `2` |
| TRANS-R03-R | Channel reports 8, reviewer compares text digest and records 3/3. Zero public notices sent. | `3` |

**Retain for review** — Channel receipts, revision digests and manual comparison.

**Human challenge.** Ask staff to resolve a transfer spanning midnight and a repeated local hour. Supply a valid train arrival with an unconfirmed accessibility service and an obsolete terminal notice. Require a precise explanation of the blocked connection and a separately reviewed corrected passenger brief. Never generate movement instructions.

## WATER · Traceable sampling and continuity across two utility services

A utility needs to decide which records belong in a drinking-water review and which belong in a wastewater maintenance report. The sampling plan, laboratory interface, service registry and field-work system have distinct owners. The quality lead evaluates sample provenance. The duty operator verifies service continuity. No water-quality conclusion or process instruction follows from the worksheet.

**Review owners** — Sampling lead + field supervisor. **Limit** — No dosing or water-quality clearance.

[Application](../../../docs/USA/sector-frameworks/CAI-USA-Water-Framework-Application.md) · [Endpoint design](sectors/cai-usa-water.md) · [Diagram](diagrams/cai-usa-water.svg) · [Rust source](crypto/examples/sector_review/water.rs) · [Sector reference](https://www.epa.gov/waterresilience/awia-section-2013)

![Water and Wastewater Systems — Traceable sampling and continuity across two utility services. Proposed offline review and evidence flow.](diagrams/cai-usa-water.svg)

**Synthetic data only.** Exclude the following from the review package — utility maps, sampling locations, measured quality values and live service orders. [Security and reporting](../../../SECURITY.md)

### WATER-R01 · Sampling calendar → chain of custody

**Failure.** A wastewater station satisfies a drinking-water task by local ID alone.

**Rule.** Match service type, utility, station, planned window and accession. Count each planned task at most once.

Proposed operation `usa.water.service_accession` · Exception `SERVICE_MISMATCH` · CSF 2.0 ID.AM-07 · CPG 1.0.1 2.T

**Input fields** — `utility_id`, `service`, `station_id`, `window_id`, `accession_token`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| WATER-R01-N | Four drinking-water tasks and four valid distinct accessions → 4/4 accounted for. | `4` |
| WATER-R01-X | One accession is for a wastewater station with the same number → 3/4 drinking-water tasks, one separate record. | `3` |
| WATER-R01-R | Custodian supplies the missing accession or records an explicit missed task. A later collection cannot erase a historical gap. | `4` |

**Retain for review** — Plan version, service-qualified IDs and custody exception.

### WATER-R02 · Laboratory export → amended observation view

**Failure.** A unit change is mistaken for a thousandfold trend.

**Rule.** Require the same analyte, reporting basis, sample and approved conversion. Preserve qualifiers such as below reporting limit.

Proposed operation `usa.water.qualifier_match` · Exception `QUALIFIER_CONFLICT` · CSF 2.0 DE.AE-02 · CPG 1.0.1 2.U

**Input fields** — `sample_id`, `analyte`, `basis`, `units`, `qualifier`, `revision`, `magnitude`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| WATER-R02-N | Synthetic 0.5 mg/L and 500 µg/L for the same record → equivalent magnitude, one observation. | `True` |
| WATER-R02-X | The second value is qualified as less than 500 µg/L → do not treat it as equality or a measured zero. | `False` |
| WATER-R02-R | Lab supplies amended qualifier and revision chain. Show the applicable bound or confirmed value without inferring safety. | `True` |

**Retain for review** — Original units, conversion factor, qualifier and amendment ID.

### WATER-R03 · Maintenance closure → service continuity report

**Failure.** Ticket closure is conflated with restored service.

**Rule.** Require independent verification for each affected service area and record whether the evidence predates completion.

Proposed operation `usa.water.field_confirmation` · Exception `PREMATURE_CONFIRMATION` · CSF 2.0 RC.RP-05 · CPG 1.0.1 5.A

**Input fields** — `area_id`, `order_id`, `completion_time`, `observation_time`, `observer`.

| Case | Domain exercise pending | Reference value only |
|---|---|---|
| WATER-R03-N | Three closed work orders with three later field attestations → 3/3 supported. | `3` |
| WATER-R03-X | One attestation predates completion → 2/3 supported, one unresolved area. | `2` |
| WATER-R03-R | Field supervisor adds a new time-valid record. Compare all three area IDs with the original scope before closure. | `3` |

**Retain for review** — Completion timeline, field attestation IDs and area coverage.

**Human challenge.** Simulate a network outage that delays uploads from two teams using the same local station number. Give the reviewer a laboratory amendment and a work order closed administratively. Require separate lists of missed samples, changed results and locations lacking independent restoration evidence. Keep manual reporting available.
