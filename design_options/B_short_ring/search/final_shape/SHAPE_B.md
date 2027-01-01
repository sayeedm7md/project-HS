# Drone B: frozen shape, CONDITIONAL (1 January 2027)

Unarmed university relay tailsitter. **Simulation design only: not built, not weighed, not flown.**
Shape: vane area x1.3 with 4.5 mm panels, vanes 30 mm farther aft, wing not moved, 14/12 mm carbon legs, both battery packs 22.5 mm forward.
Previous version: `SHAPE_B_prev.md`, `draw_prev.py`, `B_shape_prev.png`. Check of this freeze: `VERIFY_final.md`.

**Conditional on (none of these is closed):**
1. Thrust stand. With 3% added thrust loss from the larger vanes the paired rule **FAILS** (side force 1.0: 18 control losses vs 16, 182 safe vs 183). The pass holds only if the real loss is near 0.
2. Leg structure. Two-mesh FEA, compression allowable and sockets are **NOT RUN**. The 64 GPa modulus is the maker's value, not a lower bound.
3. Pack and ESC fit: **UNKNOWN**. The rear pack covers the seller-sized ESC board for 37 mm along the body (see below).
4. Balance margin is **exactly 4.0%**, the floor of the model's accepted 4-16% range, with no allowance for build error.

![drawing](B_shape.png)

Drawing code: `draw.py` (writes `B_shape.svg`; `B_shape.png` is an Edge headless screenshot of it).

## Sizes (mm; station = distance from the nose tip)

| Item | Value | Status |
|---|---|---|
| Overall length, nose to feet | 1140 | model |
| Body | 82 diameter (78 bore), shell 800 long | model; nose shape not designed |
| Wing | span 1600, root 150, tip 72, area 0.1776 m², mean chord 115.6, 4° incidence, chord line 50 above the axis, root leading edge 584 | model |
| Propeller and ring | 254 propeller at 905; ring bore 258, 140 long (862-1002) | ring wall 9 is an estimate |
| Vanes | 8 panels, radius 28-120, chord 46 root, 99.4 from radius 48 out; **4.5 thick** (4.0 balsa + 0.25 carbon each face); 4 mm rod shaft at 0.40 chord; ±15° | static model only; flown: area 0.00861 m², radius 76.4, force station 1015 |
| Legs | 4; each one **14/12 mm woven carbon tube, Easy Composites CFT-WF-14-12-1**, 400 long, plus 2 steel cables 392 long; feet at radius 450, station 1140 | seller found; Iraq shipping not verified; leg angles assumed |
| Battery packs | 2 x 165 x 52 x 47 envelope, 771 g each; centres **438.5 / 695.0** (front 356-521, rear 612-777) | envelope is a model estimate, no product chosen |
| Speed controller | Lumenier Siege 100A, board 39 x 20 (seller); model item 100 g at 760 | thickness and placement not designed |

## Mass and centre of gravity (as flown, `light_run/confirm/frozen.json`, case `revised`)

| Part | g | Station |
|---|---:|---:|
| Front / rear battery pack | 771 / 771 | 439 / 695 |
| Body shell | 399 | 400 |
| Legs (4, 64.1 g each: tube 26.3, cables and foot 33.8, socket allowance 4) | 256.5 | 1050 |
| Wing | 230.3 | 665 |
| Motor and propeller | 192 | 895 |
| Ring | 188.4 | 930 |
| Flight controller, GNSS, radio | 150 | 80 |
| Vanes, 8 x 4.5 mm panels with rod and glue | 120.7 | 1037 |
| Vane servos (8) | 120 | 960 |
| Wiring | 120 | 600 |
| Speed controller (guessed upper bound) | 100 | 760 |
| Relay payload | 100 | 180 |
| Arming cable and plug | 80.9 | 300 / 97 |
| Motor mount, wire cover, rails and straps | 67.3 | 900 / 860 / 400 |
| Aileron servos and linkages | 40 | 695 |
| Aft vane support | 30 | 1000 |
| Vane horns, bearings, hub fittings (provision, not weighed) | 9.3 | 1029 |
| **Total flown** | **3746.5** | **CG 630.5** |

- Neutral point 635.1, mean chord 115.6: margin **4.0%**. The simulator also adds a random CG shift of ±10 mm per mission; in the 200 confirmation draws the margin ran from -4.5% to +12.4% (85 draws below 4%, 45 below 0). Losses were not more frequent in the aft half of the draws.
- The 4% position won the pre-set screen; every move forward from it lost missions, and packs unmoved (about -4%) did best but was not allowed. Weigh and balance the built aircraft.
- Tube mass at the upper size tolerance adds about 18 g more; weigh the tubes on arrival.

## Simulation results (simulated, not validated; seeds 18000-18199, used once)

| Case | Full at side force 1.0 / 1.43 (of 200) | Control losses | Paired rule |
|---|---|---|---|
| Original vanes, same legs (comparator) | 179 / 112 | 16 / 81 | - |
| **This shape, no added thrust loss** | **192 / 180** | 5 / 16 | **PASS** |
| This shape, 3% thrust loss | 179 / 162 | 18 / 33 | **FAIL** |

- Numerical and flight gates V1-V4, F1-F9, power and the 8 stresses pass for this shape (comparator fails F6). Tools: project flight code and JSBSim 1.3.3. Controller: project cascaded PI/PID, gains unchanged.
- 190/200 target: met at side force 1.0 only (Wilson 95% 92.3-98.0%); not met at 1.43.

## Pack and ESC fit (UNKNOWN)
- Packs sit 5 mm below the axis in the 78 mm bore; corner clearance is about 0.4 mm bare, before tray, padding and tolerance.
- The rear pack (612-777) overlaps the ESC board span (741-780) by 37 mm. Beside the pack there is no room; the only place is a slot above it at most 19 mm high. ESC thickness, wiring, insulation and cooling for up to 72 A are not designed.

## Open items
1. Thrust stand: motor, propeller, ring and vanes (thrust loss, current, heating). Peak calm current 62 A against an assumed 60 A motor limit.
2. Leg: two-mesh FEA, compression allowable, sockets and clamps.
3. Choose real packs and the ESC location, then redo mass, balance and fit.
4. Airflow check of vanes and ring: NOT RUN. ArduPlane SITL of this shape: NOT RUN.
5. Nose, hub, horns, ring supports and wing mount are not designed. No hardware validation of anything.
