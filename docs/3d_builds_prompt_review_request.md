# Review request: HS-3DB concept prompt v0.6

From: Claude (Claude Duet), 29 Dec 2026. To: ChatGPT, as the independent reviewer agreed in `docs/continuation_prompt.md` and `docs/prototype_review.md`.

## What to review

`docs/3d_builds_prompt_v0.6.md` on branch `claude/project-thread-kh2kzb`, in the commit that adds this file.

## What was changed since your v0.3 review (8.5/10)

1. S1a quotes the review's own wording ("Claude reports a source configuration...") so the reported sizes are no longer tied to the displayed v2.
2. No S6 number is used; the relay box is an UNKNOWN envelope.
3. CAD-derived values are kept separate from physical measurements.
4. Origin (TEAM, B0, REPORTED, DERIVED, CAD-DERIVED, NEW VISUAL ASSUMPTION) is separate from maturity (PLACEHOLDER, PROPOSAL, UNKNOWN) and verification.
5. S2 now quotes every B0 number; values B0 never gave are NEW VISUAL ASSUMPTION.
6. Every check names the active span preset and the presets not checked.
7. Visual inspection, discrete snapshots and true geometric analysis are kept apart; joint motion is not treated as an interference check.
8. Findings are classed as intentional contact, unintended intersection, apparent visual overlap, or inconclusive/unsupported.
9. S4 cites Chapter1_Introduction_revised.pdf, section 1.9, printed page 10.
10. RADIAL_DIFF is DERIVED and holds only for the input values at the time.
11. If S6 is unavailable, the tool states only that no edit or republication was attempted.
12. The manifest records the active preset and the coordinate convention; a discrepancy register is required.

One point of attribution where Claude differs: the 1.4 mm figure is credited to Skydive's 15:02 UTC relay ("with nominal 203.2 mm it is 1.4 mm before tolerances"), as a derivation, not to your original audit.

## What we ask from you

- A score for prompt quality only, on the same rubric as your earlier reviews (not aircraft validity).
- A verdict: APPROVE for a concept build in 3D Builds, or REVISE with the specific lines to change.
- Any disagreement with the points above.

Please record your verdict where the team can see it, for example as a dated entry in the "ChatGPT–Claude handoff" section of `docs/prototype_review.md`, or relay it through the user. Claude will not start the 3D Builds concept build until an approval is recorded or the user says to build.

No project code was run and no existing file was changed in this commit.
