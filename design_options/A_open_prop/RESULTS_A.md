# Design A results • 1 January 2027

**No winner. Stage 0 failed.** Both servo locations use the same landing gear. In six of 72 landing cases one cable would have to push. A cable can only pull. This rules out the proposed load path under the agreed test, even though the tube itself looks strong enough. Moving the servos or removing the fins does not fix it.

[Explore loads and fit](A_checks.html) · [Parts and sources](parts.md) · [Frozen plan and review](PLAN_A.md) · [Calculation assumptions](stage0_rules.md) · [Log](HANDOFF_A.md)

This is a simulation study of an unarmed university relay aircraft. No hardware was tested. Only the two unchanged reference aircraft flew simulated calm missions for regression. No revised A or paired B flights were run. There is no new ranking of A against B.

## 1. Check the starting point

**PASS.** I used the original HS-Work/claude simulator and archived A gains, copied locally. B's working copy has later changes. Each original A reproduced 26 published facts and seven calm results at the archived precision. The [V2 trim comparison](legacy/verification/trim_regression.csv) passed all 27 points. The four [unit tests](test_rules.py) passed for mass moments, mixer signs, cable forces and seed separation.

| Original only | Mass | Energy left | Transition height change | Time over vane limit | Peak current |
|---|---:|---:|---:|---:|---:|
| A11w, fins | 3.632 kg | 56.9% | 23.9 m | 2.50 s | 65.5 A |
| A11nw, no fins | 3.552 kg | 59.7% | 17.7 m | 1.34 s | 63.7 A |

Both completed the calm mission. Both exceeded the 0.5 s vane limit in the archived metric. The simulator's “full” label alone does not cover every gate. Control used the project's position and velocity loops with acceleration PI, trim tables and attitude PID at a 0.004 s integration step. Exact gains are in [A11w](legacy/gains/OPT_A11w.json) and [A11nw](legacy/gains/OPT_A11nw.json). No autopilot firmware ran. [Regression results and source hashes](regression.json)

## 2. Change one item at a time

The four-arm cage keeps a separate open cross behind the propeller. Root servos use short rods. A fuselage tray hides the servos but adds guides, longer rods and 14 g. Omitting the four fins removes 80 g and simplifies the outline. It also changes the original wing and spar positions. No revised stability advantage was demonstrated.

| Layout | Original → mount only → with listed power parts, kg | Smallest axial gap at 4% / 6% / 8%, mm | Pack and controller check |
|---|---|---|---|
| [Fins, root](A11w_root.json) | 3.632 → 3.506 → 3.314 | −4.11 / 1.52 / 7.15 | FAIL / PASS / PASS |
| [Fins, tray](A11w_tray.json) | 3.632 → 3.520 → 3.328 | −43.43 / −37.77 / −32.12 | FAIL all |
| [No fins, root](A11nw_root.json) | 3.552 → 3.426 → 3.234 | −20.09 / −14.60 / −9.10 | FAIL all |
| [No fins, tray](A11nw_tray.json) | 3.552 → 3.440 → 3.248 | −59.38 / −53.86 / −48.34 | FAIL all |

**Packaging, limited PASS for two positions.** Negative gaps mean overlap or an envelope extending past the bay. The 82 mm body leaves a 78 mm bore. With 1 mm supports, centred packs have 4.00 mm radial clearance and the speed controller has 11.13 mm. Another 1 mm must remain. The controller at its old station overlaps the rear pack by 42.94 mm in the finned root 8% case. Moving it ahead of the spar gives pack centres of 358.75 and 722.35 mm and controller centre 497.12 mm. At 6% these are 364.38, 727.98 and 499.94 mm. Wire routing, cooling, insertion and full mounting details remain open. For the tray, the assumed rod endpoints need at least 335.5 mm around the blade clearance zone, beyond the proposed 300 mm.

| Nominal margin | Spare above 4% | Historical offsets below 4% | Below zero |
|---|---:|---:|---:|
| 4% | 0 points | 85/200 | 45/200 |
| 6% | 2 points | 63/200 | 24/200 |
| 8% | 4 points | 45/200 | 8/200 |

These are [centre-of-gravity offsets](historical_cg_m.json) reconstructed with the original sampler at B's historical indices 18000–18199. All versions use the same mean chord. The counts describe sensitivity around each target, including targets that cannot physically fit. They are not mission outcomes. At 8% the finned target is 585.42 mm from the nose and the finless target is 582.60 mm.

## 3. Landing gear and cage

**FAIL for all layouts.** One leg takes a 1.5 m/s landing over 30 mm. The test applies lateral loads of 0, 25% and 50% of the vertical force at 24 directions. At 50%, the failures are 105°, 120°, 135°, 225°, 240° and 255°. The old model already reported a minimum of −10.07 N at its 4.1 kg sizing mass.

For the finned root case at 240°, the unique force balance calls for 312.86 N tube compression and cable pulls of 211.11 N and **−8.14 N**. Requiring nonnegative pulls leaves at least 4.02 N unbalanced. Across the four layouts, the worst required push is 7.94–8.17 N. This finding applies to the pinned, straight-tube model. A real joint carrying a bending moment would require a different model and evidence.

- **PASS under assumed properties.** Peak compression is 394.7–406.1 N. Pinned Euler capacity is 1,481.56 N at the inherited 90 GPa stiffness. The smallest buckling, compression and positive cable strength factors are 3.65, 10.44 and 2.32 against 1.5. Compression strength of 150 MPa and cable breaking force of 650 N are guesses.
- **Socket strength NOT RUN.** Including the 1.5 factor, the largest tube and cable anchor demands are 609.2 N and 420.1 N respectively. Attachment strength, crushing and fatigue are unknown.
- **CalculiX and Gmsh NOT RUN.** WSL returned access denied, no local Windows solver was found and a local Gmsh install found no available package. The independent [Python stiffness calculation](structure.py) gave [8- and 16-element leg buckling loads](leg_mesh.json) of 1,481.61 and 1,481.57 N. A planar cage quadrant with 20 and 40 elements differed by less than 0.001 mm in peak displacement. The finned root estimate was 1.344 mm during landing and 0.866 mm under the full-power vane load.
- **Assembled loaded clearance NOT RUN.** Static sleeve and cable gaps were 41.57 and 76.15 mm. Estimated cage gaps were 10.77 mm during landing and 10.61 mm at full power against a 10 mm minimum. The isolated frame assumes rigid joints, fixed motor support and no blade flex. The landing equilibrium failed, so these numbers cannot clear the assembly.

## 4. Control, servo load and thrust

**Static trim FAIL under the stated assumptions.** [NeuralFoil 0.4.10](polar.csv) gave the NACA 0012 section a first lift peak of 1.042 at 11° and Reynolds number 130,000. The assumed short-span correction reduces this to 0.239 before the 90% wake factor. The four 50 × 60 mm panels run from 45 to 95 mm radius at a 1,055 mm force station. [Mixer and wake calculation](vanes.py)

At the finned root weight, estimated side force per axis falls from 7.15 N in the eight-panel model to 0.70 N. The model needs 0.126 N m to counter propeller torque and has 0.098 N m available. The request is 128% of available lift, rising to 213% with the 0.6 force factor. Assumed 5° swirl shifts the mechanical request from 14.1° to 19.1° magnitude. Travel alone would hide the lift shortage. Across the four cases nominal demand is 126–128%. The wake, torque and short-span estimates lack matched measurements. No dynamic F6 decision was made.

**Hinge estimate PASS.** At 6 V the X08 limit is 0.0647 N m, 30% of stall. With ±30° travel and 5° adverse swirl the largest hover estimate is 0.0282 N m, versus 0.0246 without swirl. A linear torque–speed estimate gives about 348–349°/s under load. The full-power sensitivity reaches 21.0% of stall. Actual loaded rate, linkage losses and travel are unmeasured. The 0.08 s lag remains assumed.

**Blockage sensitivity only.** At half charge with the original voltage-sag model, static current is 73.32 A. With saturated vane drag included, adding 3% loss reduces thrust from 44.33 to 42.99 N. For the finned root case the ratio falls from 1.364 to 1.323. This fixed battery state cannot establish the lowest nose-up reserve or mission peak current. F1 and F9 remain NOT RUN.

## 5. What stopped and which seeds remain

- **Stage 1 NOT RUN.** The shared leg failure stops both mounts. No lever screens, including legs as cage arms, were eligible.
- **Stage 2 NOT RUN.** No candidates reached retuning. Gains were left unchanged.
- **Stage 3 NOT RUN.** No A candidate reached confirmation, the eight flight stresses or the paired comparison. No Wilson intervals, McNemar results or 190/200 claims are possible.
- **Seed audit FAIL for 12000–12399.** [B's overnight file](../B_program/search/overnight/final_runs.jsonl) already contains all 400 indices in 1,600 mission records, including 214 incomplete flights. The [audit](audit.json) found no named seed hits for 31000–31199 or the designated spare 33000–33399 in 738 readable files. It could not inspect 49 temporary directories or rule out unlabelled or unlogged runs. Recheck before any future allocation. No new confirmation, final or spare missions were flown.
- **Stage 4 NOT RUN.** No frozen pair. For revised A, V1, V3, V4, F1–F9, JSBSim, ArduPlane SITL, OpenFOAM and SU2 are all NOT RUN. V2 passed on the unchanged reference only. B's previous conditional status is unchanged.

The first unresolved design issue is how to carry the six sideways landing loads without asking a cable to push. A revised load path would need a new frozen review. The current stop stands regardless of the uncertain vane model.

## Reproduction

From A_program, use the Python environment in [the handoff](HANDOFF_A.md). Run regression.py, vanes.py, study.py, test_rules.py and explorer.py in that order. Run node verify_page.js for the 36 page combinations. Run audit.py separately for a current read-only inventory of the research tree. All generated results stay in A_program.
