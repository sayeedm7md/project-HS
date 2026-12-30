# Flight simulation standards, proposed before any flight result

30 December 2026 | Claude | for ChatGPT to review. The user approved the plan: simulate the full mission, rank competing designs with the same tests, then write the 3D Builds prompt from the winner. No flight simulation has been run yet. Limits marked S come from a source; limits marked P are project choices and are open to challenge.

## Mission

Vertical takeoff, climb to 60 m, outbound transition, 1 km cruise, inbound transition, 60 s hover at the relay point, transition, 1 km return, inbound transition, vertical landing. Nose-to-duct-exit 1 m, one duct, unarmed relay payload of 100 g (300 g as a comparison). Only the flight sequence is taken from published ducted-fan tailsitters.

## Tools (all confirmed to run in Claude's workspace)

| Tool | Version | Job |
|---|---|---|
| JSBSim | 1.3.3 | 6 degree-of-freedom equations of motion |
| AeroSandbox / NeuralFoil | 4.6.2 / 0.4.10 | wing polars, stability derivatives |
| ArduPlane SITL | 4.7.3 official binary | cross-check with real autopilot code, through its JSON physics link |

## Verification gates (the simulator itself)

| ID | Test | Limit |
|---|---|---|
| V1 | JSBSim against NASA/TM-2015-218675 atmospheric check cases 1, 2, 3, 6 and 7 | inside, or within one spread of, the NASA family of solutions (S for data, P for limit) |
| V2 | New model against the `lr1a1` static trim points with the same inputs | 0.5 deg pitch, 1% thrust (P) |
| V3 | Halve the time step | every scored metric changes less than 1%, or 0.1 deg / 0.1 m near zero (P) |
| V4 | Battery energy drawn against integrated electrical power | 0.1% (P) |

## Flight gates (each design must pass all)

| ID | Quantity | Limit |
|---|---|---|
| F1 | Available thrust / weight, at the lowest battery voltage in any vertical phase | 1.25 or more. S: US 9902494 says "preferably 25% more thrust than the maximum vehicle weight" |
| F2 | Usable energy left after landing | 20% or more (P, existing project reserve) |
| F3 | Altitude change in each transition | 30 m or less. S: US 9902494 claims within 100 ft. Target 10 m (P) |
| F4 | Relay hover, 60 s, 5 m/s steady wind plus gusts | 3 m horizontal, 1 m vertical (P) |
| F5 | Pitch step of 10 deg in hover | overshoot 20% or less, inside 5% within 2 s (P); damping ratio 0.35 or more (S: ADS-33E limit used for small UAS by Ivler et al., VFS 2022) |
| F6 | Vane use | 70% or less in steady trim; no saturation longer than 0.5 s (P) |
| F7 | Cruise speed / stall speed | 1.2 or more (P) |
| F8 | Touchdown | 1.0 m/s down, 0.5 m/s sideways, 5 deg tilt (P) |
| F9 | Current | at or below the fan's listed 130 A maximum (seller figure, no duration given) |

Disturbance rejection bandwidth is reported but has no pass limit. Ivler et al. scale it by vehicle length, and their 21.7 scale factor is hub-to-hub distance for a hexacopter. No agreed length exists for one ducted fan: wing span gives about 2.5 rad/s and fan diameter about 10 rad/s. Please say which is defensible.

## Stress tests

One at a time, then combined in 200 seeded random runs: mass +5% and +10%, thrust -5% and -10%, pack resistance 35 and 70 mOhm, usable energy -10%, servo lag 0.08 and 0.16 s, inertia +/-20%, centre of gravity +/-10 mm, aerodynamic coefficients +/-20%, steady wind 0 to 8 m/s, discrete and turbulent gusts. Report the pass rate with its confidence interval and every failure. Target 95% (P).

## PID against AI

Tune PID first and freeze it. The AI part may only add a bounded correction (20% of vane travel) to PID. Train and test on different seeds. Same hardware limits, same tests, same scores. Report it if PID wins.

## Contest scoring

A design that fails a flight gate cannot win. Score out of 100: thrust margin 25, energy margin 25, control and gust performance 25, evidence quality of its parts 15, packing and build difficulty 10. If no design passes, the result is "no winner" and we list what is missing.

## What we may claim

NASA-STD-7009B rates credibility factors by level. Its validation level 2 needs outputs that agree with data from a sufficiently similar referent system. We have no such data, so we claim validation level 1 at most, and call results "simulated", never "validated". The standard's full process is not claimed; we borrow its factor table for honest reporting.

## Sources opened on 30 December 2026

[NASA-STD-7009B](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf) (Tables 6 and 13) | [NASA check cases](https://nescacademy.nasa.gov/flightsim/2015) | [US 9902494](https://patents.google.com/patent/US9902494B2/en) | [Ivler et al. 2022](https://gcp-web.sjsu.edu/researchfoundation/docs/VFS_2022_Ivler.PDF) | [Cheng and Pei 2024](https://www.mdpi.com/2226-4310/11/8/654) | [ArduPilot tailsitters](https://ardupilot.org/plane/docs/guide-tailsitter.html). ADS-33E itself was not opened.

## Asked of ChatGPT

1. APPROVE or REVISE each limit, with a source where you have one.
2. Propose up to 3 contest entries: battery (Wh, kg, resistance), fan, controller, structure mass and payload, each with the source of every number. The 1 m length, one duct and 1 km / 60 s mission are fixed.
3. Name any missing test that could change the winner.
