# VAZÃO EVSE AC Chargers — CHARX SEC-1000 Official Manual Custody and Revision Reconciliation (M1.56)

**Status:** OFFICIAL SOURCE METADATA RECHECKED / PDF NOT ACQUIRED / LOCAL SHA-256 NOT CALCULATED / REVISION CONFLICT OPEN  
**Date:** 2026-12-25  
**Product under evidence review:** Phoenix Contact CHARX SEC-1000, item 1139034  
**Scope:** Official-manufacturer source identity and binary-custody attempt only  
**Baseline:** M1.38 Official Manual Source Verification; M1.49 SEC-1000 Manual Source Reconciliation; M1.50 SEC-1000 Binary Custody Attempt and Catalog Claims Register

> **Disposition:** The official Phoenix Contact product page and manual portal were rechecked. The current product-page HTML exposes a c09 manual listing, while the official manual portal continues to identify Revision 06. The historical M1.38 record contains an earlier Version 09 listing and publisher digest. The PDF bytes were not acquired in this work; therefore no local digest, PDF page count, internal revision, or binary-level resolution is claimed. All custody and engineering gates remain OPEN.

## 1. Purpose and strict scope

This milestone attempts to establish controlled custody of the official CHARX SEC manual for item 1139034 and to reconcile the public revision/version labels without guessing.

This is source-document work only. It does not select or approve the SEC-1000 controller and does not change any charger product envelope, electrical design, auxiliary budget, protection, isolation, wiring, firmware or safety decision.

The three owner-controlled charger-envelope questions remain untouched:
1. Whether the legacy Single 22 kW product remains as a separate SKU.
2. Dual phase/voltage.
3. Simultaneous nominal output powers and the applicable supply conditions.

## 2. Official source identities rechecked on 2026-12-25

### 2.1 Official product page — item 1139034

Exact official product-page URL inspected:

https://www.phoenixcontact.com/fr-be/produits/automate-de-charge-ac-charx-sec-1000-1139034

The live page source was fetched on 2026-12-25. Its current download-table HTML identifies:

| Field | Current page observation |
|---|---|
| Product | CHARX SEC-1000 |
| Item number | 1139034 |
| Manual filename | `um_en_charx_sec_109999_en_c09.pdf` |
| Manufacturer-listed size | 22.9 MB (displayed as 22,9 MB) |
| Manufacturer-listed version | c09 |
| Description | UM EN CHARX SEC; CHARX control modular; installing and starting up the charging controller with firmware version 1.9.1 |
| Manufacturer-published SHA-256 | `89b650bbad08892021dd4434f03788cb1f6b21f023bb449ea16e8d57b57b143c` |

This is metadata from the official product-page HTML. It is not evidence that the PDF was downloaded, that the local file matches the publisher digest, or that c09 is identical to the earlier Version 09 binary.

### 2.2 Official manual portal

Exact official portal URL inspected:

https://www.phoenixcontact.com/charx-help/_general/User_Manual.htm

The portal identifies:

- Document family: UM EN CHARX SEC.
- Printed/listed revision: **Revision 06**.
- Firmware version: **1.9.1**.
- Applicability table explicitly includes **CHARX SEC-1000**, item **1139034**.
- Portal published/reviewed date displayed: 2026-06-29.

This is direct official portal metadata. The PDF itself was not available for inspection in this attempt.

### 2.3 Historical official Version 09 listing retained in M1.38

M1.38 records a prior official product-download listing:

| Field | Historical M1.38 record |
|---|---|
| Filename | `um_en_charx_sec_109999_en_09.pdf` |
| Manufacturer-listed version | 09 |
| Manufacturer-listed size | 22.7 MB |
| Description | UM EN CHARX SEC; CHARX control modular; firmware 1.9.1 |
| Manufacturer-published SHA-256 | `753e7579ab961b85245c4b9cde7a1d4e2741cec7205616fa3d370bfeec0eae7` |
| Original source record | M1.38, blob preserved in repository history |

The Version 09 filename, size and digest are retained as historical publisher metadata from M1.38. The current live page source inspected on 2026-12-25 instead exposes c09 and a different publisher digest.

## 3. Official-source discrepancy assessment

| Evidence source | Label | Firmware | Filename | Listed size | Publisher digest |
|---|---|---|---|---:|---|
| Official manual portal | Revision 06 | 1.9.1 | Not exposed in portal result | Not exposed | Not exposed |
| Historical product-page listing recorded by M1.38 | Version 09 | 1.9.1 | `um_en_charx_sec_109999_en_09.pdf` | 22.7 MB | `753e7579ab961b85245c4b9cde7a1d4e2741cec7205616fa3d370bfeec0eae7` |
| Current product-page HTML inspected 2026-12-25 | c09 | 1.9.1 | `um_en_charx_sec_109999_en_c09.pdf` | 22.9 MB | `89b650bbad08892021dd4434f03788cb1f6b21f023bb449ea16e8d57b57b143c` |

**Finding:** the manufacturer portal and product-download metadata continue to expose different document labels. The product page's current c09 listing is also distinct from the earlier Version 09 record in filename, displayed size and publisher digest.

No evidence currently establishes whether:
- Revision 06 is an internal revision label for a document whose download packaging uses Version 09/c09;
- Version 09 and c09 are different binaries or different regional/package revisions;
- one file supersedes another;
- the portal entry and either download file have identical page content.

Therefore the discrepancy is **NOT RESOLVED**. Do not normalize the labels, choose a preferred revision, or declare supersession without inspecting the exact PDF binaries and their internal revision histories or obtaining authoritative Phoenix Contact clarification.

## 4. Binary acquisition attempt and result

The official product page was inspected directly and its live HTML was extracted. The download control is rendered as a client-side button; the fetched HTML did not expose a direct PDF `href` or downloadable file URL.

A browser session was then requested to open the official product page, expand Downloads and extract the exact download target. The browser service rejected the run before navigation with:

```text
insufficient_credits
Your Browser Use project has insufficient credits.
```

The public page extraction service returned the product-page HTML and metadata, not the PDF binary. No direct file URL was exposed by that extraction.

**Acquisition result: FAILED / NOT COMPLETED.**

This record does not claim:
- that the Version 09 PDF was downloaded;
- that the current c09 PDF was downloaded;
- that any PDF bytes were received or stored;
- that any local SHA-256 command was run;
- that the publisher checksum was matched or mismatched.

No third-party manual mirror, Scribd copy, manual-hosting site or non-manufacturer file was used as evidence.

## 5. Custody data — explicit unknowns

| Required custody field | Result on 2026-12-25 |
|---|---|
| Exact official product-page URL | Recorded in §2.1 |
| Exact official manual-portal URL | Recorded in §2.2 |
| Exact direct PDF download URL | NOT EXPOSED by fetched HTML; not guessed |
| Acquisition timestamp | No binary acquisition occurred |
| PDF filename acquired | NONE |
| Local file size | NOT AVAILABLE |
| PDF page count | NOT AVAILABLE — no PDF bytes |
| Printed revision/version from PDF cover | NOT INSPECTED |
| Internal PDF metadata / document number | NOT INSPECTED |
| Firmware applicability printed inside PDF | NOT INSPECTED; official page/portal metadata says 1.9.1 |
| Local SHA-256 | NOT CALCULATED |
| Historical Version 09 publisher SHA-256 | `753e7579ab961b85245c4b9cde7a1d4e2741cec7205616fa3d370bfeec0eae7` |
| Current c09 publisher SHA-256 | `89b650bbad08892021dd4434f03788cb1f6b21f023bb449ea16e8d57b57b143c` |
| SHA-256 comparison result | NOT PERFORMED |
| Controlled archive path | NONE — no binary acquired |

Publisher-published checksums must remain distinct from a locally calculated digest. Neither publisher checksum is represented as locally verified.

## 6. Required next evidence to close custody

1. Obtain the exact official PDF from the manufacturer product page or a manufacturer-confirmed direct URL. Do not reconstruct a URL from a filename.
2. Preserve the original bytes without modification and record the actual UTC retrieval timestamp.
3. Record the exact filename, actual byte count and PDF page count.
4. Calculate SHA-256 locally and compare only against the publisher checksum corresponding to that exact downloaded file.
5. Inspect the PDF cover, title page, internal document number, revision history, publication date, product applicability table and firmware version.
6. If both Version 09 and c09 remain available from official sources, acquire and hash both separately; compare the documents without overwriting either record.
7. Reconcile Revision 06 / Version 09 / c09 only from the internal document evidence or a written Phoenix Contact clarification tied to the exact document identity.
8. Preserve the binary in controlled evidence custody outside this repository. Do not commit the manufacturer PDF to Git.

## 7. Gate disposition

| Gate | Description | State |
|---|---|---|
| M38-01 | Acquire exact official manual binary | OPEN — acquisition not completed |
| M38-02 | Calculate local SHA-256 and compare publisher checksum | OPEN — not performed |
| M38-03 | Inspect internal revision/date and reconcile Revision 06 / Version 09 / c09 | OPEN — PDF not inspected |
| M38-04 | Confirm item 1139034 and firmware applicability from PDF itself | OPEN — portal metadata only |
| M38-05 | Preserve binary and provenance in controlled archive | OPEN — no binary acquired |
| M38-06 | Produce page-referenced technical claims matrix | OPEN — no PDF pages inspected |
| M38-07 | Independent technical review and discrepancy closure | OPEN |

No verification scenario is claimed as executed. Any previously proposed custody or technical scenarios remain **NOT RUN** until actual binary evidence and repeatable results are available.

## 8. Engineering boundary and final disposition

- No EVSE controller is selected or approved.
- Closing document custody in a future step will not select or approve the SEC-1000.
- AP-01 and all M1.54 auxiliary budget gates remain OPEN.
- No numerical load budget or new calculation input is introduced.
- No component, PSU, rail, fuse, conductor, protection device, actuator, meter, sensor or peripheral is selected.
- No schematic, PCB, BOM, firmware, ratings, isolation or safety design was changed.
- No implementation, hardware test, laboratory test, mains energisation, conformity assessment, certification or product readiness is claimed.
- The Single 22 kW SKU question, Dual phase/voltage and simultaneous output-power decisions remain owner-controlled and untouched.

**M1.56 disposition:** official source metadata rechecked; binary custody not achieved; local SHA-256 not calculated; Revision 06 / Version 09 / c09 discrepancy remains OPEN. This milestone records the failed acquisition attempt and the exact evidence needed to continue. It does not approve a controller or close an engineering gate.
