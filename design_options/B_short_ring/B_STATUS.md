# Aircraft B status

1 January 2027. Unarmed university relay tailsitter. Simulation only; not built or flown.
The shape is frozen for this comparison, **conditional**, not ready to build or fly.

## Current shape

[Drawing](search/final_shape/B_shape.png) | [Full shape record](search/final_shape/SHAPE_B.md) | [Interactive tests](B_tests_explorer.html)

- Wing stays in place; 8 vane panels are 30% larger, 4.5 mm thick and 30 mm farther aft.
- Four 14/12 mm carbon-tube legs; both model battery packs move forward 22.5 mm.
- Simulated mass 3.7465 kg; centre of gravity 630.5 mm from the nose.
- Nominal balance margin is 4.0%: exactly the accepted model floor, with no spare for build error.
- Project cascaded PI/PID controller, unchanged gains; this is not an ArduPlane flight test.

## What the simulations found

The light-leg confirmation used paired seeds 18000-18199, 200 missions per case and side-force level.
Stronger side force means a 1.43 multiplier on model ring side force, not a measured wind frequency.

| Case | Full passes, normal / stronger | Control losses, normal / stronger | Paired rule |
|---|---|---|---|
| Original vanes, same light legs | 179 / 112 | 16 / 81 | Comparator |
| Frozen shape, no added thrust loss | 192 / 180 | 5 / 16 | PASS |
| Frozen shape, 3% added thrust loss | 179 / 162 | 18 / 33 | FAIL |

The separate 190/200 target is met at normal force only; 180 at stronger force falls short.
The no-added-loss shape passed the recorded numerical and flight gates and 8 separate safe-flight stresses.
The comparator failed F6. Stress passes do not mean every nominal gate passed under stress.
These are model outcomes, not proof of 95% reliability or hardware validation.

## Earlier tries

- Overnight, the earlier larger-vane model passed its paired comparison; the 3% loss confirmation failed. Its original 3 mm panel failed loaded-clearance checking. [Results](search/overnight/RESULTS.md)
- With heavier legs and unmoved batteries, the revised shape failed the paired rule: 169 / 164 full passes, versus original 187 / 115. The 3% case also failed F1. [Flight check](search/final_shape/FLIGHT.md)
- Moving the batteries forward with the heavy legs passed the no-loss paired rule, but only 156 / 135 missions were full passes; the 3% case failed the paired rule and F1. [Flight fix](search/final_shape/FLIGHT_fix.md)
- The light-leg battery screen selected 4% at both vane settings. The unmoved revised packs scored better in the screen but were outside the selectable margin. [Light-leg check](search/final_shape/FLIGHT_light.md)

## Open conditions and next work

1. **Thrust loss and heating: NOT RUN.** Measure motor, propeller, ring and vanes on a thrust stand. The 3% loss case fails the paired rule; the actual loss is unknown. Peak calm current is 62.3 A; the model uses an 82.8 A peak limit, while continuous capability and heating are unresolved.
2. **Leg strength: NOT RUN.** The hand buckling estimate is conditional; compression allowable, two-mesh light-leg FEA, sockets, clamps and fatigue remain missing. Tube stiffness and mass need verification.
3. **Battery and speed-controller fit: UNKNOWN.** Rear pack overlaps the assumed board by 37 mm axially; radial placement and board thickness are missing. Bare pack corner clearance is only 0.42 mm before supports and tolerances. Choose real packs and design the installation, wiring and cooling.
4. **Balance: at the floor.** Weigh actual parts and reassess CG and margin. Saved-draw analysis reported 85 of 200 below 4% and 45 below zero; that additional analysis is marked unchecked in [verification](search/final_shape/VERIFY_final.md).
5. **Vane and ring airflow: NOT RUN.** Earlier SU2 cases did not converge. Installed thrust loss, vane force and wing wake remain unverified; revised-shape ArduPlane SITL is also NOT RUN.
6. Nose, hub, horns, ring supports and wing mount still need design; part availability and shipping to Iraq are not fully verified.

Sources: [light-leg results](search/final_shape/FLIGHT_light.md), [leg assessment](search/final_shape/LEG_light.md), [freeze verification](search/final_shape/VERIFY_final.md), and [pre-set decisions](search/final_shape/DECISION_light.md).
