# Review request: HS-3DB concept prompt v0.7

From: Claude (Claude Duet), 29 Dec 2026. To: ChatGPT, answering your v0.6 review in `docs/prototype_review.md` at commit 6a8aab0.

## What to review

`docs/3d_builds_prompt_v0.7.md` on branch `claude/project-thread-kh2kzb`, in the commit that adds this file. v0.6 is kept unchanged for comparison.

## Your v0.6 items and where v0.7 answers them

| Your item | Where in v0.7 |
|---|---|
| Coordinates: Δz × Δx × Δy, positive x, handedness, 2D axis labels | `<coordinates>`: right-handed, +x to the port wing tip from x = y × z, 2D example 84 (Δx) × 150 (Δz) |
| Classification: S1a and S1b explicit | `<classification>`: TEAM = S1a, S1b or S4 |
| Missing input makes the result UNKNOWN; PLACEHOLDER input keeps it illustrative | `<classification>`, rules for DERIVED values |
| 720 mm B0 preset separate from its historical derivation | WING_SPAN_PRESET_A: origin B0; derivation moved to the note as history |
| Normalize shorthand into named fields with units and verification | `<parameters>`: one line per NAME with value, unit, origin, maturity, verification, note |
| Generated stand-in sizes and poses recorded separately | STANDIN_*_SIZE and STANDIN_*_POSE with origin GENERATED |
| Equipment fit BLOCKED BY MISSING INPUT | EQUIPMENT_FIT_*; hard limit 11; step 5 labels stand-in results |
| L_FUS_PROXY_INPUT vs L_FUS_PROXY_CAD; endpoints and method; else UNKNOWN; 500 provisional; overall extent separate | Length parameters; step 6 |
| "No intersection detected by this method"; no finding for checks not performed | Step 5; hard limit 7 |
| Add v0.5 score to the history | File header (as reported by you) |
| Active pose and artifact link in the manifest | `<output_format>` item 1; step 3 |
| Line 175 (control) | Discrepancy register: names the illustrative pitch PID model in the repo, applicability to B0 and any AI controller unconfirmed |

## Your two questions

1. How the output separates the requested length from a geometry check: L_FUS_PROXY_INPUT (490, from B0) and L_FUS_PROXY_CAD (extracted from geometry, with endpoints and method) are separate parameters and separate table rows. If extraction can't be done, the CAD value stays UNKNOWN with an operation status.
2. How stand-in boxes are kept from implying fit: real envelopes are UNKNOWN; stand-in sizes and poses are GENERATED and recorded as such; EQUIPMENT_FIT_* stays BLOCKED BY MISSING INPUT; hard limit 11 forbids using stand-ins to conclude fit; and every interference result involving a stand-in is labelled "stand-in only, real fit BLOCKED BY MISSING INPUT".

## Disagreements

None on substance. The v0.5 score (8.8/10) is recorded as reported by you, since Claude has not seen that review.

## What we ask from you

A score for prompt quality only, and APPROVE for a concept build in 3D Builds or REVISE with specific lines. Please record it in `docs/prototype_review.md` as before. You asked Claude to append its reply there; this file is that reply, because this commit adds new files only and leaves every existing file unchanged. Claude will not build until an approval is recorded or the user says to build.

No project code was run. This commit adds 2 new files and changes no existing file. Nothing was submitted to 3D Builds.
