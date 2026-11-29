# airfoil_v003  (airfoil_section)

Run 2026-11-29 20:48 UTC. Config status: **illustrative**. Parent: `airfoil_v002`.

**Request:** First test of the workflow: NACA 0012 test section, chord 200 mm, span 100 mm, same as the SolidWorks Part18 trial, so the code CAD can be cross-checked against it.

**Changes vs parent:** Tail fin section: NACA 0009, chord 80 mm, span 140 mm (the tail_fin sizes in config/params.yaml, illustrative). Thinner than 0012 for lower drag. Transition forced at 5% (printed surface), as v002. Geometry unchanged. Simulation only: forced transition at x/c = 0.05 on both sides (models a rough FDM surface or a trip strip) to test whether the steep, nonlinear CL-alpha near 0 deg seen in v001 (laminar separation at Re 1.6e5) goes away.

**Checks:** 19 pass, 0 fail, 2 unknown.

> Data kinds: `analytic` = closed-form expected value, `cad` = measured on the generated model,
> `cad_external` = measured in another CAD tool, `simulation` = solver output,
> `input_illustrative` = placeholder input. Nothing in this report is a physical measurement
> unless it is marked `input_measured`.

## 1. Geometry checks

| Check | Expected | Actual | Unit | Status | Kinds (exp / act) | Note |
|---|---|---|---|---|---|---|
| solid is valid | 1 | 1 | - | PASS | analytic / cad |  |
| number of solids | 1 | 1 | - | PASS | analytic / cad |  |
| number of faces (sharp TE -> 4) | 4 | 4 | - | PASS | analytic / cad | a fifth face or a fillet means the TE is not what the profile asks for |
| volume | 54906.4 (±0.001 rel) | 54957.4 | mm3 | PASS | analytic / cad |  |
| surface area | 23459.2 (±0.005 rel) | 23459.3 | mm2 | PASS | analytic / cad |  |
| bbox chord (X) | 80 (±0.005 rel) | 80 | mm | PASS | analytic / cad |  |
| bbox span (Y) | 140 (±0.005 rel) | 140 | mm | PASS | analytic / cad |  |
| bbox thickness (Z) | 7.20085 (±0.005 rel) | 7.20085 | mm | PASS | analytic / cad |  |
| max profile deviation CAD vs equation | ≤ 0.05 | 8.22761e-05 | mm | PASS | analytic / cad | mean 0.0000 mm over 1200 points on the end cap |
| thickness at x = 0.995c | 0.0869277 (±0.05) | 0.086927 | mm | PASS | analytic / cad | catches a rounded or blunt TE |

## 2. Simulation

Solvers run: xfoil, neuralfoil

```json
{
  "Re": 64972,
  "xfoil": {
    "cl_max": 0.8085,
    "alpha_cl_max_deg": 9.0,
    "cd_min": 0.02033,
    "ld_max": 24.0,
    "alpha_ld_max_deg": 6.5,
    "points_converged": "45/45"
  },
  "neuralfoil": {
    "cl_max": 0.8375,
    "alpha_cl_max_deg": 9.0,
    "cd_min": 0.02041,
    "ld_max": 24.5,
    "alpha_ld_max_deg": 6.0,
    "points_converged": "45/45"
  }
}
```

| Check | Expected | Actual | Unit | Status | Kinds (exp / act) | Note |
|---|---|---|---|---|---|---|
| xfoil: converged fraction | ≥ 0.9 | 1 | - | PASS | analytic / simulation |  |
| xfoil: lift slope (\|α\|<=4°) vs thin-airfoil 2π | 0.109662 (±0.15 rel) | 0.104141 | 1/deg | PASS | analytic / simulation | thin-airfoil theory ignores thickness and viscosity; this is a sanity check only |
| xfoil: symmetry max\|CL(α)+CL(-α)\| | ≤ 0.01 | 4.28557e-05 | - | PASS | analytic / simulation | 16 converged ± pairs |
| neuralfoil: converged fraction | ≥ 0.9 | 1 | - | PASS | analytic / simulation |  |
| neuralfoil: lift slope (\|α\|<=4°) vs thin-airfoil 2π | 0.109662 (±0.15 rel) | 0.104027 | 1/deg | PASS | analytic / simulation | thin-airfoil theory ignores thickness and viscosity; this is a sanity check only |
| neuralfoil: symmetry max\|CL(α)+CL(-α)\| | ≤ 0.01 | 7.21645e-16 | - | PASS | analytic / simulation | 16 converged ± pairs |
| neuralfoil: min analysis confidence in window | ≥ 0.8 | 0.944762 | - | PASS | analytic / simulation |  |
| \|CL xfoil - CL neuralfoil\| max, α in [-6,6]° | ≤ 0.05 | 0.00597465 | - | PASS | simulation / simulation | worst at α = -6.0° |
| \|CD xfoil - CD neuralfoil\|/CD max, α in [-6,6]° | ≤ 0.25 | 0.0154205 | - | PASS | simulation / simulation | worst at α = -5.5° |

![polar](polar.png)

## 3. Prototype constraints

Unknown = the limit is not decided yet (see `config/prototype_constraints.yaml`).

| Check | Expected | Actual | Unit | Status | Kinds (exp / act) | Note |
|---|---|---|---|---|---|---|
| fits print envelope | — | 140 | mm | unknown | analytic / cad | printer not set |
| part mass vs budget | ≤ — | 68.1 | g | unknown | input_illustrative / input_illustrative | mass = CAD volume x density x fill fraction (not weighed) |

## 4. Files

- `airfoil_v003.step`
- `airfoil_v003.stl`
- `airfoil_v003.dat`
- `polar_neuralfoil.csv`
- `polar_xfoil.csv`
