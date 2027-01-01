# Materials and mass study (research only, 2027-01-01)

Numbers are low / **nominal** / high in grams. Nothing was weighed or printed. Labels: **published** = read on the page cited; **calculated** = arithmetic from the stated inputs; **estimate** = my judgement. All wall thicknesses, rib factors, layups, resin ratios and cost figures are estimates unless a source is given. Low and high are design-choice bounds, not statistical limits.

## Summary
| Method | Wing | Body shell | Ring | Vanes (4) | Legs (3) | Total nom. | Total low-high |
|---|---|---|---|---|---|---|---|
| A1 LW-PLA printed | 277 / **388** / 567 | 132 / **177** / 283 | 63 / **98** / 147 | 24 / **32** / 48 | 270 / **360** / 480 | 1055 | 766-1525 |
| A2 PETG printed | 492 / **575** / 784 | 210 / **273** / 428 | 101 / **139** / 208 | 40 / **50** / 75 | 270 / **360** / 480 | 1397 | 1113-1975 |
| A3 PLA printed | 483 / **565** / 771 | 206 / **269** / 421 | 100 / **136** / 204 | 40 / **50** / 75 | 240 / **300** / 420 | 1320 | 1069-1891 |
| B moulded glass/epoxy | 380 / **485** / 650 | 147 / **230** / 390 | 60 / **81** / 140 | 20 / **28** / 42 | 200 / **280** / 360 | 1104 | 807-1582 |
| C foam core + glass | 335 / **477** / 650 | 150 / **222** / 340 | 65 / **86** / 130 | 18 / **24** / 36 | 200 / **280** / 360 | 1089 | 768-1516 |
| D carbon tube based | 270 / **335** / 450 | 150 / **198** / 290 | 75 / **99** / 150 | 22 / **30** / 44 | 126 / **161** / 204 | 823 | 643-1138 |
| Simulation now [calculated from code] | 321 (shared x0.88) | 399 | 123 | 104 | 161 (3 x cable leg) | 1108 | - |

## Read this first
- **The wing values in the code do not match the 230 mm wing.** `designs.py` has a shared wing of 365 g (x0.88 = 321 g) for root chord 230 mm, but C4 overrides it with a **150 mm** wing of 230.3 g, and `options_study.py` uses that C4 wing (`D.C4_["wing"]`). For a 230 mm, 0.285 m2 wing, 230 g looks too light with every method here. Check which planform you intend.
- Model shell: 2.2 x pi x 0.082 x 0.80 x 0.88 = 399 g [calculated]. At the full 880 mm without the 0.88: 499 g. Most methods below come in under it.
- Model ring: 175 x (0.25 + 0.75 x 85/140) = 123 g (range 71-176) [calculated]. The 4 arms (50 g) and joints (15 g) are extra in the code and not in this table.
- Model vanes: 8 x 0.00656 m2 x 1.6 kg/m2 + 20 g = 104 g, which assumes **8** panels. You said 4, so the table is for 4. If there are really 8, double the panel mass.
- The code flies 4 legs in the options study; you said 3. One-leg landing load does not drop with 3 legs, so per-leg mass is unchanged. The tip-over footprint does shrink: recheck it.
- **Suggested mix** [estimate]: wing = C or D (foam core, carbon spar, one light glass layer); body = LW-PLA-HT or PETG printed with carbon rods, or C; ring = printed 4 segments plus carbon hoops, painted white; vanes = foam/glass or PETG; legs = carbon tube plus cable. Rough total of those nominals: about 959 g.

## Geometry and shared calculations [calculated]
- Wing: S = 1.6 x 0.230 x 1.55/2 = 0.2852 m2; wetted 2.04 x S = 0.582 m2; section volume with t/c 12% (estimate) = 4.30 L.
- Body area pi x 0.082 x 0.88 = 0.2267 m2 (nose taper ignored). Ring skins, 258 mm bore, 9 mm thick (estimate), 85 mm long: 0.1426 m2. Vane: 0.00656 m2, 92 x 71 mm (from `options_study.py`).
- Laminate wet weight = dry fabric x (1 + resin:glass). 1:1 by weight is the published rule of thumb for woven cloth (TotalBoat, support page); calculator pages give 1:1 to 1.4:1. Filling the weave needs extra, entered as filler.
- Spar set: 16/14 carbon tube 73 g/m x 1.1 m (published weight) + 10/8 outer 44 g/m x 0.4 m + joiner 15 + rear rod 16 = 129 g.
- Spar check [estimate inputs]: 4.1 kg at 4 g, root moment about 27 N m, 16/14 tube stress about 165 MPa, half-span deflection roughly 4 cm. Strength of the actual tube and joiner is unverified: load-test the built wing.
- LW-PLA density 0.40-1.24 g/cm3 (colorFabb TDS, published); 500-650 used here for foamed walls (estimate).
- Published cross-check: Eclipson EBW-160 UAV, 1.6 m printed flying wing, **structure 275 g** (the larger variant 500 g), take-off 760 g (1180 g). It is a far lighter aircraft than yours (about 4 kg), so do not copy its structure mass.

## Per method and part

### A1 LW-PLA printed
- **wing** 277/388/567 g [calculated; inputs estimate]. Wet 0.582 m2 x wall(0.45/0.55/0.70 mm) x density(500/550/650) x rib factor(1.2/1.3/1.35) + hardware(20/30/40 g) + spar set(100/129/170 g). Difficulty 4/5, ~$45 [guess]. 8 x 200 mm segments on a carbon spar. Skin has little torsional stiffness; creeps and softens above ~55 C. Iraq: LW-PLA not seen in the two Iraqi shop listings opened: import (guess).
- **body_shell** 132/177/283 g [calculated; inputs estimate]. 0.227 m2 x wall(0.5/0.6/0.9 mm) x density(500/600/650) + formers, hatch, joiners, wing saddle(75/95/150 g). Difficulty 2/5, ~$15 [guess]. 4-5 printed tubes with glued spigots; formers every ~150 mm. Iraq: LW-PLA not seen in the two Iraqi shop listings opened: import (guess).
- **ring** 63/98/147 g [calculated; inputs estimate]. skins 0.143 m2 x wall(0.6/0.8/1.1 mm) x density(500/600/650) + ribs/joints(20/30/45 g). Difficulty 3/5, ~$8 [guess]. 4 x 90 deg segments. Marginal stiffness and heat for 1.7 mm tip clearance; add 2 carbon hoops. Iraq: LW-PLA not seen in the two Iraqi shop listings opened: import (guess).
- **vanes_4** 24/32/48 g [calculated; inputs estimate]. 4 x 0.00656 m2 x ~0.65 kg/m2 (2 skins 0.5 mm LW + ribs) = 17 g + shafts/horns ~15 g. Difficulty 2/5, ~$3 [guess]. 4 vanes about 92 x 71 mm on 3 mm carbon shafts. Iraq: LW-PLA not seen in the two Iraqi shop listings opened: import (guess).
- **legs_3** 270/360/480 g [calculated; inputs estimate]. 3 legs x 3 struts x 0.38 m printed tube OD14-18, wall 1.5 mm, 1.24-1.27 g/cm3 + 20 g fittings = 90/120/160 g per leg. Difficulty 3/5, ~$12 [guess]. NOT recommended in LW-PLA (printed tensile 9 MPa when foamed, HT datasheet). Mass shown assumes thick dense PLA+ struts instead. Iraq: PETG/PLA available; use them, not LW-PLA.

### A2 PETG printed
- **wing** 492/575/784 g [calculated; inputs estimate]. 0.582 m2 x wall(0.42/0.45/0.55 mm) x 1270 x rib factor(1.15/1.25/1.4) + hardware(25/30/45) + spar(110/129/170). Difficulty 4/5, ~$40 [guess]. Single 0.45 mm wall; heaviest wing option. HDT 68 C (Prusament TDS); flexural modulus only 1.6-1.7 GPa. Iraq: PETG in Iraq shops: about 15,750-25,250 IQD/kg (published listings).
- **body_shell** 210/273/428 g [calculated; inputs estimate]. 0.227 m2 x wall(0.45/0.6/1.0 mm) x 1270 + fittings(80/100/140). Difficulty 2/5, ~$10 [guess]. HDT 68 C (Prusament TDS); flexural modulus only 1.6-1.7 GPa Iraq: PETG in Iraq shops: about 15,750-25,250 IQD/kg (published listings).
- **ring** 101/139/208 g [calculated; inputs estimate]. 0.143 m2 x wall(0.45/0.6/0.9 mm) x 1270 + ribs/joints(20/30/45). Difficulty 3/5, ~$5 [guess]. 4 segments. HDT 68 C (Prusament TDS); flexural modulus only 1.6-1.7 GPa. Iraq: PETG in Iraq shops: about 15,750-25,250 IQD/kg (published listings).
- **vanes_4** 40/50/75 g [calculated; inputs estimate]. 4 x 0.00656 m2 x 1.1/1.45/2.4 kg/m2 + 12 g shafts/horns. Difficulty 1/5, ~$2 [guess]. Flat or hollow printed vanes. Iraq: PETG in Iraq shops: about 15,750-25,250 IQD/kg (published listings).
- **legs_3** 270/360/480 g [calculated; inputs estimate]. 3 legs x 3 struts x 0.38 m; PETG OD18/15: 78 mm2 x 1.27 = 38 g per strut; PLA OD14/11: 59 mm2 x 1.24 = 28 g per strut; + 20 g per leg. Euler load PETG 263 N, PLA 216 N. Difficulty 3/5, ~$8 [guess]. Layer adhesion is the weak point in hard landings; PETG needs OD 18 to avoid buckling, PLA OD 14. Iraq: PETG in Iraq shops: about 15,750-25,250 IQD/kg (published listings).

### A3 PLA printed
- **wing** 483/565/771 g [calculated; inputs estimate]. 0.582 m2 x wall(0.42/0.45/0.55 mm) x 1240 x rib factor(1.15/1.25/1.4) + hardware(25/30/45) + spar(110/129/170). Difficulty 4/5, ~$40 [guess]. Single 0.45 mm wall; heaviest wing option. softens about 55-60 C; NOT safe for a Baghdad summer in sun. Iraq: PLA/PLA+ in Iraq shops: about 15,750-25,250 IQD/kg (published listings).
- **body_shell** 206/269/421 g [calculated; inputs estimate]. 0.227 m2 x wall(0.45/0.6/1.0 mm) x 1240 + fittings(80/100/140). Difficulty 2/5, ~$10 [guess]. softens about 55-60 C; NOT safe for a Baghdad summer in sun Iraq: PLA/PLA+ in Iraq shops: about 15,750-25,250 IQD/kg (published listings).
- **ring** 100/136/204 g [calculated; inputs estimate]. 0.143 m2 x wall(0.45/0.6/0.9 mm) x 1240 + ribs/joints(20/30/45). Difficulty 3/5, ~$5 [guess]. 4 segments. softens about 55-60 C; NOT safe for a Baghdad summer in sun. Iraq: PLA/PLA+ in Iraq shops: about 15,750-25,250 IQD/kg (published listings).
- **vanes_4** 40/50/75 g [calculated; inputs estimate]. 4 x 0.00656 m2 x 1.1/1.45/2.4 kg/m2 + 12 g shafts/horns. Difficulty 1/5, ~$2 [guess]. Flat or hollow printed vanes. Iraq: PLA/PLA+ in Iraq shops: about 15,750-25,250 IQD/kg (published listings).
- **legs_3** 240/300/420 g [calculated; inputs estimate]. 3 legs x 3 struts x 0.38 m; PETG OD18/15: 78 mm2 x 1.27 = 38 g per strut; PLA OD14/11: 59 mm2 x 1.24 = 28 g per strut; + 20 g per leg. Euler load PETG 263 N, PLA 216 N. Difficulty 3/5, ~$8 [guess]. Layer adhesion is the weak point in hard landings; PETG needs OD 18 to avoid buckling, PLA OD 14. Iraq: PLA/PLA+ in Iraq shops: about 15,750-25,250 IQD/kg (published listings).

### B moulded glass/epoxy
- **wing** 380/485/650 g [calculated; inputs estimate]. 0.582 m2 x (210 g/m2 glass x (1+1.0) + 2 mm foam 64 + bonding 60) = 317 + spar 129 + ribs/mounts 40; low/high are estimates. Difficulty 5/5, ~$110 [guess]. Female moulds from a printed plug; sandwich skin. Best surface, most work and most waste (moulds are extra material, not flight mass). Iraq: Fibreglass and epoxy sold in Baghdad for car/body work (shops found); fine model cloth 49-105 g/m2 is a guess: import.
- **body_shell** 147/230/390 g [calculated; inputs estimate]. 0.227 m2 x (fabric 210/326/489 g/m2 x (1+resin 1.0/1.0/1.4) + filler 50/100/150) + formers/hatch 40/60/90. Difficulty 3/5, ~$45 [guess]. Easiest composite part: glass over a male foam or printed plug, or two half moulds. Iraq: Fibreglass and epoxy sold in Baghdad for car/body work (shops found); fine model cloth 49-105 g/m2 is a guess: import.
- **ring** 60/81/140 g [calculated; inputs estimate]. 0.143 m2 x (160 g/m2 glass x 2 + filler 70) + core/flanges/bond 25 g. Difficulty 4/5, ~$25 [guess]. Laid up on a printed/turned former; round and heat tolerant if post-cured. Check epoxy Tg. Iraq: Fibreglass and epoxy sold in Baghdad for car/body work (shops found); fine model cloth 49-105 g/m2 is a guess: import.
- **vanes_4** 20/28/42 g [calculated; inputs estimate]. 4 x 0.00656 m2 x ~0.6 kg/m2 + 12 g shafts/horns. Difficulty 2/5, ~$6 [guess]. Flat sandwich plate cut to shape. Iraq: Fibreglass and epoxy sold in Baghdad for car/body work (shops found); fine model cloth 49-105 g/m2 is a guess: import.
- **legs_3** 200/280/360 g [calculated; inputs estimate]. 3 legs x (3 struts x 0.38 m x glass tube 12/10, 35 mm2 x 1.8 g/cm3 = 24 g + 20 g) = 92 g per leg. Difficulty 3/5, ~$25 [guess]. Hand-rolled glass tubes with printed joints; no cables. Wall thickness control is the problem. Iraq: Fibreglass and epoxy sold in Baghdad for car/body work (shops found); fine model cloth 49-105 g/m2 is a guess: import.

### C foam core + glass
- **wing** 335/477/650 g [calculated; inputs estimate]. core vol 4.30 L x (20/32/34 kg/m3) + 0.582 m2 x glass(98/130/210 g/m2) x (1+1.0/1.0/1.2) + filler(0/50/60 g/m2) + TE/hinges(35/30/50) + spar(100/129/150). Difficulty 3/5, ~$70 [guess]. Hot-wire cut cores, carbon spar glued in, one glass layer, bagged or peel-ply. Lightest robust wing that needs no printer. Iraq: XPS/EPS insulation sheet widely sold (guess); epoxy/glass available (shops found). Use EPOXY only: polyester resin dissolves polystyrene.
- **body_shell** 150/222/340 g [calculated; inputs estimate]. foam 5 mm wall 32 kg/m3 = 34 g + 0.227 m2 x (420+100 g/m2) + glue/formers/hatch 70 g. Difficulty 3/5, ~$35 [guess]. Rolled/hot-wired 5 mm foam tube, glass outside and light glass inside. Iraq: XPS/EPS insulation sheet widely sold (guess); epoxy/glass available (shops found). Use EPOXY only: polyester resin dissolves polystyrene.
- **ring** 65/86/130 g [calculated; inputs estimate]. XPS annulus 9 mm x 85 mm x 32 kg/m3 = 21 g + 0.143 m2 x 320 g/m2 + hoop/glue 20 g. Difficulty 4/5, ~$20 [guess]. Hot-wired foam ring with glass both sides; hard to keep bore round to 0.5 mm without a former. Iraq: XPS/EPS insulation sheet widely sold (guess); epoxy/glass available (shops found). Use EPOXY only: polyester resin dissolves polystyrene.
- **vanes_4** 18/24/36 g [calculated; inputs estimate]. 4 x 0.00656 m2 x (5 mm x 32 kg/m3 = 160 + 200 g/m2 laminate) = 9 g + 12-15 g shafts/horns. Difficulty 2/5, ~$5 [guess]. 5 mm foam, thin glass both sides. Iraq: XPS/EPS insulation sheet widely sold (guess); epoxy/glass available (shops found). Use EPOXY only: polyester resin dissolves polystyrene.
- **legs_3** 200/280/360 g [calculated; inputs estimate]. same as B legs. Difficulty 3/5, ~$25 [guess]. Foam is not a leg material: same glass tubes as method B (or carbon, method D). Iraq: XPS/EPS insulation sheet widely sold (guess); epoxy/glass available (shops found). Use EPOXY only: polyester resin dissolves polystyrene.

### D carbon tube based
- **wing** 270/335/450 g [calculated; inputs estimate]. spar set 129 g (16/14 at 73 g/m published) + core 137 g + covering 0.582 m2 x 50 g/m2 + 40 g hardware. Difficulty 3/5, ~$75 [guess]. Carbon spar + foam core (or printed ribs) + film/laminating covering. Lowest mass, less dent resistance. Do not iron hot film onto XPS. Iraq: Carbon tubes: no Baghdad stock found (SinaaStore search empty); AliExpress/Ubuy import. EU list price 16x14x1000 mm EUR 14.06 ex VAT.
- **body_shell** 150/198/290 g [calculated; inputs estimate]. LW shell (0.227 m2 x 0.5 mm x 600 + 95 g) + 3 mm rods ~4 x 0.8 m x 11 g/m = 35 g. Difficulty 2/5, ~$45 [guess]. 3-4 carbon rods as longerons in a thin printed (LW-PLA-HT/PETG) shell. Iraq: Carbon tubes: no Baghdad stock found (SinaaStore search empty); AliExpress/Ubuy import. EU list price 16x14x1000 mm EUR 14.06 ex VAT.
- **ring** 75/99/150 g [calculated; inputs estimate]. 0.143 m2 x 0.6 mm x 600 + 30 g joints + 2 x 0.87 m x 10 g/m hoops. Difficulty 3/5, ~$20 [guess]. Printed thin ring segments + 2 carbon rod hoops (front and rear) to hold roundness. Iraq: Carbon tubes: no Baghdad stock found (SinaaStore search empty); AliExpress/Ubuy import. EU list price 16x14x1000 mm EUR 14.06 ex VAT.
- **vanes_4** 22/30/44 g [calculated; inputs estimate]. as foam/LW vanes with carbon shafts. Difficulty 2/5, ~$6 [guess]. Carbon shafts, printed or foam blades. Iraq: Carbon tubes: no Baghdad stock found (SinaaStore search empty); AliExpress/Ubuy import. EU list price 16x14x1000 mm EUR 14.06 ex VAT.
- **legs_3** 126/161/204 g [calculated; inputs estimate]. per leg: 10/8 tube 0.40 m x 1.6 = 18 g + 2 cables 0.47 m x 10 g/m = 9 g + 26 g fittings = 54 g. Difficulty 2/5, ~$40 [guess]. 1 carbon tube 10/8 in compression + 2 steel cables in tension, as in the flight model's cable_leg(). Best strength per gram. Iraq: Carbon tubes: no Baghdad stock found (SinaaStore search empty); AliExpress/Ubuy import. EU list price 16x14x1000 mm EUR 14.06 ex VAT.

## Stiffness, heat and build risks
**Heat.** Baghdad mean summer maximum about 44 C, July record 51.8 C (Wikipedia, published). Parts in sun run well above air temperature; one low-quality web page says 60-80 C for dark parts (not verified). 
| Material | Limit | Source |
|---|---|---|
| PLA | glass transition ~50 C (3DLabPrint), "temperature resistance 55 C" (Prusament) | published |
| LW-PLA | Tg 55-60 C | colorFabb TDS, published |
| LW-PLA-HT | HDT-B 135 C is for moulded, unfoamed material; printed 72 C at 210 C/100% flow; foamed value N/A | colorFabb HT TDS, published |
| PETG | HDT 68 C at 0.45 and 1.8 MPa; E 1.5-1.7 GPa | Prusament TDS, published |
| XPS/EPS | polystyrene Tg 100 C; foam distorts lower, ~70-80 C | Wikipedia published; foam limit estimate |
| Room-cure epoxy | often only 50-70 C without post-cure | estimate: read your resin's datasheet |

So: no plain PLA or LW-PLA for the ring, motor area or anything left in a car. White paint or filament, store indoors, measure one black and one white sample in the sun before choosing. 3DLabPrint does not recommend PETG or HT-PLA for their thin-wall planes.

**Ring and 1.7 mm tip clearance.**
- Outer diameter about 276 mm does not fit a 220 or 256 mm bed in one piece. 4 x 90 degree segments fit (chord 195 mm); 3 segments (239 mm) do not fit a 220 mm bed straight.
- Rough estimate: closed PETG section (2 x 0.6 mm skins, 9 mm apart) I about 2000 mm4; a diametral pinch of about 10 N moves an unsupported ring 1 mm (delta = 0.149 P R^3/EI). The 4 arms help, but vibration, thrust on the arms, joint slop, out-of-round printing and warm creep all use up the 1.7 mm. A single-wall ring with no thickness would be hopeless.
- Build it: dowelled and glued joints placed at the arms, carbon hoop front and rear, check the bore with a gauge at 8 points, spin-up test behind a shield before flight, and re-check after a hot day. Consider 3 mm clearance if the thrust loss is acceptable.

**Wing.** Printed 1.6 m wings need 8 segments and glue joints; the 230 mm root chord fits a 220 mm bed only diagonally. Wing loading is about 14 kg/m2, high for single-wall LW-PLA; torsion and flutter are the risk, not just spar bending. Static-load and twist-test it.
**Legs.** 0.40 m struts must be printed in pieces; layer splits in a hard landing are likely. Carbon plus cable is lighter.
**Moulded glass (B).** Plugs, fairing and mould release cost weeks; first parts are usually heavy. Resin dust and vapour: gloves, mask, ventilation.
**Carbon.** Cut wet, wear a mask; it is conductive and blocks radio, so keep antennas clear of it.

## Cost and availability in Iraq
- Filament [published listings]: filamentiq.co PLA 21,750, PLA+ 25,250, PETG 19,250, ASA 32,000 IQD/kg, delivery 5,000 IQD to Baghdad; best3dshop.com PLA+ 15,750-19,000, PETG 17,000 IQD. About $11-23/kg at an assumed 1400 IQD/USD. **ASA** is a good heat-resistant choice for the ring if your printer has an enclosure (estimate).
- LW-PLA: not seen in those listings; import, ~$35-50/kg [guess].
- 3D printer: sold locally (Bambu, Creality, Anycubic, Elegoo listed); print services exist [published listing].
- Glass/epoxy: Baghdad fibreglass shops exist (search listings only); car-repair mat is too heavy, ask for 50-160 g/m2 woven cloth and laminating epoxy. Epoxy ~$12-25/kg, cloth ~$3-8/m2 [guess].
- Carbon tube: import [SinaaStore search returned nothing]; EDC Carbon 16x14x1000 mm pultruded EUR 14.06 ex VAT, ~73 g [published]; landed Baghdad $20-35 each [guess]. Customs or drone-part import limits: not checked.
- Buy list for the suggested mix: roughly $120-220 in materials [guess], excluding tools and printer.

## Sources opened
- https://ninjatek.com/wp-content/uploads/colorFabb_LW-PLA_TDS.pdf
- https://colorfabb.com/media/datasheets/tds/colorfabb/TDS_E%20ColorFabb%20LW-PLA-HT.pdf
- https://prusament.com/wp-content/uploads/2022/10/PETG_Prusament_TDS_2021_10_EN.pdf
- https://prusament.com/materials/pla/ and https://prusament.com/materials/prusament-petg/
- https://3dlabprint.com/faq/materials-for-3d-printing-planes/
- https://www.eclipson-airplanes.com/ebw-160-uav
- https://support.totalboat.com/hc/en-us/articles/38537410978203-Wet-Layup-Estimating-Amounts-of-Resin-and-Reinforcement-Material
- https://theboatmill.com/tools/fiberglass-layup-resin-calculator.html
- https://enhancedcomposites.com.au/product/carbon-fibre-roll-wrap-tube-16mm/ and https://edccarbon.com/en/product/tube-16-14-1000-pultruded/
- https://en.wikipedia.org/wiki/Baghdad , /Polystyrene , /Polylactic_acid
- https://filamentiq.co/ar/filament , https://best3dshop.com/ , https://sinaastore.com/en/search?q=carbon%20tube

The built-in web search failed (payment error), so pages were read through r.jina.ai. Not verified from a source: XPS/EPS price, epoxy Tg, model-grade glass cloth stock in Baghdad, all layup and wall choices.
