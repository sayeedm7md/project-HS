# Battery-forward flight check

1 January 2027. Unarmed university relay tailsitter. Simulation only; no tuning, hardware test or flight.

## Result

- Revised vanes, no added thrust loss: paired rule **PASS**; numerical/flight gates **PASS**.
- Revised vanes, 3% added thrust loss: paired rule **FAIL**; numerical/flight gates **FAIL (F1)**.
- Physical battery/ESC fit: **UNKNOWN**, not a pass.
- Overall simulation-and-build closure: **NOT RUN / BLOCKED**. Compression strength, attachments, actual pack selection, installation, heating and hardware evidence remain missing.
- Any nominal success remains conditional on thrust measurements if the 3% case fails. These are diagnostic comparisons, not independent final validation.

## What changed

Both cases use the same 359.343 g hex-leg set at station 1050 mm, the same added drag and side area, and the original frozen project cascaded PI/PID gains. This is not an ArduPlane-controller test.
The comparator retains the original vanes. Revised cases retain the x1.3 vanes and 1015 mm aerodynamic force station. Only the authorized battery relocation and comparator leg update were applied.

| Case | Mass kg | CG mm | Forward shift mm | Front / rear pack centres mm | Ixx / Iyy / Izz kg m² |
|---|---:|---:|---:|---|---|
| baseline | 3.793232 | 625.893 | 41.684331 | 419.385 / 675.816 | 0.091023 / 0.313074 / 0.352378 |
| revised | 3.849330 | 625.893 | 62.037349 | 399.032 / 655.463 | 0.091462 / 0.334217 / 0.373522 |
| revised_loss3 | 3.849330 | 625.893 | 62.037349 | 399.032 / 655.463 | 0.091462 / 0.334217 / 0.373522 |

All three have 8.0% model static margin. Inertias use the inherited lumped-mass convention, not a measured inertia tensor. Pack radial position was not changed.
Exact gains and source SHA-256 digests are in `fix_run/frozen.json`. Its authoritative pack records are `info.items.front pack` and `info.items.rear pack`; the inherited convenience field `info.packs` is stale and unused by these simulations.

## Gates and eight separate stresses

Python/Numba project flight code and JSBSim 1.3.3 were run. V1 checks 27 NASA outputs; V2 checks static-trim regression. Calm missions use 0.0005 and 0.00025 s steps with the existing V3 floors. F4 retains all eight wind directions. Limits are unchanged.

| Check | Same-leg comparator | Revised 0% | Revised 3% |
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

| Case | Hot T/W | Reserve % | Transition change m | Vane >100% request s | Peak A | Peak W | Above assumed 60 A s |
|---|---:|---:|---:|---:|---:|---:|---:|
| baseline | 1.28656 | 53.86 | 7.860 | 1.344 | 63.476 | 2057.24 | 0.779 |
| revised | 1.26410 | 52.66 | 1.521 | 0.288 | 64.891 | 2101.38 | 0.995 |
| revised_loss3 | 1.22598 | 52.59 | 1.488 | 0.288 | 64.891 | 2101.38 | 0.955 |

F1 was recomputed at each design's lowest nose-up state of charge; it was not inferred from mass alone. F9 retains 82.8 A and the separate 2589 W limit. The 100 A ESC rating and 100 g estimated installed mass remain assumptions/catalog evidence; current compliance does not prove continuous thermal suitability.

| Isolated stress | Comparator | Revised 0% | Revised 3% |
|---|---|---|---|
| mass +10% | PASS | PASS | PASS |
| thrust -10% | PASS | PASS | PASS |
| pack resistance x2 | PASS | PASS | PASS |
| energy -10% | PASS | PASS | PASS |
| vane lag x2 | PASS | PASS | PASS |
| CG 10 mm forward | PASS | PASS | PASS |
| CG 10 mm aft | PASS | PASS | PASS |
| aero forces +20% | PASS | PASS | PASS |

A stress PASS means the unchanged safe-flight criterion, not that every nominal F gate passed under that stress.

## One-use paired missions

The updated audit checked 620 JSON/JSONL files across RingResearch and found no recorded seed-field use of 17000–17199 before reservation. Unlogged past runs cannot be excluded.
Seeds 17000–17199 were used once for 200 missions per row, sensor errors enabled. All paired draw hashes match. Every loss counts. Eight worker processes maximum; three during gates, with no overlapping structural work. No 12000–12399 missions were run.

| Case | Side force | Safe / 200 | Safe Wilson 95% | Full / 200 | Full Wilson 95% | Control losses | 190-full target |
|---|---:|---:|---|---:|---|---:|---|
| baseline | 1.0 | 141 | 63.84–76.39% | 138 | 62.28–75.00% | 58 | FAIL |
| baseline | 1.43 | 48 | 18.61–30.37% | 46 | 17.71–29.31% | 152 | FAIL |
| revised | 1.0 | 159 | 73.37–84.51% | 156 | 71.76–83.18% | 41 | FAIL |
| revised | 1.43 | 138 | 62.28–75.00% | 135 | 60.73–73.61% | 62 | FAIL |
| revised_loss3 | 1.0 | 125 | 55.61–68.91% | 120 | 53.08–66.54% | 75 | FAIL |
| revised_loss3 | 1.43 | 104 | 45.10–58.82% | 101 | 43.63–57.35% | 96 | FAIL |

| Revised case | Side force | Full wins / losses vs comparator | Exact one-sided paired p | Safe/full/loss non-decline |
|---|---:|---|---:|---|
| revised | 1.0 | 19 / 1 | 2.0027161e-05 | PASS |
| revised | 1.43 | 89 / 0 | 1.6155871e-27 | PASS |
| revised_loss3 | 1.0 | 3 / 21 | 0.99998206 | FAIL |
| revised_loss3 | 1.43 | 56 / 1 | 4.0245585e-16 | PASS |

The paired rule also requires a significant full-count improvement at side force 1.43 (p < 0.05). The separate 190/200 target is reported, not substituted for that rule. Wilson intervals do not establish 95% reliability.

| Case | Maximum random A | Maximum random W | Total above 82.8 A s |
|---|---:|---:|---:|
| baseline | 71.470 | 2233.61 | 0.000 |
| revised | 73.008 | 2290.36 | 0.000 |
| revised_loss3 | 69.639 | 2229.23 | 0.000 |

## Do the packs clear the ESC?

**UNKNOWN physically; PASS for the axial battery-bay arithmetic only.** The assumed bare packs are 165 × 52 × 47 mm, centred 5 mm below the body axis in a 78 mm inside diameter. Their tightest corner has only 0.42 mm radial clearance before tray, padding or tolerances.

| Case | Front pack extent mm | Rear pack extent mm | Bare pack gap mm | Overlap with 720–800 mm ESC allowance |
|---|---|---|---:|---:|
| baseline | 336.89–501.89 | 593.32–758.32 | 91.43 | 38.32 mm |
| revised | 316.53–481.53 | 572.96–737.96 | 91.43 | 17.96 mm |

The saved Siege seller specification gives a **39 × 20 mm board**, but no thickness. Centred at the assumed ESC station 760 mm, the bare board spans 740.5–779.5 mm: it overlaps the comparator rear pack by 17.82 mm axially, while the revised pack stops 2.54 mm before the board. The larger 80 mm model allowance can include leads and is not a measured package.
No actual ESC radial location is specified. The 20 mm radii in mass tuples are inertia stand-ins, not installation coordinates. Thus axial overlap is not proof of physical collision, and it cannot be cleared without a section drawing.
As a geometric bound only, a 20 mm-wide board above the lowered pack would have at most sqrt(39²−10²)−18.5 = **19.20 mm total height**, before insulation, board components, fasteners, leads, airflow and separation. This is not a proposed or frozen relocation. Missing thickness and mounting dimensions prevent PASS; missing location prevents a defensible FAIL.
The 7.5 Ah packs are still model estimates without matching products. Rails, straps, cable bends, tolerances and installation path are NOT RUN. Source extract and computed geometry are in `fix_run/esc_size_source.txt` and `fix_run/packaging.json`.

## Evidence and limits

Earlier 16000-series failures remain unchanged in `FLIGHT.md`, `checks/`, `missions.jsonl` and `paired.json`. New evidence is separate in `fix_run/`. Historical output hashes, exact statistics, seed pairing, frozen source integrity and mass moments were checked by `fix_run/report.py`; see `fix_run/VERIFY.json`.
No fresh SU2/OpenFOAM flow analysis, revised-shape ArduPlane SITL, strength allowable, joint/fatigue/impact, actual pack or ESC packaging, thrust-stand or thermal validation was performed. These missing checks block any all-gates/build-ready claim.
Reproduction: `fix_run/prepare.py` freezes inputs; `fix_run/run.py all` consumes this block once and must not be repeated; `fix_run/report.py` verifies saved evidence only and may be rerun.
