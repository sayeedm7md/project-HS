# B lighter leg (2027-01-01, hand calculations and saved rows only, no new flights)

## 1. Why full passes dropped (`fix_run/missions.jsonl`, 200 rows per case)
- Control losses (the safe condition) cause almost every full failure. Reserve, hover and touchdown fail in at most 3 rows per case.

| Case, side force | Full | Losses | Safe but not full |
|---|---:|---:|---|
| revised, 1.0 | 156 | 41 | 1 touchdown down, 1 touchdown side, 1 hover + side |
| revised, 1.43 | 135 | 62 | 3 (hover, touchdown down, touchdown side) |
| revised 3%, 1.0 | 120 | 75 | 1 includes reserve |
| revised 3%, 1.43 | 101 | 96 | 1 includes reserve |

- The losses are transition losses:
  - Height deviation has a median of about 60 m, and 38/41 and 56/62 exceed 30 m.
  - Minimum thrust/weight in loss rows has a median of 0.998-1.016, against 1.13-1.14 in good rows. The loss rows are thrust-limited, so mass matters.
- Caution: the same heavy leg with the aft CG (16000 block, different seeds, not paired) lost only 21 and 30.
  - Median pull-up pitch error rose from 35-38 deg to 40-42 deg after moving the battery forward.
  - So the forward CG probably adds to the losses. This is not separated yet: test one change at a time (light leg at 8% margin vs light leg with packs unmoved, same seeds).

## 2. Lighter leg: Easy Composites CFT-WF-14-12-1, 14/12 mm woven-finish roll-wrapped carbon tube
- Maker page 2027-01-01: 65.7 g/m, lengthways tensile modulus 64 GPa, tensile strength 650 MPa. OD tolerance 0.15 mm, ID tolerance 0.2 mm. Layers are UD 0° and 90° under a twill outer layer. "More than 50 available"; ships without dangerous-goods restriction. Iraq checkout and customs are NOT VERIFIED.
- 64 GPa is the maker's only published value, not a lower bound. I therefore also checked at 54.4 GPa (-15%, my assumption).
- Same centreline (400.281 mm), cables, foot, footprint and height, pinned ends. Landing case unchanged: compression = 298.717 N/kg x mass, 1269.55 N at 4.25 kg.
  - That case is itself a model assumption: one-leg 1.5 m/s landing stopped in 30 mm, side factor 0.5, ideal pinned straight tube. None of it is measured.
- Weakest section 13.85/12.2 mm:
  - I = 718.76 mm^4 and P_Euler = 2833.6 N.
  - **Margin 2.23 at 64 GPa, 1.90 at 54.4 GPa (limit 1.5): PASS.**
- Strength by hand: minimum area 33.76 mm², so stress is 37.6 MPa and 56.4 MPa is needed at factor 1.5.
  - The maker publishes only a tensile strength (650 MPa, 17x the stress). The compression allowable stays NOT RUN, same as before.
  - Local wall buckling (isotropic 0.605·E·t/R with a 0.3 knockdown): about 1470 MPa, far above 56 MPa. This is an estimate for a layered wall.
  - Sockets and crushing at the clamps: NOT RUN.
- Rejected, all checked at the same landing load and stiffness:
  - 12/10 woven: margin 1.36.
  - 16/14 woven: passes but weighs 29.7 g.
  - Braced 12/11 (0.5 mm wall) plus two 5/3 struts: margin 2.43, but only about 2 g lighter, with crush risk on a 0.5 mm wall.
  - V or tripod: at least as heavy.
  - Roll-wrapped metric tubes: no published modulus.
  - Pultruded tubes: the 28 GPa lower value makes them heavy.

## Mass, CG and batteries for 8.0% margin (neutral point 635.14 mm, CG 625.9 mm)
- Per leg: tube 26.30 g + retained cables/fittings/foot 33.84 g + socket allowance 4 g = **64.14 g**. All 4 legs: **256.54 g**.
- **Added vs the original 10/8 legs: +48.8 g at maker nominal mass: under 50 g, just.**
  - At the tolerance upper bound (14.15/11.8 mm) it is +66.9 g: not under 50 g. Weigh the tubes on arrival.
- Extra drag and side area from the 14 mm width, scaled from the old equations: about +0.0033 m² and +0.0045 m² (estimate).

| Case | Mass | CG before battery move | Move both packs forward | New pack centres (front / rear) |
|---|---:|---:|---:|---:|
| Revised B | 3.7465 kg | 639.8 mm | 33.8 mm | 427.3 / 683.7 mm |
| Comparator (original vanes, same leg) | 3.6904 kg | 631.5 mm | 13.4 mm | 447.7 / 704.1 mm |

- Inertias: compute with `freeze_b.py`.
- No limit changed. Both cases stay inside the 4.25 kg structural bound.
