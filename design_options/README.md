# Drone design research summary — B vs A (published 2 January 2027)

## Bottom line

**B (short-ring tailsitter) is the preferred simulation candidate.** A (open 11-inch propeller tailsitter) is blocked and should not be carried forward with its current powertrain.

Neither aircraft has been built or flown. Everything below is simulated unless explicitly labelled as measured or sourced.

---

## B: short-ring tailsitter — simulation candidate

### Current frozen shape (conditional)

| Item | Value |
|---|---|
| Layout | Wing in place near ring inlet; 8 vane panels, 30% larger area, 4.5 mm thick, 30 mm farther aft |
| Legs | 4 x 14/12 mm woven carbon tubes, 400 mm long, feet at radius 450 mm |
| Body | 82 mm diameter / 78 mm bore, 800 mm long shell |
| Wing | span 1600 mm, root chord 150 mm, area 0.1776 m² |
| Propeller / ring | 254 mm propeller at station 905; ring bore 258 mm, 140 mm long |
| Simulated mass | 3.7465 kg |
| Centre of gravity | 630.5 mm from nose |
| Neutral point | 635.1 mm |
| Balance margin | 4.0% — exactly the model's floor, no build tolerance |
| Controller | Project cascaded PI/PID, gains unchanged (not ArduPlane) |

### Simulation results (light-leg confirmation, seeds 18000–18199, 200 missions per case, side force ×1.0 and ×1.43)

| Case | Full passes at ×1.0 / ×1.43 | Control losses at ×1.0 / ×1.43 | Paired rule |
|---|---|---|---|
| Original vanes, same light legs (comparator) | 179 / 112 | 16 / 81 | Comparator |
| Frozen B shape, no added thrust loss | **192 / 180** | 5 / 16 | PASS |
| Frozen B shape, 3% added thrust loss | 179 / 162 | 18 / 33 | FAIL |

- Numerical and flight gates V1–V4, F1–F9 pass for the frozen shape at 0% added loss (comparator fails F6).
- All 8 separate stress cases pass.
- Separate 190/200 target: met at ×1.0 only (180 at ×1.43 falls short).
- Wilson 95% interval at ×1.0: 92.3–98.0%. Not proof of 95% reliability.
- Independent recheck recounted all 1200 raw rows: 0 mismatches.

### Open conditions before build approval

| # | Item | Status |
|---|---|---|
| 1 | Thrust-stand comparison: original vs enlarged vanes, motor/propeller/ring/vanes current and heating. Peak calm current 62.3 A; assumed motor limit 82.8 A; continuous capability unresolved | NOT RUN |
| 2 | Leg structure: two-mesh FEA, compression allowable, sockets and clamps. Hand buckling estimate passes (margin 1.90–2.23) but is conditional | NOT RUN |
| 3 | Battery and speed-controller fit: rear pack overlaps ESC board by 37 mm axially; bare corner clearance only 0.42 mm | UNKNOWN |
| 4 | Balance: margin on the 4% floor; 85 of 200 random CG draws fall below it | Needs real weigh and balance |
| 5 | Vane and ring airflow: SU2/OpenFOAM cases did not converge; vane force and wing wake unverified | NOT RUN |
| 6 | Nose, hub, horns, ring supports and wing mount not designed | NOT RUN |

---

## A: open 11-inch propeller tailsitter — blocked

### What was tried

| Round | Setup | Result |
|---|---|---|
| Round 1 | 4 vanes, cable landing gear | Cables would need to push in 6 of 72 landing cases; 4 vanes could not cancel propeller torque (126–128% of available lift) |
| Round 2 | 8 vanes, push-pull struts, Hobbywing FlyFun 110A ESC | Landing equilibrium passed, but anchor frame bending factor 0.44 vs 1.5 required; battery packs and ESC had no axial fit at any allowed balance target; per-panel vane use 82.8% at 0.6 lift vs 70% cap; installed thrust/weight failed F1 even before the 3% loss case; 0.75 mm brace/cage overlap |

### Propulsion Stage 1 closeout (independent reconstruction + review)

- Legacy thrust estimate 44.57 N at half charge reproduced exactly (own bisection script, 0 N difference).
- Required static thrust at round-2 mass 3.96727 kg: **48.63 N** (F1 = 1.25 × weight).
- Shortfall at half charge: **4.06 N (9.1%)**. At lower charge states: 11.7% at 36%, 16.3% at 16%.
- Full-charge model current **84.65 A** exceeds the motor's listed 82.8 A peak (crosses above SOC 0.941).
- Mass ceiling at unchanged thrust: **3.636 kg** — round-2 mass was 3.967 kg.
- Density correction uncertainty: ±3 N, as large as the gap being judged.
- Pack resistance and rest curve are generic legacy values, not Pichler-specific.

### Verdict

**No credible round-3 change set passes F1, F6 and landing strength together with this motor, propeller and pack set.** Reopen A only with seller-documented installed thrust data (rig conditions, duration, uncertainty) showing about 10% more thrust for at most 100 g extra mass, plus current-duration evidence. Until then A is recorded as not viable.

---

## Publication

Both options are published as candidate records on branch `options/design-choices` in `design_options/`:

- `design_options/B_short_ring/` — SHAPE_B.md, FLIGHT_light.md, LEG_light.md, VERIFY_final.md, DECISION_light.md, drawing B_shape.svg/png
- `design_options/A_open_prop/` — both round results, Stage 1 sources, baseline, review, closeout, verdict
- `design_options/CHOICE_B_vs_A.md` — decision summary
- `design_options/README.md` — this summary

`main` and the shared design files were not changed. Nothing here is a flight or build certificate.

---

## Immediate next work on B

1. Resolve battery/ESC packaging with real parts (radial placement, board thickness, wiring, cooling).
2. Complete leg structural checks: two-mesh FEA, compression allowable, sockets, clamps, fatigue.
3. Run the 6-run thrust-stand comparison (original vs enlarged vanes, 3 repeats each).
4. Weigh and balance the built aircraft; reassess the 4% margin.
5. Attempt revised-shape ArduPlane SITL and converged airflow checks.
