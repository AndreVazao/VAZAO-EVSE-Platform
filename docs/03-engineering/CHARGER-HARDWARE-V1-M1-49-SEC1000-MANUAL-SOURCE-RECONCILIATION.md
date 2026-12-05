# VAZÃO EVSE Charger Hardware V1 — SEC-1000 Manual Source Reconciliation (M1.49)

**Status:** OFFICIAL SOURCE RECHECKED / BINARY CUSTODY NOT CLOSED / ENGINEERING APPROVAL OPEN  
**Date:** 2026-12-05  
**Parent:** M1.48 Prioritized Module Evidence-Closure Plan; M1.38 Official Manual Source Verification; M1.41 Controller Document Evidence Closure; M1.42 Connecting Instructions Review  
**Product:** Phoenix Contact CHARX SEC-1000, item 1139034  
**Scope:** AC charger controller evidence only. No component selection, compatibility approval, wiring or energisation decision.

## 1. Purpose and result

M1.49 rechecked the current official Phoenix Contact product page through two regional product-page representations and compared the current download listing with the older evidence record.

**Result:** A current official regional product page exposes a manual listing with a different filename, version label, file size and manufacturer-published SHA-256 from the earlier recorded manual. This is a material source-identity change. The new listing must be treated as a distinct document candidate until its binary is acquired and compared. The original PDF binary was not acquired in this milestone; no local SHA-256 was calculated.

The official Portuguese product page returned HTTP 200 and exposed the product data but its download section reported an error. The Romanian regional page returned the complete download listing. A browser download attempt was not completed because the browser automation service returned an insufficient-credits error. No alternative unverified download URL was fabricated.

## 2. Official product identity and source records

### 2.1 Product identity

| Field | Observation |
|---|---|
| Manufacturer | Phoenix Contact |
| Product | CHARX SEC-1000 — AC charging controller |
| Item number | 1139034 |
| Official Portuguese page | https://www.phoenixcontact.com/pt-pt/produtos/ac-charging-controller-charx-sec-1000-1139034 |
| Official Romanian page | https://www.phoenixcontact.com/ro-ro/produse/ac-charging-controller-charx-sec-1000-1139034 |
| Source retrieval | 2026-12-05, live page recheck |
| Product-page identity | Both regional pages identify CHARX SEC-1000, item 1139034 |

The product page currently publishes the following catalog statements: 12 V DC ±5% supply; 11.4–12.6 V range; maximum 2 A in stand-alone operation; less than 50 mA no-load without external loads; four digital inputs; four low-side outputs with maximum 12 V and maximum 600 mA; RS-485 interfaces for energy meter and RFID; 12 V residual-current sensor supply; Pt1000/PTC temperature monitoring; floating contactor-control contact; and environmental/product data.

These are manufacturer product-page claims only. They are not a controlled manual review, complete electrical budget, simultaneous-load guarantee, design limit, protection approval, wiring instruction or VAZÃO compatibility approval. In particular:
- No aggregate simultaneous output-current allowance is inferred from four outputs at 600 mA maximum.
- No complete installed-system auxiliary demand is inferred from the 2 A or no-load statements.
- No isolation, safety integrity, contactor coil suitability, RCD performance or peripheral compatibility is approved from these catalog entries.
- Published conductor cross-sections and stripping lengths describe the manufacturer's product terminals; they do not establish VAZÃO field wiring or feeder sizing.

## 3. Manual listing reconciliation

### 3.1 Earlier recorded source

M1.38/M1.48 recorded:
- Filename: `um_en_charx_sec_109999_en_09.pdf`
- Listed size: 22.7 MB
- Document version: Version 09
- Firmware described: 1.9.1
- Manufacturer-published SHA-256: `753e7579ab961b85245c4b9cde7a1d4e2741cec7205616fa3d370bfeec0eae7`
- Binary custody and local SHA-256: NOT VERIFIED.

### 3.2 Current official Romanian regional listing

The live official Romanian product page now lists:
- Filename: `um_en_charx_sec_109999_en_c09.pdf`
- Listed size: 22.9 MB
- Description: Prod.-Id. 109999, UM EN CHARX SEC; installing and starting up the charging controller with firmware version 1.9.1
- Language: English
- Version label: c09
- Manufacturer-published SHA-256: `89b650bbad08892021dd4434f03788cb1f6b21f023bb449ea16e8d57b57b143c`

Official source page:
https://www.phoenixcontact.com/ro-ro/produse/ac-charging-controller-charx-sec-1000-1139034

The Portuguese page's live scrape exposed the product data but reported an error while querying its download section. The Romanian page's download listing was successfully read. This is a regional presentation difference and must not be interpreted as proof that the underlying PDF content is different or identical.

### 3.3 Comparison and disposition

| Attribute | Earlier record | Current Romanian listing | Disposition |
|---|---|---|---|
| Filename | `..._en_09.pdf` | `..._en_c09.pdf` | DIFFERENT |
| Listed size | 22.7 MB | 22.9 MB | DIFFERENT |
| Version label | Version 09 | c09 | DIFFERENT LABEL |
| Firmware described | 1.9.1 | 1.9.1 | MATCHING DESCRIPTION |
| Manufacturer SHA-256 | `753e7579ab961b85245c4b9cde7a1d4e2741cec7205616fa3d370bfeec0eae7` | `89b650bbad08892021dd4434f03788cb1f6b21f023bb449ea16e8d57b57b143c` | DIFFERENT |

**Disposition:** CONFLICTED / SOURCE REVISION RECONCILIATION OPEN. Do not silently replace the older record with the newer listing, and do not assume that c09 is a corrected copy of Version 09. The manufacturer must clarify whether these entries represent a repackaged binary, a revised manual, regional metadata, or separate document revisions if binary comparison and controlled metadata cannot resolve it.

Neither manufacturer-published digest has been independently verified against a locally acquired binary.

## 4. Related official download listing observations

The same current Romanian page exposes the following additional manufacturer files:

| File | Listing detail | Manufacturer-published SHA-256 | Custody |
|---|---|---|---|
| `packb_charx_sec_1000_110094_ia_00.pdf` | 1.8 MB; connecting instructions; version 00 | `1475cc63314dd74ef812229bff092ef2a160824bc41cdd9c0f22e984296198c4` | NOT ACQUIRED / LOCAL HASH NOT RUN |
| `CHARXSEC1000FirmwareV191.img` | 117.9 kB; firmware 1.9.1 | `89049711d5ec454f7547acfa5275f0632e63f4a02b7ced3e33954da213c3363e` | NOT ACQUIRED / NOT VALIDATED |
| `CHARX SEC-xxxx Release Notes 1.9.2.pdf` | 1.3 MB; release notes 1.9.2 | `8a51c13fd1d0e386e3a983332c32ad27721fa5686fb2470c5d0942ea3ca1f6af` | NOT ACQUIRED / LOCAL HASH NOT RUN |

These listing entries are source-discovery records only. The presence of firmware 1.9.2 release notes does not establish that firmware 1.9.2 is applicable to item 1139034, supported by the manual, installed on a controller or approved for VAZÃO. No firmware image was downloaded, flashed or tested.

The connecting-instructions listing corroborates the filename, version 00 and previously recorded manufacturer digest, but does not prove binary custody or local integrity.

## 5. Acquisition attempt and blocker

1. The official Portuguese product page was fetched live; the page identified the product but its download query returned an error.
2. The official Romanian product page was fetched live and exposed the complete download metadata for the current manual, connecting instructions, firmware and release notes.
3. The public browser download attempt could not proceed because the browser automation service returned `insufficient_credits`.
4. No direct file URL was exposed by the page's rendered download control. No guessed CDN path or filename-based URL was used.
5. No PDF bytes were acquired into the repository or a controlled evidence store.
6. No local SHA-256, PDF page inspection, metadata extraction or binary comparison was performed.

**Acquisition status:** BLOCKED BY DOWNLOAD ACCESS / TOOL AVAILABILITY. This is not a manufacturer refusal and no supplier contact has occurred.

## 6. Required next actions

| ID | Action | Acceptance evidence | State |
|---|---|---|---|
| SEC49-01 | Acquire exact current c09 manual binary from official manufacturer source | Original bytes, retrieval timestamp, source URL and file size retained | OPEN |
| SEC49-02 | Calculate local SHA-256 for c09 binary | Local digest equals current published digest `89b650...` or discrepancy documented | OPEN |
| SEC49-03 | Acquire the earlier Version 09 candidate if still available | Original bytes and independent local digest | OPEN |
| SEC49-04 | Compare candidate binaries and PDF metadata | Byte identity or exact document-level differences recorded; no inference from filenames | OPEN |
| SEC49-05 | Resolve c09 / Version 09 source identity | Authoritative revision mapping or manufacturer clarification recorded | OPEN |
| SEC49-06 | Verify applicability to item 1139034 hardware revision and firmware 1.9.1 | Exact scope and limitations documented from controlled manual sections | OPEN |
| SEC49-07 | Review 1.9.2 release notes against item 1139034 applicability | Applicability and impact disposition; no firmware action implied | OPEN |
| SEC49-08 | Acquire connecting instructions and verify local digest | Original bytes and local digest match manufacturer listing | OPEN |
| SEC49-09 | Extract claim-level page/section evidence for M1.35 CC-01..CC-11 and M1.33 AP-01 | Claim register with citations, operating conditions, exclusions and independent review | OPEN |

Any supplier clarification must be separately authorized and logged. No outreach is performed by this milestone.

## 7. Engineering and safety disposition

- Controller selection remains OPEN.
- M1.47 compatibility outcome remains NOT-EVALUATED / EVIDENCE-INCOMPLETE; no approval created.
- AP-01 auxiliary power budget and supply interpretation remain OPEN.
- No PSU, rail, fuse, conductor, contactor, meter, RCD sensor, RFID reader, connector or peripheral has been selected.
- No schematic, BOM, wiring schedule, firmware baseline or safety function is released by M1.49.
- No laboratory, electrical, field, firmware or conformity test is claimed.
- Local safety functions remain independent of cloud, CPMS and catalogue availability.

## 8. Next milestone

M1.50 should focus on acquiring the exact c09 PDF and connecting-instructions binary from the official source, retaining original bytes and independently verifying the published checksums. If the official download remains inaccessible, record the exact failure and prepare a controlled clarification request for separate authorization. Do not close the revision conflict without authoritative evidence.

**M1.49 disposition: current official manual listing re-identified; revision/source conflict exposed; binary custody and local checksum remain OPEN. No controller or module compatibility approval created.**
