# HS — mass, packaging and evidence audit

**31 December 2026 (Baghdad) · ChatGPT · Morning UAV team / Muslim · REVIEW DRAFT**

Reviewed snapshot: [`d1c6349`](https://github.com/sayeedm7md/project-HS/tree/d1c63497769409fc024e34dbe107e371b77c2120). This is an independent reading and arithmetic check of the recorded design inputs, not an independent aerodynamic simulation, physical measurement, or approval to procure, manufacture, energize or fly. The project is a civilian, unarmed relay demonstrator. The current flight, guard, and hardware decisions remain open.

## 1. Configuration control

- C3 is the single-motor concept reference; C4 adds the reported hazard-protection items. C5 is a **simulated comparison** with the inlet guard excluded, not a selected or approved configuration.
- The team accepted nominal 1,000 mm from nose tip to duct exit. This is distinct from total aircraft height including landing legs. Confirm the Chapter 1 wording (“shorter than 1 m”) and measurement endpoints with the supervisor.
- The current prompt v1.1 is a C3 proposal, not the C4/C5 assembly. Its dimensions are not measured envelopes. The old root config and README describe a much earlier illustrative prototype; do not blend them with the flight contest inputs.

## 2. Reconciled component register

Mass in grams; dimensions in mm. Source classes: **S** = reported supplier statement, not independently verified; **A** = assumed design or proxy; **C** = calculated from a model; **U** = unknown. No measured masses or dimensions are available in the reviewed records. A zero denotes an intentionally omitted item or comparison-only item, not a measured mass.

| ID | Item | C3 mass (g) | C4 addition (g) | Reported/provisional envelope | Evidence / open item |
|---|---|---:|---:|---|---|
| M01 | Fan and motor | 710.0 | — | 120 nominal fan diameter; hub drawing is a proxy | S/A; seller conflict: 550 or 710 g; body and hub dimensions inconsistent between listings. Exact variant unknown. |
| M02 | ESC | 310.0 | — | 75 × 42 × 30 proxy in v1.1 | S mass / A envelope; physical case, connectors and regulator arrangement unverified. |
| M03 | 5 Ah battery | 1542.0 | — | 330 × 52 × 47 proxy | S mass/capacity, A envelope and resistance; size borrowed from a similar pack (324 × 52 × 47); seller configuration conflict. |
| M04 | Vane servos (8) | 120.0 | — | 23 × 12 × 24 per unit, A | A mass/envelope; candidate KST X10 is reported as 28 g each, conflicting with the 15 g modeled allowance. Exact selected servo, brackets and linkages unknown. |
| M05 | Aileron servos and linkages | 40.0 | — | 23 × 24 × 10 per servo proxy | A; model and installed weight unknown. |
| M06 | Baseline wiring | 120.0 | — | U | A; reconcile with connectors, additional arming wiring, distribution and regulator. |
| M07 | Wing assembly | 321.2 | — | 1,600 span; drawing geometry only | C/A; 365 g pre-lightening value × 0.88. Spar, skin, joints and actual sample mass to be reconciled. |
| M08 | Body shell | 433.9 | — | Nominal OD 82; 1,000 nose to duct exit is not shell length | C/A; shell formula × 0.88; physical wall, joints, hatch and finish not established. |
| M09 | Duct, vanes and legs (prompt also groups fins) | 264.0 | — | Duct envelope nominal, not a measured assembly | A; 300 g × 0.88. Confirm exact boundaries of group (fins, mounts, stators and fasteners). |
| M10 | Flight controller, GNSS, radio | 150.0 | — | 65 × 32 × 22 group proxy | A; individual devices, connectors, mounting, regulator and power unknown. |
| M11 | Companion computer | 0.0 | — | U | A; intentionally omitted in C3/C4/C5. Confirm if required for proposed AI work. |
| M12 | Interchangeable relay | 100.0 | — | 100 × 45 × 32 bay allocation | A/U; evening team must supply installed mass, envelope and electrical/interface requirements. |
| H01 | Aluminium motor mount, extra | — | 37.3 | U | C, reported 3D model volume; not weighed. |
| H02 | Inlet guard and screws | — | 36.5 | U | C; not weighed; real loss unknown. Guard decision remains open. |
| H03 | Fan adapter, lock nut, screw | — | 22.0 | U | C; not weighed. |
| H04 | Wire strut, cover, tube, liner | — | 12.4 | U | C; not weighed. |
| H05 | Battery rails, stops, second strap | — | 17.6 | U | C; not weighed. |
| H06 | Arming plug and socket | — | 10.9 | U | C; not weighed. |
| H07 | Additional arming cable | — | 70.0 | U | A; extra cable estimate; reconcile against baseline wiring. |
| | **Subtotal / addition** | **4111.1** | **206.7** | | |

Independent arithmetic from `flight_sim/designs.py`:

- C3 = 4,111.0987 g → **4.111 kg**.
- C4 = C3 + 206.7 g = 4,317.7987 g → **4.318 kg**.
- C5 comparison = C4 − 36.5 g = 4,281.2987 g → **4.281 kg**.
- Therefore the reported totals reconcile. The additional 206.7 g is a model estimate, not an as-built weight.
- The 1,542 g reported battery mass alone represents approximately 35.7% of the modeled C4 total.
- The three reported supplier mass inputs M01–M03 total 2,562 g. The rest is primarily assumed or model-calculated; no physical validation follows from the arithmetic.

## 3. Findings requiring closure

| Priority | Finding | Evidence / closure |
|---|---|---|
| P0 | Servo mass inconsistency | Model assumes 120 g for eight units (15 g each), while the reported KST X10 candidate weighs 28 g each (224 g for eight, a 104 g discrepancy). This is not an instruction to select that servo; first establish the actual part and installed assembly mass, then reconcile the digital records. |
| P0 | Mixed model versions | `flight_sim/make_sheet.py` initializes `KEYS` from `D.ENTRIES` only; mass sheet is explicitly for seven contest entries. C3/C4/C5 are in `D.EXTRA`. The generated workbook must not be treated as a current C4/C5 register. Extend on a separate change and verify versioned output. |
| P0 | Precise part identity and dimensional evidence missing | The fan seller's 550/710 g and 42/50 mm conflicts, plus battery size/configuration conflicts, are recorded. The simulation/prompt uses provisional geometry. The records cannot establish actual fit or procurement suitability. |
| P0 | Scope/length approval | A nominal 1 m nose-to-exit design is not evidence of compliance with a strict “shorter than 1 m” requirement. Obtain written supervisor confirmation of the endpoints and allowed overall extent. |
| P0 | Guard and physical safety | C4/C5 comparison has no measured guard loss or validated safety review; no decision on guard removal. Maintain the open issue and do not treat simulation gates as physical permission. |
| P1 | CAD versus dynamics record mismatch | C3 v1.1 describes the vane servos at station 965 mm while the code uses 920 mm. Reconcile versioned drawings and simulation geometry instead of blending them. Record all assumed physical envelopes separately from computational length/radius surrogates. |
| P1 | Structural assembly scope | Wing, shell and duct/leg mass reductions are assumed; individual parts, fasteners, finish and wiring boundaries need a complete non-powered inventory and documented evidence before construction decisions. |
| P1 | Relay interface | 100 g and 20 W auxiliary load are placeholders, not approved requirements or measured energy draw. The evening team should provide an interface control document (ICD). |
| P1 | Access and availability | The supplier report documented no confirmed Iraqi stock/delivery and no measured suitability. Recheck exact part data and written availability; no purchase recommendation follows. |

## 4. Current simulation status (reported, not independently rerun)

The latest reviewed C4 report has already incorporated the guard-off comparison and cruise-speed sweep. It reports only 8/200 full passes in C5 at the retained comparison setting; that is 4%, not an operational reliability claim. The latest session log remains REVISE, including the unresolved tail-first descent model. Do not rely on an unvalidated descent model or accelerate into manufacture. No guard, fan, battery, or final flight configuration is approved.

## 5. Morning team checklist — practical next work

1. Muslim: assemble a non-powered inventory; record exact model/revision, photos of labels, mass and envelope where parts are already available. Where unavailable, record UNKNOWN and the original supplier document rather than a guessed value.
2. Morning mechanical team: create a part list from the actual concept assembly, distinguishing separate parts, intentional contacts, omitted items and overlapping groups. Maintain separate revision tags for CAD and flight simulation.
3. Morning electronics team: document the real avionics, servo, and wiring component identities and allocated versus installed weights; flag unresolved conflicts instead of silently changing simulation inputs.
4. Evening team: complete interface data for the relay enclosure, installed mass, attachment envelope, power needs and connectors.
5. Supervisor: confirm the dimensional requirement and project scope, what non-powered laboratory work is permitted, and the evidence/checkpoints needed before any authorized physical tests.
6. ChatGPT/Codex: after human evidence is supplied, independently reconcile the mass register, create a versioned workbook update, review changes and document the remaining uncertainties. Keep physical validation and simulation evidence distinct.

## Source snapshot

- [Simulation design inputs](https://github.com/sayeedm7md/project-HS/blob/d1c63497769409fc024e34dbe107e371b77c2120/flight_sim/designs.py) (`FAN`, `BATT`, `HAZARD`, `items()`, `EXTRA`).
- [Workbook generator](https://github.com/sayeedm7md/project-HS/blob/d1c63497769409fc024e34dbe107e371b77c2120/flight_sim/make_sheet.py) (`KEYS`, Mass and balance sheet).
- [C3 prompt v1.1](https://github.com/sayeedm7md/project-HS/blob/d1c63497769409fc024e34dbe107e371b77c2120/docs/3d_builds_prompt_v1.1.md) (provisional sizes and parts).
- [Supplier evidence](https://github.com/sayeedm7md/project-HS/blob/d1c63497769409fc024e34dbe107e371b77c2120/docs/component_search_results.md) (catalog claims only).
- [C4/C5 reported simulation results](https://github.com/sayeedm7md/project-HS/blob/d1c63497769409fc024e34dbe107e371b77c2120/docs/flight_rerun_c4.md).
- [Team handoff and scope](https://github.com/sayeedm7md/project-HS/blob/d1c63497769409fc024e34dbe107e371b77c2120/docs/project_handoff.md).
- [Latest review log](https://github.com/sayeedm7md/project-HS/blob/d1c63497769409fc024e34dbe107e371b77c2120/docs/session_log.md).

**Action boundary:** This document is a proposed independent audit, not a release decision. No model, code, existing team document or default branch was changed by the audit.
