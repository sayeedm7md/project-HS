# Tailsitter UAV project (graduation project skeleton)

V-BAT-inspired tailsitter VTOL UAV with a wireless relay payload. Fourth-year UAV Systems
Engineering, University of Technology, Iraq. Reverse-engineered from **public information only**.

Core of the project (supervisor advice): design and simulation **matched to the 3D-printed
prototype**. A short preliminary full-scale chapter is included and is **unvalidated**.

> **Status: skeleton.** Every parameter in `config/params.yaml` is an illustrative placeholder.
> Outputs are model estimates and simulations, not measurements. Nothing here is flight-ready
> or production-ready.

## Configuration

**Tailsitter with one tail-mounted pusher ducted fan and exit vanes (V-BAT-like)**, chosen by
the student on 2026-11-26. The aircraft sits on its tail; the ducted fan at the tail pushes.
So "pusher" and "ducted fan" are the same design here, not two options.

- `propulsor: ducted_fan` in `config/params.yaml` is the project model: sizing uses ducted
  momentum theory, the CAD stub has the duct ring at the tail, and the sim puts the vanes in
  the duct exit flow.
- `propulsor: open_propeller` removes only the duct from the models. It is a sensitivity check
  (how much hover power and vane authority the duct gives), not an alternative design.
- **Still to confirm:** supervisor (Dr. Huda) approval. Record it in `docs/` when given.

## Design iteration workflow (any part)

```
request -> designs/<part>/<id>.yaml -> CAD -> geometry checks -> simulation
        -> prototype constraints -> results/<id>/report.md + designs/LOG.md -> next config
```

```bash
python -m workflow run designs/airfoil/airfoil_v001.yaml   # or: make iter CFG=...
python -m workflow new designs/airfoil/airfoil_v002.yaml   # copy to airfoil_v003, set parent
python -m workflow list                                    # all iterations + check status
```

- Claude drives it with the skill in `.claude/skills/design-iteration/SKILL.md`.
- Why skill + scripts, CAD choice and solvers: `docs/workflow.md`.
- Prototype limits: `config/prototype_constraints.yaml` (mostly `null` = not decided yet).
- First test: NACA 0012 test section, `airfoil_v001` (free transition) and `airfoil_v002`
  (forced transition). Findings in `designs/LOG.md`.

## Layout

| Folder | What it does | State |
|--------|--------------|-------|
| `config/` | `params.yaml`: single source of requirements and parameters | illustrative values |
| `sizing/` | mass build-up, momentum-theory hover power, cruise power, endurance | working, first-order |
| `cad/` | CadQuery parametric airframe, exports STL per variant | **stub** (proportions only) |
| `sim/` | hover pitch model with vane control, PID baseline, CG-offset case, plots | working, single-axis |
| `relay/` | free-space link budget and radio horizon | working, free space only |
| `docs/` | report outline, source log | drafts |
| `workflow/` | generic design iteration runner + part plugins (`airfoil_section` so far) | working |
| `designs/` | one config per iteration + `LOG.md` | airfoil v001, v002 |
| `results/` | per-iteration report, CSV, plots, STEP (STL is regenerated, not committed) | generated |
| `tests/` | hand-checked values (momentum theory, FSPL), sim settles, CAD exports | 7 tests |

## Run

```bash
python3 -m pip install -r requirements.txt   # cadquery is only needed for the CAD step
make all        # config -> outputs/ (sizing.json, STL files, plots, summary.md)
make test
```

Without `make`: `python3 run_all.py` (add `--skip-cad` if CadQuery is not installed).
Single steps: `make sizing`, `make cad`, `make sim`, `make relay`.
Another config file: `TAILSITTER_CONFIG=path/to/other.yaml make all`.

## Known simplifications

- Sizing: ideal momentum theory with a constant figure of merit; duct modelled only by the
  expansion ratio; parabolic drag polar; no transition energy.
- Sim: pitch axis only, small angles, linear vane lift, no translation, no transition,
  no sensor noise or estimator. Starts trimmed. PID gains from a coarse grid search on this
  illustrative model, not tuned on hardware.
- CAD: cylinders and flat plates for packaging and print-envelope checks, not aerodynamic shapes.
- Relay: free space; no terrain, Fresnel zone, multipath or interference.

## Next steps

1. Replace illustrative masses and geometry with measured values from the printed parts.
2. Get the supervisor's confirmation of the ducted-fan choice and record it in `docs/`.
3. Get the relay payload mass, power and antenna data from the evening team (ICD v0.1).
4. Add a thrust-stand test to measure thrust vs power and fit the figure of merit.
5. Extend the sim to transition and to the AI-control comparison.
