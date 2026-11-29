# Design iteration log

One entry per iteration. The block between the `auto` markers is rewritten by
`python -m workflow run`; the three lines under it are written by hand (or by Claude via
the `design-iteration` skill) and are never overwritten.

## airfoil_v001

<!-- auto:airfoil_v001 start -->
- Run: 2026-11-29 19:35 UTC, config `airfoil_v001.yaml`, parent `—`, status `illustrative`
- Changed: first iteration
- Checks: 18 pass, 2 fail, 2 unknown ([report](../results/airfoil_v001/report.md))
- Numbers (simulation, Re 162431): xfoil: CLmax 1.0527, CDmin 0.0124, L/Dmax 46.1; neuralfoil: CLmax 1.057, CDmin 0.01202, L/Dmax 45.9
  - FAIL: xfoil: lift slope (|α|<=4°) vs thin-airfoil 2π: expected 0.109662, got 0.170971 1/deg. thin-airfoil theory ignores thickness and viscosity; this is a sanity check only
  - FAIL: neuralfoil: lift slope (|α|<=4°) vs thin-airfoil 2π: expected 0.109662, got 0.16453 1/deg. thin-airfoil theory ignores thickness and viscosity; this is a sanity check only
  - unknown (limits not set): fits print envelope, part mass vs budget
<!-- auto:airfoil_v001 end -->

- What failed / what the loop missed:
  - First run (before the fix, same config) failed 8 checks. Two were real bugs in my CAD/measurement
    code, caught by the loop: (a) the CadQuery splines used scaled end tangents, so the trailing edge
    overshot to x = 200.84 mm: profile deviation 0.79 mm, volume 324,826 mm3 (-0.6 %), also failed the
    SolidWorks cross-check; (b) CadQuery's default bounding box is padded by ~1 mm, so chord/span/
    thickness all read too large.
  - XFOIL does not converge at alpha = 0 deg (and -0.25 deg) at Re 1.6e5, even with a fresh boundary
    layer and 500 iterations. The CL(0) check therefore became "unknown", so it was replaced by a
    symmetry check CL(a) + CL(-a) = 0 on converged pairs.
  - Remaining FAIL is physics, not a bug: at Re 1.6e5 with free transition, both XFOIL and NeuralFoil
    give a lift slope of 0.16-0.17 /deg for |alpha| <= 4 deg (thin-airfoil 0.11 /deg), then a flatter
    slope above ~3 deg. This is the known low-Re laminar-separation behaviour of NACA 0012. A linear
    CL-alpha model in the controller sim would be wrong here.
  - Missed (not checked by this loop yet): the speed is a placeholder, so Re is a guess; one Re only;
    no physical measurement; mass is solid PLA (upper bound); no structural or print-quality check.
- Fix: code fixes (scale=False on spline tangents, exact OCC bounding box, XFOIL retry, symmetry check),
  then re-ran this same config: 18 pass, 2 fail (lift slope, physics), 2 unknown (printer, mass budget).
- Next config: airfoil_v002, forced transition at 5 % chord (rough FDM surface / trip strip) to see if
  the nonlinearity goes away.

## airfoil_v002

<!-- auto:airfoil_v002 start -->
- Run: 2026-11-29 19:35 UTC, config `airfoil_v002.yaml`, parent `airfoil_v001`, status `illustrative`
- Changed: Geometry unchanged. Simulation only: forced transition at x/c = 0.05 on both sides (models a rough FDM surface or a trip strip) to test whether the steep, nonlinear CL-alpha near 0 deg seen in v001 (laminar separation at Re 1.6e5) goes away.
- Checks: 20 pass, 0 fail, 2 unknown ([report](../results/airfoil_v002/report.md))
- Numbers (simulation, Re 162431): xfoil: CLmax 1.0196, CDmin 0.01646, L/Dmax 36.1; neuralfoil: CLmax 1.0828, CDmin 0.01663, L/Dmax 36.5
  - no failed checks
  - unknown (limits not set): fits print envelope, part mass vs budget
<!-- auto:airfoil_v002 end -->

- What failed / what the loop missed: nothing failed. With transition forced at x/c = 0.05 the lift
  slope is 0.101 (XFOIL) / 0.104 (NeuralFoil) per deg, linear, and the two solvers agree within
  0.022 in CL. The cost: CDmin 0.0124 -> 0.0165 (+33 %) and L/Dmax 46 -> 36. Still simulation only.
  The loop cannot tell which case (v001 free or v002 tripped) the printed part will be closer to.
- Fix: none needed in the code.
- Next config: decide by measurement, not by more simulation: print the 200 x 100 mm section and
  compare surface roughness / a simple tuft or wind test. Once the cruise speed is decided, run a
  Reynolds sweep (needs a list of speeds in `flight`, not built yet).

## airfoil_v003

<!-- auto:airfoil_v003 start -->
- Run: 2026-11-29 20:48 UTC, config `airfoil_v003.yaml`, parent `airfoil_v002`, status `illustrative`
- Changed: Tail fin section: NACA 0009, chord 80 mm, span 140 mm (the tail_fin sizes in config/params.yaml, illustrative). Thinner than 0012 for lower drag. Transition forced at 5% (printed surface), as v002. Geometry unchanged. Simulation only: forced transition at x/c = 0.05 on both sides (models a rough FDM surface or a trip strip) to test whether the steep, nonlinear CL-alpha near 0 deg seen in v001 (laminar separation at Re 1.6e5) goes away.
- Checks: 19 pass, 0 fail, 2 unknown ([report](../results/airfoil_v003/report.md))
- Numbers (simulation, Re 64972): xfoil: CLmax 0.8085, CDmin 0.02033, L/Dmax 24.0; neuralfoil: CLmax 0.8375, CDmin 0.02041, L/Dmax 24.5
  - no failed checks
  - unknown (limits not set): fits print envelope, part mass vs budget
<!-- auto:airfoil_v003 end -->

- What failed / what the loop missed: no check failed. Notes: (a) Re is only 65k at the placeholder
  12 m/s, so both solvers are near the edge of where they are reliable; they still agree (CL max
  0.81 vs 0.84, CDmin 0.0203 vs 0.0204). (b) CAD volume is 0.09 % above the analytic value, inside
  the 0.1 % tolerance but close: thin sections with few points per side lose accuracy first.
  (c) Fin mass 68 g is solid PLA, an upper bound; no mass budget set, so unknown.
- Fix: none needed.
- Next config: decide the fin by function, not the airfoil: size it from the control-vane/stability
  model (sim/) once motor and duct are chosen, then rerun with that span and chord.
- Added later (SolidWorks cross-check of the v003 STEP, imported on the student's PC): volume 54,904.4 mm3, bbox 80 x 140 x 7.2008 mm. The analytic value is 54,906.4 and the code CAD gave 54,957.4 (+0.09 %), so SolidWorks agrees with the equation and the code CAD is the one that is slightly high. It passed only because the tolerance is 0.1 %. To do: add this value as a `cad_external` reference in v004 and look at spline point count for thin sections.

## wing_v001

<!-- auto:wing_v001 start -->
- Run: 2026-11-29 21:09 UTC, config `wing_v001.yaml`, parent `—`, status `illustrative`
- Changed: first iteration
- Checks: 7 pass, 2 fail, 2 unknown ([report](../results/wing_v001/report.md))
- Numbers (simulation, Re -): vlm: CLmax 0.9639, CDmin 0.00108, L/Dmax 150.3; aerobuildup: CLmax 0.9288, CDmin 0.0166, L/Dmax 16.9
  - FAIL: aerobuildup: CL slope vs Helmbold lifting-line (AR 7.50): expected 0.0842511, got 0.117374 1/deg. Helmbold is for unswept wings; rough sanity check for swept ones
  - FAIL: max |CL vlm - CL aerobuildup|, |α|<=4°: expected 0.08, got 0.127662 -.
  - unknown (limits not set): fits print envelope, part mass vs budget
<!-- auto:wing_v001 end -->

- What failed / what the loop missed: TODO
- Fix: TODO
- Next config: TODO

## wing_v001

(auto block above is rewritten by the runner; this entry is the first wing planform: 900 x 120 mm rectangular NACA 0012, AR 7.5, V = 12 m/s placeholder)

- What failed / what the loop missed: CAD volume matches the ruled-loft formula (0.01 %). The two AeroSandbox models disagree: VLM lift slope 0.081 /deg is within 3 % of Helmbold lifting-line (0.084), but AeroBuildup gives 0.117 /deg over |alpha| <= 4 deg (+39 %), because its CL is nonlinear near 0 (0.267 at 2 deg, then only +0.19 over the next 4 deg). VLM drag is induced only (CDmin 0.001, L/D 150 is not meaningful); AeroBuildup adds viscous drag (CDmin 0.0166, L/D 17).
- Fix: none in code. Rule for use: take lift slope from VLM, drag and stall trends from AeroBuildup, never quote VLM L/D. Both are simulation, uncorrected for the printed surface.
- Next config: wing_v002 with a taper and sweep to see whether the two models converge; later compare with AVL if a binary becomes available (MIT download host is blocked from the cloud container).

