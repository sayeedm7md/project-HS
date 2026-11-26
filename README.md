# Tailsitter UAV project (graduation project skeleton)

V-BAT-inspired tailsitter VTOL UAV with a wireless relay payload. Fourth-year UAV Systems
Engineering, University of Technology, Iraq. Reverse-engineered from **public information only**.

Core of the project (supervisor advice): design and simulation **matched to the 3D-printed
prototype**. A short preliminary full-scale chapter is included and is **unvalidated**.

> **Status: skeleton.** Every parameter in `config/params.yaml` is an illustrative placeholder.
> Outputs are model estimates and simulations, not measurements. Nothing here is flight-ready
> or production-ready.

## Configuration

**Chosen: single ducted fan with exit vanes (V-BAT-like)**, decided by the student on
2026-11-26. This is the default `layout: ducted_single_rotor` in `config/params.yaml`, and
sizing (ducted momentum theory), the CAD stub (duct ring) and the sim (vanes in the duct
exit flow) all use it.

- Earlier team notes recorded a *Pusher* configuration. `layout: pusher` is kept **only as an
  alternative** for comparison, not as the project design.
- **Still to confirm:** supervisor (Dr. Huda) approval of this choice. Record it in `docs/` when given.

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
2. Get the supervisor's confirmation of the ducted-fan choice and record it in `docs/`.
3. Get the relay payload mass, power and antenna data from the evening team (ICD v0.1).
4. Add a thrust-stand test to measure thrust vs power and fit the figure of merit.
5. Extend the sim to transition and to the AI-control comparison.
