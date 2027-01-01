# Check of the light-leg freeze (1 Jan 2027; saved files only, no new flights, 18000-18199 not rerun)
Own script: `%TEMP%\opencode\verify_final\check.py` (reads raw rows; does not reuse report.py).

| Claim (FLIGHT_light.md) | Check | Result |
|---|---|---|
| 192/200 and 180/200 full, revised 0%, side 1.0/1.43 | Recounted 1200 raw rows; each seed 18000-18199 once per case and side; safe/full/loss reclassified from row values, 0 mismatches | CONFIRMED |
| Paired rule PASS (0%), FAIL (3%) | Draw hashes equal across cases (0 mismatches); wins/losses 13/0, 69/1; 3% at 1.0: losses 18 > 16, safe 182 < 183, McNemar p 0.62 | CONFIRMED |
| Rule order | DECISION 15:33, REVIEW 15:35, scripts 15:37, screen lock 15:38, selection 15:44, audit + lock 15:46, rows from 15:46; 81 source hashes unchanged | CONFIRMED |
| 4% selected for both | Screen 1536 rows on seeds 200-263: revised 114/113/113/110/110, baseline 97/86/83/83/75 (of 128); revised passes F1-F8, baseline only fails F6 | CONFIRMED |
| Leg, CG, packs, vane in the flown model | `confirm/frozen.json`: legs 256.54 g at 1050 in all 3 cases; m 3.7465 kg, xcg 630.52 = item sum; packs 438.5/695.0; vane 120.7 g, area 0.00861 m², radius 76.4, force station 1015; t0 x0.97 only in the 3% case; CdA +0.0033, leg side +0.0045; gains unchanged | CONFIRMED |
| Margin 4% inside the model range | Floor is `0.04 <= margin` (GPT_validation/sim/flight_sim/designs.py:119); flown margin 4.000%: on the floor, zero build tolerance | CONFIRMED (at floor, not above) |
| Physical pack fit UNKNOWN | packaging.json: 0.42 mm corner clearance, ESC thickness and radius null | CONFIRMED |

NEW, UNCHECKED (needs a second agent):
- Random CG scatter: dcg uniform ±10 mm (trials.py:37, added to xcg in freeze_b.aircraft). Inputs: seeds 18000-18199, numpy default_rng, RANGES order, xnp 635.138, mac 115.568, xcg 630.516. Margin -4.5 to +12.4%; 85/200 draws below 4%, 45 below 0. So the floor is met only nominally.
- Losses do not follow aft CG: revised side 1.43 aft 7/85 vs forward 9/115; baseline 1.43 25/85 vs 56/115.
- ESC: rear pack 612.47-777.47 vs seller board 39 mm centred on the 760 mm item (740.5-779.5): 37.0 mm overlap. At the heavy-leg 8% (fix_run) there was a 2.5 mm gap, so the 4% choice made packaging worse. It fits only if the ESC sits in the slot above the pack (at most 19.2 mm high). Clash is likely unless that is designed: UNKNOWN, not PASS.

Updated, marked CONDITIONAL: SHAPE_B.md, draw.py, B_shape.svg/png (old files kept as *_prev). Drawing viewed; it shows packs, ESC board, CG/NP, 14/12 leg and 4.5 mm vanes.
Problems in the drawing from before, not fixed: legs and feet are drawn at assumed angles, and the nose is only illustrative.

Final: the counts and the rule outcome hold. The shape is a simulated pass only at 0% added thrust loss, with the margin on the 4% floor. Structure is NOT RUN and fit is UNKNOWN.
VERDICT: PASS for the simulation claim as stated; REVISE nothing in FLIGHT_light.md. Add "margin on the floor, about 42% of random draws below it" and "ESC board overlap 37 mm" to any summary.
LIMITS: saved files only; no FEA, no CAD fit, no rerun; seed audit cannot exclude unlogged runs.
