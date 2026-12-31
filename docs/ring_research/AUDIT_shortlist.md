# Audit of SHORTLIST.md (rows A1-F2 and every Rule)

Target aircraft: 250 mm fan, 4 kg electric tail-sitter, CG well ahead of the ring.
"Viewed" = page image looked at. "Text" = page text read or searched. "Plot" = read by eye from a graph, about +/-10%.
PDF page numbers count from 1. Nothing here is a measurement of our aircraft.

## Corrections that change a design decision

1. **Lip size (A2).** Taylor's own plot is flat from 6% to 12.5% of diameter. It does not show that a bigger lip helps. The 13% lip rests only on Pereira's 16 cm rotor, where 13% was the largest size tested. On a 254 mm fan 6% is 15 mm and 13% is 33 mm. Test both.
2. **Side force (Rule B).** The "full momentum" value is not a safe upper limit. Parlett's powered 457 mm shroud, edge-on to the wind, gives about 1.1 to 1.35 times that value. Goodson's 381 mm gives about 0.7 to 0.9. Use 1.0 as main case, **1.3 as the high case**, 0.35 as the low case.
3. **Vane limit (Rule D).** Row D2 shows 31% axial loss at 20 deg. From 55 N that leaves 38 N, below the 40 N needed to hover. At 15 deg the loss is 20%, leaving 44 N. This is a worst case (all vanes, that vane layout), but 20 deg is a stall limit, not a normal working limit.
4. **Damping (Rule C).** The C3 source says roll damping fixed the divergence and yaw damping alone did not. The rule asks for "roll and yaw" as if both were shown.
5. **Tip gap (A5).** The same paper reports +23 to 28% at a 2% gap and only +11% at 3%. The gap is a main design driver, not a detail.

## A. Hover

| Row | Verdict | Page | Finding and correction | Carries over to us? |
|---|---|---|---|---|
| A1 Platt | PARTLY | printed 11, viewed (eq. 3) | 1.26 x (exit area / disc area)^(1/3) is correct. The +37% is calculated from it and is not printed. Both are ideal theory, not test results. | Theory yes; its "far below ideal" open propeller was stalled, so its measured comparison does not carry over |
| A2 Taylor | PARTLY: first half SUPPORTED, "longer lips help" WRONG | PDF 3, 7, 8 text; printed 15 and 20 viewed | Loss below 6% D: correct. Above 6% the curve is flat. Moving the propeller 0.25D inside gave a negligible gain, and shortening the shroud cost little. The row's "large Reynolds number" is misleading: the propeller was only about 16 in (from 1/16 in = 0.0039D). | Fairly well: static, 406 mm, three blades; but it simulates a fan buried in a wing |
| A3 Pereira | SUPPORTED | PDF 277, 279, 275 text | Best: gap 0.1% D, lip 13% D, exit 10 deg, **diffuser length 50 to 72% D**. The length is missing from the row. 13% was the edge of the tested range. The "larger open rotor" result is a trade study using assumed efficiencies, not a matched test. | Partly: 160 mm. A 0.1% gap is 0.25 mm on ours, not realistic by hand |
| A4 Akturk/Camci | PARTLY (label wrong) | Part II PDF 6 text; 2010 paper PDF 3, 4 text | The 1.71 / 3.04 / 5.17% result is correct for S1-002 (559 mm). S1-016 is a **120 mm** fan with 3.6% and 5.8% gaps, and it still gained up to 24% in disk loading. So 5% is not a general break-even. | Trend only |
| A5 Dayhoum | SUPPORTED | article text, tip-clearance passage | +11% at about 3% of radius; add +23 to 28% at 2% (previous tests). | Best size match for hover (about 229 mm rotor), static only |

**Rule A: reasonable, but the wording is too strong.** +26% is ideal theory for a straight exit; the rows do not prove it as a cap. Taylor's Figure 10 shows about +42% at equal power with a straight exit, and A1 gives +37% with a wider exit. Keep the cap as a cautious choice and say so. The 0 / 10 / 20% cases are sound.
Do not add B3's 30% to this scale: +30% power loading at equal thrust equals about +19% thrust at equal power.

## B. Cruise and wind

| Row | Verdict | Page | Finding and correction | Carries over? |
|---|---|---|---|---|
| B1 Mort | SUPPORTED | PDF 34 (Fig. 9), viewed | Drag coefficient about 0.08 to 0.12 near zero angle, **propeller removed**. Add that condition to the row. | Weak: 7 ft, thick VTOL duct |
| B2 Fletcher | SUPPORTED | printed 20 (Fig. 12), viewed | About 0.012 at D/c 1, 0.027 at 1.5, 0.035 at 3. For our D/c 1.81 use about **0.029**, not the 0.01 minimum. | Shape yes; Reynolds number 0.7 to 2.1 million against about 0.23 million for ours, so ours will be higher |
| B3 Hrishikeshavan | SUPPORTED | PDF 1, 2, 117 text | "Up to 3 times greater pitching moment and 80% greater drag". Gust tolerance about 3 m/s ringed, above 5 m/s open. | Direction yes, numbers no: 280 g vehicle, edgewise gusts only. **The 80% is not cruise drag** |
| B4 Martin/Tung | SUPPORTED | PDF 3 text | Moment grows with crosswind and is called a severe problem. A small lip reduced it but cost hover performance. | Size yes (254 mm); moment must be moved to our CG |
| B5 SoloTrek | SUPPORTED as a calculation | CSV runs 66-69 recalculated | Medians 0.32 / 0.37 / 0.37 / 0.36 after turning forces into fan axes; single points 0.15 to 0.60. Raw wind-axis medians are 0.09 to 0.36, so the axis change must be stated. | Weak: 965 mm, chord only 0.26 D, ours 0.55 D |

**Rule B drag: arithmetic holds, range too narrow.** Area 0.254 x 0.140 = 0.03556 m2, 25 m/s:

| Drag coefficient | Source | N at 1.11 kg/m3 | N at 1.225 |
|---|---|---|---|
| 0.01 | lowest in row B2 | 0.12 | 0.14 |
| 0.029 | B2 at our shape | 0.36 | 0.39 |
| 0.05 | Goodson, propeller off (plot) | 0.62 | 0.68 |
| 0.10 | B1 | 1.23 | 1.36 |
| 0.14 | Goodson, propeller windmilling (plot) | 1.73 | 1.91 |
| 0.28 | Parlett, propeller off, motor included (plot) | 3.45 | 3.81 |

Use 0.4 to 1.4 N, main case about 0.6 N, and a bad-build case of 3.5 N. That is 5 to 17% of the 8 N drag, and 43% in the bad case. None of these rings had a 13% lip folded outward. That frontal area is not included.

**Rule B side force:** see correction 2. Working, for wind square to the axis:

| Source | Wind | Ratio to full momentum |
|---|---|---|
| Parlett Fig. 6 (viewed), 457 mm, chord 0.68 D | 4.3 to 10.7 m/s | 1.28 to 1.34 with static thrust; 1.10 to 1.26 with thrust at that wind speed |
| Goodson Fig. 7(c) (viewed), 381 mm, chord 0.69 D | about 4.6 / 8.3 / 15 m/s | 0.78 / 0.71 / 0.86 |
| SoloTrek, 965 mm, chord 0.26 D | mixed | about 0.35 |

For us, full momentum is about 7.9 N at 40 N thrust and 5 m/s; the high case is about 10 N.
"No matched test at 120 to 300 mm and 20 to 35 m/s" should read "none **found**". Martin/Tung ran 254 mm up to 120 ft/s (37 m/s) with ducted and isolated-rotor cases, so its axial data must be read before the gap is claimed.

## C. Ring instead of fins

| Row | Verdict | Page | Finding and correction | Carries over? |
|---|---|---|---|---|
| C1 Fletcher | SUPPORTED | printed 16 and 19, viewed | Slopes 2.81 / 3.95 / 5.87 per rad; balance point 0.20 / 0.25 / 0.35 chord. All match. | Yes for an empty ring in clean air. Ours sits in the wing wake |
| C2 Goodson, Parlett | PARTLY | Goodson printed 22, Parlett printed 7, viewed | 3.4 to 5.7 is **Goodson only**, at V/nD 0.595 and 0 to 10 deg. Parlett gives about 3.6 to 3.8 with the propeller off. Goodson's size is 15 in (381 mm), Parlett's 18 in; the "4-ft" note in record S4-005 is wrong. | Good size; the powered gain depends on thrust loading, so do not copy 5.7 |
| C3 Lovell | SUPPORTED | PDF 3, 10, 13 text | About half of unstabilised transitions diverged at 50 to 60 deg. Roll damper cured it; yaw damping, directional stability or dihedral alone did not. | Warning only: delta wing **with a vertical tail**, 4 ft duct, two opposite-turning propellers |
| C4 V-BAT | SUPPORTED | patent text; magazine record only | Patent says the duct "may replace tail surfaces" and that feedback control allows more CG freedom. Magazine page not opened by me. | Layout yes. MTOW 37 kg; not evidence that ours is stable |

**Rule C numbers: correct.** D/c 1.81 gives 4.36 per rad and D/c 0.923 gives 2.61 (interpolated). 4.36 x 0.03556 = 0.155; 2.61 x 0.0156 = 0.0407; ratio **3.8**. LEAD_notes uses about 4.5; correct it.
Limits: this is force slope, not stability. The tail arm, CG and wing wake are not included. Goodson's empty ring measured 3.4 where this interpolation predicts about 4.1, so allow 20% less. Test a slope of 3.5 as well.
**Rule C wording:** "Finless needs active roll damping at least; yaw damping is our own addition."

## D. Vanes

| Row | Verdict | Page | Finding and correction | Carries over? |
|---|---|---|---|---|
| D1 Graf | PARTLY | printed 50 (Fig. 4-31), viewed | About 14 deg is right for the lower fan speed. At the higher fan speed it is only **about 8.5 deg**. Both are calculated from static vane data, not measured trim. Stall near 20 deg is correct. | Size yes (292 mm). Trim angle no: our CG is far ahead, so recalculate it |
| D2 Hayta | SUPPORTED | article Table 2, text | 804.0 to 554.8 g = 31.0%; side force 158.8 g at 20 deg and 154.9 g at 25 deg. At 15 deg: 20.1% loss, 139.8 g. | Trend yes; 70 mm, static, 80% throttle |
| D3 Mort 1964 | PARTLY | PDF 10 text | The loss is in **figure of merit**, against 20 deg of **effective flow turning**, not vane angle. These were hinged, cambered vanes. | Weak: 4 ft fan. Not a rule for flat vanes |
| D4 patent | WRONG citation | patent texts | S3-007 is EP2147858B1 (actuators attached to vanes). EP2210812A2 and "servo on or inside the vane" belong to **S3-004**. The claim itself is SUPPORTED there. | Idea only |

**Rule D: change it.** Suggested: "Keep trim plus control within about 15 deg in normal hover. Treat 20 deg as the stall limit and simulate the thrust loss." The servo sentence should read "No source **we found** proves...".

## E. Fan and motor

| Row | Verdict | Page | Finding and correction | Carries over? |
|---|---|---|---|---|
| E1 UIUC | PARTLY | 10x5, 10x6, 10x7 data files | Trend is correct. Files run at about 5,000 to 6,700 rpm and thrust reaches zero at V/nD about 0.69 (10x5) and 0.86 (10x7). | Trend and pitch choice only; our three-blade runs much faster |
| E2 AOS | PARTLY | manual PDF 5 and 7, text | 4,447 g at 1,321.6 W and 5,522 g at 1,968 W are correct (43.6 and 54.2 N, 32 V). Manual gives 170 g motor only; the 17 g propeller comes from another note. 54.2 N is the 90% throttle row; 84 C is the 100% row. | Best size match, open and static. No rpm and no independent test |
| E3 Schubeler | SUPPORTED | product page text | 57 to 78 N, 3.5 to 5.3 kW, 1,070 g with motor. | Maker data, static |
| E4 JP Hobby | COULD NOT OPEN | site returned 403 to me | The S5-035 record matches the row, but I could not check the page. | Seller claim |
| E5 Tian | SUPPORTED | PDF 2, 34, 44, 45, 47 text | +7% average at the same power setting; removed for drag and weight (85 g). The drag (2.22 N) was **simulated**, with an implausibly high coefficient of 3.63. The foam ring was rough and had gaps. | Good warning about build quality; do not use its drag |

**Rule E: arithmetic correct for ideal open rotors at 1.225 kg/m3:** 729 W (250 mm) against 1,520 W (120 mm). At the 1.11 used for drag it is 766 and 1,597 W. Use one density everywhere.
"A larger fan matters more than the ring gain" is supported: 120 to 250 mm halves ideal power, while an ideal straight ring saves 29%. It also counts against our ring: an open propeller of 320 mm, about the width of a 254 mm ring with a 33 mm lip each side, gives about +17% thrust at equal power.

## F. Legs

| Row | Verdict | Page | Finding and correction | Carries over? |
|---|---|---|---|---|
| F1 XFY-1 | SUPPORTED | both reports PDF 2 text | Landings in headwind to 30 kn and crosswind to 20 kn (full scale). Large random trim changes in long vertical descent in still air. | Descent warning is useful; loads are not |
| F2 Roark | SUPPORTED | PDF 319 text, 320 viewed | Table 9.2, book p. 313 onward. The file is the **Seventh** edition; the record says 8th. | Yes for a thin uniform ring loaded in its plane. Leg loads along the fan axis are out of plane and need another case |

**Rule F: SUPPORTED** as "no source found".

## Five weakest rows
1. **D4**: wrong patent cited, and no test data.
2. **A2**: "longer lips help" is contradicted by its own Figure 5, and it feeds the lip choice.
3. **E4**: seller claim on a page I could not open.
4. **B5**: sound arithmetic, but a very short 965 mm ring; two closer sources give two to four times more.
5. **D1**: the trim angle is calculated, changes from 14 to 8.5 deg with fan speed, and depends on a CG unlike ours.

## Stronger records to use
- **S4-006 Parlett and S4-005 Goodson for Rule B.** Already in C2, but better than B5 for side force and better than B1 for drag: 457 and 381 mm, chord near 0.68 D.
- **S1-003 Martin/Tung, axial-flight part.** Closest in size; move it up and read its axial figures.
- **S3-004** instead of S3-007 in D4.
- **S5-033 UM3220 as a cross-check on E2**: named test stand, 41.7 N at 1,851 W on a 10.1 in propeller. That is 40% more power than E2 for slightly less thrust, so E2 may be optimistic. Record only; page not opened by me.
- S1-004 (152 mm, matched open and ducted, hover and 5.2 m/s): better efficiency in hover, worse in axial flow. Supports the cruise-cost argument. Record only.
- Not stronger: S1-018 (abstract only), S6-017 (much larger vehicles), S7-014 (4 ft fan), S1-021/S7-002 (old, different efficiency definitions).

## Limits of this audit
- "Text" rows were checked by searching the text layer, not by viewing every page. OCR errors remain possible in B4, C3, D3 and F1.
- Plot values, including the new side-force ratios, are my own readings and need a second reader.
- Not opened: JP Hobby page, V-BAT magazine pages, UM3220 page, S1-004, S1-018, S6-017, S7-014 and S1-021 full texts.
- Platt was checked at its theory page only; the "2x" comparison was not re-read.
- No aircraft simulation was run, and no existing file was changed.
