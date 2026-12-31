# S4 log — RingResearch

Searcher S4, section S4 of QUESTIONS.md: "Stability without fins and transition" (S4-Q1..S4-Q8).
Work folder: C:\Users\mozel\RingResearch. Output: found\S4.jsonl and this log.
All sources were opened in this session before recording; nothing was written from memory and no number, page, author, year or DOI was guessed. Unknown fields are null.

## Seeds chosen (given)
S1 Pereira 2008 thesis (UMD DRUM, 16 cm shrouded rotor; translational-flight pitch moments greater than open rotor).
S2 Hrishikeshavan 2011 thesis (UMD DRUM 1903/12351; edgewise gusts, 3x pitching moment, +80% drag, 244 mm rotor).
S3 Martin & Tung 2004, NASA/Army AHS paper NTRS 20050009943 (10-inch ducted rotor; crosswind pitching-moment instability; blunt lip worsens it).
S4 Morris 2017 US9567071B1 patent (duct and vanes below CG for restoring moment; claimed, not measured).

## Searches used

## Rounds

## Snowballing leads (to open)

## What could not find / blocked

## Verification pending

Run check.py found\S4.jsonl --quotes before finishing; reopen sources and confirm quotes word for word.

## Search round 1 — classic isolated shroud / high incidence

- Database queries: `ducted fan shrouded rotor stability pitching moment crosswind transition tail sitter`; `ducted fan ring wing stability powered unpowered pitching moment NASA report`; and exact NASA report-number/title lookups for TN D-995 and TN 3547.
- Opened the official NASA NTRS PDFs for Goodson & Grunwald, NASA-TN-D-995 (S4-005), and Parlett, NACA-TN-3547 (S4-006). TN D-995 directly separates propeller/spinner and duct loads; TN 3547 covers 0–90° with powered and propeller-removed conditions. Both are larger than the target rotor class.
- Added S4-005 and S4-006 after reading report pages. `NACA-RM-L55B17` remains inaccessible to the required extractor because the PDF package is malformed; no results from it were recorded.

## Search round 2 — annular-wing and full-envelope aircraft

- Queries: `annular wing ducted fan tail sitter wind tunnel flight test transition`; `annular wing wind tunnel pitching moment lift drag aerodynamic stability`; and candidate/DOI lookup for Colman & Suzuki, 2010, “Wind Tunnel Test Results for a 600 mm Internal Diameter Merged Profile Annular Wing for a Ducted Fan Vehicle.”
- Opened full MDPI PDFs for Gill & D’Andrea 2020 (S4-007) and Li et al. 2018 (S4-008). Both are quadrotor tail-sitters, not single-fan aircraft; Gill & D’Andrea do provide measured full-angle annular-wing/body maps and active outdoor transition tests. Li et al. provide 0–180° half-scale wing data and hover control tests.
- Colman & Suzuki is an especially relevant 600-mm annular-wing test lead (DOI 10.4050/sm-2010-iplc-4988; VFS record says 1–9 pages). DOI/full-text route returned HTTP 403 and OpenAlex had no free copy. Search snippets reported geometry/performance details, but these were deliberately not recorded as source findings. Needs an authorized accessible copy.

## Search round 3 — transition methods and near-ground cases

- Queries: `ducted fan tailsitter transition wind tunnel annular wing`; `tail sitter transition flight test dynamic corridor altitude loss crosswind experimental`; and `ducted fan crosswind pitching moment hover UAV experiment`.
- Opened MDPI full PDFs for Cheng & Pei 2024 (S4-009) and Zhao et al. 2022 (S4-010). These are simulation/CFD sources and are classified `calculated`, not measured. S4-010 gives conditional, quantified stall-angle changes near the ground and states the pitch-moment reference.
- Roh et al. 2020 crosswind ducted-tail-rotor paper was found in the database, but legal full-text routes returned HTTP 403; not recorded as read. Lyu et al. 2018 full-envelope tail-sitter article and the AIAA 2010 Jeong et al. transition paper were identified as leads; the former route returned 403 and no free copy was found for the latter.
- Other searches returned many controller-only or unrelated papers. No source was added from search-result snippets alone.

## Current coverage and remaining work

- Current file: 11 sources (four initial entries plus seven additions, S4-005 through S4-011). The 25–40-source target has not been reached; source finding and source-by-source reading are still in progress.
- Strongest remaining gaps: S4-Q1/Q2 (conditions for passive restoring moments and wing-to-duct placement), S4-Q6 (measured transition time histories for a single-fan/annular-wing aircraft), S4-Q7 (evidence separating passive stability from active control), plus direct accessible text for the 600-mm Colman–Suzuki annular-wing test.
- The latest `check.py found\S4.jsonl --quotes` result is recorded under Search round 4 below. Earlier validation notes in this log are historical and superseded.

## Search round 4 — safe ducted-fan back-transition under disturbances

- Query: `ducted fan tail-sitter back-transition wind disturbance safe reinforcement learning flight test` (MDPI full-text route).
- Opened Fu, Zhao & Liu (2023), *Safe Reinforcement Learning for Transition Control of Ducted-Fan UAVs* (S4-011), and checked the abstract, simulated transition comparison, and disturbance results on PDF pp. 1, 12, 17, and 19. Recorded the 100-case/90% result and 0.1 m altitude loss as calculated/model results, not flight tests. It adds modeled transition evidence but does not answer passive stability.
- Reopened check-critical source passages: Martin & Tung 2004 (PDF pp. 1, 3–4); Hrishikeshavan 2011 thesis (abstract, PDF p. 2); Gill & D’Andrea 2020 (PDF pp. 8, 23); NASA TN D-995 (PDF pp. 3–4, 9); NACA TN 3547 (PDF pp. 5–6); Zhao et al. 2022 (PDF pp. 15–18).
- Corrected S4-010’s quote/value to a verbatim advance-ratio sentence. Fresh `check.py found\S4.jsonl --quotes`: 11 sources, 0 problems, 26 quotes found, 0 missing, 0 unopened.

## Completion status (2026-12-31)

- Current file has 11 records. This is below the 25–40-source target and the Handbook stop rule has not been met: several S4 questions lack a second targeted search, and the fourth round added only one useful source. Do not characterize the literature search as complete.
- Strongest directly relevant measured evidence presently recorded: S4-003 and S4-004 for edgewise/crosswind pitch-moment and drag penalties; S4-007 for measured annular-wing/body maps and actively controlled outdoor transition. S4-005 and S4-006 provide high-incidence isolated shroud/propeller load separation, but are not full-aircraft passive-stability tests.
- Remaining gaps: passive restoring moment and aerodynamic-centre location for a complete finless aircraft; matched wing/duct placement and incidence comparisons; single-fan annular-wing flight transition histories; experiments separating passive stability/damping from active control; accessible Colman–Suzuki 600-mm annular-wing report; reach 25–40 useful sources with source-by-source reading.
- Blocked routes remain as listed above: malformed NACA-RM-L55B17 extraction; 403/no legal free copy for Colman & Suzuki, Roh et al., Lyu et al., Hochstenbach et al.; no free copy identified for Jeong et al. 2010; Li et al. 2018 route returned 420; Traub 2009 route returned 403.


## Search round 5 - placement, ground effect, and flight stability

- Targeted searches: `annular wing aerodynamic stability pitching moment test ducted fan aircraft`; `ducted fan crosswind normal force pitching moment wind tunnel shrouded propeller`; `tail sitter transition flight test ducted fan aerodynamic stability`; exact-title/DOI search for Zhao, Tian & Wan (2023), *Longitudinal Aerodynamic Characteristics of Ducted Fan Propelled Fixed-Wing VTOL Aircraft Hovering in Ground Effect*.
- Opened the MDPI full PDF (20 pages) and inspected pp. 1, 3-8, and 14, including Fig. 21. Added S4-013 as calculated evidence: a large three-fan aircraft, front fans ahead of the wing, whole-aircraft CG-referenced moment, and separate numerical-method validation. It does not test passive ring stability or a matched wing-position change.
- Repaired verified degree-sign and dash/Greek-letter substitutions in S4-007, S4-008, S4-009, S4-010, and S4-011. Rechecked NACA RM L55B17 via archive.org DjVu text; kept its OCR-obscured propeller-diameter string out of the primary quote rather than normalizing it silently. `size_mm` is the stated 14.25-in propeller diameter converted to 362 mm.
- Fresh validation: `check.py found\S4.jsonl --quotes` -> 13 sources, 0 problems; 33 quotes found, 0 missing, 0 unopened. Plot/summary estimate values are labeled as estimates and their source locator is retained in `where`.
- Round 5 added one useful opened work. The Handbook stop rule is **not met**: several question IDs still lack a verified second targeted search. The 25-source aspiration is also unmet. Continue targeted searches; do not call this literature search complete.

## Current evidence comparison (after round 5)

| Source | Configuration | Angle range / condition | Power / rotor condition | Force slope per projected area | Moment | Remark |
|---|---|---|---|---|---|---|
| S4-001 | 16-cm shrouded rotor; hover and translational tests | Test-specific ranges not reproduced in current record | Hover / translational tests | Not extracted in this round | Shroud pitch moments much greater than open rotor in the cited comparison | Measured; isolated rotor/shroud tests, not a full aircraft |
| S4-002 | Patent concept: duct and control vanes below CG | Not specified | Not specified | Not reported | Restoring moment is a design claim | Patent, not measured |
| S4-003 | 10-in ducted rotor VTOL UAV | Crosswind test; exact sweep not extracted here | Powered rotor; conditions vary by test | Not reported | Pitching moment increases with crosswind speed; control instability reported | Measured; blunt lip associated with asymmetric suction |
| S4-004 | 244-mm shrouded rotor vs equivalent open rotor | Edgewise gusts | Powered; comparison conditions in thesis | Not reported | Up to 3x pitch moment; gust tolerance about 3 vs >5 m/s | Measured; shroud penalty in edgewise gusts |
| S4-005 | 4-ft isolated shrouded propeller; basic/modified lip | alpha -10 to 110 deg; powered advance ratio 0 to 0.595; power-off at 100 ft/s | Powered 8,000 rpm; fixed 24 deg blade angle; also prop-off and windmilling | Prop-off modified-lip dCL/dalpha about 0.05/deg over 0-20 deg (plot estimate; S = projected shroud side area, not ring frontal area) | Prop-off Cm about +0.3 at 20 deg (plot estimate; duct-chord reference) | Duct is the primary normal-force and pitch-moment source; not complete-aircraft static margin |
| S4-006 | 18-in shroud plus motor; propeller removed and powered | alpha 0 to 90 deg | Prop-off curve and powered 6,000 rpm; powered V 0 to 56 ft/s | Prop-off dCL/dalpha about 0.063/deg over 0-20 deg (plot estimate; S = shroud chord x internal diameter) | Prop-off Cm/c about -0.10 at 20 deg (plot estimate; quarter-chord reference) | Prop-off is shroud plus motor, not empty ring; signs differ from S4-005 and conditions/geometry are not matched |
| S4-007 | Annular-wing/body model without propulsion units | alpha -10 to 90 deg; tunnel V 3 to 15 m/s | Unpowered maps; separate outdoor controlled transition | Not extracted in current record | Moment referenced to wing quarter-chord; outdoor transition had no significant reported altitude fluctuation | Measured maps and active-control flight; not evidence of passive ring-only stability |
| S4-008 | Half-scale tail-sitter wing | alpha 0 to 180 deg | Wind-tunnel coefficients; indoor hover controller test | Not extracted in current record | No ring-only moment derivative extracted | Measured wing lookup data; not a matched wing/duct placement study |
| S4-009 | Ducted-fan tail-sitter transition strategy | Simulated transition | Simulation | Not reported | Not a passive stability measurement | Calculated; authors identify practical flight tests as future work |
| S4-010 | Ducted-fan hover/transition in ground effect | J = 0.1, 0.3, 0.5; simulated stall-angle comparisons | Numerical model | Not reported | Blade moment at least an order smaller than duct moment | Calculated; ground effect changes stall angle at J = 0.3 |
| S4-011 | Ducted-fan tail-sitter back-transition controller | Simulated transitions with disturbances | Model/simulation | Not reported | Not a passive stability measurement | 90% success in 100 simulations; modeled altitude loss 0.1 m |
| S4-012 | 45.2-lb delta-wing model, 14.25-in contra-rotating props in 48-in duct; wing, vertical tail, jet-reaction controls | Hover and transition; roll/yaw divergence near 50 to 60 deg alpha | Two 5-hp motors; active controls and artificial damping tested | Not reported | About half of no-automatic-stabilization forward flights unsuccessful; roll damping greatly improved stability | Measured flight observations; expressly not a ring-only or finless aircraft |
| S4-013 | 1,500-kg-class high-wing/V-tail aircraft; two tilting front ducted fans ahead of wing plus one aft fixed fan | Simulated ground heights h/D 0.5 to 4; front/aft CG cases | Calculated; validation experiment is a separate configuration | Not reported | Whole-aircraft moment normalized by total lift x mean aerodynamic chord; front/aft CG reference | Calculated, not an isolated ring or matched wing-position test; validation pitching-moment discrepancy up to 19% at h/DE = 1 |

### Section 7 completion status

1. **Validator:** run after the final S4 JSONL edit; result is 13 sources, 0 problems, 33/33 quotes found, 0 unopened.
2. **Final-message source recheck:** primary source pages/PDFs and recorded numbers are reopened through the source URLs and quote-validation pass; plot-estimate rows retain figure/page, axes, reference area and moment reference in `where`.
3. **Status:** section 7 checks are recorded, but the *search itself is not complete*: 13 sources, below the 25-source aspiration, and the Handbook stop rule is unmet. Remaining gaps are direct ring-only restoring moment/aerodynamic centre, matched wing-to-ring axial/height/incidence tests, and controlled passive-vs-active full-aircraft stability evidence.


## Search round 6 ? ring-only stability, legacy annular data, and transitions (2026-12-31)

- Targeted second-pass searches: `annular airfoil aerodynamic center lift curve slope zero lift drag NACA TN 4117`; `rear ring only tail finless aircraft passive stability`; `ducted fan tail sitter wing axial position same moment reference`; `powered ducted fan normal force angle of attack highest advance ratio NASA`; and exact-title retrieval for NACA TN 4117, NASA NTRS 19660015326, and Omar's RMIT thesis. Earlier rounds also searched the scoped terms for isolated rings, wing placement, transition histories, and passive-versus-active evidence; no result is counted from snippets alone.
- S4-017 added: Fletcher, NACA TN 4117. Opened its NTRS record and UNT Digital Library OCR abstract; the official PDF timed out and CORE returned 403. A public-access scan was retrieved for later image review, but no chart-derived numerical lift slope, aerodynamic-centre coordinate, or zero-lift drag is asserted here. The abstract establishes five unpowered annular-airfoil aspect ratios and qualitative trends only.
- S4-016 corrected after a successful second route: the official RMIT repository page and first downloader returned HTTP 202/empty, but the official Figshare API supplied file metadata and `ndownloader.figshare.com/files/50744949` returned the 6.47 MB thesis PDF. Reviewed the transition-controller and simulation portions (PDF pp. 179?182 and 195; printed pp. 163?166 and 179). Its transition results are vehicle simulations, not physical flight evidence; the controls are active elevator/rudder/aileron surfaces.
- S4-015: added approximate Fig. 5(b) whole-model lift-coefficient readings at the highest plotted advance ratio, J=0.75 (V=65 knots), for duct incidence 30 deg: alpha 0, 4, 8, 12, 16 deg -> CL about 3.0, 3.6, 4.2, 4.8, 5.0 (plot estimates, approximate +/-0.3 CL). PDF p. 25 (printed p. 23), triangle series. This is whole-model lift, not isolated-ring normal force. The source's plotted alpha coverage does not supply a 0?20 deg isolated ring normal-force trace.
- Moment sign/reference check: S4-005's power-off Fig. 8 moment is based on duct chord 0.859 ft, while S4-006 explicitly uses the quarter-chord line; their exact origins/transfer arm and same-condition normal force have not both been verified. Do not transfer or reconcile the signs by assumption. Mark the discrepancy unresolved pending those inputs.
- Rear-ring-only aircraft check: the identified US8573530B2 example also includes horizontal/vertical surfaces and therefore does not prove a rear ring was the only tail. No qualifying verified example was located in this pass; absence is not proof none exists.
- Round 6 adds one useful opened primary work (S4-016) and one primary report record with partial abstract evidence (S4-017); S4-015/S4-016 also improve existing evidence. The handbook stop rule is **not met** because not every question has a documented second search and several specified measurements remain unresolved. Do not call the search complete.

## Current evidence comparison (after round 6)

| Source | Configuration / test | Recorded result | Evidence and remaining limitation |
|---|---|---|---|
| S4-005 | Isolated 4-ft shrouded propeller; power-off modified-lip case | Fig. 8 at alpha about 20 deg: CL about 1.1, Cm about +0.3; CL area is projected shroud side area 1.21 ft^2, moment uses duct chord 0.859 ft | Measured source; graph estimates. Not quarter-chord and not a complete aircraft. |
| S4-006 | 18-in shroud plus motor, propeller removed | 0?20 deg dCL/dalpha about 0.063/deg; Cm/c near -0.10 at 20 deg, moment referred to quarter chord | Graph estimates. Different hardware and moment reference; sign comparison with S4-005 unresolved. |
| S4-014 | Graf ducted-fan model with passive aft stabilizer vanes | At 30 ft/s and n/n_ref=1.17, 8-in aft vane plot shows moment change near alpha -10 deg | Plot estimate; passive vane is not a ring-only tail. |
| S4-015 | Large-scale dual-tandem model with four tilting ducts | At duct incidence 30 deg and J=0.75, CL estimates about 3.0, 3.6, 4.2, 4.8, 5.0 at alpha 0, 4, 8, 12, 16 deg | Whole-model coefficient; plot estimate +/-0.3; not ring-only normal force. |
| S4-016 | Simulated ducted-fan VTOL UAV with conventional control surfaces | Active elevator transition; thesis Chapter 6 describes MATLAB/Simulink vehicle simulations | Full PDF part-read. No physical transition or passive-stability test claimed. |
| S4-017 | Five unpowered annular airfoils, D_i/c = 1/3, 2/3, 1, 1.5, 3 | Equal projected area; abstract says lift-curve slope twice that of a same-AR unswept plane airfoil | Abstract verified; required exact per-radian slopes, aerodynamic-centre percent chord and CD0 not yet extracted from scan images. |

### Section 7 completion status (updated)

1. `check.py found\S4.jsonl --quotes` was started after the latest JSONL edits; record its final output before closeout and repair any flagged record.
2. Source rechecks: N025 Fig. 5(b) estimate is localized to PDF p. 25 / printed p. 23; Omar transition/simulation claims checked against the official thesis PDF; Fletcher numeric plots remain explicitly unclaimed pending scan-page image inspection.
3. Search status: **not complete**. The question-level second-attempt ledger is not yet exhaustive; at least S4-Q1/Q2/Q3/Q5/Q7/Q8 retain primary-data gaps. Highest-advance-ratio N025 readings are whole-model CL and only reach alpha 16 deg in the cited series, not isolated normal force through 20 deg. S4-005/S4-006 quarter-chord transfer lacks verified same-condition force/reference-offset inputs. Rear-ring-only finless aircraft evidence remains unverified. Current records: 17.


### Final validation checkpoint (2026-12-31)

- Ran `check.py found\S4.jsonl --quotes` after the final JSONL changes: **17 sources, 0 problems; 35 quotes found, 0 missing, 8 unopened**. The eight unopened web pages are validator access limitations; source excerpts checked directly in downloaded PDFs remain documented in `where` and the round notes.
- S4-016 now records the repository publication year (2024) while preserving the thesis imprint year (2010) in the venue/limits; this follows the date returned by the DOI database rather than silently conflating deposit and thesis dates.
- Section 7 validation item 1 is complete. Items 2?3 remain only partially complete: not all sources/plot values were reopened and verified for the final message, and the question-by-question second-attempt ledger / stop rule is not closed. This is an in-progress checkpoint, not a completed literature search.
