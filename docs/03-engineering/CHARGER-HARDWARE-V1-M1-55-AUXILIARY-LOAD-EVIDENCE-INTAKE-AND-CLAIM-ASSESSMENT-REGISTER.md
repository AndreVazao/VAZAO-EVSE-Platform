# VAZÃO EVSE AC Chargers — Auxiliary Load Evidence Intake and Claim Assessment Register (M1.55)

**Status:** EVIDENCE INTAKE FRAMEWORK / SOURCE CLAIMS BOUNDED / NO LOAD BUDGET APPROVED  
**Date:** 2026-12-20  
**Scope:** AC charger family Single / Dual / Quad; evidence intake for AUX-01…AUX-16  
**Parents:** M1.33 Auxiliary Power Budget Evidence Matrix; M1.47 Variant and Module Compatibility Catalogue Contract; M1.53 Prioritized Evidence and Decision Register; M1.54 Auxiliary Power Domains and Load Calculation Workbook  
**Branch:** `work/charger-hardware-m1-55-auxiliary-evidence-intake`

> **Engineering disposition:** M1.55 defines a controlled intake and claim-assessment process and records the evidence currently visible in the repository. It does not claim that missing manufacturer binaries have been acquired, hashed or inspected. It does not populate auxiliary load values, calculate a power budget, select components or close any electrical design gate.

## 1. Purpose

M1.54 defines how auxiliary demand is to be calculated after exact load identity, source evidence, quantity, operating mode and simultaneity are known. M1.55 establishes the evidence intake needed to make those inputs auditable.

The immediate objective is to prevent a catalog statement, family-level document, marketing page, similar product, or unverified file from silently becoming a design input.

M1.55 covers:
- source identity and custody;
- manufacturer claim transcription and scope;
- exact product/order-code and revision applicability;
- electrical value semantics and operating conditions;
- conflicts, gaps and evidence-state promotion;
- traceability from each claim to the M1.54 AUX register;
- controlled next actions and stop conditions.

This is a documentary process definition. It is not a supplier approval, design review, electrical calculation or test report.

## 2. Boundaries and non-decisions

M1.55 does not:
- select an auxiliary PSU, converter, rail, fuse, breaker, conductor, connector or distribution topology;
- select or approve a controller, contactor, protection device, meter, sensor, reader, modem, display, printer or cooling device;
- establish simultaneous charging power or output power allocation;
- resolve the historical Single 22 kW / 400 V three-phase record against the owner-specified Single 7.4 kW single-phase envelope;
- resolve Dual phase/voltage;
- decide simultaneous output power for Dual or Quad;
- authorize supplier contact, procurement, fabrication, schematic/PCB/BOM work, energisation or certification.

The owner-specified product envelope remains requirements-only:
- Single: 7.4 kW single-phase, one logical Output Cell;
- Dual: 2 × 22 kW, two logical Output Cells; phase/voltage confirmation OPEN;
- Quad: 4 × 22 kW, three-phase 400 V AC, four logical Output Cells.

These charging-output values are not auxiliary-load evidence and must not be used as auxiliary demand inputs.

## 3. Evidence classes and custody states

Use the M1.47/M1.53 evidence classes and the M1.54 workbook states without collapsing them.

| Evidence class | Meaning in this register | Permitted use |
|---|---|---|
| E0 — Unverified lead | Search result, recollection, filename guess or unconfirmed pointer | Investigation lead only; never a calculation input |
| E1 — Public manufacturer claim | Official product page/catalog listing, without controlled binary inspection | Bounded claim transcription only |
| E2 — Manufacturer-controlled document | Exact official PDF/manual/datasheet with custody and identity established | Claim assessment after applicability review |
| E3 — Manufacturer clarification | Written manufacturer response tied to exact item/revision/question | Clarification evidence; scope must be recorded |
| E4 — Independent technical assessment | Traceable analysis by a competent reviewer against defined requirements | Review evidence; does not replace source custody |
| E5 — Exact-configuration test evidence | Controlled test on identified hardware/software/configuration with raw results | Test claim only within tested scope |
| E6 — Approved engineering disposition | Explicit review and approval by the accountable engineering authority | May close only the named gate and scope |

A source class does not automatically imply a workbook state. For example, an E1 catalog claim cannot be marked HASH-VERIFIED or TEST-VERIFIED.

### 3.1 State transition rules

| State | Entry condition | Required record |
|---|---|---|
| OPEN | Missing, ambiguous or not yet assessed | Gap statement and owner/action |
| SOURCE-LOCATED | Exact source listing or official location found | URL, page title, access date, listed identity |
| BINARY-ACQUIRED | Exact source bytes obtained | Original filename, byte count, retrieval details, immutable custody location |
| HASH-VERIFIED | Local digest calculated and matched to trusted publisher digest | Algorithm, local digest, published digest, match result |
| REVISION-RECONCILED | Internal identity, revision and applicability assessed | Title, revision/date, order-code scope, firmware applicability |
| CLAIM-ASSESSED | Individual claim checked against source context and requirement | Exact quote/paraphrase, location, units, conditions, reviewer |
| CALCULATED | Traceable inputs used in M1.54 arithmetic | Formula, input record IDs, configuration, mode and workbook revision |
| REVIEWED | Independent review accepted a defined calculation/interpretation | Reviewer, date, scope, comments and disposition |
| TEST-VERIFIED | Exact configuration test evidence accepted | Procedure, hardware/software identity, raw result references and limits |
| CONFLICTED | Sources or requirements disagree or cannot be reconciled | Competing records, impact, stop condition and resolution owner |
| NOT-APPLICABLE | Explicitly excluded for a named configuration | Technical rationale, scope and independent reviewer |

Do not skip states by implication. A file being downloadable does not establish revision applicability; a matching hash does not establish technical correctness; a calculation does not establish design approval.

## 4. Source custody record

Create one source record for every distinct document or web listing. Do not merge two files because their filenames look similar or because both mention the same controller.

Mandatory fields:

| Field | Required content |
|---|---|
| Source record ID | Stable unique identifier |
| Manufacturer / publisher | Legal or published source identity |
| Product / order code | Exact applicable item, or explicitly UNKNOWN |
| Source title | Exact listed/internal title |
| Filename | Exact original filename where a binary exists |
| Revision / version / date | Publisher label and internal document identity kept separate |
| Firmware applicability | Exact stated version/range or UNKNOWN |
| Source URL | Exact URL observed; never reconstructed from a filename |
| Access timestamp | UTC date/time and retrieval context |
| Published size | As listed by publisher |
| Published digest | Algorithm and value exactly as published |
| Local file custody | Controlled path/record ID, or NOT ACQUIRED |
| Local byte size | Exact local byte count, or NOT AVAILABLE |
| Local digest | Calculated digest, or NOT CALCULATED |
| Digest comparison | MATCH / MISMATCH / NOT CHECKED |
| Evidence class/state | Explicit current classification |
| Applicability assessment | Exact item, variant, environment and limitations |
| Reviewer | Named role/person and review date |
| Open conflicts | Linked conflict IDs |
| Change history | What changed, why, and source record revision |

Preserve original bytes read-only. Do not overwrite an earlier source record when a new regional listing, filename, version or digest appears. Create a new record and link the relationship.

## 5. Claim assessment record

Create one claim record per independently testable statement. A paragraph containing a supply voltage, maximum current and no-load value must become separate claims if their conditions or scopes differ.

Mandatory fields:

1. Claim ID and source record ID.
2. Exact manufacturer/order code and hardware revision.
3. Exact source page, section, table, row or figure.
4. Faithful claim transcription; distinguish direct quotation from paraphrase.
5. Claim type: supply range, steady consumption, maximum continuous, inrush, peak, pickup, holding, output limit, thermal, isolation, interface, environmental or lifecycle.
6. Value, unit, tolerance and measurement basis.
7. AC/DC, rail/input/output and reference point.
8. Operating mode, duration, repetition and duty cycle.
9. Temperature, mounting, ventilation and derating conditions.
10. External loads/peripherals included or excluded.
11. Simultaneous/aggregate conditions and explicit exclusions.
12. Applicability to exact VAZÃO configuration: YES / NO / UNKNOWN.
13. Contradictory claims and linked conflict IDs.
14. Evidence class and current state.
15. Assessment result: ACCEPT FOR REVIEW / BOUNDED CLAIM ONLY / REJECTED / OPEN.
16. Reviewer, review date and rationale.
17. M1.54 AUX row and calculation input field affected, if any.

No claim is accepted as a calculation input merely because it contains a number. The reviewer must establish that the exact source, product, operating condition and input rail match the calculation record.

## 6. Existing controller evidence — bounded register

The repository contains prior source observations for Phoenix Contact CHARX SEC-1000, item 1139034. This section preserves those observations as recorded in M1.30, M1.42, M1.49 and M1.50. It does not represent a new live manufacturer-page check or local PDF inspection.

### 6.1 Document identity records

| Record | Filename / identity | Publisher-listed digest | Custody and interpretation |
|---|---|---|---|
| SEC-EV-01 | `um_en_charx_sec_109999_en_09.pdf`, Version 09, listed 22.7 MB | `753e7579ab961b85245c4b9cde7a1d4e2741cec7205616fa3d370bfeec0eae7` | Historical official listing record; binary not acquired or locally hashed in the recorded work |
| SEC-EV-02 | `um_en_charx_sec_109999_en_c09.pdf`, c09, listed 22.9 MB | `89b650bbad08892021dd4434f03788cb1f6b21f023bb449ea16e8d57b57b143c` | Later official regional listing record; binary not acquired or locally hashed in the recorded work |
| SEC-EV-03 | `packb_charx_sec_1000_110094_ia_00.pdf`, Version 00, listed 1.8 MB | `1475cc63314dd74ef812229bff092ef2a160824bc41cdd9c0f22e984296198c4` | Separate connecting-instructions listing; binary not acquired or locally hashed in the recorded work |

The publisher digests above are transcribed records, not locally verified checksums. SEC-EV-01 and SEC-EV-02 remain distinct and CONFLICTED until binary/document comparison and authoritative applicability clarification are completed. Do not infer that c09 is identical to Version 09.

Official source page previously recorded:
https://www.phoenixcontact.com/fr-be/produits/automate-de-charge-ac-charx-sec-1000-1139034

### 6.2 Bounded catalog claims

| Claim ID | Claim previously recorded | Evidence boundary | Current status |
|---|---|---|---|
| SEC-CL-01 | Product catalog states 12 V DC ±5% | Public catalog claim; controlled document and terminal applicability not reconciled | BOUNDED CLAIM ONLY |
| SEC-CL-02 | Product catalog states maximum 2 A standalone | Meaning of standalone, external load inclusion and operating conditions not fully evidenced | BOUNDED CLAIM ONLY |
| SEC-CL-03 | Product catalog states no-load below 50 mA without external loads | Explicitly excludes external loads; not a complete controller-plus-peripheral budget | BOUNDED CLAIM ONLY |
| SEC-CL-04 | Catalog describes four digital inputs | Interface claim; exact revision and configuration applicability remain to be checked | BOUNDED CLAIM ONLY |
| SEC-CL-05 | Catalog describes four low-side digital outputs up to 600 mA each | Individual claim does not prove aggregate simultaneous capability, thermal behavior or suitability for a selected load | BOUNDED CLAIM ONLY |
| SEC-CL-06 | Earlier help material records +12 V ±0.6 V | Applicability to the SEC-1000 input/terminal and exact product revision unresolved | CONFLICTED / OPEN |
| SEC-CL-07 | Earlier help material refers to nominal 6 A CHARX DIN-rail/backplane context | Backplane context is not evidence of a VAZÃO EVSE rail rating or SEC-1000 terminal budget | NOT A VAZÃO DESIGN INPUT |

These claims must not be combined into an assumed power budget. In particular:
- 2 A standalone is not a verified allowance for external peripherals;
- below 50 mA no-load is not the active controller consumption with peripherals;
- 4 × 600 mA does not establish a 2.4 A simultaneous aggregate output capability;
- the backplane 6 A context must not be transferred to a VAZÃO rail;
- none of these claims closes AP-01.

### 6.3 Required SEC-1000 evidence to progress AP-01

| Evidence ID | Required item | Acceptance condition | State |
|---|---|---|---|
| AP01-E01 | Exact controlled operating/installation manual | Binary custody, digest match, internal revision and item applicability established | OPEN |
| AP01-E02 | SEC-1000 connecting instructions | Exact order-code applicability and relevant supply/connection clauses inspected | OPEN |
| AP01-E03 | Controller supply input envelope | Min/nominal/max, tolerance, ripple, transients and startup conditions evidenced | OPEN |
| AP01-E04 | Controller own consumption | Idle, active, communications, fault, startup and recovery modes distinguished | OPEN |
| AP01-E05 | Peripheral output limits | Per-output and aggregate limits, simultaneity, short-circuit and thermal behavior evidenced | OPEN |
| AP01-E06 | External peripheral load compatibility | Exact supported device identities and consumption profiles documented | OPEN |
| AP01-E07 | Brownout/reset behavior | Output-state, restart and configuration-retention behavior evidenced | OPEN |
| AP01-E08 | Independent claim review | Claim-to-requirement map and documented reviewer disposition | OPEN |

No manufacturer response or supplier outreach is claimed. Existing request text in M1.53 remains a draft template and is NOT SENT.

## 7. AUX-01…AUX-16 intake routing

The following routing identifies what evidence must be collected for each M1.54 load class. It does not identify approved products.

| AUX | Evidence intake focus | Minimum exact-source package | Current disposition |
|---|---|---|---|
| AUX-01 Controller | Own supply and consumption; external-load boundary; startup/reset | Exact controller manual, installation instructions, operating profiles and revision applicability | OPEN; SEC-1000 claims bounded only |
| AUX-02 Controller peripherals | Per-module consumption and interface constraints | Exact module order code, hardware revision, datasheet/manual, simultaneous output conditions | OPEN |
| AUX-03 Switching actuator | Coil supply, pickup, inrush, holding, release and duty | Exact actuator/coil datasheet and applicable installation instructions | OPEN; no actuator selected |
| AUX-04 Feedback/conditioning | Sensor/interface consumption and diagnostic behavior | Exact feedback device and conditioning interface documentation | OPEN |
| AUX-05 Residual-current interface | Device/interface consumption and fault-state behavior | Exact protection-device and interface documentation | OPEN; no protection device selected |
| AUX-06 Metering | Supply and communication consumption by mode | Exact meter datasheet, wiring and communications/register documentation | OPEN; no meter selected |
| AUX-07 RFID/NFC | Standby, polling and RF activation profile | Exact reader datasheet and supported host/interface conditions | OPEN; optional |
| AUX-08 Ethernet | Port, switch, link and traffic demand; PoE only if explicitly supported | Exact switch/interface datasheet and port population conditions | OPEN |
| AUX-09 LTE | Registration, transmit burst, weak-signal and standby demand | Exact modem/router and antenna configuration documentation | OPEN; optional |
| AUX-10 HMI/display | Brightness, active, dimmed, startup and standby demand | Exact display/indicator datasheets and configuration | OPEN; optional |
| AUX-11 Payment | Idle, transaction and accessory peak | Exact terminal/peripheral integration and power documents | OPEN; optional |
| AUX-12 Sensors | Sensor and conditioning consumption over environmental range | Exact sensor and interface datasheets | OPEN |
| AUX-13 Cooling | Running, startup, stall/locked-rotor and control demand | Exact thermal study and selected device documentation | OPEN; no thermal design frozen |
| AUX-14 Load manager | Offline, active, recovery and communications demand | Exact controller datasheet and operating profile | OPEN; no controller selected |
| AUX-15 Printer | Standby, motor/heater peak and print duty | Exact printer datasheet and duty-cycle conditions | OPEN; optional |
| AUX-16 Service interface | Connected-tool demand and service-state behavior | Exact interface, isolation and service documentation | OPEN |

### 7.1 Configuration and quantity evidence

Every source claim must be linked to one explicit configuration context:
- Single: one logical Output Cell;
- Dual: two logical Output Cells; phase/voltage unresolved;
- Quad: four logical Output Cells; owner-specified three-phase 400 V AC output envelope only;
- optional modules: only when explicitly fitted in the configuration;
- site/MultiStation loads: kept separate from charger-level loads.

Do not infer physical quantities from logical cell count where the M1.40 allocation is unresolved. Record quantity as OPEN until the exact architecture establishes it.

## 8. Conflict register and stop conditions

| Conflict ID | Subject | Current conflict / gap | Required resolution | State |
|---|---|---|---|---|
| M155-C01 | SEC-1000 manual identity | c09 and Version 09 differ in filename, listed size, version label and publisher digest | Acquire both exact binaries or obtain authoritative manufacturer mapping; compare and document applicability | CONFLICTED |
| M155-C02 | SEC-1000 supply range | Catalog 12 V ±5% and earlier help +12 V ±0.6 V have unresolved scope/applicability | Inspect controlled exact-product documents and obtain clarification if needed | OPEN |
| M155-C03 | SEC-1000 current claims | 2 A standalone, no-load below 50 mA and output claims do not define full external-load profile | Obtain exact manual and peripheral/output limits; preserve separate claim conditions | OPEN |
| M155-C04 | Quantity/allocation | Shared versus per-cell instances not frozen | Reconcile M1.40 allocation with exact product configuration and fault analysis | OPEN |
| M155-C05 | Simultaneity | Startup, actuator pickup, communications and optional loads may coincide | Establish sourced profiles and an approved operating-sequence model | OPEN |
| M155-C06 | Variant envelope | Historical Single 22 kW reference conflicts with owner-specified Single 7.4 kW single-phase; Dual phase/voltage unresolved | Product-owner decision; do not infer or overwrite | OPEN |

Stop conditions:
1. Missing exact order code or revision: do not promote the claim to a calculation input.
2. Missing binary URL or inaccessible download: record the exact observed failure; do not construct URLs or retry blindly.
3. Hash mismatch: quarantine the copy and mark CONFLICTED.
4. Conflicting revisions or supply claims: preserve both records and stop dependent calculations.
5. Unknown external-load inclusion: do not use the value as aggregate demand.
6. Missing transient profile: do not substitute steady current for peak/inrush.
7. Unapproved simultaneity: do not apply diversity or assume staggered events.
8. Missing quantity basis: do not infer counts from product labels.
9. Supplier outreach not authorized: keep requests internal and NOT SENT.
10. Any claim that could affect safety/protection: hold for qualified engineering review; this register does not approve it.

## 9. Intake workflow and review checkpoints

1. **Locate:** record the exact official source page and observed download identity.
2. **Acquire:** obtain the exact binary through the official source; preserve original bytes and retrieval metadata.
3. **Hash:** calculate local SHA-256 and compare with a trusted publisher digest.
4. **Identify:** inspect internal title, revision, date, item/order-code and firmware applicability.
5. **Extract:** create separate claim records for each value and condition; include page/table references.
6. **Assess:** check scope, operating modes, units, external loads, environmental conditions and limitations.
7. **Reconcile:** record contradictions without silently choosing the preferred value.
8. **Map:** link the accepted-for-review claim to one AUX instance and one M1.54 input field.
9. **Calculate:** only after quantity, mode, rail and source inputs are traceable; retain calculations as NOT CALCULATED until then.
10. **Review:** independent review of the claim and any calculation before promotion.
11. **Change control:** on a new document revision, reopen every affected claim and calculation; do not assume unchanged values.

### 9.1 Minimum review questions

- Is the source published by the manufacturer or an authorized controlled source?
- Does the exact order code match the candidate under review?
- Is the revision and firmware applicability known?
- Is the stated value typical, rated, maximum, peak, inrush, pickup, holding or no-load?
- What external loads are included or excluded?
- Which input rail and reference point does the value describe?
- Are tolerance, temperature, mounting and duty-cycle conditions stated?
- Is the value valid in the operating mode being calculated?
- Is simultaneous operation explicitly supported or prohibited?
- Does another source contradict the claim?
- Does accepting the claim imply a safety, protection or certification conclusion beyond its evidence?

## 10. Verification seeds — NOT RUN

| ID | Verification intent | Required evidence | State |
|---|---|---|---|
| VT-55-01 | Verify source custody metadata completeness | Source record, original filename, byte count, URL and retrieval log | NOT RUN |
| VT-55-02 | Verify publisher digest against local binary | Original binary, local SHA-256 output and publisher digest | NOT RUN |
| VT-55-03 | Verify revision and item applicability | PDF metadata/internal title/revision plus exact order-code mapping | NOT RUN |
| VT-55-04 | Verify claim extraction traceability | Claim IDs with page/table references and reviewer check | NOT RUN |
| VT-55-05 | Verify no E1 claim is promoted to controlled-document evidence | Evidence-state audit across AUX records | NOT RUN |
| VT-55-06 | Verify AUX claim-to-workbook mapping | M1.54 input links and configuration identity | NOT RUN |
| VT-55-07 | Verify conflict preservation | c09/Version 09 and supply-range conflict records remain linked | NOT RUN |
| VT-55-08 | Verify revision-change impact handling | Reopen affected claims and calculation inputs on source revision change | NOT RUN |

These are proposed documentary verification seeds. They have not been executed and do not imply hardware, firmware, laboratory or electrical testing.

## 11. Exit criteria and next controlled sequence

M1.55 can be considered for documentary review when:
1. every source record has a stable ID and explicit custody state;
2. every numeric claim has a separate claim record and conditions;
3. no publisher listing is described as a locally verified binary;
4. every claim is mapped to the relevant AUX row and configuration, or remains explicitly unmapped;
5. conflicts and stop conditions remain visible;
6. all proposed verification seeds are still NOT RUN unless actual evidence is separately attached;
7. M1.54 numerical inputs remain OPEN until source and quantity requirements are met.

Subsequent evidence work should prioritize AP-01/SEC-1000 custody because it affects the controller input and peripheral boundary, then proceed through AUX-03/AUX-05 switching and protection interfaces, followed by measurement and optional modules. This is an evidence-priority sequence, not a component preference or selection.

## 12. Current disposition

- M1.55 defines a documentary source-custody and claim-assessment process.
- SEC-EV-01/02/03 remain source-listing records; their binaries are NOT ACQUIRED in the recorded evidence.
- Publisher digests are NOT locally verified.
- SEC-EV-01 vs SEC-EV-02 remains CONFLICTED.
- SEC-CL-01…SEC-CL-07 are bounded claims only; no controller consumption budget is approved.
- AUX-01…AUX-16 remain OPEN for exact load evidence and configuration population.
- AP-01 and M1.54 closure gates remain OPEN.
- No numerical auxiliary budget is calculated.
- VT-55-01…VT-55-08 are NOT RUN.
- No supplier contacted; no request sent.
- No component, controller, PSU, rail, fuse, conductor, protection device, actuator, meter, sensor, connector or optional module selected.
- No schematic, PCB, BOM, firmware, wiring, CAD or production release.
- No physical test, mains energisation, conformity assessment or certification claimed.


## 13. Official manufacturer product-page leads — NOT SELECTIONS

During the M1.55 evidence pass, official Phoenix Contact product-page content was inspected for three items that the SEC-1000 product page lists among compatible products. These are source leads only. The listing relationship does not establish suitability for a VAZÃO charger, an approved configuration, a required quantity, a safe architecture or an auxiliary power budget.

The consulted pages are public catalog pages/snapshots, not controlled binary datasheets. Their claims are E1 / SOURCE-LOCATED unless a separate controlled document is acquired and assessed. No local binary, publisher digest comparison or independent technical review is recorded here.

| Lead ID | Manufacturer item | M1.54 routing | Manufacturer-page observations | Evidence boundary |
|---|---|---|---|---|
| M155-L01 | Phoenix Contact EV-RCM-6DC-WAT, item 1309697 | AUX-05 | Official page describes a one-channel AC/DC residual-current monitoring module for one charging point; lists 10.8–13.2 V DC supply range and minimum nominal consumption of 60 mW | Minimum consumption only; no maximum/complete profile established. No protection suitability or approval inferred. |
| M155-L02 | Phoenix Contact ISKRA WM3M4C energy meter, item 1429603 | AUX-06 | Official page snapshot lists supply from the measuring circuit | No separate auxiliary-rail consumption established by this claim. Measurement purpose, per-output attribution, certification scope and market applicability remain OPEN. |
| M155-L03 | Phoenix Contact STEP3-PS/1AC/12DC/2.5/PT, item 1170953 | M1.54 source candidate / auxiliary-source evidence only | Official page lists 12 V DC output, 2.5 A nominal output current, 30 W nominal output power; AC inrush is listed as typically 35 A at 25 °C | This is a manufacturer catalog claim, not a VAZÃO selection or sizing result. Input conditions, transient envelope, mounting, temperature derating, protection and complete system compatibility require controlled review. No PSU selected. |

### 13.1 Source locations and claim limits

- M155-L01: https://www.phoenixcontact.com/en-us/products/residual-current-monitoring-module-ev-rcm-6dc-wat-1309697
  - Product-page content lists the 10.8–13.2 V DC nominal supply range and minimum nominal consumption 60 mW. It does not provide a maximum consumption profile in the inspected page content.
  - The page identifies IEC 62955 in its standards field; this is a catalog statement, not a VAZÃO conformity assessment or approval.
- M155-L02: https://www.phoenixcontact.com/en-pc/products/measuring-instrument-iskra-wm3m4c-energymeter-1429603
  - The inspected manufacturer catalog snapshot lists supply from the measuring circuit. Do not invent a separate DC auxiliary load from this statement.
  - Catalog accuracy-class and current-range claims are not treated as approval for billing, Portuguese legal metrology or a VAZÃO output-cell measurement architecture.
- M155-L03: https://www.phoenixcontact.com/pt-pt/produtos/power-supply-step3-ps1ac12dc25pt-1170953
  - The inspected product page lists 12 V DC / 2.5 A, 30 W, typical 35 A AC inrush at 25 °C, and temperature derating above 50 °C. These are separate catalog claims with their own conditions.
  - The source page's "compatible products" relationship is not an engineering selection. The published data does not establish suitability for the actual VAZÃO configuration, required load profile, fault containment, protection coordination or installation.
  - Do not compare the nominal 2.5 A output directly with the SEC-1000 2 A standalone catalog claim to conclude adequacy. External loads, operating profiles, transient response and system-level architecture remain unresolved.

### 13.2 Follow-up evidence required

| Lead | Required next evidence | State |
|---|---|---|
| M155-L01 | Exact controlled datasheet/installation instructions; maximum consumption, output/interface behavior, revision and compatibility conditions | OPEN |
| M155-L02 | Exact controlled meter datasheet, wiring/communications documents, intended-use and legal scope; confirm whether measuring-circuit supply is the only supply in the exact variant | OPEN |
| M155-L03 | Exact controlled datasheet and installation instructions; full input/output operating envelope, derating, transient response, protection and applicable conditions | OPEN |

No item above is selected, approved, purchased, wired, tested or energized. M1.54 remains unpopulated and AP-01 remains OPEN.


## 14. Current disposition — addendum

- M155-L01…M155-L03 are official manufacturer product-page leads only; no controlled binaries or local hashes were added.
- RCM maximum consumption remains unknown; the 60 mW statement is a minimum, not a complete budget input.
- The energy meter's catalog supply statement does not establish a separate auxiliary-rail load or billing suitability.
- The STEP3 power-supply claims do not establish VAZÃO suitability and do not select a PSU.
- No new M1.54 calculation input was accepted; AP-01 and all workbook gates remain OPEN.

**M1.55 disposition:** ready for documentary review as an evidence-intake framework with bounded manufacturer-page leads only. It does not close an engineering gate or authorize procurement, construction, testing or energisation.
