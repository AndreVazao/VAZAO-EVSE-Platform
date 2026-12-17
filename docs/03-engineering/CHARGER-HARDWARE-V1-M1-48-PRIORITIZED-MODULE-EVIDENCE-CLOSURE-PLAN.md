# VAZÃO EVSE Charger Hardware V1 — Prioritized Module Evidence-Closure Plan (M1.48)

**Status:** EVIDENCE-PLANNING BASELINE / ENGINEERING APPROVAL OPEN  
**Date:** 2026-12-04  
**Parent:** M1.47 Variant and Module Compatibility Catalogue Contract; M1.41–M1.42 controller document evidence; M1.33 auxiliary power budget  
**Scope:** AC charger family only — Wallbox, Pedestal Single/Dual/Quad and MultiStation  
**Decision boundary:** This plan prioritizes evidence work. It does not select, approve, purchase, wire, energize or declare compatible any component or module. No supplier contact is recorded or authorized by this milestone.

## 1. Purpose and operating rules

M1.48 converts the open evidence gaps already recorded in M1.30–M1.47 into an ordered, claim-level closure queue. It is intended to make the next engineering actions measurable and auditable.

Rules:

1. A manufacturer catalogue statement is a lead, not a complete integration approval.
2. Evidence is assessed per claim and exact model/revision/firmware, not per product family name.
3. Manufacturer-published checksum and locally calculated checksum are separate fields. A published digest is not proof that the corresponding binary is in project custody.
4. A PDF filename, version label, portal revision, product page and manual applicability are distinct facts; apparent conflicts remain open until reconciled.
5. No current, voltage, output, isolation, protection, thermal or environmental value is transferred into a design limit unless its source, conditions and applicability are controlled and reviewed.
6. No candidate can become APPROVED merely because its documentation is acquired. M1.47 gates E0–E6 still apply.
7. No supplier has been contacted as part of M1.48. No document binary is claimed acquired or locally hashed unless a verifiable repository record is added.

## 2. Priority model

| Priority | Meaning | Work order |
|---|---|---|
| P0 — design blocker | Evidence gap blocks a core controller/auxiliary-domain decision or could affect multiple output cells | Resolve before architecture, power-budget or controller integration decisions |
| P1 — integration candidate | A named candidate exists in prior engineering records, but exact applicability or integration evidence is incomplete | Close after P0 evidence, before assigning interfaces or module compatibility |
| P2 — optional/future | Optional feature or deployment module with no immediate V1 baseline dependency | Defer until requirements and variant demand justify evaluation |

Priority is a work-sequencing label only. It is not a risk rating, design approval or indication of product suitability.

## 3. Candidate evidence queue

### ECP-01 — Phoenix Contact CHARX SEC-1000, item 1139034

**Priority:** P0 — design blocker  
**Functional role in prior records:** EVSE controller candidate; catalog review only.  
**Current disposition:** RECOGNIZED / NOT ASSESSED FOR VAZÃO INTEGRATION. Not selected.

| Field | Current record |
|---|---|
| Exact identity | Phoenix Contact CHARX SEC-1000, item 1139034 |
| Existing source class | MANUFACTURER-WEB-CLAIM; official manufacturer download listing identified in M1.38 |
| Product page | https://www.phoenixcontact.com/pt-pt/produtos/ac-charging-controller-charx-sec-1000-1139034 |
| Manual candidate | `um_en_charx_sec_109999_en_09.pdf` |
| Manual listing | 22.7 MB; PDF Version 09; firmware 1.9.1 stated in prior source record |
| Manufacturer-published SHA-256 | `753e7579ab961b85245c4b9cde7a1d4e2741cec7205616fa3d370bfeec0eae7` |
| Local binary custody | NOT VERIFIED — original binary not acquired into controlled project evidence |
| Local SHA-256 | NOT RUN |
| Revision discrepancy | Manufacturer portal listing Revision 06 versus PDF filename/document Version 09; applicability unresolved |
| Hardware revision applicability | Exact shipped hardware revision and applicability range NOT ESTABLISHED |
| Firmware applicability | Manual references firmware 1.9.1; applicability to intended VAZÃO baseline NOT REVIEWED |
| Owner / reviewer | Engineering owner: TBD; independent reviewer: TBD |
| M1.47 gate | E0 partial; E1/E2/E3/E4/E5/E6 OPEN |

**Bounded catalogue claims already recorded (not design allowances):**
- Supply: 12 V DC ±5% (catalog range 11.4–12.6 V).
- Maximum current consumption: 2 A, stated for stand-alone operation.
- No-load consumption: less than 50 mA, with external loads excluded.
- Four digital inputs.
- Four low-side digital outputs, catalog maximum 600 mA each.

**Interpretation constraints:**
- The 2 A statement is not a complete auxiliary budget, load profile, inrush value or proof of simultaneous peripheral capacity.
- The less-than-50 mA statement explicitly excludes external loads and is not a complete installed-system standby figure.
- 600 mA per output does not establish aggregate simultaneous output capacity, derating, protection, load type or inductive-load suitability.
- Do not multiply 4 × 600 mA or assign external loads from that statement.
- A catalog supply range does not establish rail design, transient tolerance, brownout behavior or PSU sizing.

**Specific closure actions:**
1. Acquire the exact official manual binary through a controlled and documented source; preserve the original bytes read-only.
2. Calculate local SHA-256 and compare byte-for-byte digest with the manufacturer-published digest above. Record tool, timestamp, file size and result.
3. Preserve the official listing evidence and reconcile portal Revision 06 versus PDF Version 09. Obtain a manufacturer clarification only through a separately authorized action if documentary evidence cannot resolve it; do not imply contact has occurred.
4. Establish applicability to exact item 1139034 hardware revision(s), firmware 1.9.1 and intended operating configuration.
5. Extract claim-level page/section references for supply conditions, operating profiles, peripheral loads, digital input/output electrical limits, aggregate limits, protection, derating, fault behavior, contactor interface, meter/RFID interfaces, RCD sensor interface, thermal inputs, vehicle interface and environmental limits.
6. Reconcile the separate help-document statement of +12 V ±0.6 V with the catalog's 12 V ±5% range; determine scope and precedence rather than choosing one.
7. Keep the nominal 6 A CHARX DIN-rail/backplane statement confined to that manufacturer's CHARX rail/backplane context. It is not an EVSE auxiliary rail rating.
8. Update M1.33 auxiliary inventory only after claim-level applicability and load inclusion/exclusion have been reviewed.

**Acceptance criteria:** Original binary present in controlled evidence storage; local SHA-256 matches the published digest or discrepancy formally resolved; revision and applicability recorded; each material claim has page/section citation and limitations; independent engineering review recorded; AP-01 disposition updated without inventing loads or rail ratings.

### ECP-02 — Phoenix Contact CHARX EM-CP-PP-ETH, item 2902802

**Priority:** P1 — integration candidate  
**Functional role in prior records:** Communication/interface peripheral candidate; not selected.

| Field | Current record |
|---|---|
| Exact identity | Phoenix Contact CHARX EM-CP-PP-ETH, item 2902802 |
| Existing source class | MANUFACTURER-WEB-CLAIM / catalog-level evidence |
| Product page | https://www.phoenixcontact.com/ |
| Catalog claims recorded | Maximum 40 mA; less than 1 W no-load; Ethernet Modbus/TCP and RS-485 |
| Controlled manual | NOT IDENTIFIED/ACQUIRED in current evidence record |
| Local binary custody / SHA-256 | NOT VERIFIED / NOT RUN |
| Hardware and firmware applicability | OPEN |
| Owner / reviewer | Engineering owner: TBD; independent reviewer: TBD |
| M1.47 gate | E0 partial; E1–E6 OPEN |

**Closure actions:**
1. Locate and record the exact official manufacturer product page and controlled installation/interface manual for item 2902802; replace the generic landing-page reference above with the exact source URL before claiming source closure.
2. Capture exact document identifier, revision/version, publication date, retrieval date, binary size and manufacturer digest where published.
3. Acquire the original binary, preserve custody and calculate local SHA-256.
4. Verify the 40 mA and less-than-1 W statements, including operating state, supply conditions, measurement conditions and whether external loads are excluded.
5. Verify Ethernet/Modbus TCP and RS-485 interface behavior, isolation, connector/pinout, topology, termination, addressing, configuration, firmware dependencies and fault behavior from the controlled manual. No interface pinout or electrical rating is inferred here.
6. Assess whether it is a charger-shared, cell-local or site-level resource for each proposed variant; review common-cause and loss-of-communications behavior.
7. Keep communications and CPMS availability outside the local safety dependency chain.

**Acceptance criteria:** Exact official source and controlled binary are identified; local integrity check is recorded; exact model/revision/firmware applicability is bounded; catalog claims are supported by manual sections; interface and fault-domain review is recorded. No compatibility approval until M1.47 E6.

## 4. Cross-candidate evidence record requirements

Every claim row added to the future module catalogue must carry these fields. Blank values must remain explicitly OPEN or UNKNOWN; they must not be silently inferred.

| Field | Required content |
|---|---|
| Candidate and claim ID | Stable ID, exact manufacturer/model and one atomic claim |
| Source class | M1.47 evidence class; do not upgrade a web claim to controlled evidence |
| Source identity | Manufacturer, exact URL, document title/ID, version/revision and publication date |
| Retrieval and custody | Retrieval date/actor, original filename, byte size, storage location, read-only status |
| Integrity | Manufacturer-published digest and algorithm; independently calculated local digest and algorithm; comparison result |
| Applicability | Exact part number, hardware revision, firmware, accessory/configuration and intended VAZÃO role |
| Claim boundary | Exact statement, operating conditions, exclusions, page/section and interpretation limits |
| Conflict register | Conflicting source/version/value, affected claims, resolution evidence or OPEN state |
| Integration scope | Charger variant, output-cell/shared/site level, dependencies and exclusions |
| Required review | Engineering owner role, independent reviewer role, review record and date |
| M1.47 gate | E0–E6 state, evidence links and reason for every open gate |
| Disposition | OPEN / EVIDENCE-INCOMPLETE / CONFLICTED / NOT-EVALUATED etc.; no inferred APPROVED state |

## 5. Evidence closure workflow

1. **Register:** Confirm the candidate already exists in an approved engineering record; create claim IDs without changing component-selection status.
2. **Locate:** Identify the exact manufacturer source and distinguish product page, catalog, manual, installation instructions, declaration and errata.
3. **Acquire:** Preserve the original binary and source metadata. A web listing alone is not binary custody.
4. **Verify integrity:** Calculate local digest independently and compare only against the manufacturer's published digest for the exact file.
5. **Establish applicability:** Resolve exact part number, hardware revision, firmware, accessories and intended use.
6. **Extract:** Record claim-level page/section references, operating conditions and exclusions.
7. **Reconcile:** Keep discrepancies visible until resolved by authoritative evidence; never select the convenient value.
8. **Review integration:** Map to charger variant/output-cell/shared/site scope and assess dependencies, failure domains and local safety independence.
9. **Verify:** Define controlled internal verification only after documentary limits and safe test method are reviewed. No tests are claimed by this plan.
10. **Approve:** Apply M1.47 E0–E6 and obtain accountable approval for the exact rule scope. Evidence acquisition alone never grants compatibility or release approval.

## 6. Prioritization and exit criteria

| Order | Work package | Exit criterion | Blocks |
|---|---|---|---|
| 1 | ECP-01 SEC-1000 binary custody and revision/applicability reconciliation | Exact controlled manual and revision scope verified; material claims indexed | AP-01, controller/auxiliary architecture decisions |
| 2 | ECP-01 supply, consumption and I/O claim closure | Operating conditions, external-load exclusions and aggregate limits independently reviewed | Auxiliary power budget and interface allocation |
| 3 | ECP-01 contactor, meter, RFID, RCD, thermal and vehicle interfaces | Claim-level limits and exact applicability reviewed; no peripheral compatibility inferred | Controller integration and output-cell interfaces |
| 4 | ECP-02 exact source/manual and binary custody | Official product source/manual and integrity evidence recorded | Communication module evaluation |
| 5 | ECP-02 interface and fault-domain review | Electrical/protocol constraints and variant scope supported by controlled evidence | Shared communications/module catalogue rule |
| 6 | Catalogue population and independent approval | M1.47 E0–E6 evidence complete for one exact rule | Any future compatibility approval |

No schematic, BOM, wiring schedule, PSU, rail, fuse, conductor, contactor, meter, RCD, connector, peripheral or controller selection is authorized by these exit criteria.

## 7. Ownership and authorization

- **Engineering owner:** TBD — must be assigned by the project before evidence review is treated as accountable.
- **Independent technical reviewer:** TBD — must be distinct from the evidence author for material integration claims.
- **Product/release approver:** TBD — role and authority must be defined under M1.47.
- **Supplier contact:** NOT PERFORMED. Any outreach or request for clarification requires a separate explicit authorization and must be logged with date, recipient role, exact question and response evidence.
- **Testing:** NOT PERFORMED by M1.48. Test procedures and execution evidence require separate controlled work.
- **Safety/conformity review:** NOT CLOSED. Component evidence does not establish assembled EVSE conformity.

## 8. Current disposition and non-decisions

- SEC-1000 remains a named controller candidate with incomplete controlled evidence; not selected or approved.
- EM-CP-PP-ETH remains a named communication/interface candidate with incomplete controlled evidence; not selected or approved.
- No other module candidate is added by inference. Existing protection, contactor, metering, RCD, RFID and auxiliary architecture records remain requirements/evidence work, not approved products.
- AP-01 remains OPEN.
- No supplier was contacted, no manual binary was acquired by this milestone, no local checksum was run, and no internal or physical test was executed.
- No electrical rating, interface pinout, isolation boundary, cable size, protective device, power rail or safety function is approved.

## 9. Next milestone

M1.49 should execute the first evidence-custody action for ECP-01 only if the official binary can be obtained and retained with verifiable provenance. If acquisition is not possible, it should record the precise blocker and prepare a controlled clarification request for separate authorization. It must not bypass the revision conflict or treat a manufacturer checksum as a local verification result.

**M1.48 disposition: prioritized evidence-closure plan established. Component selection and compatibility approval remain OPEN.**
