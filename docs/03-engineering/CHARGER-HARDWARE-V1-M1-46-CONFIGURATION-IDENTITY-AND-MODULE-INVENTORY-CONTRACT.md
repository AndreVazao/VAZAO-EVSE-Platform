# VAZÃO EVSE Charger Hardware V1 — Configuration Identity and Module Inventory Contract (M1.46)

**Status:** FUNCTIONAL DATA CONTRACT PROPOSAL / APPROVAL OPEN  
**Date:** 2026-12-02  
**Parent:** M1.45 Requirements Traceability and Configuration Gaps; M1.44 Variant Feature Allocation; M1.43 Peripheral Interface Modularity  
**Scope:** AC charger family only — Private/Managed Wallbox, Pedestal Single/Dual/Quad and MultiStation  
**Safety note:** This contract defines identity, configuration and lifecycle information. It does not select storage, processor, bus, connector, network protocol, electrical interface or hardware. It does not authorize control or bypass of any safety boundary.

## 1. Purpose

M1.46 turns the proposed CFG-01, CFG-02 and TRC-01 traceability intents into a reviewable functional data contract. Every physical charger, output cell and installed module must be distinguishable in records, and changes must be attributable over the equipment lifecycle.

The contract must support:
- identification of the exact product and variant;
- explicit identity of each charging output;
- discovery or controlled declaration of installed modules;
- traceability of firmware and configuration revisions;
- commissioning, service, replacement and maintenance history;
- detection of incomplete, incompatible, unknown or contradictory configurations;
- export and later reconstruction of the unit's configuration history.

This is a logical contract only. Physical labels, data storage, discovery mechanisms and communication interfaces remain implementation decisions.

## 2. Identity hierarchy

The following entities are distinct and must not share an ambiguous identifier.

| Entity | Logical identity | Purpose |
|---|---|---|
| Product family | `product_family_id` | Identifies the VAZÃO EVSE product family |
| Product variant | `variant_id` | Identifies the approved commercial/functional configuration |
| Physical charger | `charger_id` | Stable identity of one manufactured physical unit |
| Output cell | `output_cell_id` | Stable identity of one independently diagnosable charging output within a charger |
| Module instance | `module_instance_id` | Identifies one installed physical module instance |
| Module type | `module_type_id` | Identifies the functional class of a module |
| Site / park | `site_id` | Identifies the installation/site, when applicable |
| Configuration revision | `configuration_revision_id` | Identifies one approved configuration snapshot |
| Lifecycle event | `event_id` | Identifies one commissioning, service, replacement or change record |

Identifiers must be unique within their declared namespace and stable for the lifetime of the entity. Replacing a physical module creates a new module instance; it must not overwrite the identity or history of the removed instance. Replacing a charger controller or other serviceable assembly must not silently create a new charger identity.

A manufacturer serial number may be recorded as an external identifier, but it does not replace the VAZÃO logical identity unless an approved identity policy explicitly establishes that mapping.

## 3. Mandatory logical record fields

### 3.1 Charger identity record

| Field | Requirement | Notes |
|---|---|---|
| `charger_id` | Mandatory | Stable unique identity of the physical charger |
| `product_family_id` | Mandatory | Controlled family identifier |
| `variant_id` | Mandatory | Controlled variant identifier; unknown/unapproved value is a validation failure |
| `output_cell_ids` | Mandatory | Complete list of output-cell identities for the declared variant |
| `identity_schema_version` | Mandatory | Version of this logical contract |
| `record_created_at` | Mandatory | Timestamp plus stated time-confidence/source metadata |
| `record_revision` | Mandatory | Monotonic revision within the charger record |
| `lifecycle_status` | Mandatory | Proposed controlled status: design, manufactured, commissioned, in_service, quarantined, decommissioned |
| `serial_number` | Conditional | Manufacturer or production serial where assigned |
| `hardware_revision` | Conditional | Controlled product hardware revision when defined |
| `site_id` | Conditional | Required when installed under a managed site/park relationship |

The variant-to-output mapping must be validated against a controlled product configuration catalogue. A declared output count is not accepted as a substitute for the explicit output-cell identity list.

### 3.2 Output-cell record

Each output cell has its own record linked to exactly one `charger_id`.

Mandatory fields:
- `output_cell_id`;
- `charger_id`;
- `cell_role` or controlled position identifier;
- `cell_record_revision`;
- `functional_status` (proposed values: present, unavailable, quarantined, removed);
- references to the applicable local control, protection, contactor-feedback and measurement configuration records, where those records exist.

The record must not imply that physical resources are separate merely because output-cell identities are separate. Shared implementation is permitted only where the relevant architecture and fault-containment review supports it. Regardless of implementation sharing, state, fault, session and service records must remain attributable to the correct output cell.

### 3.3 Module inventory record

Every module physically installed and relevant to product function, service, safety, communications, authorization, measurement or user interface must have an inventory entry.

Mandatory fields:
- `module_instance_id`;
- `module_type_id`;
- `installed_on_entity_id` and entity type (charger, output cell or site);
- `presence_status` (installed, removed, unknown, quarantined);
- `functional_role`;
- `inventory_record_revision`;
- `first_recorded_event_id`.

Conditional fields, where applicable and available:
- manufacturer;
- manufacturer part/model number;
- manufacturer serial number;
- hardware revision;
- firmware version;
- module configuration revision;
- production/lot identifier;
- installation date and installer/service actor;
- evidence references (datasheet, declaration, inspection, test report or approved compatibility record).

Unknown values must be represented explicitly as unknown/not recorded; they must never be filled by inference. A module type being recognized does not prove that its exact revision, firmware or electrical compatibility is approved.

### 3.4 Firmware and software identity

The configuration snapshot must identify, where applicable:
- firmware/software component identifier;
- released version or immutable build identifier;
- hardware compatibility range/reference;
- configuration schema version;
- security/signature verification result and evidence reference, where the update mechanism supports it;
- installation/update event reference;
- rollback or recovery state, if an update did not complete.

A version string alone is insufficient to identify an exact build where immutable build metadata is available. The contract does not prescribe a firmware delivery, signing technology, bootloader or storage implementation.

### 3.5 Configuration snapshot

Each approved snapshot must include:
- `configuration_revision_id`;
- `charger_id`;
- `variant_id`;
- complete output-cell list;
- complete known module inventory as of the snapshot;
- firmware/software component identities and versions;
- configuration package/version identity and checksum or equivalent immutable digest, where generated;
- local load-management role (standalone, charger-local coordinator, site-coordinated) and policy revision, where applicable;
- site association and membership revision, where applicable;
- compatibility-validation result and unresolved exceptions;
- source event and approval/evidence references.

The snapshot is an auditable statement of declared/observed configuration at a point in time. It is not proof that the physical assembly matches the record unless an appropriate inspection or verification event supports that claim.

## 4. Optional and conditional data

The following data is conditional, not mandatory for every variant:
- `site_id`, site membership and site-level coordinator identity;
- CPMS/backend identity and connectivity module inventory;
- RFID/NFC, HMI, payment or other optional commercial module records;
- network interface identities and assigned network metadata;
- meter identity, calibration and verification references;
- environmental/enclosure-specific sensor inventory;
- manufacturer serial/lot details when the supplier does not provide them;
- remote-management account or service-provider references.

Absence of an optional module must be recorded as an intentional configuration state when the variant policy expects the module to be optional. It must not be confused with a module that is expected but missing, failed, removed without authorization or not yet inventoried.

Payment remains outside the mandatory V1 baseline as stated in M1.44/M1.45.

## 5. Compatibility and configuration validation

A controlled compatibility catalogue is required before automatic compatibility decisions can be trusted. Its entries must identify the applicable product variants, module types/revisions, firmware constraints, dependencies, exclusions and evidence/approval references.

Validation outcomes are proposed as:
- **VALID:** all mandatory identity and compatibility checks pass against a current approved catalogue;
- **VALID-WITH-OPTIONAL-ABSENCE:** only explicitly optional modules are absent;
- **INCOMPLETE:** required identity or inventory data is missing;
- **UNKNOWN:** a module, revision, firmware or configuration is not recognized;
- **INCOMPATIBLE:** a known combination violates an approved compatibility rule;
- **CONFLICT:** records disagree (for example, duplicate identity, mismatched variant/output list or contradictory lifecycle events);
- **QUARANTINED:** an authorized process has blocked normal release/service pending investigation.

Unknown or incompatible configuration must not be silently normalized into a valid state. It must raise a diagnostic and require a controlled resolution. This record/validation mechanism is not itself a safety controller and must not command, inhibit, bypass or override the local safety boundary. Any operational response to an invalid configuration must be separately specified and validated by the relevant safety/control requirements.

Validation must check at least:
1. charger identity uniqueness and schema version;
2. variant exists and is approved for the applicable product release;
3. output-cell IDs match the approved variant configuration;
4. every module instance has one valid owner entity and lifecycle state;
5. no duplicate active module instance identity exists;
6. required module classes are present and optional absences are permitted;
7. known module revision and firmware combinations satisfy approved compatibility rules;
8. firmware/configuration revisions are mutually supported;
9. load-management role and site membership are coherent;
10. lifecycle event sequence and configuration snapshot references are consistent.

## 6. Lifecycle and audit events

The history is append-oriented: corrections must create a superseding/correction event with an explanation and actor, not silently rewrite the historical fact.

Minimum event classes:
- identity assigned / corrected;
- manufacturing record created;
- module installed, removed, replaced or quarantined;
- firmware installed, updated, rolled back or update failed;
- configuration created, reviewed, approved, applied or superseded;
- commissioning started, passed, failed or repeated;
- inspection, maintenance and repair performed;
- site association added, changed or removed;
- charger placed in service, withdrawn, quarantined or decommissioned.

Every event must carry:
- `event_id` and event type;
- target entity identity;
- event time and time-confidence/source information;
- actor identity or accountable process identity;
- reason/change description;
- before/after configuration references where applicable;
- supporting evidence references;
- outcome/status;
- correlation/reference ID when part of a larger service or commissioning action.

If time is unavailable or untrusted, the event must preserve sequence/order information and mark timestamp confidence accordingly. The system must not invent precise timestamps or reorder events solely by wall-clock time.

## 7. Commissioning, maintenance and replacement evidence

A commissioning record should reference, rather than duplicate without control:
- the exact charger and output-cell identities;
- the configuration snapshot inspected;
- the module inventory revision;
- firmware/configuration versions;
- approved commissioning procedure and revision;
- inspection and verification results;
- unresolved deviations and their disposition;
- responsible actor and date/time confidence;
- release decision and approver.

A module replacement record must link the removed and installed module instances, identify the affected charger/output cell, state the reason, reference the work procedure and record post-change verification. The removed module's history remains queryable and must never be reassigned to the replacement module.

Maintenance records must distinguish planned maintenance, corrective repair, inspection and configuration change. A repair is not automatically a successful verification or a commissioning release.

## 8. Provenance, integrity, access and export

Every important value must be attributable to a source class:
- manufacturer-supplied;
- production-recorded;
- installer/service-recorded;
- automatically discovered;
- measured/verified;
- inferred (not accepted as authoritative without explicit review);
- unknown/not recorded.

The record must retain source reference, capture actor/process and time-confidence metadata. Automatically discovered data must not overwrite a manually verified value without a recorded reconciliation event.

The implementation must eventually define access control, authorization, integrity protection, backup, retention, export and restore. These are open implementation/security decisions; this document does not select a database, file format, cryptographic mechanism or communication protocol.

An export must be sufficient to reconstruct:
- current identity and configuration snapshot;
- output-cell mapping;
- module inventory and module lifecycle;
- firmware/configuration history;
- commissioning and maintenance references;
- validation results and unresolved exceptions.

Export/restore must preserve stable IDs, event ordering, evidence references and revision history. A partial export must be explicitly labelled partial.

## 9. Data versioning and migration

The contract uses `identity_schema_version` and explicit record revisions. Changes to field meaning, requiredness, identity semantics or lifecycle values require a schema-version change and migration note.

Migration rules:
- never silently reuse or regenerate stable charger/output/module IDs;
- preserve original source values and provenance;
- record migration actor/process, timestamp confidence, source schema and target schema;
- retain rejected/unmapped values in a reviewable exception record;
- validate migrated records against the target schema and compatibility catalogue;
- provide a rollback/recovery path for failed migration;
- do not mark migrated data valid merely because parsing succeeded.

Backward compatibility is a software/data decision and must not be assumed for unknown future schema versions.

## 10. Verification scenarios — proposed, not executed

| ID | Scenario | Expected evidence |
|---|---|---|
| VT-ID-01 | Two physical chargers receive identities | No duplicate charger identity; both records resolve unambiguously |
| VT-ID-02 | Dual/Quad variant inventory is recorded | Every output cell has a stable unique ID and correct charger parent |
| VT-ID-03 | Module is replaced | Old and new module instances remain distinct; replacement event links both |
| VT-ID-04 | Optional module is intentionally absent | Configuration validates only if absence is allowed by approved variant rules |
| VT-ID-05 | Required module is missing | Result is INCOMPLETE or INCOMPATIBLE as defined by approved rules, never silently VALID |
| VT-ID-06 | Unknown model/revision/firmware appears | Result is UNKNOWN and evidence is retained |
| VT-ID-07 | Duplicate module ID or conflicting ownership | Result is CONFLICT; no automatic overwrite |
| VT-ID-08 | Firmware/configuration pair is unsupported | Compatibility validation rejects or quarantines the snapshot |
| VT-ID-09 | Commissioning is repeated after repair | New commissioning event references the new snapshot; prior result remains immutable |
| VT-ID-10 | Clock source is unavailable | Event sequence and timestamp confidence remain explicit |
| VT-ID-11 | Export and restore are performed | Stable identities, history, provenance and evidence links are preserved |
| VT-ID-12 | Older schema is migrated | Migration is traceable; unmapped values remain reviewable |
| VT-ID-13 | Partial inventory is imported | Export/record is marked partial; completeness is not claimed |
| VT-ID-14 | Site association is changed | Historical site membership and current association remain distinguishable |

These are test definitions only. No software, bench, electrical or field tests are claimed executed.

## 11. Open decisions and implementation gates

| Gate | Decision/evidence required | Status |
|---|---|---|
| M146-G01 | Approve identity namespaces, uniqueness rules and physical/digital identity mapping | OPEN |
| M146-G02 | Approve variant catalogue and output-cell mapping | OPEN |
| M146-G03 | Define controlled module taxonomy and required inventory classes | OPEN |
| M146-G04 | Establish evidence-backed module/firmware compatibility catalogue | OPEN |
| M146-G05 | Approve lifecycle event vocabulary, actor model and correction policy | OPEN |
| M146-G06 | Define commissioning, service and replacement evidence templates | OPEN |
| M146-G07 | Approve provenance, integrity, access, retention and export requirements | OPEN |
| M146-G08 | Select storage/discovery implementation only after architecture and security review | NOT STARTED |
| M146-G09 | Define software response to UNKNOWN/INCOMPATIBLE configuration without changing safety ownership | OPEN |
| M146-G10 | Define schema migration and recovery acceptance | OPEN |

## 12. Relationship to existing engineering holds

M1.46 does not close or alter:
- AP-01 auxiliary supply evidence and discrepancy;
- controller selection and controlled SEC-1000 manual binary custody/revision applicability;
- protection architecture and contactor implementation reviews;
- metering obligations and physical meter allocation;
- output-cell shared-resource fault-containment decisions;
- electrical ratings, wiring, connectors, isolation or auxiliary distribution;
- schematic, BOM, PCB, CAD or product release approvals.

No module is selected or declared electrically compatible by appearing in an inventory schema.

## 13. Disposition and next milestone

M1.46 defines a proposed logical identity, inventory, configuration and lifecycle contract. It provides the data vocabulary needed to trace each charger and output cell without committing to a physical implementation.

**Approval remains OPEN.** CFG-01, CFG-02 and TRC-01 remain proposed aliases until the controlled requirements baseline is formally updated.

**Next:** M1.47 should define the controlled variant/module compatibility catalogue structure and validation decision table, using evidence references and explicit unknown/incompatible outcomes. It must not populate compatibility claims without manufacturer and engineering evidence.
