# Light-leg and battery-position flight check

1 January 2027. Unarmed university relay tailsitter. Simulated only: no build, hardware test or flight.

## Decision review

The second review approved this as a diagnostic comparison: same light legs and battery search range for both vane configurations, unchanged flight limits and gains, and fresh recorded confirmation seeds. See `REVIEW_light.md`.
The first audit found no recorded use of 18000–18199 in 626 JSON/JSONL files across RingResearch. An audit cannot rule out unlogged earlier runs.
The leg's 64 GPa maker modulus is not a published lower bound; 54.4 GPa is only an assumed sensitivity. Two-mesh FEA, compression allowable and sockets remain NOT RUN. The hand Euler result does not close structural eligibility.

## Fixed development screen

Five selectable balance margins (4%, 6%, 8%, 10%, 12%) and one packs-unmoved diagnostic were retained for each vane configuration. Each ran 64 already-used development seeds, 200–263, at each side-force factor: 128 missions per position, 1,536 total. Sensor errors were enabled. No controller gains were retuned.
Each position also received fast-code F1–F8 checks, including eight-direction hover and the pitch step. These screening gates do not replace final JSBSim/time-step gates.
Selection: require F1–F8; only the comparator is allowed its explicitly declared F6 exclusion for battery selection. F6 is not re-labelled PASS. Maximize full counts across both sides, then minimize losses, then choose the margin nearest 8%. Packs-unmoved is never selectable.

| Case | Margin % | Forward shift mm | CG mm | Full at 1.0 / 1.43 | Full / 128 | Losses / 128 | Failed fast gates | Eligible |
|---|---:|---:|---:|---|---:|---:|---|---|
| baseline | 4 | 2.346 | 630.516 | 59 / 38 | 97 | 26 | F6 | YES |
| baseline | 6 | 7.878 | 628.204 | 54 / 32 | 86 | 34 | F6 | YES |
| baseline | 8 | 13.410 | 625.893 | 55 / 28 | 83 | 38 | F6 | YES |
| baseline | 10 | 18.942 | 623.582 | 57 / 26 | 83 | 42 | F6 | YES |
| baseline | 12 | 24.473 | 621.270 | 54 / 21 | 75 | 49 | F6 | YES |
| baseline | unmoved (diagnostic) | 0.000 | 631.496 | 58 / 37 | 95 | 30 | F6 | NO |
| revised | 4 | 22.531 | 630.516 | 60 / 54 | 114 | 12 | none | YES |
| revised | 6 | 28.147 | 628.204 | 59 / 54 | 113 | 13 | none | YES |
| revised | 8 | 33.763 | 625.893 | 58 / 55 | 113 | 13 | none | YES |
| revised | 10 | 39.379 | 623.582 | 57 / 53 | 110 | 15 | none | YES |
| revised | 12 | 44.994 | 621.270 | 58 / 52 | 110 | 15 | none | YES |
| revised | unmoved (diagnostic) | 0.000 | 639.789 | 60 / 57 | 117 | 10 | none | NO |

The unmoved rows use the same light legs, masses and aerodynamic increments as the corresponding moved rows. Their paired development results distinguish the battery move from the leg change; they are not confirmation evidence.

## Selected positions and mass

Comparator: **4%** margin. Revised 0%: **4%**. Revised 3% inherits the revised 0% position unchanged.
All three use 256.54 g total nominal light-leg mass at station 1050 mm, drag area +0.0033 m² and side area +0.0045 m² over the original legs. Mass is estimated, not weighed; the tolerance-upper tube mass was not substituted for the explicitly chosen nominal mass.

| Case | Mass kg | CG mm | Margin % | Front / rear pack centres mm | Ixx / Iyy / Izz kg m² |
|---|---:|---:|---:|---|---|
| baseline | 3.690429 | 630.516 | 4.0 | 458.723 / 715.154 | 0.080822 / 0.282168 / 0.321473 |
| revised | 3.746528 | 630.516 | 4.0 | 438.538 / 694.969 | 0.081261 / 0.300811 / 0.340115 |
| revised_loss3 | 3.746528 | 630.516 | 4.0 | 438.538 / 694.969 | 0.081261 / 0.300811 / 0.340115 |

The frozen controller is the existing project cascaded PI/PID, not ArduPlane. The exact unchanged gain vector and all source digests are in `light_run/confirm/frozen.json`. Radial pack positions are unchanged; inertias use the inherited lumped-mass approximation.

## One confirmation: outcome

- No added thrust loss: paired rule **PASS**; numerical/flight gates **PASS**.
- 3% added thrust loss: paired rule **FAIL**; numerical/flight gates **PASS**.
- Physical fit: **UNKNOWN**. Structural eligibility: **NOT RUN**. No all-gates/build-ready claim.
- Any nominal success is conditional on thrust-stand measurements if the 3% case fails.

## Numerical and flight gates

Python/Numba project flight code and JSBSim 1.3.3 were run. V1 checks 27 NASA outputs; V2 is static-trim regression; V3 compares calm 0.0005 and 0.00025 s integration with unchanged floors; V4 checks energy balance. F4 keeps all eight wind directions.

| Gate | Comparator | Revised 0% | Revised 3% |
|---|---|---|---|
| V1 | PASS | PASS | PASS |
| V2 | PASS | PASS | PASS |
| V3 | PASS | PASS | PASS |
| V4 | PASS | PASS | PASS |
| mission | PASS | PASS | PASS |
| F4 | PASS | PASS | PASS |
| F5 | PASS | PASS | PASS |
| F1 | PASS | PASS | PASS |
| F2 | PASS | PASS | PASS |
| F3 | PASS | PASS | PASS |
| F6 | FAIL | PASS | PASS |
| F8 | PASS | PASS | PASS |
| F9 | PASS | PASS | PASS |
| power | PASS | PASS | PASS |
| F7 | PASS | PASS | PASS |
| stress | PASS | PASS | PASS |

| Case | Hot T/W | Reserve % | Transition change m | >100% vane request s | Peak A | Peak W | Above assumed 60 A s |
|---|---:|---:|---:|---:|---:|---:|---:|
| baseline | 1.32964 | 56.09 | 5.140 | 0.640 | 60.915 | 1977.17 | 0.312 |
| revised | 1.30683 | 55.18 | 1.296 | 0.264 | 62.307 | 2020.73 | 0.618 |
| revised_loss3 | 1.26758 | 55.16 | 1.347 | 0.264 | 62.307 | 2020.73 | 0.578 |

F1 is recomputed at the minimum nose-up state of charge. F9 retains 82.8 A and the separate 2589 W limit. ESC installed mass remains a 100 g estimate. Peak-current compliance does not establish continuous thermal suitability.

| Separate stress | Comparator | Revised 0% | Revised 3% |
|---|---|---|---|
| mass +10% | PASS | PASS | PASS |
| thrust -10% | PASS | PASS | PASS |
| pack resistance x2 | PASS | PASS | PASS |
| energy -10% | PASS | PASS | PASS |
| vane lag x2 | PASS | PASS | PASS |
| CG 10 mm forward | PASS | PASS | PASS |
| CG 10 mm aft | PASS | PASS | PASS |
| aero forces +20% | PASS | PASS | PASS |

Stress PASS means the unchanged safe-flight criterion, not all nominal gates under stress.

## Paired random missions

The immediately preceding audit found the confirmation block unused in 637 JSON/JSONL files. An exclusive lock was written before the first mission. Seeds 18000–18199 ran once: 200 missions per row, 1,200 total, sensor errors enabled, matching draw hashes, every loss counted. No 12000–12399 missions were run.

| Case | Side force | Safe / 200 | Safe Wilson 95% | Full / 200 | Full Wilson 95% | Control losses | 190-full target |
|---|---:|---:|---|---:|---|---:|---|
| baseline | 1.0 | 183 | 86.81–94.63% | 179 | 84.48–93.03% | 16 | FAIL |
| baseline | 1.43 | 119 | 52.58–66.06% | 112 | 49.07–62.70% | 81 | FAIL |
| revised | 1.0 | 195 | 94.28–98.93% | 192 | 92.31–97.96% | 5 | PASS |
| revised | 1.43 | 184 | 87.40–95.02% | 180 | 85.06–93.43% | 16 | FAIL |
| revised_loss3 | 1.0 | 182 | 86.22–94.23% | 179 | 84.48–93.03% | 18 | FAIL |
| revised_loss3 | 1.43 | 167 | 77.73–88.00% | 162 | 75.00–85.83% | 33 | FAIL |

| Revised case | Side force | Full wins / losses vs comparator | Exact one-sided McNemar p | No count decline |
|---|---:|---|---:|---|
| revised | 1.0 | 13 / 0 | 0.00012207031 | PASS |
| revised | 1.43 | 69 / 1 | 6.0139339e-20 | PASS |
| revised_loss3 | 1.0 | 5 / 5 | 0.62304688 | FAIL |
| revised_loss3 | 1.43 | 54 / 4 | 1.5849752e-12 | PASS |

The paired rule requires no safe/full decline or loss increase at either side force, plus a significant improvement at 1.43. The separate 190/200 target is not substituted for this rule. Wilson intervals do not establish 95% reliability.

| Case | Maximum random A | Maximum random W | Total above 82.8 A s |
|---|---:|---:|---:|
| baseline | 72.380 | 2287.54 | 0.000 |
| revised | 72.327 | 2271.31 | 0.000 |
| revised_loss3 | 69.007 | 2209.60 | 0.000 |

## Comparison with the original 187–189/200

The original's 187/200 result is retained in `FLIGHT.md`; the 189/200 confirmation reference is in `../overnight/RESULTS.md`. Both are side-force 1.0 historical results with different legs and seeds. They are not paired against this confirmation.

| New light-leg case at side 1.0 | Full / 200 | Difference from historical 187–189 range |
|---|---:|---|
| baseline | 179 | -10 to -8 full missions |
| revised | 192 | +3 to +5 full missions |
| revised_loss3 | 179 | -10 to -8 full missions |

This is a descriptive comparison only: it cannot isolate the leg, seed or battery-position effects. The valid paired comparison is between the new same-leg cases on 18000–18199.

## Physical battery fit

UNKNOWN, as preregistered. Model packs are unselected 165 × 52 × 47 mm estimates, 5 mm below the axis in a 78 mm bore; tightest bare corner clearance is about 0.42 mm before tray/padding/tolerances. The ESC's installed thickness and radial location remain unspecified.

| Case | Front pack extent mm | Rear pack extent mm | Overlap with model ESC 720–800 mm |
|---|---|---|---:|
| baseline | 376.22–541.22 | 632.65–797.65 | 77.65 mm |
| revised | 356.04–521.04 | 612.47–777.47 | 57.47 mm |

Axial overlap does not establish collision without cross-sectional placement; it also does not prove clearance. Wiring, rails, straps, insulation, cooling, tolerance and insertion-path checks remain NOT RUN.

## Evidence limits

All earlier 16000- and 17000-series failures/results remain unchanged; their hashes were checked. New records are isolated in `light_run/screen/` and, only if selection succeeds, `light_run/confirm/`.
Maximum eight worker processes, three during JSBSim gates; stages run serially. Limits, gain vector, disturbance distributions and frozen vanes/wing were not changed. No broader margin search, retuning, confirmation rerun or dropped control loss.
Physical lower-bound stiffness, compression allowable, two-mesh light-leg FEA, joints, fatigue, thermal capability, actual pack/ESC installation, airflow, revised-shape ArduPlane SITL and hardware/thrust validation remain NOT RUN. This is not independent final validation.
Saved-evidence checks are in `light_run/VERIFY.json`. `light_run/report.py` reads saved results only and may be rerun; do not repeat `run.py all` or consume the confirmation block again.
