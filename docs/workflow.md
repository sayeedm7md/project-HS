# Design iteration workflow: why it is built this way

Goal: one loop for every part of the prototype (airfoil first, then wing, fuselage, duct,
fins, vanes): design request -> CAD -> automatic checks -> simulation -> comparison with
prototype constraints -> notes and fixes -> next iteration.

## Decision: skill + scripts + one config per iteration

| Option | Good at | Weak at | Used for |
|---|---|---|---|
| Claude skill only (`SKILL.md`) | judgment: reading results, deciding the next change, writing the log | not repeatable: the same request can produce different steps; nothing runs without Claude | the reasoning part of the loop |
| Scripts only (Python CLI / Makefile) | repeatable, testable, runs without Claude, same numbers every time, citable in the report | cannot decide what to change next or explain a failure | every deterministic step |
| Hybrid (chosen) | scripts do the work, the skill tells Claude how to drive them and what to write | two things to maintain | - |
| Full automation (GitHub Actions on every new config) | runs on push with no one watching | the CI runner needs CadQuery and a Fortran compiler for XFOIL; heavy for now | later, optional |

So:
- `workflow/` (Python): `python -m workflow new|run|list`. Generic runner + one plugin per part
  type in `workflow/parts/`. Exit code 1 on any failed check, so it can be scripted or put in CI later.
- `.claude/skills/design-iteration/SKILL.md`: picked up automatically by Claude Code when this
  repo is open. It tells Claude the steps, the rules on data kinds, and how to add a new part type.
- `designs/<part>/<id>.yaml`: one config per iteration, id like `airfoil_v003`, with `parent`
  and `changes`, so the history of decisions is in git and in `designs/LOG.md`.
- `config/prototype_constraints.yaml`: the limits every part is compared with. `value: null`
  means "not decided" and is reported as `unknown`, never as pass.

## CAD: code first, SolidWorks second

Source of truth is code CAD (CadQuery): parameters come from the config, the model can be
rebuilt and checked automatically, and changes are visible in git. SolidWorks stays for what it
does better: assemblies, drawings, complex surfaces, FEA, and an independent cross-check. The
loop exports STEP for SolidWorks and accepts SolidWorks measurements as `references` with
`kind: cad_external` (the Part18 volume is the first one).

## Simulation tools (what is installed where)

- XFOIL: the MIT download host is blocked from the cloud container, so XFOIL was built from the
  Fortran sources of `xfoil-python` (D. de Vries, GPL, XFOIL 6.99 core) with gfortran. On Windows
  this needs a Fortran compiler; if it is missing the loop marks XFOIL as skipped.
- NeuralFoil (`pip install neuralfoil`): a neural network trained on XFOIL results; runs anywhere
  with numpy. Used as the second solver; disagreement between the two is a check.

Both are 2D panel / boundary-layer level tools. They are not CFD and not a wind tunnel.

## Added 2026-11-29: wing planform (AeroSandbox)

`wing_planform` part: ruled-loft CAD of tapered/swept wings or fins, and AeroSandbox VortexLatticeMethod
+ AeroBuildup for lift/drag/moment vs alpha. No external binary needed. AVL itself is not installed
(MIT host blocked here); AeroSandbox's own VLM is used instead. Known limits are in `designs/LOG.md`
(wing_v001): VLM has induced drag only; AeroBuildup is nonlinear near alpha = 0.
