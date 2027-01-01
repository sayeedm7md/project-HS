# Drone B balance reassessment — results (2 January 2027)

## Current baseline (flown model)

| Item | Mass g | Station mm | Moment (g·mm) |
|---|---|---|---|
| Total | 3746.5 | CG 630.5 | 2,362,158 |
| Neutral point | — | 635.1 | — |
| Mean chord | — | 115.6 | — |
| Balance margin | — | 4.0% | At model floor |

- Simulator adds random CG shift of ±10 mm per mission
- In 200 confirmation draws: margin ranged from -4.5% to +12.4%
- 85/200 draws below 4%, 45/200 below 0%
- Floor has zero build tolerance

## Option A: Move ESC into gap between packs

ESC (100 g) moves from station 760 to ~566 (forward 194 mm).

| Item | Mass g | Old station | New station | Moment change (g·mm) |
|---|---|---|---|---|
| ESC | 100 | 760 | 566 | -19,400 |

- New CG: 630.5 - (19,400 / 3746.5) = 630.5 - 5.2 = 625.3 mm
- New margin: (635.1 - 625.3) / 115.6 = 9.8 / 115.6 = 8.5%
- Spare above 4%: 4.5 percentage points

**Impact:** CG moves forward by ~5.2 mm, margin increases from 4.0% to ~8.5%. This gives meaningful spare above the floor.

## Option B: Use shorter packs (catalog)

Using Lumenier 6000 4S 35C packs (135 mm long, 540 g each instead of 771 g):

- Mass saving: 2 × (771 - 540) = 462 g
- New total mass: 3746.5 - 462 = 3284.5 g
- Pack centres would need recalculation for shorter packs

If packs keep same centres:
- Mass saving at stations 438.5 and 695.0
- CG shift depends on where mass is removed relative to current CG

This needs recalculation with actual pack positions. Not done yet.

## Option C: Combine A + B

Move ESC forward AND use lighter packs:
- CG moves forward from ESC move, and possibly forward/backward from pack mass change
- Need combined recalculation

## CG sensitivity to mass changes

| Mass change | Location | CG shift | New margin |
|---|---|---|---|
| -100 g at station 760 (rear) | Aft of CG | Forward ~1.4 mm | ~4.4% |
| -100 g at station 438 (front) | Forward of CG | Aft ~1.1 mm | ~3.6% |
| +100 g at station 760 | Aft of CG | Aft ~1.4 mm | ~3.6% |
| +100 g at station 438 | Forward of CG | Forward ~1.1 mm | ~4.6% |

- Each 100 g moved forward by 194 mm shifts CG ~5.2 mm forward (~0.45 percentage points of margin)
- Each 100 g added at rear shifts CG aft ~1.4 mm (~0.12 percentage points)

## Tolerance analysis

| Source | CG effect | Margin effect |
|---|---|---|
| Tube mass at upper tolerance (+18 g) | Minimal (legs at station 1050, near neutral) | ~0.1 percentage point |
| Pack tolerance (1–5 mm per seller) | Up to ±2.5 mm per pack | ~0.2 percentage point |
| Build assembly (wiring, mounts, etc.) | Unknown | Not quantified |
| Random CG shift in simulation (±10 mm) | 85/200 below 4% | Already accounted |

## Open items

| Item | Status |
|---|---|
| Weigh actual parts (tubes, packs, ESC, motor, propeller) | NOT DONE |
| Recompute CG with real part masses | NOT DONE |
| Verify 4% margin with real parts and tolerances | NOT DONE |
| 95% target (190/200 full passes) vs simulation result | NOT RE-RUN with real parts |

## Conclusion

Moving the ESC into the gap between packs (Option A) improves balance margin from 4.0% to ~8.5%, giving meaningful spare above the floor. This is the most impactful single change.

However, all mass values are model estimates. Real parts must be weighed and the CG recomputed before build approval. The balance margin has zero spare at the current 4.0% floor.
