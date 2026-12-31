# Design critique: keep the open baseline, defer the ring

**Verdict:** Keep the open 10-inch setup as a reference and add an open 11-inch candidate. There is no case yet for choosing the 140 mm ring or deleting the fins. The ring can pay on a low-drag installation, but it is close to break-even in the middle of the stated range even with a 20% hover thrust gain. The tighter constraint is how much vertical thrust remains when the vanes counter a crosswind. The open baseline also needs powered hover control; fins alone do not guarantee it.

## 1. Whole-mission energy

**Assumptions.** The open aircraft, including its small fins, is 4 kg. Use the specified rounded 40 N hover thrust and add the ring's 100-250 g on top. Give the ring no fin-removal credit until there is a stable replacement. Treat 0.3-1.2 N as added net axial drag at 25 m/s, relative to the 8 N open baseline. Use 1,200 W electrical in open hover and 65% battery-to-useful-power efficiency in cruise for both layouts. These are screening assumptions. Compare equal flight times; loiter, transition, trim, induced-drag growth from added mass, and cooling changes are omitted. If 4 kg is an all-up cap, extra ring mass displaces something else; use net mass and drag changes for the real comparison.

**Calculation.** A 254 mm disk has area `A = 0.05067 m²`. At `rho = 1.11 kg/m³`, ideal open shaft power `T^(3/2)/sqrt(2*rho*A)` is 754 W at 40 N and 1,216 W at 55 N. These are lower bounds, not battery powers. Define `G` as fractional total thrust gain at equal power with the same disk. With the same local `P ∝ T^1.5` scaling and electrical conversion:

```text
P_ring,hover = 1200 * [(1 + 9.81*added_mass_kg/40)/(1 + G)]^1.5
P_open,cruise = 8*25/0.65 = 308 W
P_ring,cruise - P_open,cruise = added_drag_N*25/0.65 = 11.5 to 46.2 W
t_hover,break-even = t_cruise * added_cruise_power / saved_hover_power
```

| Added mass / drag | Break-even for 20-30 min cruise, +10% thrust | Break-even, +20% thrust | Break-even, +26% thrust |
| --- | ---: | ---: | ---: |
| 100 g / 0.3 N | 1.9-2.9 min | 0.9-1.4 min | 0.7-1.1 min |
| 175 g / 0.75 N | 6.3-9.4 min | 2.5-3.8 min | 2.0-2.9 min |
| 250 g / 1.2 N | 14.7-22.1 min | 4.6-6.9 min | 3.4-5.1 min |

At 0% gain, extra mass costs 44-112 W in hover and there is no positive break-even time. At 3 min hover plus 25 min cruise, the open case uses 188.2 Wh. The middle ring case takes 195.6 Wh at +10% and 188.8 Wh at +20%; it needs about +21% just to tie. Its energy difference at +20% is too small to choose on. A single percentage from static tests is not an electrical efficiency map.

**Source check.** S1-020's 7 ft rig includes a centrebody, strut, and vane; it gives a scale for drag, not a clean-ring increment to add to an airframe already counting those parts. S4-017 is clean, empty, and at higher Reynolds number. S1-019's selected runs are edgewise, not axial cruise. No local record closes the actual open-versus-ducted cruise drag or efficiency gap.

## 2. Pitch, yaw, and hover wind

**Cruise calculation.** Interpolating S4-017's empty-ring plots to `D_i/c = 1.81` gives `C_Nalpha ≈ 4.35/rad` and aerodynamic centre about `0.27c = 38 mm` aft of the lip. The reference area is `D_i*c = 0.03556 m²`; `q = 347 Pa` at 25 m/s. This gives about **54 N/rad** normal-force slope, and **26-29 N m/rad** restoring pitch contribution if the specified CG distance is to the lip. If 0.45-0.50 m already refers to the aerodynamic centre, use **24-27 N m/rad**. Nominally that is about 4 times the old small ring's *force slope*, not 4 times the whole-aircraft static margin. The clean circular ring would offer similar yaw contribution by symmetry; the installed wing, body wake, supports, vanes, and fan break that assumption. A 100-250 g ring whose centre of mass is 0.45-0.50 m behind the original CG also moves it aft about 11-29 mm without rebalancing.

For conventional nose-up positive pitch moment, the aircraft has positive small-angle pitch static margin only if `M_alpha,total < 0` and `L_alpha,total > 0`; `SM = -M_alpha,total/(L_alpha,total*wing_MAC)`, where `wing_MAC` is mean aerodynamic chord. In the isolated estimate the remaining aircraft can use up at most 26-29 N m/rad of destabilizing slope before zero margin, if the ring slope and the arm really transfer. A specified positive margin requires subtracting `SM_target*L_alpha,total*wing_MAC` from that allowance. Wing dimensions and installed derivatives are missing; a numerical whole-aircraft margin would be invented. Yaw needs its own restoring sideslip derivative and damping, not a pitch-style margin borrowed from the empty ring. Wing position must change force as well as moment arm in the model; test wake/downwash and pitch/yaw separately.

**Source check.** S4-017 tested empty rings at chord Reynolds numbers of 0.70-2.11 million; ours is about 0.22 million at 25 m/s using air viscosity `1.8e-5 Pa s`. Powered normal-force results in S4-005/006 do not fix the installed force application point. S4-012's model already had a vertical tail; roll damping cured its transition divergence. It does not establish that fins are dispensable or that yaw damping alone solves transition.

**Hover calculation.** Use the lead's side-force model `F_side = k*sqrt(T_hover*rho*A)*V_wind` and moment `F_side*l` with `l = 0.45-0.50 m`. This is a screening model with an assumed effective arm; it does not include independent lip pitching moment or side forces on the wing and fuselage. `k = 1` is the lead's adverse case; `0.35` is a sensitivity from much larger, shorter S1-019 hardware, not a lower bound for this installation. A stress run at 55 N means an actual higher fan operating point, not a constant load in ordinary hover.

| Side wind | Side force at 40 N, `k=1` | Moment at 40 N, `k=1` | Moment at 40 N, `k=0.35` | Moment at 55 N, `k=1` |
| --- | ---: | ---: | ---: | ---: |
| 5 m/s | 7.5 N | 3.38-3.75 N m | 1.18-1.31 N m | 3.96-4.40 N m |
| 8 m/s | 12.0 N | 5.40-6.00 N m | 1.89-2.10 N m | 6.33-7.04 N m |
| 12 m/s | 18.0 N | 8.10-9.00 N m | 2.84-3.15 N m | 9.50-10.55 N m |

**Vane comparison.** With equal wind and vane arms, lossless vectoring would need about 10.6°, 16.7°, and 24.2° effective jet angle while keeping 40 N vertical. Vane angle is a separate quantity. Allowing the aircraft to lean changes the force balance and inflow, so solve force and moment trim together. To put one measured transfer on the scale, use S3-001's 70 mm exit: at 15° vane deflection, subtract the zero-angle normal force and divide by zero-angle axial thrust, `(139.8-36.2)/804 = 0.129`; axial thrust retains `642.4/804 = 0.799`. At 20° the corresponding factors are 0.152 and 0.690. If these fractions transferred to a 55 N neutral system with a 0.50 m vane arm, 15° would give **3.54 N m and 44 N axial**, and the 20° boundary **4.19 N m and 38 N axial**. The 20° point cannot even hold 40 N vertically on these assumptions. The 15° point is already marginal at 5 m/s in the full-momentum case, and it misses 8 and 12 m/s. The 0.35 case can fit on paper at 15° when evaluating a 40 N wind point, but it can reach 3.69 N m at 12 m/s if the 55 N wind case applies. When throttle is raised, recompute the wind load and axial loss together. If the added ring mass is on top of 4 kg the vertical thrust requirement is also 1-2.5 N higher.

**Source and judgment.** S3-001 actuates one vane pair on a small rig and has a nonzero neutral reading: the arithmetic estimates *incremental* authority for one axis. Simultaneous pitch, yaw and anti-torque can use up that authority. S3-008 needed about 13° trim at one upright 9.1 m/s condition with different geometry and moment datum. S3-013's small loss refers to figure of merit versus **effective flow turning**, not thrust loss at a particular vane command. Use these as sensitivities, not a transferable vane map. Trimming pitch at one wind point is not proof of passive yaw stability or safe transition.

## 3. The 26% figure and the hand-built gap

**Source.** S7-001's lossless model compares shrouded and open momentum ideals: `T_ring/T_open = 1.26*(A_exit/A_disk)^(1/3)` at equal shaft power. The straight exit gives 26%; exit-to-disk area ratio 1.3 gives about 37%. This is a reference for a model, not a cap on measured gain over a real open propeller. S7-003's straight-exit estimate is about +42% over its own open baseline at best blade angle; the open and shrouded loss mechanisms differ. That result does not transfer to an unchanged fixed-pitch propeller. The roughly 2x result in S7-001 used a stalled open comparator.

**Calculation.** A 1-2 mm **radial** gap on a nominal 254 mm swept diameter is 0.39-0.79% of diameter or 0.79-1.57% of radius. It needs **256-258 mm internal diameter at the rotor plane** for a true 254 mm propeller. If 254 mm is really the bore, the propeller must sweep only 250-252 mm before any other tolerances are counted. The 254.6 mm example in `LEAD_notes.md` would interfere with a 254 mm bore even when stationary. S7-003's 0.39% D is about the 1 mm end at our scale. S1-001's best tested geometry was 0.1% D, about 0.25 mm at our scale; its lip radius does not establish a best design for this rotor. S1-002 uses blade height rather than radius; S1-016 is a separate 120 mm rig. S1-012's +11% is from its 3% radius case; the 23-28% values are prior work. The 0.5 mm in S6-011 is a design value, not a measured achieved gap.

**Judgment.** Keep 0/10/20% as scenarios, not an expected band. Add a negative case, such as -10%, for a mismatched rotor, rough lip or installed losses. Use +26% as the straight-exit ideal reference, not a clamp. Distinguish static nominal clearance, minimum running clearance, and the part of the circumference with locally wide leakage gaps. Assign the net gain from matched-power data where possible; subtracting a separate gap or vane penalty from a gain already measured on an installed fan would count that loss twice.

## 4. One fixed-pitch propeller for both points

**Calculation.** Recomputed the lead's screening method at `rho = 1.11` from the local UIUC APC 10x5E and 10x7E twin-blade tables: multiply `C_T` and `C_P` by the same assumed 1.35, use `T = rho*n²*D⁴*C_T`, `P = rho*n³*D⁵*C_P`, and interpolate on `J = V/(n*D)` in the longer forward files `apce_10x5_kt0826_6710.txt` and `apce_10x7_pg0818_6519.txt`. Use the last static point's coefficients at the higher hover rpm. The results are open-rotor estimates, with no measured 3-blade equivalent.

| Proxy | 40 N static: rpm / shaft power | 55 N static: rpm / shaft power | 8 N at 25 m/s: rpm / shaft power | Tip speed at 55 N |
| --- | ---: | ---: | ---: | ---: |
| 10x5E scaled | 15,240 / 0.98 kW | 17,870 / 1.59 kW | 11,850 / 301 W | 238 m/s |
| 10x7E scaled | 14,240 / 1.08 kW | 16,690 / 1.75 kW | 9,920 / 281 W | 222 m/s |

The forward files run near 6,500-6,700 rpm and the static files stop below 6,710 rpm. The interpolation in `J` therefore still needs substantial rpm extrapolation. Scaling both coefficients by 1.35 leaves predicted propeller efficiency unchanged; it cannot establish what a third blade or a duct actually does. Even in the proxy, 10x7 saves about 20 W shaft in cruise while costing about 100 W in 40 N hover. That can be an energy trade worth testing, but at the reserve point it needs about 160 W more shaft power than the 10x5 proxy.

**Source and judgment.** S5-030's maker table claims 54.2 N at 1,968 W on an open 10-inch three-blade and 84°C after 15 s at full throttle. Neither rounds up to a proved 55 N rating nor proves a several-minute 40 N hover. At 32 V, the reserve estimate is roughly 64-70 A if combined motor/controller efficiency is 78%, before battery sag. At reserve the tip speed estimate is 222-238 m/s, about Mach 0.65-0.70 at 340 m/s sound speed. Require independent thrust, current, rpm and temperature checks at the actual battery voltage and installed airflow over the duty cycle. Require a documented blade rpm/load limit and a non-contact gap budget for diameter tolerance, runout, bearing and mount motion, ring ovalization, thermal change, and blade flex. A ring is not proven containment. An off-the-shelf propeller that fits at rest is not established for operation in a tight duct.

## 5. Options that deserve a fair comparison

- **Open 11-inch first; 12-inch if packaging allows.** Ideal induced power scales as `1/D`: at 40 N the estimates are 754 / 686 / 629 W for 10 / 11 / 12 inches, and at 55 N they are 1,216 / 1,106 / 1,013 W. These are 9% and 17% gains in ideal power before drag, rotor mass, and motor losses. A 12-inch rotor is 305 mm, just beyond the nominal 300 mm screen; compare the true installed envelope with the larger ring and lip. Try the larger open rotor with small fins and a credible powered hover and anti-torque control arrangement.
- **Separate the duct's jobs.** Compare a short full ring plus small fins with the 140 mm ring, and a guard-only option if protection is the requirement. A 254 mm ring with about 85 mm chord has `D/c ≈ 3`; Fletcher's slope increases to about 5.9/rad, but the smaller reference area gives about **44 N/rad**, 18% below the long ring in the same isolated estimate. Shortening is a trade, not a free tail improvement. A partial guard is neither an annular lifting surface nor a closed shroud in the model.
- **Counter-rotation if roll torque is the blocker.** Contra-rotation can reduce net reaction torque; a coaxial pair still shares one disk. Count interaction losses, power, mass, blockage and thermal load explicitly. The measured coaxial example S5-010 does not establish target thrust. Keep it as a contingency if the simpler layout lacks roll authority.

## 6. Three simulation decisions and rejection gates

These are proposed screening gates, not validated limits. Use identical mission profiles, battery assumptions and control limits for every candidate. Use measured maps to clear a gate whenever the current inputs are extrapolated.

1. **Geometry and mission energy:** compare open 10/11 inches, long ring and short ring plus fins; include a larger open disk where it fits. Run the mass, signed installed axial force, and efficiency ranges at 20-35 m/s, including fins, struts and trim once each. Reject the long ring as the energy choice if it only wins at the optimistic gain/drag corner or its gain is within uncertainty. If protection warrants an energy penalty, make that trade explicit rather than hiding it in the comparison.
2. **Tail and controls:** simulate 6-degree-of-freedom trim and transition with the wing station and CG varied, separate fan-on/off slopes and moment origins, and 5/8/12 m/s winds and gusts from different directions. Include zero-wind anti-torque, rate damping, vane limits, and vertical thrust left after trim. Reject fin deletion if pitch static margin is below a proposed 5% of mean wing chord in cruise, yaw is non-restoring there in the adverse installed model, or any required wind/transition case lacks controlled trim and recovery. As a starting screening rule, require no more than 16° steady vane command against a 20° limit, with the remaining authority available after coupled control demands. Report which wind first fails if the operating envelope is undecided.
3. **Rotor and electrical/structural feasibility:** simulate the actual rotor, duct, motor/controller and battery map through multi-minute 40 N hover, 55 N reserve at low battery voltage for the intended reserve duration, and 8 N net at 25 m/s. Include takeoff/landing ground proximity and minimum clearance under load. Reject **either** provisional 10-inch setup if it cannot maintain the required thrust after trim and sag, exceeds documented electrical, temperature or blade limits, or has unproven positive running clearance for a duct. Do not clear this gate on a simulated rpm or a vendor peak alone.
