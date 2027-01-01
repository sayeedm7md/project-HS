# Open-propeller vanes for design A
2027-01-01. Unarmed university relay aircraft; 11 in (279.4 mm) open propeller. Research and hand estimates only; no simulations or flights.
Read WORKING_RULES.md and sim_standards.md. These are mounting candidates, not an approved design or a replacement for A's geometry.

## How the control works
- Each vane acts as a small wing in the propeller wake. Its side force is approximately 0.5*rho*V_local^2*S_blown*CL, with drag as well; integrate over the vane when the flow is uneven [1,2].
- Use aircraft body axes: x towards the nose/thrust, y right, z down. Pitch is about y, yaw about z, roll about x. In vertical hover body roll becomes heading rotation; SingleCopter documentation calls that rotation "yaw" [2,3].
- With vane force centre r=(-l,y,z), side force F=(0,Fy,Fz) gives moments M=(y*Fz-z*Fy, l*Fz, -l*Fy). This is the hand-derived cross product r x F; signs change if the vane lies ahead of the CG.
- Pitch: command the appropriate opposite vane pair to make the same Fz. Yaw: the perpendicular pair makes the same Fy. Their axial CG distance l supplies the lever arm.
- Roll: command tangential forces of the same rotational sense around the prop axis. Opposite vanes then have opposite lateral forces, cancelling translation while adding torque. A radial hinge lets each vane make a tangential force.
- A single propeller also applies reaction torque to the airframe. The vanes need steady anti-torque trim before any roll manoeuvre; that trim consumes travel and creates drag. Mirrored vanes need a sign-correct mixer [2].
- Swirl changes each vane's local inflow angle even at zero command. Use local axial AND tangential velocity, finite-span lift, stall and Reynolds number; a clean-wing CL slope alone is insufficient [1].
- Ideal, uniform, non-swirling hover momentum theory gives disk velocity vi=sqrt(T/(2*rho*A)), far-wake velocity 2*vi, and far-wake diameter D/sqrt(2), about 198 mm here. This is a derivation from continuity and momentum [1], NOT A's measured wake width.
- Real measurements contradict treating that contracted diameter as a constant cylinder: Deters et al. measured static wakes spreading beyond x/D=0.5, with declining peak axial/swirl velocity. Their static expansion angles were commonly 6-8 deg [1, pp.9-12].
- In advancing flow their contraction occurred by x/D=0.5 and width stayed roughly constant to x/D=3; swirl remained measurable. Tested props were 4.2, 5 and 9 in, not this 11 in prop [1].
- During transition the wake skews and its overlap with each vane changes. Include crosswind, fuselage/wing blockage and vane interference; do not keep full blown area or constant effectiveness at every attitude [1,3,7].
- Vanes exchange momentum with the flow and reduce useful axial thrust through their drag/interference. No source read establishes a fixed percentage thrust penalty for A.

## Response time and measured evidence
- Air response and servo response are separate. Illustrative assumptions: 60 mm chord in 20 m/s flow gives c/V=3 ms; a motor/wake change travelling 150 mm takes about 7.5 ms. These are convection scales, not settling times or measurements.
- The seller's X08 table gives 0.15 s/60 deg at 6 V and 0.09 s/60 deg at 8.4 V [6]. At 1:1 linkage, a 30 deg move would take roughly 75 or 45 ms at the listed speed; acceleration and aerodynamic load can increase it.
- Expect servo travel, linkage flexibility, filtering and control scheduling to dominate those illustrative air-flow times. No measured loaded lag, bandwidth or first-order time constant was found for A; the project's 0.08 s assumption is unverified here.
- Nguyen et al. report up to 500 ms from control signal to aircraft angle response [4, p.6]. This includes the vehicle/controller, and the paper does not isolate which prototype supplied that plot; it cannot establish an open-prop vane lag.
- Matched measured CL(delta), maximum side force and hinge moment for an 11 in open-prop vane assembly: NOT FOUND in the sources read. Deters supplies measured wake velocities, not vane lift coefficients [1].
- Relevant measured effectiveness data exist: Bhandari et al. used a 6-axis balance and deflections -30,-15,0,+15,+30 deg at transition conditions of 10,20,25 kt [7, pp.8,17-20].
- Their Figures 20-23 plot force and pitch-moment increments with propellers inactive/active; some active-prop cases have REDUCED pitch-moment increments. This is a lift-plus-cruise wing assembly, not A's radial vanes. Curves were not digitized; no numeric coefficient is transferred.

## What actual aircraft show about mounting without a duct
- Nguyen's Figure 13 prototype 4 visibly uses a bare cruciform structure; its caption identifies prototypes 1-4 as no-duct configurations [4, p.6, figure inspected]. The paper uses 4 servos, but the photo does not resolve their exact brackets or linkage lengths. A bare-cross servo installation is not fully documented there.
- Their Figure 4 "open" version has a spherical cage with circumferential members [4, p.2, figure inspected]. It is NOT evidence of a completely ring-free mounting.
- The open-prop ParkMaster PRO manual explicitly puts elevator/rudder servos in fuselage recesses and aileron servos in wing recesses, driving control horns through pushrods [5, pp.14-15; Figures 12,31,34].
- Its parts list gives 1 mm pushrods of 70,85 and 115 mm [5, p.17]. This is a real 3D aeroplane mounting precedent; ArduPilot documents prop-hanging 3D aeroplanes as the single-motor tailsitter pattern [3]. It is not a flight demonstration of our 4-vane conversion.
- Fuselage/wing mounts protect the servo and avoid a surrounding ring, but long linkages add play, buckling risk and friction. Local strut mounts shorten linkages but add blockage and put servo mass aft; attaching to legs shares structure but transmits landing loads. These trade-offs are engineering inferences.
- Ball-Drone Mk II explicitly mounts its servos in a lower ring [8]; it is excluded as a no-ring precedent. No fully documented motor-strut or leg-mounted 11 in vane aircraft was verified in this search.

## 3 buildable candidates for A
Common illustrative geometry, NOT measured or frozen: 4 radial vanes, each 50 mm radial span x 60 mm chord, running r=45-95 mm; force centroid r about 70 mm, axial CG-to-vane distance l=350 mm.
Keep the same vane stations for a fair mounting comparison; proposed vane centre is 150 mm downstream of the prop plane. Compatibility with A's actual CG/body/wing/legs is NOT CHECKED.
Use foam/balsa vanes with printed ribs/horns, wire hinge shafts and replaceable printed bushings. Support the hinge load with bearings/bushings; do not make the servo output bearing carry the whole cantilevered vane.
All masses below are rough add-on budgets: 4 servos total 35.6 g from [6], plus estimated vanes/shafts, mounts, rods, fasteners and leads. Existing motor/prop/body/legs and a common servo power supply are excluded.
| Layout | How to build it, with no surrounding ring | Rough mass | Lever arms and trade-off |
|---|---|---|---|
| Bulkhead cross/spider | Bolt an open 4 mm carbon-tube cross to the aft structural bulkhead/motor-mount structure; printed standoffs carry tip pivots, servos sit in root saddles with short rods. | 95-130 g: 35.6 servos + 15-25 saddles + 15-25 cross/standoffs + 20-30 vanes/shafts + 10 leads/fasteners. | l=0.35 m, r=0.07 m assumed; direct, inspectable linkage; added wake blockage, motor vibration and aft mass. |
| Existing 4 legs/booms | Clamp 1 servo to each structural leg downstream of the rotor; 80-160 mm rods drive separately supported vanes. Printed split clamps are replaceable. | 90-120 g budget; assumes existing legs need no strengthening, which is unverified. | Same assumed arms; little new framework, accessible servos; landing shock, leg flex and longer rods affect control. |
| Internal fuselage tray | Screw 4 servos to a removable tray; 180-300 mm guided carbon pushrods/wire ends drive a separate aft bearing spider. | 100-130 g budget; rods/guides and spider included, reinforcement unknown. | Same assumed arms; servo mass can move towards CG and out of wake; more alignment work, friction and backlash. |
For these assumed arms, each 1 N side force gives 0.35 N m pitch/yaw contribution; 2 equal-force vanes give 0.70 N m. 4 vanes each making 1 N tangential force give 0.28 N m roll, before subtracting prop reaction torque. These are geometry examples, NOT predicted available forces.
Keep every frame, rod, wire and full-travel vane envelope clear of the swept rotor under flex. No mount may rely on a prop guard or ring. Clearances, fatigue, flutter and load capacity remain NOT RUN.
Seller found [6]: X08 V6 table lists 8.9 g, body 23.5x8x16.8 mm, 2.2 kgf cm STALL torque at 6 V; the prose says 8 g, so budgets use the table's heavier value. Stall torque is not a continuous rating or proof of adequate hinge torque.
Seller found [9]: 4 mm carbon tube and 1.0/1.5 mm music wire; [10] lists a removable 3.7 g servo frame with external plain bearing (50x36x9.8 mm), an optional alternative to printed saddles. Printed parts are buildable proposals; no CAD or prints were made.
Listings were open on 2027-01-01. Shipping to Iraq, landed price and continuing stock are UNVERIFIED; no contact or checkout was made. Servo power-supply capacity/mass and part qualification remain open.

## Sources actually opened
[1] Deters, Ananda and Selig, 2015, *Slipstream measurements of small-scale propellers at low Reynolds numbers*, relevant excerpts from pp.1-5,9-12,15 read: https://m-selig.ae.illinois.edu/pubs/DetersAnandaSelig-2015-AIAA-2015-2265-LRN-PropSlipstream.pdf
[2] ArduPilot, SingleCopter flap mixing and motion directions, page read: https://ardupilot.org/copter/docs/singlecopter-and-coaxcopter.html
[3] ArduPilot, tailsitter types, body/hover axes and disk-loading scaling, page read: https://ardupilot.org/plane/docs/guide-tailsitter.html
[4] Nguyen et al., 2017, *Control system design and model development for a ducted-fan singlecopter*, relevant text and Figures 4,8,13-14 inspected: https://std.vnuhcmjournal.com.vn/index.php/std/article/download/1089/1460/2680
[5] MULTIPLEX ParkMaster PRO manual, English assembly sections and parts list read: https://www.multiplex-rc.de/userdata/filegallery/original/6064_214275-bedienungsanleitung-pm-pro--de-en-fr-it-es.pdf
[6] HyperFlight X08 V6 product/specification table read: https://www.hyperflight.co.uk/products.asp?code=KST-X08
[7] Bhandari, Atkinson and Comer, ICAS 2026, *Experimental characterization of propeller-wing interactions for a subscale lift + cruise VTOL UAV*, pp.1,8,17-20 relevant text read; plots not digitized: https://www.icas.org/icas_archive/icas2026/data/papers/icas2026_0689_paper.pdf
[8] Ball-Drone Mk II builder's assembly instructions read, ring-mount counterexample: https://hackaday.io/project/175512-the-ball-drone-project-mk-ii/
[9] Supplier category pages read: https://www.hyperflight.co.uk/products.asp?cat=Materials&subcat=Carbon+Tube ; https://www.hyperflight.co.uk/products.asp?cat=Materials&subcat=Piano+and+SS+Wire
[10] Supplier external-bearing servo frame page read: https://www.hyperflight.co.uk/products.asp?code=SR-20110
Unread: *Development of a tube-launched tail-sitter UAV*, publisher PDF returned 403; search snippets are not evidence: https://journals.sagepub.com/doi/pdf/10.1177/17568293241254045

## What the simulator needs next
- Exact per-vane area/shape/hinge/force-centre coordinates, aircraft CG/inertia and mixer signs; prop RPM, thrust, shaft torque and voltage-dependent motor dynamics.
- Local axial/swirl flow and wake overlap versus radius, downstream station, throttle, crosswind and transition attitude; vane CL/CD/hinge-moment maps versus effective angle and Reynolds number, including stall and interference.
- Loaded servo rate/torque/travel/deadband/backlash and electrical supply limits; measured command-to-vane delay, filtering and structure compliance; vane/frame thrust loss and cruise drag.
- NO MATCHED SOURCE for A's vane coefficients, maximum side force, hinge torque, swirl/overlap map, loaded lag, thrust penalty, mount masses or structural strength. All candidate dimensions/arms/mass budgets and 20 m/s response examples are assumptions. Literature review completed; A's flight, airflow, strength and packaging checks are NOT RUN.
