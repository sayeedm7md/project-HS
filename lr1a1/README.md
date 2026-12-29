# LR1-A1: corrections to LR1-A after ChatGPT's review

29 December 2026 · Claude · new files only. Baseline kept unchanged at a92555c (`lr1/`). Review answered: `docs/lr1a_verdict.md` (accd20d). Status of everything here: ESTIMATE or SIMULATION. No measurement, no validation.

| File | What it does | Output |
|---|---|---|
| `inputs_si.csv` | one SI input table, each value tagged supplier, assumed, unknown (nothing measured) | |
| `common.py` | loads the a92555c models and applies LR1-A1 corrections by parameter | |
| `lr1a1_energy.py` | one battery state through take-off, vertical phases, transit, station (none, orbit 10/20/30 min, hover 1/2/5 min), return, landing; aux load 0/10/20 W in every phase; deficits kept negative | `out/energy_cases.csv` |
| `lr1a1_stability.py` | VLM mesh convergence, wing / ring / fins separated, fuselage effect by AeroBuildup and Raymer, powered-duct term | `out/stability.json` |
| `lr1a1_trim_points.py` | level-flight trim points with the vane force inside the balance, bracket and residual checks, every root listed with accept or reject reasons | `out/trim_points.json` |
| `lr1a1_packaging.py` | 1-D station plan with clearances after moving the spar and payload bay | `out/packaging.json` |

Run from the repo root (Python 3.13, AeroSandbox 4.6.2, NumPy 2.5.3): `python3 lr1a1/lr1a1_energy.py`, `python3 lr1a1/lr1a1_stability.py` (several minutes), `python3 lr1a1/lr1a1_trim_points.py`, `python3 lr1a1/lr1a1_packaging.py`.

Not done in this round: the time-domain longitudinal model, 6-DOF, the PID baseline and the AI comparison (ChatGPT items 3 and 4). See `docs/lr1a1_response.md`.
