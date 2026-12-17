# VAZÃO EVSE Charger Hardware V1 — Variant and Module Compatibility Catalogue Contract (M1.47)

**Status:** CATALOGUE SCHEMA / VALIDATION POLICY PROPOSAL / APPROVAL OPEN  
**Date:** 2026-12-02  
**Parent:** M1.46 Configuration Identity and Module Inventory Contract; M1.45 Requirements Traceability; M1.44 Variant Feature Allocation  
**Scope:** AC charger family only — Wallbox, Pedestal Single/Dual/Quad and MultiStation  
**Safety note:** This document defines a controlled catalogue structure and decision policy. It does not assert that any specific component, module, firmware, wiring arrangement or product combination is approved. It does not select electrical interfaces or change ownership of local safety functions.

## 1. Purpose

M1.47 defines how the VAZÃO EVSE engineering baseline will describe and evaluate compatibility between:
- product families and variants;
- output-cell roles and module classes;
- exact module manufacturer/model/hardware revisions;
- module firmware and configuration versions;
- charger firmware/software releases;
- dependencies, exclusions and deployment constraints;
- site-level coordination roles where applicable.

M1.47 is a schema and decision-table proposal, not a populated approved compatibility list. A catalogue entry is usable for a release decision only when it has traceable evidence, a defined scope, an accountable review and an explicit approval state.

The catalogue must distinguish:
1. identity recognition — what the item claims to be;
2. evidence sufficiency — what authoritative evidence supports the claim;
3. compatibility — whether the exact combination is supported for a stated scope;
4. release approval — whether that combination is authorized for a defined product/release.

These are separate decisions. Recognition is not compatibility, compatibility is not safety approval, and neither is authorization to energize or deploy a product.

## 2. Catalogue entity model

| Entity | Required logical identity | Purpose |
|---|---|---|
| Product family | `product_family_id` | Controlled VAZÃO charger family |
| Product variant | `variant_id` | Exact functional/commercial variant |
| Output-cell profile | `output_cell_profile_id` | Required functional role and constraints for an output cell |
| Module type | `module_type_id` | Functional module class, not a specific product |
| Module product | `module_product_id` | Manufacturer + exact model/part number |
| Module hardware revision | `module_hw_revision_id` | Exact revision or explicitly bounded revision range |
| Module firmware profile | `module_fw_profile_id` | Supported firmware identity/range, when applicable |
| Charger software release | `charger_software_release_id` | Exact charger firmware/software build or approved release |
| Compatibility rule | `compatibility_rule_id` | Evaluated relationship between exact entities |
| Evidence record | `evidence_id` | Controlled source supporting a specific claim |
| Approval record | `approval_id` | Accountable decision and scope |

No entry may use a family-level marketing name as a substitute for an exact manufacturer model/revision when compatibility depends on the latter. Wildcards or ranges must be explicit, bounded and justified.

## 3. Catalogue record structure

### 3.1 Module product identity

Mandatory fields:
- `module_product_id`;
- `module_type_id`;
- manufacturer legal/brand identity as stated by source;
- exact manufacturer model/part number;
- identity source and capture date;
- record revision and catalogue schema version;
- recognition status (verified identity, provisional identity, unresolved identity).

Conditional fields:
- hardware revision(s);
- serial/lot applicability;
- firmware identity and supported range;
- lifecycle/availability status;
- datasheet, manual, declaration and errata references.

If the exact hardware revision cannot be determined, the entry must state that limitation. It must not silently expand an unverified revision into all revisions of the model.

### 3.2 Compatibility rule

Each rule must contain:
- `compatibility_rule_id` and rule revision;
- subject and target entity IDs with exact scope;
- relationship type (required-with, compatible-with, excludes, depends-on, replaces, supersedes, constrained-by);
- applicable charger family/variant/output-cell profile;
- exact hardware and firmware revision scope;
- prerequisites and dependency rules;
- exclusions and known limitations;
- environmental/installation constraints where evidenced;
- evidence references supporting each material claim;
- evidence sufficiency assessment;
- engineering review status and accountable reviewer;
- approval status, approval date and applicable product/release scope;
- expiry/review trigger and supersession link, where applicable.

A rule must not combine facts from different revisions or product variants unless the source explicitly establishes that common applicability. Conflicting evidence must be retained and escalated, not resolved by selecting the most convenient source.

### 3.3 Evidence record

Every compatibility claim must reference one or more evidence records. Each record should include:
- source organization and document title;
- document identifier, revision/version and publication date, if stated;
- exact URL or controlled repository reference;
- retrieval date and retrieval actor/process;
- manufacturer checksum, if published;
- locally verified checksum and custody status, if the binary was acquired;
- relevant page/section/table/figure reference;
- exact claim supported and claim limitations;
- source class and authority assessment;
- applicability to exact model, hardware revision, firmware and variant;
- unresolved discrepancies and supersession status.

Evidence status vocabulary:
- **PRIMARY-CONTROLLED:** original manufacturer-controlled document or formal written manufacturer response, with identity/revision/custody established;
- **PRIMARY-UNVERIFIED-COPY:** manufacturer-origin document located, but local binary/revision/custody not verified;
- **MANUFACTURER-WEB-CLAIM:** manufacturer web/catalogue claim with no controlled document establishing the required detail;
- **THIRD-PARTY:** distributor, integrator, forum or other non-manufacturer source;
- **INTERNAL-TEST:** controlled VAZÃO test record with equipment, procedure, conditions and results;
- **INTERNAL-REVIEW:** engineering interpretation or analysis, not a manufacturer fact;
- **CONFLICTED:** relevant sources disagree or applicability is unresolved;
- **MISSING:** required evidence has not been obtained.

A manufacturer-published checksum is not a locally verified checksum. A document download listing is not proof that the underlying binary was acquired and checked. A catalogue description does not establish pin-level, isolation, protection or safety suitability unless it explicitly contains that information and the applicability is reviewed.

## 4. Compatibility outcome vocabulary

The evaluation engine/reporting layer shall use one of these explicit outcomes:

| Outcome | Meaning | Release interpretation |
|---|---|---|
| **APPROVED** | Exact combination is within an approved rule scope and all required evidence/reviews are current | May be used only within stated product/release scope and other independent release gates |
| **CONDITIONALLY-APPROVED** | Approved with explicit bounded conditions, restrictions and verification obligations | Use only when every condition is satisfied and recorded |
| **RECOGNIZED-NOT-ASSESSED** | Identity is recognized, but compatibility has not been assessed | Not approved for product integration |
| **EVIDENCE-INCOMPLETE** | Required source, revision, applicability or verification evidence is missing | Block approval |
| **UNKNOWN** | Identity, revision, firmware or relevant configuration is not recognized | Block approval and request controlled identification |
| **INCOMPATIBLE** | An approved rule or authoritative evidence establishes a conflict | Reject the combination for the stated scope |
| **CONFLICTED** | Sources or catalogue rules contradict one another | Block approval pending reconciliation |
| **EXPIRED** | Approval/evidence has expired or a review trigger invalidated it | Reassess before use |
| **SUPERSEDED** | A newer controlled rule replaces this rule | Do not use for new decisions; retain for history |
| **NOT-APPLICABLE** | Rule does not apply to the requested variant/function | Must not be interpreted as compatible |
| **NOT-EVALUATED** | Evaluation has not been performed | No compatibility claim |

An outcome must always be accompanied by the evaluated entity IDs, catalogue revision, rule IDs, evidence IDs, timestamp/source confidence and explanation. No global green/compatible flag may conceal an unevaluated subassembly or output cell.

## 5. Decision table

| Condition | Result | Required action |
|---|---|---|
| Exact identities match an approved rule; evidence and approvals are current; all prerequisites pass | APPROVED | Record rule/evidence and preserve scope |
| Approved rule has explicit conditions and all are verified | CONDITIONALLY-APPROVED | Record each condition and its verification evidence |
| Product/model identity is known but no compatibility rule exists | RECOGNIZED-NOT-ASSESSED | Create evidence/review task; do not integrate as approved |
| Exact hardware revision or firmware is missing and affects applicability | EVIDENCE-INCOMPLETE or UNKNOWN | Obtain exact identity and controlled evidence |
| Model/revision/firmware cannot be resolved | UNKNOWN | Quarantine catalogue decision; do not infer |
| Authoritative evidence or approved rule states the combination is not supported | INCOMPATIBLE | Reject for that scope and record basis |
| Two sources/rules disagree on a material property or applicability | CONFLICTED | Preserve both sources; escalate for resolution |
| Approval date/review trigger invalidates the rule | EXPIRED | Revalidate and reapprove |
| A later approved rule replaces an earlier rule | SUPERSEDED | Preserve historical rule and point to successor |
| Feature/module is intentionally absent and variant policy allows absence | NOT-APPLICABLE for that optional feature, with absence separately validated | Confirm variant policy and inventory state |
| Required module is absent | EVIDENCE-INCOMPLETE or configuration INCOMPATIBLE according to approved requirement | Block configuration release; raise gap |
| A catalogue rule does not cover the requested variant | NOT-APPLICABLE or NOT-EVALUATED | Do not extrapolate to another variant |

The evaluation must be conservative: if a required check cannot be completed, the result cannot be APPROVED. The exact distinction between EVIDENCE-INCOMPLETE and UNKNOWN must be retained in the diagnostic explanation.

## 6. Variant and output-cell evaluation

The catalogue must support explicit scope across the product family:

- Private Wallbox — one output, offline/private configuration.
- Managed Wallbox — one or two outputs and managed services.
- Pedestal Single — one output.
- Pedestal Dual — two output cells.
- Pedestal Quad — four output cells.
- MultiStation — multiple chargers and site-level coordination.

A compatibility rule for one variant must not automatically apply to another. A rule for a single output cell may be reused in Dual/Quad only if the rule explicitly states that the same cell profile and all relevant shared-resource constraints apply. Shared network, HMI, RFID, controller, metering or auxiliary modules require their own scope and fault-domain review; output-cell identity does not prove shared-module suitability.

For Dual/Quad/MultiStation, evaluation must be compositional:
1. evaluate each output-cell configuration;
2. evaluate charger-shared modules and dependencies;
3. evaluate interactions between output cells and shared resources;
4. evaluate site-level modules/roles where present;
5. report the overall result as the most restrictive unresolved outcome, while retaining every sub-result.

A shared module approved for one charger does not become automatically approved for a park-level deployment.

## 7. Dependency, exclusion and constraint semantics

The catalogue must express:
- mandatory dependency: component A requires component B;
- optional dependency: component A may use B but remains valid without it under a defined policy;
- mutual exclusion: A and B cannot coexist in the same declared scope;
- version constraint: exact versions or bounded compatible ranges;
- replacement/supersession: new product replaces an older one only within stated scope;
- environmental/installation constraint: bounded conditions supported by evidence;
- capacity/resource constraint: only where the underlying manufacturer and engineering evidence defines the applicable limits.

Dependencies must identify whether they apply at charger, output-cell, module-instance, site or software-release level. A dependency on a shared resource must not hide the failure impact on individual output cells.

No numerical electrical limit, pinout, isolation rating, protective characteristic, cable section or safety function may be entered from inference. Such values require exact evidence, applicability review and the relevant engineering approval.

## 8. Evidence sufficiency and approval gates

Evidence sufficiency is assessed per claim, not per document. A long manual may support one claim but not another. Reviewers must record the exact section and limitations.

Proposed gates:
- **E0 — Identity:** exact product/model and revision identified.
- **E1 — Source:** relevant authoritative source acquired or otherwise controlled and provenance recorded.
- **E2 — Applicability:** source explicitly applies to exact model/revision/firmware and intended use.
- **E3 — Claim review:** each compatibility claim is bounded and independently reviewed.
- **E4 — Integration review:** dependencies, exclusions, shared-resource and variant interactions reviewed.
- **E5 — Verification:** required internal verification has a controlled procedure and recorded result.
- **E6 — Approval:** accountable engineering/product authority approves the exact rule scope and release.

A rule may remain useful as a research lead before E6, but it must not be presented as approved. E5 does not replace formal safety assessment or conformity work. E6 does not waive product-level schematic/BOM, protection, installation, regulatory or release gates.

## 9. Rule lifecycle and change control

Rules must be append-oriented and versioned. Corrections, scope changes and new evidence create a new revision or superseding rule; they must not silently rewrite the historical basis of a previous decision.

Reassessment triggers include:
- manufacturer document revision or erratum;
- hardware or firmware revision change;
- change to charger variant/output-cell profile;
- change to wiring, connector, supply, protection or installation assumptions;
- new internal test failure or field incident;
- changed regulatory/standard interpretation;
- evidence provenance or integrity concern;
- end-of-life or withdrawal notice;
- discovery of a previously unknown dependency or exclusion.

Every rule revision must identify what changed, why, who reviewed it, which decisions are affected and whether previously commissioned units require reassessment. Historical configurations must remain reproducible against the catalogue revision used at the time.

## 10. Reporting and fail-closed data semantics

A compatibility report must show:
- charger, variant and output-cell identities;
- exact module instance/product/hardware revision/firmware;
- charger software release and configuration revision;
- catalogue and schema versions;
- evaluated rules and evidence;
- per-cell, shared-resource and site-level results;
- missing data, assumptions, conflicts and conditions;
- final outcome and accountable approval reference.

The reporting/catalogue layer is not the EVSE safety controller. It must not directly command contactors, change CP/PP state handling, bypass protection, alter safe-state logic or grant remote energization permission. Any operational response to a configuration problem belongs to separately specified and validated local control/safety requirements. Loss of catalogue connectivity must not become a dependency for local safety operation.

## 11. Verification scenarios — proposed, not executed

| ID | Scenario | Expected result/evidence |
|---|---|---|
| VT-CAT-01 | Exact approved module/revision matches a rule | APPROVED only within the rule's explicit scope |
| VT-CAT-02 | Recognized module has no compatibility rule | RECOGNIZED-NOT-ASSESSED; no approval implied |
| VT-CAT-03 | Module hardware revision is unknown | UNKNOWN or EVIDENCE-INCOMPLETE with reason |
| VT-CAT-04 | Manufacturer source revision is unresolved | CONFLICTED or EVIDENCE-INCOMPLETE; no approval |
| VT-CAT-05 | Two rules contradict one another | CONFLICTED and both rule histories retained |
| VT-CAT-06 | Optional module is absent on a variant that permits absence | NOT-APPLICABLE for that feature; base configuration evaluated separately |
| VT-CAT-07 | Mandatory module is missing | Configuration cannot be APPROVED |
| VT-CAT-08 | Single-output rule is queried for Quad without explicit scope | NOT-EVALUATED/NOT-APPLICABLE; no extrapolation |
| VT-CAT-09 | Dual/Quad shared module has no interaction/fault-domain evidence | EVIDENCE-INCOMPLETE |
| VT-CAT-10 | Rule review trigger occurs after approval | EXPIRED until reassessment |
| VT-CAT-11 | New rule supersedes a prior rule | New decisions use successor; historical evaluation remains reproducible |
| VT-CAT-12 | One output cell is incompatible but others pass | Overall result exposes failed cell; no aggregate APPROVED |
| VT-CAT-13 | Site-level manager is approved only for a specific deployment scope | Other sites/variants remain unevaluated |
| VT-CAT-14 | Catalogue service becomes unavailable | Local safety/control requirements remain independent; no cloud/catalogue safety dependency |
| VT-CAT-15 | Evidence claim references a page that does not support it | Claim fails review; evidence record corrected through a new revision |

These scenarios are definitions only. No software, bench, electrical, field or compliance tests are claimed executed.

## 12. Current evidence disposition — no compatibility approvals created

This milestone deliberately does not populate any approved module compatibility entries.

Existing controller evidence limitations remain material:
- Phoenix CHARX SEC-1000 catalog claims are not a complete controlled integration approval.
- The official SEC-1000 manual binary has not been acquired and locally checksum-verified in the prior evidence record.
- Manufacturer listing revision versus PDF version discrepancy remains unresolved.
- The published connecting-instructions checksum is not proof of local binary custody.
- Controller supply interpretation and AP-01 auxiliary power budget remain open.
- No controller, peripheral, PSU, protection device, contactor, meter, connector or module is selected by this catalogue schema.

Any candidate already mentioned in earlier milestones remains a candidate/evidence subject, not an APPROVED catalogue entry.

## 13. Open decisions and implementation gates

| Gate | Required decision/evidence | Status |
|---|---|---|
| M147-G01 | Approve catalogue entity IDs, namespace and revision semantics | OPEN |
| M147-G02 | Approve exact evidence classes and sufficiency criteria | OPEN |
| M147-G03 | Define accountable engineering/product approval roles | OPEN |
| M147-G04 | Approve variant/output-cell scope model | OPEN |
| M147-G05 | Define module taxonomy and required dependency/exclusion semantics | OPEN |
| M147-G06 | Approve outcome vocabulary and conservative aggregation policy | OPEN |
| M147-G07 | Define review/expiry triggers and impact assessment process | OPEN |
| M147-G08 | Define catalogue implementation, access and audit controls | NOT STARTED |
| M147-G09 | Populate first real compatibility entry only after evidence and review gates | NOT STARTED |
| M147-G10 | Define relationship to product release and formal safety/conformity gates | OPEN |

## 14. Relationship to previous holds

M1.47 does not close or alter:
- M1.46 identity/inventory contract approval;
- AP-01 auxiliary power evidence and supply discrepancy;
- controller selection and SEC-1000 controlled manual binary custody/revision applicability;
- protection architecture and contactor implementation reviews;
- metering obligations and physical meter allocation;
- output-cell shared-resource fault-containment decisions;
- electrical ratings, wiring, connectors, isolation or auxiliary distribution;
- schematic, BOM, PCB, CAD, production or product release approvals.

## 15. Disposition and next milestone

M1.47 defines a proposed controlled compatibility catalogue and a conservative evaluation decision table. It establishes how future compatibility claims must be scoped, evidenced, reviewed, versioned and reported.

**Approval remains OPEN. No module compatibility has been approved by this milestone.**

**Next:** M1.48 should establish a prioritized evidence-closure plan for the first candidate module families, mapping each missing claim to an exact manufacturer source, controlled binary/custody requirement, revision/applicability question and accountable review gate. It must not contact suppliers or claim evidence acquisition without an explicit action and verifiable result.
