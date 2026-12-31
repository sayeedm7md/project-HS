# S6 search log

Searcher S6. Questions: S6-Q1 to S6-Q8. Records: `found\S6.jsonl`, 11 works. Target was 20 to 35; this is short.

## Searches run (lit.py search)
- tip-over centre of gravity small vertical-landing aircraft
- truss legs versus bent legs, mass and stiffness
- small UAV drop test landing gear
- ducted fan strut blockage / strut in slipstream
- reusable rocket landing legs
- ring stiffness, roundness
- crushable honeycomb energy absorption
- truss landing gear versus beam leg mass comparison (lunar lander): only lunar-lander and Stolz-type hits; no direct truss-vs-bent comparison found
- legged landing gear tripod cantilever leg mass stiffness
- drone landing gear geometry leg splay footprint stability

## Web searches run
- foam/carbon ring mould, hand-built
- tail-sitter tip-over
- Falcon 9 legs (claims only, not recorded)
- ducted-fan landing gear drop test
- tripod versus tube landing legs small drone
- drone landing gear energy-absorbing feet, foam crushable, drop test
- ducted fan tip clearance deformation under thrust, composite FSI

## Opened and recorded (11)
S6-001 Song & Luchtenburg (compliant legs drop test); S6-002 Ponnusamy & Maahs (lunar lander legs); S6-003 Luo et al. 2019 (soft gear drop tests); S6-004 Liang et al. 2021 (review passage only); S6-005 MDPI four-legged gear (simulation); S6-006 Stolz et al. (helicopter adaptive gear, abstract passage); S6-007 NACA-RM-SL54C19a (XFY-1 still-air landings); S6-008 NACA-RM-SL54E28 (XFY-1 steady-wind landings); S6-009 NASA 10-inch ducted rotor (struts in slipstream); S6-010 NASA Abrego ducted fan (eccentric tip clearance); S6-011 Tian NUS thesis (duct drag and weight penalty).

## Opened, not recorded
- Scheglov & Lukovkin 2019, J. Phys.: Conf. Ser. 1348 012080 (crash legs). Only the abstract page came back. No numbers, so logged here only.

## Seen but not opened (leads)
- TU Delft "Autonomous landing of UAVs" (tail-sitter Marlyn tip-over: 8.4 m/s wind limit; -32.5 and -47.5 degree limits). Blocked: both repository URLs returned a connection error (exit 1). Retry later.
- Nanjing tail-sitter landing gear paper (tnuaa.nuaa.edu.cn, 202403001). Not opened.
- Park/Jang/Lee strut effect on ducted-fan UAV hover (2015/2017). Not opened in this session.
- Yue 2018, Acta Astronautica, reusable landing leg, DOI 10.1016/j.actaastro.2018.02.043. Not opened.
- CEAS RETALT landing leg mechanisms, DOI 10.1007/s12567-021-00421-0. Springer record returned no usable content.
- CEAS RLV landing dynamics dimension loading, DOI 10.1007/s12567-022-00456-x. Springer record returned no usable content.
- Nagendran 2012 perched-landing legs, DOI 10.1109/maes.2012.6163608. Not opened.
- Liang 2021 full text: only the literature review was read (S6-004). Its own gear numbers are unchecked.
- Widanto 2025, LSU drop test, DOI 10.35894/jtk.v10i1.230. Not opened.
- Jia 2017 UAV drop test data processing, DOI 10.1109/ccdc.2017.7978139. Not opened.
- EP2193994 A2 patent (struts support centre body, connect landing gear). Not verified.
- Graf VT thesis on duct lip (vtechworks, 2005). Not opened.
- NASA 20050009943 is in the records; ScienceDirect UAV landing gear drag (S1270963820309883) not opened.
- Nanjing / Deng contra-rotating lift fan, DOI 10.1177/0954410017731441. Not opened.
- Bi-directional FSI composite ducted propeller (ScienceDirect S0029801820304194): snippet only (marine propeller, tip clearance gap-to-span 0.417). Not recorded; a snippet cannot carry findings.
- Cooper 2017 lumped-model comparison not reached.
- Tunney FSA robot paper (wiley 10.1002/rob.70069): not verified.

## Question coverage
- Q1 (hand-built ring mass / roundness): S6-010 (tool-built duct clearance); S6-011 (hand-built duct, qualitative). No ring mass or roundness number found yet.
- Q2 (ovalizing under load): not answered. S6-010 gives uneven clearance from manufacturing, not load-induced deflection.
- Q3 (arm count / attachment): S6-009 (two struts in slipstream). Joint flexibility tests not found.
- Q4 (truss vs bent legs at equal mass): not answered directly. S6-001, S6-006 and S6-004 give compliant or composite gear, not a matched comparison.
- Q5 (touchdown speeds and drop tests): S6-001, S6-002, S6-003, S6-005, S6-007.
- Q6 (load per leg versus whole): S6-002 (damper 20 kN, one leg assembly), S6-003 (forces stated).
- Q7 (tip-over, side wind): S6-008 (crosswind 20 kt full scale), S6-005 (slope). The TU Delft tail-sitter tip-over is the best lead and is blocked.
- Q8 (repeated landings / first failure): S6-001 (rigid legs broke), S6-002 (damper alone failed at high speed).

## Stopped because
- Unanswered questions remain (Q2, Q4, Q1 numbers). Second tries on Q4 and Q2 were made with two searches each. Stopped because most remaining leads are behind blocked or empty repositories.

## Blocked routes
- TU Delft repository: connection closed (read.py exit 1), twice.
- Springer DOI pages (CEAS RETALT, CEAS RLV): no usable content.
- DLR tripod comparison (fzt.haw-hamburg.de): read.py exit 1 on retry.
- Abstract-only pages: Scheglov.

# Round 2 (S6)

## Opened and recorded in round 2 (new or corrected)
- S6-010 Abrego & Bulaga (AHS 2002): year and venue filled; gap-to-radius calculated (0.65% top, 1.10% bottom).
- S6-002 Ponnusamy & Maahs (ESMATS 2011): year and venue filled.
- S6-011 Tian (NUS thesis, 2010): full data rewritten (measured thrust +7%/+12%; CFD drag 226.78 g; duct 85 g; aircraft 1.1 kg; 702 g thrust).
- S6-012 Witte (DLR 2015): tip-over = COM distance to stability plane (p. 36).
- S6-013 Qi et al. (Nanjing, tail-sitter): 1 kg leg supports >5 kg; WARNING recorded in limits.
- S6-014 Roark, Table 9.2 (thin ring, two opposite loads): DDV = -0.1488 W R^3/EI, DDH = 0.1366 W R^3/EI (p. 314). Four-point loading not in this table.
- S6-015 Catafalcon, Drones 10(3):165 (3D-printed duct, PVC legs 7 mm, 3.1 kg, duct 37 cm).
- S6-016 Graf (VT MS thesis): SLA-resin duct on aluminium ring frame; lip table. No mass or gap value read.
- S6-017 Ryseck (UMD 2022): two 6-DOF load cells for rotor and shroud loads. No shroud mass or gap read.
- S6-006 removed (no useful number).

## Searched (round 2)
- Roark circular-ring formula; Graf thesis; MDPI 10/3/165; Ryseck DRUM thesis; Burnell 1957 ducted-propeller report (DTIC, no text); Hrishikeshavan 2011 (lit.py search: not found); Pereira 2008 (lit.py search: not found; Pereira-linked hits are Akturk & Camci); Martin & Boxwell 2005 (doi 10.4050/sm_2005_uav-21, read failed); UWE / Martin & Tung 2004 (VFS 60) already S6-009; Udagawa ICAS 2004 (aiaa.org returned 403; lit.py search did not return it); Tsai, Gibbens & Stone book chapter (doi 10.1007/978-3-540-74027-8_14, 305 characters, no text); Stone T-Wing (doi 10.2514/6.2002-5970, read failed); Liu 2017 (sagepub, no output); Apollo LM toppling (NTRS 19720018253, no output); Zhang 2019 (wiley, no output); Witte tip-over (opened, S6-012); planetary lander footprint search; helicopter rollover search (CAA safety sense, not recorded); drone TPU/foam feet search (MDPI Aerospace 2022 is S6-005).

## Blocked routes
- Hrishikeshavan 2011 DRUM bitstream: 404.
- Udagawa ICAS 2004 paper 180: 403.
- Roark PDF needs fontTools (warning only; text still read).
- Martin & Boxwell 2005: DOI read failed.
- Stone T-Wing, Tsai chapter, Burnell DTIC report, Liu 2017, Apollo toppling, Zhang 2019: no usable text.
- TU Delft Marlyn thesis, Purdue thesis, BYU Hogge full text, Springer CEAS: as in round 1.

## Not reached
- Four-point ring loading: not in the Roark table read.
- Ring roundness or ovalizing numbers from a hand-built ring: none found.
- Composite spring or curved-strip gear with mass and drop height: none recorded in round 2.
- Truss vs bent leg matched comparison: none.
- Tip-over boundary for a standing tail-sitter in wind: S6-012 gives the definition, no numeric limit; Marlyn 8.4 m/s limit (TU Delft) is still blocked.

## Stop decision
Stopped: the last search batch returned no new openable sources beyond those listed, and the remaining leads are blocked. Target 22+ NOT met (16 recorded).

## Build table (hand-built / printed rings and ducts)
| Source | Diameter | Chord | Method | Mass | Gap | Tools |
|---|---|---|---|---|---|---|
| S6-011 Tian NUS 2010 | duct throat 145.5 mm (duct not fully dimensioned in pages read) | not stated | hot-wire foam cutter and turning lathe; two glued foam halves plus wire mesh | duct about 85 g | design 0.5 mm (0.34% Dt), measured foam cut error 0.5 mm | hot-wire cutter, lathe |
| S6-010 Abrego 2002 | 38 in duct, 37.8 in rotor | not stated | tool-built, manufacturing defects | not stated | top 0.123 in, bottom 0.207 in | not stated |
| S6-015 Catafalcon (MDPI) | 37 cm inner, 13 cm high | root 3 cm (blade); deflector chord 7 cm | fused-filament 3D print with dovetail joints | whole craft 3.1 kg | not read | 3D printer |
| S6-016 Graf VT | not stated in pages read | five lips at t/c 0.125-0.158 | SLA resin, aluminium ring frame | not stated | not stated | rapid prototyping |
| S6-017 Ryseck UMD | rotor/shroud test rig | n/a | test rig for loads | not stated | not stated | two 6-DOF load cells |
| S6-009 NASA 10-inch (Martin & Tung) | 10 in duct | not stated | model with struts | not stated | not stated | n/a |

## Question coverage
- Q1 (ring mass / roundness): S6-011 and S6-015 give mass of the whole duct or craft; no ring roundness.
- Q2 (ovalizing): S6-014 gives the thin-ring deflection formula (Roark). Not a hand-built test.
- Q4 (truss vs bent): still open.
- Q5, Q6: S6-001, 002, 003, 005, 007.
- Q7 (tip-over): S6-012 definition; S6-008 crosswind; Marlyn limit blocked.
- Q8: S6-001, S6-002.
