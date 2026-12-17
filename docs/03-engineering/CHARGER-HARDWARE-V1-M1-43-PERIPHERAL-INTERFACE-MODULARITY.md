# VAZÃO EVSE Charger Hardware V1 — Peripheral Interface Modularity and Fault-Domain Contract (M1.43)

**Status:** INTERFACE CONTRACT / DESIGN INPUT ONLY / NO ELECTRICAL INTERFACE RATINGS APPROVED  
**Date:** 2026-12-01  
**Scope:** Charger-local peripheral interfaces and optional-module fault containment across Wallbox, Single, Dual and Quad AC charger variants  
**Parent:** M1.39 Modular Auxiliary Distribution Architecture Review; M1.40 Output Cell Load Allocation and Fault-Containment Matrix; M1.41/M1.42 controller evidence closure  
**Constraint:** AP-01 remains open; this document does not select controller, PSU, rail, protection, conductor, connector, topology or components.

## 1. Objective

Establish a repeatable interface model so the charger product family can reuse functions and optional modules without creating unnecessary variant-specific wiring or software, while preventing non-safety peripherals from becoming dependencies of local charging safety.

This is a functional/interface contract. It does not define electrical ratings, pinouts, voltages, isolation levels, cable sections, or safety certification. Those require exact component documentation and engineering review.

## 2. Interface classes and priority

| Class | Meaning | Design rule |
|---|---|---|
| S — Safety / charge-control boundary | CP/PP state interpretation, protective sensing, contactor command/feedback, output state | Local, deterministic and fail-safe; no cloud or optional UI dependency |
| M — Metering / operational measurement | Energy meter, current/voltage measurement, temperature/diagnostic sensors | Loss must be detected; charging response is determined by approved requirement and risk analysis |
| C — Communications | Ethernet, LTE, CPMS/backend, service link | Connectivity loss must not bypass local safety; defined offline mode |
| U — User interface | LEDs, display/HMI, buttons, sound/feedback | UI failure cannot command unsafe output state; UI optional per configuration |
| A — Access / commercial | RFID/NFC, payment, prepaid token | Authorization service may inhibit start; must never override safety; offline policy explicitly configured |
| E — Expansion / auxiliary | future options, environmental controls, auxiliary devices | Isolated/contained module boundary; no undocumented shared fault propagation |

Priority when conflicts occur: S safety boundary > approved operating policy > local metering/diagnostics > authorization/commercial policy > UI convenience > cloud service.

## 3. Interface inventory (functional; no pinout/rating claims)

| Interface ID | Function | Required/optional | Boundary owner | Failure policy / dependency |
|---|---|---|---|---|
| IF-S01 | Vehicle CP/PP and connector state interface | Mandatory per output | Output Cell | State invalid or fault: local state machine follows approved safe response; no UI/cloud dependence |
| IF-S02 | Protective residual-current/DC detection interface | Mandatory as required by approved protection design | Output Cell / safety chain | Fault or loss of valid signal invokes documented safety response; exact sensor and diagnostic coverage unresolved |
| IF-S03 | Contactor/actuator command | Mandatory per output | Output Cell | Local control only; cloud cannot directly command energisation |
| IF-S04 | Contactor auxiliary feedback / welded-contact diagnostic | Mandatory requirement per output | Output Cell | Feedback mismatch blocks/inhibits and raises latched diagnostic according to validated state logic |
| IF-M01 | Energy meter / measurement interface | Mandatory for metering configuration; protocol and meter TBD | Cell or validated charger-shared domain | Communication/measurement fault is explicitly detected; behavior follows requirements and metering obligations |
| IF-M02 | Local temperature/environment sensors | Configuration-dependent; sensor coverage TBD | Cell / enclosure domain | Missing/out-of-range signal diagnosed; no sensor assumed without evidence |
| IF-C01 | Ethernet communications | Optional product configuration; local service/CPMS capability | Charger-shared | Loss affects remote services only unless local policy requires inhibit; must preserve safety |
| IF-C02 | LTE/cellular communications | Optional | Charger-shared | Loss leaves offline mode; not a safety dependency |
| IF-C03 | Local controller/service interface | Required for commissioning/service concept; exact interface TBD | Charger-shared or controller | Access controlled; diagnostics read-only by default; safety parameters protected |
| IF-U01 | Status indicators | Optional UI module; basic status indication requirement TBD | Charger-shared or cell | Indicator fault does not alter output safety or state |
| IF-U02 | HMI/display/touch | Optional | Charger-shared | UI unavailable: safe operational policy defined; no unsafe output command path |
| IF-U03 | Physical buttons/user input | Optional | Charger-shared | Input debounced/validated; never direct contactor drive |
| IF-A01 | RFID/NFC reader | Optional | Charger-shared or cell | Reader unavailable: defined authorization fallback; no safety override |
| IF-A02 | Payment terminal / payment interface | Future optional | Commercial module | Payment failure affects authorization only; payment device not in safety chain |
| IF-E01 | Auxiliary-module expansion connector/bus | Optional architecture capability | Charger-shared | Explicit allowed module list, connector keying, electrical ratings and fault isolation must be approved before hardware |
| IF-E02 | Load-management link / master-slave coordination | Required for multi-output/site configurations as specified | Charger-local/site interface | Loss or invalid allocation invokes approved local fallback; safety remains independent |
| IF-E03 | Printer/service accessory | Not part of charger mandatory base; future optional only if product scope approved | Service/UI domain | Accessory fault cannot affect charging safety |

## 4. Module dependency rules

1. **Base charger must remain defined without optional modules.** No RFID, LTE, Ethernet, HMI or payment module is required for the local safety boundary to operate.
2. **No optional module may directly energise an output.** Authorization and user inputs are requests to a local controller/state machine, not actuator power paths.
3. **Safety inputs are not multiplexed through UI/commercial modules.** CP/PP and protective sensing must remain in their approved local interfaces.
4. **Backend/cloud is supervisory only.** No cloud or CPMS command can override local protective trips, state validity or interlocks.
5. **Communication failure must be differentiated.** Metering/protective signal loss, load-management link loss, CPMS loss and UI loss are distinct diagnostic classes with distinct approved responses.
6. **Optional-module power domain is not yet selected.** The supply and protection allocation must be reviewed from exact load data and failure modes; no shared PSU or branch assumption is approved.
7. **Shared resources require common-cause review.** Any controller, supply, communications bus, meter, service port or UI shared across multiple output cells must document its failure impact and containment.
8. **Expansion interface is not a user-accessible generic plug.** It requires keying, module identification, permitted list, rated connectors, isolation/protection and configuration checks before a physical design is released.
9. **Software compatibility contract.** Modules must expose identity, firmware/version, supported capability, health and diagnostics; unknown/incompatible modules remain unavailable rather than being silently enabled.
10. **Configuration identity.** Each manufactured charger records its output count, module set, firmware/configuration identity and service changes in traceable records.

## 5. Fault containment review matrix

| Fault | Initial domain | Required containment / response concept | Verification evidence still needed |
|---|---|---|---|
| RFID reader short/open or frozen | Authorization module | Authorization unavailable; never bypass safety or directly control contactor | Module failure tests; electrical fault isolation |
| HMI/display failure | UI | Display unavailable; controller and safety state remain local | UI disconnect/fault injection test |
| LTE/Ethernet outage | Communications | Offline mode; local state and safety unaffected | Communications-loss test and offline policy |
| Meter link failure | Metering | Diagnostic; approved charge-inhibit/derate policy based on requirements | Meter failure state requirements and tests |
| Load-management link loss | Coordination | Local fallback allocation, never exceed validated local limit; exact fallback TBD | Loss-of-link tests across product variants |
| Auxiliary branch overload/short | Auxiliary domain | Selective protection and domain isolation required; topology not selected | Protection coordination and fault-current evidence |
| Shared controller reset/failure | Controller | Outputs enter approved safe state; shared-domain impact documented | Reset/failure tests, watchdog and recovery evidence |
| Safety sensor invalid | Safety boundary | Safe response defined by approved safety analysis | Sensor diagnostic coverage and fault tests |
| Contactor feedback mismatch | Output Cell | Inhibit/stop; latch/diagnose as specified | State transition and welded-contact simulation/test |
| Optional expansion module unknown | Expansion | Do not activate; safe commissioning failure | Identification/configuration tests |

## 6. Reuse strategy across product family

- **Wallbox 1 / Single pedestal:** one output cell; charger-shared UI/communications may be absent or minimal; optional modules attach only to defined interfaces.
- **Wallbox 2 / Dual:** two independently bounded output cells. Shared authorization/UI/networking may be considered only after common-cause and availability review. Safety and actuator control remain per-cell requirements.
- **Quad:** four repeatable output-cell interfaces; cross-layout is a mechanical choice and does not change interface safety contract. Optional modules are shared only where the fault-domain analysis approves.
- **MultiStation / park:** park/site supervisor is a coordination and commercial layer. Each charger retains local safety and validated fallback; site connectivity and cloud are not safety dependencies.

## 7. Configuration and service traceability

Minimum intended record per unit:
- Product variant and output count.
- Output-cell identifiers and connector/port identity.
- Installed optional-module list and exact model/revision.
- Firmware versions and configuration checksum/version.
- Authorization/offline policy profile.
- Load-management topology and role, where applicable.
- Commissioning/verification evidence IDs.
- Service/change history and module replacement record.

The record format and persistence mechanism are not selected here.

## 8. Open design questions and evidence gates

| Gate | Question | Closure evidence |
|---|---|---|
| M143-G01 | Which interfaces are mandatory in the base charger versus optional? | Approved requirements/configuration matrix |
| M143-G02 | Which shared modules may serve 2/4 cells without unacceptable common-cause failure? | Availability, safety and fault analysis |
| M143-G03 | Exact electrical interfaces, connector types, pinouts, ratings and isolation? | Controlled manufacturer datasheets/manuals and reviewed interface drawings |
| M143-G04 | What are safe/offline authorization policies by private/public use case? | Product requirements and policy decision |
| M143-G05 | Load-management loss behavior per Single/Dual/Quad/MultiStation? | Approved local fallback requirements and verification plan |
| M143-G06 | Auxiliary supply domains and selective protection? | Complete load budget, exact component data, fault coordination review; AP-01 still open |
| M143-G07 | Module identity/configuration and compatibility mechanism? | Software contract and commissioning test cases |
| M143-G08 | Which peripheral modules are actually selected for V1? | Evidence-backed candidate review and product approval |

## 9. Design disposition

| Item | M1.43 disposition |
|---|---|
| Functional interface inventory | Created |
| Interface classes and priority | Defined as requirements input |
| Optional-module dependency rules | Defined |
| Fault-containment concepts | Documented |
| Product-family reuse model | Documented |
| Pinout / electrical ratings / isolation | NOT DEFINED |
| Controller / peripheral selection | NOT APPROVED |
| Auxiliary supply topology | NOT SELECTED |
| Protection / conductor / connector selection | NOT SELECTED |
| Schematic/BOM release | NOT AUTHORISED |
| Physical test/energisation | NOT PERFORMED / NOT CLAIMED |

## 10. Next milestone

M1.44 should turn the interface inventory into a requirements/configuration matrix: mandatory base features, per-output-cell features, charger-shared optional modules, site-level services, and variant deltas. Then cross-check the matrix against existing product requirements and M1.40 allocation to identify conflicts and missing requirements.

AP-01 remains open independently; this interface contract does not close the controller document or supply-range discrepancy.
