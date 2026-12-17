# VAZÃO EVSE Charger Hardware V1 — Requirements Traceability and Configuration Gaps (M1.45)

**Status:** ENGINEERING TRACEABILITY / PROPOSED REQUIREMENT ADDITIONS / PRODUCT APPROVAL OPEN  
**Date:** 2026-12-02  
**Parent:** M1.44 Variant Feature Allocation; V1 Requirements baseline; M1.40 Output Cell Load Allocation; M1.43 Peripheral Interface Modularity  
**Scope:** AC charger family only — Private/Managed Wallbox, Pedestal Single/Dual/Quad and MultiStation  
**Safety note:** This document is a requirements-analysis artefact. It does not approve electrical design, component selection, wiring, ratings, software release, construction or energisation.

## 1. Purpose and interpretation

M1.45 maps the current V1 functional requirements (FR-01…FR-06) and non-functional requirements to the feature allocations proposed in M1.44. It identifies where the existing wording is sufficient for traceability, where measurable acceptance criteria are missing, and which proposed additions need product/engineering approval.

The proposed identifiers in this document are **traceability aliases**, not approved changes to the controlled requirements baseline. No requirement is silently promoted to approved status.

## 2. Status vocabulary

- **COVERED-AT-INTENT:** existing requirement expresses the intent, but implementation and acceptance evidence remain outstanding.
- **PARTIAL:** only part of the allocated feature is covered.
- **GAP:** no sufficiently explicit requirement or acceptance criterion exists.
- **OPEN-DECISION:** product or architecture choice is unresolved.
- **NOT-APPLICABLE:** feature is intentionally not required for that product configuration.
- **VERIFY:** measurable acceptance criteria and evidence must be produced before claiming compliance.

## 3. Existing requirement traceability

| Existing requirement | M1.44 feature allocation | Variant applicability | Assessment | Missing closure evidence |
|---|---|---|---|---|
| FR-01 Vehicle interface | CP/PP, output state, contactor command, critical stop | Every output cell | COVERED-AT-INTENT | Applicable standards/revisions, state transition criteria, fault injection and per-cell verification |
| FR-02 Local control | State machine, measurements, temperatures, protective states, event logs, network-loss behavior | Every output cell; shared services only after fault review | PARTIAL | Exact per-output ownership, measurement requirements, sensor coverage, degraded-mode criteria and test cases |
| FR-03 Communications | Ethernet, Wi-Fi, LTE/4G modular bay | Optional by Wallbox/Single/Dual/Quad; site-level for MultiStation | COVERED-AT-INTENT | Module compatibility contract, identity, isolation/rating evidence, loss/recovery behavior and variant inclusion |
| FR-04 Authentication | Replaceable RFID/NFC reader and secure authorization | Managed variants; optional/absent in private configuration | PARTIAL | Offline authorization policy, reader count/placement, credential lifecycle, secure token/wallet protocol and rejection behavior |
| FR-05 Energy management | Available-power limit, local load management, master allocation | Required coordination where outputs share constrained capacity; site role for MultiStation | PARTIAL | Allocation fairness/priority, stale data, sensor failure, communication loss, limits and recovery acceptance |
| FR-06 Offline mode | Local safety, records, authorization policy and later synchronization | Private/offline and managed variants | PARTIAL | Explicit offline session policy, storage capacity/retention, time confidence, conflict resolution and synchronization audit |
| NFR modular DIN-rail/PCB architecture | Modular auxiliary and peripheral architecture | All variants | COVERED-AT-INTENT | Mechanical/electrical interface definitions and evidence |
| NFR separation of mains, SELV/control and communications | Interface and fault-domain separation | All variants | COVERED-AT-INTENT | Approved isolation boundaries, spacing, ratings and verification |
| NFR serviceable field wiring | Service interface and maintainability | All variants | PARTIAL | Access, labeling, replacement, safe service state and maintenance acceptance |
| NFR identification/wire numbering | Configuration identity and traceability | All variants | PARTIAL | Controlled identifiers, physical marking and record reconciliation |
| NFR event logging with monotonic sequence/timestamps | Local records and diagnostics | All variants | PARTIAL | Clock-loss behavior, monotonicity, retention, integrity and export format |
| NFR secure firmware update | Managed firmware lifecycle | Managed/networked variants; private policy open | PARTIAL | Signing, rollback, interrupted update and offline servicing policy |
| NFR watchdog/controlled restart/default-safe | Local fault handling | Every output controller and shared controller | PARTIAL | Reset-state table, contactor behavior, retained state and fault-injection evidence |

## 4. Proposed requirement aliases and gaps

These aliases provide a stable review vocabulary. They must be renumbered or incorporated into the controlled requirements file only after approval.

| Proposed alias | Requirement intent | Allocation | Current status | Acceptance evidence needed |
|---|---|---|---|---|
| CFG-01 | Every charger exposes a unique product/variant/output-count/configuration identity | BASE / SITE | GAP | Identity schema, physical label and digital record agree |
| CFG-02 | Installed optional modules and revisions are discoverable and recorded | OPTIONAL / SHARED | GAP | Module inventory and mismatch/unknown-module behavior |
| OUT-01 | Each output has individually identifiable state, command, feedback and fault record | CELL | PARTIAL (FR-01/02) | Per-output state/fault test matrix |
| MTR-01 | Measurement ownership and session attribution are explicit per output | CELL / OPEN | OPEN-DECISION | Metering requirements, topology rationale, calibration/accuracy and session attribution tests |
| IND-01 | Minimum local status indication is defined and understandable without cloud access | BASE | GAP | Indicator states, visibility, fault prioritization and usability acceptance |
| SVC-01 | A controlled local service/diagnostic access method exists on every variant | BASE | PARTIAL | Authentication, safe-state behavior, access roles, logs and service procedure |
| OPT-01 | Absence or failure of an optional module cannot defeat mandatory local safety | OPTIONAL | PARTIAL (FR-03/06 intent) | Module-removal/failure tests and dependency matrix |
| FAIL-01 | Each shared or per-cell failure has a defined containment and degraded mode | CELL / SHARED / SITE | GAP | Fault matrix, common-cause review and fault-injection results |
| COM-01 | Communication loss/recovery behavior is defined separately for local control, authorization and CPMS | OPTIONAL / SITE | PARTIAL (FR-03/06) | Loss/recovery scenarios and record reconciliation |
| AUTH-01 | Private, managed-online and managed-offline authorization policies are explicit | BASE / OPTIONAL | OPEN-DECISION | Approved policy and security review |
| LM-01 | Multi-output power allocation remains safe and deterministic under stale/missing data | CELL / SITE | PARTIAL (FR-05) | Input validity, fallback limits, priority and recovery test results |
| TRC-01 | Configuration, firmware, module replacement and commissioning evidence are traceable | BASE | GAP | Data schema, audit history, export and restore tests |
| LOG-01 | Local event records remain ordered and auditable through clock/network/power interruptions | BASE | PARTIAL (FR-02/NFR) | Persistence, sequence, timestamp confidence and integrity tests |
| FW-01 | Firmware update interruption, authenticity failure and rollback have defined outcomes | Managed / OPEN private | PARTIAL | Signed package, rollback and recovery tests |
| PAY-01 | Payment functions are outside mandatory V1 baseline unless separately approved | FUTURE / OPTIONAL | PROPOSED BOUNDARY | Separate product/security/compliance decision before scope inclusion |

## 5. Variant traceability view

| Variant | Mandatory baseline trace | Conditional capabilities | Unresolved variant-specific decisions |
|---|---|---|---|
| Private Wallbox 1 | FR-01, local safety/control subset of FR-02, local records, CFG-01, OUT-01 | Connectivity, RFID/NFC, CPMS and payment may be absent | AUTH-01 private authorization, IND-01, SVC-01, metering implementation |
| Managed Wallbox 1 | FR-01…FR-06 as applicable, CFG-01, TRC-01 | Ethernet/Wi-Fi/LTE, RFID/NFC, CPMS, HMI | Offline policy, module combinations, metering and service access |
| Wallbox 2 | Per-output FR-01/02; shared functions subject to fault analysis | Shared comms, HMI, RFID and service resources | Reader count, shared-module failure containment, independent metering |
| Pedestal Single | Same output-cell contract as single Wallbox plus enclosure/environment requirements | Managed connectivity and authorization | Environmental acceptance, indication, service and meter allocation |
| Pedestal Dual | Two independently diagnosable output cells | Shared comms/UI/authorization candidates | Common-cause limits, shared capacity and metering ownership |
| Pedestal Quad | Four independently diagnosable output cells | Shared site/charger services | Four-cell degraded operation, serviceability and shared-module availability |
| MultiStation | Local charger safety per output plus site coordination | Site manager, CPMS and commercial services | Site-controller failure, partition behavior, local fallback and cross-charger fairness |

## 6. Cross-cutting decisions that must not be conflated

1. **Output independence is a functional safety boundary, not a claim that every output needs a physically separate controller or meter.** Any shared implementation needs evidence and fault analysis.
2. **Metering obligation and meter hardware allocation are separate decisions.** Do not assume one meter can account for multiple outputs.
3. **Communications availability and authorization policy are separate.** A communication outage must not silently imply either free charging or an unsafe stop; the approved local policy must decide.
4. **Optional-module absence and optional-module failure are different scenarios.** Both require explicit expected behavior.
5. **Local load management and site coordination are separate layers.** Site coordination loss must leave each charger within its locally validated limits.
6. **A diagnostic interface is not permission to bypass interlocks or energize an output.**
7. **Payment is not part of the V1 mandatory baseline in M1.44 and remains excluded pending a separate scope/security/compliance decision.**

## 7. Priority closure register

| Priority | Gap | Required next action | Owner/approval |
|---|---|---|---|
| P0 | CFG-01 / TRC-01 | Approve identity fields and traceability lifecycle | Product + engineering |
| P0 | OUT-01 / FAIL-01 | Define per-output observable state/fault contract and shared-failure containment | Controls + safety engineering |
| P0 | OPT-01 / COM-01 | Define safe behavior for missing/failed modules and communication loss | Controls + product |
| P1 | AUTH-01 | Decide private/managed online/offline authorization modes | Product + security |
| P1 | MTR-01 | Resolve metering obligations and per-output attribution | Product + electrical/compliance engineering |
| P1 | IND-01 / SVC-01 | Define minimum local indication and service interface | Product + service engineering |
| P1 | LM-01 | Define stale-data, lost-link and site-manager fallback requirements | Controls + systems engineering |
| P2 | LOG-01 / FW-01 | Define log integrity, clock confidence, update/rollback acceptance | Software/security |
| P2 | PAY-01 | Keep payment out of V1 until separately scoped | Product + compliance |

P0 is a requirements-closure priority only; it is not an electrical safety classification.

## 8. Verification strategy seeds (not executed)

- VT-CFG-01: Compare physical unit label, configuration record, output count and installed module inventory.
- VT-OUT-01: Verify that each output's state, command, feedback and fault record remain attributable to the correct cell.
- VT-OPT-01: Repeat safe-state and core local operation checks with each optional module absent and with defined module-failure simulations.
- VT-COM-01: Exercise network loss, intermittent link, backend outage and recovery without loss of local safety behavior.
- VT-AUTH-01: Exercise approved private, managed-online and managed-offline policies, including expired/revoked/unknown credentials.
- VT-MTR-01: Verify session-to-output measurement attribution and the approved metering accuracy/traceability criteria.
- VT-LM-01: Exercise stale/missing site data, local limit fallback, simultaneous requests and recovery.
- VT-LOG-01: Verify event ordering, persistence, timestamp confidence and audit export across restart/network/time-source interruption.

All tests above are proposed test definitions. **None is claimed executed.** Energized testing requires a separately approved procedure, qualified personnel, suitable facilities and safety controls.

## 9. Relationship to existing engineering holds

- AP-01 auxiliary controller supply evidence and discrepancy remains OPEN.
- No auxiliary PSU, rail, fuse, conductor, converter or distribution topology is selected.
- Protection architecture and contactor implementation remain evidence/review gates.
- SEC-1000 controlled PDF binary custody, local checksum and revision/applicability review remain OPEN.
- No controller or peripheral is selected by this traceability document.
- No schematic, BOM, wiring, electrical rating or product release is authorised.

## 10. Disposition and next milestone

M1.45 establishes document-level traceability and exposes requirements gaps. It does not modify the controlled requirements baseline. Product approval and acceptance criteria remain OPEN.

**Next:** M1.46 should define the configuration identity and module-inventory data contract (CFG-01/CFG-02/TRC-01), including variant ID, output-cell IDs, module identity/revision, firmware/configuration versions, commissioning evidence references and replacement history. Keep physical storage, bus, connector and electrical implementation OPEN until reviewed.
