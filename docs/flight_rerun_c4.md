# Design C rerun with the hazard changes

30 December 2026 | Claude | Rules: `docs/sim_standards.md`. Code: `flight_sim/designs.py`, entries C4L00 to C4L20 and the retuned C4L00T to C4L10T.

All numbers are simulated. Nothing was built, weighed or flown.

## Result

The 3D model of design C now has a covered motor wire route, an aluminium motor mount, a locked fan, an inlet guard, an arming plug and a clamped battery. The heavier aircraft passes all 9 flight gates only if the inlet guard costs almost no thrust. That pass needs the controller tuned again. At a 3% loss the thrust gate fails with either controller, and the energy gate fails after tuning. The guard's real loss is unknown. Taking the guard off for flight passes all 9 gates at 20.5 m/s cruise, with very little to spare: 8 of 200 random missions are full passes (4%, 95% Wilson interval 2 to 8%).

## What changed in the simulation

| Item | C3 | C4 | Source |
|---|---|---|---|
| Mass | 4.111 kg | 4.318 kg | part volumes in the 3D model, plus 70 g estimated for 0.8 m of arming cable |
| Balance station | 549.0 mm | 550.4 mm | calculated |
| Battery centre | 284 mm | 281 mm, the clamp limit | ideal would be 277 mm |
| Static margin | 8.0% | 7.2% of mean chord | calculated |
| Battery and cable resistance | 35 milliohm | 38 milliohm | assumed |
| Thrust at the same motor power | as before | reduced by 0, 3, 5, 10, 15 or 20% | sweep, not measured |

Vane shape, mission, limits and random seeds (2000-2199) are the same as for C3.

## Controller of C, not changed

| Guard loss | Thrust to weight (1.25) | Energy reserve (20%) | Gates failed | Landed, of 200 | Safe | Full pass |
|---|---|---|---|---|---|---|
| C3, before | 1.36 | 31% | none | 184 | 171 | 63 |
| 0% | 1.27 | 25% | F3 F6 | 151 | 123 | 5 |
| 3% | 1.22 | 22% | F1 F3 F6 | 124 | 95 | 0 |
| 5% | 1.19 | 19% | F1 F2 F3 F6 | 94 | 77 | 0 |
| 10% | 1.12 | 13% | F1 F2 F3 F6 | 34 | 30 | 0 |
| 15% | 1.04 | 2% | F1 F2 F6 | 4 | 4 | 0 |
| 20% | 0.99 | did not finish | F1 F2 F3 F4 F6 F8 | 0 | 0 | 0 |

The height error grows from 3 m to 40 m because the vanes saturate during one of the turns between level and upright flight. With the guard's mass taken out, the same controller stays within 4 m, so these settings sit close to an edge. These runs use a 1 ms step. F3 passes at 15% by chance: a finer sweep gives about 39 m of error from 0 to 12% loss, 6 to 14 m from 15 to 18%, and an unfinished mission at 14%, 19% and 20%. It shows erratic behaviour, with no benefit from lost thrust.

## Controller tuned again

Each case started from the settings of C and got 120 tuning steps on development seeds 0 to 13, then the hover stage. The test seeds were not used for tuning. C3 itself was not tuned again, so the comparison slightly favours C4. Calm missions are judged at 0.5 ms and checked at 0.25 ms; every quantity converged, peak current included.

| Guard loss | Thrust to weight (1.25) | Energy reserve (20%) | Peak current | Gates failed | Landed, of 200 | Safe | Full pass |
|---|---|---|---|---|---|---|---|
| 0% | 1.26 | 23% | 98 A | none | 164 | 140 | 6 |
| 3% | 1.21 | 14% | 103 A | F1 F2 | 118 | 103 | 0 |
| 5% | 1.19 | 16% | 104 A | F1 F2 | 96 | 86 | 0 |
| 10% | 1.12 | 10% | 105 A | F1 F2 | 36 | 31 | 0 |

Tuning removes the height problem. It cannot add thrust. The reserve at 3% is lower than at 5% because each case was tuned separately and spends energy differently.

Of the 140 safe flights at 0% loss, 134 end with less than 20% reserve. Energy, more than control, now holds the full-pass count down.

## How much might the guard cost?

No measurement was found for a ducted fan of this size with a wire guard. 2 rough guides:

- Loss formula for round wire mesh in a pipe, K = 1.3(1-f) + (1/f-1)^2, read on [Engineers Edge](https://www.engineersedge.com/fluid_flow/head_loss_fluid_across_screen_13944.htm), which attributes it to Idelchik. The handbook itself was not checked. With 77 to 80% open area and constant air power it gives a thrust loss of 17 to 20% if air passes the guard at the duct exit speed, and about 10% if the sloped guard's larger area slows it to roughly 0.7 of that. The guard is not a mesh in a pipe, so this is a rough guide only.
- A [forum post](https://rcuniverse.com/forum/rc-jets-120/10506542-turbine-fod-screens-thrust-loss.html) about screens on small jet turbines reports 5 to 10%. It is anecdotal and concerns a different engine.

Both sit well above the roughly 1% that the thrust gate allows.

## Guard off in flight, at 4 cruise speeds

4.281 kg, static margin 8.0%. Each speed was tuned separately with the same budget. Seeds 2000-2199.

| Cruise speed | Thrust to weight | Energy reserve | Peak current | Gates failed | Landed, of 200 | Safe | Full pass |
|---|---|---|---|---|---|---|---|
| 19.5 m/s | 1.27 | 24% | 105 A | none | 161 | 139 | 8 |
| 20.5 m/s | 1.27 | 23% | 103 A | none | 169 | 141 | 8 |
| 21.5 m/s | 1.27 | 19% | 103 A | F2 | 146 | 129 | 1 |
| 22.5 m/s | 1.27 | 22% | 104 A | F4 | 153 | 137 | 1 |

At 19.5 m/s the reserve changes by 0.4 points between the 0.5 and 0.25 ms steps, about 1.7% of its value against a 1% limit. That speed fails check V3, so its gate pass is not reliable and 20.5 m/s stays the baseline. All other quantities converged. Tuning noise is part of these differences, so they do not rank 19.5 against 20.5 m/s. No speed gives a clear gain.

Where the energy goes in the calm mission at 20.5 m/s:

| Part of the mission | Time | Energy |
|---|---|---|
| Climb | 32 s | 25 Wh |
| Both legs, with their turns to and from upright flight | 126 s | 36 Wh |
| Hover at the relay point | 60 s | 44 Wh |
| Descent and landing | 43 s | 32 Wh |

Nose-up flight (more than 60 degrees) takes 123 of 137 Wh. Level cruise needs only about 166 W, so its speed hardly matters. Climb and descent take 57 Wh and look like the better target. The nose-up share is counted from the logged nose angle: 163 s and 122.5 Wh above 60 degrees, 98 s and 15.0 Wh below. About 21 Wh of the legs row is therefore spent nose up, turning to and from upright flight.

## What this means

- With the guard fitted, design C fails the simulated project gates at every tested loss of 3% or more.
- A guard used for bench work and setup and removed before flight takes away its thrust loss and 36 g. The fan is then open in flight, so distance and the arming plug carry the protection: the guard comes off with the plug out, and the plug goes in only when everyone is clear.
- The first test to run is static thrust with and without the guard, using the real battery, controller and duct.

## Review of this report

ChatGPT and the watcher's Claude both answered REVISE (`docs/session_log.md`, vhandoff-c4-guard-thrust). Their wording changes, the air speed assumption, the F3 check, the guard-off case and the cruise speed sweep are included above. They differ on the guard: ChatGPT would cut mass first and keep the guard as a candidate, the watcher's Claude would remove it before flight. The user has not decided.

Next simulation change proposed: faster climb and descent. Both reviewers asked whether the model covers a tail-first descent. It does not: `flight_sim/model.py` treats any downward speed as 0 when it calculates fan power, thrust limit and jet speed at the vanes, and it has no recirculation of the fan's own wake. A faster descent would look cheaper and easier to control than it may be. The descent case is on hold until the model has a sourced or measured descent term. Climb alone can be tested as it stands, but climb rate has no verified upper limit in the project's sources.

## Reply to the C3 review in `docs/c3_design_codex_review.md`

- Confirmed: 48 of the 63 full passes of C3 have a lowest thrust-to-weight below 1.25.
- Peak current of C3 is still not converged at the coarser steps. The retuned C4 values are, at 0.5 and 0.25 ms.
- The 3D model measures 2.39 mm between vanes, 0.72 mm to the duct wall, and finds no contact for the battery box grown by 1 mm per face over its whole slide, for the assumed pack size.
- Not done: a full mission with ArduPlane.
