---
name: design-iteration
description: Run one design iteration on any aircraft part in this repo (airfoil, wing, fuselage, duct, fin, vane) - turn a design request into a config, build CAD, run automatic checks and simulation, compare with prototype constraints, then log the findings and propose the next config.
---

# Design iteration loop

Use this whenever the student asks to design, change, check or simulate a part of the
tailsitter prototype. The scripts do the deterministic work; you do the judgment
(what to change, what a failed check means, what to try next).

```
design request -> config (designs/<part>/<id>.yaml) -> CAD -> geometry checks
  -> simulation -> constraint comparison -> report + LOG.md -> next config
```

## Steps

1. **Read the state first.** `python -m workflow list`, the last entries of `designs/LOG.md`,
   and `config/prototype_constraints.yaml`. Do not repeat an iteration that is already logged.
2. **Turn the request into a config.**
   - Changing an existing part: `python -m workflow new designs/<part>/<id>.yaml`
     (copies to the next `_vNNN`, sets `parent`). Edit `params`, and write `changes:` as
     one or two sentences: what changed and why (link it to the previous LOG finding).
   - New part family: copy the closest config, give it a new id `<name>_v001`.
   - One change per iteration where possible, so the cause of a result is clear.
   - Any number that is not measured or sourced is a placeholder: keep `status: illustrative`
     and say so in a comment. Never invent a limit in `prototype_constraints.yaml`; leave
     `value: null` until the student gives one.
3. **Run it.** `python -m workflow run designs/<part>/<id>.yaml` (or `make iter CFG=...`).
   Exit code 1 means at least one check failed; the report is still written.
4. **Read `results/<id>/report.md`** and look at `polar.png` / other plots. For each FAIL decide:
   - bug in the CAD or measurement code (fix the plugin, re-run the *same* config), or
   - a real design/physics finding (keep the config, explain it, change the design in the next one), or
   - a check that is wrong or too strict (fix the check, and say so in the LOG).
   Treat `unknown` as "limit not decided", never as pass.
5. **Write the LOG entry.** In `designs/LOG.md`, under the iteration, replace the three TODO
   lines (never edit inside the `auto` markers):
   - *What failed / what the loop missed*: the failed checks with numbers, plus anything
     important the checks do not cover yet.
   - *Fix*: what you changed (code or design), and the result after re-running.
   - *Next config*: the id and the single change it will test.
6. **Report to the student** briefly: what ran, what the numbers showed, what failed and why,
   the proposed next step. Attach or link the report.

## Rules

- Keep data kinds separate, everywhere: `input_illustrative`, `input_measured`, `analytic`,
  `cad`, `cad_external` (e.g. SolidWorks mass properties), `simulation`. Never call a
  simulation or CAD value a measurement.
- Never claim a run you did not do. If a solver is not installed the report says "skipped";
  repeat that, do not fill in numbers.
- Do not tune tolerances to turn a FAIL into a PASS without writing why in the LOG.
- Sharp trailing edges: build upper and lower surfaces as separate curves that meet at the TE
  (lesson from the SolidWorks NACA 0012 trial). Use `scale=False` for CadQuery spline tangents.
- SolidWorks is for import, assembly, drawings and cross-checks: import the exported STEP and
  add its mass properties to `references:` in the config as `kind: cad_external`.

## Adding a new part type (fuselage, duct, fin, vane...)

Create `workflow/parts/<part>.py` with the same functions as `workflow/parts/airfoil.py`
and register it in `workflow/parts/__init__.py`:

| Function | Returns |
|---|---|
| `build(params)` | geometry object with `.solid` (CadQuery) |
| `export(geom, out_dir, stem)` | dict of written files (STEP at least) |
| `checks(params, geom)` | list of `Check`: analytic or reference value vs value measured on the CAD |
| `simulate(params, geom, sim_cfg, flight, out_dir)` | dict; writes CSV + PNG with `kind=simulation` |
| `sim_checks(params, sim, sim_cfg)` | list of `Check` on the simulation (convergence, sanity, solver vs solver) |
| `sim_summary(sim)` | small dict of key numbers for the LOG |
| `constraint_values(params, geom)` | `bbox_mm`, `mass_g`, and part-specific values |
| `constraint_checks(params, values, constraints)` (optional) | e.g. duct inner diameter vs fan diameter + tip clearance |

Every part needs at least: valid single solid, volume and bounding box against a hand
calculation, and one check that would catch the most likely modelling mistake for that part.
Add a test in `tests/test_workflow.py`.
