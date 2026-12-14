# VAZÃO EVSE AC Chargers — Variant Acceptance and Configuration Matrix (M1.40)

**Status:** ACCEPTANCE CRITERIA PROPOSED — ALL VARIANT GATES OPEN  
**Date:** 2026-12-14  
**Scope:** AC charger variants Single / Dual / Quad only  
**Parent:** M1.39 Common Modular Architecture and Product Envelope  
**Repository baseline:** main `08e83e78c4485f3e34f46674f1d0665fda1d00e6`

> Every row is a documentary specification or proposed acceptance criterion only. Nothing in this matrix is implemented, tested, independently verified or approved for real operation.

## 1. Purpose

Convert the reconciled product envelopes into a controlled variant matrix. The matrix preserves the common base-board + modular-power-assembly concept and the repeatable Output Cell architecture while preventing product-level ratings from being mistaken for a frozen electrical design.

## 2. Variant configuration matrix

| Attribute | Single | Dual | Quad |
|---|---|---|---|
| Product identity | Single | Dual | Quad |
| Nominal output envelope | 7.4 kW | 2 × 22 kW | 4 × 22 kW |
| Phase / voltage stated in current owner specification | Single-phase | Not explicitly frozen; repository 22 kW reference is 400 V three-phase | Three-phase, 400 V AC |
| Output Cells | 1 | 2 | 4 |
| Common base-board concept | Required | Required | Required |
| Modular power assemblies | Required concept; count/topology OPEN | Required concept; count/topology OPEN | Required concept; count/topology OPEN |
| Local output safety boundary | One cell | Two independent cell boundaries | Four independent cell boundaries |
| Local load management | Not a multi-output requirement by itself; final product policy OPEN | Required where a shared/limited supply is used; implementation OPEN | Required where a shared/limited supply is used; implementation OPEN |
| Feeder arrangement | Site-specific; OPEN | Independent feeders or common feeder + protected branches | Independent feeders or common feeder + protected branches |
| Per-output energy/session attribution | One output | Two outputs; exact meter architecture OPEN | Four outputs; exact meter architecture OPEN |
| Optional communications / RFID / HMI / payment | Configuration-controlled; no device approved | Configuration-controlled; no device approved | Configuration-controlled; no device approved |
| Approval state | SPECIFIED ONLY | SPECIFIED ONLY | SPECIFIED ONLY |

## 3. Mandatory acceptance criteria for all variants

| ID | Acceptance criterion | Evidence required | Current status |
|---|---|---|---|
| VAR-C01 | Product identity and SKU unambiguously state Single, Dual or Quad | Controlled product configuration record | OPEN |
| VAR-C02 | Product envelope is consistent with owner-approved power, phase and voltage values | Approved requirements baseline and independent calculation | OPEN |
| VAR-C03 | Output Cell count matches the number of vehicle outlets | Architecture review and later configuration/inspection evidence | OPEN |
| VAR-C04 | Each output has its own local state, permissive and safe-stop boundary | Schematic, firmware architecture, fault analysis and verification | OPEN |
| VAR-C05 | Shared base-board functions cannot bypass local output protection | Interface analysis, fault-injection plan and test evidence | OPEN |
| VAR-C06 | Power-module count, interface and failure behavior are defined for the selected SKU | Controlled module specification and manufacturer/design evidence | OPEN |
| VAR-C07 | Switching command and actual-state feedback are distinguishable | Exact device/interface evidence and verified state truth table | OPEN |
| VAR-C08 | Protection coordination is complete for the actual supply and installation | Fault-current study, protective-device evidence and qualified review | OPEN |
| VAR-C09 | Energy measurement can attribute each charging session to the correct output | Meter architecture, data traceability and applicable metrology evidence | OPEN |
| VAR-C10 | Common-feeder operation cannot exceed its approved limit under normal and defined fault conditions | Local measurement/allocation design, failure analysis and test results | OPEN |
| VAR-C11 | Loss of CPMS/cloud does not disable local electrical safety | Architecture and offline/degraded-mode verification | OPEN |
| VAR-C12 | Optional modules cannot directly authorize or energize an output | Interface boundary review and negative tests | OPEN |
| VAR-C13 | Auxiliary power budget covers steady, peak, inrush and simultaneous loads | Controlled manufacturer evidence and calculation | OPEN |
| VAR-C14 | Configuration identity records SKU, output count, module revisions and firmware/configuration identity | Controlled configuration and lifecycle records | OPEN |
| VAR-C15 | No release claim exceeds the evidence actually available | Independent design review and release checklist | OPEN |

## 4. Variant-specific acceptance gates

### 4.1 Single

- Confirm 7.4 kW single-phase as the intended Single baseline and decide whether the older 22 kW single-output reference is superseded or retained as a separate SKU.
- Confirm supply conditions and rated current from a controlled calculation; do not infer final current or protection ratings from nominal power alone.
- Verify one Output Cell and its independent local safety, switching, feedback and measurement boundaries.
- Define whether optional modules are shared on the base board or isolated at a cell interface.
- Establish installation, thermal, enclosure and protection evidence for the actual target use.

**Status:** all gates OPEN; specification only.

### 4.2 Dual

- Confirm the electrical phase/voltage arrangement for the 2 × 22 kW product envelope.
- Define whether both outputs may simultaneously reach the nominal envelope and under what feeder conditions.
- Select neither independent feeders nor a common feeder by default; document the selected installation/product configuration.
- If a common feeder is used, prove local phase measurement, deterministic allocation, timeout/fallback and overload prevention independently of CPMS/cloud.
- Preserve two Output Cell safety boundaries and correct per-output session attribution.

**Status:** all gates OPEN; specification only.

### 4.3 Quad

- Confirm the 4 × 22 kW, three-phase, 400 V AC product envelope and simultaneous-demand conditions.
- Define independent incoming feeders versus common feeder/local distribution for each SKU or installation.
- Prove four independent Output Cell safety boundaries, fault containment and per-output session attribution.
- Validate the aggregate feeder and local load-management behavior under simultaneous demand and defined sensor/controller/communications faults.
- Confirm that shared base-board, auxiliary and communications failures cannot defeat multiple cell safety responses.

**Status:** all gates OPEN; specification only.

## 5. Cross-document reconciliation register

| Existing repository source | Existing statement / overlap | Reconciliation outcome |
|---|---|---|
| M1.1 Component Selection Gate | Single-output AC Mode 3 Type 2 reference up to 22 kW / 400 V AC / 32 A three-phase | Conflicts with the new 7.4 kW single-phase Single envelope; decision required |
| M1.2 Evidence-backed Component Candidates | Single-output 22 kW reference; Phoenix SEC-1000 leading candidate and other candidates discussed | Historical candidate review only; no controller selected; not evidence of compatibility with the new family |
| M1.23 Feeder Topology and Conductor Sizing | 32 A per 22 kW output; independent feeders or common feeder with local distribution; 64 A Dual / 128 A Quad arithmetic envelope | Useful topology overlap; current envelopes and simultaneity must be reconciled before sizing |
| M1.24 Local Load Management | Per-output local safety; local allocation and fail-safe requirements; no cloud dependency | Retained; implementation, protocol and fallback remain OPEN |
| M1.25 Local Load Manager Candidates | Candidate comparison, no selection | No candidate promoted by this matrix |
| M1.27 Load Management Test Plan | Verification plan only | Tests remain NOT RUN unless separately evidenced |
| M1.28 Repeatable Output Channel | One, two or four Output Cells | Direct architectural overlap; retained as the functional foundation |
| M1.29 Single Output Traceability | Single-cell interface traceability | Reuse as the per-cell traceability seed; multi-output propagation remains to be demonstrated |
| M1.30 Controller Evidence Review | Phoenix SEC-1000 / other controller claims and candidate comparisons | Candidate evidence only; no controller selected |
| M1.31 Protection Architecture | Per-output and shared protection obligations | Requirements/evidence gates only; no protection device selected |
| M1.32 Contactor and Feedback | Per-cell switching/feedback semantics | Requirements only; no contactor selected or tests run |
| M1.33 Auxiliary Power Budget | AUX-01…AUX-16 inventory; no PSU/rail/distribution selected | Must be extended by Single/Dual/Quad quantities and simultaneous load evidence |
| M1.34–M1.38 Controlled evidence intake and SEC-1000 source verification | Controlled-manual workflow; Rev 06 vs Version 09 conflict; manufacturer checksum only | All custody, local hash, revision and applicability gates remain OPEN |

## 6. SEC-1000 evidence boundary retained

The Phoenix Contact CHARX SEC-1000 (item 1139034) remains an evaluation candidate only, not a selected controller.

The repository records:
- manual portal metadata describing Revision 06 for firmware 1.9.1;
- a separate official product-page listing for `um_en_charx_sec_109999_en_09.pdf`, Version 09;
- manufacturer-published SHA-256 `753e7579ab961b85245c4b9cde7a1d4e2741cec7205616fa3d370bfeec0eae7a`.

The Revision 06 / Version 09 identity discrepancy is unresolved. The checksum is manufacturer-published only; the original binary has not been acquired into controlled project custody and no local SHA-256 verification is recorded. Do not treat either revision label as resolved or claim the checksum has been locally verified.

No controller is selected. Catalog-level current/output claims are not a complete auxiliary load budget and do not establish multi-output compatibility, aggregate output capacity or safe system integration. AP-01 and the AUX-01…AUX-16 evidence gates remain open.

## 7. Verification status

The following are proposed evidence activities, not completed tests:
- variant identity and output-cell count inspection;
- per-cell local permissive and safe-stop verification;
- shared-base-board fault-containment analysis;
- power-module interface and failure analysis;
- switching command/feedback mismatch verification;
- protection coordination review;
- per-output metering/session attribution;
- Dual/Quad simultaneous-demand and load-management fault tests;
- offline/cloud-loss behavior;
- auxiliary steady/peak/inrush budget verification;
- optional-module isolation and authorization-boundary tests.

**All activities above: NOT RUN / NOT VERIFIED.** No bench, installation, energisation or real-operation evidence is claimed.

## 8. Explicit exclusions

This document changes documentation only. It does not modify or release:
- schematic, PCB, Gerbers, footprints, wiring or CAD;
- BOM or purchasing list;
- firmware, software, protocols or configuration;
- power ratings beyond recording the owner-supplied product envelope;
- isolation, protective-device values or safety classification;
- component selections, fabrication instructions or installation instructions.

No component selection, fabrication, energisation, conformity assessment or certification is authorized or claimed.

## 9. Disposition

M1.40 supplies a proposed acceptance matrix for Single / Dual / Quad. All acceptance criteria and variant gates remain OPEN. The Single 7.4 kW versus historical 22 kW reference conflict remains unresolved; Dual phase/voltage and simultaneous-demand conditions remain OPEN. SEC-1000 source identity, binary custody, local checksum and applicability remain OPEN. No implementation, test or real-world operational verification is claimed.
