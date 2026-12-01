# VAZÃO EVSE Charger Hardware V1 — Variant Feature Allocation and Configuration Matrix (M1.44)

**Status:** REQUIREMENTS RECONCILIATION / PROPOSED ALLOCATION / APPROVAL OPEN  
**Date:** 2026-12-01  
**Scope:** Base, output-cell, charger-shared, site-level and optional feature allocation across the V1 charger family  
**Parent:** Requirements baseline; M1.40 Output Cell Load Allocation; M1.43 Peripheral Interface Modularity  
**Safety note:** This is a functional configuration matrix, not an electrical design or product release. No components, ratings, wiring, topology, or safety approvals are selected.

## 1. Purpose

M1.44 reconciles the existing requirements with the interface/fault-domain model. It distinguishes functions required for a charging output from modules that can be shared or omitted. Proposed allocations are inputs for product approval, not changes to approved requirements.

## 2. Allocation classes

- **BASE:** required for the minimum safe and functional charger; must exist in the product configuration, implementation method TBD.
- **CELL:** repeated for each independently controlled charging output, unless an exact supported architecture and fault analysis justify shared implementation.
- **SHARED:** one charger-level function may serve multiple output cells, subject to availability/common-cause review.
- **OPTIONAL:** product/configuration-dependent; omission must not compromise mandatory local safety.
- **SITE:** park-level/installation coordination service; charger local safety remains independent.
- **OPEN:** requirements or evidence insufficient to assign a final configuration.

## 3. Feature allocation matrix

| Function / feature | Private Wallbox 1 | Managed Wallbox 1 | Wallbox 2 | Pedestal Single | Pedestal Dual | Pedestal Quad | MultiStation | Allocation / decision |
|---|---|---|---|---|---|---|---|
| Local EVSE control/state machine | BASE/CELL | BASE/CELL | CELL ×2 | CELL | CELL ×2 | CELL ×4 | Per output safety/control boundary required; implementation architecture TBD |
| CP/PP interface | CELL | CELL | CELL ×2 | CELL | CELL ×2 | CELL ×N | Mandatory vehicle interface per output |
| Contactor command/feedback | CELL | CELL | CELL ×2 | CELL | CELL ×2 | CELL ×N | Independent output command and feedback requirements |
| Protective sensing/interface | CELL/OPEN | CELL/OPEN | CELL ×2 | CELL/OPEN | CELL ×2 | CELL ×4 | CELL ×N | Exact protection architecture/rating unresolved |
| Current/energy metering | OPEN per requirements | CELL/SHARED OPEN | CELL ×2 or approved shared | OPEN | CELL ×2 or approved shared | CELL ×4 or approved shared | CELL ×N | Need metering requirements, topology and regulatory basis |
| Local event/diagnostic record | BASE | BASE | BASE | BASE | BASE | BASE | BASE | Local record independent of remote connectivity |
| Local status indication | BASE/OPEN | BASE/OPEN | SHARED or CELL | BASE/OPEN | SHARED or CELL | SHARED or CELL | Shared or site UI | Required indication levels and physical interface TBD |
| Ethernet | OPTIONAL | OPTIONAL/SHARED | SHARED | OPTIONAL | SHARED | SHARED | SHARED/site | Modular comms; physical bay/interface TBD |
| Wi-Fi | OPTIONAL | OPTIONAL | SHARED | OPTIONAL | SHARED | SHARED | Site/charger | Requirement lists capability; final product inclusion OPEN |
| LTE/4G | OPTIONAL | OPTIONAL | SHARED | OPTIONAL | SHARED | SHARED | SHARED/site | Cellular module, antenna and subscription are optional |
| CPMS/backend client | OPTIONAL | OPTIONAL | OPTIONAL/SHARED | OPTIONAL | OPTIONAL/SHARED | Managed policy | Site/charger | Backend function cannot override local safety |
| RFID/NFC reader | OPTIONAL | Managed optional | SHARED or CELL | OPTIONAL | SHARED or CELL | SHARED or CELL | Shared/site policy | Authorization module; reader count/layout not selected |
| Offline authorization | Configurable policy | Managed policy | Shared policy with per-session state | Configurable | Configurable | Managed policy | Site policy | Offline policy/security design OPEN; no monetary value stored on unprotected card |
| HMI/display/touch | OPTIONAL | OPTIONAL | SHARED | OPTIONAL | SHARED | SHARED | Site/charger UI | User interface; failure cannot control output safety |
| Payment interface | FUTURE/OPTIONAL | FUTURE/OPTIONAL | FUTURE/OPTIONAL | FUTURE | FUTURE | FUTURE | Site commercial layer | Not V1 mandatory; security/payment compliance scope not defined |
| Local load management | N/A or provisioned limit | Provisioned limit | Required coordination if shared capacity | Provisioned limit | Required allocation | Required allocation | Site supervisor + local fallback | Limits enforced locally; algorithm and fallback verification OPEN |
| Site load/energy manager | N/A | Optional | Optional/site | Optional | Optional/site | Site optional | SITE | Site function must not replace local safe limits |
| Local service interface | BASE service capability | BASE | BASE | BASE | BASE | BASE | BASE | Access-control and diagnostic contract TBD |
| Expansion bay/module | OPEN | OPTIONAL | OPTIONAL | OPTIONAL | OPTIONAL | OPTIONAL | OPTIONAL/site | No generic unapproved plug; interface ratings and allowed modules OPEN |
| Temperature sensing | OPEN by enclosure/requirements | OPEN | OPEN per cell/shared | OPEN | OPEN | OPEN | OPEN | Coverage and sensors not selected |
| Auxiliary power distribution | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN | AP-01 and complete load budget unresolved; topology not selected |
| Configuration identity/traceability | BASE | BASE | BASE | BASE | BASE | BASE | BASE | Variant, output count, module list, firmware and config version record |

## 4. Variant deltas (proposed baseline)

### Private Wallbox — one output
- One independent output-cell safety/control boundary.
- Local charging function does not require RFID, LTE, CPMS or payment.
- Offline/private authorization policy is a product requirement decision.
- Minimum required user status and service access are still to be specified.
- Optional network module should not change power/safety architecture.

### Managed Wallbox — one or two outputs
- Supports optional network stack and managed authorization.
- If two outputs, each output retains independent state/safety boundary; shared HMI/network/authorization is only an allocation candidate.
- Offline mode must be specified and testable.

### Pedestal Single
- Reuses single output-cell contract.
- Optional commercial modules can be omitted from private/offline deployments.
- Field service and enclosure/environment requirements need variant-specific review.

### Pedestal Dual
- Two independent output cells.
- Shared modules (controller service, network, HMI, RFID) are candidates only after fault-domain/availability review.
- Shared capacity and allocation policy must be locally enforced.

### Pedestal Quad
- Four repeated output-cell interfaces.
- Mechanical cross/lateral arrangement does not change safety boundary.
- Shared modules must be justified by fault containment, accessibility, serviceability and availability.
- Each cell's state and faults remain individually diagnosable.

### MultiStation / park
- Site supervisor provides allocation/coordination and optional commercial services.
- Each charger keeps local safety and validated fallback when site links fail.
- Site communication and cloud are not safety dependencies.

## 5. Requirement reconciliation findings

1. Existing requirements already describe a single Type 2 output baseline scaling to 2/4 outputs, optional communications, managed RFID/NFC, local load management, offline operation, and modular communications.
2. The requirements do not yet define the minimum base status-indication/service interface in measurable terms.
3. Metering allocation is unresolved: the matrix must distinguish mandatory metering per requirements/regulatory use from physical meter sharing; shared measurement is not assumed.
4. RFID reader quantity (per output versus shared per charger), user interaction and authorization fallback are not approved.
5. Payment is not a V1 baseline feature in this matrix; it remains a future optional commercial module requiring separate security/compliance scope.
6. Two/four-output shared modules need common-cause, serviceability and degraded-operation acceptance criteria.
7. Exact communications hardware, connector, isolation, electrical ratings and module compatibility remain evidence/selection gates.
8. Auxiliary power domain remains OPEN because AP-01/controller evidence and complete load budgets are not closed.

## 6. Proposed configuration identity record

Every unit configuration should record:
- Product family and variant.
- Output count and cell IDs.
- Installed communication modules (model/revision).
- Installed authorization/UI modules (model/revision).
- Meter/protection interface identities where applicable.
- Load-management role (standalone, local master, site-managed) and policy version.
- Firmware versions and configuration version/checksum.
- Commissioning evidence IDs and service/module replacement history.

Storage format and implementation are not selected.

## 7. Approval and verification gates

| Gate | Action | Closure evidence |
|---|---|---|
| M144-G01 | Approve base mandatory features and per-output functions | Signed/reviewed requirements/config matrix |
| M144-G02 | Decide private/offline authorization policy | Product/security decision and tests |
| M144-G03 | Decide meter architecture per output vs validated shared | Metering requirements and evidence |
| M144-G04 | Decide RFID/HMI placement/count for Single/Dual/Quad | User-flow, fault-domain and service review |
| M144-G05 | Define offline and communication-loss acceptance | Requirements + test plan/results |
| M144-G06 | Approve shared-module common-cause/degraded-mode policy | Availability/fault analysis |
| M144-G07 | Close auxiliary supply and distribution budget | AP-01 closure, exact load evidence, engineering review |
| M144-G08 | Freeze V1 optional-module list | Product decision and evidence-backed candidates |

## 8. Design disposition

| Item | M1.44 |
|---|---|
| Requirements reconciliation | Completed at document level |
| Feature allocation proposal | Created |
| Variant deltas | Documented |
| Product approval | OPEN |
| Controller/peripheral selection | NOT APPROVED |
| Metering/protection physical architecture | OPEN |
| Auxiliary PSU/distribution | NOT SELECTED |
| Electrical ratings/connectors/pinouts | NOT DEFINED |
| Schematic/BOM release | NOT AUTHORISED |
| Physical test/energisation | NOT PERFORMED / NOT CLAIMED |

## 9. Next milestone

M1.45 should review the proposed configuration matrix and convert accepted decisions into a product configuration baseline and requirements traceability update. Any disputed or under-evidenced item must remain OPEN rather than be silently treated as V1 scope.

AP-01 remains an independent evidence gate and is not closed by M1.44.
