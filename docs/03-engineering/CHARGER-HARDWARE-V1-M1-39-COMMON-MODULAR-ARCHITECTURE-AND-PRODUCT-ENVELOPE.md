# VAZÃO EVSE AC Chargers — Common Modular Architecture and Product Envelope (M1.39)

**Status:** SPECIFIED ONLY — DOCUMENTARY RECONCILIATION / DRAFT FOR REVIEW  
**Date:** 2026-12-14  
**Scope:** AC chargers only; product family Single / Dual / Quad  
**Source baseline:** repository main at `08e83e78c4485f3e34f46674f1d0665fda1d00e6`  
**Reconciles:** historical M1.1–M1.38 repository material with the charger architecture and variant decisions supplied in this conversation.

> **Evidence classification:** Every product-level configuration below is a specification recorded for this project only. It is not implemented, electrically dimensioned, tested, independently verified, approved for construction, or validated in real operation.

## 1. Purpose and reconciliation rule

This document brings the charger-family architecture and the product envelopes into the repository without pretending that the later M1.51/M1.52 drafts previously existed in GitHub.

The product naming is **Single / Dual / Quad**. The former generic label “Simple” is not a product name and must not be used. The station taxonomy is outside this document's scope.

The common product concept is a modular AC EVSE built around:
- a common base board / base control assembly;
- modular power assemblies;
- repeatable output-cell functions, instantiated according to the number of vehicle outlets;
- shared services only where their electrical and fault-containment behavior is demonstrated.

This is a functional/product architecture statement. It does not define a PCB partition, bus, connector, rail, switching topology, power-stage circuit, controller, or component implementation.

## 2. Product-family specification supplied by the project owner

| Product | Project-specified output envelope | Phase / voltage explicitly stated here | Output-cell count | Evidence status |
|---|---|---|---:|---|
| Single | 7.4 kW nominal | Single-phase | 1 | SPECIFIED ONLY |
| Dual | 2 × 22 kW nominal | Not independently frozen in this statement; repository reference envelope for the 22 kW class is 400 V AC three-phase | 2 | SPECIFIED ONLY; phase/voltage confirmation OPEN |
| Quad | 4 × 22 kW nominal | Three-phase, 400 V AC | 4 | SPECIFIED ONLY |

The values above are captured as owner-supplied product requirements. No current, conductor section, protective-device rating, supply topology, diversity factor, simultaneity guarantee, or installation capacity is inferred from them.

### 2.1 Conflict with the earlier repository baseline

The recovered repository documents describe a **single-output 22 kW / 400 V AC / 32 A three-phase reference** (including M1.1, M1.2 and M1.23, and the index summary). The newly supplied Single specification is 7.4 kW single-phase.

This is a real product-baseline conflict, not a harmless wording change. The new Single specification is recorded as the current owner-supplied target for review, but the older 22 kW single-output reference remains in the historical record until the owner explicitly decides whether it is:
- superseded for the Single product;
- retained as a separate higher-power SKU; or
- retained only as a historical engineering reference.

No existing document is silently rewritten by this reconciliation.

For Dual, the repository M1.23 reference states up to 32 A per output for the 22 kW class on a 400 V three-phase system. The current owner-supplied statement fixes 2 × 22 kW but does not independently restate the Dual phase/voltage arrangement. Therefore 400 V three-phase is retained as a repository reference, not elevated to a newly confirmed Dual specification.

## 3. Common modular architecture

### 3.1 Common base board / control assembly

The product family is specified to use a common base-board concept. Its exact responsibilities, partition, safety independence, interfaces, power budget, layout and implementation are OPEN.

The base board must not be assumed to contain all safety functions merely because it is common. The final architecture must preserve each output's local EVSE safety and power-permission boundary. Shared control, communications, user interface, authentication, energy management or cloud connectivity must not bypass that boundary.

### 3.2 Modular power assemblies

Power assemblies are modular elements of the common product concept. Their count, electrical topology, conversion function (if any), rating, cooling, isolation, protection, interconnection, replaceability and fault containment are NOT DEFINED by this document.

The term “power module” is not evidence that the charger uses an AC/DC converter or any particular power-electronic topology. AC Mode 3 charging power-path implementation remains subject to the applicable EVSE architecture and engineering review.

### 3.3 Repeatable Output Cell

The repository's M1.28 architecture defines a repeatable Output Cell and M1.29 extends its interface traceability. This reconciliation retains that functional concept:
- Single: one Output Cell;
- Dual: two Output Cells;
- Quad: four Output Cells.

Each cell retains its own vehicle interface/session identity, CP/PP handling, local state and permissive decision, switching command/feedback boundary, protection-state inputs, measurement/session attribution and diagnostic identity, as applicable to the final design.

The exact split between per-cell and shared electronics remains OPEN. Shared hardware is acceptable only after common-cause and fault-containment evidence shows that one output fault cannot silently authorize another output or defeat its required local protective response.

## 4. Shared and per-output responsibilities

| Domain | Functional allocation | Current status |
|---|---|---|
| Vehicle outlet, session and output state | Per Output Cell | Functional architecture in M1.28/M1.29; implementation OPEN |
| CP/PP interface and local permissive | Per Output Cell boundary | Requirement only; exact controller/interface OPEN |
| Power switching and feedback | Per Output Cell boundary | M1.32 requirements only; no actuator selected |
| Protection inputs and response | Per Output Cell, with shared upstream protection only where justified | M1.31 evidence matrix; all device choices OPEN |
| Energy measurement/session attribution | Per output is the traceability baseline unless a reviewed alternative proves attribution | Exact meter and legal-metrology scope OPEN |
| Base board / common control | Shared concept | Exact partition, MPN and safety allocation OPEN |
| Power modules | Modular concept | Count/topology/rating/interface OPEN |
| Communications, RFID, HMI and payment | Optional/shared/per-cell according to approved variant configuration | No module combination approved |
| Local load management | Coordinates available current; does not replace local cell safety or protective devices | M1.24 contract only; controller/protocol/fallback OPEN |
| CPMS/cloud | Commercial and fleet functions only; never sole safety authority | Requirement retained |

## 5. Dual / Quad feeder alternatives retained

M1.23 already records two installation architectures:
1. independent incoming feeder per output; or
2. one common incoming feeder feeding a local distribution assembly with separately protected output branches.

Neither is selected as universal. The product/installation configuration must state which arrangement applies. Common-feeder design must account for aggregate demand and common-cause failure; load management may reduce the design demand only after local enforcement and failure behavior are validated. Software or CPMS limits are not substitutes for protective coordination.

M1.23's 32 A per-output and 64 A / 128 A aggregate arithmetic are historical 22 kW-class design envelopes, not final protective ratings or cable-sizing approvals. They must be reconciled against the revised Single / Dual / Quad product envelope before use in a design calculation.

## 6. Explicit non-decisions and safety boundary

This milestone does not select or approve:
- EVSE controller, MCU, base-board PCB or power-module design;
- power conversion topology, bus, connector, terminal or pinout;
- contactor, relay, fuse, breaker, RCD, RDC-DD, RCM or SPD;
- PSU, voltage rail, conductor, cable section or feeder arrangement;
- meter, sensor, RFID, Ethernet/LTE, HMI or payment device;
- enclosure, thermal design, isolation distances or safety classification;
- firmware, protocol, fallback current, load-management algorithm or configuration.

No schematic, PCB, BOM, wiring schedule, fabrication package or production release is created or frozen. No physical test, energisation, conformity assessment or certification is claimed or authorized.

## 7. Evidence and release classification

| Claim class | Meaning in this milestone |
|---|---|
| OWNER-SPECIFIED | Product-level value or architecture supplied by the project owner |
| REPOSITORY-REFERENCE | Existing M1.1–M1.38 statement retained as historical engineering context |
| OPEN-CONFLICT | Two source baselines differ and require an explicit decision |
| NOT-EVIDENCED | No controlled manufacturer or test evidence supports an implementation claim |
| NOT-IMPLEMENTED | No hardware/software implementation is established by this document |
| NOT-TESTED | No bench, integration, installation or real-operation test is claimed |
| NOT-VERIFIED | No independent or operational verification is claimed |

All product-envelope rows in Section 2 are OWNER-SPECIFIED / SPECIFIED ONLY. They are NOT IMPLEMENTED, NOT TESTED and NOT VERIFIED IN REAL OPERATION.

## 8. Required decisions before detailed design

1. Confirm whether Single 7.4 kW replaces or supplements the historical 22 kW single-output reference.
2. Confirm Dual phase/voltage explicitly.
3. Confirm whether all rated outputs may operate simultaneously at their stated nominal envelope, and define the supply/product conditions for that claim.
4. Define the base-board functional partition and its safety boundary.
5. Define power-module function, count, interface and fault containment without assuming a topology.
6. Reconcile per-output and shared protection, switching, measurement and auxiliary loads.
7. Reconcile M1.23 feeder alternatives and M1.24 local load-management requirements with the final product envelopes.
8. Complete manufacturer evidence, independent engineering review and verification plans before any component or implementation freeze.

## 9. Disposition

M1.39 records a common modular product concept and the three owner-supplied product envelopes. It does not close the existing electrical engineering gates. The 22 kW Single reference conflict is OPEN; Dual phase/voltage and simultaneous-demand conditions are OPEN. The SEC-1000 document discrepancy and binary-custody gates remain OPEN as recorded in M1.37/M1.38. No controller is selected, no schematic/BOM is frozen, and no implementation or real-world operation is verified.
