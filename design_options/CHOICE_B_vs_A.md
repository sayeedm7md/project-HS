# Choice note: B (short ring) vs A (open propeller)

Date: 2027-01-01. Simulation only. No aircraft was built, and no hardware measurement was used.

## Recommendation

**Carry B forward as the simulation design candidate. Do not carry A forward with the current powertrain.**
This is a recommendation for the owner's choice, not a final build approval.

## B: short-ring tailsitter

Best documented shape in `B_program/search/final_shape/SHAPE_B.md`:

- Vanes area x1.3, station 30 mm aft; 4.5 mm carbon-rod/balsa vane panels.
- 14/12 mm carbon tube legs; battery packs moved forward.
- Calculated mass about 3.75 kg; balance margin 4% (the model's minimum).

Evidence:

- Overnight one-shot final, seeds 12000-12399, for the x1.3 vane option with the earlier leg:
  384/400 full passes at normal side force vs 373 original; 370/400 vs 218 at 1.43 side force.
  The stronger case missed the separate 95% target (370/380).
- Final light-leg shape, fresh confirmation seeds 18000-18199:
  192/200 normal and 180/200 at 1.43 side force; paired rule passed at 0% added thrust loss.
  This final shape has **not** had a separate 400-seed one-shot final.

Open conditions before build approval:

1. Bigger vanes fail the paired rule at an assumed 3% thrust loss. A 6-run thrust-stand comparison
   (original vs enlarged vanes, 3 repeats each) is the deciding hardware test.
2. Balance margin is exactly the 4% model floor, with no build-error allowance; the simulator's own
   CG scatter put many draws below 4%.
3. Rear battery and speed-controller axial overlap is unresolved; the stacked/offset installation is not designed.
4. Leg compression strength and CalculiX/Gmsh FEA are NOT RUN; buckling passes by hand calculation only.
5. Vane air-flow SU2/OpenFOAM cases did not converge; aerodynamic vane force remains model-estimated.
6. Real battery, ESC and their masses/dimensions are not fully sourced; Iraq availability is mostly unverified.

## A: open 11 inch propeller

Two rounds were run; neither reached revised flight tests.

Round 1 (`A_program/RESULTS_A.md`):

- Landing cables would have to push in 6 of 72 load cases; cables can only pull.
- Four vanes could not cancel propeller torque (about 126-128% of available lift).

Round 2 (`A_program/round2/RESULTS_A2.md`), with push-pull struts and eight vanes:

- Landing equilibrium and tube buckling passed, but the anchor frame failed bending (factor 0.44 vs 1.5).
- The two specified battery packs and ESC had no axial fit at any allowed balance target.
- At the conservative 0.6 vane-lift factor, every panel used 82.8% of its limit against a 70% cap.
- Installed hover thrust/weight failed the F1 margin even before the 3% loss case.
- A brace/cage overlap of 0.75 mm needs a small geometry fix.

Opus verdict (`A_program/round2/VERDICT_opus.md`): the failures are credible. A round 3 is not worth it with the
current EMAX 3220 / HQ 1145 / archived battery model. The mass limit implied by F1 is about 3.635 kg, while the
round-2 installed mass was 3.967 kg, and the vanes would still sit near 79% of their limit.

**Reopen A only if** a seller-documented powertrain gives about 10% more thrust for at most about 100 g extra mass,
with current, voltage, duration and battery data, and the packaging is redesigned. Otherwise the ring in B is doing
useful work: it gives the vanes a controlled, high-speed wake and protects the propeller.

## Publication

Both options are published as candidates on branch `options/design-choices` in `design_options/`.
`main` and the shared design files were not changed. Nothing here is a flight or build certificate.
