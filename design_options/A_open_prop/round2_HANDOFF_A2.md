# Design A, round 2 (unarmed university relay tailsitter drone, simulation only)

Owner approved round 2 (2027-01-01). Read `C:\Users\mozel\HS-Work\main\docs\WORKING_RULES.md`, `sim_standards.md`, `RESULTS_A.md`, `PLAN_A.md`.
Round 1 failed and stays on record. Do not overwrite its files; write round 2 in `round2\`.

## Phase 1 (this run): write `round2\PLAN_A2.md` only (max 45 lines), then stop. Claude Opus reviews it before any run.
- Landing load path without a cable that must push (stiff push-pull struts or another buildable layout). Same load cases and safety factors.
- Vanes that can cancel propeller torque with margin (bigger, or 8). Fix the required margin before calculating, including the 0.6 lift factor case. Paper check first; flights only if both pass.
- Mass, balance margin, pack and speed-controller fit with real part sizes.
- Fresh seed blocks (12000-12399 and B's other blocks are used); name the audit. Same pass limits as B; A and frozen B flown together.
- WSL may be denied in your sandbox: then write the CalculiX/Gmsh scripts so they can be run outside it.
No limit is moved to make a design pass. Write only inside A_program. No push. Use credit carefully.

## Run log
- Read PLAN_A2 including Opus, owner rules, v4, round 1 plan and results, B protocol, decision and status.
- Before any runs, applied amendments 1–11 to round2/PLAN_A2.md and recorded each in round2/CHANGES.md. Fixed the final split, gates, installed provisions and eligibility.
- WSL enumeration denied (E_ACCESSDENIED), no native gmsh or ccx on PATH. External scripts required. No solver result.
- Retried all 49 earlier directory reads. All still denied. Scoped the 8 pip and 41 B scratch paths using their parent runs. Kept every path in audit_A2.json.
- Audited results, ranges, reservations, logs, hashes and CG indices. Excluded training and validation 100-939. Distinguished this run's prompt and motor current from recorded missions. The first two scans made no reservation.
- First regression temp copy denied before copying. Used an ordinary private reference directory instead. Both unchanged calm cases, archive digests, 27 V2 and four unit checks passed.
- Re-audited and created seeds_A2.lock exclusively for 24-87, 940-963, 41000-41199 and final 42000-42199 / 42200-42399. Matched 11328 archived draw rows. No mission draw consumed.
- Repeated reference checks after reservation. All passed again. No candidate ran.
- Installed the common list and replaced displaced hardware. The initial 90 g rail estimate understated the specified box section. Recomputed the beams from length, section and aluminium density before hover. Updated mass 3.96727 kg, then repeated all fit and landing cases with unchanged limits.
- No simultaneous fit and balance at 4/6/8/10/12%. Used only the archived 200 CG offsets. No screen position selected.
- All 72 forces and moments balance with assumed friction. Twelve joint rank checks and member checks pass, anchor beam bending fails. Loaded blade clearance and unsupported joints remain open.
- Reproduced the round 1 NeuralFoil correction. Solved the eight hover combinations for old four, mass-matched four, revised eight, frozen B and common-accounting B. A8 fails at reduced lift, and needs more than half-charge static thrust at both lift factors. Frozen B passes the paper matrix.
- Evaluated individual lift fractions, mixer signs, residual side authority, 5 m/s wake displacement and the inherited force bound. Static clipping only, no revised flight model accepted.
- At the greatest requested hover load the 1:1 hinge estimate passes. Measured lag, linkage loss and simultaneous servo supply remain open.
- Prepared fea_A2.py and run_fea.sh for two external meshes per component. No Gmsh or CalculiX result claimed.
- Static sweep check found 4.43 mm axial and 3.37 mm same-row panel space but a 0.75 mm brace-to-arm clash at the assumed arm orientation. Support fit FAIL.
- Added a native PowerShell runner as well as Bash. Python and PowerShell parsed. Git Bash failed to start its signal pipe, so neither external solver route is verified here.
- Stage 1 screening NOT RUN on paper failure. Stage 2 retuning NOT RUN. No candidate, gains or model frozen.
- Stage 3 confirmation, fresh A and B V1-V4, F1-F9, and eight separate stresses NOT RUN. No paired losses or comparisons.
- Stage 4 one-shot final NOT RUN. No held-out missions consumed, no retries, no winner. No SITL or CFD.
- Wrote round2/RESULTS_A2.md and checks_A2.html. Verified all links, the 11 change lines and the reservation digest. Five new unit checks passed, and 117 data views were exercised with Node.
- Automatic policy blocked cleanup of the generated reference copy and numerical cache. Left them in round2 (about 4.2 MB). Preserved results and the exclusive unused lock. No publication or push.
