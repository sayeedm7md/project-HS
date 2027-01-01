# B leg selection and structural recheck

2027-01-01. Simulation only. Selected before the new CalculiX runs.

## Selection handed to the flight agent

- 4 Easy Composites **CFPHEX-16-14-1 pultruded carbon/epoxy hexagon tubes**, nominal **400 mm**. Source endpoints give **400.281 mm**, retained exactly for mass, Euler and FEA. Outer/inner dimensions 16/14 mm across flats; original leg centreline, endpoints, cable routing and length retained.
- Maker source: https://www.easycomposites.co.uk/16mm-pultruded-carbon-fibre-hexagon-tube . Page opened: lengthwise tensile modulus **28-40 GPa**, tensile strength 400-500 MPa, OD/ID tolerance 0.25 mm, nominal mass 80 g/m. Maker Q&A explicitly says the outer dimension is across flats. Its image confirms a hexagonal bore; see `leg_maker_image.jpg`.
- Use **28 GPa**, never the old generic 90 GPa. Compression modulus equality to the maker's tensile modulus is an explicit linear-elastic assumption, not a measured compression datum.
- Conservative assumed density **2000 kg/m³**. Mass uses maximum outer/minimum inner dimensions **16.25/13.75 mm**: **51.998 g per exact-length tube**, exceeding maker nominal 32.022 g per cut length.
- Retain old modeled cables/fittings/foot **33.838 g per leg** and add **4 g per leg** unweighed allowance for larger bonded sockets. New **89.836 g per leg**, **359.343 g total**, versus old 51.946 g / 207.784 g: **+37.890 g per leg, +151.559 g total**. The initial immediate handoff used the displayed 400 mm; exact-length correction adds 0.095 g across 4 legs.
- Apply the increment at the existing modeled **x=1.05 m**, with original inertia placement length 0.12 m, radial station 0.315 m. This is the model's lumped station, not a newly measured component centroid.
- Procurement: on 2027-01-01 maker lists more than 25 available, £22.50 ex VAT per 1 m length, and shipping to all destinations without dangerous-goods restriction. 2 x 1 m lengths yield 4 pieces with cutting allowance. Actual Iraq checkout/customs and lead time are **NOT VERIFIED**. Reconfirm stock/price before buying.
- Buildable replacement member. **Correction to initial cover warning:** actual baseline `geometry.json` has **sleeve=1.0**, a bare 10 mm tube; the 12 x 24 mm cover is only the function's generic documentation. Flight agent must account for the new exposed **16.25 mm flat / 18.764 mm corner** maximum width, drag and side area. Any future cover must enclose that section. End sockets/bonding and cable attachments are NOT checked.

## Fixed recheck rules and mass bound

Preserve the original code's one-leg 1.5 m/s landing stopped in 30 mm, lateral factors 0/0.25/0.5, 24 azimuths. Load is linear in aircraft mass. Reproduce the original equilibrium code rather than choosing an arbitrary vertical force.

Use weakest tolerance section **15.75/14.25 mm across flats** for stiffness/stress, exact **400.281 mm pinned Euler length**. Area 38.971 mm²; second moment 1220.893 mm⁴. At 28 GPa Euler capacity is **2105.741 N**.

Source equilibrium reproduced directly from `GPT_validation/sim/flight_sim/options_study.py`, `cable_leg()` lines 53-65 and build attachment rules lines 81-89. 72 load cases, with equilibrium residuals checked, reproduce the old snapshot compression **1104.409529 N at 3.697172905 kg**. Thus:

```
vertical equivalent force [N] = 47.30665 * aircraft mass [kg]
worst tube compression [N] = 298.7173057280106 * aircraft mass [kg]
pinned Euler margin = 2105.741444805059 / (298.7173057280106 * mass [kg])
mass limit for Euler margin >=1.5 = 4.699518919564234 kg
```

This mass limit applies only to the ideal Euler calculation; it does not close material strength or attachment checks.

The first run used a **4.10 kg** aircraft-mass bound. A subsequent vane audit supplied panel/support/fittings changes. Exact frozen baseline mass 3.641672905343 kg, old vane item 0.103964526342 kg, new panels/rod/glue 0.120730255847 kg, support 0.030 kg and fittings 0.009332646763 kg give revised mass **3.849330298304 kg** including the new legs. Servos retain 0.120 kg while moving from x=0.93 to 0.96 m. +10% mass is **4.234263328134 kg**.

**Before rerunning**, the structural aircraft-mass bound is now **4.25 kg** to cover that +10% case. Pass limits and section assumptions are unchanged. The final flight mass must be <=4.25 kg or be rescaled/rechecked. Euler margin scales as 4.25 / actual mass times the final reported margin; axial displacement/stress scale as actual mass / 4.25.

Numerical rules, set before solve: 2 Gmsh/CalculiX meshes, no solver errors or nonfinite values; displacement change <=5%, interior axial stress change <=10%; fine displacement within 10% of FL/EA. Pinned Euler margin >=1.5. Published tensile strength is **not** a compressive allowable: compression material strength, local wall instability, joints, eccentricity, impact/contact and real validation remain NOT RUN.

## Results

**Axial numerical check: PASS. Ideal pinned Euler check: PASS. Compression material strength and physical leg eligibility: NOT RUN.**

Gmsh 4.15.2 and CalculiX 2.24 were run serially, 2 worker threads per solve. C3D20 quadratic solid hexagonal annulus, root translations fixed, uniformly shared compressive end-node loads, isotropic surrogate E=28 GPa and estimated Poisson ratio 0.30. The comparison stress is Sxx at x/L=0.25, away from clamp/end-loading artifacts. This linear axial solve does not demonstrate buckling; Euler is a separate hand calculation.

Final aircraft-mass bound **4.25 kg**, equivalent vertical force **201.053 N**, worst member compression **1269.549 N**. This covers the revised nominal mass and its +10% case.

| Check | Coarse | Fine / hand | Limit | Result |
|---|---:|---:|---:|---|
| Elements / nodes | 600 / 4350 | 4800 / 26880 | 2 meshes | PASS |
| Tip shortening | 0.464889 mm | 0.465291 mm | mesh change <=5% | PASS, 0.0865% |
| Interior axial stress magnitude | 32.5790 MPa | 32.5783 MPa | mesh change <=10% | PASS, 0.00215% |
| Hand axial shortening FL/EA | | 0.465708 mm | fine error <=10% | PASS, 0.0894% |
| Hand axial stress F/A | | 32.5766 MPa | reported comparison | fine error 0.00512% |
| Pinned Euler capacity / worst compression | | **1.65865** | >=1.5 | PASS |
| Compressive material allowable | | minimum needed **48.8649 MPa** at factor 1.5 | bought-part compression datum required | NOT RUN |

Smaller alternatives from the same supplier family do not meet the Euler rule:

| Member | Stiffness used | Euler margin at 4.25 kg | Result |
|---|---|---:|---|
| Original round 10/8, nominal section | old assumed 90 GPa | 1.26555 | FAIL |
| Original round 10/8, nominal section | 28 GPa sensitivity | 0.39373 | FAIL |
| [Maker round 12/10](https://www.easycomposites.co.uk/12mm-pultruded-carbon-fibre-tube), tolerance 11.75/10.25 | maker lower 28 GPa | 0.53505 | FAIL |
| Selected hex 16/14, tolerance 15.75/14.25 | maker lower 28 GPa | **1.65865** | PASS |

The maker's 400-500 MPa value is tensile strength only. It cannot justify a compression-strength PASS. Pultruded unidirectional tubes are also susceptible to local crushing and splitting at attachments; the maker warns about crushing loads. Retained cable breaking load, fitting mass and foot stopping distance are still model assumptions.

### Frozen flight interface

`leg.json` is frozen after the final 4.25 kg results. Do not rerun `leg_finalize.py` after flight source digests are made; it now refuses a frozen file.

| Field | Final value | Meaning |
|---|---:|---|
| `total_mass_kg` | 0.3593426021393745 | Entire 4-leg assembly, replaces `info.items["legs"][0]` |
| `mass_delta_total_kg` | 0.1515590166933608 | Increment above original 4-leg item |
| `station_m` | 1.05 | Existing lumped mass station retained |
| `cda_delta_m2` | 0.007239359959522337 | Estimated extra axial drag area |
| `legside_delta_m2` | 0.009905486090101384 | Estimated extra side-force area |
| `stiffness_eligible` | true | Axial numerical and ideal Euler checks pass |
| `eligible` | false | Full structural eligibility remains NOT RUN |

Aerodynamic increments use original `cable_leg` equations with the maximum **18.764 mm across-corners width** replacing the 10 mm bare member width; its hardcoded 12 mm edge is enlarged to that bound too. Coefficients 1.1 and 1.2 are unchanged assumptions; cables and endpoints are unchanged. These increments correct geometric size without claiming measured hexagon drag, interference or airflow validation. They must be included by the flight agent rather than silently treated as zero. Positive stiffness eligibility does not override missing compression strength.

### Solver-field audit

Both logs report `Job finished`, return code 0, with finite DISP/STRESS fields and all loaded tip nodes present. FRD contains `ERROR` followed by `STR(%)`; this is the stress error-estimator output. CalculiX's [frd.c source](https://raw.githubusercontent.com/Dhondtguido/CalculiX/master/src/frd.c) explicitly writes these labels under "storing the error estimator in the nodes". It is not a fatal diagnostic. The script rejects actual `*ERROR`/fatal/nonfinite log diagnostics and an unrecognized ERROR field. Source excerpt and hash are retained in `leg_frd_field_source.json`.

### Reproduce and retained evidence

- `leg_source.py`: source capture; `leg_maker_source.html/json`, `leg_round12_source.html`, product image and FRD-label source.
- `wsl.exe -d Ubuntu -- bash ~/RingResearch/B_program/search/final_shape/run_leg.sh`: 2 serial solves using the fea micromamba environment.
- `leg_recheck.py`, `leg_results.json`, `leg_fea/hex_1` and `leg_fea/hex_2`: inputs, decks, fields, logs, source/deck hashes and 72-case force sweep.
- `python -B leg_finalize.py`: exact-length mass correction and machine-readable flight handoff `leg.json` (already run and frozen; do not rerun).
- `python -B test_leg_recheck.py`: polygon-integration section check, original-force reproduction, linear scaling, saved solver limits and mass-bound consistency.

No flight seeds, frozen-file edits, bytecode writes or pushes. The only design change proposed here is the replacement member and explicitly unweighed socket allowance. No strength or hardware validation claimed.
