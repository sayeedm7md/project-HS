# Tailsitter UAV project (graduation project skeleton)

V-BAT-inspired tailsitter VTOL UAV with a wireless relay payload. Fourth-year UAV Systems
Engineering, University of Technology, Iraq. Reverse-engineered from **public information only**.

Core of the project (supervisor advice): design and simulation **matched to the 3D-printed
prototype**. A short preliminary full-scale chapter is included and is **unvalidated**.

> **Status: skeleton.** Every parameter in `config/params.yaml` is an illustrative placeholder.
> Outputs are model estimates and simulations, not measurements. Nothing here is flight-ready
> or production-ready.

## Open question for the team

**Configuration:** earlier team notes record a *Pusher* configuration as agreed; the current
direction is a V-BAT-like *single ducted rotor with exit vanes*. This repo does not decide it.
`layout:` in `config/params.yaml` switches between `ducted_single_rotor` and `pusher`
(sizing, sim and CAD all follow it). Record the supervisor's decision in `docs/` when made.

## Layout

| Folder | What it does | State |
|--------|--------------|-------|
| `config/` | `params.yaml`: single source of requirements and parameters | illustrative values |
| `sizing/` | mass build-up, momentum-theory hover power, cruise power, endurance | working, first-order |
| `cad/` | CadQuery parametric airframe, exports STL per variant | **stub** (proportions only) |
| `sim/` | hover pitch model with vane control, PID baseline, CG-offset case, plots | working, single-axis |
| `relay/` | free-space link budget and radio horizon | working, free space only |
| `docs/` | report outline, source log | drafts |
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
2. Agree the configuration (open question above) with the supervisor.
3. Get the relay payload mass, power and antenna data from the evening team (ICD v0.1).
4. Add a thrust-stand test to measure thrust vs power and fit the figure of merit.
5. Extend the sim to transition and to the AI-control comparison.
