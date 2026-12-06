# VAZÃO EVSE Charger Hardware V1 — SEC-1000 Binary Custody Attempt and Catalog Claims Register (M1.50)

**Status:** OFFICIAL PRODUCT PAGE RECHECKED / DOWNLOAD RESOURCES NOT EXPOSED TO ACQUISITION TOOL / BINARY CUSTODY OPEN / ENGINEERING APPROVAL OPEN  
**Date:** 2026-12-06  
**Parent:** M1.49 SEC-1000 Manual Source Reconciliation; M1.48 Prioritized Module Evidence-Closure Plan; M1.35 Controller Catalog Claims Review  
**Product:** Phoenix Contact CHARX SEC-1000, item 1139034  
**Scope:** AC charger controller evidence only. No component selection, compatibility approval, wiring, firmware deployment or energisation decision.

## 1. Purpose and disposition

M1.50 continues the controlled evidence-closure attempt for the SEC-1000. It re-fetches the official regional product page using a live page retrieval, inspects the rendered page links and raw HTML, and searches for the exact official PDF filenames already identified in M1.49.

The official product page was reachable and returned HTTP 200. Its rendered content reconfirmed the product identity and catalog specifications. However, the page's document-download section did not expose the exact PDF resource URLs in the returned link list or raw HTML representation. A manufacturer-domain exact-filename PDF search returned no indexed web results. No direct file URL was guessed, and no binary was acquired.

**Disposition:** acquisition remains BLOCKED BY RESOURCE DISCOVERY / TOOL ACCESS. This is not a manufacturer refusal. The c09/Version 09 source identity conflict remains unresolved. No local SHA-256 was calculated and no PDF contents were reviewed.

## 2. Live official source recheck

| Field | Observation |
|---|---|
| Manufacturer | Phoenix Contact |
| Product | CHARX SEC-1000 — AC charging controller |
| Item number | 1139034 |
| Official source | https://www.phoenixcontact.com/ro-ro/produse/ac-charging-controller-charx-sec-1000-1139034 |
| Retrieval date | 2026-12-06 |
| Retrieval method | Live page scrape, markdown/links and raw HTML representations |
| HTTP result | 200 |
| Page title | CHARX SEC-1000 - AC charging controller - 1139034 |
| Product identity | Confirmed by page heading and product data |
| Document binary | NOT ACQUIRED |
| Local checksum | NOT RUN |

The live page continued to present the product as a CHARX control modular AC charging controller for IEC 61851-1, with standalone/client operating modes and peripheral interfaces for energy meter, RFID and DC residual-current detection.

The page's visible “Downloads” anchor points to the product page's downloads section, but the actual PDF resource URLs were not present in the returned link collection. A raw HTML inspection (386,453 characters returned) did not contain the exact filenames or the published digest strings. The page's dynamic download content therefore remains outside the retrieved representation.

## 3. Exact acquisition targets carried forward from M1.49

| ID | Official listed filename | Listed size | Manufacturer-published SHA-256 | Acquisition state |
|---|---|---:|---|---|
| DOC-SEC-C09 | `um_en_charx_sec_109999_en_c09.pdf` | 22.9 MB | `89b650bbad08892021dd4434f03788cb1f6b21f023bb449ea16e8d57b57b143c` | NOT ACQUIRED |
| DOC-SEC-IA00 | `packb_charx_sec_1000_110094_ia_00.pdf` | 1.8 MB | `1475cc63314dd74ef812229bff092ef2a160824bc41cdd9c0f22e984296198c4` | NOT ACQUIRED |
| DOC-SEC-09-LEGACY | `um_en_charx_sec_109999_en_09.pdf` | 22.7 MB | `753e7579ab961b85245c4b9cde7a1d4e2741cec7205616fa3d370bfeec0eae7` | NOT ACQUIRED |

All digests above are manufacturer-published listing values recorded in M1.49, not locally calculated checksums. They must never be represented as local file verification.

### 3.1 Source identity conflict

The current c09 listing and earlier Version 09 record differ in filename, listed size, version label and published digest while both describe firmware 1.9.1. The source identity remains **CONFLICTED / REVISION MAPPING OPEN**. No assumption is made that c09 is a repackaged or corrected Version 09 binary.

### 3.2 Acquisition attempts in this milestone

1. Live scrape of the official Romanian product page returned HTTP 200 and product content.
2. The rendered markdown/link extraction exposed the downloads anchor but not the individual PDF resource URLs.
3. Raw HTML retrieval returned 386,453 characters but did not contain either exact PDF filename or any of the target published digest strings.
4. A manufacturer-domain search for the exact c09 and connecting-instructions filenames, restricted to PDF results, returned no web results.
5. No direct file URL was available from the returned evidence. No guessed CDN path, alternate host, or filename-derived URL was attempted.
6. No PDF bytes were downloaded. No local file was created, no SHA-256 command was run, and no PDF metadata/page inspection occurred.

The previous browser automation attempt documented in M1.49 had returned an insufficient-credits error. M1.50 did not repeat that browser download attempt. The present limitation is recorded separately: exact resource URLs were not exposed through the available page representation or search result.

## 4. Manufacturer catalog claims — bounded evidence register

The following statements were visible on the live official product page on 2026-12-06. Their evidence class is **MANUFACTURER-WEB-CLAIM** only. The table does not convert them into controlled manual evidence, a complete application budget, design limits or VAZÃO compatibility approval.

| Claim ID | Published statement | Required qualification / non-inference | State |
|---|---|---|---|
| CAT-01 | Supply voltage 12 V DC ±5%; range 11.4–12.6 V DC | Confirm operating conditions, tolerances and terminal context in controlled manual | WEB CLAIM ONLY |
| CAT-02 | Maximum current consumption 2 A in standalone operation | Not a complete installed-system budget; simultaneous external loads and operating conditions remain unknown | WEB CLAIM ONLY |
| CAT-03 | Less than 50 mA no-load without external loads | Explicitly excludes external loads; not a system idle budget | WEB CLAIM ONLY |
| CAT-04 | Four digital inputs; nominal 12 V; 0–3 V OFF and 9–15 V ON | Input protection, reference, thresholds, hysteresis and wiring conditions need controlled evidence | WEB CLAIM ONLY |
| CAT-05 | Four low-side digital outputs; maximum 12 V and maximum 600 mA | No aggregate simultaneous current, thermal derating, inductive-load capability or protection behaviour inferred | WEB CLAIM ONLY |
| CAT-06 | Energy-meter interface via RS-485; 9.6–115.2 kbps | Protocol profile, supported meter list, bus topology and isolation remain unverified | WEB CLAIM ONLY |
| CAT-07 | RFID interface via RS-485; 9.6–115.2 kbps | Reader compatibility, security, bus sharing and power budget remain unverified | WEB CLAIM ONLY |
| CAT-08 | Residual-current detection interface; sensor supply 12 V DC | No RCD function, detection threshold, trip time, self-test or safety classification approved | WEB CLAIM ONLY |
| CAT-09 | Temperature monitoring for Pt1000/PTC | Sensor variants, wiring, thresholds, diagnostics and fail-safe reaction require controlled evidence | WEB CLAIM ONLY |
| CAT-10 | Floating contactor-control contact | Contact ratings, coil suitability, suppression, feedback and switching life remain unverified | WEB CLAIM ONLY |
| CAT-11 | DIN-rail bus connector for CHARX control modular system bus | Backplane current limits and applicability to a VAZÃO distribution architecture are not established by this claim | WEB CLAIM ONLY |

**Important:** values for individual outputs cannot be summed into a permitted aggregate. The 2 A standalone consumption statement cannot be treated as an auxiliary supply rating for the complete charger. The no-load figure is not a loaded operating budget. None of these claims authorizes wiring or connection of field loads.

## 5. Evidence closure actions

| ID | Action | Acceptance evidence | State |
|---|---|---|---|
| M150-01 | Obtain exact official c09 manual binary | Original bytes, official resource URL, retrieval time and file size retained | OPEN |
| M150-02 | Verify c09 published digest | Locally calculated SHA-256 matches published digest or discrepancy formally investigated | OPEN |
| M150-03 | Obtain legacy Version 09 binary if available | Original bytes and independent local SHA-256 | OPEN |
| M150-04 | Compare c09 and Version 09 | Byte-level comparison and PDF metadata/content differences documented | OPEN |
| M150-05 | Resolve revision mapping | Authoritative Phoenix Contact revision mapping or separately authorized manufacturer clarification | OPEN |
| M150-06 | Obtain connecting instructions Version 00 | Original bytes, source URL and locally verified SHA-256 | OPEN |
| M150-07 | Review controlled manual sections | Page/section references, conditions, exclusions and claim-level evidence for CAT-01..CAT-11 | OPEN |
| M150-08 | Reconcile auxiliary supply interpretation | AP-01 resolved from applicable controlled source and system load calculation | OPEN |
| M150-09 | Establish hardware/firmware applicability | Exact item, hardware revision, firmware version and supported peripheral scope evidenced | OPEN |
| M150-10 | Independent engineering review | Named reviewer disposition and recorded limitations | OPEN |

A supplier clarification may be prepared internally but must not be sent without separate authorization. No supplier contact occurred in M1.50.

## 6. Engineering disposition and safety boundaries

- SEC-1000 controller selection remains OPEN.
- M1.47 compatibility disposition remains NOT-EVALUATED / EVIDENCE-INCOMPLETE.
- AP-01 auxiliary power budget and supply interpretation remain OPEN.
- No PSU, rail, fuse, conductor, contactor, meter, RCD sensor, RFID reader, connector or peripheral is selected.
- No schematic, BOM, wiring schedule, firmware baseline or safety function is released.
- No electrical, laboratory, firmware, field or conformity test is claimed.
- Local safety functions remain independent of cloud, CPMS and commercial peripherals.
- No output may be energized on the basis of catalog statements alone.

## 7. Next controlled step

The next acquisition attempt requires a mechanism that exposes the actual manufacturer download resource URL or a direct manufacturer-provided file transfer. If that cannot be obtained without guessing, the next safe action is a separately authorized technical clarification request to Phoenix Contact asking for:
1. the canonical current manual binary for item 1139034 and firmware 1.9.1;
2. the relationship between c09 and Version 09, including why the filenames, sizes and published digests differ;
3. the current connecting-instructions binary and its applicable hardware revisions;
4. the controlled limits for aggregate output loading and the 12 V supply budget.

**M1.50 disposition: official product page and catalog claims rechecked; exact document resources remained undiscoverable through the available retrieval path; no binaries acquired and no local checksums verified. Revision conflict, AP-01 and all controller approval gates remain OPEN.**
