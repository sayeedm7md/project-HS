# B overnight decision | 2027-01-01 | before held-out runs

This reconciles DECISION_opus.md and DECISION_astra.md using LIMITS.md. The selection rules below supplement standard v4. Record departures from PROTOCOL.md before running.

## Design and controller
- Concede wing +0 to Opus. Lead with x1.3 vanes 30 mm aft. Moving the wing +30 mm gained only 1/64 strong missions and changes the preferred layout.
- Confirm both wing positions and x1.4 aft 0, wing +0 against original B. Restrict the shortlist to these 3 documented options. Skip any ineligible candidate. If both x1.3 options share a clearance or torque failure, only x1.4 remains, subject to its own checks at 0.40 chord.
- Concede nominal 0% added thrust loss to Opus because 3% is unmeasured. Also run each candidate at 3% loss through gates, stresses and confirmation. Keep the sensitivity visible: failure of any criterion there makes the nominal result conditional on bench thrust measurements. Never choose between loss assumptions by score.
- Concede deferred stage 3. BASE_GAINS already cleared the screened control tests. Freeze numeric gains and model inputs. Only if no candidate qualifies due to control, allow 1 equal-budget retune on 0-23, then repeat gates and confirm on verified-unused 16000-16199. Never reuse confirmation data for tuning.

## F9 and sourcing
- Concede Opus's listed maximum for the v4 peak comparison because v4 explicitly leaves heating open. LIMITS.md records EMAX ECO II 3220 700KV at 8S: 82.8 A peak, 2589 W maximum, duration unknown. Continuous motor capability remains unresolved.
- Keep strict rating evidence. Freeze Lumenier Siege 3-8S, 100 A constant for simulation because LIMITS.md explicitly identifies constant current only for this ESC. Record seller source, date, installed mass and any mass change before running. Keep original B's configuration and assumed-limit failures in the record.
- For this pairing F9 requires unrounded per-motor calm peak <= min(82.8,100) = 82.8 A across both steps. Require matching 8S configuration and current basis. Missing evidence means NOT RUN. Check motor input <=2589 W separately on the same basis. Report stress/random peaks and durations.
- No qualifying ESC has confirmed Iraq delivery. Simulation can assess this named configuration only. Procurement and thermal suitability remain open. No build recommendation. A part or current-cap change requires fresh development and all gates.

## Closure and selection
- Agree with Opus: require V1 (27/27), V2, V3 (0.0005/0.00025 s), V4, complete calm mission at both steps, F1-F9 per v4 including fast F4/F5, and 8/8 safe isolated stresses. Missing required evidence blocks closure.
- Keep Astra's checker corrections because the present median can hide F6 excursions. Use maxima in predefined steady hover and both cruise windows, integration-step peaks and request durations, and all scored metrics for V3.
- Confirm 15000-15199 (200), then final 12000-12399 (400) once for 1 frozen nominal winner and baseline. At both stages pair v4 draws by seed at x1.0 and x1.43 separately. Use v4 safe/full definitions. Count every loss as failure, no drops or repeats.
- Keep Astra's count rule at both pushes: safe and full >= baseline. Also require losses <= baseline at each. A nonsignificant decline cannot establish noninferiority.
- Adopt Opus's strong-push test to guard against chance gains. Require more full passes at x1.43 and exact one-sided McNemar p < 0.05 on paired full outcomes at each stage. Confirmation selects; only the independent final tests the selected design.
- Keep PROTOCOL.md ranking to avoid changing tie rules: most full x1.43, then x1.0, lower mass, cost, build difficulty, better Iraq availability. Exact remaining ties favor wing +0 x1.3, then +30 x1.3, then x1.4.
- Report paired wins/losses, control losses, safe/full counts and Wilson 95% intervals. Report 95% target separately. No survivor means hold final. Final failure means no winner. No changes, switches or reruns after opening final.
- Adopt Opus section 6 screens because they test load and coefficient assumptions. Before confirmation require full-travel clearance and hinge torque margin >=2 with actual linkage and simultaneous vane loads. Resolve contradictions affecting eligibility before proceeding.
- Run small static CalculiX cases, wing polars and 2D vane flow serially. Report idealized loads and coefficient sensitivity only. Separate SITL, hardware, 3D flow and missing checks as NOT RUN until performed. No hardware validation.

## To-do from search/ (proposed script names, no runs here)
1. Create `overnight/freeze_b.py` for part evidence, mass/CG/inertia, geometry, torque, gains and seed ledger. Write `overnight/frozen.json`.
2. Extend `check_design.py` for frozen inputs, corrected V3/F6, F9 and power. Add `overnight/check_b.py` to run it for all cases with NASA data and save separate reports.
3. Create `overnight/crosschecks_b.py` for Opus section 6 loads, material allowables, mesh checks and polar comparisons. Run `python overnight/freeze_b.py`, `python overnight/check_b.py`, then `python overnight/crosschecks_b.py`.
4. Create `overnight/paired_b.py` with manifest lock, exact paired tests, Wilson intervals and single-use final guard. Run `python overnight/paired_b.py confirm` only after prerequisites, then `python overnight/paired_b.py final` only after selection and gate recheck.
