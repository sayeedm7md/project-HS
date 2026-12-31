# S3 search log - Control vanes and servo packaging

Searcher: S3. Work restricted to `C:\Users\mozel\RingResearch`; source records are in `found\S3.jsonl`. Existing IDs S3-001 through S3-005 were preserved; four records were added as S3-006 through S3-009. All text is written as UTF-8.

## Searches and opened sources

Round 2 searches / follow-ups used:
- `ducted fan exit control vane thrust vectoring experiment` - opened Hayta and Kara's MDPI article and its supplementary Tables S1-S7. Extracted the full 80% throttle force table, the full 20% throttle force rows, setup geometry, and resultant-vs-axial distinction (S3-001).
- `NASA ducted-fan control-vane report`, Abrego and Bulaga title / NASA NTRS ID - opened the six-page NASA PDF, including model/test parameters and exit-vane discussion (S3-002).
- Exact title and DOI `10.1016/j.mechatronics.2017.01.001` - opened the ETH Zurich author-hosted PDF (S3-003).
- `ducted fan servo recessed actuator vane stator experimental`; opened Google Patents US8348190B2 and EP2210812A2 and cross-checked the matching servo and stator passages (S3-004; one patent family, counted once).
- Search for DOI `10.3176/proc.2023.2.08` - opened the Estonian Academy journal page and abstract only (S3-005).
- `differential vane vehicle control`; opened US8511602B2 and recorded the actuation disclosure as patent evidence only (S3-006).
- Opened EP2147858B1 and searched `actuator`, `duct portion`, and `control vanes` (S3-007).
- Searched `ducted fan control vane axial position control effectiveness`, `ducted fan vane deflection side force pitching moment thrust loss`, `ducted fan flap stall jet vane deflection`; opened the Virginia Tech repository full thesis by Will Graf (S3-008).
- Searched `Johnson Turbe Georgia Tech modeling flight testing small ducted fan control vanes`; opened the Georgia Tech repository PDF (S3-009).
- Searched `Omar RMIT thesis ducted fan VTOL UAV conventional control surfaces`, `Khoueini control multi-ducted fan UAV thrust vectoring thesis`, `Brynestad NPS ducted fan control vane thesis`, and `Studies of a Ducted Rotor with Exit Vane Controls`. These produced leads but no additional record with extractable, relevant full text in this pass.
- Searched `NACA ducted fan vane control thrust vectoring stator vane experimental` and `Hoerner Fluid-Dynamic Drag surface protuberances fairings`; no verified, directly comparable measured drag source was added.

Opened in this pass: the source documents for S3-001, S3-002, S3-003, S3-004, S3-005, S3-006, S3-007, S3-008, and S3-009. Other candidates remain leads, not findings.

## Round count and selected sources

Round 2 added four useful source records (S3-006 through S3-009). S3-004 is an expanded correction to an existing patent-family record, not a new source. Round 2 therefore does not meet the handbook stop condition: it added at least two useful works, and not every still-open question has received a verified second try. Continue searching; do not call this an exhaustive review.

| ID | Evidence / scale | Contribution | Main limitation |
|---|---|---|---|
| S3-001 | Measured; 70 mm EDF static rig | Four vanes; full axial/normal cells at 80% throttle and 20% throttle; vane geometry, hinge and placement; resultant ratio is distinguished from axial force | No power/current during run, no independent repeat, no no-vane run, stators not isolated |
| S3-002 | Measured; 38-in NASA Ames duct | Exit-vane flap range and geometry; side-force/control context | Much larger scale; nonuniform tip clearance; graph points not transcribed as numeric slopes |
| S3-003 | Measured; 51 mm EDF | Two orthogonal nozzle flaps; neutral thrust and reported force/thrust penalty | Servo on nozzle, not recessed; not a vane-count or wall-recess test |
| S3-004 | Patent disclosure | Servo on/in vane vs external linkage; stator intended to reduce swirl/torque | No proof of built installation or measured performance; US/EP publications one family |
| S3-005 | Abstract only | Tandem EDF platform with pitch/roll servo systems | No vane geometry or measured force table in accessible abstract |
| S3-006 | Patent disclosure | Individual vane actuation and external linkage alternatives | No measured force, package envelope, recess depth or drag |
| S3-007 | Patent disclosure | Actuators attached to vanes on frame | No measured performance or wall-recess dimensions |
| S3-008 | Measured; large ducted-fan UAV model | Trim capability, large required vane deflections at some speeds, observed asymmetric separation with stators | Not a small EDF force-per-degree table; no isolated stator comparison recorded |
| S3-009 | Physical aircraft / flight-control paper; 11-in duct | Six radial exit vanes immersed in outflow and moving together for axial rotation | Not an isolated vane force/thrust experiment; chord/span not established in the recorded passage |

## Coverage, gaps, and stop status

The set now contains nine source records. It remains below the project's preferred 20-35 target; that target is not a stop rule and records are not padded to reach it. Best direct quantitative coverage is S3-Q3 to S3-Q5 (S3-001, S3-002 and S3-003), with useful separation/trim context from S3-008. S3-Q6 has contextual evidence but no isolated stator-on/off comparison.

Still open:
- **S3-Q1/Q2:** controlled vane-count, chord/span and axial/radial-position comparisons.
- **S3-Q3:** comparable force/moment-per-degree slopes with stated moment origin and matched rotor speed or baseline thrust.
- **S3-Q4:** matched no-vane, neutral-vane and deflected-vane comparisons at equal power or otherwise controlled operating point.
- **S3-Q6:** isolated stator-on/off swirl recovery, control-effectiveness and loss measurements.
- **S3-Q7:** a verified example of an actuator wholly recessed in the duct wall, with wall thickness/recess/envelope. Patents describe vane-mounted or external linkages, not a verified wall-recessed package.
- **S3-Q8:** measured drag or flow penalty from an external fairing, servo bulge, exposed linkage or recess opening.

The MDPI experiment is a static hobby-EDF test. It reports 30 samples per setpoint from one continuous run, not independent repeats, and no repeated setpoint. Battery voltage/current were not measured during the test. It also reports some low-throttle axial-channel artefacts. The NASA 38-in test is much larger and reports nonuniform tip clearance. The Flying Platform has nozzle-mounted servos, not a recessed-wall installation. Patent text remains explicitly separated from measured evidence.

## Validation

Ran `tools\check.py found\S3.jsonl --quotes`: **9 sources, 0 with structural/quote problems; 20 quotes found, 0 missing, 0 unopened.** The supplementary PDF was extracted from MDPI's official supplementary-material endpoint and read locally for Tables S1-S7. Source validation is not a claim that all S3 questions or named leads are resolved. Stop criteria are not met; continue round 2 follow-up.

## Round 2 follow-up (continued)

Additional searches and directly opened sources:
- `A Ducted Fan UAV for Safe Aerial Grabbing and Transfer of Multiple Loads Using Electromagnets`; opened arXiv HTML version 2409.15822v1. Added S3-010: the Ductopus prototype uses four KST X08H servos fixed on the base with rotatable control surfaces. Its near-hover bench test ran both motors at equal rotational speed, deflected a servo pair, and reports about 0.12 N m maximum control-vane moment (Sec. VI-A.1, after Fig. 9). This is an explicit maximum, not a per-degree derivative. The report does not state the duct diameter in the cited configuration passage.
- `KST X10 V8.0 manufacturer product page dimensions torque weight`; opened the KST product page. Added S3-011 as a manufacturer claim: stated envelope 30 × 10 × 35.5 mm ±0.2 mm, mass 28 g ±10%, torque 9.5 kgf·cm at 7.4 V. This is packaging reference only, not a duct-wall installation.
- `Hitec D131MW manufacturer specifications dimensions torque weight`; opened Hitec's product page. Added S3-012 as a manufacturer claim: 22.0 × 8.5 × 23.2 mm, 9.8 g, and 2.9 kgf·cm at 7.4 V. This is a low-profile package reference only; it does not establish installation or aerodynamic penalty.
- Reopened the MDPI S3-001 page and verified its stated geometry, 80% throttle force trend, one-run sampling description, and lack of repeated force runs. Reopened the arXiv HTML to verify S3-010's setup and moment passage.

The existing S3 JSONL and log contain valid UTF-8: direct checks found zero replacement characters and zero literal question marks in either file. No blind encoding substitutions were made. Some Windows terminal renderings in older output displayed glyphs incorrectly, but the file bytes and JSON parse are valid.

## Updated comparison additions

| ID | Evidence / scale | Contribution | Main limitation |
|---|---|---|---|
| S3-010 | Measured; Ductopus coaxial ducted-fan prototype | Four base-mounted KST X08H servos drive rotatable surfaces; near-hover bench test reports about 0.12 N m maximum vane moment | No measured moment-per-degree curve or vane geometry in the recorded passage; not a recessed wall actuator |
| S3-011 | Manufacturer claim; KST X10 V8.0 | 30 × 10 × 35.5 mm ±0.2 mm; 28 g ±10%; stated torque by voltage | Not independent or installed evidence; no duct recess or drag data |
| S3-012 | Manufacturer claim; Hitec D131MW | 22.0 × 8.5 × 23.2 mm; 9.8 g; 2.9 kgf·cm at 7.4 V | Not independent or installed evidence; no duct recess or drag data |

Round 2 has now added seven useful source records total (S3-006 through S3-012); the existing S3-004 record was expanded without recounting the patent family. The pass is still not complete under the handbook rule: several question IDs lack verified second searches, and this addition count does not establish that every open question has been checked twice. Do not claim exhaustive coverage.

## Current status and remaining gaps

There are **12 source records**. The strongest quantitative vane evidence remains S3-001, S3-002, S3-003, and S3-010; S3-008 adds trim/separation context. S3-011 and S3-012 provide only actuator-envelope claims. S3-Q7 remains unanswered as phrased: no opened source verifies an actuator wholly recessed in a duct wall or gives duct-wall thickness/recess depth. S3-Q8 remains unanswered: no measured drag/flow penalty for an external fairing, servo bulge, linkage, or recess opening was verified. S3-Q1/Q2 still lack controlled count/geometry/station comparisons; S3-Q3/Q4 lack a common matched-condition dataset; S3-Q6 lacks an isolated stator-on/off test. Continue round 2, including alternative repositories/collections and another search route for each open question.

Validation rerun after additions: `tools\check.py found\S3.jsonl --quotes` reports **12 sources, 0 structural/quote problems; 24 quotes found, 0 missing, 0 unopened**. No encoding repair was needed; the earlier UTF-8/degree-sign warning was not confirmed in the current file bytes.

## NASA exit-cascade source added

- Searched `NASA TN D-1688 exit vane cascade ducted fan thrust vectoring`; opened the public Internet Archive PDF for NASA TN D-1688 (Mort and Yaggy, 1964), including PDF pp. 5, 7, 9 and 10. Added S3-013. It is a useful controlled study of three exit-vane cascade arrangements on the same 4-ft fan: a 45° cascade at vane chord/gap 1.66, a 0° cascade at 1.66, and a 0° cascade at 0.83 (the last removes every other vane and leaves three). At zero freestream, the report compares vane-on to vane-off performance at matched fan rpm. Neutral vanes increased both resultant force and input power. Deflection effects depend on cascade: the 0°/1.66 arrangement showed little or no resultant reduction through 40° vane deflection (about 30° effective turning), followed by large losses; power decreased slightly with the 45° cascade but increased markedly for both 0° cascades. The report says figure-of-merit ratio loss stays below 10% through about 20° effective turn. No plot-derived slope is included.
- The source confirms why “neutral vane loss” and “additional deflection loss” must be treated separately. It is much larger than the small-EDF sources and uses its own reported FM ratio; do not merge it numerically with an unrelated efficiency definition.

The count is now **13 records**. Round 2 has added eight useful records overall (S3-006 through S3-013); S3-004 remains an expanded existing patent-family record. The stop rule remains unmet because S3-Q1/Q2/Q3/Q4/Q6/Q7/Q8 still require additional source-route coverage or specific missing evidence. In particular, the new NASA study strengthens the Q1/Q3/Q4/Q5 evidence but does not verify an actuator recessed wholly in a duct wall or quantify servo/fairing/recess drag.

Latest validation: `tools\check.py found\S3.jsonl --quotes` reports **13 sources, 0 structural/quote problems; 28 quotes found, 0 missing, 0 unopened**. All values in the NASA entry are either explicitly stated in the cited prose or labelled as a derived 4-ft-to-mm conversion in `limits`.

| S3-013 | Measured; NASA Ames 4-ft fan | Three exit-cascade configurations; neutral vanes increased force and power at matched rpm; large deflection penalties depended on cascade | Large-scale; scanned plots not digitized here; no numerical force-per-degree slope extracted |


## Round 2 targeted follow-up: named theses, actuator packaging, drag, and Graf plots

Search routes and disposition (snippets remain leads; blocked items are not recorded as read):
- **NPS Brynestad / DTIC AD-A252730:** searched the exact NPS thesis title and handle `10945/38545`, then separately searched the DTIC report number and vane/stator terms. Calhoun opened only an 8-character scan; DTIC returned 403. A related Calhoun record `10945/26948` and a repository publication page were also opened but likewise exposed only an 8-character scan. No vane-only finding verified; no record added.
- **Omar RMIT:** searched the item ID and file ID, then queried the official Figshare API (`27576804`). API confirms Zamri Omar, thesis title, and `Omar.pdf` file `50744949`; the official file download returned 403 in this session. The thesis body was not read, so no vane result added. Stability passages remain out of S3 scope.
- **Penn State ETDA:** searched the exact `/files/final_submissions/390` route and vane terms, then opened the target route with `read.py`; it was inaccessible/reset. Search surfaced ETDA 2082 as a different work, not substituted for target 390. No record added.
- **UPM Khoueini:** searched `oa.upm.es/83206` and the title/author separately. Official landing page opened as 1,083 characters but did not expose the thesis PDF/body; the related UPM paper URL is a different work. No vane claim promoted from snippets; no record added.
- **Recessed actuator / fairing drag:** searched patent and repository terms for embedded servo, duct-wall recess, and actuator packaging, then separately searched Hoerner protuberance/fairing drag and NACA/NASA wall-protuberance tests. Patents S3-004/006/007 remain disclosure-only. No opened test provided a matched drag coefficient, reference area, and protrusion height relative to boundary-layer thickness; S3-Q7/Q8 remain open.
- **Graf:** fetched the Virginia Tech repository bitstream and visually inspected PDF pages 64–70. Figure 4-36 on PDF p. 67 (printed p. 55) gives trim-vane angle versus angle of attack at 30 ft/s. Added clean/revised-lip series readings to S3-008 as `plot estimate` (about ±1°); these are angle-of-attack points, not crosswind-speed values. Figures 4-32–4-35 show auxiliary-device pitching moment, lift, center-of-pressure and drag, but their exact values were not digitized.
- **S3-013 check:** visually inspected NASA TN D-1688 PDF pp. 7, 9, and 10 (printed pp. 3, 5, and 6). Confirmed the three configurations and corrected the third configuration’s deflection wording; the scanned prose says 50° vane deflection/about 18° effective turn, while its footnote discusses the 20° effective-turn boundary. No coefficient values were estimated from unseen OCR.
- **S3-011/012 encoding:** reopened KST and Hitec manufacturer specification pages. Replaced literal `?` substitutions with verified multiplication, ±, and torque units. These remain manufacturer claims, not measured installations.

## Requested evidence comparison

Blank cells mean the opened source did not establish that quantity. Graf values are explicitly plot estimates. Force and thrust columns retain each source’s own reported quantity; unlike rigs and normalizations are not numerically pooled.

| Source | Vane chord / duct diameter | Distance behind rotor | Angle | Side force / thrust | Thrust loss | Stall angle | Page |
|---|---|---|---|---|---|---|---|
| S3-001 | 81.2 mm / 70 mm EDF exit diameter; chord 1.16D | Pivot 4.8 mm aft of rotor rear face; vane LE at end of 40 mm transition | 0–25° command | Normal component 36.2 g at 0°, peak 158.8 g at 20°, 154.9 g at 25°; 80% throttle | Axial −31.0% at 20°, −43.0% at 25° vs 0° | Normal force falls 20°→25°; no formal stall criterion | Article Sec. 2.1, Table 2, Table 5 |
| S3-002 | Table I geometry; source record does not yet transcribe chord/D |  | Flap ±40° in 10° steps | Side-force coefficient plotted, no point estimate retained |  |  | PDF pp. 3, 5 |
| S3-003 |  | Outlet-nozzle flaps; rotor distance not stated in recorded passage | Full inclination; exact angle not retained | Up to 3 N and 1.5 N horizontal thrust by flap | About 2 N total-thrust reduction at full inclination |  | PDF p. 3 |
| S3-008 Graf |  |  | plot estimate: trim δ about 7.5° to 13.9° across α −50° to −20° for clean/revised lip at 30 ft/s | Pitch moment plotted; not numeric in this row |  | Tuft separation observed around  +15° to +20° and −25° to −30° with stators | PDF pp. 56, 60, 67 (printed pp. 44, 45, 55) |
| S3-010 |  |  | Maximum moment reported; angle not given in cited passage | About 0.12 N·m maximum vane moment |  |  | Sec. VI-A.1 after Fig. 9 |
| S3-013 | Same vane design; cascade c/g 1.66 or 0.83; fan/duct 4 ft | Exit cascade; axial station not numerically specified | 45° cascade tested to 100° vane deflection; 0°/1.66 little loss through 40°; 0°/0.83 tested through 50° | Resultant force ratio curves; prose describes direction, no numeric values transcribed | Neutral vanes raised power and resultant force at matched rpm; deflection loss cascade-dependent | No formal stall criterion; force behavior changes at larger deflection | PDF pp. 7, 9–10 (printed pp. 3, 5–6) |

## Section 7 completion check

`check.py --quotes` was rerun after the corrected records and Graf plot estimate. The section-7 source/quote audit is complete for the records currently present; the research **stop condition is not met**. S3-Q1/Q2/Q3/Q4/Q6/Q7/Q8 retain specific evidence gaps; target thesis body content for Brynestad, Omar, Penn State 390, and UPM 83206 was not verified, and the fairing/recess drag dataset was not found. Do not describe the literature search as exhaustive.
