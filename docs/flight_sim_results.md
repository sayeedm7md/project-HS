# Flight simulation results

30 December 2026 | Claude | Rules: `docs/sim_standards.md`. Code and raw results: `flight_sim/`.

All numbers here are simulated. Nothing was bought, built, measured or flown. Most masses and air forces are estimates.

## Result

7 designs attempted the same mission; E did not complete it. The mission: climb to 60 m, cruise 1 km, stand up and hover 60 s at the relay point, cruise back, land on the tail. Controllers were frozen in commit 4429116 before the contest missions were flown.

| Entry | Lowest thrust to weight (limit 1.25) | Energy reserve (limit 20%) | Landed, of 200 | Safe, of 200 | Full pass, of 200 | Gates failed | Score |
|---|---|---|---|---|---|---|---|
| D, twin fans, 266 Wh | 1.77 | 27% | 184 | 93 | 9 | none | 45.3 |
| C, light build, 222 Wh | 1.36 | 31% | 177 | 164 | 63 | none | 31.5 |
| G1, assumed 306 Wh pack | 1.26 | 38% | 155 | 135 | 125 | none | 29.5 |
| B, baseline, 266 Wh | 1.27 | 33% | 161 | 154 | 72 | none | 28.5 |
| A, baseline, 222 Wh | 1.28 | 24% | 162 | 145 | 16 | none | 22.9 |
| G2, assumed 300 Wh pack | 1.14 | 25% | 39 | 22 | 7 | F1, F6 | 15.2 |
| E, large ducted propeller | not completed | not completed | 0 | 0 | 0 | F1 F2 F3 F4 F6 F8 | 15.0 |

"Full pass" means the random-mission limits in the standards; it does not repeat every flight gate. "Safe" means landed, height kept within 30 m and energy left. The random missions have wind up to 8 m/s, a gust in the hover, and mass, thrust, battery, balance and air forces that differ from the plan.

**D wins under the frozen rules, and no design handles the random missions well enough.** The advisory target was a 95% full-pass rate. The best is G1 with 125 of 200 (62.5%), and its battery is not a product. The full scores are low because the control part gives 0 points below 50%, which only G1 passed.

95% Wilson intervals, in %:

| Entry | Landed | Safe | Full pass |
|---|---|---|---|
| A | 75-86 | 66-78 | 5-13 |
| B | 74-85 | 71-82 | 30-43 |
| C | 83-92 | 76-87 | 26-38 |
| D | 87-95 | 40-53 | 2-8 |
| E | 0-2 | 0-2 | 0-2 |
| G1 | 71-83 | 61-74 | 56-69 |
| G2 | 15-26 | 7-16 | 2-7 |

## Correction after review: the vanes

The review found that the simulated 32 x 48 mm vanes, starting 12 mm from the centre, touch their neighbours at full steering. `flight_sim/vane_clearance.py` confirms it. 2 shapes that do clear were flown on 200 new missions (seeds 2000-2199), next to C as entered:

| Vane | Area, mm2 | Landed | Safe | Full pass | Gates failed |
|---|---|---|---|---|---|
| C as entered, vanes touch | 1536 | 185 | 176 | 63 | none |
| C2: 36 mm wide, from 22 to 58 mm, tuned again | 1300 | 121 | 70 | 4 | F6 |
| C3: tapers from 15 mm wide at 13 mm to 36 mm at 22 mm, controller of C | 1529 | 184 | 171 | 63 | none |

C3 keeps the area and the lever arm within 2%, so the contest numbers of the single-fan entries also stand for this shape. C2 shows how little margin there is: 15% less vane area breaks the design. C3 is the shape in the 3D Builds prompt. D has not been checked with it.

## Which one to work on

D has the largest simulated thrust margin, without the inlet blockage, and has 3 problems:

- It gains 20 m of height when it stands up. With the balance point 10 mm forward it gains 43 m and fails the 30 m limit.
- Its energy is thin: 10% more mass leaves a 5% reserve, and half its random landings end below about 6%.
- The body covers about 13% of each fan inlet. The simulation did not include that loss, and the entry has the mass of 8 vane servos for 16 vanes.

My recommendation is C with the tapered vanes. Both reviewers also chose C, on condition that the open points are solved. It lands almost as often as D (177 and 184; the ranges overlap), it is safe far more often (164 and 93), and it stayed safe in all 8 single-fault tests. Its weak points: 12% less structure mass is assumed, and thrust to weight falls to 1.19 to 1.22 with 10% less thrust, 10% more mass or double battery resistance, below the 1.25 limit. This is a judgement made after seeing the results, so it does not change the contest result.

## Why missions fail

- Energy is the usual reason a landed mission misses a limit: 114 of 177 for C end below 20%, mostly in stronger wind.
- Low thrust with high mass loses single-fan aircraft. For A, B and G1 the lost missions had a mean lowest thrust to weight of about 1.02, against about 1.10 for those that landed.
- Wind matters. C landed in 96% of missions below 2 m/s and 80% between 6 and 8 m/s.
- E reaches cruise, flies past the relay point and never stands up to hover.

## PID against PID with AI

A small neural network (156 weights) may add at most 20% of vane travel to the frozen PID. It was trained on other missions, then both flew the same 200.

| Entry | Missions of 200 | PID | PID with AI | Only AI / only PID succeeded | p value |
|---|---|---|---|---|---|
| C | Landed | 177 | 181 | 11 / 7 | 0.4807 |
| C | Safe | 164 | 172 | 16 / 8 | 0.1516 |
| C | Met every limit | 63 | 68 | 7 / 2 | 0.1797 |
| D | Landed | 184 | 182 | 6 / 8 | 0.7905 |
| D | Safe | 93 | 119 | 33 / 7 | < 0.001 |
| D | Met every limit | 9 | 20 | 11 / 0 | 0.001 |

p is the exact McNemar test; below 0.05 would count as a statistically significant simulated difference.

- C: no proven gain. The differences are within chance, and hover drift is 2 cm worse at the median.
- D: a significant gain in the simulation. Safe missions go from 93 to 119 and the median height change drops by 7 m. Landings do not improve. The network helps where the PID was weakest, so a better PID for D might close the same gap.

PID stays the main controller. The network was trained and tested in the same simulator, so none of this shows what it would do on a real aircraft.

## Real autopilot code

Stock ArduPlane 4.7.3 flew this force model in software. For C it took off, climbed to 60 m, changed to cruise and flew the 1 km out. It then lost control while standing up to hover, the same as in the earlier runs with B. This is not solved: ArduPlane needs its own tuning for that manoeuvre, and the results above use our own controller. D was not tested this way.

## Checks on the simulator

- NASA 6-DOF check cases: 27 of 27 pass (`flight_sim/verification/`).
- Trim comparison with the earlier vortex-lattice study: 27 of 27 pass.
- Step size: C's peak current is not converged (93.4 A at 0.0005 s, 82.9 A at 0.00025 s; limit 130 A), so V3 is not fully passed. G1 passes F6 at both finer steps (0.28 s and 0.26 s over the vane limit, 0.80 s at the first step; limit 0.5 s). The random missions were not repeated at finer steps. These checks test the code; they are not physical validation. Energy balance error is below 0.001%.

## What to measure first

Both reviewers put these first: weigh and measure the parts and structure samples; battery voltage sag under load; installed thrust with current and voltage. Vane force on the same stand comes next, because the design depends on it.

## What could change the answer

Installed thrust with the real battery, battery resistance, vane force, real masses and cruise drag. The cruise lift to drag ratio is near 15 in the model and may be too good. Sensors are perfect in the simulation. `docs/model_sheet.xlsx` lists every input with its unit, origin and status, and what test would settle each unknown.

2 inputs were corrected before the contest. The body is 82 mm wide because the [6.0 Ah pack](https://gensace.de/products/gea6012s80sx9gt-1) is listed at 330 x 53 x 51 mm and does not fit inside 75 mm. The vanes were placed at their real distance from the fan centre line, which cut roll control in the hover by about 18%.

## Files

- Replay: `flight_sim/replay/flight_replay.html`, opens offline.
- Graphs: `docs/figures/`.
- 3D Builds prompt: `docs/3d_builds_prompt_v1.1.md`. The 2 v1.0 prompts have the vane and mass errors; do not use them.
