# LR1-A input register

Tags: S sourced (see LR1A_sources.md), E engineering estimate, A assumption chosen by Claude that the team must confirm. "Affects" says which results move if the value changes.

| Input | Value | Tag | Basis | Affects |
|---|---|---|---|---|
| Fuselage length, nose tip to duct exit | 1000 mm | user decision | user: "stick to the 1 meter fuselage" (endpoints taken as nose tip to duct exit, to confirm) | everything |
| Air density, design | 1.11 kg/m3 | E | about 45 C at Baghdad elevation | thrust, hover power, speeds |
| Fan bench point | 7.5 kgf, 4972 W at 44.4 V | S (F1) | seller data | hover power, T/W |
| Fan hub diameter | 55 mm | A | not listed by seller | exit area, hover power |
| Installed thrust kept | 90% | E | inlet blockage by the body, vanes (P7 shows lip sensitivity) | T/W |
| Required T/W | 1.25 | S (P1) | patent "preferably 25% more" | mass limit |
| Electric-to-jet efficiency in hover | about 0.61 | E | derived from F1 bench point with momentum theory | hover power |
| Fan + motor + ESC efficiency in cruise | 0.40 / 0.52 / 0.65 | A | largest unknown; part throttle | range |
| Drag factor on parasite and wing profile drag | 1.35 / 1.15 / 1.00 | A | uncertainty band | range |
| Battery pack energy density | 150 / 180 / 200 Wh/kg | A | high-drain Li-ion pack level; cell to choose | range |
| Usable battery fraction / reserve | 80% / 20% of usable | A | | range |
| Vertical phase time | about 120 s at hover power + 10% | A | climb to 60 m at 2 m/s, transition 10 s, back-transition 10 s, descent 1 m/s | range |
| Loiter power | 1.15 x best-range cruise power | E | about 30 deg bank | time on station |
| Masses | see lr1a_cg.py and lr1_results.json | E | nothing weighed | CG, hover, range |
| Payload (relay) | 100 g placeholder, 300 g upper case | A | shared review placeholder; relay mass unknown | CG, range |
| Wing | 1.6 m, root 230 / tip 127 mm, MH 45, 4 deg incidence, root LE 500 mm | A | chosen by trim sweep | trim, stall, range |
| Airfoil data | MH 45: CL max 1.22 (2-D), CM -0.010 and CD 0.0093 at CL 0.55, Re 2.7e5 | E | NeuralFoil | trim, stall |
| 3-D CL max | 1.05 (transition), 1.15 (sizing) | E | 2-D value minus finite-wing loss | stall, transition |
| Span efficiency e | 0.85 | E | | induced drag |
| Duct section | 130 mm long, 136 mm OD | E | fan 80 mm + stators/vanes 50 mm | NP, drag |
| Vanes | 8 x 32 x 48 mm, CL max 0.85, 4 effective per axis | E | Hogge fraction 0.92 (P5) | control margins |
| Duct fins / legs | 4 in X, 90 mm, chord 100/70 mm | A | directional stability, landing stance | Cn_beta, tip-over |
| Static margin | 8% MAC | A | autopilot-flown concept; P1 says "fraction of chord" only | CG, trim |
| Wind in hover model | belly into wind = flying at that airspeed | E | P1 procedure; no lip moment | wind limit |
