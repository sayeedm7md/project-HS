# Design A, round 2 | Approved protocol with Opus amendments
Unarmed university relay tailsitter, simulation only. The 11 binding amendments below control over the original proposal. Append the run log to ../HANDOFF_A2.md.
Preserve round 1 and its failures in [RESULTS_A.md](../RESULTS_A.md). Write only in A_program/round2. No push.
Apply HS-Work/main/docs/WORKING_RULES.md and sim_standards.md v4, [B's protocol](../../B_program/search/PROTOCOL.md) and [light-leg decision](../../B_program/search/final_shape/DECISION_light.md) unchanged.

## Paper checks after approval, before any flight
Start with finned A11w, separate vane cage and short linkages. Complete the installed mass budget below before evaluating either load case. Show each change against its archived baseline in isolation.
**Freeze hover trim at ≤70% of available opposing torque** (≥30% capacity unused) at both 1.0 and 0.6 lift, for all combinations of 0° or adverse 5° swirl and 0% or 3% added blockage.
At each installed weight solve thrust including sag and trim drag. Require |Qres| ≤ 0.70 Qavailable with zero net side force, no stalled panel and travel within ±30°. Count swirl once.
Compare the failed four panels with eight radial NACA 0012 panels, radius 28–97 mm, chord 60 mm, quarter-chord pivots on two open crosses at x=1010 and 1075 mm from nose, four per cross offset 45° between crosses.
Use [vane research](../research/VANES.md) and [stage 0 assumptions](../stage0_rules.md). Integrate local radius × tangential force with NeuralFoil polars at local Reynolds number, finite span, contracted wake, 90% participation and interference between rows.
Scale panel lift, never the required torque. Check mixer signs, skewed wake, supports and swept clearances at opposing extremes. Unresolved interference cannot earn a pass.
Use eight outboard KST X08 V6 servos (8.9 g, 29.5 × 8 × 25 mm each). At 6 V require full-travel hover hinge load ≤30% of 2.2 kgf cm stall. Check loaded rate, linkage, power supply and assumed 0.08 s lag.

### Landing and clearance
Keep [original feet and anchors](../structure.py), 450 mm stance radius and 10/8 mm main tubes. Replace both cables per leg with pinned 8/6 mm carbon push-pull tubes with bonded inserts and double-shear clevises.
Route crossed braces on separate clevis planes. Model actual pin offsets, eccentric loads, joint access and the load path through reinforced anchor brackets to the motor bulkhead, independent of the vane crosses.
At revised mass m, one foot takes F = m(g + 1.5²/(2 × 0.030)) N. Apply lateral 0, 0.25F and 0.50F at 0° to 345° every 15°. Require equilibrium in all 72 cases, including the six prior failures.
Require safety factor ≥1.5 for pinned Euler buckling (K=1), compression, tension, bending and joint failure including pin shear, bearing, socket crushing and pullout. Identify assumed properties and missing allowables.
After both paper checks pass, use Gmsh and CalculiX on two mesh densities for legs, joints and cage. Report convergence, stress, strain, buckling and deflection.
Require ≥10 mm loaded blade clearance to all hardware under landing and full thrust separately, including blade flex. If WSL is denied, prepare runnable meshing and solver scripts for external execution. Pending results stay NOT RUN.

### Installed mass and balance
Use [parts.md](../parts.md). Replace displaced masses, retain MISSING allowances and itemise tubes, fittings, brackets, crosses, panels, servos, leads and mounts. Recompute mass, CG, inertias and drag. Record seller, fabrication or guess and Iraq availability.
Fit two Pichler C7384 packs (each 635 g, 139 × 47 × 48 mm) and Hobbywing 30201700 ESC (180 g, 92.7 × 45.6 × 27 mm) in the 82 mm body, 78 mm bore, x=230–800 mm.
Shift packs together for 4/6/8/10/12% mean chord margins. Try ESC at x=760 mm then in widest free bay. Keep spar clear, 1 mm supports plus ≥1 mm residual axial and radial gaps. Check insertion, wiring and cooling.
Require 4–16% nominal margin. Report spare above 4% and counts below 4% and zero using [200 archived CG offsets](../historical_cg_m.json) only.
**Stop before flights** unless all paper gates in amendment 5 pass on the same layout. Record PASS, FAIL or NOT RUN separately. No substitution or relaxed limits.

## Conditional flight programme
Proposed inclusive seeds are unverified. Reserve 700–763 for screening, 800–823 for tuning, 41000–41199 for confirmation and 42000–42399 for the one-shot final. Exclude 12000–12399 and all previously used blocks.
Before each allocation run round2/audit_A2.py over RingResearch results, logs, ranges and reservations including B. Save audit_A2.json, flag unreadable evidence and lock cleared blocks. Stop on collision or unresolved coverage for fresh review.
Check mass moments, mixer, seed isolation, legacy A11w/A11nw regression and V2 before revised flights. Use model.py, project cascaded PI/PID and sensor errors. Record gains and firmware status. ArduPlane SITL, OpenFOAM and SU2 remain NOT RUN unless executed on this design. Limit to ten workers.
Screen one change at a time with fixed gains and fast F1–F8 at side force ×1.0 and ×1.43. Keep ≥3 net full missions gained in 128 with no gate regression, or a gate fixed with ≤3 lost.
Retune at most two survivors on the same B grid and budget. Freeze one A, gains, model and source hashes before confirmation. Keep [frozen light-leg B](../../B_program/B_STATUS.md) unchanged.
Fly A and B together on identical hashed draws in confirmation and final at both side factors and matched 0% and 3% extra loss. Use unchanged mission, random ranges, safe/full definitions and loss rules. Count every loss, no retries.
Require V1–V4, F1–F9 including eight-direction hover and pitch step, and all eight separate stresses safe. Use JSBSim for verification and final, including half-step and energy checks. Static trim cannot clear F6.
For each loss level require A safe and full counts ≥ B and control losses ≤ B at both factors, plus more full passes at ×1.43 with exact one-sided McNemar p < 0.05.
Report 95% Wilson intervals and the 95% target (190/200 at confirmation) separately. A 3% failure leaves a 0% pass conditional on thrust testing.
Use final seeds once for the frozen pair only. No retuning. Rank eligible designs by full passes at ×1.43 then ×1.0, mass, cost, build difficulty and Iraq availability. If neither qualifies, report no winner.

## Binding amendments before any run
1. Require both total reserve and |lift|/own peak ≤0.70 on every panel, even if travel binds first. Solve for zero net transverse force. Report remaining ±y and ±z authority at constant roll trim, undefined if trim is infeasible.
2. Keep stage 0 slope correction 1/(1+a₀/(π·0.8·AR)), reproducing 1.042 → 0.239 on the old geometry. Any alternative must pass alongside it.
3. Repeat the complete torque matrix for the frozen B geometry as a diagnostic. Stop for review on disagreement with successful B flights. At matched deflections A's flight force must be bounded by the paper force on each panel before screening.
4. Test rank 3 and report condition numbers at each foot and anchor including independent bulkhead reactions. Use measured-from-layout pin spans, K=1, assumed 90 GPa, separate brace compression checks, eccentric moments and assumed static friction μ=0.50. Use guessed tube compression/tension/bending 150 MPa each, steel pin shear 100 MPa, aluminium lug bearing 100 MPa and bending 120 MPa. Require SF ≥1.5 including combined loads.
5. Gates are complete installed accounting, supported fit and insertion route, nominal balance, A torque including panel limits, travel, interference and model bound, servo hinge load, landing equilibrium, rank, friction and hand strength with stated allowables. Require the audit, regression and units too. Missing socket, pullout, bond and other unsupported joint data, measured servo dynamics, cooling, FEA and loaded blade clearance including flex are explicit open conditions for any final claim. No missing result counts as a pass. Known clearance or strength failures stop work. Prepare external solver scripts on WSL denial.
6. Apply identical missing provisions to A and B. In addition to existing motor mount 37.3, cover 12.4, straps 17.6, plug 10.9, cable 70 and wiring 120 g, count nose 20, hub 10, horns/bearings 9.3, ring supports 25 and wing mount 20 g (estimates, credit embedded provisions once). Show frozen B untouched alongside the common accounting. Charge A all distinct hardware. Choose the smallest fitting 4/6/8/10/12% passing the screening gates, using screening only, same position at 3%.
7. At zero extra loss include installed projected drag of crosses, servos and panel profile/induced drag with the same wake and drag convention for B. Include the model loss once. Apply 3% additional loss to gross thrust separately.
8. Confirmation uses all 200 seeds at both factors. Final uses 42000–42199 at ×1.0 and 42200–42399 at ×1.43, paired within each block across A/B and both losses once. Audit records, reservations, sampler indices (including CG), and draw hashes before exclusive locks. Inspect all 49 old errors. Per owner, explicitly unresolved package temp paths may be excluded only for blocks independent of them. Other unresolved coverage or collisions stop allocation. For previously used development indices choose the first clear contiguous blocks of 64 then 24 below 1000, excluding all known uses.
9. Both frozen designs need independent new V1–V4 including JSBSim half-step and energy, F1–F9, and eight safe stresses for confirmation and final. No inherited B passes.
10. The paired rule at each loss is an additional eligibility test for A at confirmation and final. Both designs must independently pass their own required gates. Rank only eligible designs in the specified order. No eligible design means no winner.
11. Retain the original stance for loading. Record a looks penalty for the disliked feet in the comparison, without changing numerical gates or ranking order.

## Opus review (1 Jan 2027, before any calculation or run)
Verdict: AGREE in principle, but make these changes before any calculation or run. No limit is moved: 1.5 m/s over 30 mm, 0/0.25F/0.5F at 24 directions, safety factor 1.5, 10 mm clearance, 30% of servo stall, 4–16% margin, 0.6 lift factor and 5° swirl all match round 1 and sim_standards v4.
1. Torque: also require each panel's trim lift ≤70% of its own lift limit as F6 defines it in model.py. The total torque ratio can hide one panel near stall, or an available torque limited by travel. Report the side force left per axis at trim.
2. Keep round 1's finite-span correction from stage0_rules (peak lift 1.042 → 0.239). If a new method is used, show results with and without it; the more conservative one decides.
3. Run the same paper torque check on frozen B's eight panels, for reporting only. If B fails it yet flies well, the paper model and model.py disagree: stop for review. At equal deflection, A's model.py vane force must not exceed the paper value.
4. Landing: pinned push-pull rods carry both tension and compression, so equilibrium is almost automatic and proves little. Add a rank and condition check at every foot and anchor (members not in one plane), buckling of each 8/6 brace at its real length with the assumed E stated, pin-offset moments, and the ground friction of at least 0.5 that the 0.5F case needs, stated as an assumption.
5. Say now which checks gate flights. Paper equilibrium and hand strength with named assumed allowables may gate. Sockets, pullout and FEA without allowables stay NOT RUN conditions in the final report, as for B's legs. "Loaded structural checks" in line 28 is ambiguous.
6. Mass: use one MISSING-allowance list, with the same items and values, for A and B (nose, hub, horns, ring supports, wing mount, wiring). Add A's rods, clevises, second cross, 8 servos and leads. Fix the margin rule now, for example the smallest of 4–12% that fits and passes, chosen on screening seeds only.
7. Thrust: A's 0% case must include blockage and drag from its own crosses, servos and panels, computed the same way as for B's panels. Otherwise the extra hardware costs A nothing.
8. Seeds: state how 42000–42399 is split, for example 200 per side factor or 400 per case. The audit must open round 1's 49 unreadable temporary directories or treat them as a stop. It must also check the hashed draws and CG-sampler indices, not only named seed numbers.
9. Both frozen designs need the same checks on the new blocks: V1–V4, JSBSim half-step, F1–F9 and the 8 stresses. A check not run for B counts as NOT RUN; B does not inherit earlier results.
10. State whether line 38 decides A's eligibility or the winner. The ranking in line 40 must follow that choice.
11. The owner disliked round 1's feet ("except the feet" in WORKING_RULES). Keep them for the load checks if needed, but record a looks penalty.
