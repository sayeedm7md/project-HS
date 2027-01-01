# Drone B: selected shape (1 January 2027)

Unarmed university relay tailsitter. **Simulation design only: not built, not weighed, not flown.**
Shape: vane area x1.3, vanes 30 mm farther aft, wing not moved.

![drawing](B_shape.png)

Drawing code: `draw.py` (writes `B_shape.svg`; the PNG is an Edge screenshot of it). All sizes come from the flight model and the vane cross-check.

## Sizes (mm; station = distance from the nose tip)

| Item | Value | Status |
|---|---|---|
| Overall length, nose to feet | 1140 | model |
| Body | 82 diameter, shell 800 long | model; nose shape not designed |
| Wing | span 1600, root chord 150, tip chord 72, area 0.1776 m², mean chord 115.6, 4° incidence | model |
| Wing position | on top, chord line 50 above the body axis; aerodynamic centre at 621.5; root leading edge 584 | 584 assumes a straight quarter-chord line |
| Propeller and ring | 254 propeller at station 905; ring bore 258, 140 long (862 to 1002); gap 2 per side | ring wall 9 is an estimate; stiffness and roundness not shown |
| Vanes | 8 panels, radius 28 to 120, chord 46 at the root, 99.4 from radius 48 outward; 4.5 thick; 4 mm rod shaft at 0.40 chord; ±15° | passed a static model only |
| Vane force station | 1015 | model; drawing takes it as the 0.25-chord point |
| Legs | 4; each 1 tube 400 long (ring to foot) and 2 cables 392 long; feet at radius 450, station 1140 | leg angles round the body assumed (45° to the wing) |
| Leg tube size and material | **PENDING** (`LEG.md` absent). Earlier model used 10/8 carbon, which did not meet the buckling margin | |

## Mass and centre of gravity

| Part | Mass g | Station mm |
|---|---:|---:|
| Front battery pack | 771 | 461 |
| Rear battery pack | 771 | 718 |
| Body shell | 399 | 400 |
| Wing | 230 | 665 |
| Legs (4) | 208 | 1050 |
| Motor and propeller | 192 | 895 |
| Ring | 188 | 930 |
| Flight controller, GNSS, radio | 150 | 80 |
| Vane servos (8) | 120 | 930 |
| Wiring | 120 | 600 |
| Vanes, original allowance | 104 | 980 |
| Speed controller (guessed upper bound) | 100 | 760 |
| Relay payload | 100 | 180 |
| Arming cable, arming plug | 81 | 300, 97 |
| Motor mount, wire cover, rails and straps | 67 | 900, 860, 400 |
| Aileron servos and linkages | 40 | 695 |
| Original vanes total | 3642 | 626 |
| Added in flight model: larger vanes 25.5 g, aft support 30 g | 55.5 | at 985 |
| **Total flown in simulation** | **3697** | **631.3** |
| 4.5 mm panels instead of the allowance (calculated, not flown) | -9.3 | |
| **Total with 4.5 mm vanes** | **about 3688** | **about 630.3** |
| Change for the chosen leg | **PENDING** | |

- Neutral point in the model: 635.1. Balance margin: **about 4.2% of mean chord** (3.3% as flown), against 8.0% with the original vanes. The model's own accepted range is 4 to 16%. Weigh and balance the built aircraft.
- The 120.2 g for 8 panels (rod and 1 g glue each) leaves 9.3 g of the allowance for horns, bearings and hub fittings. They are not weighed.
- The 55.5 g was placed at the old vane station; moving existing parts aft was not traced.

## Parts

"Seller found" means a listing was recorded in `../catalog.md`. Iraq availability is **unverified** unless stated.

| Part | Qty | Source | Iraq |
|---|---:|---|---|
| Motor EMAX ECO II 3220 700KV | 1 | orderable, seller found, about $69 | unverified |
| Propeller Gemfan 1050 three-blade | 1 + spares | orderable (maker bench table) | unverified |
| Speed controller Lumenier Siege 100A 3-8S | 1 | orderable, seller found, about $80; mass not stated | unverified |
| Servo Tower Pro MG90S (vanes) | 8 | orderable | Baghdad listing recorded in `../catalog.md` (stock not checked) |
| Battery: two 4S packs in series, 7.5 Ah total, 771 g and 165 long each | 2 | **model estimate, no matching product chosen** | unverified |
| Aileron servos; flight controller, GNSS, radio; relay payload (100 g) | | **product not selected** | unverified |
| Carbon rod 4 mm (vane shafts) | 8 pieces | orderable, Easy Composites | unverified |
| Balsa 4 mm, about 150 kg/m³ (above about 180 fails the mass limit) | 8 blanks | orderable; weigh each sheet | unverified |
| Carbon fabric 0.25 mm per face and laminating epoxy | | orderable | unverified |
| Vane panels, horns, hub spider, 30 mm aft support | 8 panels | must build; only the panels are dimensioned | materials unverified |
| Ring, printed in 4 segments with 2 carbon hoops | 1 | must build (suggested method) | printer filament listings in Iraq recorded; hoops unverified |
| Wing: foam core, 16/14 carbon spar, light skin | 1 | must build (suggested method) | carbon tube: import, unverified |
| Body shell, motor mount (PETG printed flat), battery rails | 1 | must build | PETG listings in Iraq recorded |
| Leg tubes | 4 | **PENDING** | PENDING |
| Leg cables (steel, model size "1.5"), rubber feet, end fittings | 8 cables, 4 feet | orderable or must build; product not selected | unverified |

## Simulation results for this shape

- Earlier study (3697 g model, vanes as an allowance, previous leg): with no added thrust loss, control losses under stronger side force fell from 169 to 18 in 400 runs. With 3% thrust loss it **failed** the normal-force confirmation rule. See `../overnight/RESULTS.md`.
- Vane under load (static model): gap 2.65 mm (limit 2.0), hinge torque margin 3.14. The 3 mm vane fails and is not used.
- Leg check with the chosen tube: **PENDING** (`LEG.md` absent).
- Flight check with the 4.5 mm vane and chosen leg: **PENDING** (`FLIGHT.md` absent). Rules are in `RULES.md`.

## Design assumptions

- One MG90S per panel, 10 mm servo arm, 15 mm vane horn, 80% linkage efficiency.
- Vanes mounted on a hub behind the ring exit, no cuts in the ring.
- Speed controller no heavier than 100 g.
- Added thrust loss from larger vanes: zero in the selected case. Not measured.
- Side force of the ring, vane force and drag are model estimates.
- Glue joints, shaft bearings, servo play and real material properties are as assumed or ideal.

## Open items

1. Thrust-stand test of motor, propeller, ring and vanes (thrust loss, current, heating). Calm peak was 61 A against an assumed 60 A motor limit.
2. Airflow check of the vanes and ring: **NOT RUN** (the flow solver did not converge).
3. No hardware validation of anything: weights, balance, strength, fatigue, vibration.
4. Leg tube and flight check: PENDING.
5. Choose real battery packs and the other unselected products, then recheck mass and balance.
6. Design the nose, hub, horns, ring supports and wing mount.
7. ArduPlane simulation covered calm air with the earlier vane model only.
