"""Writes docs/3d_builds_prompt_v1.1.md from the simulated design, so the 3D model and the simulation use the same numbers.
Usage: python make_prompt.py KEY"""
import json, sys
from pathlib import Path
import numpy as np
import trials as TR
from gates import noseup
HERE = Path(__file__).resolve().parent; K = sys.argv[1]; p, i, *_ = TR.nominal(K); it = i["items"]; b = i["batt"]; R = json.load(open(HERE / f"results/{K}_gates.json")); m = R["mission"]
mm = lambda x: f"{1000 * x:.0f}"
L = np.load(HERE / f"logs/{K}_calm_jsbsim.npz")["log"]; N = noseup(L)
def key(t, say): k = int(np.argmin(abs(L[:, 0] - t))); return f"| {L[k,0]:.0f} | {abs(L[k,1]):.0f} | {-L[k,3]:.0f} | {N[k]:.0f} | {L[k,15]:.0f} | {L[k,11]:.0f} | {say} |"
ph, leg, t = L[:, 16], L[:, 24], L[:, 0]; first = lambda q: float(t[np.argmax(q)])
o0, h0, r0, l0 = first(ph == 1), first(ph == 2), first((ph == 1) & (leg == 1)), first(ph == 3)
cr = lambda a, c: float(t[np.argmax((t > a) & (t < c) & (N < 12))]); up = lambda a, c: float(t[np.argmax((t > a) & (t < c) & (N > 45))])
c1, c2 = cr(o0, h0), cr(r0, l0); u1, u2 = up(c1, h0), up(c2, l0)
rows = [key(0, "on the pad, nose up"), key(o0 / 2, "vertical climb"), key(o0, "climb done, nose starts down"), key((o0 + c1) / 2, "outbound transition"), key(c1, "cruise starts"), key((c1 + u1) / 2, "cruise"), key(u1, "nose coming up"), key(h0, "hover starts at the relay point"),
        key(r0, "hover done, return starts"), key(c2, "return cruise"), key(u2, "nose coming up"), key(l0, "over the pad, descent starts"), key(t[-1], "landed")]
half, cr_, tip = p.span / 2, p.cr, p.cr * p.taper; xb, bl = it["battery"][1], b["L"]; spar = 0.569; le = p.xwac + 0.001 - 0.25 * cr_
sec = b["sec"]; bay = "the pack is assumed, not a product you can buy" if "no product" in b["status"] else b["status"]
two = p.nfan > 1; spar = p.xwac + 0.0125; fans = "2 ducted fans side by side" if two else "1 ducted fan"
bodytail = ("Behind the speed controllers, from station 840, it narrows to a 12 thick centre plate at station 895 that joins the 2 ducts" if two else f"Straight to station {1000*p.xin-110:.0f}, then narrowing to 55 where the duct starts at station {1000*p.xin:.0f}")
ductpos = "2 ducts, centre lines at X = -75 and X = +75, 14 apart at the lips" if two else "1 duct on the body centre line"
warn = ("Known problem to show, not hide: about 13% of each inlet lies straight behind the 82 body. Measure the covered share in your model from above and report it. The simulation did not include this loss." if two else "")
servo = ("16 vanes but the simulated mass is for 8 servos, so pair each vane with its mirror vane on the other duct by a linkage where it can be done. If it cannot, use 16 servos and report 120 g extra." if two else "one per vane on its shaft line, between the fins. The simulation had them at 920, which moves the balance about 1")
TXT = f"""<task>
Build a full-size 3D Builds concept model of an unarmed relay aircraft for a graduation project, then show it flying its mission in Try it. It is a tailsitter: it stands on its tail, takes off straight up on {fans}, leans over to fly on its wing, stands up again to hover while it relays a radio signal, then flies back and lands on its tail. It carries only a {1000*it['relay payload'][0]:.0f} g radio relay.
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
Put these sizes in named parameters so a person can change them: body diameter, wing span, root chord, tip chord, wing angle, duct inside diameter, duct outside diameter, vane root chord, vane tip chord, vane root radius, vane tip radius, battery length, battery station.
</setup>

<sizes>
Each number has a mark: D = design choice used in the simulation, S = seller or maker figure, A = assumed. None has been measured on a real part.
1. Overall: nose tip to duct exit 1000 (D). Do not make it longer. Report the height with legs separately.
2. Body: {mm(p.dfus)} outside, 2 wall (D). Rounded nose to station 120. {bodytail}.
3. Wing: span {mm(p.span)}, root chord {mm(cr_)}, tip chord {tip*1000:.1f}, straight taper about the quarter-chord line, MH 45 section (use a 9.85% thick thin-tail section if you do not have its points, and say so), nose of the section turned 4 degrees toward the back of the aircraft (D). Root leading edge at station {mm(le)}. One 12 carbon tube spar across the body at station {mm(spar)} (D). It ends 500 from the centre on each side, where the wing is about 16 thick. Beyond that a tapered 6 strip carries on to the tip. Wing halves pull off the spar at the body side.
4. Ailerons: outer 60% of each half span, rear 25% of the chord, hinged, 25 degrees each way (D).
5. Duct: {ductpos}. Each 120 inside (S), 136 outside at the lip and slimmer at the exit (A), from station {mm(p.xin)} to 1000. Rounded inlet lip. {warn}
6. Fan and motor: {int(p.nfan)} unit{'s, turning opposite ways' if two else ''}, listed for 120 mm. In each duct draw a hub 55 across from station {mm(p.xin+0.02)} to 942 and 11 blades, 118 across the tips (1 gap to the duct), with their middle at station {mm(i['fan']['xfan'])}. Sellers disagree on motor diameter and mass, so mark this part "size to be confirmed". Behind the motor add a tail cone that narrows to 24 across at station 955.
7. Vanes: 8 per duct in the fan jet behind the motor, at 22.5, 67.5, 112.5 and so on around the duct centre line, counted from the back of the body, so none lines up with a fin. Each vane is tapered: chord 15 at 13 from the centre line, widening in a straight line to 36 at 22, then 36 to the tip at 58. 3 thick, turning on a radial shaft at 25% of the chord, shaft line at station 965 (D). Each vane turns 25 degrees each way, with the mixing below. With that mixing neighbours keep at least 2 apart. They would touch if 2 neighbours were driven fully opposite, so never show that.
8. Tail: 4 fins in an X at 45 degrees to the wing, on the outside of the duct from station 895 to 995, tip from 925 to 995, reaching 158 from the duct centre line,{' 2 on the outer side of each duct,' if two else ''} each with a landing leg that ends 60 below the duct exit (A). The legs must touch the ground before the duct does.
9. Body to duct: 4 inlet struts at station 875 to 890, in line with the fins, join the narrowed body to the duct, and 4 stators at station 943 to 954 join the motor to the duct. Each strut is 3 thick (A). They carry the motor, duct, fins and legs. The simulation has no separate loss for these struts: it uses 90% of the seller thrust for all blockage together.
</sizes>

<parts_inside>
Make every item a separate named part at its true station. Boxes for bought items are right, but give each the real outer size and visible connectors or fixings.
| Part | Size, mm | Centre station | Mass, g | Note |
|---|---|---|---|---|
| Flight controller, GNSS, radio | 65 x 32 x 22 | {1000*it['flight controller, GNSS, radio'][1]:.0f} | {1000*it['flight controller, GNSS, radio'][0]:.0f} | A, bought |
{"" if it["companion computer"][0] == 0 else f"| Companion computer | 40 x 30 x 15 | {1000*it['companion computer'][1]:.0f} | {1000*it['companion computer'][0]:.0f} | A, bought. Stack it on the flight controller, because the battery starts right behind; report the station you used |" + chr(10)}| Battery, 12 cells | {bl*1000:.0f} x {sec[0]*1000:.0f} x {sec[1]*1000:.0f} | {xb*1000:.0f} | {1000*it['battery'][0]:.0f} | {bay} |
| Relay radio in its bay | 100 x 45 x 32 | {1000*it['relay payload'][1]:.0f} | {1000*it['relay payload'][0]:.0f} | A. {'Ahead of' if two else 'Behind'} the spar, with a door in the belly |
| Motor and fan | see sizes | 930 | {1000*it['fan and motor'][0]:.0f} | mass S (sellers disagree: 550 or 710), size A |
| Speed controller{', 2 units stacked to 75 x 42 x 60' if two else ''} | 75 x 42 x 30 each | {1000*it['speed controller'][1]:.0f} | {1000*it['speed controller'][0]:.0f} | mass S, size A |
| Vane servos, 8 | 23 x 12 x 24 | around the duct, station 965 | {1000*it['vane servos'][0]:.0f} total | A. In small fairings outside the duct, {servo} |
| Aileron servos, 2, laid flat | 23 x 24 x 10 | in the wing, station {1000*it['aileron servos and linkages'][1]:.0f}, 450 from the centre | {1000*it['aileron servos and linkages'][0]:.0f} total | A |
| Body shell | see sizes | 430 | {1000*it['body shell'][0]:.0f} | A. 2 or 3 sections with joints between battery, spar and relay bay |
| Wing, both halves | see sizes | {1000*it['wing'][1]:.0f} | {1000*it['wing'][0]:.0f} | A |
| Duct, vanes, fins, legs | see sizes | 940 | {1000*it['duct, vanes, legs'][0]:.0f} | A |
The simulated aircraft weighs {i['mass']:.2f} kg: the masses in the table plus 120 g of wiring centred at station 600, and balances at station {1000*i['xcg']:.0f}. The battery slides on 2 rails to set the balance, 3 forward and 20 back. It cannot go further forward because the electronics are there. The simulated flight gets worse when the balance point moves 10 forward. Include the rails, a strap and a hatch in the back of the body long enough to take the pack out.
Leave a clear path for the 2 thick battery wires from the pack, past the spar and relay bay, to the speed controller{'s' if two else ''} and on to the motor{'s' if two else ''}. Leave cooling air openings for the speed controller.
</parts_inside>

<look>
Clean, smooth and believable, like a small survey aircraft from a good workshop. Warm white shell, mid-grey ailerons and vanes with orange edges so their movement shows, blue battery, green electronics, orange speed controller, yellow relay radio. Show panel lines, hatch screws, hinge lines, servo horns and pushrods. Add no text, flags, military markings or dark grey paint.
</look>

<views>
Save these views: whole aircraft standing; side section on the centre plane; section across the duct at the vanes; exploded along Z in this order from the nose: nose cap, electronics, battery and rails, front shell, spar, wings, relay bay, rear shell, speed controller, duct, motor and fan, vanes and servos, fins and legs.
</views>

<motion>
Joints: {8*int(p.nfan)} vanes, 2 ailerons, {int(p.nfan)} fan rotor{'s' if two else ''}, relay door, battery hatch, battery slide.
Vane mixing for the Try it tab. Number the vanes by angle a around the centre line, a = 0 on the back of the body. Use the real vane angles, so a = 22.5, 67.5 and so on. Vane angle = limit(pitch * sin(a) + yaw * cos(a) + 0.6 * roll), each input from -1 to 1, times 25 degrees. {'Use the same angle for the matching vane in each duct.' if two else 'All 8 together make roll.'}

Try it: "Fly the relay mission". Follow this table. It comes from a JSBSim run of this same aircraft in still air, so move through these points smoothly and do not invent another path or claim that Try it computed the flight.
| Time, s | Distance out, m | Height, m | Nose above horizon, deg | Airspeed, m/s | Thrust, N | What is happening |
|---|---|---|---|---|---|---|
{chr(10).join(rows)}
During transitions the nose moves smoothly between the angles shown. Direction: the belly leads out of the climb. After standing up at the relay point the aircraft makes half a turn about its long axis, so its belly faces the pad, and it leaves for the return belly first. Draw a landing pad at 0 m and a marked relay point 1000 m out at 60 m height. Shorten the cruise on screen if needed and say that you did. Give the person a play button, a time slider, a speed control and 3 cameras: follow, from the side, relay point.
Show height, airspeed, nose angle and thrust as live numbers, with the words "replay of a simulation, not a measured flight".
</motion>

<checks>
Do these on the finished model and give me the numbers in a short table. If one fails, fix the model and check again. If a check cannot be done, write "not done" and why.
1. Nose tip to duct exit is 1000 within 0.5.
2. No part overlaps another with everything in place.
3. The battery with 1 clearance all round fits through the body, the hatch and past the rails and nose taper, and slides 3 forward and 20 back without touching the electronics or the spar. Its corner-to-corner size is {1000*(sec[0]**2+sec[1]**2)**.5:.1f}.
4. Move pitch, yaw and roll through -1, 0 and 1 in all 27 combinations. At each one the vanes clear each other, the tail cone, the duct wall, the stators and the fan.
5. The ailerons clear the wing at both ends of travel.
6. The fan has at least 1 gap to the duct in the model. This says nothing about safe running clearance.
7. The aircraft stands on 4 legs and the duct exit is at least 50 above the ground.
8. Mass and balance from the table above, using the given masses and not the drawn volumes: {i['mass']:.2f} kg, station {1000*i['xcg']:.0f}. Report the difference.
Do not run or quote stress, airflow or flight performance results. The only exception is the live numbers of the replay table, with the label given above. Also do not call the design safe, airworthy, validated or ready to print.
</checks>

<order>
Save after each step so nothing is lost: (1) body, wing, duct and tail outline, (2) parts inside, (3) vanes, ailerons, servos and joints, (4) hatches, fixings and surface detail, (5) saved views, (6) Try it, (7) checks and the safety check. Finish the current step before starting the next.
</order>

<finish>
End with: the check table, the list of sizes you had to choose yourself, anything you could not do, and the 3 facts to confirm first: real motor diameter and mass, real battery size, and real speed controller size. Offer STEP and STL export of the concept.
</finish>
"""
q = [f"thrust to weight {m['min_thrust_ratio']:.2f} at its lowest", f"energy reserve {100*m['reserve']:.0f}% of usable", f"{R['random_completed']['count']} of 200 random missions landed at the pad"]
bad = [k for k, v in R["gates"].items() if not v]
DOC = f"""# 3D Builds prompt v1.1

30 December 2026 | Claude | Written by `flight_sim/make_prompt.py` from design {K} ({TR.BY[K]['name']}), so the drawing and the simulation share one set of numbers.

Paste everything inside the block into a new 3D Builds design. It replaces `docs/3d_builds_prompt_v0.7.md`, which described an older 490 mm layout.

This is the follow-up of contest entry C, with vanes that fit. It replaces both v1.0 prompts. Simulated results: {', '.join(q)}; {'all flight gates passed' if not bad else 'gates failed: ' + ' '.join(bad)}. These are simulation results, not measurements.

Corrected after review by both assistants: the motor row was missing from the parts table, the first vanes touched each other near the centre at full steering, 4 servos sat on the fins, and the spar, body-to-duct join and return heading were not described. The body is 82 mm so that both listed packs fit. The vane sizes come from `flight_sim/vane_clearance.py`.

```text
{TXT}```
"""
out = HERE.parent / f"docs/3d_builds_prompt_v1.1.md"; out.write_text(DOC); print(out, len(DOC))
