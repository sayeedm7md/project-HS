# Design A handover (unarmed university relay tailsitter drone, simulation only)

Claude's weekly limit is nearly used (2027-01-01), so GPT finishes. You are GPT Astra, second decision maker.

Read first: `~\HS-Work\main\docs\WORKING_RULES.md` and `sim_standards.md`, then `PLAN_A.md` (Claude Opus wrote it),
`research\VANES.md`, and `..\B_program\B_STATUS.md`.

1. Review PLAN_A.md; append at most 15 lines headed "Astra review" (AGREE or exact changes, made before any run).
2. Carry out the plan in order. Rules and seeds are fixed before runs; move no limit after seeing results; a fail is a fail.
3. Write only inside A_program (copy code you need; do not edit B_program, GPT_validation or HS-Work). No push, no publishing.
4. Use credit carefully: short outputs; cheaper subagents for simple tasks if you have them. At most 10 worker processes.
5. After each step add a line to the log below. When finished or blocked, write RESULTS_A.md in plain language.

Python: ~\AppData\Local\Temp\opencode\simenv\Scripts\python.exe. WSL Ubuntu micromamba envs fea, cfd, su2.

## Log
- Read rules, standards, plan, vane research and B status. Appended Astra review before runs.
- 2.7 legacy regression PASS. Both original A cases match all archived facts and seven calm fields each. V2 passed 27/27 before changes.
- 2.1 NeuralFoil 0.4.10 section sweep completed. First peak 11 deg. Four-panel mixer and static wake model added for isolated checks.
- 2.2 Both mounts budgeted with MISSING retained. Parts and shipping evidence recorded. Iraq delivery unconfirmed.
- 2.3 Only the finned root mount fits the tested pack/ESC envelopes at 6% and 8%. Tray and finless layouts FAIL. Historical CG samples only.
- 2.4 FAIL for all four. Six of 72 directions/load combinations need cable compression. Independent two-mesh checks run. WSL denied access, Gmsh and CalculiX NOT RUN.
- 2.5 Assumed hinge-load screen PASS. Loaded travel and rate measurements NOT RUN.
- 2.6 Static 0/3% checks only. Flight F1/F9 NOT RUN due to layout failures.
- 2.7 Four unit tests PASS for masses, mixer, loads and seed isolation.
- Stage 0 FAIL for primary and fallback. Stage 1 NOT RUN under the stop rule.
- Stage 2 NOT RUN. No surviving designs for tuning.
- Stage 3 audit FAIL for the original final block. All 400 final seeds appear in 1,600 B overnight flight rows. No fresh or spare seeds used here.
- Stage 3 confirmation and stress flights NOT RUN. No eligible A for paired comparison.
- Stage 4 final NOT RUN. No frozen pair. No winner.
- Wrote RESULTS_A.md, parts.md and A_checks.html. Verified report links, reference hashes, decision data, four unit tests and 36 interactive combinations.
