# B light leg and battery position: rules fixed before any run (2027-01-01)

**Leg for all cases:** 4 x Easy Composites CFT-WF-14-12-1, the 14/12 mm woven-finish tube (see `LEG_light.md`).
- 64.14 g per leg, 256.54 g total, placed at the 1050 mm station.
- Drag area +0.0033 m² and side area +0.0045 m² above the original legs.
- Everything else is frozen: vanes, wing, gains and limits.

## (a) Battery-position screen (tuning only, seeds 200-263, already used)
- Both packs move together. Radial position is unchanged.
- Margins tested: 4, 6, 8, 10 and 12% of mean chord. All are inside the model's accepted 4-16%. Neutral point 635.14 mm, mean chord 115.6 mm.
- Shifts are forward from the frozen pack centres, 461.1 / 717.5 mm:

| Margin | CG mm | Revised shift mm | Comparator shift mm |
|---:|---:|---:|---:|
| 4% | 630.5 | 22.5 | 2.4 |
| 6% | 628.2 | 28.2 | 7.9 |
| 8% | 625.9 | 33.8 | 13.4 |
| 10% | 623.6 | 39.4 | 19.0 |
| 12% | 621.3 | 45.0 | 24.5 |

- Diagnostic only, never selectable: packs unmoved (revised margin -4.0%, comparator +3.2%). This separates the CG effect from the leg effect.
- Each position runs 64 seeds at side-force 1.0 and 1.43, with sensor errors on. Fast-code gates F1-F8 run at each position.
- **Selection rule** (the same rule applied separately to revised 0% and to the comparator; fair):
  - A position is eligible if F1-F8 all pass. F6 stays a recorded comparator failure and is not used to exclude.
  - Rank eligible positions by full passes summed over both side forces (out of 128).
  - Ties go to fewer control losses, then to the margin nearest 8%.
- Revised 3% loss uses the revised 0% position (the thrust loss does not change mass or balance).
- If no position is eligible for a case: stop and report. Do not widen the margin range.
- Whether the moved packs physically fit is still UNKNOWN for every position. The ESC clears better as the packs move forward.

## (b) One confirmation (seeds 18000-18199, used once)
- Seed audit 2027-01-01: 626 JSON/JSONL files under RingResearch. No recorded `"seed"` in 18000-18199. The only code mention is in site-packages.
  - The runner must re-audit 18000-18199 and lock the block before the first mission.
  - A file audit cannot rule out runs that were never logged.
  - Never run 12000-12399. No tuning, no re-runs, every loss counts.
- Freeze all three cases with source digests: selected comparator, selected revised 0%, and revised 3%. Inertias come from `freeze_b.py`.
- Then run V1-V4, F1-F9 and the 8 separate stresses, with all RULES.md limits unchanged.
- 200 paired missions per case at side-force 1.0 and 1.43. Sensor errors on. Draw hashes must match across cases.
- Safe, full and the paired rule are unchanged from RULES.md and DECISION_fix.md:
  - at each side-force factor, safe count >= comparator, full count >= comparator, control losses <= comparator;
  - at 1.43, full count also improves with an exact one-sided McNemar p < 0.05.
- A 3% failure makes any 0% pass conditional on the thrust stand. Any structural NOT RUN blocks an all-gates claim.

## Report only (not a rule)
- Full-pass counts versus the frozen original B's 187-189/200 at side force 1.0. Those runs used a different leg and different seeds, so they are not paired.
- Versus the 190/200 95% target, with Wilson 95% intervals.
