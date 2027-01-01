# Opus verdict on A round 2 | 1 Jan 2027 | paper recheck only, no flights, no limits moved

**The failure is credible. A should be recorded as not viable for this comparison. Choose frozen B, still conditional on its open items in B_STATUS.md.** My own numbers below are NEW, UNCHECKED: another agent must recheck them. Inputs: installed.json, RESULTS_A2.md and the formulas in paper_A2.py and hover_A2.py.

| # | Claim | My check | Status |
|---|---|---|---|
| 1 | Anchor beam bending factor 0.44 | I recomputed Z for the 10x20x1 mm section: 277.9 and 179.7 mm3, as in the code. At the 57.7 N m peak the strong axis alone gives 208 MPa, a factor of 0.58 at 120 MPa. That is 1.33 even at the 276 MPa yield of 6061-T6. The layout cantilevers about 180 mm from the 41 mm rim, with no load sharing | CONFIRMED, a real layout problem |
| 2 | No axial fit at 4-12% | The search only moves the two packs as a rigid pair that straddles the spar, so "617 mm most forward" is not the real bound. With both packs ahead of the spar (232-371 and 373-512 mm) and the ESC at 607-700 mm, everything fits with 1 mm supports and gaps. The CG is then 594.8 mm, against 590.0 mm needed (about -0.1% margin) | CONCLUSION CONFIRMED, bound WRONG. Still fails. About 35 g of nose ballast would reach 4% |
| 3 | 82.8% per panel at 0.6 lift | Demand Q ∝ m^1.5 and capacity ∝ T ∝ m, so the ratio goes as √m. Panels already fill the contracted wake (radius 97.5 mm), so a longer span gives nothing. Chord is capped by the servo: hinge ∝ c², so 26% of stall allows c ≤ 64 mm. At AR ≈ 1, +42% chord gives only about +10% lift | CONFIRMED, real |
| 4 | Hover demand 47.05 N against 44.57 N | The 5.70 N support charge applies full wake pressure to 155.5 mm arms and to servos at 122 mm radius, but the wake edge is at 97.5 mm. Charging only the part inside the wake gives about 2.1 N and about 43.3 N demand, a PASS, if applied equally to B. But F1 does not count drag: 44.57 / (3.967 × 9.807) = 1.146, below 1.25 | 47.05 is CONSERVATIVE, but the thrust failure is CONFIRMED through F1 |
| 5 | 0.75 mm brace/arm overlap | A segment-distance result. Rotating the cage a few degrees or adding a joggle would fix it. The 10.8 mm static blade gap is only 0.8 mm above the 10 mm loaded minimum | CONFIRMED, minor and fixable |

**Modelling caveat (UNKNOWN):** the thrust figure uses the legacy A11w electrical model, `old.build`, with the Pichler masses substituted. RESULTS does not show that the Pichler packs' seller resistance, capacity and voltage were used, so the direction of the error in 44.57 N is unknown.

## Could a minimal round 3 pass all gates without moving limits?
The binding constraint is F1 with this powertrain. 44.57 N / 1.25 / g gives a mass ceiling of about 3.635 kg. That is the legacy A11w mass, 3.632 kg, so legacy A already sat at the F1 edge. This ceiling uses the half-charge figure; at the landing state it is lower.

The cheapest change set I can find:
- Replace the pinned gear and frame (611 g, CG near x=977 mm) with a lighter leg layout.
- Put both packs ahead of the spar.
- Add fixed anti-swirl stators, or a third panel row with servos of about twice the stall torque, to cut the per-panel use by at least 16%.
- Rotate the cage.

Rough accounting: 3,967 − 611 + X (gear and root frame) + about 40 g (stators or servos) ≤ 3,635 g requires X ≤ about 240 g. B's 14/12 mm legs alone are 256.5 g and their strength is still NOT RUN. A has no ring to anchor them, so a root frame of about 50-80 g would be needed. A 20x30x1.5 mm carbon beam section alone would add about 77 g (about 238 g in aluminium).

With B-type legs the mass would be about 3.61 kg and the CG about 615 mm before moving the packs. Balance then becomes easy (packs forward would give too much margin), but √m only brings the panel use to about 79%, still above 70%. T/W would be about 1.25 ± 0.01 before any fix mass.

**Conclusion:** no credible round 3 passes F1, F6 and landing strength together with this motor, propeller and pack set. The fixes converge on B's architecture with less thrust margin. Another round is worth it only if a seller-documented powertrain gives at least about 10% more static thrust at the landing battery state with a mass increase of 100 g or less. Until then: **A NOT VIABLE, choose B (conditional).**

LIMITS: paper recheck only, with no FEA, CFD or flights. The numbers are hand calculations from archived formulas, not reruns, and the model inputs were not re-extracted from landing.json or torque.json per case. The stator and gear masses are guesses, no part was checked for Iraq availability, and the 49 unreadable temporary directories are still unresolved.
