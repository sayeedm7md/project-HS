# LR1-A prototype datasheet and offline demonstration

**Build direction** · Retain the nominal 1 m nose-to-duct-exit LR1-A shape, 1.6 m span, 75 mm maximum body diameter, MH45 wing, one 120 mm electric duct, and swappable relay. Preserve the external shape while checking actual fit. The existing axial layout uses a 551 mm CG target, 569 mm spar station and 585–685 mm relay bay. Those are model stations. The fan-off corrected neutral point is about 564.8 mm. G1 endpoints remain open.

**Open the demonstration** · Download `LR1-A-demo.html` and double-click it. All data and graphics are embedded. No server, internet, account or 3D Builds service is needed. `mission_cases.csv` and `pitch_trace.csv` contain the numeric outputs. From a repository checkout, regenerate them with `python -B lr1_demo/build.py`. Python uses only the standard library. The viewer reads precomputed LR1-A1 trim, packaging and stability results and reproduces the new bench and energy calculations.

## Candidates to verify

**F1 HOLD.** The fan and ESC are catalog leads. Written quotations, Iraqi delivery and landed cost are still open. Baseline geometry is unverified. The 120 mm duct figure is the nominal internal diameter. The actual installed fan envelope still needs a drawing and measurement.

| Part | Quantity and candidate | Before selection |
|---|---|---|
| EDF and motor | 1 × JP Hobby 120 mm 12S 760 Kv, choose CW or CCW after confirming the exact variant and matching vanes | Resolve 42/50 mm motor diameter and 550/710 g listings. Get interface drawing and documented test conditions. Catalog $569 per Claude. |
| ESC | 1 × JP Hobby JP-150A HV OPTO | Confirm exact fan pairing and 12S maximum, continuous duty and cooling. Separate avionics supply needed. Catalog $142.98 per Claude. |
| Battery | 1 pack, 12S. Screen verified 222–306 Wh candidates using their actual mass and dimensions | Gens ace GEA12S500060 serves as comparison. Seller page conflicts on cell count. Catalog $224.99 and 1542 g per Claude. Confirm loaded usable Wh, sag, pack limits and delivery. |
| Control servos | KST X10 candidate. Quantity to follow the vane linkage and mixer design | Manufacturer sheet gives 28 g, 6–8.4 V and 0.12 s/60° at 7.4 V. Confirm loaded travel, backlash, torque, current and cycle response before fixing the layout. |
| Avionics | Flight controller with logs, IMU, telemetry, regulated supply and provision for the relay | Keep exact board and regulator open until vane outputs, mixing, rail current and sensor/relay interfaces are checked. |
| Power accessories | Compatible charger, harness, connector set, retention, measurement instrumentation | Document pack charging compatibility and complete installed mass. Check current and voltage ratings, routing and clearance. |
| Airframe and payload | Printed shell, wing and spar/joiners, duct support, vanes, legs, and removable relay carrier | Measure the actual fit including wiring, spar, relay removal, mounting and cooling. Confirm relay size, current draw and test data. |

The three published catalog prices subtotal **$936.97** before other parts or shipping. Iraqi stock and delivery remain unconfirmed. Quote the fan and ESC together. Evaluate each battery separately. Keep combustion off the first prototype buy list. [Supplier findings](../docs/component_search_results.md) · [Combustion alternatives](../docs/combustion_search_results.md)

## Results and how they connect

| Section | Result supplied | Boundary conditions and next measurement |
|---|---|---|
| Power and energy | 18 cases across three packs, two payloads and three cruise sensitivities. The 5 Ah case reproduces 6.21/−3.29 Wh central margins above reserve with the catalog 310 g ESC. The 300 Wh, 2.08 kg sensitivity gives 30.08/20.02 Wh with T/W 1.28/1.23 before sag. | No wind, density 1.11 kg/m³, 20 W auxiliaries, 80% usable and 20% reserve from usable. Measure pack voltage, current, delivered Wh and temperature against the actual duty cycle. The 300 Wh heavy case is hypothetical. |
| Actuators and control | 8 s virtual pivot response, 10° command from 1–4 s, independent thrust command and a moment pulse at 5 s. | I = 0.27/0.38 kg·m², torque lag 0.08/0.16 s, damping 0.30 N·m·s/rad, moment limit 1 N·m, PID gains 5/1.2/1.55, thrust lag 0.15 s. All are illustrative. Fit independent measurements of loaded servo response, thrust lag, inertia, and vane torque before tuning. Fixed translation and no aerodynamic pitch model. |
| Electrical display | A load trace linked to the virtual thrust response and an assumed battery sag curve. | Constant 44.4 V open circuit and assumed 35/70 mΩ, no state-of-charge or thermal coupling. Power is proportional to thrust to the 3/2 power plus 20 W. A guarded thrust stand with synchronized voltage, current, force and RPM logs supplies replacement maps. |
| Aero and transition | Existing fan-off mesh convergence and vane-coupled static trim sweep. Viewer shows lean, thrust and required vane authority at each solution, including rejections. | Keep root branches separate. Use measured or justified fan-on forces and moments, with uncertainty at stall and crossflow, before attempting a continuous transition. |
| Layout | Original axial component intervals and target CG. | 1D packing cannot check enclosure and connector fit. Replace with measured part envelopes and installed moments. Sweep battery and relay changes before moving the wing or duct. |
| PID versus AI | Conventional illustrative PID traces with a two-by-two inertia and actuator-lag comparison at fixed pack resistance. A separate resistance case uses the same controller and plant. Includes timestep-halving, overshoot and gust metrics. | Replay the same held-out commands and disturbances when adding AI. The current gains have no hardware authority. No AI controller was run. |
| Relay | Power included as a shared 20 W auxiliary assumption. | Measure payload power and communications separately. Coverage has no model in this release. |

Do not sum thrust-rig power traces into the mission model. The two calculations use different operating conditions. The viewer combines static results and time traces in one file with distinct labels. Integration into a six-degree-of-freedom plant requires the component maps, SI axes and signs, tolerances, synchronized clocks, calibration and held-out validation logs.

## Engineering sources and next division of work

The ArduPilot guide describes single-motor tailsitters using control surfaces in propwash. The guide gives a legitimate baseline for reviewing actuator mapping, while LR1-A's vanes still require their own mixer and authority checks. The ArduPilot SITL documentation explains running real autopilot code without flight hardware. JSBSim is a candidate for the next six-degree-of-freedom plant once aerodynamic and actuator tables are available. For ducted-fan transition methods consult Cheng and Pei (2024), already cited by the project. The numerical coefficients of that airframe do not transfer directly to this one. [ArduPilot tailsitters](https://github.com/ArduPilot/ardupilot_wiki/blob/master/plane/source/docs/guide-tailsitter.rst) · [ArduPilot SITL](https://github.com/ArduPilot/ardupilot_wiki/blob/master/dev/source/docs/sitl-simulator-software-in-the-loop.rst) · [JSBSim](https://github.com/JSBSim-Team/jsbsim) · [Cheng and Pei](https://doi.org/10.3390/aerospace11080654)

- **Claude** · Red-team the shortlist, seek documentary supply evidence where web access permits, challenge pack mass and vane authority assumptions, and propose the minimum set of measured component maps. Record evidence with the exact reviewed revision.
- **Codex** · Own reproducibility, source-to-model mapping, telemetry schema, test comparisons, and the offline presentation file. Review Claude’s return and integrate supported corrections.
- **Either collaborator** · Generate the same portable file from the pinned Git revision. The existing watcher can review Markdown and CSV evidence with signed-in CLIs. OpenCode or a local model could help extract fields from public manuals or check test logs after its availability is established. Hardware selection should rest on traceable evidence.

The near-term deliverable is the offline replay. Written approval covering the intended flight remains a separate requirement for both propulsion options. [Flight approval evidence](../docs/combustion_search_results.md#flight-approval-affects-the-whole-project-electric-included) A validated continuous mission, 3D aerodynamic model, software-in-the-loop controller and purchasable Iraq bill of materials remain subsequent work.
