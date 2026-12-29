# LR1-B: the same mission with a 500 mm fuselage and a free wing

29 December 2026 · Claude · new file, adds to `LR1_design_note.md`

Status: ESTIMATE (sizing, packing, transition) and SIMULATION (VLM, fan off). No validation.

Correction to LR1 note section 7: there the 500 mm cases also cut the wing span (0.9 to 1.2 m). The user's limit is the fuselage only, nose tip to duct exit, with the wing free. With the wing free, 500 mm does fit the long-range mission. The LR1-B and LR1-C rows of the first note are superseded by this one.

Script: `lr1b_500.py` (reuses the LR1 sizing and transition models), results `lr1b_results.json`, sketch `img/lr1b_layout.png`.

## Layout (stations from the nose tip)

| Station, mm | Item | Tag |
|---|---|---|
| 0 to 100 | nose: ESC (120 A class), flight controller, receiver, telemetry; GNSS on top | E |
| 100 to 290 | battery 12S2P, 24 x 18650 high-drain cells, 8 per layer (7 around 1, 61 mm bundle) x 3 layers, about 1.20 kg | E; cell to confirm |
| 290 to 305 | wing spar through the body (about 35% root chord) | A |
| 305 to 370 | payload bay, 65 mm long, about 68 mm bore (about 235 cm3) | E |
| 370 to 500 | duct: 120 mm fan (80 mm) + stators and 8 vanes 32 x 48 mm (50 mm), 4 X-fins / legs | S (fan) / E |

Body 75 mm diameter. Wing 1.8 m span, root 170 / tip 111 mm, MH 45, 7 deg incidence, root LE at 237 mm. The root trailing edge would end at 407 mm, inside the duct lip, so the inner 100 mm of each wing root is cut back to end at 360 mm (wing area 0.245 m2 after the cut, AR 13.2).

## Results against LR1-A

| | LR1-A (1000 mm body, 1.6 m wing) | LR1-B (500 mm body, 1.8 m wing) |
|---|---|---|
| Mass, 100 g relay | 4.29 kg | 3.44 kg |
| Battery | 1.70 kg, 12S2P 21700 | 1.20 kg, 12S2P 18650 |
| Thrust / weight, hot day | 1.43 | 1.78 |
| Hover power / current | 2.64 kW / 60 A | 1.90 kW / 43 A |
| Best-range speed, CL | 21.5 m/s, 0.57 | 18.5 m/s, 0.70 |
| L/D (pessimistic to optimistic) | 13.5 to 15.8 | 15.3 to 18.0 |
| Cruise power | 106 to 196 W | 64 to 120 W |
| Stall / end of transition (1.25 Vs) | 15.2 / 19.0 m/s | 14.5 / 18.1 m/s |
| Radius, no time on station (pess / central / opt) | 14 / 28 / 47 km | 13 / 28 / 47 km |
| Radius with 20 min loiter on station | 0 / 14 / 32 km | 1 / 16 / 34 km |
| CG / neutral point / static margin | 554 / 569 mm / 8% | 275 / 283 mm / 6% |
| CG shift, relay 100 to 300 g | under 2 mm | 3 mm (2% MAC) |
| Ground tip-over wind, wing face-on | about 7 m/s | about 10 m/s |

Span sweep for LR1-B (central radius, no time on station): 1.6 m 27 km, 1.8 m 28 km, 2.0 m 30 km. 1.8 m was chosen; 2.0 m gains 2 km for AR 15 and a bigger sail area in hover.

Why LR1-B does about as well: it is 0.85 kg lighter, so hover costs less and less battery is needed, and the short body has less drag. Range comes from the wing, not from body length.

## What is tighter in LR1-B

1. Pitch stiffness. Cm_alpha about -0.46 per rad. Trim CL moves about 0.09 per 1 mm of CG shift near this point, so the CG must be set within a few mm and cruise trim needs wing elevons (trailing-edge surfaces, outer part of the span). In cruise the vanes have only about 0.3 N m, too little to trim alone.
2. Fit. The payload bay is 65 mm long. A relay board plus antenna feed larger than about 235 cm3 does not fit. Smallest fixes, in order: a belly pod under the wing root at the CG; or a 85 mm body (adds about 2% drag in this model). The optional companion computer has no place except the payload bay or a wing-root fairing.
3. Wing-duct junction. The cut-back root ends 10 mm ahead of the duct lip, so the wing root wake enters the fan in cruise. Effect on fan efficiency is unknown.
4. Vane arm is 0.19 m against 0.38 m in LR1-A, but the duct moment arm shrinks too; peak vane use in transition is about 0.6 to 0.75 of capacity on the powered branch, similar to LR1-A.
5. Battery current: 43 A hover from 2P means about 22 A per cell; cells rated at least 30 A continuous are needed (cell choice open).

## What cannot be decided from here

- Real masses of the printed body, wing and duct (the CG and the trim depend on them).
- Fan part-throttle efficiency in cruise, as for LR1-A.
- Relay board size and mass.
- Whether the 500 mm limit really applies and how it is measured (G1 open).
