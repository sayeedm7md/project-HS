# Design A plan: open 11 in propeller (written 2027-01-01, before any A run)
Unarmed university relay tailsitter. Simulation only. Rules: HS-Work\main\docs\WORKING_RULES.md, sim_standards.md (gates F1-F9, V1-V4, stress tests, random ranges unchanged). Decisions need Opus + Astra: Astra must review this plan before any run.
Starting points: options_study.py A11w (fins, 1 tube + 2 cables per leg, feet r 450 mm) and A11nw (no fins). Bent-leg A11/A11n dropped: A11w/A11nw are the later round.

## 1. Vane and servo mounting
Fact from the model: the propeller is at the tail (disc x=0.905 m), so vanes downstream of it need a support that passes outside the blade tips. An aft bulkhead alone cannot reach them.
- **Primary: own 4-arm cage + open cross.** 4 carbon arms run from the motor-mount bulkhead, pass outside the 139.7 mm tip radius and hold an open 4 mm carbon cross about 150 mm behind the disc. 4 radial vanes (r 45-95 mm, chord 60 mm, foam/balsa with wire shafts), each with a root bearing and a tip pivot. 4 KST X08 V6 servos (8.9 g, seller found) sit in root saddles with short rods. Landing loads stay out of the vane path. The mass already carried in the model (arms 90 g + cross 30 g) is replaced by the real budget.
- **Fallback: fuselage servo tray.** The same cage, cross and vanes, but the servos sit on a removable tray in the body, with 180-300 mm guided pushrods along the arms. Use it if servo mass behind the disc breaks the balance margin, or if vibration or packaging rules out the saddles. It costs more backlash; it is flown at vane lag x2 as well as nominal.
- **Rejected as primary: servos clamped to the legs.** Landing shock, leg flex, and leg strength is still NOT RUN on B. "Legs double as the cage arms" (saves about 90 g) is screened only as a lever, and only after the leg FEA in 2.4 passes.

## 2. Model changes required before any A result means anything (each shown with and without, rule 2)
1. **Vanes:** the model's 8 panels (r 28-109 mm, at x=0.985) become the chosen 4-vane geometry, station, force centre and mixer signs. Vane lift and stall come from NeuralFoil section polars at Re about 1.3e5, with a finite-span and wake-overlap factor. The vane cap is screened at x0.6 and x1.0 because no matched source exists (VANES.md). Anti-torque trim (qres) and swirl count towards F6.
2. **Real masses:** the 120 g servos, 30 g cross and vane mass are replaced by the chosen layout (95-130 g budget, itemised). The 175 g motor guess (EMAX 3220 700KV, seller mass not found) is kept but marked guessed. The MISSING-parts list is kept. Each part is marked seller found, guessed or buildable, and checked for Iraq (rule 11).
3. **Battery, CG and packaging (B lesson: margin ended at the 4% floor, pack 0.42 mm clearance, pack overlapped the ESC):** use a real pack and ESC envelope in the 82 mm body, with radial placement, supports and a 1 mm tolerance. Packs are placed by B's rule. Report the nominal margin, its spare above 4%, and how many of the 200 drawn CG samples fall below 4% and below 0, as B did.
4. **Legs (B lesson: buckling rested on a hand estimate):** same 1.5 m/s landing with a 30 mm stop as B. Check Euler buckling (K=1), a compressive strength allowable (seller value, or marked guessed), cable tension and socket load. Use CalculiX + Gmsh at 2 mesh sizes for the leg and the vane cage. Prop-tip clearance to the legs and cage must be at least 10 mm under landing and full-thrust load (P, new).
5. **Servo load:** hinge moment at full deflection in the hover wake (far-wake about 2*vi) must be at most 30% of X08 stall torque (P, new). Record loaded rate and travel; keep the 0.08 s lag marked assumed.
6. **Thrust loss:** on top of the model's vloss, an assumed cage/vane blockage loss is flown at 0% and 3%, exactly the B levels. F1 and F9 are rechecked at 3% (B's 3% case failed the paired rule).
7. **Regression:** before the changes, unchanged A11w/A11nw must reproduce their old facts/calm output, and the V2-style check must pass. Unit tests with no flights cover mass moments, the mixer and seed isolation, as B's test_rules.py did.

## 3. Test plan (same limits as B; pass rules fixed now)
| Stage | What | Seeds | Rule |
|---|---|---|---|
| 0 | Section 2 checks, no flights | none | each PASS/FAIL/NOT RUN; any FAIL in 2.3-2.5 stops the layout; switch to the fallback |
| 1 Screen | A11w vs A11nw, then one lever at a time: fallback mount, vane cap x0.6, vane area x1.3, legs-as-arms, pack margin 4/6/8% | 200-263 at side push x1.0 and x1.43 (same as B) | B's PROTOCOL rule: keep a lever if it gains at least 3 full missions net of 128 and fails no gate the baseline passes, or fixes a failed gate while losing at most 3 |
| 2 Retune | best 2 A candidates, options_study.py `tune` with the same grid and budget that produced B's gains | 0-23 | gains frozen after this stage |
| 3 Confirm | A pick at 0% and 3% loss, plus frozen B at 0% and 3%, flown on the same seeds (paired) | 31000-31199, fresh; stress tests | A eligible only if calm F1-F9 all pass and all 8 stresses are safe. Then rank as in B's PROTOCOL: full passes at x1.43, then at x1.0, then mass, build, availability. Report each difference with an exact McNemar test, Wilson intervals, the 95% target, and 190/200 |
| 4 Final | one frozen A and frozen B, once | 12000-12399 (B's reserved final, used once for both) | JSBSim, V3 and V4 on both, same gates; no retuning after |

- Before stage 3, an audit script confirms that 31000-31199 and 12000-12399 appear in no result file. Used blocks found: 1000-1199, 2000-2199, 3000-3099, 11000-18199 (various), 26966-26979. Seeds 33000-33399 are the spare if the audit fails.
- A passes only its own gates; failing any gate cannot be rescued by score. If neither A nor B passes, write "no winner" and list what is missing.
- Tools: model.py for the fast runs, NeuralFoil for vane polars, CalculiX + Gmsh for legs and cage, JSBSim for the final. OpenFOAM/SU2 wake and ArduPlane SITL stay NOT RUN unless they are run; NOT RUN never counts as a pass. All results are "simulated", not validated.
- Efficiency: stage 0 on a light model; 15 workers; screen at most 8 cases x 128 flights before any confirmation.

## Astra review
AGREE with Opus, with these clarifications before any run (2027-01-01).
Use at most 10 workers per handoff. Reproduce legacy calm only for regression before changing the model.
No candidate flight in stage 0. Check both mounts and both fin options. A shared stop failure blocks both mounts.
Use 4/6/8% pack targets with common axial shifts. Require 1 mm remaining inside the body after supports, no overlap.
Use B's single-leg load assumptions and 1.5 strength/buckling factor. Report solver convergence and assumptions separately.
Use the original straight-leg geometry, no silent resizing. Include cables in the clearance check.
Use the selected supplier voltage for stall torque. Report inferred loaded speed separately from measurements.
No final seeds for a partial pair. Keep the stated spare block unused unless needed and audited.
