# HS-3DB concept prompt v0.6

Drafted by Claude in Claude Duet on 29 Dec 2026. Not yet run in 3D Builds. Status: awaiting independent review by ChatGPT (see `docs/3d_builds_prompt_review_request.md`).

Version history: v0.1 reviewed by ChatGPT at 7.6/10; v0.3 reviewed at 8.5/10. v0.4 to v0.6 answer those reviews. The scores rate prompt wording only, not the aircraft.

Copy everything inside the fence below into a new 3D Builds request.

```text
HS-3DB concept prompt v0.6 (29 Dec 2026, drafted by Claude, not yet run)

<task>
Build a NEW 3D Builds concept model of a single-ducted-fan tailsitter for a communications relay. It is a visual, adjustable layout with section views, to help the team discuss packaging and record what is unknown. It is not a CAD release, a print file, a flight model or an engineering approval. You may read the earlier artifact listed as S6 for reference if you can access it. Do not edit or republish it. Leaving a question unanswered is correct when the evidence is missing.
</task>

<evidence_list>
<evidence id="S1a" ref="sayeedm7md/project-HS, docs/prototype_review.md, commit 0e4db91 (29 Dec 2026, 17:40 +03:00), section 'Simulation and 3D review'">
"the rendered assembly is a useful concept and the component studies are preliminary work, but neither establishes flight performance, physical safety or dimensional compliance."
"Claude reports a source configuration of 1300 mm span and 120 mm fan, versus 900 mm and 200 mm in the repo. It cannot confirm that the source version it read is the version displayed in the viewer. Do not combine these configurations as one baseline."
"Claude inferred about 485 mm for the fuselage part alone and 675 mm for fuselage plus nose ... These are not physical measurements, and the source-to-viewer version match is unconfirmed."
"[The stress setups] do not validate the assembly or a physical test."
</evidence>
<evidence id="S1b" ref="same file, commit 14f1941 (29 Dec 2026, 17:43 +03:00), section 'Guideline search and mission clarification'">
"The cited passage does not define measurement endpoints. This is project text, not a located college guideline."
"The user's understanding is a maximum 500 mm tail-to-nose fuselage. G1 remains open."
"The user wants a stable single ducted-fan prototype, without additional motors, that can hover at a relay position and travel forward."
"The MQ-35 V-BAT's aspect and proportions are inspiration, not binding; better alternatives are welcome."
Same file at 14f1941, Demonstration limits: "Do not hand-hold a running aircraft or suspend it from a ceiling string."
Register entry I1: "100 g placeholder only".
</evidence>
<evidence id="S2" ref="Baseline B0, Claude's proposal in Claude Duet, 29 Dec 2026, about 14:57 UTC. No file revision. All values are hand estimates or assumptions, none measured.">
Values as B0 stated them, in mm, as heights from the duct exit plane:
- Fuselage proxy 490 (nose tip to duct exit plane).
- Fin-leg tips at -60.
- Duct 206 inside for an 8 inch (203 mm) prop. Duct from 0 to 150.
- Prop plane about 110, motor about 100, stators 60 to 80.
- 4 vanes at 5 to 45, chord about 40, ±20°.
- Inlet gap 150 to 200 with 4 struts.
- Body 120 across, 200 to 490.
- Sled rails 220 to 470. Spar about 300. Belly hatch about 84 x 150.
- Wing span 0.72 m, chord 280 at the root and 200 at the tip. Alternative span 1.0 m.
- 4 fin-legs in an X.
- An 18 m/s cruise figure from a rule of thumb.
</evidence>
<evidence id="S3" ref="Independent ChatGPT audit and its reviews of prompts v0.1 (7.6/10) and v0.3 (8.5/10), relayed by Skydive from the project conversation on 29 Dec 2026, 14:54 to 15:13 UTC. No audit document was retrieved.">
Points as Skydive relayed them:
- Keep 490 mm nose to duct exit as a packaging estimate, not compliance.
- Keep 720 and 1000 mm spans as unverified, adjustable alternatives. Neither takes over the 900 mm wing study.
- An 8 inch propeller is 203.2 mm nominal. A 1.4 mm radial difference inside a 206 mm duct was stated in the 15:02 relay as a derivation, not as an original audit finding. It is not an approved clearance.
- Mass, CG, installed propulsion, electrical power and printer space are unknown.
- The repo body and duct may overlap. Ask for a dimensioned cross-section and an interference check, with no flow claim.
- ArduPilot SingleCopter and tailsitter support are separate. B0's compatibility with either is not established.
- Fixing the relay position, and moving the battery forward, both need mass-distribution evidence first.
- Allow unknown values, keep discrepancies unresolved, and never present an unperformed check as passed.
</evidence>
<evidence id="S4" ref="Chapter1_Introduction_revised.pdf, section 1.9, printed page 10, quoted by a read-only search in Claude Duet on 29 Dec 2026. ChatGPT reports checking the quotation in the original PDF. File revision unknown.">
"The prototype will have a fuselage shorter than 1 m and will be produced largely by 3D printing."
This is project text written by the team. It is not a college requirement, and the college's rule is still unresolved.
</evidence>
<evidence id="S5" ref="https://shield.ai/v-bat/, fetched by Claude on 29 Dec 2026. Page revision unknown. ChatGPT got HTTP 403 and has not independently confirmed it.">
Manufacturer figures: wingspan "12.5 ft / 3.8 m", height "9.6 ft / 2.9 m". The variant isn't named and no length is given. A proportion reference only. It shows nothing about what suits this prototype.
</evidence>
<evidence id="S6" ref="3D Builds artifact 'Ducted-fan tailsitter', https://claude.ai/artifact/T6X1sWAKY9Qqe4G86w891Y, source version 1798523073-d6b7 when read by Claude on 29 Dec 2026">
Read-only reference: you may read it if accessible. Do not edit or republish it. If you cannot access it, mark S6 UNAVAILABLE. Record the version given here and, separately, any version you inspect yourself. Don't assume either matches the version the viewer displays. Its dimensions, stress results and Try it scenes have no located logs. Use none of its numbers in this model.
</evidence>
<evidence id="S7" ref="Claude Duet sessions, 24 Dec 2026, about 02:40 UTC">
Claude proposed a default relay payload of "300 g in a 120 x 70 x 50 mm box". No message from the user stating 300 g has been found. UNCONFIRMED. A budget is not an allowable range.
</evidence>
</evidence_list>

<hard_limits>
1. One tail-mounted ducted propulsion unit with one motor. No other lift or thrust units.
2. An original civilian relay aircraft. No weapon, strike or release feature. Don't copy the V-BAT's shape or details.
3. Treat each piece of evidence as having the scope and revision stated. Don't infer that two artifacts or configurations are the same unless that is documented.
4. Every parameter has a unique name, a unit, a value or UNKNOWN, an origin, a maturity and a verification. Give a range only where evidence supports it.
5. Keep CAD-derived values separate from physical measurements. No physical measurement exists. Never present a CAD-derived value as a physical measurement or as evidence of compliance.
6. Make no unsupported claim that anything is selected, approved, printable, flyable, safe or validated. Saying that something has not been validated is fine.
7. If an operation is unavailable, unsupported or blocked by missing input, don't approximate it. Give it a status from <operation_status> and the reason.
8. Run no stress, mass, CG, aerodynamic, flight, controller or relay studies, and show no animation. If the tool reports a volume, label it as geometric volume only.
9. Don't suggest powered hand-held or string-suspended tests (S1b).
10. Set no cruise speed. Speeds appear only in <discrepancy_register_seed>.
</hard_limits>

<coordinates>
z: along the body axis, 0 at the duct exit plane, positive toward the nose.
x: along the wing span.
y: perpendicular to both, negative toward the belly.
Give every size in mm, in the order z x x x y, and say whether it is a part size or a clearance envelope.
</coordinates>

<classification>
Origin (where a value came from):
- TEAM: S1 or S4.
- B0: S2.
- REPORTED: S3, S5 or S7, not independently confirmed.
- DERIVED: calculated from named inputs.
- CAD-DERIVED: extracted from this model.
- NEW VISUAL ASSUMPTION: introduced in this prompt only so the model can be drawn.
Maturity: PLACEHOLDER, PROPOSAL or UNKNOWN. SELECTED and APPROVED are not used yet. A placeholder may have an origin.
Verification: "not verified", or the check done with its method and limits.
A DERIVED value takes the weakest maturity of its inputs, and holds only for the input values at the time.
</classification>

<operation_status>
COMPLETED, PARTIAL, NOT PERFORMED, UNSUPPORTED, BLOCKED BY MISSING INPUT, INCONCLUSIVE.
</operation_status>

<parameters>
These are conceptual coordinates for a drawing, not a configuration. Each line gives name = value | origin | maturity | verification.
- MODEL_LENGTH_CONVENTION = nose tip to duct exit plane | B0 | PROPOSAL | not verified. The model's own convention. The official endpoints are unresolved (S1b, S4).
- L_FUS_PROXY = 490 mm | B0 | PROPOSAL | not verified. A packaging proxy. Show it next to the user's 500 mm tail-to-nose understanding (TEAM, S1b). Make no compliance statement.
- LEG_DROP = 60 mm below z=0 | B0 | PLACEHOLDER | not verified. Report overall length separately.
- PROP_NOMINAL_D = 203.2 mm | REPORTED (S3) | PROPOSAL | not verified. B0 wrote "8 inch (203 mm)". Draw only a flat disc envelope at z about 110 (B0). The swept shape, tolerances and blade flex are UNKNOWN.
- DUCT_ID = 206 mm | B0 | PLACEHOLDER | not verified. Duct from z=0 to 150 | B0 | PROPOSAL.
- DUCT_WALL = 3 mm | NEW VISUAL ASSUMPTION | PLACEHOLDER.
- RADIAL_DIFF = (DUCT_ID - PROP_NOMINAL_D)/2 | DERIVED | PLACEHOLDER. Shows 1.4 mm only for the input values at the time. Arithmetic only: not a clearance, and nothing about safety in operation.
- Stators at z 60 to 80, motor at z about 100 | B0 | PLACEHOLDER. Motor envelope UNKNOWN.
- 4 exit vanes at z 5 to 45, chord 40 mm, drawn deflection ±20° | B0 | PROPOSAL | not verified. Vane span, thickness and control behaviour UNKNOWN.
- Inlet gap at z 150 to 200 with 4 struts | B0 | PLACEHOLDER. Strut diameter 9 mm | NEW VISUAL ASSUMPTION | PLACEHOLDER.
- Body 120 mm across, z 200 to 490 including the nose cap | B0 | PROPOSAL.
- Rails at z 220 to 470 | B0 | PROPOSAL. They carry 3 labelled stand-in boxes, each with an adjustable z position and none at a final position:
  - Flight controller box | UNKNOWN envelope.
  - Battery box | UNKNOWN envelope.
  - Relay box | UNKNOWN envelope. Relay mass UNKNOWN: 100 g (TEAM, S1b placeholder) and 300 g (REPORTED, S7, unconfirmed).
  Draw each stand-in at any convenient size, label it "UNKNOWN envelope", and don't report the drawn size as a requirement. Moving a box in the model doesn't show that the real part can be fitted, secured or serviced.
- Computing for AI-enhanced control: architecture UNKNOWN. Draw no companion computer.
- Belly hatch 84 x 150 mm (x by z) | B0 | PROPOSAL.
- WING_SPAN presets. Report which one is active.
  - 720 mm | B0, DERIVED from REPORTED S5 (ratio 1.31) times about 550 mm standing height | PROPOSAL | not verified. The S5 height and our standing height may not be comparable measurements.
  - 1000 mm | B0 | PROPOSAL | not verified.
  Neither takes over the 900 mm wing study, and the proportions don't show suitability.
- Root chord 280 mm, tip chord 200 mm | B0 | PLACEHOLDER. Generic 12% symmetric section | NEW VISUAL ASSUMPTION | PLACEHOLDER.
- Wing spar at z about 300 | B0 | PLACEHOLDER. The wing station is a hypothesis while the CG is UNKNOWN.
- 4 fin-legs in an X | B0 | PLACEHOLDER. Plate shape and size | NEW VISUAL ASSUMPTION | PLACEHOLDER.
</parameters>

<steps>
1. If S6 is accessible, read it for reference only, and record the version you inspect. Change and republish nothing in S6. If it isn't accessible, mark S6 UNAVAILABLE.
2. Build the parametric concept from <parameters>, using <coordinates>, labelled by maturity.
3. Make 2 section views, one through the body axis and wing plane and one across the duct at the propeller plane. Label key sizes with origin and maturity. Name the active span preset.
4. List the checks this tool can actually do. Give each one's method, and keep separate: visual inspection, discrete snapshots of positions, and true geometric analysis. Moving a joint doesn't by itself make an interference check.
5. Check the neutral pose between: propeller disc, duct, stators, struts, body, wing root, rails, boxes and hatch. Class each finding as intentional contact, unintended intersection, apparent visual overlap, or inconclusive or unsupported. For the vanes across their drawn range, report only what the tool's method supports. Give each check a status from <operation_status>, the active preset, and the presets not checked.
6. Give L_FUS_PROXY as a CAD-DERIVED value by the model convention, next to 500, labelled "packaging proxy".
</steps>

<output_format>
Reply in this order, briefly:
1. Configuration manifest: artifact name, artifact version, the S6 version given and any version you inspected, repo commits cited, generation date, units, coordinate convention, active span preset, unresolved inputs, and any departures from this prompt.
2. Parameter table: name, unit, value, origin, maturity, verification.
3. Section views.
4. Operation status register: each operation, status, method, limits, active preset, presets not checked, and reason.
5. Evidence summary, kept separate:
   - TEAM.
   - B0.
   - REPORTED.
   - DERIVED.
   - CAD-DERIVED.
   - NEW VISUAL ASSUMPTION.
   - UNKNOWN.
   - Physical measurements: none.
6. Discrepancy register: supplied value, how the model represents it, the unresolved difference, and the source.
7. A statement that no edit or republication of S6 was attempted.
</output_format>

<discrepancy_register_seed>
Record these as they are. Don't resolve them silently. Some may come from different conventions, not errors.
- S6: the spar at 612 mm in its part file vs "690 mm from the tail" in its report. The coordinate conventions may differ.
- S6: vane limit ±25° in the joint, 20° in the report, 8° reported for Try it. These may be different kinds of limit.
- The repo stub (600 mm body, 200 mm rotor, 900 mm span, 1.5 kg) and the configuration reported for S6 (120 mm fan, 1300 mm span, 4.68 kg) are different configurations.
- Cruise speeds: 12 m/s (repo wing study), 15 m/s (repo sizing), 18 m/s (B0) and 22 m/s (S6 report). All illustrative or estimated.
- Relay mass: 100 g (S1b) vs 300 g (S7).
- Repo CAD: the body and duct may overlap.
- S6: source-to-viewer version match unconfirmed.
- Firmware: ArduPilot SingleCopter (hover) and the tailsitter mode are separate. B0's compatibility with either is not established.
- Control: AI-enhanced control is intended. Neither it nor a PID baseline is implemented for this aircraft.
</discrepancy_register_seed>
```
