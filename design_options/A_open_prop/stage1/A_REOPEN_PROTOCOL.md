# Design A: sequential engineering review

Scope: unarmed university relay tailsitter, simulation and source research only. Round 2 used finned A11w. Keep the original finless regression and both round-2 and earlier failure records separate. Keep Design B frozen. Work in `A_program`; no shared design edits or publication.

## What a professor should be able to check

1. State the claim, case, units, source edition and section, inputs, assumptions, and pass rule before a run. Show the unchanged reference and one change per comparison. Keep a table of PASS, FAIL and NOT RUN. An input lacking evidence stays unverified; a missing check cannot pass.
2. Use NASA-STD-7009B for model credibility and traceability. Use the NASA NESC atmospheric check cases for 6-DOF verification. Apply the project's V1-V4, F1-F9, stress cases and scoring as written; these limits are project criteria. Before invoking ASME V&V 10 for structural analysis or ASME V&V 20 for CFD, check the official scope and edition. For electrical and thrust measurement uncertainty, use JCGM 100 where applicable; verify the scope of any motor or ESC standard before applying it. Citing a standard does not establish compliance.
3. Give each test family one governing method/source. Product inputs must refer to the actual part and test configuration. Record source access, model and tool versions, reproduction commands, and uncertainty. Require independent arithmetic and unit checks. Structural and CFD evidence must report relevant mesh or time-step sensitivity, equilibrium or conservation, and comparison to an independent reference where available. Report absent hardware evidence separately from numerical verification.
4. Keep regression, tuning, confirmation and final seeds separate. Audit archived use and reservations before allocation; held-out seeds are single-use. No new flight runs until the same candidate clears the recorded preflight gates. Do not adjust a limit after seeing results.
5. Claude Opus and GPT Astra adjudicate each stage from separate evidence and record disagreements. If a model is unavailable, record that review as unavailable. Use lighter agents for source collection. Report estimates, failed options, build effort, mass, cost and Iraq availability in the closeout and extend the interactive record when there are checked results.

## Work order

| Stage | Evidence required before moving on |
|---|---|
| 1. Propulsion and electrical | Reproduce the legacy 44.57 N estimate and trace its battery inputs. Use a mass-dependent thrust requirement and compare comparable motor, propeller, ESC and battery evidence at the project's F1 conditions. Separate static screening from mission F1 and current/thermal checks. Record any missing evidence. |
| 2. Landing frame | Use the same 72 landing cases and factor of 1.5. Check the complete load path, connections and loaded blade clearance. Carry structural mass forward. |
| 3. Packaging and balance | Search independent pack positions, including both packs ahead of the spar. Check insertion, supports, wiring, cooling, mass moments and CG tolerance. Record the 4-16% nominal margin and reserve above the floor. |
| 4. Vane authority | Use the frozen per-panel 70% cap at both lift factors, 1.0 and 0.6, and account for propulsion torque, support drag, travel, loaded servo torque and interference. Keep nominal and 3% added blockage cases separate. |
| 5. Integration | Freeze one eligible layout before flight comparison. Recheck dependencies changed by integration before spending held-out seeds. |

Stage 1 starts with the round-2 mass of 3.96727 kg. With standard gravity and F1 = 1.25, its thrust requirement is 48.63 N; at +100 g, it is 49.86 N. These are thresholds, not predictions. The 44.57 N reference comes from the legacy battery model at half charge, not a measurement or a formal F1 run. Do not screen out a candidate solely on the earlier 10%/+100 g heuristic. If stage 1 has no evidence-backed candidate, close it as blocked or unverified and quantify the mass or thrust gap before proposing a different architecture.
