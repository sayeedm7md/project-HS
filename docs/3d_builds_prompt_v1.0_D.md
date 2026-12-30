# 3D Builds prompt v1.0

Do not use. The vanes touch each other and the motor mass is missing. Use `docs/3d_builds_prompt_v1.1.md`.

30 December 2026 | Claude | Written by `flight_sim/make_prompt.py` from entry D (Twin fans side by side, 266 Wh pack), so the drawing and the simulation share one set of numbers.

Paste everything inside the block into a new 3D Builds design. It replaces `docs/3d_builds_prompt_v0.7.md`, which described an older 490 mm layout.

This entry has the highest score of the 7. Simulated results: thrust to weight 1.77 at its lowest, energy reserve 27% of usable, 184 of 200 random missions landed at the pad; all flight gates passed. These are simulation results, not measurements.

2 corrections made while preparing it: the body is 82 mm because the listed 6.0 Ah pack is 73.6 mm corner to corner and does not fit the older 75 mm body, and the vanes reach in to 12 mm from the centre line because 48 mm vanes do not fit between the older 55 mm hub and the duct. The older model drew them 37 mm long.

```text
<task>
Build a full-size 3D Builds concept model of an unarmed relay aircraft for a graduation project, then show it flying its mission in Try it. It is a tailsitter: it stands on its tail, takes off straight up on 2 ducted fans side by side, leans over to fly on its wing, stands up again to hover while it relays a radio signal, then flies back and lands on its tail. It carries only a 100 g radio relay.
The result is for a report and a presentation. It is a concept, not released for manufacture. If a request here cannot be done, say so and leave it out. Do not replace it with something else.
</task>

<scope>
This is the project's own civilian design. It has no weapon, no mount, no release device and nothing that drops. Do not copy the outline or details of the V-BAT or any other military aircraft. Only the order of flight (vertical takeoff, cruise, hover, return, vertical landing) is common to published tailsitters.
</scope>

<setup>
units: "engineering", millimetres everywhere. couldInjure: true. risks: ["injury"], because of the fan and the lithium battery.
Making: a concept. If you need a process: 3D printed duct, vanes, fins and nose, light composite or printed shell and wing skin, bought carbon tube, bought electronics (A). Do not ask about printers or tools.
Model frame: Z up with the aircraft standing on its tail, nose at the top. X runs along the wing, right wing toward +X. The belly faces the front (-Y).
"Station" below means distance from the nose tip toward the tail. Station s is at Z = 1000 - s, so the duct exit is at Z = 0 and the nose tip at Z = 1000. The landing legs end below Z = 0.
Put these sizes in named parameters so a person can change them: body diameter, wing span, root chord, tip chord, wing angle, duct inside diameter, duct outside diameter, vane chord, vane length, battery length, battery station.
</setup>

<sizes>
Each number has a mark: D = design choice used in the simulation, S = seller or maker figure, A = assumed. None has been measured on a real part.
1. Overall: nose tip to duct exit 1000 (D). Do not make it longer. Report the height with legs separately.
2. Body: 82 outside, 2 wall (D). Rounded nose to station 120. Behind the speed controllers, from station 840, it narrows to a 12 thick centre plate at station 895 that joins the 2 ducts.
3. Wing: span 1600, root chord 230, tip chord 126.5, straight taper about the quarter-chord line, MH 45 section (use a 9.85% thick thin-tail section if you do not have its points, and say so), nose of the section turned 4 degrees toward the back of the aircraft (D). Root leading edge at station 565. One 12 carbon tube spar across the body at station 634 (D). Wing halves pull off the spar at the body side.
4. Ailerons: outer 60% of each half span, rear 25% of the chord, hinged, 25 degrees each way (D).
5. Duct: 2 ducts, centre lines at X = -75 and X = +75, 14 apart at the lips. Each 120 inside (S), 136 outside at the lip and slimmer at the exit (A), from station 870 to 1000. Rounded inlet lip. Known problem to show, not hide: about 13% of each inlet lies straight behind the 82 body. Measure the covered share in your model from above and report it. The simulation did not include this loss.
6. Fan and motor: 2 units, turning opposite ways, listed for 120 mm. In each duct draw a hub 55 across from station 890 to 942 and 11 blades with their middle at station 930. Sellers disagree on motor diameter and mass, so mark this part "size to be confirmed". Behind the motor add a tail cone that narrows to 24 across at station 955.
7. Vanes: 8 per duct, spaced 45 degrees around that duct's centre line, in the fan jet behind the motor. Chord 32, length 48, reaching from 12 to 60 from the centre line, 3 thick, pivot line at station 965 (D). Leave 0.5 running gap at the duct wall by trimming the tip, and tell me the final length. Each vane turns 25 degrees each way.
8. Tail: 4 fins in an X at 45 degrees to the wing, on the outside of the duct from station 895 to 995, tip from 925 to 995, reaching 158 from the duct centre line, 2 on the outer side of each duct, each with a landing leg that ends 60 below the duct exit (A). The legs must touch the ground before the duct does.
9. Stators: 4 thin struts per duct between the duct and the motor, between station 942 and 955 or level with the motor, wherever they clear the blades and the vanes (A). They carry the motor.
</sizes>

<parts_inside>
Make every item a separate named part at its true station. Boxes for bought items are right, but give each the real outer size and visible connectors or fixings.
| Part | Size, mm | Centre station | Mass, g | Note |
|---|---|---|---|---|
| Flight controller, GNSS, radio | 65 x 32 x 22 | 80 | 150 | A, bought |
| Companion computer | 40 x 30 x 15 | 120 | 70 | A, bought. Stack it on the flight controller, because the battery starts right behind; report the station you used |
| Battery, 12 cells | 330 x 53 x 51 | 281 | 1723 | Gens ace GEA6012S80SX9GT, maker lists 330 x 53 x 51 mm; resistance assumed, scaled by capacity |
| Relay radio in its bay | 100 x 45 x 32 | 545 | 100 | A. Ahead of the spar, with a door in the belly |
| Speed controller, 2 units stacked to 75 x 42 x 60 | 75 x 42 x 30 each | 800 | 620 | mass S, size A |
| Vane servos, 8 | 23 x 12 x 24 | around the duct, station 920 | 120 total | A. In small fairings outside the duct, 16 vanes but the simulated mass is for 8 servos, so pair each vane with its mirror vane on the other duct by a linkage where it can be done. If it cannot, use 16 servos and report 120 g extra. |
| Aileron servos, 2 | 23 x 10 x 24 | in the wing, station 695, 450 from the centre | 40 total | A |
| Body shell | see sizes | 430 | 493 | A. 2 or 3 sections with joints between battery, spar and relay bay |
| Wing, both halves | see sizes | 665 | 365 | A |
| Duct, vanes, fins, legs | see sizes | 940 | 540 | A |
The simulated aircraft weighs 5.76 kg with 120 g of wiring, and balances at station 616. The battery slides on 2 rails to set the balance, 3 forward and 20 back. It cannot go further forward because the electronics are there. The simulated flight gets worse when the balance point moves 10 forward. Include the rails, a strap and a hatch in the back of the body long enough to take the pack out.
Leave a clear path for the 2 thick battery wires from the pack, past the spar and relay bay, to the speed controllers and on to the motors. Leave cooling air openings for the speed controller.
</parts_inside>

<look>
Clean, smooth and believable, like a small survey aircraft from a good workshop. Warm white shell, mid-grey ailerons and vanes with orange edges so their movement shows, blue battery, green electronics, orange speed controller, yellow relay radio. Show panel lines, hatch screws, hinge lines, servo horns and pushrods. Add no text, flags, military markings or dark grey paint.
</look>

<views>
Save these views: whole aircraft standing; side section on the centre plane; section across the duct at the vanes; exploded along Z in this order from the nose: nose cap, electronics, battery and rails, front shell, spar, wings, relay bay, rear shell, speed controller, duct, motor and fan, vanes and servos, fins and legs.
</views>

<motion>
Joints: 16 vanes, 2 ailerons, 2 fan rotors, relay door, battery hatch, battery slide.
Vane mixing for the Try it tab. Number the vanes by angle a around the centre line, a = 0 on the back of the body. Vane angle = limit(pitch * sin(a) + yaw * cos(a) + 0.6 * roll), each input from -1 to 1, times 25 degrees. Use the same angle for the matching vane in each duct.

Try it: "Fly the relay mission". Follow this table. It comes from a JSBSim run of this same aircraft in still air, so move through these points smoothly and do not invent another path or claim that Try it computed the flight.
| Time, s | Distance out, m | Height, m | Nose above horizon, deg | Airspeed, m/s | Thrust, N | What is happening |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 90 | 0 | 57 | on the pad, nose up |
| 17 | 0 | 34 | 90 | 2 | 56 | vertical climb |
| 34 | 0 | 60 | 90 | 0 | 47 | climb done, nose starts down |
| 38 | 18 | 60 | 51 | 10 | 53 | outbound transition |
| 42 | 81 | 59 | 11 | 22 | 23 | cruise starts |
| 62 | 525 | 60 | 4 | 23 | 4 | cruise |
| 81 | 949 | 60 | 45 | 22 | 66 | nose coming up |
| 93 | 1001 | 60 | 90 | 0 | 68 | hover starts at the relay point |
| 153 | 1000 | 60 | 90 | 0 | 56 | hover done, return starts |
| 161 | 920 | 59 | 12 | 21 | 24 | return cruise |
| 200 | 51 | 60 | 46 | 22 | 67 | nose coming up |
| 212 | 1 | 60 | 90 | 0 | 68 | over the pad, descent starts |
| 255 | 0 | 0 | 90 | 1 | 57 | landed |
During transitions the nose moves smoothly between the angles shown. Draw a landing pad at 0 m and a marked relay point 1000 m out at 60 m height. Shorten the cruise on screen if needed and say that you did. Give the person a play button, a time slider, a speed control and 3 cameras: follow, from the side, relay point.
Show height, airspeed, nose angle and thrust as live numbers, with the words "replay of a simulation, not a measured flight".
</motion>

<checks>
Do these on the finished model and give me the numbers in a short table. If one fails, fix the model and check again. If a check cannot be done, write "not done" and why.
1. Nose tip to duct exit is 1000 within 0.5.
2. No part overlaps another with everything in place.
3. The battery with 1 clearance all round fits through the body, and slides 3 forward and 20 back without touching the electronics or the spar. Its corner-to-corner size is 73.6.
4. All vanes at +25 and at -25 degrees, together and in opposite pairs, clear each other, the tail cone, the duct wall, the stators and the fan.
5. The ailerons clear the wing at both ends of travel.
6. The fan has at least 1 gap to the duct in the model. This says nothing about safe running clearance.
7. The aircraft stands on 4 legs and the duct exit is at least 50 above the ground.
8. Mass and balance from the table above, using the given masses and not the drawn volumes: 5.76 kg, station 616. Report the difference.
Do not run or quote stress, airflow or flight performance results, and do not call the design safe, airworthy, validated or ready to print.
</checks>

<order>
Save after each step so nothing is lost: (1) body, wing, duct and tail outline, (2) parts inside, (3) vanes, ailerons, servos and joints, (4) hatches, fixings and surface detail, (5) saved views, (6) Try it, (7) checks and the safety check. Finish the current step before starting the next.
</order>

<finish>
End with: the check table, the list of sizes you had to choose yourself, anything you could not do, and the 3 facts to confirm first: real motor diameter and mass, real battery size, and real speed controller size. Offer STEP and STL export of the concept.
</finish>
```
