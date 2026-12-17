# VAZÃO EVSE Charger Hardware V1 — Prioritized Evidence and Decision Register (M1.53)

**Status:** OPEN ENGINEERING EVIDENCE REGISTER / NO COMPONENT APPROVAL  
**Date:** 2026-12-11  
**Scope:** AC charger family only — controller evidence, auxiliary power AP-01, per-output protection/switching, and per-output metering/session attribution  
**Parents:** M1.29, M1.30, M1.31, M1.32, M1.33, M1.38–M1.52  
**Branch:** `work/charger-hardware-m1-53-evidence-decision-register`

## 1. Purpose and release boundary

M1.53 converts the highest-priority unresolved engineering dependencies into a controlled register of evidence requests, decisions, acceptance conditions and stop rules. It is intended to make the next evidence-gathering actions precise and auditable.

It does not:
- approve Phoenix SEC-1000 or any other controller;
- resolve the SEC-1000 c09 / Version 09 document identity conflict;
- infer an auxiliary supply rating, rail, fuse, conductor or distribution topology;
- select or approve a contactor, RCD/RDC-DD/RCM, meter, sensor or connector;
- define protective thresholds, timing, fallback current, pinouts or wiring;
- authorize supplier contact, procurement, schematic/BOM freeze, mains energisation or conformity claims.

All items start OPEN unless a bounded source fact is explicitly recorded. A manufacturer web/catalog claim is not controlled manual evidence, and a document title or published checksum is not proof that the binary has been acquired or locally verified.

## 2. Evidence and decision state model

| State | Meaning | Permitted use |
|---|---|---|
| OPEN | Evidence or decision is missing | Must remain a release blocker where applicable |
| REQUEST-DEFINED | Exact evidence/request has been formulated internally | Does not mean request sent |
| SOURCE-LOCATED | Official source listing identified | Does not prove binary custody |
| BINARY-ACQUIRED | Exact file acquired with provenance and immutable custody record | Still requires local hash and revision/applicability review |
| HASH-VERIFIED | Local cryptographic hash matches a trusted manufacturer-published digest or documented source | Does not prove technical applicability |
| REVISION-RECONCILED | Document identity, revision, firmware and applicability are resolved | Claims still require technical assessment |
| CLAIM-ASSESSED | Individual claim evaluated against controlled source and system requirement | Does not approve the component/system |
| TEST-VERIFIED | Controlled test completed on identified configuration with traceable results | Closes only the tested criterion |
| APPROVED | Explicit accountable engineering approval for exact scope | Only valid for the named model/revision/configuration |
| CONFLICTED | Sources or requirements disagree | Blocks affected decision |
| NOT-APPLICABLE | Reasoned, reviewed exclusion for exact configuration | Must not hide an unassessed applicable requirement |

No status is advanced by inference. Every transition requires an evidence reference, date, exact scope and reviewer. The terms “request defined” and “request sent” are deliberately separate.

## 3. Priority register

| ID | Priority | Workstream | Decision / evidence question | Required closure package | Owner role (proposed) | Current state | Release impact |
|---|---|---|---|---|---|---|---|
| EV-01 | P0 | SEC-1000 document custody | Which exact SEC-1000 manual binary and revision applies to order code 1139034 and firmware 1.9.1? | Original files, official source provenance, local SHA-256, metadata/pages, manufacturer revision clarification | Document control + controller engineer | CONFLICTED / OPEN | Blocks controller claims and AP-01 |
| EV-02 | P0 | SEC-1000 supply interface | What are the controller supply operating range, consumption envelope, startup/transient behavior and conditions for all connected peripherals? | Controlled manual, supply specification, operating modes, peripheral load schedule, written clarification for conflicting figures | Controller engineer | OPEN | Blocks AP-01 and auxiliary source sizing |
| EV-03 | P0 | AP-01 auxiliary budget | What exact loads share each proposed auxiliary domain and what are their verified steady, peak, inrush and simultaneous demands? | Named load inventory, source documents, per-cell/shared quantities, operating-mode simultaneity, calculations and independent review | Electrical engineer | OPEN | Blocks PSU/rail/distribution selection |
| EV-04 | P0 | Per-output protection | What is the approved protective function and coordination architecture for each Output Cell? | Installation assumptions, applicable standards review, fault levels, PE/bonding, residual-current strategy, overcurrent/short-circuit coordination, exact device evidence and FMEA | Safety/electrical engineer | OPEN | Blocks protection device selection and energisation |
| EV-05 | P0 | Switching/feedback | How is each output switched, monitored and made safe under welded contact, feedback mismatch, coil loss and controller reset? | Exact actuator datasheet, coil pickup/hold/inrush, feedback architecture, interface limits, fault analysis and verification plan | Electrical/control engineer | OPEN | Blocks contactor/driver selection |
| EV-06 | P0 | Metering/session attribution | What energy measurement is required per output and per session, and is it diagnostic, billing or both? | Product use case, legal/metrology applicability assessment for target market, exact meter/certificate scope, wiring/interface docs, accuracy and attribution verification | Product + metering engineer | OPEN | Blocks meter selection and billing claims |
| EV-07 | P1 | Shared fault domains | Which controller, auxiliary, communication, HMI and measurement resources may be shared without unacceptable common-cause impact? | Exact dependency graph, failure-mode analysis, affected-cell matrix and tests | Systems/safety engineer | OPEN | Blocks multi-output combinations |
| EV-08 | P1 | Evidence governance | Who approves each claim, requirement, deviation and exact configuration? | Named accountable reviewers, approval record and configuration scope | Engineering lead | OPEN | Blocks release dossier |
| EV-09 | P1 | Supplier clarification | What exact unresolved manufacturer questions need written answers? | Approved question set, supplier identity, authorization to send, sent-date and response archive | Procurement + technical owner | REQUEST-DEFINED only after internal approval | No supplier contact implied |

## 4. EV-01 — SEC-1000 source identity and binary custody

### 4.1 Known source records (not locally verified)

| Record | Filename | Listed size | Manufacturer-published SHA-256 | Current interpretation |
|---|---|---:|---|---|
| SEC-1000 manual candidate A | `um_en_charx_sec_109999_en_c09.pdf` | 22.9 MB | `89b650bbad08892021dd4434f03788cb1f6b21f023bb449ea16e8d57b57b143c` | Current regional listing observed in M1.49/M1.50; label c09 |
| SEC-1000 manual candidate B | `um_en_charx_sec_109999_en_09.pdf` | 22.7 MB | `753e7579ab961b85245c4b9cde7a1d4e2741cec7205616fa3d370bfeec0eae7` | Earlier Version 09 record; equivalence to candidate A not established |
| Connecting instructions | `packb_charx_sec_1000_110094_ia_00.pdf` | 1.8 MB | `1475cc63314dd74ef812229bff092ef2a160824bc41cdd9c0f22e984296198c4` | Separate installation/connecting document; version 00 |

The digests above are manufacturer-published values copied from the earlier source record. No local binary acquisition or SHA-256 verification is claimed for any of the three files.

### 4.2 Required custody procedure

1. Obtain the exact official download resource URL from the manufacturer site or an authorized supplier. Do not construct or guess a URL from a filename.
2. Record retrieval date/time, source page, URL, redirects, file name, byte size, content type and retrieval method.
3. Preserve the original bytes read-only; do not rename the source file before hashing.
4. Calculate local SHA-256 and compare byte-for-byte with the manufacturer-published digest. Record mismatch as CONFLICTED; do not replace the record.
5. Extract PDF metadata, page count, document identifier, revision/version, publication date and firmware applicability.
6. Compare candidate A and candidate B at binary level and document level. A matching title or firmware note is not proof of equivalence.
7. Ask Phoenix Contact to clarify the mapping between c09 and Version 09, applicable product order code, firmware 1.9.1 and whether any later release changes supply/consumption/interface claims.
8. Keep the connecting instructions as a separate document with its own custody and applicability assessment.
9. Only after steps 1–8 may individual technical claims be promoted for engineering assessment.

### 4.3 Stop conditions

- No exact official resource URL: stop retrieval; do not guess.
- Download service quota/error: record exact error and stop repeating blind attempts.
- Local digest mismatch: quarantine copy; seek a trusted source; do not inspect it as controlled evidence.
- Revision/firmware ambiguity: retain CONFLICTED state.
- A manual does not explicitly cover an external peripheral: its load remains OPEN.
- No supplier/manufacturer contact is recorded as sent in M1.53.

## 5. EV-02 / EV-03 — AP-01 controller supply and auxiliary budget

### 5.1 Bounded claims already recorded

The SEC-1000 product catalog claims recorded in earlier milestones are:
- 12 V DC ±5%;
- maximum 2 A standalone;
- no-load consumption below 50 mA without external loads;
- four digital inputs;
- four low-side digital outputs, catalog claim up to 600 mA each.

These statements are not a complete system load profile. The 2 A standalone figure is not a verified aggregate allowance for external peripherals. The no-load figure excludes external loads. The individual low-side output claim does not prove a simultaneous aggregate limit, thermal derating, or suitability for any selected load.

Earlier official help/documentation material also exposed +12 V ±0.6 V and a nominal 6 A CHARX DIN-rail/backplane context. Applicability to the SEC-1000 terminal supply and the VAZÃO EVSE auxiliary distribution has not been established. A backplane rating must not be reinterpreted as a VAZÃO EVSE rail rating.

### 5.2 AP-01 closure evidence

| Evidence ID | Required information | Required precision / condition | State |
|---|---|---|---|
| AP01-E01 | Exact controller supply input limits | Min/nominal/max, tolerance, ripple, transient and startup conditions | OPEN |
| AP01-E02 | Controller own consumption | Idle, active, communication, fault, startup and firmware modes | OPEN |
| AP01-E03 | Peripheral output limits | Per-output and aggregate limits, simultaneous operation, short-circuit and thermal behavior | OPEN |
| AP01-E04 | External peripheral load table | Exact supported device/model, steady, peak, inrush and duty cycle | OPEN |
| AP01-E05 | Supply interruption/brownout response | Reset, output state, recovery, configuration retention and unintended restart prevention | OPEN |
| AP01-E06 | Environmental derating | Temperature, mounting, ventilation and applicable installation conditions | OPEN |
| AP01-E07 | Independent interpretation | Claim-to-requirement map and review sign-off | OPEN |

### 5.3 Auxiliary load population model

M1.33 AUX-01…AUX-16 remain the controlled load inventory. Populate a row only when exact manufacturer evidence exists. For every candidate configuration, distinguish:
- per-cell loads (switching actuator, feedback, protection interface, meter, vehicle interface electronics);
- charger-shared loads (controller, network switch, shared HMI/reader where justified);
- site loads (park coordinator and site communications);
- optional loads (RFID/NFC, LTE, display, payment/printer, cooling);
- service-only loads.

For each named rail and operating mode, calculate steady demand, credible coincident peak, time-dependent startup/inrush, actuator pickup/holding, conversion/distribution loss and source derating. Do not insert generic margins or assume all loads are simultaneous without a documented model. Do not select a PSU, rail, fuse, conductor or topology until the calculation and review are complete.

### 5.4 AP-01 acceptance rule

AP-01 can be considered for closure only when EV-01/EV-02 evidence is controlled, all applicable loads have exact model/revision and source, simultaneity is defined, the calculations include worst credible operating/fault modes, and an independent reviewer accepts the source and distribution design. A catalog value alone cannot close AP-01.

## 6. EV-04 / EV-05 — per-output protection and switching evidence

### 6.1 Per-output protection decision record

M1.31 P-01…P-16 remain OPEN. The following minimum decisions must be captured for each output and then checked for common/shared domains:

| Decision ID | Required decision/evidence | Must identify | Current state |
|---|---|---|---|
| PROT-01 | Installation and charger isolation boundaries | Supply/earthing assumptions, isolation points, service/lockout | OPEN |
| PROT-02 | Overcurrent and short-circuit coordination | Prospective fault levels, upstream/downstream devices, cable/component coordination | OPEN |
| PROT-03 | Residual AC current protection | Applicable protection arrangement and exact device evidence | OPEN |
| PROT-04 | Smooth DC residual current detection/response | Required function, exact device/interface, applicable coordination | OPEN |
| PROT-05 | PE continuity and bonding | Complete PE path, enclosure/door/connector bonding and verification | OPEN |
| PROT-06 | Switching and contactor fault response | Exact actuator, duty, coil data, feedback and welded-contact detection | OPEN |
| PROT-07 | CP/PP state and invalid signal behavior | Controlled controller source, state table and independent verification | OPEN |
| PROT-08 | Surge/transient strategy | Installation exposure, withstand and coordinated protection | OPEN |
| PROT-09 | Thermal protection | Component/enclosure limits, loss model, sensor coverage and tests | OPEN |
| PROT-10 | Cable/connector | Exact connector/cable variant, ratings, temperature, mechanical and certificate scope | OPEN |
| PROT-11 | Auxiliary SELV/control separation | Source, isolation, protective separation, fault propagation and load budget | OPEN |
| PROT-12 | Metering vs protective measurement roles | Which measurement is safety-related and which is energy/billing | OPEN |
| PROT-13 | Local safe-state | Reset, brownout, watchdog, communications loss and invalid sensor behavior | OPEN |
| PROT-14 | Multi-output fault containment | Shared feeder/source/controller fault effect and affected-cell set | OPEN |
| PROT-15 | Service/test access | Access control, isolation, safe state and audit | OPEN |
| PROT-16 | Emergency/service stop applicability | Risk/standards review and exact functional requirement | OPEN |

No protection threshold, RCD type, trip curve, current rating, breaking capacity, pole count or conductor size is supplied here. Those are design outputs requiring applicable standards review, installation assumptions, exact device documentation and qualified engineering approval.

### 6.2 Switching and feedback evidence

M1.32 SW-01…SW-15 and proposed SW-T01…SW-T08 remain requirements/evidence gates, not verified hardware. For each output capture:
- actuator exact manufacturer/order code, coil variant and revision;
- rated operational duty and applicable utilization category from controlled documentation;
- coil steady, pickup, inrush, hold, suppression and release behavior;
- controller/driver electrical compatibility and interface protection;
- auxiliary feedback contact identity, truth table, diagnostic coverage and failure modes;
- welded/stuck contact, open coil, shorted driver, loss of feedback, reset and brownout responses;
- simultaneous switching behavior where more than one cell shares an auxiliary source;
- controlled test procedure and evidence from the exact configuration.

A command signal is not proof that the power contact opened. Feedback semantics and diagnostic coverage must be evidenced independently.

## 7. EV-06 — metering and session attribution

### 7.1 Requirement decisions before meter selection

For each product SKU, the product owner must decide and record:
1. Is measurement for diagnostics/energy visibility, customer reporting, commercial billing, or more than one purpose?
2. Is every output required to produce separately attributable energy per session?
3. Is the device expected to be part of a regulated measurement/billing chain?
4. Which target markets and deployment types are in scope (private, semi-public, public, fleet/site)?
5. What accuracy, certification, sealing, data retention and audit requirements apply?
6. What is the source of truth for session start/stop and meter register snapshots?
7. How are resets, meter replacement, communication loss, rollover, time-quality issues and interrupted sessions handled?

No meter-sharing architecture is assumed. A common feeder meter cannot be used to claim per-output session energy without a defensible allocation and accepted measurement method. A meter's MID statement or certificate must be checked for exact order code, configuration, intended use and legal scope; it is not blanket approval for Portuguese commercial billing.

### 7.2 Meter evidence package

| Evidence ID | Required evidence | State |
|---|---|---|
| MTR-E01 | Approved measurement use case and market scope | OPEN |
| MTR-E02 | Exact meter manufacturer, order code, hardware/firmware revision | OPEN |
| MTR-E03 | Controlled datasheet, wiring and communications/register documentation | OPEN |
| MTR-E04 | Certificate/declaration and exact scope, if required | OPEN |
| MTR-E05 | Accuracy, environmental and installation conditions | OPEN |
| MTR-E06 | Per-output/session binding and register snapshot semantics | OPEN |
| MTR-E07 | Reset, replacement, rollover and data-integrity handling | OPEN |
| MTR-E08 | Independent verification plan and traceable test evidence | OPEN |
| MTR-E09 | Market-specific metrology/legal review for commercial billing | OPEN |

The Carlo Gavazzi EM340 and EM24 references in M1.29 remain candidates only. Neither is selected or approved by M1.53.

## 8. Shared-domain and variant propagation rules

| Variant | Minimum evidence scope | Additional shared-domain obligation |
|---|---|---|
| Private Wallbox 1 | One cell; controller, protection, switching, measurement and auxiliary source | Offline policy and private-use metering decision |
| Managed Wallbox 1 | One cell plus managed services if fitted | WAN/CPMS failure cannot defeat local safety; managed session reconciliation |
| Wallbox 2 | Two separately attributable cells | Common controller/auxiliary/network/reader/meter fault analysis and simultaneous operation |
| Pedestal Single | One cell plus pedestal enclosure/environment | Environmental, mechanical and service access evidence |
| Pedestal Dual | Two cells | Independent/common feeder alternatives assessed separately from auxiliary topology |
| Pedestal Quad | Four cells | Four-cell concurrent demand and common-cause/affected-cell analysis |
| MultiStation | Each charger and each cell plus site entity | Site coordinator loss/partition and charger-local authority |

A shared controller or supply is not automatically prohibited, but it is not approved by reuse alone. Every shared resource requires a dependency graph, failure-mode analysis, bounded affected-cell set, safe response and verification evidence. A commercial option cannot command or bypass an output's protective function.

## 9. Evidence request templates (not sent)

### 9.1 Phoenix Contact — SEC-1000

Request exact clarification for order code 1139034:
- authoritative mapping between manual filenames c09 and Version 09, publication/revision identity and firmware applicability;
- current controlled operating/installation manual and connecting instructions for the exact order code;
- supply input limits and consumption conditions across operating modes;
- exact meaning and scope of “maximum 2 A standalone” and “no-load below 50 mA without external loads”;
- digital output current limits, simultaneous/aggregate limits, short-circuit protection and thermal derating;
- external peripheral supply limits and startup/transient behavior;
- reset, brownout, watchdog and safe output state behavior;
- applicable firmware release notes and compatibility matrix.

### 9.2 Protection / switching suppliers

For each exact candidate, request controlled datasheet, installation instructions, certificates/declarations, operating limits, coordination tables, coil/feedback characteristics, environmental derating, lifecycle status and fault behavior. Do not send a generic request that could produce family-level data without exact order-code applicability.

### 9.3 Meter supplier

For each exact candidate, request certificate and scope, configuration-specific accuracy, wiring, register map, reset/rollover behavior, sealing requirements, firmware identity and written clarification of intended billing/metrology use in the target market.

These templates are internal engineering content only. No supplier has been contacted and no request has been sent.

## 10. Decision log

| Decision ID | Decision required | Options / evidence needed | Decision authority (role) | State |
|---|---|---|---|---|
| DEC-53-01 | SEC-1000 manual identity and applicable revision | c09 vs Version 09 binary/source reconciliation and manufacturer clarification | Controller engineering + document control | OPEN |
| DEC-53-02 | SEC-1000 use as VAZÃO controller | Complete functional, safety, interface and lifecycle evidence | Product + control/safety engineering | OPEN |
| DEC-53-03 | Auxiliary distribution architecture | Central, per-cell or hybrid evaluated against verified load and fault domains | Electrical/safety engineering | OPEN |
| DEC-53-04 | Per-output protection implementation | Exact installation assumptions, standards, calculations and device evidence | Qualified electrical/safety engineer | OPEN |
| DEC-53-05 | Contactor and feedback implementation | Exact actuator and verified driver/feedback behavior | Electrical/control engineering | OPEN |
| DEC-53-06 | Metering purpose and physical allocation | Diagnostic vs billing, per-session requirements and legal scope | Product + metrology/legal + engineering | OPEN |
| DEC-53-07 | Shared resources in Dual/Quad/MultiStation | Failure analysis, common-cause review and variant test evidence | Systems/safety engineering | OPEN |
| DEC-53-08 | Supplier outreach authorization | Approved named recipient, exact request and user/project authorization | Project owner / procurement | OPEN |

No decision above is made by this register.

## 11. Verification plan seeds — NOT RUN

| Test ID | Scope | Test intent | Required evidence |
|---|---|---|---|
| VT-53-01 | Controller | Verify supply behavior over approved input envelope and operating modes | Instrumented input/output traces, exact firmware and manual revision |
| VT-53-02 | Controller | Startup, brownout, reset, watchdog and recovery | State/output trace proving no unintended energisation |
| VT-53-03 | Auxiliary | Measure steady/peak/inrush for each declared load combination | Calibrated instruments, raw traces, load configuration and calculation comparison |
| VT-53-04 | Auxiliary | Verify shared-domain fault and affected-cell response | Approved fault-injection method and cell-by-cell observations |
| VT-53-05 | Protection | Verify each approved protection function and coordination | Approved test procedure, exact device configuration and qualified review |
| VT-53-06 | Switching | Verify coil pickup/hold/release and feedback mismatch/welded-contact detection | Exact actuator/driver/controller identities and raw results |
| VT-53-07 | Metering | Compare per-output energy attribution against traceable reference | Calibration traceability, session mapping and uncertainty/acceptance basis |
| VT-53-08 | Metering | Reset, rollover, replacement and communication interruption | Register snapshots, event logs and reconciliation results |
| VT-53-09 | Dual/Quad | Simultaneous operation and asymmetric fault | Independent cell identity and bounded shared-domain effects |
| VT-53-10 | MultiStation | Site coordinator/network loss and recovery | Charger-local enforcement and auditable site reconciliation |

All VT-53 scenarios are NOT RUN. They require approved hardware, safe laboratory conditions, exact configuration identity, competent personnel and approved procedures. No mains test or energisation is authorized by this document.

## 12. Exit criteria and next sequence

1. Resolve EV-01 binary custody and document revision identity.
2. Assess EV-02 controller supply and peripheral claims from controlled evidence.
3. Populate AP-01 with exact loads, operating modes and verified simultaneity.
4. Close protection and switching requirements against exact candidate evidence and installation assumptions.
5. Approve the metering use case and target-market legal scope before comparing meter candidates.
6. Complete shared-domain failure analysis for each multi-output variant.
7. Obtain independent engineering review of each decision record.
8. Only then promote exact candidates to READY FOR REVIEW; approval remains a separate explicit decision.

## 13. Current disposition

- SEC-1000 c09 / Version 09 identity: CONFLICTED / OPEN; binaries not acquired or locally hashed.
- AP-01 and AP-02…AP-10: OPEN.
- Protection P-01…P-16: OPEN.
- Switching SW-01…SW-15 and proposed SW-T01…SW-T08: not hardware-verified.
- Metering candidate selection and billing applicability: OPEN.
- Supplier requests: templates only, NOT SENT.
- Proposed verification tests: NOT RUN.
- No controller, PSU, rail, fuse, conductor, contactor, RCD/RDC-DD/RCM, meter, sensor, connector, RFID reader, modem, HMI or payment device selected.
- No schematic, PCB, BOM, wiring, CAD or production release.
- No physical/firmware tests, mains energisation, conformity assessment or certification claimed.

**M1.53 disposition:** a prioritized evidence and decision register is published for review. It does not close any technical gate or authorize procurement, construction or energisation.
