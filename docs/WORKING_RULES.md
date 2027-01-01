# Working rules

Read this before any task on Project HS or a related engineering, simulation or design task.
It applies to every assistant, model and subagent. A newer instruction from the owner wins; add it here with its date.

## Owner's instructions

Taken from the owner's own messages (date in brackets).

| # | Rule |
|---|---|
| 1 | Compare options by performance, looks and building difficulty, and test them strictly. [2026-12-31] |
| 2 | Show a change both with and without it. [2026-12-31] |
| 3 | Design for average winter and spring winds in open ground in Iraq. A prototype is enough. [2026-12-31] |
| 4 | Base answers on sources and simulation results. Question the design; do not aim only to prove it wrong. [2026-12-31] |
| 5 | Test one subject at a time (control, aerodynamics, mechanics, bending and stress). One mixed test is not accurate. [2026-12-31] |
| 6 | Take one strict source for a test, try several solutions from it, and move to another source only if nothing improved. [2026-12-31] |
| 7 | Use subagents: lighter models for light tasks, stronger models for hard reasoning. Save credits. [2026-12-31] |
| 8 | Say which control system, firmware and tuned numbers are used, and test stability. [2026-12-31] |
| 9 | Explain step by step, for someone without much background. Show the work in an interactive page. [2026-12-31] |
| 10 | A message sent during a task goes in the queue; finish the current task first unless told to start now. [2026-12-31] |
| 11 | Every proposed part must be available, shippable to Iraq, or buildable (also from several ordered parts). Design around what can be had. [2027-01-01] |
| 12 | Automate the testing and its checks; do not hand the owner one manual test after another. [2027-01-01] |
| 13 | State which academically accepted simulation tools are used and what each one checks. Keep to them. [2027-01-01] |
| 14 | Put strict instructions in this repo and check them at the start of related tasks. [2027-01-01] |
| 15 | Keep working unattended until B passes every gate that simulation can judge. [2027-01-01] |
| 16 | Decisions are made by Claude Opus and GPT Astra. This is an instruction, not a suggestion. [2027-01-01] |
| 17 | Give each subagent only what its task needs, with a model that fits it; do not waste credit. [2027-01-01] |
| 18 | Install a missing simulation tool, or do its job in code on the PC. [2027-01-01] |
| 19 | When Claude reaches its limit, GPT finishes the work. [2027-01-01] |

## Results the owner liked

- B layout with the wing on top, close to the ring inlet. [2026-12-31]
- The A and B drawings, except the feet. [2026-12-31]

## How the rules are met (method, not the owner's words)

Tools and gates are defined in `sim_standards.md`. A result may only name a tool that was run on that design.

| Tool | Simulates | Checks |
|---|---|---|
| JSBSim | Motion of the whole aircraft in 6 directions | Full mission, half time step (V3), NASA check cases (V1) |
| Project flight code (`model.py`) | Forces, motor, battery, control; fast | Many random missions, stress cases, gates |
| Trim regression (V2) | Fixed points of the force model | The force code has not changed by accident |
| Energy balance (V4) | Battery energy | Energy used matches power drawn |
| AeroSandbox / NeuralFoil | Wing section and wing polars | Lift, drag, stall values fed into the flight code |
| ArduPlane SITL | Real autopilot software on a model | Autopilot cross-check |
| CalculiX + Gmsh | Structure | Bending, stress, strain |
| OpenFOAM, SU2 | Air flow | Ring, vane and wing flow |

- Every report lists each check as PASS, FAIL or NOT RUN. NOT RUN is never counted as a pass.
- Without hardware measurements a result is "simulated", never "validated".
- Write the pass rule before running. Use tuning, confirmation and final random seeds separately; use final seeds once.
- Each part is marked: seller found, guessed (say so), or buildable.
- Do not change shared design files or push design changes without the owner's approval.
