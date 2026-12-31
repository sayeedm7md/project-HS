# Facts read by the lead (to be added to the main list, page check still needed)

Local NASA/NACA files: downloads/nasa/*.pdf and *.txt (from archive.org, because ntrs.nasa.gov did not answer)
N002 NACA RM L7H25 (1948) static shrouded vs unshrouded, 48 in, 12 blades, dual rotating
- about 2x static thrust at equal power, CHIEFLY because the open propeller was stalled. Do not use as a general gain.
- shroud length and exit area had little effect on static thrust.
N017 NACA TN 4126 (small-scale shroud in a wing, three blades, gap 0.39% D)
- lip radius below 6% of D: marked loss, inlet flow separates. Range tested 0 to 12.5% D.
- shorter shroud: minor loss. Peak static efficiency about 10% higher than open propeller, at a higher blade angle.
- largest lip: load shared equally between propeller and shroud.
- ground close to the exit can cause very large thrust loss -> check for our leg height.
- propeller had no counter vanes and was not designed for a shroud.
N014 NACA RM L55B17 (1955) delta-wing tail-sitter flown with a ducted fan
- hover, take-off and spot landing easy without automatic stabilisation.
- about half the transitions without it failed: roll/yaw divergence near 50 deg angle of attack; roll damping fixed it.
N003, N013, N021, N023, N027 also saved, not read by the lead.

10-inch three-blade motors, MAKER bench claims, open propeller, search extracts only (pages not opened):
- AOS Supernova 3220 700KV, 170 g, GF1050x3, 32 V: 5859 g, 66.1 A, 2115 W; HQ 10x5x3 at 24 V: 4.3 kg, 65.9 A, 1582 W (rotorama)
- Xnova Cinelifter 3220, 155 g, HQ 10x5x3, 29.6 V: 5160 g, 67 A, 1983 W; 490KV on 12S: 5950 g
- Gemfan 1050 propeller 17 g, 254.6 mm

S6 review by lead (round 3)
- S6-015 Catafalcon 'thrust amplification 2.1': several-propeller craft against one four-blade propeller. NOT a ring gain; do not use as one.
- S6-011: 0.5 mm design gap is ~0.34% of the 145.5 mm throat; useful as evidence of what hand building reached.
- S6-014: cite Roark as a book, confirm edition and page before the report.
- Tip-over limit and ring ovalizing under landing load: calculate ourselves (S6-012 definition, S6-014 formula). No measured limit found.
- Truss against bent legs: no source found; compare by our own calculation.

S5 review by lead (round 3): enough for choosing. Topic closed unless a buyable motor needs checking.
- AOS 3220 700KV + GF1050x3, 32 V, maker table: 27.1 N 634 W; 43.6 N 1322 W; 54.2 N 1968 W. 170 g. Motor 84 C after 15 s full throttle -> short bursts only until cooling is shown.
- Disagreement: UM3220 maker stand test, 10.1x5.5x3, 29.6 V: 41.7 N needs 1851 W (40% more than AOS). Use both as best/worst case.
- 8 inch (203 mm): highest found 31.4 N at 1507 W. 200 mm open propeller did not reach 40 N in this search.
- JP Hobby 120 mm 12S seller: 73.5 N at 4972 W.
Lead calculation from UIUC wind-tunnel data (downloads/uiuc; two-blade APC 10 inch; CT and CP x1.35 ASSUMED for three blades; rho 1.18; data taken at about 6500-6700 rpm):
- 10x7E: 40 N at 13800 rpm, 1051 W shaft; 55 N 1695 W. At the 55 N rpm: 43 N left at 25 m/s, 32 N at 35 m/s. 8 N at 25 m/s: 283 W shaft, eff 0.71.
- 10x5E: 40 N 954 W; 55 N 1539 W; at 55 N rpm 37 N at 25 m/s, 20 N at 35 m/s. 8 N at 25 m/s: 304 W, 0.66.
- No ring effect or ring drag included. AOS 54 N at 1968 W electric is consistent with 1540 W shaft (78%).

S1 review: S1-012 +11% thrust at 3% R gap, 23-28% cited for 2% R. S1-014 percent (+35.6%) does not match 6.086/5.137 = +18.5%: do not use the percent. Ring drag at 20-35 m/s still needed.


S7 review by lead (round 2)
- N017 correction: '10%' is static EFFICIENCY (each compared with its own ideal). THRUST at equal power is about +42% with a straight exit (Fig. 10, plot estimate, lip 12.5% D, gap 0.39% D). User was told only 10%: corrected.
- OCR misread 30 as 50 percent (sharp lip shroud share). Every number from an old scan must be seen on the page image before use in the report.
- N017 ground effect (Fig. 13): 0.7 of thrust at h/D 0.75, 0.85 at 1.25; wing-submerged case. For D 254 mm: 19 cm and 32 cm.

S4 review by lead (round 5 of its log)
- Ring force slope read on page images, per rad on chord x diameter: N013 propeller off 3.6; N021 propeller off 3.4, powered V/nD 0.595 5.7.
- Simulator C5 (flight_sim/designs.py, model.py), same area: yaw 3.0 from the ring + 1.7 to 1.9 momentum term at 25 and 20 m/s, 7 N thrust = 4.7 to 5.0; pitch 1.7 (vortex-lattice value behind the wing) + momentum. Annular theory for our chord/diameter 0.96 gives 3.1.
- Same size of effect as the tests, not a validation: test chord/diameter differs (N013 0.68), so yaw may be 10-20% high. Decide a stress case with 0.8 x ring slope.
- Lead calculation: ring 280 mm outside x 140 mm long gives about 3.7 x the C5 ring tail force (theory scaling). Hover side force from wind (momentum term, sqrt(T rho A)) about 2.3 x for a 254 mm fan. More steadiness in cruise, more push in hover.
- S4-012: roll damping, not yaw damping or fins, cured the 50-60 deg divergence.

S3 closed by lead (13 sources)
- Graf 2005: 292 mm duct, 9.1 m/s crosswind upright: ~13 deg vane only to hold level, stall ~20 deg. Its reference point is near the duct lip; ours has the CG far ahead, so recompute, do not copy.
- No proven servo fully inside a duct wall, no bump drag test found. Estimate bump drag ourselves; label it an estimate.
- Four theses unopened (Brynestad, Omar, Penn State 390, Khoueini): downloads refused. Do not cite.

S7 closed by lead (22 sources)
- Ideal ring gain at equal power: 1.26 x (exit/propeller area)^(1/3) (Platt 1948 eq. 3). Straight exit = +26% ideal; Taylor plot ~+42% measured. Use +26% as the simulator's upper case until our own gap/lip loss is applied, not 42% or 2x.
- Coleoptere (ring wing) still had four swivelling rear fins and was lost during transition. Not proof for a finless ring aircraft.
- Aircraft histories S7-018..021 are magazine/museum pages: background only, not evidence for numbers.
- Not found: Cypher, GoldenEye, FanTail, iSTAR; wind limits; ring drag theory (S1 SoloTrek / S4 TN 4117 cover it).


S1 closed by lead (21 sources)
- S1_solotrek.csv runs 66-69 are EDGEWISE (side wind in hover), not cruise. Never use its drag coefficient for cruise.
- Lead calculation: side force there was median 0.32-0.38 of rho*A*sqrt(T/(rho*A))*V. Simulator assumes the full momentum value (1.0). Ring chord/diameter there 0.26, ours longer, so keep 1.0 as main case and 0.35 as a sensitivity case only.
- Cruise ring drag: TN D-4142 Fig. 9 CDo ~0.10 on chord x exit diameter (7 ft, includes centrebody, strut, vane). At 25 m/s, rho 1.11: 254x140 mm ring ~1.2 N, C5 size ~0.5 N. Low Reynolds number may be worse, no strut/vane may be better.
- No matched small-scale ring/open test at 20-35 m/s was found. State this gap in the report.


S4 closed by lead (17 sources)
- NACA TN 4117 (empty rings, five shapes): slope per rad 1.03/1.95/2.81/3.95/5.87 at inner D/chord 0.33/0.67/1/1.5/3; aerodynamic centre -0.11/0.14/0.20/0.25/0.35 chord. Plot estimates.
- Interpolated: 254x140 ring about 4.35 per rad; C5 120x130 about 2.6 per rad (simulator yaw 3.0 is about 15% high, before the body and fan effects).
- A short wide ring is a better tail per unit area than a long narrow one.
- Clean ring drag 0.01 to 0.025: at 25 m/s 0.12-0.31 N for 254x140. With strut, centrebody and vanes (TN D-4142) about 1.2 N. Use 0.3 to 1.2 N as the range.
- S4-005 / S4-006 moments use reference points that were not reconciled: do not use their moment numbers in design.
- No proof found of an aircraft flying stable with a ring as its only tail and no active control.


After audit and GPT critique
- Martin and Tung 2004 (254 mm, 18 m/s) is now the main hover source. Thrust at equal power (lead calculation from Fig. 8): gap 1.3 mm +32%, 1.9 mm +21%, 2.5 mm +11%, 3.9 mm +7%, 5.3 mm +3%. GPT break-even for 3 min hover + 25 min cruise is +21%, so the ring pays in energy only with a gap of about 1.9 mm or less.
- Same report: ring slope on D x chord about 3.5 per rad empty and 6.2 with the fan on, if the coefficient uses pi x D x chord (axis label is hard to read). Agrees with Goodson 3.4 and 5.7. Test 3.5 as the low case.
- A thick ring separates on its outer face even at 0 deg: use a thinner section with a gentle rear slope.
- Hover side force cases: 0.35, 1.0, 1.3 of the momentum value.
- Vanes: trim plus control within 15 deg. Lip: test 6% and 13%. Ring drag: 0.4 to 1.4 N, bad build 3.5 N.
- +26% is ideal theory, not a proven cap. Roll damping, not yaw damping alone, cured the transition divergence.
- Rule D4 citation corrected to S3-004.
