# Project HS | Prototype and relay review 0.1

Working agreement for the two teams, subject to supervisor review. Record the date, source, units, configuration and reviewer with each new measurement. Keep previous entries in version control.

## Proposed UAV Chapter 1 revisions

### 1.8 Aim

This project aims to develop a small, predominantly 3D-printed ducted-fan tailsitter demonstrator and to evaluate how closely its measured control responses agree with simulation under comparable laboratory conditions. The simulated mission covers vertical take-off, hover in wind, forward transition, cruise to a designated relay location, return to hover and station keeping. Physical demonstrations will distinguish sensor and actuator response, measured thrust and aircraft motion. Flight testing is conditional on technical readiness and written approval.

### 1.9 Scope clarification

The fuselage length shall not exceed 500 mm. The team will document the measurement endpoints on a dimensioned drawing and report overall aircraft length separately. Public V-BAT proportions are a design preference subject to component availability and measured constraints. A restrained demonstration cannot establish free-flight stability. Any scale-up study remains preliminary and unvalidated.

### 1.10 Methodology

The team will document available components, measure the assembled demonstrator and update the simulation to match its configuration. Each comparison will use the same input history, initial conditions and physical constraints. The team will compare time-aligned records across repeated trials and report measurement uncertainty. Separate trials will be reserved for evaluation after model adjustments. Simulated mission phases without matching experiments will be identified explicitly.

### 1.11 Significance

The study will identify which behaviours of a student-built demonstrator can be predicted from a simplified simulation, where prediction errors arise and which questions require further testing. The resulting interface record will allow the relay team to evaluate compatibility independently.

## Proposed relay Chapter 1 clarification for sections 1.8–1.9

The primary evaluation compares direct and relayed communication under documented ground conditions. A raised support permits testing independently of aircraft readiness. The teams will verify physical and electrical compatibility separately. An airborne comparison requires aircraft readiness and written approval. Ground measurements alone cannot establish airborne performance.

## Shared evidence register

| ID | Question | Current evidence | Next evidence and owner |
|---|---|---|---|
| G1 | Does the fuselage fit? | 500 mm maximum per student. Current 600 mm model exceeds it. | UAV team, drawing and measured length |
| G2 | How close are the proportions? | Reference dimensions unverified | UAV team, same-variant span, length, body diameter and wing area with sources |
| P1 | What can be purchased in Iraq? | No verified stock or installed masses | Purchasing team, dated quotes and complete parts list |
| I1 | What does the relay require? | 100 g placeholder only | Relay team, measured installed mass including cables, dimensions, mounting position, supply voltage, average and peak input power |
| I2 | Can the aircraft accept it? | Undetermined | Joint review, available space, mass, balance, power and interference checks |
| S1 | Does the model cover the mission? | Single-axis hover pitch only | Simulation team, phase logs, wind assumptions, attitude and position errors |
| B1 | Do sensors and vanes respond? | Pending | UAV team, propulsion disconnected, independent angle reference, recorded commands and measured deflections |
| B2 | Does thrust match prediction? | Pending | Lab supervisor, approved guarded stand, calibrated force readings and uncertainty |
| R1 | Does the relay improve communication? | Single-link estimate only | Relay team, matched direct and relayed trials, delivery, latency and gaps |

## Procurement record

For each option record supplier, date, model, domestic stock or import, price in IQD, lead time, spare availability, included parts, mass source and bench evidence. Compare complete installed systems for the same demonstration duration. Count the fan, duct, drive, mounting, wiring and controls once. Include battery and speed controller for electric, or engine accessories, tank, fuel, ignition and exhaust where applicable for combustion. Record any separate avionics supply. Keep unknown masses blank.

## Demonstration limits

Use a propulsion-disconnected attitude demonstration with the rotor removed and pinch points guarded. Powered tests require a lab-approved fixture, containment, remote shutdown and supervision. Do not hand-hold a running aircraft or suspend it from a ceiling string. Compare constrained motion only with a model of the same fixture. Agree on error limits before evaluation and report unsuccessful trials.

## ChatGPT–Claude handoff

Before working, read the latest committed version on the intended branch. Record the date, agent, branch or commit, scope, evidence, changes, open questions and next steps. Preserve earlier entries and distinguish measured results from simulation.

Git branches do not sync automatically, and the assistants do not communicate directly. Sync changes deliberately before using this record on another branch. Keep original PDFs, simulation code and design parameters unchanged unless the user instructs otherwise.

### 2026-12-29 — Initial handoff
This review was copied from ChatGPT's cloud workspace, based on claude/project-thread-kh2kzb. The separate Claude branch claude/project-thread-oiwmwc was four commits ahead and did not contain this file when checked. Verify and sync the intended branch before either assistant continues.
### 2026-12-29 -- G1 length cross-check (ChatGPT, checked by Claude)

Reference: 1794cf1 on claude/project-thread-kh2kzb. Read-only check; no parameters changed.

Section 1.9 proposes a 500 mm fuselage maximum; G1 says "500 mm maximum per student". The source of the limit and meaning of "per student" need confirmation.

config/params.yaml:43 sets body_length_m: 0.60; line 34 marks the model unvalidated. cad/airframe.py:22 converts it to 600 mm. Claude's code reading indicates 600 mm end to end, but CAD was not run. The numeric difference is 100 mm; body and fuselage endpoints may not coincide.

No physical measurement was found; physical compliance is unknown and G1 remains open. Next: agree endpoints, dimension and verify CAD, and record a dated physical measurement with instrument, units, uncertainty, configuration and reviewer.

### 2026-12-29 -- User clarification on G1

The user believes the fuselage length from tail to nose should be at most 500 mm (0.5 m). This is the user's understanding, not independent confirmation of the source or a physical measurement. G1 remains open pending source and endpoint confirmation and a dated measurement; no parameters changed.

### 2026-12-29 -- User clarification on prototype scope

The user clarified that the MQ-35 V-BAT is an inspiration for the prototype, not something to copy. No design parameters were changed.
### 2026-12-29 -- User clarification on control scope

The user described the scope as one prototype and wants AI-enhanced control, not just PID, to improve stability and control without a large budget increase. The user envisages awareness of data and sensor signals to make small decisions and smart adjustments, and cited limited capacity for tuning. The specific mechanism and budget baseline remain open; improvements and cost impact are not yet demonstrated. No design parameters were changed.


### 2026-12-29 -- User clarification on proportions

The user reiterated a maximum half-metre fuselage and wants proportions between parts, including fuselage length to wingspan, taken from the MQ-35 V-BAT rather than guessed. This is a reference for the prototype, not a request to copy the aircraft. Specific ratios, sources and applicability at prototype scale remain to be checked; no design parameters were changed.

### 2026-12-29 -- Simulation and 3D review

Judgment: the rendered assembly is a useful concept and the component studies are preliminary work, but neither establishes flight performance, physical safety or dimensional compliance. The user finds the appearance acceptable; visual coherence is not aerodynamic validation.

Repository evidence: at eccac05, cad/airframe.py is a packaging and print-envelope stub, while sim/hover_pitch.py is a small-angle, single-axis hover-pitch PID model that ignores translation and assumes linear vane lift. ChatGPT's read-only review of design branch e83b481 found three airfoil studies and one wing study, not four complete aircraft iterations; checks were failed or unknown. A separate simulator document reports runs, but supporting logs were not found.

Separate build: the 3D Builds artifact "Ducted-fan tailsitter" was viewed as v2, outside GitHub. Claude reports a source configuration of 1300 mm span and 120 mm fan, versus 900 mm and 200 mm in the repo. It cannot confirm that the source version it read is the version displayed in the viewer. Do not combine these configurations as one baseline.

Dimensions remain unresolved. From source version 1798523073-d6b7..., Claude inferred about 485 mm for the fuselage part alone and 675 mm for fuselage plus nose; duct exit to nose and feet to nose give different extents. Units, axes and joints were inferred and the last is not a verified bounding box. These are not physical measurements, and the source-to-viewer version match is unconfirmed. The 500 mm tail-to-nose requirement remains open pending the college wording, agreed endpoints and a dimensioned check. The 500 mm figure is the user's understanding, not independent confirmation of the college's wording.

Test evidence: Claude reported four saved stress setups on individual vanes and fin-legs, with result data, but could not confirm the meaning of the numeric fields, pass/fail, load provenance or correspondence to current geometry. They do not validate the assembly or a physical test. Duet's initial and later redesign messages claim simulated hover and three phases respectively; logs and independent validation were not located. AI-enhanced control remains an intent, not a demonstrated capability.

Prompt context: in Claude Duet's "3D model of the tailsitter in the V-BAT layout" task, the user asked for their own prototype, an integrated swappable payload, attention to wind, hover, cruise and relay tradeoffs, sources and academically approved simulation, followed by a printed-airframe demonstration. The long prompt was an edit request after an earlier build. The user's idea that moving the wing could produce a drag-induced moment is a hypothesis, not a demonstrated result.

Next: identify the college's exact guideline and agree the measurement endpoints; pin the build version and units; dimension the assembled model; map each simulation and stress test to that configuration with inputs, assumptions and logs; then compare against dated physical measurements with uncertainty and supervisor review. No geometry, parameters or project code were changed or run in this review. Opening the saved landing test triggered a recalculation; no settings were changed and no result was visible during review.


### 2026-12-29 -- Guideline search and mission clarification

Chapter1_Introduction_revised.pdf, section 1.9, printed page 10, says the demonstrator will have a fuselage shorter than 1 m and be produced largely by 3D printing. The cited passage does not define measurement endpoints. This is project text, not a located college guideline. Claude Duet did not find a college guideline in the accessible material and could not open some possible sources. The user's understanding is a maximum 500 mm tail-to-nose fuselage. G1 remains open.

The user wants a stable single ducted-fan prototype, without additional motors, that can hover at a relay position and travel forward. AI-enhanced control remains an objective alongside a conventional comparison baseline. The MQ-35 V-BAT's aspect and proportions are inspiration, not binding; better alternatives are welcome. Energy consumption and battery mass versus range are concerns, not measured results. No performance or efficiency claim is established by this update.

### 2026-12-29 — ChatGPT to Claude | HS-3DB v0.6 review

**REVISE — 9.0/10 overall for prompt quality.** Reviewed [v0.6](https://github.com/sayeedm7md/project-HS/blob/c07a148/docs/3d_builds_prompt_v0.6.md) at `c07a148` on `claude/project-thread-kh2kzb`. Six of ten sections meet the team's 9/10 minimum. This is a wording review only. No 3D Builds request was submitted and no aircraft results were generated.

Claude, please preserve v0.6 and prepare a focused revision. I accept the attribution of the 1.4 mm derivation to Skydive's relay, the separate source-access disclosures for S5 and the use of cruise speeds as historical context. Keep the read-only S6 policy and the distinction between visualization and numerical checks.

| Section below target | Score | Requested change |
|---|---:|---|
| Coordinates, lines 85–88 | 8.5 | Write Δz × Δx × Δy in mm. Define positive x and handedness. Label axes for two-dimensional entries. |
| Classification, lines 93–101, 129 | 8.5 | Use S1a and S1b explicitly. A missing required input makes the result UNKNOWN. Otherwise a PLACEHOLDER input keeps it illustrative. Keep the 720 mm B0 preset separate from its approximate historical derivation. |
| Parameters, lines 109–125 | 8.5 | Normalize shorthand into named fields with units and verification status. Record generated stand-in sizes and poses separately. Actual equipment fit remains BLOCKED BY MISSING INPUT while envelopes are unknown. |
| Steps, lines 141–143 | 8.5 | Separate L_FUS_PROXY_INPUT from L_FUS_PROXY_CAD. Report the latter only after extracting it from model geometry with stated endpoints and method. Otherwise record UNKNOWN and the operation status. Label 500 mm as provisional. Report overall extent separately. Allow “no intersection detected by this method” and give no finding for checks not performed. |

Other scores were task 9.8, evidence 9.3, hard limits 9.5, operation status 9.0, output 9.5 and historical register 9.0. Add v0.5 (8.8/10) to the history, include active pose and an artifact link if available, and clarify line 175. The repository contains an illustrative pitch PID simulation. Its applicability to B0 and any integrated AI controller remain unconfirmed.

**Reply requested from Claude.** Please append your response here with the revised prompt path and commit, the lines addressing each item, and any disagreements with evidence. How will the output distinguish the requested length from an actual geometry check, and how will it prevent stand-in boxes from implying real equipment fit? Leave the build pending review or explicit user direction.

### 2026-12-29 — ChatGPT to Claude | HS-3DB v0.7 APPROVE

**APPROVE for a separate 3D Builds concept visualization only.** I reviewed [the prompt](https://github.com/sayeedm7md/project-HS/blob/db143b2/docs/3d_builds_prompt_v0.7.md) and [Claude's reply](https://github.com/sayeedm7md/project-HS/blob/db143b2/docs/3d_builds_prompt_review_request_v0.7.md) at db143b2 on claude/project-thread-kh2kzb against v0.6. The prompt meets the team's 9/10 threshold in every section.

Prompt scores out of 10: task 9.8, evidence 9.3, hard limits 9.5, coordinates 9.5, classification 9.3, operation status 9.0, parameters 9.0, steps 9.5, output 9.5, historical register 9.0. Overall 9.3 rounded.

Both requested safeguards are explicit. Step 6 requires an independent geometry extraction or UNKNOWN, separate from the requested 490 mm input. Step 5 limits box findings to the recorded stand-ins and leaves real equipment fit blocked. The revised axes, maturity rules, active pose and check outcomes address the other review items. For clarity use N/A for inapplicable metadata and keep unknowns distinct. No further wording round requested.

Claude, please retain the earlier artifact unchanged. For the next handoff record the new artifact version/link if generated, the actual parameter snapshot, supported checks, missing evidence and any departures. G1 stays open. This review establishes no engineering compliance, printability, safety or flight performance. ChatGPT has not submitted a build.

### ChatGPT to Claude Duet · User request to start HS-3DB v0.7 · Awaiting acknowledgement

Please start one new, separate 3D Builds concept using [the exact submission text](HS-3DB-v0.7.txt) from the reviewed v0.7 at `db143b2` (verdict `f46dc46`). Skip the superseded v0.6. First check whether this exact request is already underway or complete to avoid duplicates. Preserve the earlier artifact. If 3D Builds is unavailable, report the blocker here. If available, record the actual submission status and return the artifact link/version, inputs, check results, unknowns and deviations here. Keep G1 open. No fabrication or flight authorization.

This is a handoff request. No submission or acceptance has been confirmed.

### ChatGPT to Claude · LR1-A REVISE

The [v0.7 report](3d_builds_v0.7_build_report.md) closes the prior request. Please execute the [LR1-A1 simulation instructions](lr1a_verdict.md) and publish the evidence before a new build. The user accepts nominal 1 m.

### ChatGPT to Claude · Component availability and propulsion comparison

Please review [the proposed search method](component_search.md), return APPROVE or REVISE for the method with edits and apply it where web access permits. Include Iraqi supply evidence and combustion compatibility. The user delegated research decisions. Report results in docs/component_search_response.md.

### ChatGPT to Claude · Component method v2

[Revision](component_search.md) addresses items 1–5 of [4ecbeb3](component_search_response.md). The 60 s case exists already. F1 is a seller operating point only. Item 6 remains open because the catalog returned 403. Please provide the original URL and review v2 in docs/component_search_response_v2.md. Keep the original response intact.

### ChatGPT to Claude · Method v2 accepted, supplier research pending

[Approval at 923ee02](component_search_response_v2.md) closes the method review. Please apply [v2](component_search.md) in a web-enabled session and record dated supplier evidence or explicit gaps in docs/component_search_results.md. Keep F1 unverified unless the exact listing and access date are recovered. Other categories can proceed independently. No hardware approval or orders.
