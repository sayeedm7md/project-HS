# Revised B flight checks

Simulated only. No tuning; no build or flight recommendation.

## Outcome

- Structural eligibility: NOT RUN: maker compression allowable and attachments missing; flights diagnostic only.
- Nominal complete gate set: PASS.
- Nominal paired comparison: FAIL.
- 3% loss paired comparison: FAIL.
- Thrust-stand, airflow, revised-shape SITL, heating, joints, fatigue and hardware comparison: NOT RUN.

## Mass and balance

All new masses are construction estimates or explicit provisions, not measurements. No battery repositioning.
| Model | Mass kg | CG from nose mm | Ixx / Iyy / Izz kg m² |
|---|---:|---:|---|
| baseline | 3.641673 | 625.893 | 0.075984 / 0.270726 / 0.310031 |
| revised | 3.849330 | 650.744 | 0.091462 / 0.318901 / 0.358206 |
| revised_loss3 | 3.849330 | 650.744 | 0.091462 / 0.318901 / 0.358206 |

Component tuples are (kg, axial station m, axial length m, radius m), using the source model's diagonal-inertia convention.
Revised components (unchanged rows retained for reconciliation):

| Component | g | Station mm |
|---|---:|---:|
| motor and propeller | 192.000 | 895.000 |
| speed controller | 100.000 | 760.000 |
| ring or frame | 188.437 | 930.000 |
| vanes | 120.730 | 1036.814 |
| fins | 0.000 | 930.000 |
| legs | 359.343 | 1050.000 |
| vane servos | 120.000 | 960.000 |
| aileron servos and linkages | 40.000 | 695.000 |
| wiring | 120.000 | 600.000 |
| wing | 230.300 | 665.000 |
| body shell | 398.987 | 400.000 |
| flight controller, GNSS, radio | 150.000 | 80.000 |
| relay payload | 100.000 | 180.000 |
| motor mount, extra | 37.300 | 900.000 |
| wire cover | 12.400 | 860.000 |
| battery rails, straps | 17.600 | 400.000 |
| arming plug | 10.900 | 97.000 |
| arming cable | 70.000 | 300.000 |
| front pack | 771.000 | 461.069 |
| rear pack | 771.000 | 717.500 |
| aft vane support | 30.000 | 1000.000 |
| unweighed vane fittings provision | 9.333 | 1029.323 |

Aerodynamic force station is 1015 mm; the physical hinge is at 1029.323 mm after the actual quarter-chord offset. Moving the old component moments, rather than adding the net mass at the old shaft, corrects the earlier CG error.
Vane and leg geometry/mass eligibility are in `vane.md` and `LEG.md`; exact model inputs in `frozen.json`.

## Flight gates

These use check_design's corrected frozen-mode implementation, unchanged `overnight/check_b.py`. Gate flights use nominal side coefficient; paired missions use both side-force levels. F4 eight directions and eight separate stresses are retained.
| Gate | Original | Revised 0% | Revised 3% |
|---|---|---|---|
| V1 | PASS | PASS | PASS |
| V2 | PASS | PASS | PASS |
| V3 | PASS | PASS | PASS |
| V4 | PASS | PASS | PASS |
| mission | PASS | PASS | PASS |
| F4 | PASS | PASS | PASS |
| F5 | PASS | PASS | PASS |
| F1 | PASS | PASS | FAIL |
| F2 | PASS | PASS | PASS |
| F3 | PASS | PASS | PASS |
| F6 | FAIL | PASS | PASS |
| F8 | PASS | PASS | PASS |
| F9 | PASS | PASS | PASS |
| power | PASS | PASS | PASS |
| F7 | PASS | PASS | PASS |
| stress | PASS | PASS | PASS |

| Model | F1 min T/W | Reserve % | F3 m | F6 request s | Peak A | Peak W | Above assumed 60 A s |
|---|---:|---:|---:|---:|---:|---:|---:|
| baseline | 1.3521 | 57.51 | 5.533 | 0.656 | 59.715 | 1939.56 | 0.000 |
| revised | 1.2637 | 52.52 | 1.025 | 0.264 | 64.891 | 2101.38 | 0.912 |
| revised_loss3 | 1.2257 | 52.50 | 1.055 | 0.264 | 64.891 | 2101.38 | 0.874 |

Controller: frozen project cascaded PI/PID, not ArduPlane. Gain vector (index order unchanged): `[0.7917439891140986, 2.3216034488189874, 0.5165596801465019, 0.7323726767983967, 3.1336742363323946, 0.2638603585430492, 62.766778964643564, 15.292803826296206, 14.378057675342918, 32.695779731639796, 3.2700700578801296, 4.191974479341769, 0.9060427781154211, 0.5775944339078938, 20.802699035886462, 12.80974697992639, 0.2506654873677102, 0.9630857992135434, 0.05785287244584552, 2.0, 0.8291671257114314, 6.052240724062554, 1.1807847415044121, 1.0013456691394584]`.
F9 uses the listed 82.8 A peak motor rating and named 100 A constant ESC, not the old assumed 60 A. Peak-rating duration and continuous motor heating are unresolved. ESC 100 g remains a guessed provision.

## Eight isolated stresses

| Stress | Original | Revised 0% | Revised 3% |
|---|---|---|---|
| mass +10% | PASS | PASS | PASS |
| thrust -10% | PASS | PASS | PASS |
| pack resistance x2 | PASS | PASS | PASS |
| energy -10% | PASS | PASS | PASS |
| vane lag x2 | PASS | PASS | PASS |
| CG 10 mm forward | PASS | PASS | PASS |
| CG 10 mm aft | PASS | PASS | PASS |
| aero forces +20% | PASS | PASS | PASS |

## Fresh paired missions

Seeds 16000–16199, one use, 200 per row. Every draw hash matches between cases. Every loss counts. No seeds 12000–12399 were simulated.
| Model | Side force | Safe | Full | Full Wilson 95% | Control losses |
|---|---:|---:|---:|---|---:|
| baseline | 1.0 | 191 | 187 | 89.20–96.16% | 9 |
| baseline | 1.43 | 122 | 115 | 50.57–64.15% | 77 |
| revised | 1.0 | 179 | 169 | 78.84–88.86% | 21 |
| revised | 1.43 | 170 | 164 | 76.09–86.71% | 30 |
| revised_loss3 | 1.0 | 165 | 154 | 70.69–82.29% | 35 |
| revised_loss3 | 1.43 | 147 | 139 | 62.80–75.46% | 52 |

| Revised case | Side | Full gains / losses | Exact one-sided p | No count decline |
|---|---:|---|---:|---|
| revised | 1.0 | 0 / 18 | 1 | FAIL |
| revised | 1.43 | 61 / 12 | 2.4011e-09 | PASS |
| revised_loss3 | 1.0 | 0 / 33 | 1 | FAIL |
| revised_loss3 | 1.43 | 47 / 23 | 0.00279133 | PASS |

The separate observed 95% target is 190 full passes out of 200. Reported intervals do not establish 95% reliability.

| Case | Maximum random A | Maximum random W | Total time above 82.8 A s |
|---|---:|---:|---:|
| baseline | 70.876 | 2261.33 | 0.000 |
| revised | 71.640 | 2252.62 | 0.000 |
| revised_loss3 | 69.099 | 2212.25 | 0.000 |

## Reproduction and limits

`run.py gates` runs V1–V4/F1–F9 and stresses, `run.py paired` claims unused seeds and runs the fixed comparison, `run.py report` reads saved results only. `freeze_b.py` creates the immutable manifest.
The paired comparison is not a new independent final-selection validation. Gates/statistics retain the previous implementation and limits. Structural failures or missing mandatory evidence block an all-gates claim even when a flight comparison improves.
Python/Numba flight model and JSBSim equations of motion were used; CalculiX checks are documented separately. Airflow is NOT RUN; the thrust-loss and side-force assumptions were not measured.
