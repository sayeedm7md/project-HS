# S5 search log — rotors and motors at 45–60 N

## Scope and method

This is the continued S5 pass. Read all entries in `candidates\S5_short.md`, `QUESTIONS.md` and the relevant handbook rules. Round 2 reviewed 25 source records/pages. Round 3 appended six source records, bringing `found\S5.jsonl` to 31 records. Evidence is separated by kind: manufacturer product/test tables are **claims**; Tyto and papers are labeled as reported test data; design calculations and abstract-only records are not promoted to measured points. Numbers without a qualifying rotor/power case are not treated as target matches.

The source set now includes commercial EDF claims, open propeller motor/propeller tests, small EDF experiments, a coaxial test, a home-built ducted-propeller thesis, measurement-rig sources, and forward-flight/thermal references. The strongest practical shortcoming remains lack of 200 mm-class and target-force ducted/motor-prop tests.

## Search rounds and routes

### Round 1 (inherited and rechecked)

- `electric ducted fan 120 mm 12S thrust 5kg static data Schubeler DS-51 120 mm thrust current watts`
- `T-Motor propeller thrust test table 15 inch thrust current thrust stand 6S motor`
- `site:database.tytorobotics.com/tests ducted fan EDF thrust test 90mm 120mm RCbenchmark`
- `site:schubeler.com/product "Static Thrust Range" 152 mm DS-130 HST 180 mm`
- `electric ducted fan 120 mm static thrust measured watts RPM test`
- `electric ducted fan 150 200 mm 5 kgf thrust current bench data`
- `drone outrunner ducted multi blade propeller thrust stand voltage current`
- `cut down propeller shortened diameter pitch thrust power experiment`
- `rewound brushless outrunner same propeller dynamometer thrust efficiency`
- `homemade carbon wood ducted fan rotor blade thrust bench test`
- `electric ducted fan wind tunnel 20 30 35 m/s advance ratio`
- `ducted propeller installed thrust forward speed electrical power map`

### Round 2

- Opened `candidates\S5_short.md` titles, then checked MDPI EDF/ducted-propeller studies, UIUC propeller measurements, T-Motor AT4120 data and Tyto motor/prop tests.
- Checked exact-title/DOI leads for the 254 mm GEMFAN coaxial test, variable-pitch prop test, modular printed ducted-fan platform, 390 mm EDF experiment, EDF structural arrangement, UIUC Volume 4, the motor heat-dissipation study, a small-prop test stand, and the shrouded/open rotor test-rig paper.
- Checked the USQ ducted-fan thesis PDF and the ICAS paper. The thesis text was readable; the ICAS extract was limited. NASA Ames PDF text extraction failed because of a missing PDF font dependency, so its reported details are not counted as an opened full source or used in the result groups.
- Tyto test data pages disclose that static data omit dynamic flight, airspeed, endurance, temperature and calibration details. Some table values were available in the opened CSV/page extract; where a page did not expose the table in the checker’s text extraction, the locator and this limitation are stated.
- Some publisher/dealer paths returned 403/404. No login, bot-check, paywall or rate-limit bypass was attempted. An inaccessible lead is not counted as opened evidence.

## Findings by option group

### (A) Ready-made electric ducted fans

1. **Schübeler DS-51-DIA HST, DSM4335-950, 93 mm class** — manufacturer claim: 41–59 N, 2.4–4.1 kW, 29,300–34,800 rpm and 590 g total fan+motor mass. It spans the requested force band on the product page, but the source does not pair exact 40/55 N points with current, duration or thermal data. `S5-004`.
2. **Schübeler DS-51-DIA HST, DSM4341-1050, 93 mm class** — claim: 53–76 N, 3.5–6.0 kW, 33,100–39,400 rpm and 640 g total. Same missing exact operating rows and duty details. `S5-004`.
3. **Schübeler DS-82-DIA HST, 120 mm class** — claim: 57–78 N, 3.5–5.3 kW, 21,500–25,500 rpm and 1,070 g total. `S5-001`.
4. **Schübeler DS-98-DIA HST, 128 mm class** — claim: 52–78 N, 3.3–4.9 kW, 21,000–22,500 rpm and 1,080 g total. The product page’s battery-capacity text appears anomalous; no correction is inferred. `S5-002`.
5. **Schübeler DS-130-DIA HST, 152 mm class** — claim: 135–175 N and 8–12 kW, so above the target band; the page does not supply a 45–60 N throttle point. `S5-003`.
6. **Schübeler DS-51-AXI HDS, 90 mm class** — claim maximum 55 N and 4,270 W. The page does not establish that the maxima co-occur or provide continuous conditions. `S5-006`.

The independent 390 mm EDF experiment is useful for test method, rpm trends, measurement and noise; it is outside the 120–300 mm target. `S5-008`. The 50/64 mm EDF study provides measured low-thrust comparisons and shows printed prototypes can consume more power than commercial units at comparable thrust, but it is also far below scale. `S5-011`. No independently measured, ready-made 120–300 mm EDF point at 45–60 N was verified in this pass. Schübeler values remain manufacturer claims, not independent test results.

### (B) Drone motor + propeller / rotor combinations

1. **MN3110 780KV + HQ Prop 1045 (254 mm / 10×4.5), 6S** — Tyto Series 1585 static record; highest captured row is 1.712 kgf (about 16.8 N), 11,615 rpm, 22.15 V, 25.04 A and 554.5 W. Open prop, not ducted; under target. `S5-021`.
2. **XNOVA Cinelifter Line 3215 430KV + GEMFAN 1050 (254 mm / 10×5×3), counter-rotating coaxial pair** — measured at multiple spacings. Highest measured pair total listed is 26.87 N at 90 mm spacing and 8,883 rpm; still below 40 N and not ducted. `S5-010`.
3. **T-Motor MN4014 + 1555 carbon prop (381 mm / 15×5.5), 6S** — Tyto Series 1585 reports a point of 1.129 kgf, 4,169 rpm, 23.34 V, 7.884 A and 184 W. Open prop, larger than target and below 40 N. `S5-007`.
4. **T-Motor AT4120 KV250 + APC 15×8 (381 mm), 12S** — manufacturer bench table’s 100% row gives 5,504 gf, 43.73 V, 36.52 A, 1,596.93 W and 8,963 rpm. This is ~54.0 N after unit conversion, but the prop is 381 mm and the values are vendor claims. `S5-020`.

**Diameter coverage and shortfalls:** for a 200 mm rotor/prop, this pass did not verify two real, source-backed motor/prop pairs with test rows; no pair is proposed. Near 250 mm, two real combinations are documented above (MN3110/HQ 1045 and XNOVA 3215/GEMFAN 1050), but neither reaches 40 N, neither is inside a duct, and the coaxial result is for two rotors together. **Correction to Round 2:** the the zero-target-reaching-250 mm-options conclusion is withdrawn. Round 3 verified several manufacturer-published open-prop 10-inch (254 mm) bench tables that reach or exceed 40 N, including AOS and Xnova 3220 pairs. They are not ducted tests, and the source set still has no verified 200-300 mm ducted drone-motor/propeller pair at 40-60 N. The 254 mm size is the actual 10-inch test scale, not silently rounded.

### (C) Modified, home-made and forward-speed evidence

1. **Home-built 145 mm propeller/duct prototype (USQ thesis)** — same-power static comparison reports average +7% thrust for ducted versus open propeller; a wire-mesh variant averaged +12%. The design target was only about 200 gf, far below 40 N; thesis discusses rough foam and seam gaps as likely performance limits. `S5-023`.
2. **Custom 362 mm printed coaxial rotor/370 mm duct platform** — the 2026 modular UAV study reports a thrust-amplification factor around 2.1 versus a single four-blade free-air propeller. It uses custom coaxial printed props and MN6007 motors, but is larger than the target and is not a validated 45–60 N individual rotor/motor point. `S5-009`.
3. **Variable-pitch modified Fluxer 16×6 propeller** — measured maximum thrust was 31% above original blade settings; hover thrust coefficient improved 2.6–7.5% for tested settings. This is not a cut-down or rewind trial and does not establish a ducted target-thrust setup. `S5-015`.
4. **Custom high-thrust UAV propeller design method** — blade design/optimization paper, not evidence of a cut-down rotor, durability test or measured 45–60 N system. `S5-029`.
5. **Forward-flight duct evidence** — the NASA Ames 38-in EDF report’s PDF did not extract in the local reader because of a missing font dependency, so it is not used as evidence. Accessible page/abstract leads point to forward-flight work, but this pass did not verify an installed 20–35 m/s net-thrust/power map for a 120–300 mm electric rotor.

No opened source in this pass provided a before/after cut-propeller test with geometry, balance, power and durability; a same-fixture rewind comparison with temperature; or home-made carbon/wood/printed blade operating limits/failure data that approach the requested thrust. The `S5-028` test-rig paper is valuable because it separates rotor thrust from total shrouded-system force with a two-axis load cell. `S5-022` reports a low-range home test stand (0–1000 gf), not a high-thrust rig.

## What the source set supports

- Catalog EDFs can claim 45–60 N from compact diameters, but the cited pages do not supply independent validation or complete simultaneous operating points at 40 and 55 N.
- Open-prop data around 254 mm in this pass remain below 27 N, including the 26.87 N coaxial pair maximum. Treat that as the reported setup’s measured ceiling, not a scaling law.
- Ducting can increase thrust at matched power in a small prototype, but that source’s test target is ~200 gf and cannot validate a 45–60 N extrapolation.
- Motor/propeller thermal limits, continuous current, exact 40/55 N operating conditions, and installed forward-flight net force remain unknown for the compact systems.
- A rotor-only force and total ducted-system force are different quantities. The shrouded-rotor test-rig design explicitly addresses this distinction.

## Unanswered IDs and stopping-rule status

- **S5-Q1:** only compact vendor claims or much smaller EDF tests; no independent measured 45–60 N 120–300 mm EDF table verified.
- **S5-Q2:** Round 3 verifies the AOS 254 mm *open* three-blade maker-manual table above 40 N, correcting the prior broad conclusion. EMAX and Xnova table leads are not fully verified from opened primary tables. No same-scale installed duct/motor/prop test at target thrust has been verified; no 200 mm 40 N pair found.
- **S5-Q3:** no qualifying cut-down propeller before/after thrust-power-balance-durability test found.
- **S5-Q4:** no comparable rewound/modified-motor before/after trial found.
- **S5-Q5:** no near-target home-built blade result with operating limit/failure evidence found.
- **S5-Q6:** continuous thrust/current, temperature and duration remain absent or setup-specific.
- **S5-Q7:** no 20–35 m/s installed net-thrust/power data for the target scale verified.
- **S5-Q8:** the coaxial article reports force calibration deviation below 3% and repeatability at one spacing; other Tyto entries do not provide enough calibration/repeatability metadata in the accessible record. Vendor test data are claims.

The handbook stop rule is **not met**: further targeted rounds are required because Q1–Q8 have not each received a documented second collection attempt, and this round added more than one useful source. This is an interim research state, not a claim that no such systems exist. Blocked routes were left alone. The missing PDF extraction dependency and abstract-only/partial records are identified above.

## Round 3: maker tables, 8-inch baseline, EDF, forward-speed and trim searches

### Open-propeller 9-13 inch leads

- **AOS Supernova 3220 700KV (S5-030):** opened the English manufacturer manual (Rotorama-hosted PDF), pp. 5 and 7. Its 32 V 10x5x3 table has complete listed current/thrust/power/g/W rows but no rpm. Closest GF1050x3 rows to 25/40/55 N are 2,760 g at 19.8 A / 633.6 W (27.1 N), 4,447 g at 41.3 A / 1,321.6 W (43.6 N), and 5,522 g at 61.5 A / 1,968 W (54.2 N). The manufacturer reports 170 g motor mass with 3 cm wires; prop/battery mass is absent. It identifies 15-second full-throttle temperatures of 84 deg C (GF) and 85 deg C (HQ). The HQ 60% thrust cell is explicitly anomalous in the manual and is not used for nearest-target rows.
- **Xnova Cinelifter Line 3220 (S5-031):** the official page response was only a short extract; its linked image tables were not opened. 700KV and 490KV row figures and the 155 g mass surfaced through secondary/search extraction. They remain unverified leads and are excluded from the usable-pairs table and any primary-source count. Do not treat them as source-verified operating rows.
- **EMAX ECO II 3220, 700KV (S5-032):** manufacturer-page search extraction exposes maximum-row claims for three 10-11 inch tri-blades. At 31.26-31.32 V, Gemfan 1050: 5,745 g / 76.58 A / 2,398.5 W / 16,779 rpm; HQ1050: 5,978 g / 82.84 A / 2,589.6 W / 16,314 rpm; HQ1145: 6,276 g / 81.52 A / 2,549.9 W / 16,392 rpm. All exceed 55 N. Intermediate rows were not verified from the accessible source view, so they are not treated as 25/40 N operating points. Manufacturer data, not independent tests.
- **Unusual Machines UM3220 700KV (S5-033):** the maker's page reports a Tyto Flight Stand 15 Pro test, 10.1x5.5x3 at 29.6 V. The 80% row is 2,962 g / 36.1 A / 1,056 W / 12,280 rpm (29.0 N); 100% is 4,252 g / 64 A / 1,851 W / 14,641 rpm (41.7 N); 55 N is not reached. Page states test environment (22 deg C, 59% RH, 1019 hPa, 593 m) but not uncertainty, prop mass, or battery capacity.
- **EMAX Pro Series 2810 1150KV (S5-034):** maker's 8-inch 8040 three-blade 6S test (25.2 V) has a maximum of 3,200 g / 59.8 A / 1,506.96 W (31.4 N). The Max row omits rpm and throttle. This is a useful smaller-diameter baseline, not a 9-13 inch result and not a 40 N setup.
- **JP Hobby 120 mm EDF (S5-035):** product listing claims 12-blade, 760KV, 12S points including 44.4 V / 112 A / 4,972 W / 7.5 kgf (~73.5 N). This is above the requested 45-60 N band; no exact in-band row, RPM, or independently verifiable test report was found. Other reseller tables disagree slightly; they are not independent corroboration.

The additional-source target of five independent 9-13 inch motor/prop pairs was **not met**. Round 3 did add maker tables spanning at least six distinct open-prop combinations, but several are the same motor with different props and none is independent ducted-system evidence. Keep maker and independent evidence separate. Do not promote max-only rows to full operating maps.

### Eight-inch prop baseline

The EMAX Pro 2810 1150KV / 8040 three-blade / 25.2 V test above is the highest thrust row verified in the opened search set for an 8-inch three-blade: 3,200 g at 59.8 A and 1,506.96 W (31.4 N), with rpm absent on the Max row. This is only "highest verified in this search," not a universal maximum.

### APC/UIUC forward-speed coverage

- APC's legacy page says its performance files are created by proprietary analysis software using actual propeller geometry; they are not UIUC wind-tunnel measurements. The APC download archive route was blocked to the local reader, so no individual APC file was decoded and no numerical forward-speed rows are claimed.
- UIUC pages describe wind-tunnel coefficients over advance ratio at specified RPM and separate static RPM sweeps. Volume 4 is 12-21 inch two-blade APC Thin Electric data and is not a substitute for the desired 9-11 inch 3/4-blade cases.
- For any subsequently opened coefficient file, only interpolate within adjacent measured J values at the same exact prop and RPM; calculate J = V/(nD), T = CT*rho*n^2 D^4 and mark the result **calculated/interpolated**, never measured. No APC forward-speed numbers at 0/10/20/25/30/35 m/s or 40 N static RPM are reported here because the source data files were not opened and bracketed.

### Trimmed-propeller search (two attempts)

1. UIUC-targeted search for diameter-trimmed 11-13 inch propellers to 10 inches found no directly applicable test. UIUC entries for stock geometries do not demonstrate a trim experiment.
2. Broader search for cut-down/trimmed propeller experimental thrust, power, balancing and durability also found no applicable 11-13 to 10-inch measured before/after test. A 2026 preprint on a trimmed/re-twisted DA4052 geometry to 170 mm is a design study at a different size and not a measured hobby-prop trim comparison. No change in performance is inferred.

### Updated usable-pairs table

Rows are source-reported operating points for source-backed pairs with numerical test points. Broad catalog thrust/power ranges and secondary-only/unopened table rows are excluded. N conversions use 1 gf = 0.00980665 N; conversion is shown in each force cell. Closest means the nearest *tabulated* thrust row; no interpolation was done. Missing masses are unknown, not zero. Source links resolve to source records/pages.

| Pair (source ID/link) | Diameter / blades | Motor mass | Prop mass | Battery / test V | Near 25 N: A / W (row N) | Near 40 N: A / W (row N) | Near 55 N: A / W (row N) | Evidence |
|---|---|---:|---:|---|---|---|---|---|
| AOS Supernova 3220 700KV + GF1050x3 ([S5-030](https://www.rotorama.com/assets/docs/2c9e7dcf9147ba66abe19ced68b43e5a/55543-1/aos-supernova-3220-700kv-manual-en.pdf)) | 254 mm / 3 | 170 g | unknown | 8S class / 32 V | 19.8 / 633.6 (27.1 N) | 41.3 / 1,321.6 (43.6 N) | 61.5 / 1,968 (54.2 N) | Maker manual test claim |
| AOS Supernova 3220 700KV + HQ1050x3 ([S5-030](https://www.rotorama.com/assets/docs/2c9e7dcf9147ba66abe19ced68b43e5a/55543-1/aos-supernova-3220-700kv-manual-en.pdf)) | 254 mm / 3 | 170 g | unknown | 8S class / 32 V | 21.7 / 694.4 (28.0 N) | 45.6 / 1,459.2 (45.0 N) | 66.3 / 2,121.6 (54.5 N) | Maker manual test claim; table flags 60% cell anomaly |
| UM3220 700KV + 10.1x5.5x3 ([S5-033](https://www.unusualmachines.com/products/motors/um-3220)) | 257 mm / 3 | unknown | unknown | 8S nominal / 29.6 V | 36.1 / 1,056 (29.0 N) | 64 / 1,851 (41.7 N) | not reached; max 41.7 N | Maker-published Tyto stand test |
| EMAX Pro 2810 1150KV + 8040 tri-blade ([S5-034](https://shop.emax-usa.com/products/emax-pro-series-2810-brushless-motor)) | 203 mm / 3 | 63.7 g (without wires) | unknown | 6S / 25.2 V | max row: 59.8 / 1,506.96 (31.4 N) | not reached | not reached | Maker max-row claim; rpm absent |
| T-Motor AT4120 KV250 + APC 15x8 ([S5-020](https://store.tmotor.com/product/at4120-long-shaft-fixed-wing-motor.html)) | 381 mm / blades not stated | unknown | unknown | 12S / 43.73 V | exact target rows not available in record | exact target rows not available | 36.52 / 1,596.93 (54.0 N) | Maker table; larger 15-inch setup |

\*JP Hobby Europe listing says 550 g with motor; other sellers give different assembly mass/inclusion. It is not used to compare individual motor masses. None of these rows is a verified 250 mm **ducted** motor/prop test.

## Updated question status and stop-rule status

- **S5-Q1:** compact EDF claims include Schubeler product ranges and JP Hobby high-thrust claims, but a complete independently measured 120-300 mm EDF map near 45-60 N remains unverified.
- **S5-Q2:** Round 3 verifies the AOS 254 mm *open* three-blade maker-manual table above 40 N, correcting the prior broad conclusion. EMAX and Xnova table leads are not fully verified from opened primary tables. No same-scale installed duct/motor/prop test at target thrust has been verified; no 200 mm 40 N pair found.
- **S5-Q3:** two targeted searches did not find an 11-13 inch prop trimmed to 10 inches with measured before/after geometry, thrust and power; balancing/durability data are also absent.
- **S5-Q4:** no same-fixture before/after rewind or motor modification comparison with temperature verified.
- **S5-Q5:** no near-target home-built blade result with measured operating limits/failure verified.
- **S5-Q6:** partial maker tables now give short-duration values in several open-prop cases, but most do not establish sustainable operation, cooling or temperature at the target rows.
- **S5-Q7:** APC/UIUC offers coefficient datasets, but the exact small multi-blade performance files and target-speed interpolation inputs were not opened; no installed net-thrust map is claimed.
- **S5-Q8:** no independent replication of the 9-13 inch target-reaching maker tables was verified. UM identifies a Tyto stand; EMAX and AOS expose table rows, but calibration/repeatability details remain incomplete.

**Handbook stop rule is not met.** This round added more than one useful record, and unanswered questions still need documented second attempts. APC file access was blocked; no restricted route was bypassed. Continue searches in a further round rather than labeling the evidence complete.

## Section 7 check

Ran `tools\check.py found\S5.jsonl` and `tools\check.py found\S5.jsonl --quotes`. Final checker result: 31 sources, 0 records with problems; quotes 31 found, 0 missing, 4 unopened. Xnova rows remain secondary-extraction leads, not primary-source verified. The four unopened pages are checker access/extraction limitations, not evidence of quote mismatch; blocked routes are not bypassed. Existing IDs S5-001 through S5-029 are preserved; six new source records S5-030 through S5-035 were appended. Unopened/blocked pages are explicitly qualified above and not represented as independently verified measurements.
