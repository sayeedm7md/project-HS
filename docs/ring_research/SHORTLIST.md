# Shortlist: best sources and the design rule each one supports

Aircraft: about 1 m long, about 4 kg, electric, takes off standing on its tail, one fan in a rear ring, wing ahead of the ring, vanes below the exit, no fins.
Hover needs about 40 N, about 55 N with reserve. Cruise about 25 m/s, drag about 8 N.
Records are in `S1.jsonl` to `S7.jsonl`. "Plot" means a value read from a graph by eye.

## A. Does a ring help in hover?
| # | Source | What it supports | Weak point |
|---|---|---|---|
| A1 | S7-001 Platt 1948 (NACA) | Ideal ring gain at equal power: +26% thrust with a straight exit, +37% at exit area ratio 1.3 | 4 ft size; its famous "2x" compares with a stalled open propeller |
| A0 | S1-003 Martin and Tung 2004 (NASA, 254 mm) | Closest to our size. Thrust at equal power about +32% at 1.3 mm gap, +21% at 1.9 mm, +11% at 2.5 mm, +3% at 5.3 mm (lead calculation from Fig. 8) | Open rotor used was inefficient; plot |
| A2 | S7-003 Taylor 1958 (NACA TN 4126) | Lip radius below about 6% of diameter loses thrust; flat from 6% to 12.5% | Plot; large Reynolds number |
| A3 | S1-001 Pereira 2008 (thesis, 16 cm) | Best lip about 13% D, very small gap, exit angle about 10 deg; a larger open rotor may beat a smaller ringed one in the same space | Smaller than ours |
| A4 | S1-002 / S1-016 Akturk and Camci (22 in) | Ring helps at gap 1.7% and 3.0% of blade height, open rotor better at 5.2% | Blade height is not radius |
| A5 | S1-012 Dayhoum 2024 | Gain still +11% at a gap of 3% of radius | One rotor family |

Rule A: in the simulator set the gain from the tip gap (A0); +26% is the ideal straight-exit theory value, kept as a cautious limit. Realistic hand-built gain to test: 0%, +10%, +20%.

## B. What does the ring cost in cruise and wind?
| # | Source | What it supports | Weak point |
|---|---|---|---|
| B1 | S1-020 Mort 1967 (NASA TN D-4142) | Ring with centrebody, strut and vanes: drag coefficient about 0.10 on chord x exit diameter | 7 ft; plot |
| B2 | S4-017 Fletcher 1957 (NACA TN 4117) | Clean empty ring: drag coefficient about 0.01 to 0.035 | No fan; Reynolds number above ours; plot |
| B3 | S1-008 Hrishikeshavan 2011 (244 mm) | +30% hover power loading, but up to 3x pitching moment, about +80% side-gust drag and lower gust tolerance than open rotor | Helicopter-type vehicle in side wind |
| B4 | S1-003 Martin and Tung 2004 (10 in) | Side wind makes a strong tipping moment on a ring | CG position differs from ours |
| B5 | S1-019 NASA SoloTrek 2020 | Side force of a fan in side wind was 0.32 to 0.38 of the full momentum value (lead calculation) | Short ring, 38 in |

Rule B: cruise ring drag 0.4 to 1.4 N, 3.5 N for a bad build, at 25 m/s for a 254 x 140 mm ring. Hover side force: full momentum value as main case, 0.35 and 1.3 as low and high cases (Parlett measured up to about 1.3).
Gap in the literature: we found no matched ring and open test at 120 to 300 mm and 20 to 35 m/s.

## C. Can the ring replace the fins?
| # | Source | What it supports | Weak point |
|---|---|---|---|
| C1 | S4-017 Fletcher 1957 | Lift slope per rad 2.8 / 3.95 / 5.9 at diameter to chord 1 / 1.5 / 3; balance point 20% / 25% / 35% of chord. A short wide ring is a better tail per unit area | Empty ring; plot |
| C2 | S4-005 Goodson 1962, S4-006 Parlett 1955 | Fan running raises the force slope (about 3.4 to 5.7 per rad in one set) | Moments not reconciled; use forces only |
| C3 | S4-012 Lovell 1955 (NACA RM L55B17) | Tail-sitter model with ducted fan: about half of the unstabilised transitions diverged in roll and yaw near 50 to 60 deg; artificial roll damping cured it | Delta wing |
| C4 | S2-001 V-BAT patent and S2-006 photos | A finless flying wing plus ring layout exists | Active control always on; not proof of natural stability |

Rule C: a 254 x 140 mm ring gives nearly 4 times the tail force slope of the present 120 x 130 mm ring (4.35 x 0.0356 against 2.61 x 0.0156, fan off). Finless is acceptable only with active control, above all roll damping, and transition through 50 to 60 deg must be tested.

## D. Vanes and servos
| # | Source | What it supports | Weak point |
|---|---|---|---|
| D1 | S3-008 Graf 2005 (292 mm) | Vanes stall near 20 deg; about 13 to 14 deg needed only to hold 9 m/s side wind | CG near lip, ours is far ahead |
| D2 | S3-001 Hayta 2026 (70 mm fan) | Side force peaks near 20 deg while thrust along the axis falls 31% | Small fan, one vane layout |
| D3 | S3-013 Mort 1964 (NASA TN D-1688) | Loss under 10% up to about 20 deg of turning | Large fan |
| D4 | S3-004 patent EP2210812A2 | One servo per vane, may sit inside the vane | Patent, no test data |

Rule D: trim plus control within about 15 deg. No source proves a servo hidden fully in the ring wall of an aircraft this size.

## E. Fan and motor
| # | Source | What it supports | Weak point |
|---|---|---|---|
| E1 | S5-019 UIUC propeller database | Measured thrust and power falling with forward speed | Two blades, open |
| E2 | S5-030 AOS 3220 700KV with 10 in three-blade | 43.6 N at 1,322 W and 54.2 N at 1,968 W, 187 g motor plus propeller | Maker data; 84 C after 15 s full throttle |
| E3 | S5-001 Schubeler 120 mm fan | 57 to 78 N at 3.5 to 5.3 kW, 1,070 g | Maker data |
| E4 | S5-035 JP Hobby 120 mm fan | 73.5 N at 4,972 W | Seller claim |
| E5 | S6-011 Tian 2010 (thesis) | Student-made ring gave only +7% and was removed because of drag and weight | One build |

Rule E: about 250 mm needs roughly 730 W ideal at 40 N against 1,520 W for 120 mm. A larger fan matters more than the ring gain. "No ring" stays in the comparison.

## F. Legs and landing
| # | Source | What it supports | Weak point |
|---|---|---|---|
| F1 | S6-007 and S6-008 Convair XFY-1 models 1954 | Tail-sitter landing and ground behaviour | Heavy propeller aircraft |
| F2 | S6-014 Roark, circular ring formulas | Ring bending when legs push on it | Confirm edition and page |

Rule F: no good source compares truss legs with bent legs. We calculate it ourselves and say so.

## Lead's provisional choice, not approved by the user
Open 10 in three-blade propeller first as baseline, then the same propeller inside a 254 x 140 mm thin ring with a lip of about 13% D radius folded outward as far as drag allows. The ring is kept only if tail force, protection and hover gain together beat its mass, drag and side-wind moment in our simulator.
