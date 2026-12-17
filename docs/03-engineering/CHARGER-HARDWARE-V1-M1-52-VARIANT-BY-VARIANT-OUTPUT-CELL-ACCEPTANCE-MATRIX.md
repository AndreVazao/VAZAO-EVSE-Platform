# VAZÃO EVSE Charger Hardware V1 — Variant-by-Variant Output Cell Acceptance Matrix (M1.52)

**Status:** ENGINEERING ACCEPTANCE MATRIX PROPOSAL / REVIEW ONLY / APPROVAL OPEN  
**Date:** 2026-12-10  
**Parent:** M1.51 Output Cell Functional Architecture; M1.45 Requirements Traceability; M1.44 Variant Feature Allocation; M1.47 Compatibility Catalogue; M1.46 Configuration Identity; M1.40 Output Cell Load Allocation and Fault Containment  
**Scope:** AC charger family only — Private Wallbox 1, Managed Wallbox 1, Wallbox 2, Pedestal Single, Pedestal Dual, Pedestal Quad and MultiStation  
**Safety note:** This matrix defines evidence required to accept a product configuration. It does not approve any hardware, software, module, electrical topology, protection design, wiring, ratings, installation or energisation.

## 1. Purpose and decision boundary

M1.52 turns the logical Output Cell contract into a variant-by-variant acceptance framework. It answers: what must be present, what may be omitted, where each function is owned, what evidence is required, and what remains blocked when evidence is absent.

The matrix reconciles:
- FR-01…FR-06 and proposed aliases from M1.45;
- BASE / CELL / SHARED / OPTIONAL / SITE / OPEN allocations from M1.44;
- exact identity, evidence classes and conservative outcomes from M1.47;
- charger, output-cell, module and configuration identity from M1.46;
- AUX-01…AUX-16 allocation and fault-containment obligations from M1.40;
- OC-F01…OC-F12, state ownership, shared-service rules and VT-OC-01…15 from M1.51.

This is a proposed acceptance contract. Requirement aliases are traceability references, not approved changes to the controlled requirements baseline. A row marked mandatory expresses the intended functional obligation; implementation and approval remain subject to product and engineering review.

## Owner-specified charger-family envelope — SPECIFIED ONLY (2026-12-14)

This section captures the product-owner specification for the three charger families. It does not approve electrical design or implementation.

| Charger family | Output envelope | Phase / voltage | Output Cells | Acceptance state |
|---|---|---|---:|---|
| Single | 7.4 kW | Single-phase | 1 | SPECIFIED ONLY |
| Dual | 2 × 22 kW | OPEN pending explicit confirmation; M1.23 has a 400 V three-phase 22 kW-class reference | 2 | SPECIFIED ONLY |
| Quad | 4 × 22 kW | Three-phase, 400 V AC | 4 | SPECIFIED ONLY |

Common architecture: common base board / base control assembly plus modular power assemblies, composed with one, two or four logical Output Cells. Power-module count, physical topology, conversion function, electrical interfaces and ratings remain OPEN.

**Historical conflict:** M1.1/M1.2 and M1.23 describe a single-output 22 kW / 400 V three-phase reference. That is not silently reconciled with the owner-specified Single 7.4 kW single-phase envelope. The owner must decide whether the historical 22 kW Single reference is superseded or retained as a separate SKU. M1.23's Dual 400 V three-phase reference is context only until confirmed for Dual.

No current, feeder rating, protective-device value, conductor section, installation capacity or simultaneous-operation guarantee is inferred. All envelopes are SPECIFIED ONLY: not implemented, not tested and not verified in real operation.

## 2. Status and evidence vocabulary

### 2.1 Acceptance disposition

| Disposition | Meaning | Release consequence |
|---|---|---|
| OPEN | Acceptance criterion or product decision is not closed | Blocks the affected configuration gate |
| NOT-EVALUATED | No assessment has been performed | No compatibility or release claim |
| EVIDENCE-INCOMPLETE | Evidence exists but lacks required identity, revision, applicability or verification | Blocks approval |
| CONFLICTED | Sources or requirements disagree materially | Blocks approval until reconciled |
| FAIL | Controlled verification demonstrates a criterion is not met | Reject configuration or raise corrective action |
| PASS-RECORDED | Criterion met with traceable evidence and reviewer disposition | Closes only that criterion within its stated scope |
| NOT-APPLICABLE | Criterion is demonstrably outside the declared configuration | Must include rationale and reviewer approval |

No configuration is accepted by counting PASS rows while ignoring OPEN, NOT-EVALUATED, EVIDENCE-INCOMPLETE or CONFLICTED safety-critical rows. A PASS-RECORDED value requires an evidence reference; it is not a forecast or an inference from documentation presence.

### 2.2 Evidence classes

Use M1.47 classes without weakening them: PRIMARY-CONTROLLED, PRIMARY-UNVERIFIED-COPY, MANUFACTURER-WEB-CLAIM, THIRD-PARTY, INTERNAL-TEST, INTERNAL-REVIEW, CONFLICTED and MISSING.

Manufacturer claims may support identity discovery or a bounded catalog statement. They do not independently prove installed compatibility, fault containment, protection behavior, conformity or VAZÃO acceptance. Proposed test cases below are NOT RUN unless a later controlled record explicitly says otherwise.

## 3. Variant configuration profiles

| Variant ID (proposed) | Product configuration | Output cells | Base authorization assumption | Connectivity assumption | Configuration status |
|---|---|---:|---|---|---|
| V-WB-P1 | Private Wallbox 1 | 1 | Local/private policy; RFID not required | Offline operation valid; WAN not required | Proposed profile / OPEN |
| V-WB-M1 | Managed Wallbox 1 | 1 | Managed policy; online/offline rules must be explicit | Network optional to local safety; managed services may be enabled | Proposed profile / OPEN |
| V-WB-2 | Wallbox 2 | 2 | Per-session authorization attribution | Shared communications possible only after review | Proposed profile / OPEN |
| V-PS-1 | Pedestal Single | 1 | Private or managed policy per SKU | Optional communications | Proposed profile / OPEN |
| V-PD-2 | Pedestal Dual | 2 | Per-session authorization attribution | Shared charger communications candidate | Proposed profile / OPEN |
| V-PQ-4 | Pedestal Quad | 4 | Per-session authorization attribution | Shared charger/site communications candidate | Proposed profile / OPEN |
| V-MS-N | MultiStation / park | N across multiple chargers | Charger and site policy explicitly separated | Site coordination may be present; every charger remains locally authoritative for safety | Proposed profile / OPEN |

The exact commercial SKU catalogue, supported output count for every MultiStation product, physical arrangement, connector count and deployment limits require product approval. The preferred Quad cross arrangement and a possible lateral arrangement do not change the logical cell contract and are not mechanically approved by this matrix.

## 4. Variant-level acceptance summary

| Acceptance domain | Private WB1 | Managed WB1 | WB2 | Pedestal Single | Pedestal Dual | Pedestal Quad | MultiStation |
|---|---|---|---|---|---|---|---|
| Output-cell identity | 1 unique cell | 1 unique cell | 2 unique cells | 1 unique cell | 2 unique cells | 4 unique cells | Unique cell per physical output |
| Local vehicle interface | CELL ×1 | CELL ×1 | CELL ×2 | CELL ×1 | CELL ×2 | CELL ×4 | CELL per output |
| Switching command/feedback | CELL ×1 | CELL ×1 | CELL ×2 | CELL ×1 | CELL ×2 | CELL ×4 | CELL per output |
| Protective function boundary | CELL; exact design OPEN | CELL; exact design OPEN | Independent per cell unless authoritative design proves otherwise | CELL; exact design OPEN | Independent per cell | Independent per cell | Independent per cell; site does not replace |
| Measurement attribution | OPEN | OPEN | Per session/output; physical sharing OPEN | OPEN | Per output; physical sharing OPEN | Per output; physical sharing OPEN | Per output; park aggregation above |
| Local records/diagnostics | BASE | BASE | BASE, cell-attributable | BASE | BASE, cell-attributable | BASE, cell-attributable | Charger-local; site aggregation supplementary |
| Minimum status indication | BASE requirement; form OPEN | BASE requirement; form OPEN | Unambiguous per-cell status | BASE requirement; form OPEN | Unambiguous per-cell status | Unambiguous per-cell status | Charger/cell status plus site summary |
| RFID/NFC | OPTIONAL / may be absent | OPTIONAL / managed policy | OPTIONAL; shared vs per-cell OPEN | OPTIONAL | OPTIONAL; shared vs per-cell OPEN | OPTIONAL; shared vs per-cell OPEN | Site/charger policy; local attribution required |
| LTE/Ethernet/CPMS | OPTIONAL | OPTIONAL | Optional/shared after fault review | OPTIONAL | Optional/shared after fault review | Optional/shared after fault review | SITE/charger coordination; never safety dependency |
| HMI | OPTIONAL | OPTIONAL | Optional shared/per-cell; ambiguity prohibited | OPTIONAL | Optional shared/per-cell; ambiguity prohibited | Optional shared/per-cell; ambiguity prohibited | Site or charger UI; local status still available |
| Payment | Not V1 baseline | Not V1 baseline | Not V1 baseline | Not V1 baseline | Not V1 baseline | Not V1 baseline | Separate future commercial scope |
| Local load management | Provisioned local limit; policy OPEN | Local enforcement | Required where capacity is shared | Provisioned local limit | Local allocation across 2 cells | Local allocation across 4 cells | Site allocation plus charger-local enforcement/fallback |
| Service and configuration identity | BASE | BASE | BASE plus cell-specific access/records | BASE | BASE plus cell-specific access/records | BASE plus cell-specific access/records | Charger identity + site membership + cell identities |

## 5. Acceptance criteria register

The following rows are the common acceptance baseline. Variant applicability is expanded in Section 6. Every evidence reference must identify the exact charger variant, cell count, module identities/revisions, firmware/configuration versions, test setup and reviewer.

| ID | Requirement trace | Owner | Applicability | Acceptance evidence required | Failure / fallback expectation | Evidence class target | Initial disposition |
|---|---|---|---|---|---|---|---|
| AC-01 | FR-01, OUT-01, OC-F01 | CELL | Every output | Vehicle-interface requirements, controlled state-transition specification and per-cell verification record | Invalid vehicle state never grants permission; affected cell remains inhibited | PRIMARY-CONTROLLED + INTERNAL-TEST | OPEN |
| AC-02 | FR-01/02, OC-F02 | CELL | Every output | Command/feedback mapping and independent channel test evidence | Feedback mismatch is assigned to the correct cell; no cross-cell state substitution | PRIMARY-CONTROLLED + INTERNAL-TEST | OPEN |
| AC-03 | FR-01/02, FAIL-01, M1.31 | CELL / SHARED boundary | Every output | Approved protective-function architecture, exact device evidence, fault analysis and independent review | Protective fault inhibits the affected output according to approved design; shared failure impact explicitly bounded | PRIMARY-CONTROLLED + INTERNAL-REVIEW + INTERNAL-TEST | OPEN |
| AC-04 | FR-02, MTR-01, AUX-06 | CELL by default | Every output | Measurement requirements, exact meter identity/revision, attribution and accuracy/calibration evidence where required | Invalid or ambiguous measurement cannot be represented as valid session energy; no cross-session attribution | PRIMARY-CONTROLLED + INTERNAL-TEST | OPEN |
| AC-05 | FR-02, LOG-01, OC-F09 | CELL event ownership / charger record | Every output | Event schema, sequence/time-quality behavior, persistence and export/recovery tests | Clock/network/power loss must not silently corrupt ordering or cell/session identity | INTERNAL-REVIEW + INTERNAL-TEST | OPEN |
| AC-06 | CFG-01, TRC-01, M1.46 | CHARGER + CELL | Every variant | Physical/digital identity reconciliation; explicit output-cell list; configuration snapshot | Unknown/mismatched variant or cell identity is quarantined from approval | INTERNAL-REVIEW + INTERNAL-TEST | OPEN |
| AC-07 | CFG-02, OPT-01, M1.47 | MODULE / installation entity | Every installed module | Exact product, hardware revision, firmware and installation identity; compatibility rule and evidence links | Unknown, incompatible or unassessed module is not silently accepted as compatible | PRIMARY-CONTROLLED + INTERNAL-REVIEW | OPEN |
| AC-08 | FR-03, COM-01, OC-F07 | CHARGER-SHARED / SITE | Networked variants; offline variants still verify independence | WAN/CPMS loss and recovery tests; separation of local control from remote service | Local safety/control continues under approved offline policy; no cloud command can defeat local limits | INTERNAL-TEST + INTERNAL-REVIEW | OPEN |
| AC-09 | FR-04, AUTH-01 | OPTIONAL / CHARGER-SHARED / CELL | Managed variants; optional for private | Approved authorization policy, reader identity/placement, session binding, offline and rejection tests | Reader/backend failure follows approved policy; never changes protective function or binds a session to the wrong cell | PRIMARY-CONTROLLED + INTERNAL-TEST | OPEN |
| AC-10 | FR-05, LM-01, M1.24 | CHARGER-SHARED / SITE with CELL enforcement | Dual, Quad, MultiStation; other variants verify local limit | Allocation inputs, valid/stale/missing data handling, local enforcement and recovery test records | Loss or invalidity cannot cause uncontrolled increase; defined conservative local fallback | INTERNAL-REVIEW + INTERNAL-TEST | OPEN |
| AC-11 | IND-01 | CHARGER / CELL | Every sellable variant | Approved minimum local indication specification and usability/visibility verification | User/service personnel can distinguish unavailable/faulted/available output without cloud-only information | INTERNAL-REVIEW + INTERNAL-TEST | OPEN |
| AC-12 | SVC-01 | CHARGER / CELL | Every variant | Service access, authorization, safe-state, allowlist and audit evidence | Service access cannot energize/bypass a cell or unintentionally command another cell | INTERNAL-REVIEW + INTERNAL-TEST | OPEN |
| AC-13 | FW-01 | CHARGER / MODULE | Managed and update-capable private variants | Exact release identity, authenticity, interruption, rollback and recovery evidence | Invalid/interrupted update cannot silently restore output permission or lose configuration identity | PRIMARY-CONTROLLED + INTERNAL-TEST | OPEN |
| AC-14 | OPT-01, M1.43 | OPTIONAL module fault domain | Any optional module fitted | Removal, reset, short/failure analysis and controlled verification | Optional module absence/failure cannot defeat local safety or corrupt unrelated cell state | INTERNAL-REVIEW + INTERNAL-TEST | OPEN |
| AC-15 | M1.40 AUX-01..16, AP-01..10 | CELL / SHARED / SITE | All multi-cell variants; single-cell baseline | Complete auxiliary load inventory, source evidence, calculation, protection allocation and common-cause review | Shared-source fault behavior known; no assumed capacity or unbounded cross-cell outage | PRIMARY-CONTROLLED + INTERNAL-REVIEW + INTERNAL-TEST | OPEN |
| AC-16 | M1.46, M1.47 | CHARGER / SITE | MultiStation and managed deployments | Site membership, charger identity, coordinator identity and configuration revision audit | Site link/coordinator loss leaves charger-local protection and bounded fallback authoritative | INTERNAL-REVIEW + INTERNAL-TEST | OPEN |

## 6. Variant-specific acceptance obligations

### 6.1 Private Wallbox 1 — V-WB-P1

- Exactly one output-cell identity must be present and map to the physical vehicle connector.
- RFID/NFC, LTE, Ethernet, CPMS, HMI beyond the approved minimum indication, and payment may be absent where product requirements permit.
- Offline/private authorization and user-start policy must be explicitly approved; absence of RFID is not a defect by itself.
- Local vehicle interface, switching feedback, protection boundary, measurement requirements, event identity, status indication and service capability remain mandatory acceptance topics.
- Acceptance set: AC-01…AC-07, AC-11…AC-15; AC-08/09/10/16 are NOT-APPLICABLE only with documented rationale where the corresponding optional/site feature is absent. Local limit verification under AC-10 remains applicable.
- No acceptance credit from a no-network configuration for unverified electrical safety or offline authorization policy.

### 6.2 Managed Wallbox 1 — V-WB-M1

- Same one-cell obligations as V-WB-P1.
- Managed authorization, connectivity and remote service are configuration options, not prerequisites for local safety.
- Online and offline session policies, identity binding, record reconciliation and recovery must be tested separately.
- Acceptance set: AC-01…AC-16 according to fitted modules and enabled services; omitted optional features require approved NOT-APPLICABLE rationale.

### 6.3 Wallbox 2 — V-WB-2

- Exactly two unique output-cell identities; each must have independently attributable vehicle state, command, feedback, fault, session and measurement record.
- Any shared controller, auxiliary source, network, authorization reader, HMI or service function requires exact compatibility evidence and fault/common-cause analysis before acceptance.
- Simultaneous operation and asymmetric fault tests must prove that a fault in one cell is not silently reported as a safe state or valid session in the other.
- Shared RFID/HMI must preserve explicit user-to-output and session-to-output binding.
- Acceptance set: AC-01…AC-16; two-cell concurrency and cross-cell non-interference are mandatory evidence.

### 6.4 Pedestal Single — V-PS-1

- Same logical cell acceptance as the single Wallbox, with additional enclosure, environment, accessibility and field-service requirements to be separately defined for the pedestal product.
- Pedestal mounting, ingress/environmental suitability, cable/connector management and service access are not accepted by this functional matrix alone.
- Acceptance set: AC-01…AC-15; AC-16 only where site-managed.

### 6.5 Pedestal Dual — V-PD-2

- Exactly two unique cells and two separately attributable charging sessions.
- Feeder alternatives remain those already recorded in the controlled feeder design basis: independent feeds or a common feeder with local distribution are design alternatives, not selected configurations. Each requires calculation and protection review.
- Shared controller, auxiliary supply, metering, network, RFID or HMI remains OPEN until exact evidence and fault containment support the combination.
- Load allocation must cover both outputs under simultaneous demand, invalid/stale inputs, coordinator loss and recovery.
- Acceptance set: AC-01…AC-16; two-cell concurrency, allocation and single-cell fault tests mandatory.

### 6.6 Pedestal Quad — V-PQ-4

- Exactly four unique cells; identity, vehicle state, switching feedback, fault, session and measurement attribution must remain unambiguous for all four.
- The preferred cross physical arrangement and any lateral alternative must not be used to infer electrical separation, thermal independence, service access or cable routing.
- All supported combinations of active/inactive/faulted cells must be enumerated in an approved test plan. Exhaustive combinations are not assumed to have been tested.
- Shared resources require explicit analysis of common-cause outage and affected-cell scope. A common enclosure event may affect multiple cells, but the affected set and response must be explicit.
- Acceptance set: AC-01…AC-16; four-cell concurrency, all declared active-cell combinations, cross-cell isolation of state/records and shared-service fault scenarios mandatory.

### 6.7 MultiStation / park — V-MS-N

- Each physical charger and each output cell retains its own stable identity and local safety authority.
- Site controller/energy manager may coordinate allocation and commercial/site services; it cannot replace charger-local enforcement, protection, switching feedback or safe fallback.
- Site membership, coordinator identity, policy revision, charger configuration and membership changes must be auditable.
- Coordinator loss, site network partition, stale/malformed allocation and recovery must be verified without assuming cloud availability.
- Acceptance set: AC-01…AC-16 for each charger configuration, plus site-level membership, allocation and recovery evidence. Site aggregation cannot conceal missing per-output evidence.

## 7. Mandatory versus optional combination rules

| Combination / feature | Rule | Acceptance condition |
|---|---|---|
| Output Cell core function | Mandatory per physical output | One unique identity and attributable local state/command/feedback/fault/session |
| CP/PP vehicle interface | Mandatory per output | Exact interface and state criteria approved and verified |
| Switching command and feedback | Mandatory per output | No ambiguous or substituted feedback |
| Protective function boundary | Mandatory per output | Approved protection design and fault response; no assumed sharing |
| Measurement | Requirement must be satisfied per output/session | Physical meter sharing remains OPEN until attribution and applicable accuracy/regulatory evidence approved |
| Local event/diagnostic record | Mandatory | Cell identity and event ordering preserved locally |
| Minimum status indication | Mandatory requirement; implementation OPEN | Local indication criteria approved and verified |
| Service capability | Mandatory functional capability | Access control, safe state and audit evidence |
| RFID/NFC | Optional | If fitted, secure identity/session binding; if absent, approved alternate authorization policy |
| LTE/Ethernet/Wi-Fi/CPMS | Optional | If fitted, communication loss cannot affect local safety; module compatibility approved |
| HMI/display | Optional beyond minimum indication | Shared UI must identify the exact output/session and cannot own safety |
| Payment | Excluded from V1 mandatory baseline | Separate product, security, payment-compliance and session-attribution approval required |
| Local load management | Required wherever outputs share constrained capacity; local limit remains mandatory | Defined valid/stale/missing input behavior and conservative fallback |
| Site energy management | Optional/site-level | Local charger limits remain authoritative |
| Cooling/environment sensors | OPEN by design requirements | Must be justified by thermal/environment analysis; no sensor coverage inferred |
| Shared controller/auxiliary/meter/network | Candidate only | Exact module/revision evidence, dependency map, availability and common-cause review |
| Unlisted module or combination | Not accepted by default | Catalogue outcome UNKNOWN / NOT-EVALUATED / EVIDENCE-INCOMPLETE; quarantine from release |

Invalid combinations include: optional module required to make local protective functions operate; cloud/CPMS/payment/RFID/HMI required to permit a safe local stop; shared service that can assign one cell's feedback/session/measurement to another; unknown module revision treated as approved; site coordinator able to raise a local limit beyond the charger-approved envelope; or any service/diagnostic path that bypasses a protective boundary.

## 8. Required evidence package for each configuration

A configuration acceptance dossier must contain, at minimum:

1. **Configuration identity:** charger family, exact variant, serial/charger ID, declared output count and explicit output-cell IDs.
2. **Module inventory:** module type/product/model, hardware revision, firmware, installation entity, presence state and evidence references.
3. **Compatibility evaluation:** M1.47 rule/outcome for every fitted module and relevant combination; no unassessed item hidden by an overall status.
4. **Requirements mapping:** applicable FR/NFR and M1.45 aliases linked to acceptance rows.
5. **Architecture mapping:** M1.51 cell ownership, shared services, safety boundaries and M1.40 auxiliary/fault domains.
6. **Electrical/safety evidence:** approved requirements, controlled manufacturer documents, calculations, protective-device coordination, isolation and qualified engineering review as applicable. This matrix does not supply these values.
7. **Software/configuration evidence:** immutable build/revision identity, configuration schema, update/recovery policy and audit records where applicable.
8. **Verification records:** controlled procedure, exact DUT configuration, setup, calibrated instruments where relevant, expected and observed results, deviations, evidence attachments and reviewer disposition.
9. **Residual risk and exceptions:** every OPEN, CONFLICTED, NOT-EVALUATED or conditional item, owner, due gate and restriction.
10. **Release approval:** explicit product/engineering/safety approval for the exact variant, hardware, firmware and module combination.

A successful documentation workflow, static check or catalogue lookup is not a substitute for electrical, functional, environmental, cybersecurity or conformity verification.

## 9. Proposed verification scenarios — NOT RUN

| ID | Variant scope | Scenario | Required observation |
|---|---|---|---|
| VT-52-01 | All single-cell | Normal start, charge, stop and recovery | Correct identity and state transitions for the only cell |
| VT-52-02 | WB2 / Dual | Both cells operate simultaneously | No cross-cell state, command, feedback, session or measurement substitution |
| VT-52-03 | Quad | All declared active-cell combinations | Four unique identities and correct allocation for each supported combination |
| VT-52-04 | WB2 / Dual / Quad | Stop or fault one cell while others operate | Correct affected-cell response and bounded shared-domain effects |
| VT-52-05 | All | Invalid vehicle state and feedback mismatch | No permission from invalid state; correct cell fault assignment |
| VT-52-06 | Managed / optional modules | RFID/backend/HMI/payment-module loss | Approved commercial policy; no effect on protective authority |
| VT-52-07 | Networked / MultiStation | WAN/CPMS/site link loss and recovery | Local safety and limits remain authoritative; records reconcile |
| VT-52-08 | Dual / Quad / MultiStation | Stale, malformed or missing allocation data | Rejection, conservative fallback and audit evidence |
| VT-52-09 | Shared candidates | Auxiliary/controller/network shared-source failure | Exact affected-cell set and safe recovery match approved analysis |
| VT-52-10 | All with metering | Simultaneous sessions and invalid measurement | No ambiguous energy/session attribution |
| VT-52-11 | All with modules | Unknown revision, incompatible firmware or removed module | Configuration is flagged; no silent compatibility approval |
| VT-52-12 | All | Service access targeting one cell | No unintended access/command to another cell |
| VT-52-13 | All update-capable | Interrupted/invalid firmware update and recovery | No unintended output permission; identity and configuration remain traceable |
| VT-52-14 | MultiStation | Coordinator replacement or site membership change | Auditable transition; charger-local safety unaffected |
| VT-52-15 | Quad / MultiStation | Shared enclosure/environment event | Sensor coverage and affected-cell response match approved design |

All scenarios are **NOT RUN** at M1.52 creation. Execution requires an approved test plan, approved hardware/software configuration, safe test environment, competent personnel and recorded evidence.

## 10. Dependency gates and acceptance sequence

| Gate | Dependency | Closure evidence | Current status |
|---|---|---|---|
| G52-01 | Approve variant/SKU profiles and exact output counts | Controlled product configuration catalogue | OPEN |
| G52-02 | Approve Output Cell functional contract (M1.51) | Product/engineering review of OC-F01…OC-F12 | OPEN |
| G52-03 | Approve requirement baseline and M1.45 aliases | Requirements owner approval and measurable acceptance criteria | OPEN |
| G52-04 | Close controller and SEC-1000 evidence | Controlled binary custody, local checksum, revision/applicability and manufacturer clarification | OPEN |
| G52-05 | Close protection/switching architecture | Applicable standards analysis, exact device evidence, fault analysis and qualified review | OPEN |
| G52-06 | Close metering and session attribution | Requirements/regulatory basis, exact meter evidence and tests | OPEN |
| G52-07 | Close auxiliary distribution and AP-01…AP-10 | Complete loads, calculations, protection allocation and common-cause review | OPEN |
| G52-08 | Approve module compatibility catalogue entries | Exact module/revision/firmware and evidence-backed M1.47 outcomes | OPEN |
| G52-09 | Approve local load management and fallback | M1.24 reconciliation, local enforcement and fault/loss verification | OPEN |
| G52-10 | Approve configuration identity and lifecycle implementation | M1.46 schema, physical/digital reconciliation and audit tests | OPEN |
| G52-11 | Approve variant-specific verification plans | Test procedures, fixtures, instrumentation, conditions and safety controls | OPEN |
| G52-12 | Product release review | Complete dossier, resolved critical gates and accountable approvals | OPEN |

Acceptance sequence: define the exact configuration; validate identity; resolve compatibility; verify mandatory local functions; verify shared/optional dependencies and fault containment; execute variant-specific tests; close deviations; obtain release approval. A downstream gate cannot override an unresolved upstream safety or evidence gate.

## 11. Residual gaps and explicit non-decisions

- M1.45 requirement aliases remain proposals and are not promoted to the approved requirements baseline.
- M1.51 logical Output Cell contract remains proposed pending review; this matrix does not approve its implementation.
- M1.47 remains a catalogue contract, not a populated list of approved module combinations.
- Phoenix CHARX SEC-1000 source identity conflict between c09 and earlier Version 09 records remains unresolved; binaries have not been acquired and locally hashed. Catalog claims remain bounded web claims only.
- AP-01 and auxiliary supply/distribution decisions remain OPEN.
- No controller, PSU, rail, fuse, conductor, contactor, RCD/RCM, meter, sensor, connector, RFID reader, modem, HMI or payment device is selected.
- No pinout, voltage/current rating, isolation value, timing threshold, protection threshold, fallback current, physical topology or thermal limit is introduced.
- No feeder/cable sizing, schematic, PCB, BOM, wiring schedule or CAD release is authorized.
- No physical/firmware test, mains energisation, conformity assessment or certification is claimed.
- No vendor contact or manufacturer clarification is claimed.

## 12. Next milestone

M1.53 should convert the highest-priority OPEN gates into a controlled evidence and decision register, beginning with controller-document custody/revision reconciliation, AP-01 auxiliary budget closure inputs, and the per-output protection/metering evidence dependencies. It must not infer approvals from catalogue data or document completeness.

**M1.52 disposition:** variant-specific output-cell acceptance obligations and evidence packages are documented as a review proposal. All initial criteria and dependency gates remain OPEN; all proposed verification scenarios are NOT RUN. No hardware/module compatibility approval or product release is created.
