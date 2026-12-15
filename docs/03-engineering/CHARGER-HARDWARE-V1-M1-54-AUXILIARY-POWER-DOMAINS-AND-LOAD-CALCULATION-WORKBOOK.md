# VAZÃO EVSE AC Chargers — Auxiliary Power Domains and Load Calculation Workbook (M1.54)

**Status:** CALCULATION FRAMEWORK / INPUT EVIDENCE INCOMPLETE / NO AUXILIARY DESIGN APPROVED  
**Date:** 2026-12-15  
**Scope:** AC charger family Single / Dual / Quad; auxiliary electrical loads only  
**Parents:** M1.33 Auxiliary Power Budget Evidence Matrix; M1.39 Modular Auxiliary Distribution Architecture Review; M1.40 Output Cell Load Allocation and Fault-Containment Matrix; M1.51 Output Cell Functional Architecture; M1.52 Variant Acceptance Matrix; M1.53 Prioritized Evidence and Decision Register  
**Branch:** `work/charger-hardware-m1-53-54-auxiliary-budget-model`

> **Engineering status:** This is a calculation workbook specification, not a populated or approved electrical budget. It is not implemented, not physically tested, and not verified in real operation. Blank values are deliberate evidence gaps, not zeroes.

## 1. Purpose and boundary

M1.54 converts the existing AUX-01…AUX-16 inventory into a repeatable, evidence-backed calculation model for the Single, Dual and Quad charger variants. It defines how loads are counted, grouped into candidate power domains, evaluated across operating modes and checked for credible coincident demand and fault propagation.

The workbook is intended to support a later engineering decision. It does **not** select:
- an auxiliary power supply, rail voltage, converter, fuse, breaker, conductor or distribution topology;
- a controller, contactor, protection device, meter, sensor, connector or peripheral;
- a central, per-cell or hybrid physical architecture.

The common base-board + modular-power-assembly concept and the owner-specified charger envelopes are product-level requirements only:
- **Single:** 7.4 kW, single-phase, one logical Output Cell.
- **Dual:** 2 × 22 kW, two logical Output Cells; phase/voltage confirmation remains OPEN.
- **Quad:** 4 × 22 kW, three-phase 400 V AC, four logical Output Cells.

These charging-output power values are not auxiliary-load measurements and must never be inserted as auxiliary demand. No auxiliary current or power can be derived from them without an evidenced functional relationship.

## 2. Source-of-truth and evidence rules

1. A load value is usable only when linked to an exact manufacturer, order code, hardware/revision identity, controlled source and operating condition.
2. Manufacturer web/catalog claims remain distinct from controlled manual evidence. Record their evidence class exactly as in M1.47/M1.53.
3. Typical, rated, maximum, peak, inrush, pickup, holding and no-load values are separate fields; never substitute one for another.
4. Every electrical value must identify its rail or input, units, tolerance, waveform/measurement basis, temperature and relevant operating mode.
5. An unknown value is `OPEN`, not zero, not “typical”, and not a value borrowed from a similar product.
6. A quantity is not assumed from the number of outputs unless M1.40 allocation and the exact implementation establish that quantity.
7. Shared loads are counted once per physical instance; per-cell loads are counted once per fitted Output Cell. Avoid double counting a shared interface as both cell and charger load.
8. Optional modules are included only in the exact configuration being calculated, with their supported simultaneous operating modes.
9. No generic diversity factor, safety margin or derating percentage is inserted. Each factor requires a source, requirement or approved engineering rationale.
10. A successful arithmetic calculation does not close an evidence gate, prove fault containment or authorize hardware selection.

### 2.1 Evidence status vocabulary

| State | Workbook meaning |
|---|---|
| OPEN | Value, source, quantity, mode or decision missing |
| SOURCE-LOCATED | Source listing found; binary custody not necessarily established |
| BINARY-ACQUIRED | Exact source bytes acquired with provenance |
| HASH-VERIFIED | Local hash checked against a trusted reference |
| REVISION-RECONCILED | Revision, product applicability and firmware applicability resolved |
| CLAIM-ASSESSED | Individual claim assessed against the exact system requirement |
| CALCULATED | Arithmetic completed using traceable inputs; not independently approved |
| REVIEWED | Independent reviewer has accepted the calculation and its assumptions |
| TEST-VERIFIED | Exact configuration tested with traceable results |
| CONFLICTED | Sources or requirements disagree |
| NOT-APPLICABLE | Reasoned and reviewed exclusion for a declared configuration |

No state is advanced merely because a value appears in a catalog, an earlier milestone, a spreadsheet or a calculation.

## 3. Auxiliary power-domain model

The following are logical ownership domains for calculation. They do not prescribe separate supplies, galvanic isolation, PCB partitions or physical distribution.

| Domain ID | Logical domain | Typical ownership question | Minimum rule |
|---|---|---|---|
| CELL-n | One Output Cell | Is the load required independently for each vehicle output? | Quantity and fault effect must be assessed per cell |
| CHARGER | One complete charger | Is the resource shared within one charger? | Common-cause effect on every affected cell must be bounded |
| SITE | Park/site infrastructure | Does the resource serve multiple chargers? | Must not become the sole authority for local output safety |
| OPTIONAL-n | Fitted optional feature | Is the feature present in this exact SKU/configuration? | Absence or failure cannot defeat mandatory local safety |
| SERVICE-n | Service/diagnostic-only function | Is the load present only during authorized service? | Normal-operation isolation and safe access must be specified |

A single load may have more than one logical consumer, but the model must record one physical instance and its fan-out. A shared physical supply does not prove that the loads are functionally independent. Conversely, a logical CELL allocation does not by itself require a separate physical PSU.

## 4. AUX-01…AUX-16 calculation register

The register below carries forward the M1.33 inventory. It intentionally does not populate electrical values or approve quantities.

| ID | Load/function | Default logical ownership to assess | Quantity basis | Electrical input required | Current evidence state |
|---|---|---|---|---|---|
| AUX-01 | EVSE controller | CELL unless exact multi-output controller architecture is evidenced | Exact controller instances per charger | Supply range; idle/active/fault/startup consumption; transient profile | OPEN / catalog-only claims bounded in M1.30/M1.53 |
| AUX-02 | Controller peripherals / expansion | Follows each selected interface and function | Exact fitted module/interface count | Per-module steady/peak/inrush and interface limits | OPEN |
| AUX-03 | Switching actuator coil | CELL | One actuator function per Output Cell unless approved design proves otherwise | Coil voltage; pickup, inrush, hold, release; duty and simultaneity | OPEN; no actuator selected |
| AUX-04 | Switching feedback / conditioning | CELL | Exact feedback channels and conditioning instances | Sensor/interface consumption and active mode | OPEN |
| AUX-05 | Residual-current detection interface | CELL safety function; physical sharing OPEN | Exact protection architecture and channel count | Device/sensor/controller consumption and fault-state behavior | OPEN; no protection device selected |
| AUX-06 | Metering / energy measurement | CELL by default | Meter instances needed for per-output attribution | Meter supply and communication consumption by mode | OPEN; no meter selected |
| AUX-07 | RFID / NFC reader | OPTIONAL; CELL or CHARGER after product/security review | Exact fitted reader count | Standby, polling, field activation and RF peak | OPEN; optional |
| AUX-08 | Ethernet interface / switch | CHARGER or CELL per network design | Exact ports, switch and powered devices; PoE not assumed | Idle/link/traffic/startup and any evidenced PoE load | OPEN |
| AUX-09 | LTE modem / router | OPTIONAL; CHARGER or SITE | Exact modem/router and antenna configuration | Registration, transmit burst, weak-signal and standby profile | OPEN; optional |
| AUX-10 | HMI / display / indicators | OPTIONAL; CELL or CHARGER | Exact fitted displays and indicator channels | Brightness, active, dimmed, startup and standby | OPEN; optional |
| AUX-11 | Payment terminal / peripherals | OPTIONAL; CELL or CHARGER with session binding | Exact certified terminal and peripheral set | Idle, transaction, network and accessory peak | OPEN; optional |
| AUX-12 | Temperature / door / environmental sensors | CELL, CHARGER or SITE according to function | Sensor count, type and conditioning channels | Sensor and conditioning consumption over range | OPEN |
| AUX-13 | Auxiliary cooling / ventilation | CHARGER or CELL per thermal design | Exact fans/actuators and control method | Running, startup, stall/locked-rotor and control demand | OPEN; no thermal design frozen |
| AUX-14 | Local controller / load manager | CHARGER or SITE; local cell authority retained | Exact charger/site controller count and supported variant | Idle/active/offline/recovery and communication peak | OPEN; no controller selected |
| AUX-15 | Optional payment printer / receipt mechanism | OPTIONAL / SERVICE depending product configuration | Exact printer count and print duty | Standby, motor/heater peak, print-cycle duration | OPEN; optional |
| AUX-16 | Service / diagnostic interface | SERVICE or CELL as justified | Exact interface instances and active service state | Connected-tool demand, isolation and service-mode load | OPEN |

### 4.1 Mandatory row-level fields

Every populated AUX row must carry:
- unique load-instance ID and AUX parent ID;
- charger SKU, hardware/configuration revision and Output Cell ID where applicable;
- manufacturer, exact order code and hardware revision;
- controlled source title, revision, page/table/figure and local file/hash reference where available;
- supply/input rail, nominal and min/max operating range;
- steady current/power, maximum continuous value and the exact condition for each;
- peak/inrush magnitude, waveform or profile, duration and repetition rate;
- pickup/holding/release values for actuators;
- operating temperature, mounting, ventilation and derating conditions;
- active modes and documented coincidence relationships;
- evidence class, evidence state, reviewer and review date;
- unresolved assumptions, conflicts and release impact.

A row without exact identity and source remains OPEN and cannot be used to calculate an approved total.

## 5. Calculation model

### 5.1 Steady-state current on one named rail

For a single rail (r) and operating mode (m):

\[
I_{r,m}^{\mathrm{steady}}=\sum_{i=1}^{N} n_i\,I_{i,r,m}
\]

Where:
- (n_i) is the evidenced number of physical instances of load (i) in the exact configuration;
- (I_{i,r,m}) is the sourced steady current drawn by one instance from rail (r) in mode (m);
- (N) contains only loads actually supplied from that same rail.

Do not sum currents from different voltage rails. Do not mix an AC input current with a DC output current.

### 5.2 Power and conversion boundaries

For a DC load at its named input:

\[
P_{\mathrm{DC}}=V_{\mathrm{DC}}\times I_{\mathrm{DC}}
\]

Where a documented converter supplies a downstream load, its upstream input demand may be calculated only from an evidenced efficiency at the relevant input voltage, output load and temperature:

\[
P_{\mathrm{in}}=\frac{P_{\mathrm{out}}}{\eta}
\]

If the source is AC, power factor and the applicable waveform/phase relationship must be included using the actual converter documentation and electrical model. Do not assume unity power factor or a generic efficiency. Converter idle consumption and startup behavior are separate loads.

### 5.3 Coincident peak and time-dependent inrush

Peak demand is a time-dependent problem, not an automatic sum of catalog peak values:

\[
I_{r}^{\mathrm{peak}}(t)=\sum_{i=1}^{N} n_i\,I_{i,r}(t)
\]

The credible maximum is evaluated over the documented operating sequence and supported simultaneity constraints. Record waveform/profile, duration, repetition, phase relationship where applicable and source transient response.

Do not apply a diversity factor unless a controlled operating rule or approved analysis establishes that the events cannot coincide. Do not infer that switching events are staggered unless the control implementation and failure behavior enforce and verify that sequence.

### 5.4 Actuator pickup and holding

For each actuator, record pickup/inrush separately from holding demand. Evaluate:
- one cell switching;
- all relevant cells switching concurrently if the design permits it;
- controller restart or recovery behavior;
- repeated switching duty and thermal limits;
- the loss of a shared auxiliary source during pickup.

The allowed number and timing of simultaneous switching events remain OPEN until the exact control architecture and actuator documentation support them.

### 5.5 Derating and source capability

For every candidate source, the calculation must compare the required load profile with the manufacturer's guaranteed output envelope across:
- minimum/nominal/maximum input;
- ambient temperature and mounting orientation;
- ventilation and enclosure conditions;
- continuous and transient duration;
- overload/current-limit behavior;
- startup into the actual connected load;
- output tolerance, ripple and recovery after transient/fault.

Use manufacturer curves and exact operating conditions. Do not invent a universal derating percentage or margin.

### 5.6 Fault demand is a separate analysis

Steady and peak load arithmetic does not establish short-circuit protection, fault-current limitation, isolation, protective coordination or safe-state behavior. Fault analysis must separately address shorted load, overload, open load, brownout, source shutdown, reverse/backfeed paths, stuck output, shared-source failure and cross-cell propagation.

## 6. Variant calculation scenarios — no values populated

| Scenario ID | Charger configuration | Output Cells | Per-cell instances | Charger-shared instances | Optional/site/service loads | Current result |
|---|---|---:|---|---|---|---|
| AUX-SINGLE-01 | Single 7.4 kW, single-phase | 1 | Populate from approved configuration only | Populate exact shared functions | Explicit fitted options only | NOT CALCULATED — inputs OPEN |
| AUX-DUAL-01 | Dual 2 × 22 kW | 2 | Populate independently for each cell | Populate exact shared functions once | Explicit fitted options only | NOT CALCULATED — inputs OPEN |
| AUX-QUAD-01 | Quad 4 × 22 kW, three-phase 400 V AC | 4 | Populate independently for each cell | Populate exact shared functions once | Explicit fitted options only | NOT CALCULATED — inputs OPEN |

Dual phase/voltage remains an owner confirmation gate. The charging-output envelopes do not provide auxiliary rail values, auxiliary quantities, load profiles or PSU ratings.

### 6.1 Required operating modes

Each exact configuration must be evaluated against the modes that apply:

| Mode ID | Mode | Required load population / question |
|---|---|---|
| MODE-01 | Power-up / cold start | Which loads start together and what is the source startup response? |
| MODE-02 | Idle / ready | Which mandatory control, safety and communication loads remain active? |
| MODE-03 | One Output Cell charging | Which cell and charger-shared loads are active? |
| MODE-04 | Multiple cells charging | Which cell loads coincide, and which local limits apply? |
| MODE-05 | Authentication / RFID | Which reader and network loads activate, and can they coincide with charging? |
| MODE-06 | LTE registration / transmit | What is the modem peak profile and effect on shared rails? |
| MODE-07 | HMI active / payment transaction | Which display, payment and network loads coincide? |
| MODE-08 | Actuator pickup / switching | How many actuators may pick up at the same time? |
| MODE-09 | Fault response / safe stop | Which sensing, control and switching loads must remain available? |
| MODE-10 | Brownout / reset / recovery | What is the demand and safe-state behavior during recovery? |
| MODE-11 | Service / diagnostics | Which service-only loads are connected and how is normal operation inhibited? |
| MODE-12 | Thermal control / cooling | When do fans or thermal actuators start and what is their startup profile? |

A mode may be marked NOT-APPLICABLE only with a configuration-specific rationale and reviewer.

## 7. Fault-domain and allocation checks

For each candidate domain arrangement, document the affected-cell set and failure response:

| Fault ID | Fault condition | Required assessment | Evidence / result |
|---|---|---|---|
| FD-01 | One CELL load short circuit | Can it collapse or disturb another cell's required control/safety functions? | OPEN |
| FD-02 | CHARGER-shared supply interruption | Which cells lose control, measurement, communication or indication? | OPEN |
| FD-03 | Shared controller reset / brownout | Can any output become or remain energized without valid local permission? | OPEN |
| FD-04 | One actuator coil short/open | Is the affected cell detected and isolated without cross-cell actuation? | OPEN |
| FD-05 | Optional module short/inrush | Can optional load disturb mandatory safety/control loads? | OPEN |
| FD-06 | SITE controller/network loss | Does each charger retain its local safe authority and bounded recovery? | OPEN |
| FD-07 | Service interface connection/fault | Can a connected tool bridge domains or bypass normal safe-state controls? | OPEN |
| FD-08 | Cooling failure / stalled fan | Is thermal risk detected and does it produce the defined safe response? | OPEN |
| FD-09 | Common return / backfeed path | Can one domain energize or corrupt another through an unintended path? | OPEN |
| FD-10 | Repeated or simultaneous transients | Does the source recover without resets, oscillation or unintended switching? | OPEN |

No fault-containment claim is closed by this table. It defines the evidence needed for a future design review and controlled verification.

## 8. Workbook population template

Use one record per physical load instance, with one row per distinct operating mode where its values differ.

| Field | Entry |
|---|---|
| Record ID | OPEN |
| AUX ID / load instance | OPEN |
| Product SKU / configuration revision | OPEN |
| Output Cell ID / domain ID | OPEN |
| Manufacturer / exact order code / revision | OPEN |
| Controlled source / page / local SHA-256 | OPEN |
| Input rail / voltage range / units | OPEN |
| Steady current and condition | OPEN |
| Maximum continuous current and condition | OPEN |
| Peak/inrush profile and duration | OPEN |
| Pickup / holding / release (if applicable) | OPEN |
| Mode / duty cycle / repetition | OPEN |
| Quantity / quantity evidence | OPEN |
| Coincidence constraint / evidence | OPEN |
| Temperature / mounting / derating source | OPEN |
| Calculated contribution / formula / workbook revision | NOT CALCULATED |
| Evidence state / reviewer / date | OPEN |
| Open assumptions / conflicts | OPEN |

The template is intentionally unpopulated. No zero values should be used to represent missing data.

## 9. Closure gates and proposed verification

| Gate | Required closure evidence | Current state |
|---|---|---|
| M154-G01 | M1.33 AUX inventory reconciled to M1.40 ownership and M1.53 priorities | DOCUMENTARY CROSS-REFERENCE ONLY; independent approval OPEN |
| M154-G02 | Exact model/revision/source for every populated load | OPEN |
| M154-G03 | Per-cell/shared/site/optional/service quantities evidenced for Single/Dual/Quad | OPEN |
| M154-G04 | Operating-mode and coincidence matrix approved | OPEN |
| M154-G05 | Steady/peak/inrush/pickup/hold calculations completed with traceable inputs | NOT CALCULATED |
| M154-G06 | Candidate source envelope and environmental derating verified | OPEN |
| M154-G07 | Fault-domain analysis and affected-cell set reviewed | OPEN |
| M154-G08 | Independent electrical/safety engineering review | OPEN |
| M154-G09 | Controlled test procedures approved for the exact future configuration | NOT RUN |
| M154-G10 | Explicit decision authorizes any subsequent component evaluation | OPEN |

Proposed verification seeds, all **NOT RUN**:
- VT-154-01: recalculate one rail from independently checked source inputs;
- VT-154-02: compare calculated steady demand with an instrumented exact-load configuration;
- VT-154-03: capture time-aligned inrush and coincident peak profiles;
- VT-154-04: verify actuator pickup/holding and simultaneous switching envelope;
- VT-154-05: test source startup, brownout, overload and recovery under an approved safe procedure;
- VT-154-06: inject a bounded single-domain fault and observe every affected Output Cell;
- VT-154-07: verify optional-module fault does not disturb mandatory local safety/control functions;
- VT-154-08: independently reproduce the workbook totals and review all assumptions.

These are planning items only. No test equipment, physical setup, energisation or test result is claimed.

## 10. Explicit exclusions and disposition

M1.54 does not:
- choose or approve a PSU, DC rail, converter, fuse, breaker, conductor, connector or distribution topology;
- select or approve a controller, contactor, RCD/RDC-DD/RCM, meter, sensor, RFID, LTE, Ethernet, HMI, payment or printer device;
- change charger output power, phase/voltage requirements, isolation or safety classification;
- modify schematic, PCB, BOM, firmware, wiring, CAD or production files;
- authorize supplier contact, procurement, fabrication, installation or energisation;
- claim conformity, certification, implemented behavior, test completion or real-world verification.

**Current disposition:** M1.54 provides a structured, traceable auxiliary-load calculation framework for Single / Dual / Quad. All numerical load inputs remain OPEN; no totals have been calculated. AP-01 and the relevant AUX evidence gates remain OPEN. No auxiliary source, rail, protection, conductor or topology is selected. All proposed verification activities are NOT RUN.

**Next evidence action:** acquire and control exact manufacturer documents for the installed candidate loads, resolve the SEC-1000 document identity/custody issue, and populate only those load rows for which exact model, revision, operating mode and source evidence are available.
