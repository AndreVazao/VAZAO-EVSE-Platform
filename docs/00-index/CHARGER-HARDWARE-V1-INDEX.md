# VAZÃO EVSE — Charger Hardware V1

**Status:** DRAFT / ENGINEERING BASELINE  
**Active work branch:** `work/charger-hardware-m1-53-54-auxiliary-budget-model`
**Branch:** `feat/charger-hardware-v1`  
**Scope:** Modular AC EVSE charger family Single / Dual / Quad. The historical single-output 22 kW / 400 V three-phase reference is retained as an OPEN conflict against the owner-specified Single 7.4 kW single-phase envelope recorded in M1.51/M1.52.

## Repository branch/mainline reconciliation — 2026-12-14

- Initial mainline baseline for this reconciliation was `08e83e78c4485f3e34f46674f1d0665fda1d00e6`. During the work, main advanced to `34d9725d1b83115ac3420ff58e3ba742644997d0`; the M1.51/M1.52 review branch and its stacked M1.53/M1.54 continuation are seven commits behind current mainline; integration checks remain required.
- M1.39–M1.53 work branches are present on GitHub, including the M1.51 and M1.52 branches. Their documents are not yet integrated into main. Therefore they must not be described as absent from the repository; the accurate distinction is **branch-present / mainline-not-integrated**.
- The charger reconciliation branch preserves the existing M1.39–M1.53 work history. The stacked M1.53/M1.54 work branch extends the M1.51/M1.52 product-envelope reconciliation; it does not renumber milestones or claim they are already integrated into main.
- Charger naming is **Single / Dual / Quad**. “Simple” is not a charger-family name.
- Product envelopes in M1.51/M1.52 are owner-specified only. No electrical implementation, testing or real-operation verification is claimed.

## Purpose

This document set defines the first hardware baseline of the VAZÃO EVSE charger family. The charger is a core product of the **VAZÃO EVSE Platform**, not a separate project.

## Product family

- Wallbox — 1 output
- Wallbox — 2 outputs
- Pedestal — 1 output
- Pedestal — 2 outputs
- Pedestal — 4 outputs, preferred cross layout
- MultiStation — multiple chargers under a local Master Controller
- Private/offline variant — no CPMS connectivity and no managed maintenance

## Engineering principles

1. Modular electrical architecture.
2. Reuse of the same controller, measurement and communication modules wherever practical.
3. Local safety functions must not depend on cloud connectivity.
4. Charging shall stop safely on critical faults.
5. Online operation and offline operation are first-class modes.
6. The CPMS manages commercial and fleet functions; the EVSE remains safe and operational locally.
7. The VAZÃO EVSE TestStation shall eventually be able to validate the same hardware interfaces and safety states.

## Documents

- `docs/01-requirements/CHARGER-HARDWARE-V1-REQUIREMENTS.md`
- `docs/02-architecture/CHARGER-HARDWARE-V1-ELECTRICAL-ARCHITECTURE.md`
- `docs/02-architecture/CHARGER-HARDWARE-V1-CONTROL-COMMUNICATIONS.md`
- `docs/03-engineering/CHARGER-HARDWARE-V1-WIRING-SCHEDULE.md`
- `docs/03-engineering/CHARGER-HARDWARE-V1-INTERNAL-ASSEMBLY.md`
- `docs/04-bom/CHARGER-HARDWARE-V1-BOM.md`
- `docs/05-decisions/ADR-001-AC-22KW-FIRST-PROTOTYPE.md`

## Recovered milestones

- [M1.1 — Component Selection Gate](../03-engineering/CHARGER-HARDWARE-V1-COMPONENT-SELECTION-GATE.md)
- [M1.2 — Evidence-backed Component Candidates](../03-engineering/CHARGER-HARDWARE-V1-COMPONENT-CANDIDATES-M1-2.md)
- [M1.3 — Controller Interface Review](../03-engineering/CHARGER-HARDWARE-V1-CONTROLLER-INTERFACE-REVIEW-M1-3.md) — recovered and merged; controller selection remains OPEN.
- [M1.4A — Phoenix CHARX 2902802 Interface Review](../03-engineering/CHARGER-HARDWARE-V1-PHOENIX-CHARX-2902802-INTERFACE-REVIEW-M1-4A.md) — merged; manufacturer-document review remains partial and not approved for wiring.
- [M1.23 — AC Feeder Topology and Conductor Sizing Design Basis](../03-engineering/CHARGER-HARDWARE-V1-M1-23-AC-FEEDER-TOPOLOGY-AND-CONDUCTOR-SIZING.md) — merged; independent and common dual/quad feeder alternatives defined, cable sections remain installation-calculation dependent.
- [M1.24 — Local Load Management Interface and Fail-Safe Contract](../03-engineering/CHARGER-HARDWARE-V1-M1-24-LOCAL-LOAD-MANAGEMENT-INTERFACE.md) — merged; local measurement, allocation, acknowledgement and fail-safe requirements defined.
- [M1.25 — Local Load Manager Candidate Evidence Matrix](../03-engineering/CHARGER-HARDWARE-V1-M1-25-LOCAL-LOAD-MANAGER-CANDIDATES.md) — merged; five manufacturer-described options compared, no candidate selected.
- [M1.26 — Supplier Technical Evidence Request](../03-engineering/CHARGER-HARDWARE-V1-M1-26-SUPPLIER-TECHNICAL-EVIDENCE-REQUEST.md) — merged internal RFI template; not sent to suppliers.
- [M1.27 — Local Load Management Verification and TestStation Acceptance Plan](../03-engineering/CHARGER-HARDWARE-V1-M1-27-LOAD-MANAGEMENT-TEST-PLAN.md) — merged test-plan gate; no tests claimed executed.
- [M1.28 — Repeatable Output Channel Architecture and Operating State Model](../03-engineering/CHARGER-HARDWARE-V1-M1-28-REPEATABLE-OUTPUT-CHANNEL-ARCHITECTURE.md) — merged functional architecture baseline; no hardware selected or schematic released.
- [M1.29 — Single-Output Prototype Requirements-to-Interface Traceability Matrix](../03-engineering/CHARGER-HARDWARE-V1-M1-29-SINGLE-OUTPUT-INTERFACE-TRACEABILITY.md) — merged traceability baseline; no components selected or schematic released.
- [M1.30 — EVSE Controller Evidence Review](../03-engineering/CHARGER-HARDWARE-V1-M1-30-EVSE-CONTROLLER-EVIDENCE-REVIEW.md) — merged catalog review; controller remains unselected, controlled PDFs not archived.
- [M1.31 — Protection Architecture Evidence Matrix](../03-engineering/CHARGER-HARDWARE-V1-M1-31-PROTECTION-ARCHITECTURE-EVIDENCE-MATRIX.md) — merged protection boundaries and evidence gates; no device selection or schematic release.
- [M1.32 — Contactor and Feedback Architecture](../03-engineering/CHARGER-HARDWARE-V1-M1-32-CONTACTOR-FEEDBACK-ARCHITECTURE.md) — merged switching requirements and feedback semantics; no actuator selected or tests run.
- [M1.33 — Auxiliary Power Budget Evidence Matrix](../03-engineering/CHARGER-HARDWARE-V1-M1-33-AUXILIARY-POWER-BUDGET-EVIDENCE-MATRIX.md) — auxiliary load inventory and calculation/evidence gates; no PSU, rail or distribution selected.
- [M1.34 — Controlled Document Evidence Intake](../03-engineering/CHARGER-HARDWARE-V1-M1-34-CONTROLLED-DOCUMENT-EVIDENCE-INTAKE.md) — evidence classes, custody workflow, SEC-1000 source register and claims checklist; controlled manual custody still OPEN.
- [M1.35 — Controller Catalog Claims Review](../03-engineering/CHARGER-HARDWARE-V1-M1-35-CONTROLLER-CATALOG-CLAIMS-REVIEW.md) — bounded interpretation of catalog values, non-assumptions and closure gates; controlled evidence OPEN.
- [M1.36 — Controller Evidence Request Matrix](../03-engineering/CHARGER-HARDWARE-V1-M1-36-CONTROLLER-EVIDENCE-REQUEST-MATRIX.md) — manufacturer document requests, clarification questions and draft outreach; no contact made.
- [M1.37 — Manual Retrieval and Verification Log](../03-engineering/CHARGER-HARDWARE-V1-M1-37-MANUAL-RETRIEVAL-VERIFICATION-LOG.md) — official source locations and controlled intake checklist; original manual binary, custody and SHA-256 remain OPEN.
- [M1.38 — Official Manual Source Verification](../03-engineering/CHARGER-HARDWARE-V1-M1-38-OFFICIAL-MANUAL-SOURCE-VERIFICATION.md) — exact SEC-1000 manual filename and manufacturer-published checksum identified; local binary verification and Rev 06/Version 09 discrepancy remain OPEN.
- [M1.39 — Modular Auxiliary Distribution Architecture Review](../03-engineering/CHARGER-HARDWARE-V1-M1-39-MODULAR-AUXILIARY-DISTRIBUTION-ARCHITECTURE-REVIEW.md) — central, per-cell and hybrid auxiliary-domain alternatives documented; no PSU, rail or topology selected.
- [M1.40 — Output Cell Load Allocation and Fault-Containment Matrix](../03-engineering/CHARGER-HARDWARE-V1-M1-40-OUTPUT-CELL-LOAD-ALLOCATION-AND-FAULT-CONTAINMENT-MATRIX.md) — AUX-01–AUX-16 mapped across Single/Dual/Quad/MultiStation; physical allocation remains OPEN and controller supply-range discrepancy is an explicit AP-01 hold point.
- [M1.49 — SEC-1000 Manual Source Reconciliation](../03-engineering/CHARGER-HARDWARE-V1-M1-49-SEC1000-MANUAL-SOURCE-RECONCILIATION.md) — rechecks the live official regional listing and records the newly exposed c09 filename/digest versus the earlier Version 09 record; binary custody, local SHA-256 and revision applicability remain OPEN.
- [M1.50 — SEC-1000 Binary Custody Attempt and Catalog Claims Register](../03-engineering/CHARGER-HARDWARE-V1-M1-50-SEC1000-BINARY-CUSTODY-AND-CATALOG-CLAIMS.md) — rechecks the official product page, records the inaccessible dynamic PDF resource links and bounds 11 catalog claims; no binaries acquired, no local checksums verified and controller approval remains OPEN.

- [M1.53 — Prioritized Evidence and Decision Register](../03-engineering/CHARGER-HARDWARE-V1-M1-53-PRIORITIZED-EVIDENCE-AND-DECISION-REGISTER.md) — SEC-1000 document custody, AP-01 auxiliary budget, per-output protection/switching, metering and shared-domain priorities; decisions remain OPEN, tests NOT RUN, supplier requests not sent.
- [M1.54 — Auxiliary Power Domains and Load Calculation Workbook](../03-engineering/CHARGER-HARDWARE-V1-M1-54-AUXILIARY-POWER-DOMAINS-AND-LOAD-CALCULATION-WORKBOOK.md) — structured AUX-01…AUX-16 load-instance model, logical CELL/CHARGER/SITE/OPTIONAL/SERVICE domains, steady/peak/inrush calculations and Single/Dual/Quad scenarios; all numerical inputs OPEN, no totals calculated, no PSU/rail/topology selected.
- [M1.51 — Repeatable Output Cell Functional Architecture Contract](../03-engineering/CHARGER-HARDWARE-V1-M1-51-REPEATABLE-OUTPUT-CELL-FUNCTIONAL-ARCHITECTURE-CONTRACT.md) — defines logical cell ownership, state and interface boundaries, shared-service rules, fault-containment obligations and verification seeds across Wallbox/Single/Dual/Quad/MultiStation; review-only, no electrical implementation or hardware selected.
- [M1.52 — Variant-by-Variant Output Cell Acceptance Matrix](../03-engineering/CHARGER-HARDWARE-V1-M1-52-VARIANT-BY-VARIANT-OUTPUT-CELL-ACCEPTANCE-MATRIX.md) — review-only acceptance criteria and evidence matrix for Private/Managed Wallbox, Wallbox 2, Pedestal Single/Dual/Quad and MultiStation; all gates OPEN, scenarios NOT RUN, no module or hardware approval.
- [M1.53 — Prioritized Evidence and Decision Register](../03-engineering/CHARGER-HARDWARE-V1-M1-53-PRIORITIZED-EVIDENCE-AND-DECISION-REGISTER.md) — SEC-1000 document custody, AP-01 auxiliary budget, per-output protection/switching, metering and shared-domain priorities; decisions remain OPEN, tests NOT RUN, supplier requests not sent.
- [M1.54 — Auxiliary Power Domains and Load Calculation Workbook](../03-engineering/CHARGER-HARDWARE-V1-M1-54-AUXILIARY-POWER-DOMAINS-AND-LOAD-CALCULATION-WORKBOOK.md) — structured AUX-01…AUX-16 load-instance model, logical CELL/CHARGER/SITE/OPTIONAL/SERVICE domains, steady/peak/inrush calculations and Single/Dual/Quad scenarios; all numerical inputs OPEN, no totals calculated, no PSU/rail/topology selected.
- [M1.48 — Prioritized Module Evidence-Closure Plan](../03-engineering/CHARGER-HARDWARE-V1-M1-48-PRIORITIZED-MODULE-EVIDENCE-CLOSURE-PLAN.md) — prioritizes controlled evidence closure for the named SEC-1000 and EM-CP-PP-ETH candidates; binary custody, revision/applicability and compatibility approval remain OPEN.
- [M1.47 — Variant and Module Compatibility Catalogue Contract](../03-engineering/CHARGER-HARDWARE-V1-M1-47-VARIANT-AND-MODULE-COMPATIBILITY-CATALOGUE-CONTRACT.md) — proposed catalogue schema, evidence classes, conservative compatibility outcomes, variant/output-cell scope, rule lifecycle and verification scenarios; no module compatibility approvals created.
- [M1.46 — Configuration Identity and Module Inventory Contract](../03-engineering/CHARGER-HARDWARE-V1-M1-46-CONFIGURATION-IDENTITY-AND-MODULE-INVENTORY-CONTRACT.md) — proposed logical identities for charger/output/module instances, configuration snapshots, firmware and module inventory, lifecycle/audit history, compatibility outcomes and verification scenarios; approval and implementation remain OPEN.
- [M1.45 — Requirements Traceability and Configuration Gaps](../03-engineering/CHARGER-HARDWARE-V1-M1-45-REQUIREMENTS-TRACEABILITY-AND-CONFIGURATION-GAPS.md) — maps FR-01…FR-06 and existing NFRs to M1.44 variants; proposes review-only requirement aliases, priority gaps and verification seeds; no requirements baseline or electrical design changed.
- [M1.44 — Variant Feature Allocation and Configuration Matrix](../03-engineering/CHARGER-HARDWARE-V1-M1-44-VARIANT-FEATURE-ALLOCATION.md) — proposed base/cell/shared/optional/site allocation for Wallbox, Single, Dual, Quad and MultiStation; approval remains open.
- [M1.43 — Peripheral Interface Modularity and Fault-Domain Contract](../03-engineering/CHARGER-HARDWARE-V1-M1-43-PERIPHERAL-INTERFACE-MODULARITY.md) — functional interface classes, module dependency rules, fault containment and reuse across charger variants; no electrical ratings or component selection.
- [M1.42 — SEC-1000 Connecting Instructions Review](../03-engineering/CHARGER-HARDWARE-V1-M1-42-SEC1000-CONNECTING-INSTRUCTIONS-REVIEW.md) — dedicated SEC-1000 installation-document source identified; binary custody and AP-01 remain OPEN.
- [M1.41 — Controller Document Evidence Closure](../03-engineering/CHARGER-HARDWARE-V1-M1-41-CONTROLLER-DOCUMENT-EVIDENCE-CLOSURE.md) — official catalog/download listing rechecked; manual binary, local SHA-256, internal revision/applicability and supply discrepancy remain OPEN; no rail selected.

## Safety status

This is an engineering/documentation baseline, **not a construction certificate or installation drawing**. Any mains-connected prototype must be reviewed and tested by a suitably qualified electrical engineer, and the production design must be validated against the applicable EU/Portuguese requirements and EVSE standards before deployment.

## Engineering drawings

- [Functional electrical architecture](../../hardware/charger/V1/CAD/diagrams/VAZAO-EVSE-V1-ELECTRICAL-ARCHITECTURE.svg)
- [Internal panel layout](../../hardware/charger/V1/CAD/diagrams/VAZAO-EVSE-V1-INTERNAL-PANEL-LAYOUT.svg)

## Current engineering baseline

The V1 baseline separates the local safety boundary from CPMS communications, defines the functional power/control architecture, establishes the internal panel zoning, and records the preliminary BOM. The drawings are conceptual engineering artefacts and are not authorisation for mains energisation.
