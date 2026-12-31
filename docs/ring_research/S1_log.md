# S1 source search log

**Status:** active; not complete. The requested 25–40 verified-source target has not been reached, and search-round stop criteria are not met.

## Searches and routes used

- `ducted fan tip clearance hover experiment`
- `ducted fan inlet lip radius hover`
- `ducted rotor upstream fuselage body inlet blockage`
- `ducted fan forward flight drag shroud wind tunnel`
- `small ducted rotor blade tip clearance 1% 5% radius experimental hover lip radius open rotor`
- `ducted fan centrebody fuselage directly upstream inlet blockage experimental`
- `ducted fan inlet lip radius hover rotor duct thrust split`
- `ducted fan equal power forward flight 20 m/s drag experiment shrouded rotor`
- `small shrouded rotor wind tunnel axial flight drag speed duct thrust measured`
- `fuselage ducted fan inlet interference static thrust experimental`
- `shrouded rotor blade clearance 1% radius 5% radius wind tunnel`
- Search result and reference snowballing from Pereira (2008), Akturk & Camci (2013), and Martin & Tung (2004); NASA NTRS and university/ICAS repositories also queried.

## Sources opened and recorded

Eight source works are recorded in `S1.jsonl`: Pereira (2008), Akturk & Camci (2013), Martin & Tung (2004), Zawodny et al. NASA/TM (2025), Li et al. (2023), Bogdański et al. (ICAS 2014), Zhang & Barakos review (2020), and Hrishikeshavan (2011). `check.py --quotes` found all 22 quoted passages in the recorded source pages and reported zero format/DOI/quote problems.

## Useful additions and limits

- Pereira provides MAV-scale hover geometry and documents the open-rotor size trade and edgewise pitch-moment penalty.
- Akturk & Camci provides clearance-sensitive thrust/efficiency data, including an open-rotor advantage at 5.17% blade-height gap, but its 559 mm rig is large.
- NASA/TM 2025 gives a common-geometry open/ducted comparison at 5.2 m/s and reports poorer ducted efficiency in low-speed axial flow; this does not cover the requested 20–35 m/s range.
- Bogdański et al. reports an upstream body/wing installation thrust change, but the setup and operating-point matching need deeper table/figure review before quantitative use.
- Li et al. is a 380 mm hover setup; valuable clearance/position data, but larger than target.
- NASA Martin & Tung PDF has OCR defects around clearance ranges; no endpoints were asserted where extraction was unreliable.

## Gaps / next round required

S1-Q1 through Q8 have partial coverage only. In particular, there is no strong matched-power dataset at 20–35 m/s, no well-characterized upstream body/centrebody blockage series with geometry and matched operating points, and no comprehensive source-by-source geometry matrix for lip radii/profiles and axial rotor stations. Continue snowballing from Pereira's forward-flight paper, NASA duct/propeller comparison reports, Moser's shroud forward-flight study, and the UMD/Akturk edgewise-flight work; open each primary source before recording. Do not treat search-result abstracts as measurements.


## Round 2 (current session)

### Searches and snowball routes

- Repeated targeted searches: `ducted fan upstream fuselage blockage static thrust experimental`; `shrouded rotor forward flight 20 m/s drag experimental duct`.
- Forward and backward citation routes from Akturk & Camci Part I (DOI 10.1115/1.4023468): references and citing works queried. Retrieved Pereira & Chopra’s 2007 *Forward Flight Performance Measurements of a Shrouded Rotor for MAV Applications* as a lead, but no legal full-text copy was opened in this round, so it is not recorded as read.
- Opened C018 (Dayhoum et al. 2025), C019 (Dayhoum et al. 2025), C025 (Chu et al. 2025), C045 (Dayhoum et al. 2024), and C007 (Zhang et al. 2023). C007 was opened but not added in this pass because its detailed clearance/results are numerical and need a better extraction with test conditions before it can support the experimental comparison.
- Opened source text for the listed papers using the project reader. New records added: S1-009–S1-012 (4 works). This is a first partial round, not two completed snowball rounds; useful-source counts for the second round are therefore not claimed.

### Round-2 evidence added

- S1-009: 16-inch *shroud* modeling/optimization at 15 and 30 m/s; forward-flight method excludes shroud force/drag. The shroud diameter is not treated as rotor diameter (`size_mm: null`). Useful for the speed band but not a measured net-system comparison.
- S1-010: hover test/validation with 228.6 mm rotor diameter, 0.03R clearance, separate rotor and total thrust instrumentation, and stated shroud geometry. The 11% vs prior 23–28% comparison was not retained as a quote because the checker did not match that phrase on the canonical page; do not rely on that unrecorded value from this entry.
- S1-011: measured 390 mm EDF, 2 mm average clearance, static speeds and medium-speed figure-of-merit range. Larger scale and static only; a 2026 correction notice is noted.
- S1-012: measured equal-solidity blade-count comparison, 228.6 mm rotor diameter, and 0.03R clearance. Figure-level detailed values were not digitized; the record keeps qualitative performance comparison distinct from numeric plotted data.

### Comparison snapshot (not a ranking)

| Source | Configuration / scale | Operating condition | Supported result | Main limitation |
|---|---|---|---|---|
| S1-001 Pereira | MAV shrouded rotor, 160 mm | Hover; one shrouded model in translation | Tested hover geometry matrix and higher-level edgewise pitch-moment drawback | Best configuration is only best within tested matrix |
| S1-002 Akturk & Camci | Ducted fan, 559 mm | Hover | Benefit at 1.71% and 3.04% blade-height gaps; open rotor wins at 5.17% | Larger than target; gap uses blade height |
| S1-003 Martin & Tung | Ducted rotor, 254 mm | Hover/crosswind/propeller mode | Crosswind pitching moment rises with speed | Scanned/OCR PDF; detailed clearance endpoints unresolved |
| S1-004 Zawodny et al. | Common-geometry open/ducted propeller, 152.4 mm | Static and axial 5.2 m/s | Duct slightly better in hover, poorer efficiency in low-speed axial flow | Far below 20–35 m/s |
| S1-006 Bogdański et al. | Installed 350 mm ducted fan | Static, upstream body/wing comparison | Upstream body/wing associated with about 25% lower static thrust | Matched conditions and installation details still need figure/table confirmation |
| S1-009 Dayhoum et al. | 16-inch shroud model; rotor diameter not asserted | Calculated at 15 and 30 m/s | Variable-pitch rotor stays efficient over broader advance-ratio range in model | Shroud thrust/drag omitted; not measured whole-system result |
| S1-010 Dayhoum et al. | Hover shrouded rotor, 228.6 mm | Hover | 0.03R clearance; separate total and rotor thrust/torque measurement | Hover only; rig-specific geometry |
| S1-012 Dayhoum et al. | Equal-solidity open/shrouded rotors, 228.6 mm | Hover | Shrouded rotor has higher thrust for a given mechanical power in tested blade-count cases | Blade-count changes alter chord/Reynolds number; figure values not digitized |

### Unresolved leads and stop status

- DOI routes for C001, C003, C013, and C015 remain unverified/blocked in the earlier attempts; they are leads, not read sources. C002/Part II still needs a successful content check; the earlier attempt was truncated.
- The specific requested set C003, C007, C011, C013, C015, C018, C019, C025, C035, C040, C043, C045 has not all been fully opened and assessed. C018/C019/C025/C045 were opened; C007 opened but awaits sufficiently detailed extraction. Others remain outstanding.
- No new matched-power measured dataset at 20–35 m/s was found. No comprehensive upstream-body blockage/strut-distortion matrix was completed. S1-Q1 through S1-Q8 remain partially answered.
- Current count is 12 source works. Stop rule is **not met**: fewer than two completed full snowball rounds are documented and not every question has had its second search try. Continue research; do not mark complete or claim 25-source target met.
- `check.py found\S1.jsonl --quotes`: 12 sources, 0 records with problems, 32 quotes found, 0 missing, 0 unopened. One “look by hand” informational message flags a value phrased as a threshold whose exact symbol is not in the quote; record has no checker problem.


### Additional round-2 openings

- Opened C007, C035, and C043 from the requested lead set and added S1-013–S1-015. C040 and C011 DOI routes returned HTTP 403, so they remain unrecorded as read.
- S1-013 is a 7-inch-diameter coaxial dual-rotor hover model; the clearance sweep is numerical and validated against experiments. The model predicts decreasing thrust coefficient and figure of merit as clearance grows from 0.5 to 3 mm.
- S1-014 is 5-inch-scale CFD, not measured testing. It reports an optimized 0.25 mm gap and a thrust comparison at 16,800 rpm, while also reporting that ducting reduces propeller-alone lift and that diffuser-length results were inconclusive.
- S1-015 is a tail-sitter CFD study with a 1.32 m disk and 1.6 m duct; retained only as a scale-mismatched installation/duct-force result, not as directly transferable small-rotor evidence.
- C011/C040 remain blocked at their DOI routes; C013/C015 remain blocked from earlier attempts. No source is counted from those leads.
- Current count is 15 source works. Recheck: `check.py found\S1.jsonl --quotes` reports 15 sources, 0 records with problems, 41 quotes found, 0 missing, 0 unopened. The previously noted “look by hand” threshold-value message is informational, not a record problem.
- Stop status remains active/not met. The specific requested lead list is still incomplete (C011, C013, C015, C040 outstanding), full second search tries for all S1 questions are not documented, and the search has not completed two useful-source-counted snowball rounds.


### Continuation checkpoint (current session)

- Reopened the handbook and question-specific recording rules. Confirmed the stop rule is conjunctive: one completed round must add fewer than two useful works **and** every question must have had its second try. Neither condition is currently established for S1.
- Re-ran targeted database searches for measured forward-flight duct drag, upstream-body blockage, and small shrouded-rotor clearance/lip studies. Results included Moser (1959), Graf et al. (2008), Colman et al. (2011), and other leads; these were not counted as read because the source documents were not opened in this pass.
- Followed backward/forward references for Akturk & Camci Part I and Lakshminarayan & Baeder. The bibliography/reference route surfaced Martin & Tung, Pereira & Chopra 2009 Parts I/II, and other leads. A citation-list hit is not counted as a source read.
- Opened the Penn State author-hosted full text for C002 and added S1-016. Verified 120 mm rotor, 34 mm blade span, 3.6%/5.8% span-normalized clearances, calibrated hover thrust instrumentation, and the 12,000 rpm / 10 m/s leading-side pressure-distortion case. The paper reports +17% midspan rotor-exit total pressure when reducing gap, and up to +24% hover disk loading from adding the shroud at higher rpm. These are different comparisons; neither is a 20–35 m/s net-thrust/drag result.
- Opened official SAE Mobilus abstract pages for C003 and C001. Added S1-017 from the C003 abstract only; it must not be treated as independent test evidence from Pereira’s later thesis without confirming dataset overlap. C001’s abstract is accessible but its full technical paper remains blocked (HTTP 403), so it is still a lead, not a full-text source record.
- Opened ASME’s official session abstract for C015 and added S1-018 as abstract-level, calculated+checked evidence only. The page reports a 200 mm validation rotor and a 35–40% lip contribution, but the full paper/test protocol was not opened.
- Current file has 18 records (S1-001–S1-018). Repaired confirmed Unicode/encoding artifacts, corrected source metadata where verified, and fixed S1-016’s source locator/condition wording. Quote check: 18 sources, 0 record problems, 45 quotes found, 0 missing; checker still reports 2 URLs as unopened, which require hand review before final sign-off.

#### Comparison update (evidence types kept separate)

| Source | Scale / case | Supported result | Boundary of inference |
|---|---|---|---|
| S1-001 / S1-017 | Pereira/Chopra MAV hover; 160 mm nominal rotor; S1-017 abstract and S1-001 thesis | Multiple lip/diffuser combinations; abstract reports up to 95% thrust gain at equal power coefficient | S1-017 is abstract-only and may overlap the later thesis dataset; not a matched forward-flight drag result |
| S1-002 | Akturk & Camci Part I; 559 mm hover | Ducted setup beats open rotor at two smaller blade-height clearances; open rotor wins at 5.17% blade-height gap | Larger rig; clearance denominator is blade height; no forward-flight data in Part I |
| S1-016 | Akturk & Camci AHS 2010; 120 mm rotor, 34 mm span | Lower gap improves measured exit total pressure; at 10 m/s the leading side has lip-separation/distortion loss | Pressure traverse is not installed net force or duct drag; 10 m/s is below the 20–35 m/s target |
| S1-004 | NASA/TM; 152.4 mm; axial 5.2 m/s | Duct slightly improves hover efficiency but is poorer in low-speed axial flow; both cases become drag at highest tested advance ratio | Operating speed does not cover target forward-flight band; points are not all equal-power comparisons |
| S1-008 | UMD shrouded MAV; 244 mm; edgewise gusts | Abstract reports up to 80% more drag and 3× pitching moment for shrouded case | Abstract-level headline values; distinct gust/edgewise setup, not steady axial cruise |
| S1-009 | 16-inch shroud design; calculated 15 and 30 m/s | Rotor model evaluates fixed/variable pitch at target-adjacent speeds | Shroud force and drag omitted; not an installed measured result |
| S1-010 / S1-012 | 228.6 mm hover experiments | Separate rotor/total-thrust instrumentation; equal-solidity blade-count comparison | Figure-level values need extraction; avoid using unsupported cross-paper percentage comparisons |
| S1-013 / S1-014 | 177.8 mm coaxial CFD / 127 mm single-rotor CFD | Clearance/design sensitivity and open/ducted calculations | Not measured clearance sweeps; model assumptions and comparisons limit transfer |
| S1-015 | 1.32 m disk CFD with 1.6 m duct-grid | Model attributes a lift component to integrated duct-grid | Strong scale/configuration mismatch; not a conventional small ring |
| S1-018 | 200 mm abstract-level conference study | Abstract reports 35–40% lip-generated thrust contribution | Full paper, operating match and force decomposition unavailable |

#### Remaining leads, unanswered questions, and stop status

- Still unopened/unresolved from the specifically requested lead set: C004, C006/Part II, C008, C009, C011, C013, C014, C021, C024, C028, C036, C040, C041, and any other requested items not explicitly assessed above. C006/Part II metadata and references are known, but no successful full-text opening was obtained. C011’s DOI/abstract metadata is known; a free full-text copy was not confirmed. C013’s OATAO PDF timed out. Do not count any of these as read.
- S1-Q1: partial (Pereira/Chopra abstracts/thesis and models; incomplete matched lip-radius/force/power matrix).
- S1-Q2: partial (rotor station and axial-chord comparisons remain sparse; no comprehensive forward drag matrix).
- S1-Q3: partial (hover diffuser-angle cases surfaced; pressure recovery/separation definitions and matched speed/angle data remain incomplete).
- S1-Q4: partial (clearance trends exist, but definitions differ—blade span, radius, or absolute gap—and rotor/duct force separation is uneven).
- S1-Q5: partial (hover comparisons exist; no strong measured matched-power net axial force/duct-drag dataset at 20–35 m/s).
- S1-Q6: weak/partial (S1-006 reports upstream body/wing-associated static thrust loss, but a controlled blockage series with geometry and matched operating points remains absent).
- S1-Q7: partial (crosswind/edgewise and inlet distortion evidence exists; normal-force and pitch-moment maps remain incomplete).
- S1-Q8: partial (multiple scale/evidence types exist, but cross-scale validation and measured-vs-calculated disagreement are not comprehensively resolved).
- No two complete snowball rounds with per-round useful-source counts have been documented. This continuation’s searches and source openings are recorded, but it does not meet the handbook stop rule and the 25-source target remains unmet. Continue; do not mark complete.


### Latest continuation checkpoint

- Followed the forward-flight lead from targeted web searching and opened the NASA Ames-hosted full archival report NASA/TM-2020-220484, *Wind Tunnel Performance Test of a Ducted Fan System*. Added S1-019 (19 records total). It documents the 2000 SoloTrek annular fan campaign, duct/fan combined lift, drag, side-force and moment channels, and an axial/cross-flow matrix. The report states 38 in diameter and 10 in chord; forward-flight test matrix spans 5–135 ft/s (1.52–41.15 m/s derived by multiplying by 0.3048 m/ft), duct angle of attack +5 to -25 deg, and 1,800–3,000 rpm. PDF page 15 / report page 7, Table 3. Thus it reaches the target speed band, but its 965.2 mm scale is far above the requested 120–300 mm rotor range, and it is not a same-geometry open-rotor comparison. The archival report says the campaign was first published by Bulaga and Abrego in 2003; count it as documentation of that same campaign, not an independent experiment.
- Checked the two remaining quote-validator access misses. S1-017's SAE Mobilus URL returns HTTP 403; changed its read level to `snippet` and labeled the indexed abstract text and claims as unverified on the publisher page. Do not treat its values as opened full-text evidence. S1-018's official ASME session page opens and the 35–40% lip contribution is present in the abstract; its full paper is still unavailable.
- Re-ran `tools\check.py found\S1.jsonl --quotes`: 20 sources, 0 records with problems; quote-check status must be rerun after S1-020. S1-017 remains snippet-only; S1-020 was later opened as a 46-page NASA PDF; selected summary and performance pages were extracted and the checker found its quotes. The 2 remaining unopened quotes belong to S1-017, whose SAE URL returned HTTP 403. Confirmed all source-record `?` replacement artifacts were removed; question marks left in URLs are query delimiters only.
- Round accounting: this continuation adds one useful opened work (S1-019) and one useful NASA report recorded at snippet level (S1-020); it is not a completed second snowball round, and no complete pair of rounds with per-round source counts is documented. No all-question second-try matrix exists yet. Stop rule remains unmet and source count remains below the 25-useful-source target.

| New records | Conditions / scale | Evidence contribution | Boundary |
|---|---|---|---|
| S1-019 Narbuntas et al. | 38 in ducted fan; 2000 SoloTrek archival campaign; 5–135 ft/s; fan 1,800–3,000 rpm; duct angle +5 to -25 deg | Measured wind-tunnel matrix and combined duct/fan force/moment/torque channels; raw and adjusted tables archived | 965.2 mm scale; no matching open-rotor baseline; run-level extraction and uncertainty review not completed; same campaign as earlier 2003 publication |

- Additional NASA TN D-4142 lead was surfaced by search as a potentially useful 7-ft ducted-propeller test (1967) with varied power, free-stream velocity, blade angle and duct angle, and reported lip-stall evidence. The NASA NTRS PDF endpoint initially timed out, then opened on retry. It is now recorded as S1-020; see the verified selected-page findings below.

- Added S1-020 from an official NASA NTRS record and report-summary text surfaced in web search. Changed it to `part` after opening the 46-page NASA PDF on retry and extracting its summary and performance discussion. The operating envelope and peak efficiencies are quote-checked; figure 11 numeric curve values were not digitized. It is useful historical large-scale cross-flow context but does not close the target-scale matched net-force gap.


- S1-020 retry update: `tools\read.py` successfully opened the NASA TN D-4142 PDF (46 pages). Summary is PDF p. 5; efficiency and fixed-power thrust/drag discussion is PDF p. 10; concluding remarks are PDF p. 13. At 1,250 hp, the measured thrust departs progressively from ideal zero-duct-drag prediction at higher speed; the report attributes this to duct, centerbody and strut drag. This is strong qualitative historical evidence for forward-flight drag, but the hardware is 7 ft and no small-rotor matched open baseline is supplied. Record now says `read: part`; rerun result below supersedes the earlier snippet-only assessment.
- Final rerun after S1-020 update: `tools\check.py found\S1.jsonl --quotes` reports 20 sources, 0 problems; 50 quotes found, 0 missing, 2 unopened. The 2 unopened are S1-017 findings, blocked by SAE HTTP 403. Remaining literal question marks in the log occur only in the statement discussing question-mark characters and URL delimiters; no encoding replacement glyphs remain in source records or log.

| S1-020 Mort and Gamse | 7 ft (2133.6 mm derived); dynamic pressure 0-106 psf; 1,200-2,590 rpm; blade angle 14-49 deg; 0-1,250 hp | Measured full-scale test; max figure of merit about 81%; max propulsive efficiency 74%; fixed-power discussion attributes high-speed thrust shortfall to duct/centerbody/strut drag | Selected pages only; high-scale result; no 120-300 mm matched open/duct comparison; figure 11 curves not digitized |

- Second-generation lead from S1-020 references: NASA TN D-3122, *Performance Characteristics of a 4-Foot-Diameter Ducted Fan at Zero Angle of Attack for Several Fan Blade Angles* (Mort, 1965; NTRS 19660002851). Official NASA search result surfaced a summary describing 1,800-4,800 rpm, 0-140 knots, a ~58% maximum propulsive efficiency, and deterioration above 100 knots for a statically optimized duct. The NASA PDF request timed out on direct opening, so this stays an unopened lead and is not counted as a source. Next search should retry via the archive.org NASA mirror or another official NASA route, then assess whether it is independent of TN D-4142 and 2020 archival data.
- Current status after adding S1-020: 20 records, below the required 25 useful-source target. The fresh S1-020 evidence improves the large-scale forward-flight drag discussion but does not fill the 20-35 m/s small-scale net-force gap. The evidence stop rule is unmet: all questions do not yet have documented second tries, and no two fully counted snowball rounds are recorded.


## S1 continuation: extraction audit and current closeout status (2026-12-31)

This is the current checkpoint. Earlier tables remain historical; use the consolidated comparison below for present status.

### S1-019 CSV verification

- Audited `found/S1_solotrek.csv`: 79 rows, 40 columns, four runs (66-69), 0 duplicate `(run, point)` keys. The row range is PDF pp. 92-98 (printed pp. 84-90); definitions are Appendix B Table B1, PDF p. 91 (printed p. 83). CSV retains source-native values and signs and adds derived SI values. Formula spot-check over all rows found 0 conversion or disk-reference coefficient discrepancies.
- Adjusted data forces are duct/fan combined. Per source definitions, lift is port direction, drag is downstream, side force vertical. Local signed `drag_Cd_disk_ref` is `drag_lb / (q_psf * pi*(38/12 ft)^2/4)`, using S_ref=7.8758 ft^2 (0.73169 m^2), not annulus area; it is blank at q=0. `Ct_net` is the report's resultant coefficient, not signed axial force or a drag coefficient.
- Source reports tare/calibration/zero corrections for adjusted data (correction-method locators already recorded in S1-019 and CSV metadata). Runs 62/63 at the 25-deg cruise condition are not included in the extracted adjusted Appendix B tables; no values were inferred.

### Evidence and access outcomes

- S1-020 / NASA TN D-4142: the source uses propeller-out drag from Figure 9 as representative of total duct drag with the propeller installed, arguing the internal-velocity increment is negligible relative to total duct drag. The claim is a source-specific decomposition, not an isolated annulus-only force measurement. Figure 11 was inspected but not digitized, so no numeric curve values are claimed.
- S1-021 / NACA TM 1202: Figure 7 (printed p. 49, PDF p. 50) shows tested profiles and a coefficient/dimension table. Individual table cells and Figs. 8-9 curves were not transcribed because the scan is not reliably legible at the available resolution. Tested-matrix scale remains unknown; do not assign the separately mentioned 240-mm propeller as the matrix scale.
- NASA TN D-3122 official NTRS PDF retry timed out. Metadata/search result confirms the report, but the PDF was not acquired and no performance values are included as read evidence.
- Lawful publisher-copy attempts were made for C006 (DOI route returned HTTP 403), Graf/Fleming/Ng 2008 (AIAA PDF route returned HTTP 403), and Pereira/Chopra 2009 Part II (DOI redirected to Ingenta, HTTP 403). Chopra's publication page confirmed citation metadata only. The accessible Graf 2005 thesis is a distinct work and was not substituted for the 2008 paper.

### Consolidated comparison

| Source | Scale / condition | Evidence contribution | Boundary / open issue |
|---|---|---|---|
| S1-001, S1-017 Pereira-related works | 160-mm MAV; hover / related outputs | Shroud geometry and hover-performance evidence | S1-017 is snippet-level; possible overlap with dissertation; no matched forward-flight net-force data |
| S1-002, S1-016 Akturk & Camci | 559-mm and 120-mm rotor work | Tip-clearance and flow/performance effects | Different rigs/metrics; Part II access blocked; no matched 20-35 m/s net force result |
| S1-003, S1-008 | 254-mm rotor and 160-mm MAV | Forward/edgewise flow, forces and moments | Edgewise/gust conditions are not steady axial cruise |
| S1-004 | 152.4-mm ducted propeller | Static and 5.2-m/s axial comparison | Below target speed band |
| S1-006 | 350-mm installed fan | Installation/body effects on static thrust | Not a matched forward-flight net-force comparison |
| S1-009 through S1-018 | Mixed scales, hover/model/CFD/abstract evidence | Lip, clearance, diffuser, blade-count and forward-flow findings | Keep measured, modeled and abstract-only claims distinct |
| S1-019 Narbuntas et al. | 965.2-mm SoloTrek; extracted 2.35-32.31 m/s rows | Adjusted measured forward-flight data; signed force, power, speed and calculated disk-reference drag coefficient | Large scale; no open-rotor baseline; selected runs 66-69 only |
| S1-020 Mort & Gamse | 2.134-m ducted propeller; fixed 1,250-hp comparison | Propeller-out drag used to explain high-speed thrust shortfall | Large scale; Figure 11 not digitized; duct/centerbody/strut contribution is not separated numerically |
| S1-021 Kruger | Historical shrouded-propeller matrix; scale unknown | Profile/table and drag/pressure figure evidence | Table cells/curves not digitized; source-specific definitions limit direct comparison |

### Status

- S1-014 arithmetic remains: `(6.086 - 5.137)/5.137 = 18.5%` calculated from the printed pair, distinct from the paper's stated 35.6% claim.
- 25-source count target is dropped. Evidence stop rule remains unmet: two complete counted snowball rounds and the per-question second-try matrix for S1-Q1 through S1-Q8 are not documented. Main engineering gap remains matched small-scale 120-300-mm measured ducted/open net axial-force or drag at 20-35 m/s and matched power/thrust.
- Validation run after the latest record edits: `tools\check.py found\S1.jsonl --quotes` => 21 sources, 0 record problems; 52 quotes found, 0 missing, 5 unopened. Unopened counts are quote-level and do not imply five distinct sources; report access blocks above remain explicit.
