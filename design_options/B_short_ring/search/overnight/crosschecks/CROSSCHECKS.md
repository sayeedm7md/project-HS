# B structure and airflow cross-checks

2027-01-01. Simulated only. This does not validate hardware or close the flight gates.

## Outcome

- **Latest results are in section 5** (vane design that keeps 2 mm under load, strength values, leg buckling flag, flow retry). Where sections 1 to 4 say strength NOT RUN or the vane is unsupported, section 5 replaces them.
- **Hinge eligibility: NOT RUN.** The force model has no fixed hinge, actual horn lengths, linkage losses or servo-to-panel allocation. Conditional one/two-panel torque checks are below.
- **Structural strength: NOT RUN for all four parts.** The static equations were solved and passed the declared mesh/hand checks. Part-specific strength allowables are missing. The assumed thin PETG vane bends far too much for small-deflection linear analysis to be physically reliable.
- **Wing section polar comparison: PASS (no 4% shortfall flag).** MH45 section peaks at all six local Reynolds numbers exceed the model CLmax. This is not a finite-wing, cutout, duct-interference or full-aircraft stall validation.
- **Actual vane/pair coefficient eligibility: NOT RUN.** Section shape and pair geometry are not fixed by the flight code. Any SU2 data below are explicitly surrogate sensitivities, and unconverged cases remain NOT RUN.
- **SU2 flow runs: all 24 finished, none converged, so NOT RUN.** No case reached the 4-decade residual drop in pressure and both velocities (best about 3 in all three). The two meshes also disagree (single section, 10 degrees: CL 0.89 coarse, 0.72 fine, about 20%, limit 5%). These numbers cannot support or reject the vane lift used in F6.
- **Vane stiffness: the 1.1 mm solid PETG stand-in does not meet the deflection rule.** The neighbour gap recorded in HANDOFF.md for x1.3 is 2.03 mm; the linear estimate of tip movement is about 66 mm. The exact figure is not reliable, but this stand-in is clearly too soft. A stiffer vane (core and skins, or a spar) must be drawn and checked.

Pass rules were written in `PREREG.md` before running; CFD geometry assumptions in `CFD_ASSUMPTIONS.md`. The residual-zero initialization clarification is in `NUMERICS_NOTE.md`.

## Inputs read from the code (pre-manifest snapshot)

B with vanes x1.3, station 1.015 m (+30 mm), wing unchanged; mass 3.697173 kg including the screen.py 55.5 g increment. Wing span 1.6 m, root chord 150 mm, taper 0.48, area 0.1776 m², MAC 115.568 mm. This is the 150 mm C4 wing, **not** the 230 mm wing assumed by much of materials.md.
Eight physical panels in the model mass; four effective panels per control axis in model.py. Enlarged panel radial span 91.970 mm, chord 92.722 mm, area 0.00852765 m².
Jet speed 33.527 m/s from model.jet_speed at nominal static thrust 63.244 N; hover 25.385 m/s. Full nominal panel lift 4.52192 N. The nominal t0 load is a screening bound, not a logged mission peak or a certified maximum.
No flight seeds were used; shared design files were not changed. These inputs come from screen.py at extraction time, not a subsequently generated frozen.json. If the final part selection changes mass or geometry, scale/rerun the relevant loads; do not treat this snapshot as a cross-check of a later manifest.

## 1. Hinge calculation

For each panel: L = 0.5 rho Vjet² S CLv; H = L |h - 0.25| c. The 0.25-chord force location is the prescribed idealization, not measured hinge moment. Servo capacity = 1.8 kgf cm = 0.176520 Nm at 4.8 V; require capacity / required moment >=2. Equal servo/vane horn arms and no friction are assumed. For a real linkage, multiply torque by servo-horn radius / vane-horn radius and include losses.

| Area factor | Hinge/chord | Panels per servo | Full nominal torque Nm | Margin | Conditional result |
|---|---:|---:|---:|---:|---|
| 1.0 | 0.35 | 1 | 0.02481 | 7.115 | PASS |
| 1.0 | 0.35 | 2 | 0.04962 | 3.557 | PASS |
| 1.0 | 0.40 | 1 | 0.03721 | 4.743 | PASS |
| 1.0 | 0.40 | 2 | 0.07443 | 2.372 | PASS |
| 1.0 | 0.50 | 1 | 0.06202 | 2.846 | PASS |
| 1.0 | 0.50 | 2 | 0.12405 | 1.423 | FAIL |
| 1.3 | 0.35 | 1 | 0.04193 | 4.210 | PASS |
| 1.3 | 0.35 | 2 | 0.08386 | 2.105 | PASS |
| 1.3 | 0.40 | 1 | 0.06289 | 2.807 | PASS |
| 1.3 | 0.40 | 2 | 0.12578 | 1.403 | FAIL |
| 1.3 | 0.50 | 1 | 0.10482 | 1.684 | FAIL |
| 1.3 | 0.50 | 2 | 0.20964 | 0.842 | FAIL |
| 1.4 | 0.35 | 1 | 0.04863 | 3.630 | PASS |
| 1.4 | 0.35 | 2 | 0.09725 | 1.815 | FAIL |
| 1.4 | 0.40 | 1 | 0.07294 | 2.420 | PASS |
| 1.4 | 0.40 | 2 | 0.14588 | 1.210 | FAIL |
| 1.4 | 0.50 | 1 | 0.12157 | 1.452 | FAIL |
| 1.4 | 0.50 | 2 | 0.24313 | 0.726 | FAIL |

A 0.25-chord hinge gives zero in this simplified formula; it is not evidence of a real infinite servo margin. Combined pitch/roll commands and servo allocation still need a linkage drawing. See `hinge.json` for hover and all variants. Enlarging area at fixed span increases both lift and chord, so hinge torque grows approximately as area factor squared.

## 2. Gmsh + CalculiX static calculations

Gmsh 4.15.2; CalculiX 2.24. Quadratic solid hexahedra, clamped root, evenly shared end-face nodal loads. Coarse to fine: 100 to 800 volume elements for rectangular parts; 400 to 3200 for tubes. Stress comparison uses axial bending stress at x/L=0.25, away from clamp/load singularities; it is **not** a certification based on the peak clamp stress.

| Part | Load N | Coarse / fine tip movement mm | Displacement mesh change | Stress mesh change | Fine / beam hand error | Equation check | Part eligibility |
|---|---:|---:|---:|---:|---:|---|---|
| vane | 4.522 | 64.5677 / 65.6157 | 1.62% | 5.94% | 7.92% | PASS | NOT RUN |
| wing_root | 22.661 | 31.8042 / 32.1072 | 0.95% | 0.86% | 0.53% | PASS | NOT RUN |
| leg | 1104.410 | 0.1716 / 0.1729 | 0.78% | 0.68% | 0.39% | PASS | NOT RUN |
| motor_mount | 15.811 | 1.8562 / 1.8754 | 1.03% | 0.20% | 5.11% | PASS | NOT RUN |

Hand checks: cantilever bending delta = FL³/(3EI), sigma = FLc/I; axial leg delta = FL/(EA), sigma = F/A. At the interior comparison section the bending moment is 0.75 FL. No material strength value was invented.

| Part | Beam root stress MPa | Required allowable for 1.5 factor MPa | Model and material assumption |
|---|---:|---:|---|
| vane | 22.24 | 33.36 | Solid PETG 1.1 mm surrogate for table A2 nominal areal mass; radial cantilever, tip-loaded maximum panel lift (conservative vs distributed lift). |
| wing_root | 108.94 | 163.41 | 16/14 carbon spar from materials.md; isotropic E=90 GPa ESTIMATE from options_study.py MAT, not materials.md. Tip load preserves 2.5g uniform half-wing root moment, overpredicts its deflection. |
| leg | 39.06 | 58.59 | 10/8 carbon strut, isotropic E estimate from options_study.py; worst code load scaled to current mass; touchdown total energy-equivalent vertical force 174.901 N (30mm stop), lateral 0-0.5 vertical load swept in original code. No cable/contact/buckling FEA. |
| motor_mount | 15.81 | 23.72 | One of four 30x20x3mm PETG cantilever arms; equal load sharing at full nominal thrust. Actual mount drawing and load sharing absent. Dimensions are assumed, not recoverable from mass. |

- **Vane:** 1.1 mm solid PETG, E=1.6 GPa from materials.md's 1.5-1.7 GPa range; nu=0.35 estimated. Full radial-edge clamp and tip force conservatively replace distributed lift. Fine linear displacement is 65.6 mm, about 71% of its 92 mm span: small-deflection assumptions are not credible. This thin surrogate is **unsupported**, not a usable vane prediction or a structural pass. Actual hinge supports, skins/core and full-travel clearance are missing.
- **Wing:** 16/14 mm carbon spar from materials.md. Isotropic E=90 GPa and nu=0.30 are estimates, the E copied explicitly from options_study.py MAT, not supplied by materials.md. Half-wing 2.5g load is 45.32 N. Tip force 22.66 N preserves its uniform-load root moment (18.13 Nm) and overestimates the uniform-load deflection (beam uniform-load value about 24.21 mm vs tip-equivalent 32.28 mm). Joint, cutout, shear/torsion and laminate details are not modeled.
- **Leg:** carbon 10/8 mm, 400 mm. The force code's one-leg landing covers 1.5 m/s stopped in an assumed 30 mm and lateral force up to half the vertical load. Worst tube compression is 1104 N at this mass. Linear axial FEA does not test Euler buckling or cables, contact, joint strength, slackening or impact dynamics. The whole-leg vertical energy-equivalent force is only 174.90 N; geometric leverage explains the larger strut force.
- **Motor mount:** 4 equal PETG arms, each 30 x 20 x 3 mm, carrying 15.81 N. These dimensions are an explicitly guessed surrogate because the model supplies mass/station, not a mount drawing. No bolt-hole or glue-joint result is claimed.
- All four lack traceable part-specific allowables, so the stress <= allowable/1.5 rule cannot be judged. Printed-layer strength, fatigue, thermal creep and buckling remain NOT RUN.

Raw input decks, meshes, FRD fields and solver logs are retained in `fea/`. `fea.json` contains the numerical comparisons.

## 3. AeroSandbox / NeuralFoil MH45 section polars

AeroSandbox 4.6.2; NeuralFoil 0.4.10. MH45 is explicitly selected in GPT_validation/sim/lr1/lr1_vlm.py line 19 and lr1b_500.py. Density 1.11 kg/m³, dynamic viscosity 1.8e-5 Pa s (estimate), sweep -5 to 25 degrees at 0.25 degrees, large NeuralFoil model, 360-degree extrapolation disabled.

| Condition | Station | Re | Peak section CL | Alpha deg | Model CLmax | NeuralFoil confidence at peak | 4% shortfall check |
|---|---|---:|---:|---:|---:|---:|---|
| cruise | root | 221714 | 1.2243 | 13.00 | 1.0004 | 0.947 | PASS |
| cruise | MAC | 170819 | 1.2221 | 12.50 | 1.0004 | 0.952 | PASS |
| cruise | tip | 106422 | 1.1981 | 11.75 | 1.0004 | 0.954 | PASS |
| model_stall | root | 177371 | 1.2214 | 12.75 | 1.0004 | 0.944 | PASS |
| model_stall | MAC | 136655 | 1.2140 | 12.25 | 1.0004 | 0.948 | PASS |
| model_stall | tip | 85138 | 1.1716 | 11.50 | 1.0004 | 0.951 | PASS |

All peaks are internal to the sweep with confidence above 0.94. None is below 0.960384 (96% of model CLmax 1.0004). Thus there is **no section-polar shortfall flag**. Confidence is the tool's model-domain score, not experimental certainty. A 2D section peak is not a 3D wing CLmax: full finite-wing stall, fuselage cutout, powered interference and transition remain NOT RUN. Keep F7 conditional on the wing model rather than claiming this proves its margin. Raw CL/CD curves and confidence are in `polar.json`.

## 4. SU2 2D section/pair surrogate

SU2 8.5.0, incompressible steady RANS SA, full nominal jet speed, NACA0006 surrogate. Pair spacing 56 mm is **assumed**, not a geometric slice established from the actual radial panels. Farfield is a uniform local jet, not a modeled duct/finite jet.

| Geometry | Mesh | Alpha deg | Iterations | CL (diagnostic only if NOT RUN) | Residual reductions P/U/V decades | Last-100 CL drift | Status |
|---|---:|---:|---:|---:|---|---:|---|
| single surrogate | 1 | 0 | 2500 | 0.0020478 | 1.19 / 2.35 / 1.02 | 9.8% | NOT RUN |
| single surrogate | 1 | 5 | 2500 | 0.54662 | 1.80 / 2.38 / 1.77 | 0.27% | NOT RUN |
| single surrogate | 1 | 10 | 2500 | 0.89157 | 3.10 / 3.49 / 2.98 | 0.0045% | NOT RUN |
| single surrogate | 1 | 15 | 2500 | 0.95252 | 3.22 / 3.37 / 2.97 | 0.011% | NOT RUN |
| single surrogate | 1 | 20 | 2500 | 0.97757 | 1.27 / 1.67 / 1.43 | 0.33% | NOT RUN |
| single surrogate | 1 | 25 | 2500 | 1.0175 | 1.83 / 2.01 / 1.74 | 0.12% | NOT RUN |
| single surrogate | 2 | 0 | 2500 | -0.00088805 | 2.30 / 3.29 / 1.93 | 3% | NOT RUN |
| single surrogate | 2 | 5 | 2500 | 0.52954 | 3.20 / 3.10 / 3.02 | 0.021% | NOT RUN |
| single surrogate | 2 | 10 | 2500 | 0.7248 | 3.09 / 3.17 / 3.03 | 0.17% | NOT RUN |
| single surrogate | 2 | 15 | 2500 | 0.7664 | 3.23 / 3.40 / 2.96 | 0.15% | NOT RUN |
| single surrogate | 2 | 20 | 2500 | 0.83913 | 3.35 / 3.49 / 3.02 | 0.38% | NOT RUN |
| single surrogate | 2 | 25 | 2500 | 0.90121 | 1.92 / 2.49 / 1.80 | 0.23% | NOT RUN |
| pair surrogate | 1 | 0 | 2500 | 0.00015949 | 0.50 / 1.64 / 0.37 | 5.8% | NOT RUN |
| pair surrogate | 1 | 5 | 2500 | 0.41825 | 0.72 / 1.52 / 0.66 | 0.11% | NOT RUN |
| pair surrogate | 1 | 10 | 2500 | 0.71104 | 1.84 / 2.24 / 1.79 | 0.34% | NOT RUN |
| pair surrogate | 1 | 15 | 2500 | 0.76902 | 3.13 / 3.24 / 2.90 | 0.021% | NOT RUN |
| pair surrogate | 1 | 20 | 2500 | 0.78069 | 2.87 / 2.83 / 2.52 | 0.49% | NOT RUN |
| pair surrogate | 1 | 25 | 2500 | 0.78084 | 2.71 / 2.65 / 2.45 | 0.37% | NOT RUN |
| pair surrogate | 2 | 0 | 2500 | -0.0020018 | 1.58 / 2.53 / 1.26 | 2.5% | NOT RUN |
| pair surrogate | 2 | 5 | 2500 | 0.39977 | 3.21 / 3.12 / 3.03 | 0.032% | NOT RUN |
| pair surrogate | 2 | 10 | 2500 | 0.63615 | 2.79 / 2.84 / 2.66 | 0.58% | NOT RUN |
| pair surrogate | 2 | 15 | 2500 | 0.65384 | 3.11 / 2.75 / 2.79 | 0.21% | NOT RUN |
| pair surrogate | 2 | 20 | 2500 | 0.68485 | 3.19 / 3.23 / 2.78 | 0.11% | NOT RUN |
| pair surrogate | 2 | 25 | 2500 | 0.70691 | 3.66 / 3.36 / 3.09 | 0.052% | NOT RUN |

Recorded 24/24 cases. Unattempted cases: 0 (NOT RUN).
Mesh comparison and coefficient flags are reported only where both levels converge. Raw residual histories and solver logs are in `cfd/`. A normal solver exit is not a convergence pass.

### CFD mesh and model comparisons

| Geometry | Alpha / quantity | Result |
|---|---|---|
| single surrogate | 0 deg | NOT RUN |
| single surrogate | 5 deg | NOT RUN |
| single surrogate | 10 deg | NOT RUN |
| single surrogate | 15 deg | NOT RUN |
| single surrogate | 20 deg | NOT RUN |
| single surrogate | 25 deg | NOT RUN |
| pair surrogate | 0 deg | NOT RUN |
| pair surrogate | 5 deg | NOT RUN |
| pair surrogate | 10 deg | NOT RUN |
| pair surrogate | 15 deg | NOT RUN |
| pair surrogate | 20 deg | NOT RUN |
| pair surrogate | 25 deg | NOT RUN |

The flight model's 15-degree saturation is a command cutoff, not an independently measured section stall angle. Its effective finite-span vane coefficient is not directly equivalent to a 2D airfoil coefficient. These differences are sensitivity warnings, not grounds for silently replacing F6 coefficients or passing F6.

**Not claimed:** 3D ring crosswind force, wing wake on vanes, fan swirl, low-Re transition or accurate stall, 3D paired-vane interference, heating, actual joints or hardware validation. Missing or unconverged checks must not be counted as passes.

## Reproduce

`extract.py` runs with the existing Windows simenv Python. `run_fea.sh` and `run_cfd.sh` run under WSL Ubuntu using the fea environment for Gmsh/Python and the installed SU2 binary. `polar.py` runs with the Windows simenv. Execute one simulation subject at a time. Each solver is limited to four threads. `crosschecks_b.py` is kept here, not in the parent directory, to obey the assigned write boundary.

Input provenance: WORKING_RULES.md; sim_standards.md; overnight BRIEF.md and DECISION_final.md; DECISION_opus.md section 6; search/materials.md; screen.py; GPT_validation/sim/flight_sim/{model,options_study,designs}.py. No new part was selected and no shared design file was edited.

## 5. Follow-up, 2027-01-01 (this section replaces the vane, strength and flow conclusions above)

### Vane under load: PASS in the model for one design (not built, not weighed)
Rule used (stricter, after `../VERIFY.md`): gap at full travel minus the bending of BOTH neighbours >= 2.0 mm.

Design: tapered planform, hinge at 0.40 chord, area x1.305, outer chord 99.4 mm, root chord 46.0 mm, full chord from radius 48 mm; 4.0 mm balsa core, one 0.25 mm carbon fabric/epoxy layer each side (4.5 mm total), 4 mm pultruded carbon rod as the shaft.

| Check | Value | Limit | Result |
|---|---:|---:|---|
| Rigid gap, all neighbour angles | 3.80 mm | | |
| Bending, whole load on the tip edge (CalculiX, mesh change 1.6%) | 0.575 mm (spread load: 0.28) | | |
| Gap under load | 2.65 mm | >= 2.0 | PASS |
| Hinge torque margin, 4.52 N per panel, linkage of DECISION_blocker | 3.14 | >= 2 | PASS |
| Tip radius incl. bending | 121.8 mm | < 129 | PASS |
| Mass of 8 panels incl. rod and 1 g glue each | 120.2 g | <= 129.5 g | PASS |
| Skin stress / core stress | 12.5 / 0.4 MPa | 380 / 7.7 MPa | PASS |
| Rod root stress, hand calc | 66 MPa | 267 MPa | PASS in tension |

Did not pass: 3 mm rod versions bend 1.90 mm, leaving 0.00 to 0.60 mm (a thicker core does not help; the shaft root is the weak point). The earlier 3 mm thick x1.3 build (about 2.02 mm bend, 2.03 mm gap) FAILS this rule by about 2 mm.

Mass and balance: the simulation added 55.5 g (30 g mount + 25.5 g vanes). This design adds about 46.2 g, 9.3 g lighter: centre of gravity about 1.0 mm further forward. The 55.5 g had also been placed at the old vane station (0.45 mm too far forward), so the net difference is about 0.5 mm forward; both are inside the +/-10 mm range already flown. No seeds were rerun. Horns, bearings and hub fittings are not in the 120.2 g and have only 9.3 g left.

Cannot claim: glue bonds, shaft bearing or servo play and twist compliance (the shaft is clamped rigidly), the real balsa (average 150 kg/m3 used; above about 180 kg/m3 the mass rule fails, so pick and weigh sheets), fatigue, vibration, airflow change from the new shape (area centre radius 76.7 mm vs 74 mm in the flight model). Balsa side-direction stiffness ratios are estimates. Sheet and fabric availability in Iraq is not checked.

Sources: balsa 150 kg/m3, E 3.71 GPa, bending 19.6 and crushing 11.6 MPa: https://www.wood-database.com/balsa/ . Rod, 400-500 MPa tensile, 28-40 GPa, £5.35 per metre: https://www.easycomposites.co.uk/4mm-carbon-fibre-rod (low values used). Carbon fabric E 70 GPa, compression 570 MPa: https://www.performance-composites.com/carbonfibre/mechanicalproperties_2.asp (generic laminate values).

### Strength of the other parts (allowable / 1.5)

| Part | Stress | Published strength | Result |
|---|---:|---|---|
| Wing spar 16/14 | 108.9 MPa | generic UD carbon compression 1200 MPa (performance-composites); maker pultrusion tensile 400 MPa (Easy Composites) | PASS on material strength (163 MPa needed). Not the bought tube; joint, crushing and tube-wall buckling NOT RUN |
| Leg strut 10/8 | 39.1 MPa | same | PASS on material strength (59 MPa needed). BUCKLING FLAG below |
| Motor mount PETG | 15.8 MPa | yield 47 MPa along layers, 18 MPa between layers: https://prusament.com/wp-content/uploads/2022/10/PETG_Prusament_TDS_2021_10_EN.pdf | PASS only if printed with the arm lying flat (31 MPa allowed); FAIL if printed upright (12 MPa allowed) |

BUCKLING FLAG (hand calc, pinned Euler, 400 mm, 1104 N): capacity 1609 N with the assumed E = 90 GPa (margin 1.46, below 1.5) and about 715 N with E = 40 GPa, the maker figure for its small rod (would buckle). The leg is NOT shown safe; buy a tube with a stated modulus of at least 95 GPa, use a larger tube, or test one.

### 2D flow retry: NOT RUN
New mesh (sharp trailing edge, farfield 50 chords, two levels) and solver settings, angles 0, 5, 10, 15, 12000 iterations: the residuals dropped only 1.3 to 3.3 decades (4 required). Variants with the limiter off or frozen diverged. Files: `cfd2.py`, `cfd2.json`, `cfd2/`.

Files: `vane3_plan.py` (clearance), `vane4.py` and `vane4.json` (bending). `vane2*.py`, `vane3.py` are earlier trials. The x1.4 "supported" mark in `../crosschecks_eligibility.json` is now false (old copy: `eligibility_before_correction.json`).
