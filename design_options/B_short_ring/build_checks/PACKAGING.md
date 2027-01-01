# Drone B battery and ESC packaging check — results (2 January 2027)

## Problem

- Rear battery pack (station 612–777) overlaps ESC board (station 741–780) by ~37 mm axially
- Packs sit 5 mm below axis in the 78 mm bore; bare corner clearance ~0.42 mm before tray/padding/tolerances
- ESC board: 39 x 20 mm (seller), thickness unknown; model item 100 g at station 760
- Body: 82 mm diameter / 78 mm bore, 800 mm long shell
- Two packs: 165 x 52 x 47 mm envelope (model estimate), 771 g each, centres at 438.5 / 695.0

## Available pack options from catalog (per pack; two in series)

| Pack | L x W x H (mm) | Pair g | Notes |
|---|---|---|---|
| Lumenier 6000 4S 35C | 135 x 40 x 45 | 1080 | Shortest, fits bore |
| CNHL Black 5000 4S 65C | 147 x 51 x 35 | 1042 | Narrow height |
| CNHL G+Plus 5000 4S 70C | 148 x 51 x 33 | 984 | Lightest, narrow height |
| Ovonic 6500 4S 50C | 139 x 47 x 49 | 1044 | |
| CNHL Racing 6200 4S 90C | 160.5 x 46 x 39 | 1202 | |
| Model estimate (current) | 165 x 52 x 47 | 1542 | 771 g each |

## Option A: Move ESC into gap between packs

Front pack ends at station 521, rear pack starts at 612 — gap is 91 mm. ESC board is 39 mm long.

- ESC placed in gap at approximately station 545–584 (centre ~566)
- ESC mass moves from station 760 to ~566 (forward 194 mm)
- No axial overlap with packs
- ESC thickness and radial placement still need design (slot above or below packs)
- Wiring, cooling and insertion path need verification

**CG impact:** Moving 100 g forward by 194 mm shifts CG forward by ~5 mm. The balance margin at 4.0% has no spare, so this needs rechecking with real part masses.

**Status: PASS for axial fit.** Fit, wiring, cooling and thickness UNKNOWN.

## Option B: Stack ESC above rear pack

ESC board (39 x 20 mm) placed in slot above rear pack, at most 19 mm high (from SHAPE_B.md).

- No axial overlap with pack
- ESC at same station as rear pack (~695)
- 19 mm height limit is tight for ESC + wiring + connectors
- Radial clearance above pack needs checking against body bore

**Status: PASS for axial fit.** Height and radial fit UNKNOWN.

## Option C: Use shorter packs from catalog

Using Lumenier 6000 (135 mm) or CNHL packs (147–148 mm) instead of 165 mm model packs:

- Shorter packs create more axial space
- With 135 mm packs at same centres: front extent 371–506, rear extent 627–762
- ESC overlap with rear pack: 741–762 = 21 mm (reduced from 37 mm)
- Still need ESC relocation or stacking

**Status: PARTIAL.** Reduces overlap but doesn't eliminate it.

## Mass and balance impact

| Scenario | ESC g | ESC station | Pack g | Pack stations | Estimated CG impact |
|---|---|---|---|---|---|
| Current (model) | 100 | 760 | 1542 | 438.5 / 695.0 | Baseline 630.5 mm |
| Option A (ESC in gap) | 100 | ~566 | 1542 | 438.5 / 695.0 | ~5 mm forward |
| Option C (shorter packs) | 100 | 760 | ~1000–1188 | adjusted | Need recalculation |

Balance margin is at the 4.0% floor with no spare. Any mass or CG change needs reassessment.

## Open items

| Item | Status |
|---|---|
| Real pack selection (seller dimensions, mass, Iraq availability) | NOT VERIFIED |
| ESC thickness and board dimensions (39 x 20 mm, thickness unknown) | NOT VERIFIED |
| ESC stacking height (19 mm limit) | NOT CHECKED |
| Radial clearance with tray, padding, tolerances | NOT CHECKED (0.42 mm bare corner) |
| Wiring, cooling, insertion path | NOT CHECKED |
| CG reassessment after real parts | NOT DONE |
| Soldering, connectors, vibration mounting | NOT CHECKED |

## Conclusion

**Option A (move ESC into gap between packs)** is the most promising: the 91 mm gap between front pack end (521) and rear pack start (612) easily accommodates the 39 mm ESC board. This eliminates the 37 mm axial overlap.

However, ESC thickness, radial placement, wiring, cooling and CG reassessment remain unknown. No pack or ESC has been verified for purchase or shipping to Iraq.
