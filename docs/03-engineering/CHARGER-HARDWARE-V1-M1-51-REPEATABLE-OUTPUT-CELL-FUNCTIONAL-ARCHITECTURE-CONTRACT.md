# VAZÃO EVSE Charger Hardware V1 — Repeatable Output Cell Functional Architecture Contract (M1.51)

**Status:** FUNCTIONAL ARCHITECTURE PROPOSAL / REVIEW REQUIRED / NO ELECTRICAL DESIGN RELEASE  
**Date:** 2026-12-08  
**Parent inputs:** M1.28 Repeatable Output Channel Architecture; M1.40 Output Cell Load Allocation and Fault-Containment Matrix; M1.43 Peripheral Interface Modularity and Fault-Domain Contract; M1.44 Variant Feature Allocation; M1.45 Requirements Traceability; M1.46 Configuration Identity; M1.47 Compatibility Catalogue; M1.50 SEC-1000 evidence status  
**Scope:** AC charger output-cell functional boundaries and repeatable composition across Wallbox 1/2, Pedestal Single/Dual/Quad and MultiStation. Charger platform only.

## 1. Purpose and decision boundary

M1.51 defines a consistent functional contract for one independently managed AC charging output, then composes that contract into products with one, two or four outputs. The aim is to make the output-cell boundary explicit before selecting controller hardware, protection devices, switching actuators, meters, connectors, auxiliary supplies or physical distribution.

An **Output Cell** is the smallest product-level unit to which one vehicle connection, one charging session, one local EVSE operating state, one output-specific switching permission and one attributable measurement record are assigned.

This is a logical boundary. It does not prescribe a separate enclosure, PCB, controller, PSU, protective device or physical compartment. Physical implementation must be established through safety analysis, controlled component evidence, fault-current/protection coordination, thermal assessment and independent review.

M1.51 is not a safety case, detailed design, wiring instruction, certification assessment or release authorization. No hardware candidate is selected and no test is claimed.

## Owner-specified charger-family envelope — SPECIFIED ONLY (2026-12-14)

The following product envelope is supplied by the project owner and is recorded as a product requirement only. It is not an electrical rating approval, implementation, test result or real-operation verification.

| Charger | Owner-specified output envelope | Phase / voltage stated by owner | Logical Output Cells | State |
|---|---|---|---:|---|
| Single | 7.4 kW | Single-phase | 1 | SPECIFIED ONLY |
| Dual | 2 × 22 kW | Phase / voltage not independently frozen in this statement | 2 | SPECIFIED ONLY; confirmation OPEN |
| Quad | 4 × 22 kW | Three-phase, 400 V AC | 4 | SPECIFIED ONLY |

The common product concept is a common base board / base control assembly plus modular power assemblies. This describes the product architecture only. It does not define the base-board partition, power-module count, conversion topology, bus, connectors, ratings, isolation, protection or physical implementation.

The 22 kW three-phase / 400 V reference in earlier repository material (including M1.1/M1.2 and M1.23) is retained as historical engineering context. It conflicts with the newly owner-specified Single 7.4 kW single-phase envelope. The owner must decide whether the older Single reference is superseded or retained as a separate SKU. For Dual, the M1.23 400 V three-phase 22 kW-class reference is not promoted to a confirmed product requirement without explicit confirmation.

No current, conductor section, protective-device rating, supply capacity, simultaneity guarantee or installation topology is inferred from nominal power. All product values remain NOT IMPLEMENTED, NOT TESTED and NOT VERIFIED IN REAL OPERATION.

## 2. Functional boundary and ownership

Each Output Cell shall own, or have an explicitly evidenced interface to, the following functions:

| Function ID | Cell-owned function | Minimum contract | Not delegated to |
|---|---|---|---|
| OC-F01 | Vehicle/output identity | Stable cell ID mapped to exactly one physical Type 2 output | Shared UI or cloud |
| OC-F02 | CP/PP interface | Cell-specific vehicle/cable state acquisition and controlled pilot behavior | Park supervisor |
| OC-F03 | Local EVSE state machine | One authoritative state per cell; invalid inputs cannot create charging permission | CPMS/application CPU |
| OC-F04 | Charging permission | Permission derived from the approved local state and required protective conditions | Payment/RFID/HMI |
| OC-F05 | Power switching command | Cell-specific command path to the approved switching arrangement | Another cell's controller |
| OC-F06 | Switching-state evidence | Cell-specific feedback, mismatch detection and fault response | Command echo alone |
| OC-F07 | Protective-state interface | Cell-specific protective status and invalid/fault handling from the approved protection design | Shared telemetry |
| OC-F08 | Current-limit enforcement | Enforce the currently valid local limit; reject invalid, stale or out-of-range supervisory requests | Cloud-only policy |
| OC-F09 | Measurement attribution | Measurement/session association unambiguously tied to this cell | Shared meter without validated attribution |
| OC-F10 | Session lifecycle | Start, active, stop, interrupted, faulted and recovery records belong to one cell | Shared transaction state |
| OC-F11 | Diagnostics | Fault/event identity includes cell ID and source; diagnostic access cannot bypass protection | Uncontrolled service port |
| OC-F12 | Configuration identity | Product, cell, hardware/software and fitted-module identity traceable as defined by M1.46 | UI labels alone |

A function may be implemented in shared hardware only if its logical cell ownership remains explicit and the shared implementation is assessed for common-cause failure, isolation, availability, fault propagation, data attribution and recovery.

## 3. Cell interfaces and dependency classes

M1.43's functional interface classes are retained. The following table maps them to cell contracts without assigning electrical pinouts, voltages, ratings, protocols or isolation barriers.

| Interface domain | Class | Cell relationship | Failure rule |
|---|---|---|---|
| CP/PP and vehicle connection | S — safety-critical | One independently attributable interface per output | Invalid/lost state cannot create permission; affected cell enters approved safe response |
| Protective device / residual-current status | S | Protection boundary attributable to each output | Protection fault must not be hidden by another cell's status |
| Switching command and feedback | S | Separate command and evidence identity per output | No cross-cell command; mismatch inhibits/terminates according to approved safety analysis |
| Metering | M — measurement-critical | One measurement attribution per session/output | Shared measurement only after accuracy, attribution, failure and regulatory suitability review |
| Local current-limit enforcement | S/M — safety and control boundary | Limit applied independently by each output | Missing, stale or invalid allocation invokes approved conservative local behavior |
| RFID/NFC authorization | C — commercial | Optional; may be per-cell or shared service | Failure cannot bypass electrical safety or corrupt another cell's session |
| Ethernet/LTE/CPMS | C | May be charger- or site-shared | Network loss cannot defeat local safety or local current ceiling |
| HMI / indicators | C | Per-cell or shared display with unambiguous output mapping | Display fault cannot create permission or obscure mandatory protective behavior |
| Payment / receipt | C | Optional; explicit session-to-cell binding required | Transaction failure cannot command switching or transfer a session to another output |
| Temperature/environment monitoring | S/M depending on hazard analysis | Cell-local where needed; enclosure-shared only for genuinely shared hazards | Shared sensor cannot mask a cell-local hazard |
| Service/diagnostic access | A — service | Cell-scoped authorization and read/write boundaries | Service mode cannot bypass protective chain or bridge safety domains |
| Park/load manager link | E — external coordination | Supervisory input to local cell limit | Loss or invalid message cannot increase local permitted current |

The class labels are functional priorities, not a declaration of certified safety integrity or electrical isolation.

## 4. Output Cell state ownership

Each cell shall maintain an authoritative local state machine. M1.51 defines state ownership and transition evidence, not the final state names, timings, pilot values or detailed safety reaction.

| State group | Entry evidence | Cell responsibility | Shared-service influence |
|---|---|---|---|
| Unavailable / disabled | Configuration, service lock or approved inhibit | Keep output unavailable and record reason | Shared UI may display reason only |
| Available / idle | Local self-check and required protective interfaces valid | Advertise availability according to approved EVSE behavior | Authorization service may be reachable or offline |
| Vehicle detected | Valid cell-specific CP/PP evidence | Bind vehicle presence to this cell | No shared service may reassign physical output |
| Authorization pending | Local policy requires authorization | Hold permission until policy decision is valid | RFID/CPMS/payment may supply identity/decision only |
| Ready / charging permitted | All local prerequisites and valid limit satisfied | Own permission and enforce cell limit | Supervisor may lower limit; cannot override safety |
| Energy transfer | Approved local state and switching evidence | Monitor cell-specific state, measurement and protection | CPMS receives telemetry; it does not switch power |
| Stopping | Local/vehicle/operator stop request or required protective event | Remove/withdraw permission using approved sequence | Shared services may request stop but cannot delay mandatory local response |
| Faulted / inhibited | Invalid protection, state mismatch, controller fault or other approved fault | Enter defined safe response, latch/report where required | Shared service cannot clear a safety fault without authorized local recovery |
| Recovery / self-check | Authorized recovery condition | Verify prerequisites before returning to availability | Remote service cannot force restart or bypass checks |

Exact transition conditions, time limits, reset policy and safe-state definition require the approved safety analysis and selected hardware evidence. No numerical threshold is introduced here.

## 5. Composition across product variants

| Product | Logical cell count | Shared services permitted for analysis | Required invariant |
|---|---:|---|---|
| Private Wallbox 1 | 1 | Optional local network/UI; may be fully offline | One local state and one attributable output |
| Managed Wallbox 1 | 1 | CPMS, Ethernet/LTE, RFID and optional HMI | Remote service remains supervisory |
| Wallbox 2 | 2 | Authorization, HMI, network and local load coordinator may be considered shared | Two independent cell identities, limits, switching permissions, protective status and session attribution |
| Pedestal Single | 1 | Optional network and local UI | Same cell contract as Wallbox 1 |
| Pedestal Dual | 2 | Charger-level services may be shared after review | No cross-cell actuation, fault masking or ambiguous metering |
| Pedestal Quad | 4 | Charger-level services may be shared after review | Four repeatable cell contracts; mechanical cross-layout does not alter logical independence |
| MultiStation / park | Explicit cells per charger and chargers per site | Site supervisor, WAN, CPMS and park-level allocation | Each charger/cell retains local safe operation and conservative fallback |

The same cell contract is reused for every output. The number of cells changes quantities and system-level simultaneity, not the ownership of a vehicle connection or the requirement for cell-specific permission and feedback.

## 6. Shared-service rules and common-cause review

A shared service is permitted only as a candidate architecture, not by default. Before approval, its design record must answer:

1. Which cells lose service when the shared component, supply, bus or software process fails?
2. Can the failure cause unintended permission, switching, limit increase or misleading protective status?
3. Can one cell's short, reset, noise, thermal event or invalid data disturb another cell?
4. Is each cell's state and measurement still attributable during partial failure?
5. Does a restart restore a known safe state without automatic unintended re-energisation?
6. Is local charging behavior defined when authorization, WAN, HMI, payment or park coordination is unavailable?
7. Are shared-service maintenance and replacement possible without silently changing another cell's configuration or identity?

### 6.1 Shared controller

A shared controller is not presumed suitable for multiple outputs. It requires manufacturer evidence for the exact multi-output operating mode, independent state/control channels, watchdog/reset behavior, I/O independence, supported cell count, firmware applicability and failure containment. Otherwise, treat controller ownership as per-cell/open pending selection.

### 6.2 Shared auxiliary source

A common auxiliary source does not erase cell ownership. Any shared source must be assessed for branch isolation/protection, short-circuit propagation, brownout, transient coupling, thermal loading, restart behavior and effect on unrelated cells. M1.40's AP-01 and AP-06..AP-10 gates remain open. No source, rail, fuse, branch device or conductor is selected.

### 6.3 Shared communications and authorization

Shared communications, RFID, HMI or payment may provide identity, policy, telemetry and user interaction. They cannot directly energize a cell or override local protection. Offline policy must be explicit per product configuration. A communication loss must not cause a cell to exceed its locally validated limit.

### 6.4 Shared measurement

A single meter serving multiple outputs is not accepted by assumption. Approval requires a controlled measurement architecture demonstrating per-session attribution, accuracy under simultaneous operation, fault detection, data integrity, billing/regulatory suitability and behavior when a channel or communications path fails. Until then, per-output measurement remains the default requirement, not a selected physical implementation.

## 7. Local load-management contract

Load management is a supervisory allocation function layered above cell-local enforcement.

- The applicable feeder/site budget is established by an approved installation and product configuration.
- The coordinator allocates a permitted current ceiling to each cell.
- Each cell independently enforces the valid ceiling together with its own local EVSE/protective constraints.
- A cell must reject malformed, stale, unauthenticated or unsupported allocation messages.
- Loss of coordinator, measurement input or communication invokes a separately approved conservative fallback; fallback values are not defined by M1.51.
- A remote CPMS/cloud command cannot be the only mechanism enforcing an electrical feeder limit.
- A fault in one cell must not result in another cell receiving an increased limit unless the allocation algorithm and all affected limits have been validated.
- Allocation, input quality, communication state, fallback activation and recovery must be auditable per cell.

No load-management algorithm, fallback current, bus, protocol, master controller or measurement device is selected in this milestone.

## 8. Fault propagation and expected containment

| Initiating event | Required containment boundary | Required evidence before approval |
|---|---|---|
| CP/PP interface fault on cell A | Cell A | Fault response and proof cell B/C/D state remains correctly identified |
| Contactor command/feedback mismatch on cell A | Cell A power permission and switching path | Fault injection, feedback truth table, restart/clear rules |
| Protective interface fault on cell A | Cell A protective boundary | Selected protection evidence and approved safety analysis |
| Meter fault or data corruption on cell A | Cell A measurement/session record | Plausibility, invalid-data handling and no cross-session attribution |
| Cell-local controller reset | Affected cell; shared-controller effects explicitly assessed | Reset/watchdog behavior and unaffected-cell continuity evidence |
| Shared controller reset | All dependent cells enter individually defined safe responses | Exact shared topology, reset domains, output-state verification |
| Shared auxiliary source brownout | Every dependent cell identified; no undefined restart | Supply transient, reset, branch and recovery evidence |
| Optional RFID/HMI/payment failure | Commercial service only, except defined availability policy | Demonstrate no electrical permission or cell-identity corruption |
| Ethernet/LTE/CPMS outage | Communications/service domain | Offline operation and local safety/current-limit verification |
| Park coordinator loss | Allocation coordination domain | Local fallback and no limit increase on stale commands |
| Service port fault or misuse | Authorized service boundary and affected cell only | Access control, isolation, command allowlist and interlock evidence |
| Shared enclosure thermal event | All affected cells explicitly identified | Thermal model, sensor coverage and approved response |

These are verification obligations, not claims that containment has been demonstrated. No test was executed for M1.51.

## 9. Cell identity, event and measurement model

Each product configuration shall map:

- immutable charger identity;
- product family and variant;
- output-cell identity and physical connector/port;
- installed controller and module identities/revisions;
- firmware and configuration versions;
- local load-management role and current-limit source;
- session identity and authorization reference;
- measurement source and measurement record;
- active faults, event sequence and recovery history;
- commissioning and service evidence.

Minimum event envelope proposed for review:

| Field | Purpose |
|---|---|
| charger_id | Identifies the physical charger |
| output_cell_id | Identifies exactly one output cell |
| event_id / sequence | Supports ordering, deduplication and audit |
| event_time + time_quality | Records timestamp and clock confidence |
| session_id (nullable) | Associates event to a session without inventing one |
| source_module_id + revision | Identifies the reporting source |
| state_before / state_after | Records a state transition where applicable |
| fault_code + severity (nullable) | Structured fault classification |
| configuration_version | Links event to the active configuration |
| evidence_reference | Links to measurement, commissioning or service evidence |

This is a logical data contract proposal. It does not select storage, bus, encoding, API or cryptographic mechanism. It must be reconciled with M1.46 before implementation.

## 10. Verification scenario seeds

The following are proposed test cases only. They are **NOT RUN** and require a controlled bench/test plan, approved hardware and safe test conditions.

| ID | Scenario | Expected observation |
|---|---|---|
| VT-OC-01 | Single-cell normal lifecycle | All state transitions and event/session references map to the sole cell |
| VT-OC-02 | Dual cells active simultaneously | Independent state, current limit, switching feedback and measurement attribution |
| VT-OC-03 | Quad cells active in all supported combinations | Four distinct cell identities; no cross-channel state or session mapping |
| VT-OC-04 | Stop/fault one cell while another is active | Affected cell responds; unaffected cell remains correctly controlled within validated shared-domain assumptions |
| VT-OC-05 | Invalid CP/PP state on one cell | No permission from invalid state; no identity substitution from another cell |
| VT-OC-06 | Switching feedback mismatch on one cell | Correct cell fault/inhibit and auditable event |
| VT-OC-07 | Shared authorization service outage | Product's approved offline policy applied without changing protective behavior |
| VT-OC-08 | WAN/CPMS loss during session | Local session and safety state remain authoritative |
| VT-OC-09 | Load coordinator link loss | Approved local fallback applied; no uncontrolled current-limit increase |
| VT-OC-10 | Stale or malformed allocation message | Message rejected and rejection recorded |
| VT-OC-11 | Shared auxiliary source brownout | Every dependent cell follows defined safe reset/recovery; no unintended re-pickup |
| VT-OC-12 | Shared meter candidate under simultaneous sessions | No ambiguous attribution; invalid measurement is detected and handled |
| VT-OC-13 | Optional module short/reset | No unapproved disturbance to cell safety/control domains |
| VT-OC-14 | Service access targets one cell | No unintended access or command path to another cell |
| VT-OC-15 | Module replacement / configuration mismatch | Unknown or incompatible module remains disabled; configuration audit records discrepancy |

Passing a future scenario requires recorded setup, exact hardware/software versions, calibrated instrumentation where relevant, expected/observed results, deviations and reviewer disposition. A scenario name or automated workflow success is not a physical test result.

## 11. Open decisions and traceability

| Gate | Decision still required | Closure evidence |
|---|---|---|
| M151-G01 | Approve the logical Output Cell definition and mandatory functions | Product/engineering review and requirement traceability |
| M151-G02 | Decide per-cell versus shared controller implementation | Exact controller evidence and multi-output fault analysis |
| M151-G03 | Establish protective-device and switching boundaries | Applicable standards analysis, controlled device evidence and safety review |
| M151-G04 | Establish measurement architecture and billing attribution | Measurement requirements, approved meter evidence and regulatory review |
| M151-G05 | Approve shared-service fault domains | Common-cause/fault-propagation analysis and recovery design |
| M151-G06 | Approve local load-management message and fallback contract | M1.24/M1.27 reconciliation, local enforcement and verification plan |
| M151-G07 | Reconcile identity/event schema with M1.46 | Schema review, migration/versioning and audit acceptance |
| M151-G08 | Reconcile compatibility decisions with M1.47 | Evidence-backed compatibility outcomes per variant/cell/module |
| M151-G09 | Close auxiliary supply and branch allocation gates | AP-01..AP-10 evidence, calculations and independent review |
| M151-G10 | Define verification readiness for each variant | Approved test plan, fixtures, instrumentation and safety controls |

### Explicit non-decisions

- No output-cell controller or shared controller selected.
- No protection, RCD/RCM, contactor, meter, sensor, connector or cable selected.
- No pinout, voltage, current rating, isolation level, timing threshold or fallback current defined.
- No shared meter, shared safety controller or shared auxiliary topology approved.
- No CPMS, payment, RFID, HMI or WAN dependency introduced into local safety.
- No schematic, PCB, BOM, wiring schedule or CAD drawing released.
- No prototype test, mains energisation, conformity assessment or certification claimed.

## 12. Next milestone

M1.52 should reconcile this functional contract against the existing requirements and the M1.45 FR/NFR traceability, then create a variant-by-variant acceptance matrix that identifies mandatory evidence for each cell count and optional-module combination. The work should remain review-only until G01..G10 are resolved through evidence and engineering approval.

**M1.51 disposition:** repeatable Output Cell functional ownership, interfaces, state ownership, shared-service rules, fault-containment obligations and verification seeds documented. Logical architecture is proposed, not approved. Electrical implementation, controller selection, physical isolation, tests and release remain OPEN.
