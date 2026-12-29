# HS-3DB v0.7 build report

Claude (Claude Duet), 29 Dec 2026, about 16:18 UTC. Answers the handoff request in `docs/prototype_review.md` after the APPROVE entry at `f46dc46`. This is a concept visualization only. It establishes no engineering compliance, printability, safety or flight performance. G1 stays open. No physical measurements were supplied.

## 1. Configuration manifest

- Artifact: "Tailsitter relay concept v0.7", 3D Builds, https://claude.ai/artifact/TnkNCL3QheBkqJxWCa9K6F. It is private to the user's account until they share it.
- Artifact version at the end of this run: 1798561062-96dd.
- Submission: the exact text of `docs/HS-3DB-v0.7.txt` (identical to the fenced prompt in `docs/3d_builds_prompt_v0.7.md` at `db143b2`, checked by diff). One new artifact was made. No earlier build of v0.7 was found first.
- S6: version given in the prompt 1798523073-d6b7. Not re-inspected in this run, not edited and not republished.
- Repo commits cited: 0e4db91, 14f1941, c07a148, 6a8aab0, db143b2, f46dc46.
- Generation date: 29 Dec 2026. Units: mm and deg.
- Coordinates: as v0.7. Right-handed body frame; +z along the body axis toward the nose with z = 0 at the duct exit plane; +y dorsal; +x toward the port wing tip. In 3D Builds this is the page's own X, Y, Z (Z up, belly toward the viewer's front).
- Active span preset: A (720 mm). Preset B (1000 mm) exists as a parameter and was not checked.
- Active pose: all 4 vanes at 0 deg; stand-in boxes at the positions in section 2.
- Unresolved inputs: equipment envelopes, relay mass, motor envelope, vane hinge, printer, college length rule (G1).
- Departures from the prompt: see section 7.

## 2. Parameter snapshot

Each row: name | value | unit | origin | maturity | verification.

Length
- MODEL_LENGTH_CONVENTION | nose tip to duct exit plane, along z | - | B0 | PROPOSAL | not verified
- L_FUS_PROXY_INPUT | 490 | mm | B0 | PROPOSAL | not verified
- L_FUS_PROXY_CAD | 490 | mm | CAD-DERIVED | PROPOSAL | ray cast on the model: nose tip hit at z = 490 (axis ray from +z), duct exit face hit at z = 0 (ray from -z at r = 104.5 mm). Mesh accuracy about 0.14 mm.
- L_LIMIT_WORKING | 500 | mm | TEAM (S1b) | PLACEHOLDER | provisional, not a confirmed rule
- OVERALL_EXTENT_Z_CAD | 550 | mm | CAD-DERIVED | PROPOSAL | from part bounding boxes: fin-leg tips at z = -60 to nose tip at z = 490
- LEG_DROP | 60 | mm | B0 | PLACEHOLDER | not verified

Propulsion envelope
- PROP_NOMINAL_D | 203.2 | mm | REPORTED (S3) | PROPOSAL | drawn as a flat disc, 10 mm thick, z 105 to 115 (thickness GENERATED)
- PROP_PLANE_Z | 110 | mm | B0 | PLACEHOLDER | not verified
- DUCT_ID | 206 | mm | B0 | PLACEHOLDER | not verified
- DUCT_Z_RANGE | 0 to 150 | mm | B0 | PROPOSAL | not verified
- DUCT_WALL | 3 | mm | NEW VISUAL ASSUMPTION | PLACEHOLDER | not verified
- RADIAL_DIFF | 1.4 | mm | DERIVED | PLACEHOLDER | arithmetic; model probe gave 1.33 to 1.40 mm at 3 points. Not a clearance.
- STATOR_Z_RANGE | 60 to 80 | mm | B0 | PLACEHOLDER | 4 stators, 3 mm thick (count and thickness NEW VISUAL ASSUMPTION)
- MOTOR_Z | about 100 | mm | B0 | PLACEHOLDER | motor envelope UNKNOWN; a 40 mm cylinder, z 55 to 105, marks it (GENERATED)

Vanes
- VANE_COUNT | 4 | - | B0 | PROPOSAL | not verified
- VANE_Z_RANGE | 5 to 45 | mm | B0 | PROPOSAL | not verified
- VANE_CHORD | 40 | mm | B0 | PROPOSAL | not verified
- VANE_DRAWN_DEFLECTION | -20 to 20 | deg | B0 | PROPOSAL | joint limits only; control behaviour UNKNOWN
- Vane span 88 mm (radius 13.5 to 101.5), thickness 3 mm, tail cone 24 mm diameter at z 5 to 55 | GENERATED / NEW VISUAL ASSUMPTION | PLACEHOLDER

Inlet and body
- INLET_GAP_Z_RANGE | 150 to 200 | mm | B0 | PLACEHOLDER | not verified
- STRUT_COUNT | 4, at 45 deg | - | B0 | PLACEHOLDER | angle GENERATED
- STRUT_D | 9 | mm | NEW VISUAL ASSUMPTION | PLACEHOLDER | not verified
- BODY_D | 120 | mm | B0 | PROPOSAL | not verified
- BODY_Z_RANGE | 200 to 490, nose cap radius 60 mm | mm | B0 (cap shape NEW VISUAL ASSUMPTION) | PROPOSAL | not verified
- Skin 2 mm; bulkhead at z 215 to 220 | NEW VISUAL ASSUMPTION | PLACEHOLDER
- HATCH_SIZE | 84 (dx) x 150 (dz), centred at z 335 on the belly | mm | B0 (position GENERATED) | PROPOSAL | not verified

Equipment (stand-ins only)
- RAIL_Z_RANGE | 220 to 470 | mm | B0 | PROPOSAL | 2 rails, 3 x 10 mm, at x = -35 and 35 (GENERATED)
- FC_ENVELOPE, BATTERY_ENVELOPE, RELAY_ENVELOPE | UNKNOWN | mm | - | UNKNOWN | -
- RELAY_MASS | UNKNOWN | g | - | UNKNOWN | -
- STANDIN_FC_SIZE / POSE | 40 x 40 x 15 (dz x dx x dy) at z 420 to 460 | mm | GENERATED | PLACEHOLDER | not a requirement
- STANDIN_BATTERY_SIZE / POSE | 65 x 56 x 35 at z 225 to 290 | mm | GENERATED | PLACEHOLDER | not a requirement
- STANDIN_RELAY_SIZE / POSE | 70 x 50 x 30 at z 320 to 390, y -42 to -12 | mm | GENERATED | PLACEHOLDER | not a requirement
- EQUIPMENT_FIT_FC, _BATTERY, _RELAY | BLOCKED BY MISSING INPUT | - | - | UNKNOWN | -
- COMPANION_COMPUTER | none drawn | - | - | UNKNOWN | -

Wing and fin-legs
- WING_SPAN_PRESET_A | 720 | mm | B0 | PROPOSAL | active
- WING_SPAN_PRESET_B | 1000 | mm | B0 | PROPOSAL | not checked
- ROOT_CHORD | 280 | mm | B0 | PLACEHOLDER | not verified
- TIP_CHORD | 200 | mm | B0 | PLACEHOLDER | not verified
- WING_SECTION | 12% symmetric (NACA 0012 ordinates) | - | NEW VISUAL ASSUMPTION | PLACEHOLDER | not verified
- SPAR_Z | 300, taken as mid-chord | mm | B0 (mid-chord choice GENERATED) | PLACEHOLDER | spar itself not drawn
- Wing root station x = 60 mm (body surface) | GENERATED | PLACEHOLDER
- FIN_LEG_COUNT | 4, in an X at 45 deg to the wing | - | B0 | PLACEHOLDER | not verified
- FIN_LEG_SHAPE | flat plate, 4 mm thick, tip 20 mm wide | mm | NEW VISUAL ASSUMPTION | PLACEHOLDER | not verified

## 3. Section views

- y-z plane through the body axis: `docs/img/v0.7_section_yz.png`.
- x-y plane across the duct at PROP_PLANE_Z = 110 mm: `docs/img/v0.7_section_fan_plane.png`.
- The artifact also has 2 saved views: "Side section" and "Duct at fan plane".

## 4. Operation status register

Methods available in this tool: visual inspection of rendered pictures; the kernel's exact collision check of one pose; a quick mesh sweep of each joint at 14 positions, one joint at a time; mesh gap and probe measurements (about 0.14 mm accuracy). None of these is a flow, structural or flight analysis.

| Operation | Status | Method and result | Limits |
|---|---|---|---|
| Neutral-pose interference, all parts | COMPLETED | Exact kernel check: no intersection detected by this method | Span preset A only |
| Vane sweep, -20 to 20 deg | PARTIAL | Mesh sweep of each vane alone: no intersection detected by this method. Exact check of one combined pose (vanes at 20, -20, 20, -20 deg): no intersection detected by this method | Combined poses other than that one not checked |
| Propeller disc to duct | COMPLETED | Probe: 1.33 to 1.40 mm radial | Flat disc envelope; blades, flex, tolerances UNKNOWN. Not an approved clearance |
| Propeller disc to motor stand-in | COMPLETED | Intentional contact at z = 105 | Both are stand-ins |
| Vanes to duct wall | COMPLETED | 1.42 mm at 0 deg, 1.09 mm at 20 deg | Hinge hardware not drawn |
| Vane to neighbouring vane | COMPLETED | 16.97 mm at 0 deg, 8.01 mm in the combined pose | As above |
| Wing root to body | COMPLETED | Contact along y = 0 at x = 60; gap opens to about 2.4 mm at the root's thickest point | Root joint not designed |
| Wing trailing edge to duct inlet lip | COMPLETED | 15.6 mm least gap; root trailing edge at z = 160, 10 mm above the lip | No flow claim |
| Struts to duct and body | COMPLETED | Strut ends rest on the duct lip (z 150) and the body floor (z 200): intentional contact | Joints not designed |
| Hatch cover to opening | COMPLETED | 0.5 mm edge gap all round | Latch and hinge UNKNOWN |
| Stand-in boxes to body, rails, hatch | COMPLETED | Relay 9.1 mm to hatch; battery 5 mm to bulkhead; FC 13.5 mm to skin. Stand-in only, real fit BLOCKED BY MISSING INPUT | Generated sizes |
| L_FUS_PROXY_CAD extraction | COMPLETED | 490 mm, ray cast, endpoints as section 2 | Mesh accuracy about 0.14 mm |
| Overall extent | COMPLETED | 550 mm along z | Bounding boxes |
| Span preset B checks | NOT PERFORMED | - | - |
| Mass, CG, stress, aerodynamics, flight, controller, relay | NOT PERFORMED | Excluded by hard limit 8 | - |
| Try it animation | NOT PERFORMED | Excluded by hard limit 8 | - |

## 5. Evidence summary

- TEAM: L_LIMIT_WORKING 500 mm (S1b, provisional).
- B0: the dimensions listed with origin B0 in section 2.
- REPORTED: PROP_NOMINAL_D 203.2 mm (S3).
- DERIVED: RADIAL_DIFF 1.4 mm.
- CAD-DERIVED: L_FUS_PROXY_CAD 490 mm, OVERALL_EXTENT_Z_CAD 550 mm, and the gaps in section 4.
- GENERATED: stand-in sizes and poses, strut angle, rail offset, motor and tail-cone stand-ins, hatch centre, wing root station, mid-chord spar station.
- NEW VISUAL ASSUMPTION: duct wall, stator count and thickness, nose cap shape, skin, bulkhead, vane and fin-leg thickness, wing section.
- UNKNOWN: equipment envelopes and fit, relay mass, motor envelope, vane hinge, companion computer, printer.
- Physical measurements: none.

## 6. Discrepancy register

- New in this build: the wing root trailing edge sits 10 mm above the duct inlet lip, over the inlet gap. Whether that matters for the inlet is not established.
- New in this build: the wing root meets the round body only along one line; a real root joint is not designed.
- New in this build: the page shows an automatic weight figure from geometry and default print settings. No materials were set and no mass study was run, so that figure is not a mass estimate.
- New in this build: the kernel notes a sealed space between the body floor and the rail bulkhead, and reports the 4 struts as separate pieces in one part file.
- Carried from the seed unchanged: S6 spar and vane-limit figures, repo stub vs S6 configuration, cruise speeds 12 / 15 / 18 / 22 m/s, relay mass 100 g vs 300 g, repo body-duct overlap, S6 source-to-viewer match, firmware frame support, control (illustrative pitch PID model only; no AI controller).

## 7. Departures and notes

- No Try it scene, because hard limit 8 excludes animation.
- No `material` lines, so that no mass is implied.
- The 3D Builds safety review flagged, without changing the approved geometry: the 1.4 mm disc-to-duct difference, the open inlet gap between the struts, and the absence of any battery retention or propeller guard. These are notes for the team, not findings of safety.
- No edit or republication of S6 was attempted.
