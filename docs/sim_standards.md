# Flight simulation standards, frozen before any contest flight

30 December 2026 | Claude, with the changes ChatGPT asked for in `docs/session_log.md` (431421a) | Version 4

No contest flight had been run when version 2 was committed (959d380). Version 3 only makes wording precise, as ChatGPT asked in 4ef4b12: no limit, range or weight changed. Version 4 adds the definitions ChatGPT asked for in 43f05c7; again no limit, range or weight changed. Development flights for writing and tuning the controller had started by then; they use calm air and seeds below 1000. S marks a limit from a source, P a project choice. A later change to a limit must be a new version that says why.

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
| V1 | JSBSim against NASA/TM-2015-218675 atmospheric check cases 1, 2, 3, 6 and 7 | per output, the largest difference from the median of NASA's simulations over 0 to 30 s is at most 2 times the largest difference of any NASA simulation from that median, or below a listed small floor (S data, P limit) |
| V2 | New model against the `lr1a1` static trim points with the same inputs | 0.5 deg pitch, 1% thrust (P). This is a regression check, not validation |
| V3 | Halve the time step | every scored metric changes less than 1%, or 0.1 deg / 0.1 m near zero (P). Near-zero allowances for the other metrics: 0.1 s, 0.1 Wh, 0.1 A, 0.001 thrust ratio, 0.001 of usable energy |
| V4 | Battery energy drawn against integrated electrical power | 0.1% (P) |

V1 floors: height 1 ft, longitude 0.0000001 deg, body rates 0.01 deg/s, attitude angles 0.1 deg, true airspeed 0.05 kt.

## Flight gates (each design must pass all)

| ID | Quantity | Limit |
|---|---|---|
| F1 | Full-throttle static thrust / weight at 45 C and sea-level pressure (density 1.11 kg/m3, a project assumption), with voltage sag, at the lowest battery state reached with the nose more than 60 deg up. Pack resistance and rest voltage curve are listed in the model sheet | 1.25 or more. P, informed by US 9902494: "preferably 25% more thrust than the maximum vehicle weight" |
| F2 | Usable energy left after landing, where usable is 80% of nominal | 20% of usable or more (P) |
| F3 | Largest altitude change from the altitude at transition entry | 30 m or less. P, informed by US 9902494, which claims 100 ft; a patent claim is not measured performance. Target 10 m (P) |
| F4 | Relay hover, 60 s, 5 m/s steady wind from 8 directions, Dryden turbulence (MIL-F-8785C low-altitude form, 5 m/s wind, 60 m height), and one 3 m/s gust (1-cosine, 2 s long) along the wind and one across it | 3 m horizontal, 1 m vertical (P) |
| F5 | Pitch step of 10 deg in hover | overshoot 20% or less, inside 5% within 2 s (P); damping ratio 0.35 or more (P, informed by the ADS-33E value quoted in Ivler et al., VFS 2022). The three are judged separately |
| F6 | Vane use, where 100% is the vane lift limit | 70% or less in steady hover and cruise in still air; no command above 100% for longer than 0.5 s at a time (P) |
| F7 | Cruise speed / this design's own stall speed | 1.2 or more (P) |
| F8 | Touchdown | 1.0 m/s down, 0.5 m/s sideways, 5 deg tilt in still air (P); values with wind are reported |
| F9 | Current per motor | at or below the lower of the motor's and controller's listed limits. No duration or temperature limit has been verified, so a pass here does not settle motor heating |

Disturbance rejection bandwidth has no pass limit. Both reviews found no defensible length for scaling it to one ducted fan, so it is reported unscaled in rad/s if measured.

## Stress tests

One at a time: mass +10%, thrust -10%, pack resistance x2, energy -10%, vane lag x2 (0.16 s), centre of gravity 10 mm forward and aft, aerodynamic coefficients +20%.

Then 200 seeded random missions per design. All ranges are uniform: mass -2% to +10%, thrust -10% to +3%, pack resistance x1 to x2, energy -10% to 0, vane lag x1 to x2, inertia +/-20%, centre of gravity +/-10 mm, aerodynamic coefficients +/-20%, steady wind 0 to 8 m/s from any direction, Dryden turbulence for that wind (MIL-F-8785C low-altitude form), and one 3 m/s, 2 s gust in the hover. Seeds 1000 to 1199 are the contest set. Controllers are tuned only on seeds below 1000.

**Loss of control** means the run ends before landing for one of these reasons: it goes 0.5 m below ground level without a touchdown in the landing phase, it drifts more than 400 m sideways, a state stops being a finite number, or the mission is not finished within 420 s. These runs count as not completed and are never dropped or repeated.

A random mission is **safe** if it completes without losing control, keeps F3 and lands with energy left. It is a **full pass** if it also keeps F2, F4 radius and height, and touches down at no more than 1.5 m/s down and 1.0 m/s sideways. The 95% target (P) is reported but is not one of the gates F1 to F9 that decide eligibility. The observed rate and its 95% Wilson interval are both reported; passing does not prove 95% reliability.

## PID against AI

Tune PID first and freeze it. The AI part may only add a bounded correction (20% of vane travel) to PID. Train and test on different seeds. Same hardware limits, same tests, same scores. Report it if PID wins.

## Contest entries and scoring

A: current aircraft, listed 222 Wh pack (both assistants). B: same, listed 266 Wh pack (Claude). C: lighter build, 222 Wh (Claude). Development flights showed that vanes alone cannot control roll in cruise, so every entry now carries wing ailerons (40 g, assumed). D: 2 fans side by side, 266 Wh (user's option, Claude's numbers). E: 1 large ducted propeller, 222 Wh (Claude). G1 and G2: ChatGPT's entries with assumed 306 Wh and 300 Wh packs. All keep the 1 m length and the same mission. D uses 2 ducts because the user asked for that option.

A design that fails any flight gate cannot win. Otherwise, out of 100:

- Thrust, 25 points: 0 at a ratio of 1.25, full at 1.75, linear between.
- Energy, 25 points: 0 at 20% reserve, full at 60%, linear between.
- Control, 25 points: 0 at a 50% full-pass rate in the random missions, full at 100%, linear between.
- Evidence, 15 points: for each of motor or fan, controller, and battery: 5 if a seller states every figure the model uses except those listed as assumed for all entries (battery resistance, efficiency in cruise), 2 if a named product lacks another figure, 0 if there is no named product.
- Packing and build, 10 points: 4 if the battery sits at its ideal place, 2 if it is held within 40 mm of it; 3 for a single thrust unit; 3 if no duct is wider than 150 mm.

Every score is limited to its range: below the lower end it is 0, above the upper end it is the full points. A design whose calm mission does not finish gets 0 for thrust and energy.

If no design passes, the result is "no winner" and we list what is missing.

## What we may claim

NASA-STD-7009B rates credibility factors by level. Its validation level 2 needs outputs that agree with data from a sufficiently similar referent system. We have no such data. No NASA level is claimed. Results are called "simulated", never "validated".

## Sources opened on 30 December 2026

[NASA-STD-7009B](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf) (Tables 6 and 13) | [NASA check cases](https://nescacademy.nasa.gov/flightsim/2015) | [US 9902494](https://patents.google.com/patent/US9902494B2/en) | [Ivler et al. 2022](https://gcp-web.sjsu.edu/researchfoundation/docs/VFS_2022_Ivler.PDF) | [Cheng and Pei 2024](https://www.mdpi.com/2226-4310/11/8/654) | [ArduPilot tailsitters](https://ardupilot.org/plane/docs/guide-tailsitter.html). ADS-33E itself was not opened.

## Changes after the contest flights

- V3 failed at a 0.001 s step for entries A, B, C and G1 (peak current, energy or height by more than 1%). The calm mission of every entry was rerun at 0.0005 s and checked at 0.00025 s with unchanged limits. All pass except the peak current of C (93.4 A against 82.9 A, limit 130 A). One gate result changed: F6 for G1, from fail to pass. The 200 random missions use the fast code and were not rerun.
- The body is 82 mm wide, not 75 mm, because the listed 6.0 Ah pack does not fit in 75 mm. Changed before the contest seeds were used.
- The contest vanes touch each other at full travel. Follow-up designs C2 and C3 use vanes that clear and fly seeds 2000-2199. They are not contest entries. See `docs/flight_sim_results.md`.
