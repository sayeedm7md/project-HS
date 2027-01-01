# Design A, round 2 | 1 January 2027

**FAIL. No winner.** The rods can take the loads that defeated the cables. The frame carrying those rods is too weak in bending, one brace intersects a cage arm, and the batteries cannot fit at any allowed balance target. At reduced lift, each vane needs about 83% of its lift limit. The cap is 70%.

No revised A or paired B missions ran. All new blocks are reserved and unused. Only the two unchanged legacy A aircraft ran calm regression missions. These are simulated estimates for an unarmed relay aircraft. No hardware was tested.

[Interactive checks](checks_A2.html) · [Amended plan](PLAN_A2.md) · [11 changes](CHANGES.md) · [Run log](../HANDOFF_A2.md) · [Round 1](../RESULTS_A.md)

## What passed and what stopped the programme

| Check | Result | Finding |
|---|---|---|
| Recorded seed and draw isolation | PASS | Scoped to readable evidence and independent blocks as described below |
| Contents of 49 old temporary directories | NOT RUN | Access denied on every retry |
| Archive regression, reference V2 and unit checks | PASS | Both references matched, 27/27 trim points, 4 original tests and 5 new checks |
| Installed mass and moments | PASS | Accounting closes at 3.96727 kg under the stated assumptions |
| Supported radial fit | PASS | Pack and ESC residuals 4.00 and 11.13 mm |
| Axial fit, insertion and installed balance | FAIL | No position meets both fit and 4–16% nominal margin |
| Wiring route and cooling | NOT RUN | No complete installation, conductor envelopes or thermal data |
| Foot equilibrium, rank, friction | PASS | 72/72 on assumed ground, all 12 nodes rank 3 |
| Buckling, axial and combined tube stress | PASS | Lowest buckling factor 3.74, combined factor 5.88 |
| Pin shear, lug bearing and lug bending | PASS | Lowest respective factors 2.91, 2.47 and 2.72 under guessed allowables |
| Anchor beam bending | FAIL | Lowest factor 0.44 against 1.5 |
| Sockets, bond, crushing, pullout, joint access under assembly | NOT RUN | Missing details and allowables |
| A total torque and individual lift at ×1.0 | PASS | At the mathematically required thrust only |
| A total torque and individual lift at ×0.6 | FAIL | All eight exceed 70% in every reduced-lift case |
| A installed hover thrust with sag | FAIL | Half-charge demand exceeds 44.57 N even at zero extra loss |
| Mixer signs, panel sweep and travel | PASS | No predicted panel-to-panel collision or stall in A8 trim |
| Support interference | FAIL | Brace and arm overlap by 0.75 mm in this layout |
| Inherited A force at equal deflection | FAIL | Too large. A static cap passes a unit check only |
| Frozen B paper torque and individual lift | PASS | Diagnostic only, no disagreement stop from this check |
| Servo hinge torque | PASS | 26.02% of stall at worst requested A8 load |
| Loaded rate measurement, lag and electrical supply | NOT RUN | Speed estimated only |
| Gmsh, CalculiX and loaded blade clearance | NOT RUN | WSL denied access. No calculated deformation or blade flex |
| Conditional flight programme | NOT RUN | Multiple paper gates failed |

## Mass, fit and balance

Using [the archived parts list](../parts.md) and [the installed ledger](installed.json), I replaced the original parts once. The original finned A11w was 3.63232 kg. Changing only the power parts saves 192.00 g. Changing only the landing gear adds 413.77 g. Replacing only the vane and cage group adds 28.88 g. Adding the missing provisions adds 84.30 g. These changes sum to the installed mass above. The earlier four-panel root layout with the listed power parts was 3.31360 kg.

| Group | Installed grams | Basis |
|---|---:|---|
| Two Pichler packs and Hobbywing ESC | 1,270 + 180 | Seller dimensions and mass |
| Four mains, four positive and four negative plane braces | 68.19 + 64.63 + 65.52 | Carbon tube geometry, assumed 1,600 kg/m³ |
| Pads and foot spiders, sleeves, 24 inserts, 24 pinned clevises | 64 + 24 + 48 + 72 | Fabrication estimates |
| Bulkhead brackets, anchor rails and radial beams | 48 + 87.70 + 69.25 | Brackets estimated, hollow aluminium members at 2,700 kg/m³ |
| Arms, two crosses, adapters | 95 + 40 + 24 | Fabrication estimates |
| Panels with shafts, eight KST X08 V6, saddles, links and leads | 60 + 71.2 + 40 + 12 + 16 | Servo seller data, other masses estimated |

The first 90 g rail and beam guess was low. The 10 × 20 × 1 mm hollow section gives 156.95 g across the four frames. I used that section mass for every reported A8 check. Fabrication is proposed only. Seller and material references are in [parts](../parts.md) and [vane research](../research/VANES.md). Availability in Iraq and battery shipping are unconfirmed. Eight servos and 24 clevises add assembly work. The original feet retain the owner's **looks penalty**. No price or build advantage was established.

One common list in grams covers motor mount 37.3, cover 12.4, rails and straps 17.6, plug 10.9, cable 70, wiring 120, nose 20, hub 10, horns and bearings 9.3, ring or equivalent supports 25 and wing mount 20. These are estimates. I replaced B's existing 9.333 g fitting provision in the accounting copy only. That copy weighs 3.82150 kg. The [frozen B input](../../B_program/search/final_shape/light_run/confirm/frozen.json) remains unchanged at 3.74653 kg.

Before moving the packs A's CG is 642.39 mm from the nose, margin −41.29%. Its model inertias Ixx, Iyy, Izz are 0.09919, 0.39025 and 0.42956 kg m². Estimated parasite drag area rises from 0.01053 to 0.04603 m² after replacing the leg and cage contributions. Estimated leg side area is 0.04476 m². The model uses approximate mass radii and the archived neutral point of 594.67 mm. Aerodynamic changes to that neutral point remain unmeasured.

| Target | Spare over 4%, points | Pack centres, mm | ESC, mm | Smallest axial gap, mm | Below 4% / below zero out of 200 |
|---|---:|---|---:|---:|---|
| 4% | 0 | 208.31 / 571.91 | 421.91 | −103.59 | 85 / 45 |
| 6% | 2 | 201.57 / 565.17 | 418.53 | −110.33 | 63 / 24 |
| 8% | 4 | 194.83 / 558.43 | 415.16 | −117.07 | 45 / 8 |
| 10% | 6 | 188.08 / 551.69 | 411.79 | −123.81 | 24 / 0 |
| 12% | 8 | 181.34 / 544.94 | 408.42 | −130.56 | 8 / 0 |

At x760 the supported ESC ends at 807.35 mm, beyond the bay. The table centres it in the widest remaining interval with the packs shifted together. The front pack extends ahead of x230 and the rear pack crosses the x565–605 spar boundary. Even allowing the ESC to overlap the front pack for an optimistic lower bound, the most forward possible CG is 617.01 mm. It must be at or ahead of 590.04 mm. Insertion cannot fix that. The mathematical 4% placement would give inertias 0.09919, 0.44274 and 0.48205 kg m². No physical layout was selected. Only the [200 archived offsets](../historical_cg_m.json) supplied the sensitivity counts.

## Landing

One foot at radius 450 mm takes 187.68 N vertically from 1.5 m/s stopped over 30 mm, plus 0, 46.92 or 93.84 N horizontally at each of 24 directions. Static friction μ = 0.50 is assumed. At maximum lateral load all that friction is needed. No surface was tested.

The original anchor centres remain. The two brace pins sit 10 mm ahead of and behind the lower anchor plane. Foot pins sit 40 mm up each line through the contact point. This makes the three forces concurrent. The largest force and moment residuals are below 1e−12 N and 1e−12 N m. All six old failures at 105°, 120°, 135°, 225°, 240° and 255° balance. At 240° one rod now carries 14.35 N compression where a cable could only pull.

Each of four feet and each of eight anchors has rank 3. Condition numbers are 4.66 at the feet, 2.41 at main anchors and 4.11 at paired lower anchors. These include assumed reactions from the separate rail and bulkhead frame. They establish force directions only. [All 72 loads and offsets](landing.json)

| Member | Pin span, mm | Peak compression / tension, N | Pinned Euler capacity, N | Buckling factor | Offset moment, N m |
|---|---:|---|---:|---:|---:|
| Main 10/8 | 376.84 | 485.14 / 0 | 1,812.78 | 3.74 | 0 |
| Brace 8/6, aft pin | 459.18 | 5.20 / 327.40 | 579.04 | 111.44 | 3.12 |
| Brace 8/6, forward pin | 465.55 | 14.35 / 340.66 | 563.30 | 39.26 | 3.21 |

Euler uses K = 1 and assumed axial E = 90 GPa. Assumed tube strength is 150 MPa in compression, tension and bending with 1 mm insert eccentricity. Minimum compression and tension factors are 8.74 and 9.68. The 3 mm steel pins use 100 MPa double-shear allowable. Two 2 × 12 mm aluminium cheeks use 100 MPa bearing and 120 MPa bending. These are guesses. Factored end demands are 728, 491 and 511 N rounded up. Bond and socket capacities are unknown.

Each loaded member transfers force to a separate support on the 41 mm motor bulkhead rim. Peak root moment magnitudes reach 39.31, 60.43 and 57.70 N m. Resolving bending about the two section axes at 120 MPa gives factors 0.55, 0.45 and 0.44. Even the main support alone fails. The vane crosses carry no landing reactions.

[Static gaps](gaps.json) are 3.78 mm between crossed rods and 4.64 mm between assumed 16 mm foot clevis envelopes. With cage arms 22.5° from the main legs, segment distances give a **0.75 mm brace-to-arm overlap**. Panel sweeps at opposing ±30° have lower bounds of 3.37 mm within a row and 4.43 mm between rows. Outboard servos at 122 mm radius have 12.5 mm radial space to the panels. Pivot bearings, horn sweep, assembly tools and the rotated adapters still need detailed geometry. Static blade gaps are 41.57 mm to the main sleeve, at least 62.89 mm to the braces and 10.8 mm to arms and rails. The last leaves only 0.8 mm above the loaded minimum. Neither landing nor full-thrust clearance can be passed from static gaps.

## Hover torque and servo

A panel can run out of lift well before reaching its travel stop. At the worst reduced-lift point the front panels each need 0.443 N from a 0.535 N limit. The rear panels each need 0.354 N from a 0.428 N limit. Both rows use **82.82%**. The per-panel rule fails independently of the total torque rule.

The pairs of travel figures below are for 0° and adverse 5° swirl. Swirl shifts the neutral angle once. The other columns apply to both angles. Side force is the remaining capacity in either direction on each axis while holding torque, up to the lift or travel stop. It is a mathematical estimate at the requested thrust. The motor cannot supply these A8 points at the assumed battery state.

| A8 lift | Extra loss | Gross N | Required / available N m | Total use | Individual use, all 8 | Travel magnitude | Side ±y / ±z N |
|---|---:|---:|---|---:|---:|---|---|
| 1.0 | 0% | 44.98 | 0.1906 / 0.3840 | 49.63% | 49.63% | 3.75° / 8.75° | 2.69 / 2.69 |
| 1.0 | 3% | 46.59 | 0.1974 / 0.3973 | 49.68% | 49.68% | 3.78° / 8.78° | 2.78 / 2.78 |
| 0.6 | 0% | 45.41 | 0.1924 / 0.2325 | 82.74% | 82.74% | 8.12° / 13.12° | 0.64 / 0.64 |
| 0.6 | 3% | 47.05 | 0.1994 / 0.2407 | 82.82% | 82.82% | 8.17° / 13.17° | 0.66 / 0.66 |

[All 40 paper points](torque.json) contain each panel force, limit, use, axis reserves and electrical estimates. The four-panel version at its original mass needs 127–212% of available torque. At the new mass it needs 139–232%. Both saturate, so neither has a valid trim reserve. At equal mass the second row and wider span improve torque, but the reduced-lift case still fails. At 5 m/s lateral flow the displaced wake reduces A8's maximum balanced torque to 0.1962 N m in the worst case against 0.1994 required.

**Frozen B diagnostic PASS** across the eight still-air points. The same integration uses its tapered 28–119.97 mm panels and ±15° travel. Total use is 16.85–29.59%, individual use at most 29.15%, side reserve about 2.83–5.42 N per axis. Gross demand stays below 46.00 N available. The separate 3.82150 kg common-allowance copy still meets torque limits but exceeds available thrust at 3% extra loss. It does not replace frozen B.

The [calculation](hover_A2.py) uses 96 radial strips, local Reynolds numbers, NeuralFoil NACA 0012 polars including a section proxy for B, and the original finite-span correction with efficiency 0.8. The old 130,000 Reynolds reference reproduces 1.04194 → 0.23927. The contracted wake occupies half the annular area. Participation is 90%, with an assumed further 20% reduction for the rear row. A8's Reynolds numbers are about 127,100–130,000. No measured row interference is available. The first local lift peak limits the panel. Opposite panels cancel transverse forces to numerical precision. Torque is integrated as radius times tangential force. The 0.6 multiplier reduces lift only.

At half charge the archived electrical model includes sag. Gross thrust must cover weight, profile and induced drag, the model's roll loss, and projected cross and servo drag before applying extra loss. The projected-area charge assumes full exposure and drag coefficient 1.1, including for outboard hardware. This is conservative and uncertain. B uses the same support and servo area proxy for the paper comparison. At the highest A8 demand the estimate is 29.30 V and 72.33 A, with 5.70 N support drag, 0.71 N panel drag and 0.33 N model loss. Required gross thrust is 47.05 N versus 44.57 N available. This is an infeasible demand calculation, not a measured operating point or F1 result.

The archived model maps its lift limit to 15°. At the same effective 8.12° deflection in the reduced-lift, zero-loss case it would give 1.352 N per panel against 0.428 N front and 0.342 N rear. I capped a static comparison at the strip force at each sampled angle. It never exceeds the paper curve. The inherited model fails the comparison and no revised dynamic model was cleared.

**Servo torque PASS under the stated assumptions.** At 6 V, 30% of 2.2 kgf cm is 0.0647 N m. Full far-wake pressure, a 15 mm arm from quarter to mid-chord, 30° travel plus 5° adverse incidence and lossless equal horns give at most 0.05613 N m. That requires at least 86.7% linkage efficiency to keep motor torque under the cap. A linear speed estimate gives 296–313°/s, about 0.20 s for a worst-case 60° sweep. A 0.08 s first-order lag would initially request 375°/s for a 30° step, faster than that estimate. The lag is assumed, and rate limiting matters. The ESC has a 6 V setting. Simultaneous current, connector losses and linkage friction lack data.

## Seed audit and flight status

[Audit](audit_A2.json) · [Exclusive reservation](seeds_A2.lock) · [Archive comparison and exact gains](regression_A2.json) · [Reference V2](trim_A2.csv)

The audit scanned 1,854 files including logs, code, reservations, CSV, JSON, JSONL and NPZ evidence. It verified 11,328 stored draw rows and the 200 historical CG offsets. It tested index overlap, the paired draw hash, the draw without the seed number and the seventh sampler value used for CG. All 688 reserved indices are distinct and clear against the scoped evidence. The 700 and 800 proposals overlap [archived training](../legacy/train_ai.py). Training and validation exclude 100–939, and earlier tuning excludes 0–23. The current prompt and plan copies are proposals. The catalog's “77 to 83 A” is motor current.

All 49 earlier paths are individually marked **UNRESOLVED** with Windows error 5. Eight are pip build, installation or target folders. The other 41 are scratch folders under B overnight (18), final shape (9), fix (7) and light confirmation (7). The locks, runners and completed results reside outside those directories. Their documented ranges and earlier B reservations are excluded, including the entire 11000–18199 band, historical screening and tuning. None of the new blocks needs a seed from those runs. The audit cannot rule out unlogged activity or unexpected files inside denied folders. A new denied temporary folder created by the discarded regression-copy attempt preceded any copy or simulator execution there. The successful reference run used an ordinary directory.

| Stage | Reserved inclusive range | Result for A and B |
|---|---|---|
| Screening | 24–87 | NOT RUN |
| Retune, at most two A survivors | 940–963 | NOT RUN |
| Confirmation at both side factors | 41000–41199 | NOT RUN |
| Final ×1.0 | 42000–42199 | NOT RUN |
| Final ×1.43 | 42200–42399 | NOT RUN |

No held-out mission was launched or retried. The lock records a reservation only. No gains were retuned, no pair frozen and no comparison statistics or 95% claims computed. The unchanged references used project cascaded PI/PID and archived gains, with no autopilot firmware.

| New-design verification | A | Frozen B on new blocks |
|---|---|---|
| V1 NASA, V2, V3 JSBSim half-step, V4 energy | NOT RUN | NOT RUN |
| F1–F3, F4 eight directions, F5 pitch step, F6–F9 | NOT RUN | NOT RUN |
| Mass, thrust, resistance, energy, lag, forward CG, aft CG and aero stresses | NOT RUN | NOT RUN |
| Paired missions at 0% and 3% additional loss | NOT RUN | NOT RUN |
| ArduPlane SITL, OpenFOAM and SU2 | NOT RUN | NOT RUN |

## Reproduction and solver limits

From A_program use the simenv interpreter named in [the original handoff](../HANDOFF_A.md), with Python bytecode disabled, one numerical thread, and temporary, Matplotlib and Numba cache paths under round2. Run [audit_A2.py](audit_A2.py) without the lock flag for a fresh read-only inventory of the evidence. It writes a separate recheck when a lock exists. Keep the existing reservation. Run [regress_A2.py](regress_A2.py), [paper_A2.py](paper_A2.py), [hover_A2.py](hover_A2.py) and [test_A2.py](test_A2.py) in order. The interactive page is a snapshot. Node [verify_page.js](verify_page.js) exercises its 117 data selections.

**FEA NOT RUN.** WSL returned E_ACCESSDENIED and no Windows Gmsh or ccx executable was on PATH. [run_fea.sh](run_fea.sh) uses an external Python environment with NumPy, Gmsh and CalculiX or the existing fea micromamba environment. [run_fea.ps1](run_fea.ps1) is a native alternative with those dependencies on PATH. [fea_A2.py](fea_A2.py) prepares two solid meshes each for the main, both braces, an isolated lug, a frame beam and a simplified cage sector under landing and thrust separately. It requests displacement, stress, strain, leg buckling and mesh comparison. Components use isotropic proxies, ideal joints and an unfolded cage sector. This cannot establish complete joint strength, rotated support clearance or blade flex. No convergence, stresses, strains, eigenvalues or deflections from either solver are claimed. Python and PowerShell syntax checks passed. Git Bash could not create a signal pipe, so shell execution remains unchecked.
