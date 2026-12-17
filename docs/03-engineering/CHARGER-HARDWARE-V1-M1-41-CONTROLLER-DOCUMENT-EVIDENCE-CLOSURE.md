# VAZÃO EVSE Charger Hardware V1 — Controller Document Evidence Closure (M1.41)

**Status:** SOURCE RECHECK COMPLETED / PDF BINARY CUSTODY NOT CLOSED / AP-01 OPEN  
**Date:** 2026-11-29  
**Scope:** Phoenix Contact CHARX SEC-1000, item 1139034, published controller supply claims and manual-source traceability  
**Parent:** M1.34 Controlled Document Evidence Intake; M1.37 Manual Retrieval and Verification Log; M1.38 Official Manual Source Verification; M1.39; M1.40

## 1. Purpose

M1.41 rechecks official manufacturer product/download sources and records the evidence boundary for the controller supply specification. It does not select a controller, PSU, rail, wiring topology, protection or component.

## 2. Official source register

| Evidence ID | Source | Current observation | Evidence level / limitation |
|---|---|---|---|
| M141-S01 | Phoenix Contact SEC-1000 product page, item 1139034 (PT-PT) | Product page identifies controller and compatible interfaces; source is manufacturer-hosted | Official page, online content; page capture/archive not stored locally |
| M141-S02 | Phoenix Contact SEC-1000 product download page (regional official product page) | Lists `um_en_charx_sec_109999_en_09.pdf`, 22.7 MB, English, Version 09, firmware 1.9.1; manufacturer-published SHA-256 `753e7579ab961b85245c4b9cde7a1d4e2741cec7205616fa3d370bfeec0eae7a` | Official listing; the PDF itself has not been downloaded or hash-verified in this work |
| M141-S03 | Phoenix Contact product technical data, SEC-1000 1139034 | 12 V DC ±5%, range 11.4–12.6 V; max 2 A standalone; <50 mA no-load without external loads | Official product catalog statement; does not replace manual applicability/revision verification |
| M141-S04 | Phoenix Contact hardware-wiring help page, CHARX SEC controller family | Previously retrieved statement +12 V DC ±0.6 V | Official help content, model/revision applicability to SEC-1000 item 1139034 not resolved |
| M141-S05 | Phoenix Contact SEC-1000 product download section | Identifies connecting instructions and product-specific downloads; connecting-instruction SHA-256 listing recorded in source page | Official listing; binary not downloaded/verified in this milestone |

## 3. Source URLs

- Official SEC-1000 PT-PT product page: https://www.phoenixcontact.com/pt-pt/produtos/ac-charging-controller-charx-sec-1000-1139034
- Official SEC-1000 manufacturer download/product page (regional listing): https://www.phoenixcontact.com/fr-be/produits/automate-de-charge-ac-charx-sec-1000-1139034
- Official CHARX help/manual landing page (previous evidence): https://www.phoenixcontact.com/charx-help/_general/User_Manual.htm
- Official controller wiring help content (previous evidence): https://www.phoenixcontact.com/charx-help/ctrl/ac/um/Section04/Sec_4_en.htm (section locator is subject to portal navigation; confirm exact page when downloading the controlled manual)

## 4. Document identity and custody

| Field | Current record | Closure state |
|---|---|---|
| Product | CHARX SEC-1000 | Identified |
| Order number | 1139034 | Identified from official page |
| Manual filename | `um_en_charx_sec_109999_en_09.pdf` | Official listing identified |
| Manual file size | 22.7 MB | Official listing |
| Download version | 09 | Official listing |
| Firmware associated by listing | 1.9.1 | Official listing |
| Manufacturer-published checksum | `753e7579ab961b85245c4b9cde7a1d4e2741cec7205616fa3d370bfeec0eae7a` | Expected checksum only |
| Local file obtained | NO | OPEN |
| Local SHA-256 calculated | NO | OPEN |
| PDF internal title/date/revision checked | NO | OPEN |
| Product/revision applicability checked inside manual | NO | OPEN |
| Errata / supersession checked | NO | OPEN |
| Controlled copy archived in repository or evidence vault | NO | OPEN |

No claim is made that the listed checksum matches a local file. No binary has been archived.

## 5. Supply-range claim reconciliation

| Source statement | Published value | Applicability / status |
|---|---|---|
| SEC-1000 product catalog page, item 1139034 | 12 V DC ±5%; 11.4–12.6 V | Official product-specific catalog statement |
| CHARX hardware-wiring help previously retrieved | +12 V DC ±0.6 V | Official family help statement; exact model/manual revision applicability remains unresolved |
| M1.38 download listing | Manual Version 09, firmware 1.9.1; manufacturer SHA-256 listed | Binary and internal revision still unverified |

These values are not identical. M1.41 does not assume the tighter range is controlling, nor that the two statements refer to identical hardware/revision conditions. Resolution requires the exact manual binary and applicability inspection, or a formal manufacturer clarification. No rail voltage tolerance is approved from this evidence alone.

## 6. Bounded interpretation of catalog values

- The published **2 A maximum standalone** is a product catalog figure. It is not a calculated system budget, and it must not be extrapolated to multiple controllers or external modules without the exact supported topology and consumption data.
- The published **<50 mA no-load** figure explicitly excludes external loads; it cannot represent the installed charger configuration.
- The **600 mA maximum per low-side output** catalog statement is not proof of total simultaneous output capability, aggregate thermal capacity or suitability to drive any particular coil/load.
- Backplane nominal **6 A** (recorded in prior manufacturer architecture research) applies only to the named CHARX backplane. It is not a VAZÃO EVSE rail rating.
- None of these catalog claims establishes a suitable PSU, branch protection, conductor, rail, distribution topology or safety architecture for VAZÃO EVSE.

## 7. Retrieval actions and honest outcome

Actions completed in this milestone:
1. Rechecked the official manufacturer SEC-1000 product page and its technical data.
2. Rechecked the official regional product download listing for the exact manual filename, version, file size and manufacturer checksum.
3. Re-recorded the mismatch between the product catalog supply range and previously retrieved family wiring-help statement.
4. Defined the required controlled-document intake and closure evidence.

Not completed:
- Direct download of the 22.7 MB manual binary.
- Local SHA-256 calculation and checksum match.
- Inspection of PDF metadata/internal title, revision, date, pages and SEC-1000 applicability.
- Manufacturer clarification or contact.
- Engineering review or rail selection.

The manual download was not attempted via a physical/browser download in this milestone; therefore this is a source recheck and closure record, not a successful retrieval report.

## 8. AP-01 closure gate

AP-01 remains **OPEN — CONTROLLED MANUAL BINARY NOT IN CUSTODY; SUPPLY-RANGE APPLICABILITY UNRESOLVED**.

Required next evidence:
1. Acquire the official `um_en_charx_sec_109999_en_09.pdf` from the official product download.
2. Calculate local SHA-256 and compare character-for-character with manufacturer listing.
3. Inspect the PDF title, publication/version/revision, firmware context and model applicability.
4. Capture relevant supply specification pages and any corrections/errata.
5. Reconcile the 12 V ±0.6 V and 12 V ±5% statements, or request formal manufacturer clarification if the controlled manual does not resolve them.
6. Review evidence independently and update AP-01 only with verified facts.

## 9. Design disposition

| Item | M1.41 result |
|---|---|
| Official product catalog supply claim | Reconfirmed online |
| Exact SEC-1000 manual listing | Reconfirmed online |
| Expected manufacturer checksum | Reconfirmed online; not locally verified |
| Controlled binary custody | OPEN |
| Internal revision/applicability | OPEN |
| Supply-range discrepancy | OPEN |
| Controller selection | NOT APPROVED |
| PSU/rail/protection/conductor selection | NOT SELECTED |
| Schematic/BOM release | NOT AUTHORISED |
| Physical test or energisation | NOT PERFORMED / NOT CLAIMED |

## 10. Next milestone

M1.42 should focus on the exact official manual binary retrieval and verification. If the official download cannot be obtained, record the actual attempted method and result (including HTTP/browser error if available), then continue with other controller/peripheral evidence without closing AP-01 or making an electrical selection.

No supplier contact, procurement, physical testing, mains energisation, certification or compliance approval is claimed.
