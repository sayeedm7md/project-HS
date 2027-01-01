# B leg fix decision (2027-01-01, simulation only, no flights run)

**Cause found.** `frozen.json` gives neutral point 635.14 mm, mean chord 115.6 mm. Revised B has CG 650.74 mm, so the balance margin is **-13.5%**: the aircraft is unstable in pitch. The original B had +8.0%, and the model accepts 4-16%. That came from RULES.md's "no battery repositioning". The +207.7 g mass is the second cause.

**Decision: keep the frozen leg and move both battery packs 62.0 mm forward.** The leg is 4 x 16/14 mm hex pultruded carbon tubes (`leg.json`, unchanged). Moving the packs puts the CG back at 625.9 mm, the original B's own 8.0% rule.
- Leg hand check (weakest section 15.75/14.25 mm across flats, maker's lower modulus 28 GPa, pinned length 400.281 mm):
  - Second moment I = 5*sqrt(3)/144*(15.75^4 - 14.25^4) = 1220.9 mm^4.
  - Euler load P = pi^2*E*I/L^2 = 2105.7 N.
  - Worst compression = 298.72 N/kg x mass. Margin is **1.659 at 4.25 kg** and 1.831 at the nominal 3.849 kg. Both meet the 1.5 limit: PASS.
  - Compression strength (needs 48.9 MPa x 1.5), sockets, local wall buckling and impact are still NOT RUN.
- Legs weigh 359.3 g at station 1050 mm. Aircraft mass stays **3.8493 kg**. **CG 625.9 mm, margin 8.0%.**
- Packs (771 g each): front 461.1 -> **399.0 mm** (spans 316.5-481.5 mm), rear 717.5 -> **655.5 mm**.
- Inertia by the lumped-mass rule: Ixx 0.0915 (unchanged), Iyy 0.3342, Izz 0.3735 kg m². Whether the packs fit in the body is NOT RUN (no packaging drawing yet).
- Rejected: shorter free length. It changes the frozen landing geometry (foot radius 450 mm, station 1140 mm).
- Rejected: brace. The option is a 12/10 round tube braced at mid-length by two 5/3 mm struts to the cable anchors on the ring. Its margin is 2.14, but it weighs 91-95 g per leg against 89.8 g for the hex tube. It also adds joints that need their own stiffness analysis.
- What this does not fix: F1 with 3% thrust loss (T/W 1.226 < 1.25). T/W depends only on mass, so that result stays conditional on the thrust stand.
- No limit is moved: structural mass bound 4.25 kg, all gate limits and frozen gains stay.

## Fairness: yes, fix the comparator before running
The original B's 10/8 leg fails Euler at 28 GPa (margin 0.39), so it cannot be built. The comparison must test only the vane change (owner rules 2 and 5). So the comparator is **original B plus the same hex legs**:
- same +151.6 g at 1050 mm, same drag area +0.00724 m² and side area +0.00991 m²;
- packs moved **41.7 mm forward** to the same 8.0% margin;
- mass 3.7932 kg, CG 625.9 mm; inertias come from `freeze_b.py`.

All three cases use the same leg and the same 8.0% margin: the comparator, revised with 0% thrust loss, and revised with 3% loss.

## New paired check, rules fixed now
- Seeds **17000-17199**, used once. Audit 2027-01-01: 614 json files under RingResearch, no `"seed"` in that range. Code mentions are only in site-packages.
  - The runner's audit is hard-coded to 16xxx. It must be pointed at 17000-17199 and re-run before it claims the seeds.
  - A file audit cannot rule out runs that were never logged.
  - Never run 12000-12399. No tuning, no re-runs, every loss counts.
- Before the missions: freeze the masses, stations and gains above with source digests. Then rerun V1-V4, F1-F9 and the 8 stresses on all three cases, with RULES.md limits unchanged.
- Each case runs 200 seeds at side-force factors 1.0 and 1.43. Sensor errors on. Every draw hash must match across cases. Safe and full are defined exactly as in RULES.md.
- **PASS** requires, for each revised case at each side-force factor:
  - safe count >= comparator, full count >= comparator, control losses <= comparator;
  - at 1.43, full count also improves with an exact one-sided paired McNemar p < 0.05.
- A 3% loss failure makes any 0% pass conditional on the thrust stand. Any structural NOT RUN blocks an all-gates claim.
- Report wins and losses, Wilson 95% intervals and the separate 190/200 target. Do not call this block an independent final validation.

## Astra review
AGREE for a new simulation comparison only. This decision supersedes RULES.md lines 7, 31 and 41 for seeds, comparator and pack movement only. Preserve both 16000-series FAILs and all numerical limits, gains and paired criteria.
Frozen moments give revised CG 650.744 mm (−13.50% MAC). Target 635.138 − 0.08 × 115.568 = 625.893 mm. Pitch instability as the cause of losses remains a hypothesis.
Use unrounded forward shifts 62.03735 mm revised and 41.68433 mm comparator; centres 399.032/655.463 and 419.385/675.816 mm respectively. Recompute inertias and update both pack records.
Axial fit PASS: b1.py top wing uses free=1; options_study.py allows 230–800 mm and ≥10 mm gap. Occupied extents 316.53–737.96 and 336.89–758.32 mm; both gaps 91.43 mm.
Physical fit NOT RUN: rear packs overlap the controller’s 720–800 mm axial envelope by 18.0/38.3 mm. Show cross-sectional clearance, rails and wiring before claiming buildability.
Equal legs, drag and target margin are fair for comparing rebalanced designs. Different pack stations change inertia; retain the original B as a historical reference.
No 17000–17199 seed-field hits in my 590-file RingResearch JSON scan. Rerun the updated audit before reservation. F1 depends on nose-up SOC; recompute it.
