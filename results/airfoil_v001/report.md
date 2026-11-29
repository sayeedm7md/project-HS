# airfoil_v001  (airfoil_section)

Run 2026-11-29 19:35 UTC. Config status: **illustrative**. Parent: `—`.

**Request:** First test of the workflow: NACA 0012 test section, chord 200 mm, span 100 mm, same as the SolidWorks Part18 trial, so the code CAD can be cross-checked against it.

**Changes vs parent:** first iteration

**Checks:** 18 pass, 2 fail, 2 unknown.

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
| volume | 326824 (±0.001 rel) | 326814 | mm3 | PASS | analytic / cad |  |
| surface area | 47327.5 (±0.005 rel) | 47327.4 | mm2 | PASS | analytic / cad |  |
| bbox chord (X) | 200 (±0.005 rel) | 200 | mm | PASS | analytic / cad |  |
| bbox span (Y) | 100 (±0.005 rel) | 100 | mm | PASS | analytic / cad |  |
| bbox thickness (Z) | 24.0028 (±0.005 rel) | 24.0028 | mm | PASS | analytic / cad |  |
| max profile deviation CAD vs equation | ≤ 0.05 | 0.000114505 | mm | PASS | analytic / cad | mean 0.0000 mm over 1200 points on the end cap |
| thickness at x = 0.995c | 0.289759 (±0.05) | 0.289756 | mm | PASS | analytic / cad | catches a rounded or blunt TE |
| CAD vs solidworks_part18_volume | 326900 (±0.001 rel) | 326814 | mm3 | PASS | cad_external / cad | SolidWorks 2026 mass properties, Part18 (NACA 0012 trial on the student's PC, Nov 2026) |

## 2. Simulation

Solvers run: xfoil, neuralfoil

```json
{
  "Re": 162431,
  "xfoil": {
    "cl_max": 1.0527,
    "alpha_cl_max_deg": 11.5,
    "cd_min": 0.0124,
    "ld_max": 46.1,
    "alpha_ld_max_deg": 4.5,
    "points_converged": "44/45"
  },
  "neuralfoil": {
    "cl_max": 1.057,
    "alpha_cl_max_deg": 11.5,
    "cd_min": 0.01202,
    "ld_max": 45.9,
    "alpha_ld_max_deg": 4.5,
    "points_converged": "45/45"
  }
}
```

| Check | Expected | Actual | Unit | Status | Kinds (exp / act) | Note |
|---|---|---|---|---|---|---|
| xfoil: converged fraction | ≥ 0.9 | 0.977778 | - | PASS | analytic / simulation |  |
| xfoil: lift slope (\|α\|<=4°) vs thin-airfoil 2π | 0.109662 (±0.15 rel) | 0.170971 | 1/deg | **FAIL** | analytic / simulation | thin-airfoil theory ignores thickness and viscosity; this is a sanity check only |
| xfoil: symmetry max\|CL(α)+CL(-α)\| | ≤ 0.01 | 6.29425e-05 | - | PASS | analytic / simulation | 16 converged ± pairs |
| neuralfoil: converged fraction | ≥ 0.9 | 1 | - | PASS | analytic / simulation |  |
| neuralfoil: lift slope (\|α\|<=4°) vs thin-airfoil 2π | 0.109662 (±0.15 rel) | 0.16453 | 1/deg | **FAIL** | analytic / simulation | thin-airfoil theory ignores thickness and viscosity; this is a sanity check only |
| neuralfoil: symmetry max\|CL(α)+CL(-α)\| | ≤ 0.01 | 1.33227e-15 | - | PASS | analytic / simulation | 16 converged ± pairs |
| neuralfoil: min analysis confidence in window | ≥ 0.8 | 0.959748 | - | PASS | analytic / simulation |  |
| \|CL xfoil - CL neuralfoil\| max, α in [-6,6]° | ≤ 0.05 | 0.0311127 | - | PASS | simulation / simulation | worst at α = -3.0° |
| \|CD xfoil - CD neuralfoil\|/CD max, α in [-6,6]° | ≤ 0.25 | 0.0458422 | - | PASS | simulation / simulation | worst at α = -0.5° |

![polar](polar.png)

## 3. Prototype constraints

Unknown = the limit is not decided yet (see `config/prototype_constraints.yaml`).

| Check | Expected | Actual | Unit | Status | Kinds (exp / act) | Note |
|---|---|---|---|---|---|---|
| fits print envelope | — | 200 | mm | unknown | analytic / cad | printer not set |
| part mass vs budget | ≤ — | 405.2 | g | unknown | input_illustrative / input_illustrative | mass = CAD volume x density x fill fraction (not weighed) |

## 4. Files

- `airfoil_v001.step`
- `airfoil_v001.stl`
- `airfoil_v001.dat`
- `polar_neuralfoil.csv`
- `polar_xfoil.csv`
