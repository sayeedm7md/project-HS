# wing_v001  (wing_planform)

Run 2026-11-29 21:09 UTC. Config status: **illustrative**. Parent: `—`.

**Request:** First wing planform through the loop: the prototype wing from config/params.yaml (span 900 mm, chord 120 mm, rectangular, NACA 0012). All sizes and the 12 m/s speed are placeholders.

**Changes vs parent:** first iteration

**Checks:** 7 pass, 2 fail, 2 unknown.

> Data kinds: `analytic` = closed-form expected value, `cad` = measured on the generated model,
> `cad_external` = measured in another CAD tool, `simulation` = solver output,
> `input_illustrative` = placeholder input. Nothing in this report is a physical measurement
> unless it is marked `input_measured`.

## 1. Geometry checks

| Check | Expected | Actual | Unit | Status | Kinds (exp / act) | Note |
|---|---|---|---|---|---|---|
| solid is valid | 1 | 1 | - | PASS | analytic / cad |  |
| number of solids | 1 | 1 | - | PASS | analytic / cad |  |
| volume vs ruled-loft formula | 1.05891e+06 (±0.002 rel) | 1.05879e+06 | mm3 | PASS | analytic / cad | V = A_unit b (cr^2 + cr ct + ct^2) / 3 |
| bbox span (Y) | 900 (±0.005 rel) | 900 | mm | PASS | analytic / cad |  |
| bbox chordwise (X) = cr + sweep offset at tip, if tip sticks out | 120 (±0.005 rel) | 120 | mm | PASS | analytic / cad |  |
| max thickness ~ t x root chord | 14.4 (±0.02 rel) | 14.4012 | mm | PASS | analytic / cad | approx, thickness peaks at root |

## 2. Simulation

Solvers run: vlm, aerobuildup

```json
{
  "Re": "-",
  "AR": 7.5,
  "S_m2": 0.108,
  "vlm": {
    "cl_max": 0.9639,
    "alpha_cl_max_deg": 12.0,
    "cd_min": 0.00108,
    "ld_max": 150.3,
    "alpha_ld_max_deg": 2.0,
    "points_converged": "8/9"
  },
  "aerobuildup": {
    "cl_max": 0.9288,
    "alpha_cl_max_deg": 12.0,
    "cd_min": 0.0166,
    "ld_max": 16.9,
    "alpha_ld_max_deg": 4.0,
    "points_converged": "9/9"
  }
}
```

| Check | Expected | Actual | Unit | Status | Kinds (exp / act) | Note |
|---|---|---|---|---|---|---|
| vlm: CL slope vs Helmbold lifting-line (AR 7.50) | 0.0842511 (±0.15 rel) | 0.0814667 | 1/deg | PASS | analytic / simulation | Helmbold is for unswept wings; rough sanity check for swept ones |
| aerobuildup: CL slope vs Helmbold lifting-line (AR 7.50) | 0.0842511 (±0.15 rel) | 0.117374 | 1/deg | **FAIL** | analytic / simulation | Helmbold is for unswept wings; rough sanity check for swept ones |
| max \|CL vlm - CL aerobuildup\|, \|α\|<=4° | ≤ 0.08 | 0.127662 | - | **FAIL** | simulation / simulation |  |

![polar](polar.png)

## 3. Prototype constraints

Unknown = the limit is not decided yet (see `config/prototype_constraints.yaml`).

| Check | Expected | Actual | Unit | Status | Kinds (exp / act) | Note |
|---|---|---|---|---|---|---|
| fits print envelope | — | 900 | mm | unknown | analytic / cad | printer not set |
| part mass vs budget | ≤ — | 1312.9 | g | unknown | input_illustrative / input_illustrative | mass = CAD volume x density x fill fraction (not weighed) |

## 4. Files

- `wing_v001.step`
- `wing_v001.stl`
- `polar_aerobuildup.csv`
- `polar_vlm.csv`
