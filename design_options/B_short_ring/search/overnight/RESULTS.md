# Aircraft B overnight results · 1 January 2027

[Open the interactive comparison](explorer.html) · [All paired counts and intervals](COMPARISONS.md) · [Decision rules](DECISION_final.md)

**The flight model passed its predeclared comparison. Physical eligibility remains unresolved.** With the wing in its original position, vanes 30% larger and 30 mm farther aft reduced control losses from 169 to 18 in 400 missions under stronger side force. This result assumes no added thrust loss. At 3% loss the design failed the normal-force confirmation rule. Neither value was measured.

The declared 3 mm vane fails the subsequent loaded-clearance check. A different 4.5 mm panel passed a static model, but its actual geometry was never flown in the held-out study. The leg also falls short of the buckling margin and the airflow solver never converged. These simulations cannot establish that a physical aircraft will pass. No build or flight recommendation follows.

## 1. What changed

The original and selected models use the same top wing and the same project cascaded PI/PID controller with frozen BASE_GAINS. The wing stays close to the ring inlet. The vane station moves from 0.985 to 1.015 m. The model adds 25.5 g for vanes and 30 g for the mount, raising mass from 3.6417 to 3.6972 kg. The mass increment was applied at the old station, putting the modeled centre of gravity about 0.45 mm too far forward for that increment. Existing parts that might also move were not traced. Inertia scaling is approximate.

The simulated 100 g relay mission climbs to 60 m, flies 1 km, hovers for 60 seconds, returns and lands vertically. A safe run finishes without loss of control, keeps transition height change within 30 m and lands with energy left. A full pass also requires 20% usable reserve, hover within 3 m horizontally and 1 m vertically, and touchdown at most 1.5 m/s down and 1 m/s sideways. The calm landing gate is stricter.

## 2. One-time final comparison

Seeds 12000–12399, paired by random conditions. The fast flight model varied wind from 0 to 8 m/s and other inputs under standard v4. The stronger case multiplies the modeled side force on the ring by 1.43 at the same wind. It does not establish the frequency of these winds in Iraq.

| Side force | Design | Safe | Full | Full rate (95% Wilson interval) | Control losses |
|---|---|---:|---:|---|---:|
| Normal | Original | 380 | 373 | 93.3% (90.4–95.3%) | 20 |
| Normal | Selected | 392 | 384 | 96.0% (93.6–97.5%) | 7 |
| Stronger | Original | 230 | 218 | 54.5% (49.6–59.3%) | 169 |
| Stronger | Selected | 381 | 370 | 92.5% (89.5–94.7%) | 18 |

**Paired comparison PASS.** Safe and full counts did not fall, and losses did not rise at either push. Normal force gave 14 full passes gained and 3 lost on matching seeds. Stronger force gave 153 gained and 1 lost, with exact one-sided McNemar p ≈ 6.79 × 10⁻⁴⁵, below 0.05. The separate 95% target of 380 was met at normal force and missed by 10 under stronger force. The results do not prove 95% reliability.

## 3. Confirmation and thrust uncertainty

Seeds 15000–15199. Entries are full passes out of 200 at normal / stronger force. Only the selected nominal case and original went to final.

| Vane area · aft shift · wing shift | No added loss | 3% loss | Layout and construction |
|---|---|---|---|
| Original | 189 / 111 | — | Reference geometry |
| ×1.3 · 30 mm · 0 | **196 / 188** | 180 / 170 | Keeps wing position, adds aft support |
| ×1.3 · 30 mm · 30 mm | 194 / 187 | 179 / 173 | Also moves the wing and mount |
| ×1.4 · 0 · 0 | 192 / 184 | 177 / 164 | Longest chord, stiffness and mass conflict |

All three nominal options passed the paired count rule. The first ranked highest at stronger force. Its one-mission advantage over the shifted wing is small. All three loss cases **FAIL** at normal force. For the selected geometry, losses of control rose to 15 versus 6 original, and safe flights fell to 185 versus 193. The actual thrust penalty and the point at which performance changes remain unknown. The confirmation flag carries forward even though final.json reports false in a field that final mode never computes. See [the audit](VERIFY.md).

## 4. Flight and simulator checks

[Saved gate measurements](checks/v13_a30_w0.json) · [Original B](checks/baseline.json) · [Controller gains and electrical durations](COMPARISONS.md)

| Check | Selected model | Evidence |
|---|---|---|
| V1 / V2 | PASS / PASS | JSBSim NASA cases 27/27 outputs and static trim regression 27/27 |
| V3 / V4 | PASS / PASS | JSBSim completed at 0.0005 and 0.00025 s. All scored metrics within tolerance. Electrical energy discrepancy below 0.001% |
| F1 / F2 | PASS / PASS | Hot thrust/weight 1.329 ≥ 1.25 and usable reserve 56.64% ≥ 20% |
| F3 | PASS | Largest calm transition change 1.115 m ≤ 30 m |
| F4 | PASS | Fast model, eight 5 m/s directions with turbulence and gusts. Worst horizontal 0.561 m, vertical 0.248 m |
| F5 | PASS | Hover pitch step overshoot 4.4%, settling 0.50 s, estimated damping ratio 0.71 |
| F6 | PASS | Steady use ≤ 4.83% across hover and both cruise windows. Longest request above capacity 0.256 s ≤ 0.5 s. Original **FAIL** at 0.656 s |
| F7 | PASS | Cruise 23.97 m/s divided by modeled stall 19.18 m/s gives 1.25 ≥ 1.2 |
| F8 | PASS | Calm touchdown 0.501 m/s down, below 0.001 m/s sideways, tilt 0.236° |
| F9 / input power | PASS / PASS | Calm peak 61.081 A and 1982.38 W. **FAIL against assumed 60 A** for 0.347 s |
| Isolated stresses | PASS | 8/8 safe. Mass +10%, thrust −10%, resistance doubled, energy −10%, vane lag doubled, CG ±10 mm separately, aerodynamic coefficients +20% |

On 8S, [EMAX ECO II 3220 700KV](https://emaxmodel.com/motor-detail-dark.html?motor=eco-ii-3220) lists 82.8 A peak and 2589 W maximum. [Lumenier Siege](https://www.lumenier.com/products/lumenier-siege-100a-3-8s-am32-single-esc-ndaa) lists 100 A constant. The frozen rule uses 82.8 A peak. Battery input includes auxiliary loads. Worst stress and final currents were 63.803 and 71.371 A. Peak duration rating, continuous motor capability and heating remain unknown. ESC mass is a guessed 100 g allowance. Iraq delivery is unconfirmed. See [source check](F9_limits.md).

## 5. Independent checks and limits

**ArduPlane 4.7.3 SITL, calm air only.** The selected layout passed with c09 on attempts 17 and 20 in the follow-up ledger. Maximum transition excursion was 29.5 m, leaving only 0.5 m. Relay hold was 85 s and total time 326 s. These deterministic repeats provide one operating example. Original B failed all tried settings. Wind robustness, battery behavior and the physical mixer with this firmware remain NOT RUN. See [SITL](SITL.md) and [c09 settings](COMPARISONS.md). The random study used the separate project controller.

**Structure and airflow.** [Section 5 of the cross-checks](crosschecks/CROSSCHECKS.md) supersedes earlier estimates. Gmsh and CalculiX evaluated simplified static parts using assumed materials and loads.

| Check | Result | Interpretation |
|---|---|---|
| Declared 3 mm vane | FAIL loaded clearance | The [declared linkage](DECISION_blocker.md) assumes eight MG90S servos, a 40% chord hinge, 10/15 mm arms and 80% efficiency. Rigid gap 2.03 mm and torque margin 3.81 pass on paper. A modeled 2.02 mm bend per neighbour consumes the gap. |
| Later 4.5 mm vane | PASS static model only | Balsa/carbon with a 4 mm rod. 3.80 mm rigid gap minus two 0.575 mm bends gives 2.65 mm ≥ 2. Torque margin 3.14. Eight panels weigh an estimated 120.2 g of 129.5 g, leaving 9.3 g for omitted fittings. Different taper, area ×1.305 and centre radius 76.7 vs 74 mm. Airflow and mission performance for this shape are NOT RUN. |
| Spar and strut material | PASS assumed strengths | Generic material comparison only. Actual tube and joint strength NOT RUN. Leg Euler buckling margin 1.46 at assumed 90 GPa **FAIL** against 1.5 and lower at reduced stiffness. |
| PETG motor mount | PASS flat / FAIL upright | 15.8 MPa versus assumed directional allowances of 31 / 12 MPa |
| AeroSandbox / NeuralFoil | PASS section screen | MH45 section shows no >4% lift shortfall. Whole-wing stall NOT RUN. |
| SU2 vane forces | NOT RUN | None of 24 original cases converged. Retry also missed the four-decade residual rule. No independent support for the F6 force model. |
| Other checks | NOT RUN | Installed thrust loss, 3D flow, thermal behavior, fatigue, hardware comparison and local supply of the revised panel materials |

The original eligibility review allowed the flights to proceed using design assumptions before loaded clearance was resolved. Its x1.4 support flag was subsequently withdrawn. The x1.3 flag records that earlier decision and cannot establish loaded clearance. The flight counts stand as a conditional model comparison only.

## 6. Record integrity

[build_results.py](build_results.py) checks all 61 frozen source digests, locks, draws, classifications and paired counts for 2,800 confirmation and 1,600 final records. It rebuilds the [statistical tables](COMPARISONS.md) and [explorer](explorer.html) from saved files without invoking any simulator. No seeds were reopened for simulation, no design was switched and no gains were retuned. The [handoff log](HANDOFF.md) distinguishes finished work from checks that failed or remain unassessed.
