# VAZÃO EVSE Charger Hardware V1 — SEC-1000 Connecting Instructions Review (M1.42)

**Status:** OFFICIAL SEC-1000-SPECIFIC INSTALLATION DOCUMENT IDENTIFIED / BINARY CUSTODY NOT CLOSED / AP-01 OPEN  
**Date:** 2026-11-29  
**Scope:** Phoenix Contact CHARX SEC-1000 item 1139034; installation document source discovery and evidence boundary  
**Parent:** M1.41 Controller Document Evidence Closure

## 1. Purpose

M1.42 follows the manual-source recheck with a narrower evidence task: identify the SEC-1000-specific connecting instructions separately from the family-wide user manual. This is source discovery, not controlled binary acquisition or engineering approval.

## 2. Official source observations

The official Phoenix Contact SEC-1000 page identifies the following downloads:

| Evidence ID | Filename | Published description | Version | Published size | Manufacturer SHA-256 |
|---|---|---|---|---|
| M142-S01 | `packb_charx_sec_1000_110094_ia_00.pdf` | Prod.-Id. 1317018: PACKB.CHARX SEC-1000 Connecting the CHARX SEC-1000 charging controller; multilingual | 00 | 1.8 MB | `1475cc63314dd74ef812229bff092ef2a160824bc41cdd9c0f22e984296198c4` |
| M142-S02 | `um_en_charx_sec_109999_en_09.pdf` | CHARX control modular, installation and startup, firmware 1.9.1 | 09 | 22.7 MB | `753e7579ab961b85245c4b9cde7a1d4e2741cec7205616fa3d370bfeec0eae7a` |
| M142-S03 | `UM CHARX SEC 1000 Programming Tool - Preliminary Version.pdf` | SEC-1000 Configurator user manual | 0.9 | 1.8 MB | `a2c05853078141c04f7f7ce2aed633dedce348d6a104a80727c251feec819c61` |
| M142-S04 | `Configuration Cable for CHARX SEC 1000.pdf` | Configuration cable documentation | 0.1 | 99.4 kB | `dcdac36bdac9a57fbfedf060edc38287b8ba3cfe85996238a0c36e3d58567475` |

Official source page:
- https://www.phoenixcontact.com/fr-be/produits/automate-de-charge-ac-charx-sec-1000-1139034

The published filename, size, version and checksums are manufacturer listing data only. No local PDF binary was acquired or checksum-calculated in this milestone.

## 3. Why the SEC-1000-specific connecting instructions matter

The dedicated `packb_charx_sec_1000_110094_ia_00.pdf` is a more model-specific installation evidence target than the family-wide Version 09 manual. It should be acquired and reviewed first for product-specific terminal/connector identification, wiring limitations, mounting/installation instructions, and any supply specification it explicitly states.

This document is not assumed to resolve AP-01 until its binary is in controlled custody, its checksum is verified, relevant content is inspected, and applicability is confirmed.

## 4. Retrieval status and limitations

Completed:
1. Rechecked the official SEC-1000 download listing.
2. Identified the SEC-1000-specific connecting-instruction document and its published checksum.
3. Separately recorded the family-wide manual, programming-tool manual and configuration-cable document as further evidence targets.
4. Preserved the evidence boundary: listing claims are not inspection of the files.

Not completed:
- Download of any listed PDF binary.
- Local SHA-256 calculation/checksum match.
- Inspection of pages, revision/date, internal document identity, terminal diagram or supply requirements.
- Reconciliation of 12 V ±0.6 V family help statement with 12 V ±5% product catalog claim.
- Manufacturer clarification or outreach.
- Electrical design, component selection, schematic/BOM release, testing or energisation.

## 5. AP-01 disposition

**AP-01 remains OPEN — CONTROLLED DOCUMENT BINARY NOT IN CUSTODY; SUPPLY-RANGE APPLICABILITY UNRESOLVED.**

Closure evidence must include:
1. Obtain the official SEC-1000 connecting-instructions PDF.
2. Calculate and compare its local SHA-256 against the manufacturer listing.
3. Inspect internal title, revision, date and item applicability.
4. Extract and review supply, connector, wiring, installation and interface restrictions relevant to this controller.
5. Acquire/review the family manual as needed to resolve any remaining discrepancy.
6. Independent engineering review of the evidence before design decisions.

## 6. Design disposition

| Item | M1.42 result |
|---|---|
| SEC-1000-specific connecting-instructions listing | Identified |
| Manufacturer-published checksum | Recorded; not locally verified |
| Binary custody | OPEN |
| Internal revision/applicability inspection | OPEN |
| Supply-range discrepancy | OPEN |
| Controller selection | NOT APPROVED |
| PSU, rail, protection, conductor or topology | NOT SELECTED |
| Schematic/BOM release | NOT AUTHORISED |
| Physical test/energisation | NOT PERFORMED / NOT CLAIMED |

## 7. Next milestone

M1.43 should attempt actual acquisition of the dedicated SEC-1000 connecting instructions and perform binary/hash/document identity checks if download capability succeeds. If not, record the exact failed acquisition path and continue with additional official interface evidence without closing AP-01.

No supplier contact, procurement, physical testing, mains energisation, certification or compliance approval is claimed.
