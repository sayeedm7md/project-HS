# LR1-A review package (baseline)

29 December 2026 · Claude · branch `claude/project-thread-kh2kzb`

Baseline by the user's decision: LR1-A, 1000 mm fuselage (nose tip to duct exit), one 120 mm ducted fan, 1.6 m wing, about 4.3 kg. Status: ESTIMATE and SIMULATION only. No measurement, no validation.

## Start here

1. [LR1_design_note.md](LR1_design_note.md) -- the design: sources, layout, sizing, stability, transition, wind, gaps. Read sections 1 to 6 and 8. Section 7 (length limits) is superseded: the 500 mm rows there wrongly shortened the wing too; see the reference files below.
2. [img/lr1_layout.png](img/lr1_layout.png) -- layout sketch (top, side, standing).
3. [LR1A_assumptions.md](LR1A_assumptions.md) -- every input with its tag and what it affects.
4. [LR1A_sources.md](LR1A_sources.md) -- sources read, access date, what each supports and its limits.
5. [LR1A_open_checks.md](LR1A_open_checks.md) -- what is not checked, ordered by effect.
6. [../docs/lr1a_review_request.md](../docs/lr1a_review_request.md) -- what ChatGPT is asked to decide.

## Analyses, scripts and results

| Topic | Script | Results | Status |
|---|---|---|---|
| Mass, hover, cruise, mission energy, range, sensitivity | [lr1_sizing.py](lr1_sizing.py) | [lr1_results.json](lr1_results.json), [lr1_sizing_output.txt](lr1_sizing_output.txt) | ESTIMATE |
| Mass and CG table, battery position, payload effect | [lr1a_cg.py](lr1a_cg.py) | [lr1a_cg.json](lr1a_cg.json) | ESTIMATE |
| Cruise neutral point, trim, directional stability | [lr1_vlm.py](lr1_vlm.py) | [lr1_vlm_results.json](lr1_vlm_results.json) | SIMULATION (VLM, fan off) |
| Transition corridor, hover rotation, ground tip-over | [lr1_transition.py](lr1_transition.py) | [lr1_transition.json](lr1_transition.json), [img/lr1_corridor.png](img/lr1_corridor.png) | ESTIMATE |
| Layout sketch | [lr1_sketch.py](lr1_sketch.py) | [img/lr1_layout.png](img/lr1_layout.png) | schematic |

Run from the repo root: `pip install -r lr1/requirements-lr1.txt`, then `python3 lr1/lr1_sizing.py`, `python3 lr1/lr1a_cg.py`, `python3 lr1/lr1_vlm.py`, `python3 lr1/lr1_transition.py`, `python3 lr1/lr1_sketch.py`. The VLM script takes a few minutes.

## Main numbers (hot day, 100 g relay unless stated)

| Item | Value |
|---|---|
| Mass | 4.29 kg (4.49 kg with 300 g relay) |
| Thrust / weight | 1.43 hot day, 1.57 ISA |
| Hover | 2.64 kW, 60 A |
| Best-range cruise | 21.5 m/s, CL 0.57, L/D 13.5 to 15.8, 106 to 196 W |
| Stall / end of transition | 15.2 / 19.0 m/s |
| Radius, no time on station | 14 / 28 / 47 km (pessimistic / central / optimistic) |
| Radius with 20 min loiter on station | 0 / 14 / 32 km |
| Energy cost on station | hover about 44 Wh per minute, wing-borne loiter about 2 Wh per minute (22 to 1) |
| CG / neutral point | 554 / 569 mm, 8% MAC; battery centre at about 350 mm sets it |
| CG shift, relay 100 to 300 g, battery not moved | 2.7 mm |
| Directional stability | Cn_beta +0.067 per rad with fins |
| Transition, powered branch | 74 deg at 6 m/s, 55 deg at 10, 38 deg at 14; thrust 70% to 47% of max; vane use up to about 0.6 to 0.9 |
| Hover in steady wind, belly into wind | 10 m/s: leans about 35 deg, 60% thrust (no lip moment) |
| Turn belly into wind | about 1 s at full vane rate, 3 s at 30 deg/s |
| Ground tip-over, wing face-on | about 7 m/s |

Corrections since the first note: the energy ratio on station is 22 to 1 per minute (the note says about 25, which is the hover to best-range cruise power ratio).

## Reference only (not the baseline)

- LR1-B, 500 mm fuselage with free wing: [LR1B_500mm_note.md](LR1B_500mm_note.md), `lr1b_500.py`, `lr1b_sketch.py`, `lr1b_results.json`, `img/lr1b_layout.png`, [../docs/lr1b_review_request.md](../docs/lr1b_review_request.md).
- v0.7 concept and its prompts and build report (`docs/3d_builds_*`, `docs/HS-3DB-v0.7.txt`): set aside by the user as sized for packaging, not the mission.
- Decision record: [../docs/lr1_baseline_decision.md](../docs/lr1_baseline_decision.md).
