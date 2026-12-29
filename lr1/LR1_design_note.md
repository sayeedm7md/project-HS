# LR1: mission-first redesign of the relay tail-sitter

29 December 2026 · Claude · branch `claude/project-thread-kh2kzb` · new files only

Status of everything here: ESTIMATE or SIMULATION. No physical measurement of this airframe exists. Nothing here is validation (team credibility rule: verification kept apart from validation).

## 1. Why the v0.7 concept was set aside

v0.7 (490 mm nose to duct exit, 130 mm thick body, short wing) was sized to a packaging proxy, never to the mission. The mission the team has written in every brief is: vertical take-off, hover climb, transition, long wing-borne cruise out to where ground radios lose contact, relay there, come back. Run through the same sizing code as LR1 (row "v0.7-like ref" in `lr1_results.json`), a v0.7-shaped aircraft gets L/D about 9 and a central radius of about 10 km with no time on station.

## 2. What the public sources say about ducted-fan tail-sitter design

Only material read for this note. Proportions are used as reasoning, not copied.

| ID | Source | What it supports |
|---|---|---|
| P1 | US 9365290 "Vertical take off aircraft", Martin UAV (inventor Stephen Morris per Justia assignee list); USPTO full text | Wing ahead of the duct with the CG between them, CG at a fraction of wing chord for static pitch stability; wing area made larger than a cruise-only aircraft would need, to ease transition; moving the wing forward helps balance the duct's restoring moment but costs high-speed stability; duct replaces tail surfaces and aligns the aircraft to the relative wind; 8 radial vanes with stators ahead of them, vane travel kept within 30 deg; thrust preferably 25% above maximum weight; transition ends when airspeed passes about 125% of stall; a wind estimator turns the belly into the wind before transition. Example figures: overall 98 in, span 108 in, fuselage 66.5 x 8 x 7 in, wing area 1058 in2 (AR about 11). |
| P2 | ASME, "Drone deploys in just minutes but flies for hours" (Martin UAV engineering lead quoted) | Duct gives about half the hover thrust; a stable trim was found from 90 deg nose-up to horizontal; custom autopilot with PID loops; earlier version 8 ft fuselage, 9 ft wing, 65 lb dry. |
| P3 | Siemens Simcenter case study on Martin UAV (femto.eu PDF) | Duct acts as the horizontal tail in cruise; hover wants a thick duct section and cruise wants a thin one; CFD and blade-element screening gave +5.8% hover thrust and -3.8% cruise power. |
| P4 | Wikipedia "Shield AI MQ-35 V-BAT" (current version: 3.8 m length, 2.9 m span, 75 kg, heavy-fuel engine) | Scale reference only. Another site swaps length and span, so these two figures are treated as unconfirmed. |
| P5 | Hogge, J. V., *Development of a Miniature VTOL Tail-Sitter UAV*, MS thesis, BYU, 2008 | Shrouded-prop flying-wing tail-sitter, 1 m span; vane sizing by the area fraction f = 4 n A_v CL_max / (pi D^2), about 0.83 or more for adequate control. |
| P6 | Cheng, Z., Pei, H., "Time optimal altitude-hold flight mode transition strategy for a class of ducted fan tail sitter UAV", *Aerospace* 11(8) 654, 2024 | Single duct with a small front wing, CG between wing and duct, 6 vanes; the duct gives large lift in level flight; small wing chosen for agility, smaller than V-BAT-like designs; economical speed 18 to 22 m/s. Mass and dimensions were not in the part read. |
| P7 | Graf, W. E., *Effects of duct lip shaping...*, MS thesis, Virginia Tech, 2005 | In forward flight and crosswind the duct makes a nose-up moment from lip asymmetry; momentum drag was about 80% of duct drag at alpha 0; vanes could trim the moment but needed large deflections at 30 ft/s. |
| F1 | turbines-rc.com listing, JP Hobby 120 mm 12-blade 12S fan | 7.5 kg at 44.4 V and 4972 W, 710 g with lip. Seller bench data. |
| F2 | hobbyking.com listing, Dr. Mad Thrust 90 mm 12-blade 6S | 3.40 kg max, 2350 W, 645 g. Seller bench data. |

Not public, so not used: V-BAT duct geometry, vane schedules, control laws, wind-tunnel data and mass breakdown.

What we take from them: a slender body that carries the battery and payload forward of the duct, a wing that sits mid-to-aft with the CG between it and the duct, the duct as the only tail, vanes in the fan exit flow for all low-speed control, generous wing area for transition, and a belly-into-wind procedure before transition. What we do differently: electric with one EDF, a straight tapered wing, four small X-fins on the duct that double as legs, and a payload bay at the CG.

## 3. Proposed layout LR1-A

See `img/lr1_layout.png`.

| Item | Value | Tag |
|---|---|---|
| Length, nose to duct exit | 1000 mm | A (team ch1 says fuselage under 1 m) |
| Fuselage | 75 mm max diameter, fineness about 11.6, tail cone into the fan hub | A |
| Fan | 120 mm 12-blade EDF, 12S | S (F1) |
| Duct section | 130 mm long (fan 80 + stators and vanes 50), 136 mm OD | E |
| Vanes | 8 radial, 32 x 48 mm, behind stators, max 25 deg | E; Hogge fraction 0.92 |
| Wing | 1600 mm span, root 230 / tip 127 mm, S 0.285 m2, AR 9.0, MAC 183 mm, MH 45 reflexed airfoil, 4 deg incidence, root LE at 500 mm | A, chosen from the trim sweep |
| Duct fins / legs | 4 in X, 90 mm out, 100/70 mm chord | A |
| Battery | 12S2P high-drain 21700 Li-ion, about 1.70 kg, about 420 mm long, slides to set CG (centre near 350 to 370 mm) | A |
| Payload bay | 565 to 665 mm, just aft of the CG, so a 100 to 300 g relay moves the CG by under 2 mm | A |
| Mass | 4.29 kg (100 g relay), 4.49 kg (300 g) | E, `lr1_sizing.py` |
| CG / neutral point | 554 / 569 mm, static margin 8% MAC | SIMULATION (VLM) |

## 4. Sizing equations and results

Air density 1.11 kg/m3 (hot Baghdad day, E); ISA checks in the code.

Hover. Fan exit annulus A_e = pi/4 (D^2 - d_hub^2) = 0.0089 m2 (hub 55 mm, A). Jet power P_jet = 0.5 T sqrt(T / (rho A_e)). The seller bench point gives an electric-to-jet efficiency of about 0.61, used to turn jet power into battery power. 10% installed thrust loss (E). Max thrust scales with density.

Cruise. Wing CD = CD0(Re) + CL^2 / (pi e AR) with e 0.85; body and duct drag from flat-plate skin friction with Raymer form factors, plus 10% interference. Net thrust T = rho A_e V_e (V_e - V), propulsive efficiency 2V/(V + V_e), fan and motor efficiency in cruise 0.40 to 0.65 (the largest unknown, A).

Mission energy. Usable battery 80%, 20% reserve, vertical phases about 120 s (climb to 60 m, transition, back-transition, descent at 1 m/s) at hover power + 10%.

| Case | T/W hot day | Hover | Best-range speed | L/D | Cruise power | Radius, no time on station | Radius with 20 min loiter on station |
|---|---|---|---|---|---|---|---|
| LR1-A, 100 g relay | 1.43 | 2.64 kW, 60 A | 21.5 m/s | 13.5 to 15.8 | 106 to 196 W | 14 / 28 / 47 km | 0 / 14 / 32 km |
| LR1-A, 300 g relay | 1.36 | 2.83 kW, 64 A | 22 m/s | 13.5 to 15.9 | 113 to 209 W | 12 / 26 / 43 km | 0 / 11 / 28 km |
| LR1-C, 500 mm, 120 fan, 95 mm body, 1.2 m wing | 1.86 | 1.77 kW | 22 m/s | about 12.8 | about 101 W optimistic | 7 / 16 / 27 km | 0 / 1 / 12 km |
| LR1-B, 500 mm, 90 fan | 1.17 (fails 1.25) | 1.68 kW, 76 A | 23.5 m/s | about 11 | about 92 W optimistic | 0 / 2 / 6 km | 0 |
| v0.7-like reference | 1.84 | 1.81 kW | 24.5 m/s | about 8.8 | 170 W | 5 / 10 / 18 km | 0 |

Radii read pessimistic / central / optimistic (cruise efficiency 0.40/0.52/0.65, drag x1.35/1.15/1.00, battery 150/180/200 Wh/kg). Still air, no wind.

Three findings matter more than any single number:

1. Hover costs about 25 times cruise power. One minute of hover on station uses as much energy as about 25 minutes of wing-borne loiter. Hovering 2 minutes at the relay point cuts the optimistic radius from 47 km to 15 km. The relay should circle on the wing at the relay point and hover only to take off and land. This changes the team's earlier "hover at the relay point" wording, so it is a team decision.
2. The vertical phases take about a third of the usable energy (about 89 Wh of 272 Wh optimistic). A faster climb and short transitions pay off directly.
3. Range is most sensitive to fan efficiency at part throttle in cruise, then to drag, then to battery energy density. A thrust-stand run of the actual fan at 5 to 15% thrust, with airflow if possible, is the single most useful measurement.

## 5. Cruise stability and trim (VLM)

AeroSandbox 4.6.2 vortex-lattice method, used as an AVL-type check because no AVL binary was available here (installing AVL would mean running a downloaded program, which needs the team's yes). Model: wing, duct as a 16-panel ring wing, four duct fins; fuselage is not modelled by VLM; fan off. Results in `lr1_vlm_results.json`.

- Neutral point 569 mm from the nose; wing plus fuselage alone 557 mm. The duct and fins move it only 12 mm aft, so the duct is a small tail. The patent's wording (duct as the tail, CG between wing and duct) holds, but the stable CG range is narrow: 5% to 15% margin is 559 to 541 mm.
- With CG at 554 mm (8% margin) the aircraft trims at about 2.7 deg body angle and CL about 0.58, which matches the best-range CL 0.57 from the sizing. That needed a reflexed airfoil (MH 45, CM about -0.01) and 4 deg wing incidence. With a normal cambered airfoil (SD7062) it would not trim at any positive alpha.
- Directional: Cn_beta +0.067 with fins, about zero without them, so the X-fins are needed.
- The powered duct adds a momentum-drag term that should shift the neutral point a little further aft (about 7 mm by hand estimate). Not modelled.

## 6. Transition and wind (first estimate)

`lr1_transition.py`, quasi-static level flight in the pitch plane, hot day, results in `lr1_transition.json` and `img/lr1_corridor.png`.

- From hover the aircraft tilts forward on a powered branch: 74 deg at 6 m/s, 55 deg at 10 m/s, 38 deg at 14 m/s, with thrust falling from 70% to 47% of maximum, because duct momentum drag and the stalled wing carry part of the weight. Between 16 and 18 m/s a wing-borne solution appears (body 5 to 8 deg, thrust about 4%). The transition finishes by pitching down onto that branch; the patent's 125% of stall rule gives about 19 m/s.
- The duct makes a nose-down (restoring) moment that grows with speed. Vane use peaks at about 0.6 to 0.9 of capacity in the 14 to 20 m/s region. With the smaller 36 mm vanes it exceeded capacity, so the vanes were enlarged to 48 mm chord, which also meets Hogge's area criterion.
- The 15 to 20 m/s region, where the wing goes from stalled to attached, is where this model is weakest.

Wind. Holding position in a steady wind with the belly into the wind is the same balance as flying at that airspeed, so the corridor covers it: in 10 m/s the aircraft leans about 35 deg into the wind at 60% thrust. The lip moment from Graf is not included, so the first tests should stay under about 8 m/s until it is measured.

Turning the belly into the wind (roll about the long axis while hovering): roll inertia about 0.08 kg m2, all 8 vanes give about 1.1 N m; keeping half for swirl trim, a 90 deg turn takes about 1 s at full rate, about 3 s at a gentle 30 deg/s. The aircraft does not need to stay wing-edge-on for long.

On the ground, wing face-on, the aircraft tips over in about 7 m/s of wind (feet at 166 mm radius, CG 446 mm up). It needs a launch stand or wider feet, and should stand wing edge-on to the wind until lift-off.

## 7. The length limits

| Limit | What it gives |
|---|---|
| 1 m (team ch1 s1.9, "fuselage shorter than 1 m", endpoints not defined) | LR1-A fits if the 1 m is measured nose to duct exit. Central radius about 28 km with 100 g, 14 km with 20 min on station. |
| 500 mm (user's provisional understanding, no source found) | With a 90 mm fan the thrust margin fails on a hot day and the radius is a few km. With the 120 mm fan the body must grow to about 95 mm to hold even 1 kg of battery, and the central radius is about 16 km with no time on station. Long range and 500 mm do not fit together. |

The team decides which limit applies. LR1-A is drawn to the 1 m reading.

## 8. Evidence gaps

1. Fan performance at part throttle and with forward airflow (largest effect on range).
2. Duct lip moment in crosswind and its effect on hover and transition.
3. Wing behaviour through stall and reattachment in transition.
4. Real masses of printed parts, wing and battery pack; CG range.
5. Battery pack: cell choice, 64 A hover current, heat.
6. Relay payload mass and power draw.
7. Which length limit applies and its endpoints (G1).
8. A powered-model check of the neutral point (fan on).

## 9. Files

`lr1_sizing.py` (mass, hover, cruise, range, sensitivity), `lr1_vlm.py` (VLM stability and trim), `lr1_transition.py` (transition corridor, hover rotation, ground tip-over), `lr1_sketch.py`, results JSON, images. Run with Python 3 and `pip install aerosandbox` (4.6.2 used).
