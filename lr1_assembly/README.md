# LR1-A hardware packaging mockup

Download and open `LR1-A-hardware-build.html` directly. Select **Shell off**, **Exploded**, or **Exterior**, then drag the model. The OBJ provides the same labeled conceptual geometry in millimetres for Blender or a mesh viewer. It is a visualization mesh. Profiles, fasteners, clearances, materials and structural joints still need detailed engineering.

## Chosen baseline

The first layout uses the nominal 1,000 mm nose-to-duct-exit LR1-A with a 1,600 mm wing and 75 mm maximum body diameter. It is sized against a **1 km outbound, 60 s stationary relay, 1 km return** reference mission. Choose the **100 g relay configuration** for this assembly. The 300 g row is a comparison. Electric uses one duct and one motor.

| Part | Candidate and status | Geometry in model |
|---|---|---|
| EDF | JP Hobby 120 mm 12S 760 Kv for verification. F1 is on hold because the seller reports conflicting motor diameters and weights. Mass model uses 710 g. | 120 mm nominal bore inside a 130 mm long conceptual duct. Hub, blades and vanes are visual geometry. |
| ESC | JP Hobby JP-150A HV OPTO. Use reported 310 g instead of the original 200 g estimate. | 75 × 42 × 30 mm body allocation centred at 800 mm. Actual case size, access and cooling unknown. |
| Battery | Gens ace GEA12S500060 12S 5 Ah candidate, sold as 222 Wh nominal and 1,542 g. Product page conflicts on configuration. Selection for layout use only. | 360 × 48 × 44 mm **airframe fit budget** centred at 302 mm. This block is neither a vendor dimension nor a measured pack. The earlier 420 mm model envelope would start at 92 mm and intrude into the nose bay. |
| Avionics | Flight controller, receiver and regulated supply, exact units open. Keep separate from OPTO ESC. | Representative 65 × 32 × 22 mm block. Harness, cooling and individual board sizes open. |
| Relay | Interchangeable 100 g design payload. Exact radio, antenna and power need confirmation. | 100 × 45 × 32 mm allocation below the wing root. Removal clearance and access door not engineered. |
| Vanes and servos | KST X10 remains a servo candidate. Quantity and loaded response need a defined linkage and mixer. | Eight schematic vanes. Servo bodies and linkages are omitted. |

The pack cross-section diagonal is about 65.1 mm. A 75 mm section with assumed 2.5 mm walls would give a nominal 70 mm internal bore. This leaves roughly 2.4 mm per radial side at the corners in a perfectly concentric cylinder, before mounts, wiring and tolerances. Relay and ESC are also allocations. Source evidence for Iraq stock or shipping remains open. [Supplier findings](../docs/component_search_results.md)

## Recalculation

The generator uses the central LR1-A1 model and updates both the battery and ESC masses. It retains 1.11 kg/m³, 110 s modeled vertical time, 20 W auxiliary power, 80% usable energy and 20% reserve of usable energy. The 551 mm CG station is retained as a target, with battery centre recomputed using LR1-A1 moment assumptions.

| Relay | Modeled mass | Central margin above reserve | Cruise sensitivity range |
|---|---:|---:|---:|
| 100 g | 4.238 kg | +6.21 Wh | +4.53 to +7.24 Wh |
| 300 g | 4.438 kg | −3.29 Wh | −5.05 to −2.22 Wh |

The range varies only the modeled cruise assumptions. It does not cover real pack sag, unaccounted installed weight, new shell/duct effects or mission wind. Margins are model results. The 100 g choice moves the project toward a concrete packing target while hardware procurement remains open.

From the repository root run `python -B lr1_assembly/size.py` then `python -B lr1_assembly/build.py`. No external package is needed. `mission.json` contains each case.

### Thrust sensitivity

The central 100 g configuration gives 1.44 T/W before voltage sag. With Claude's illustrative 44.4 V open-circuit, 35 mΩ, 112 A reference and square-law approximation for thrust and current, the ratio falls to **1.23** against the project's **1.25** screen. This sensitivity is displayed separately from the energy estimate. It leaves the hardware provisional pending installed thrust and loaded-voltage evidence. [Claude’s correction](../docs/battery_estimate_correction.md)
