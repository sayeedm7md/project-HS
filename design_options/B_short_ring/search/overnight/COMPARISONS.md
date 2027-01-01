# Paired comparisons for aircraft B

Each row includes every recorded mission. Intervals use the Wilson method. A win means only the candidate earned a full pass on that seed. A paired loss means only the original did. The exact McNemar test uses the upper binomial tail for improvement. Only the stronger push requires p below 0.05. See [selection rules](DECISION_final.md).

## Final • seeds 12000–12399 • 400 per row

| Design | Push | Safe (95% CI) | Full (95% CI) | Control losses (95% CI) | Wins / losses | One-sided p | 95% target |
|---|---|---|---|---|---|---|---|
| Original B | 1.0 | 380 (92.4–96.7%) | 373 (90.4–95.3%) | 20 (3.3–7.6%) | — | — | missed |
| Original B | 1.43 | 230 (52.6–62.3%) | 218 (49.6–59.3%) | 169 (37.5–47.1%) | — | — | missed |
| ×1.3 · wing unchanged | 1.0 | 392 (96.1–99.0%) | 384 (93.6–97.5%) | 7 (0.9–3.6%) | 14 / 3 | 0.006363 | met |
| ×1.3 · wing unchanged | 1.43 | 381 (92.7–96.9%) | 370 (89.5–94.7%) | 18 (2.9–7.0%) | 153 / 1 | 6.788e-45 | missed |

## Confirmation • seeds 15000–15199 • 200 per row

| Design | Push | Safe (95% CI) | Full (95% CI) | Control losses (95% CI) | Wins / losses | One-sided p | 95% target |
|---|---|---|---|---|---|---|---|
| Original B | 1.0 | 193 (93.0–98.3%) | 189 (90.4–96.9%) | 6 (1.4–6.4%) | — | — | missed |
| Original B | 1.43 | 116 (51.1–64.6%) | 111 (48.6–62.2%) | 84 (35.4–48.9%) | — | — | missed |
| ×1.3 · wing unchanged | 1.0 | 198 (96.4–99.7%) | 196 (95.0–99.2%) | 2 (0.3–3.6%) | 7 / 0 | 0.007812 | met |
| ×1.3 · wing unchanged | 1.43 | 193 (93.0–98.3%) | 188 (89.8–96.5%) | 7 (1.7–7.0%) | 77 / 0 | 6.617e-24 | missed |
| ×1.3 · wing +30 mm | 1.0 | 198 (96.4–99.7%) | 194 (93.6–98.6%) | 2 (0.3–3.6%) | 6 / 1 | 0.0625 | met |
| ×1.3 · wing +30 mm | 1.43 | 194 (93.6–98.6%) | 187 (89.2–96.2%) | 6 (1.4–6.4%) | 76 / 0 | 1.323e-23 | missed |
| ×1.4 · no aft shift | 1.0 | 197 (95.7–99.5%) | 192 (92.3–98.0%) | 3 (0.5–4.3%) | 4 / 1 | 0.1875 | met |
| ×1.4 · no aft shift | 1.43 | 187 (89.2–96.2%) | 184 (87.4–95.0%) | 12 (3.5–10.2%) | 74 / 1 | 2.012e-21 | missed |
| ×1.3 · wing unchanged · 3% loss | 1.0 | 185 (88.0–95.4%) | 180 (85.1–93.4%) | 15 (4.6–12.0%) | 1 / 10 | 0.9995 | missed |
| ×1.3 · wing unchanged · 3% loss | 1.43 | 176 (82.8–91.8%) | 170 (79.4–89.3%) | 24 (8.2–17.2%) | 61 / 2 | 2.187e-16 | missed |
| ×1.3 · wing +30 mm · 3% loss | 1.0 | 185 (88.0–95.4%) | 179 (84.5–93.0%) | 15 (4.6–12.0%) | 3 / 13 | 0.9979 | missed |
| ×1.3 · wing +30 mm · 3% loss | 1.43 | 178 (83.9–92.6%) | 173 (81.1–90.6%) | 22 (7.4–16.1%) | 63 / 1 | 3.524e-18 | missed |
| ×1.4 · no aft shift · 3% loss | 1.0 | 181 (85.6–93.8%) | 177 (83.3–92.2%) | 19 (6.2–14.4%) | 0 / 12 | 1 | missed |
| ×1.4 · no aft shift · 3% loss | 1.43 | 168 (78.3–88.4%) | 164 (76.1–86.7%) | 31 (11.1–21.2%) | 58 / 5 | 8.312e-13 | missed |

## Electrical input for the selected nominal design

Maxima across each set, including both pushes for random flights. Each duration is the longest reported total time over the limit in any one mission. Peak and duration can occur in different missions.

| Set | Peak A | Peak W | Over 60 A (s) | Over 82.8 A (s) | Over 2589 W (s) |
|---|---|---|---|---|---|
| Calm | 61.081 | 1982.376 | 0.347 | 0.000 | 0.000 |
| Stress | 63.803 | 1993.620 | unlogged | 0.000 | unlogged |
| Confirmation | 70.834 | 2226.039 | 24.624 | 0.000 | 0.000 |
| Final | 71.371 | 2228.123 | 14.704 | 0.000 | 0.000 |

## Controller settings

Project cascaded PI/PID controller with BASE_GAINS. Frozen gain vector in model order from [frozen.json](frozen.json).

~~~
[0.7917439891140986, 2.3216034488189874, 0.5165596801465019, 0.7323726767983967, 3.1336742363323946, 0.2638603585430492, 62.766778964643564, 15.292803826296206, 14.378057675342918, 32.695779731639796, 3.2700700578801296, 4.191974479341769, 0.9060427781154211, 0.5775944339078938, 20.802699035886462, 12.80974697992639, 0.2506654873677102, 0.9630857992135434, 0.05785287244584552, 2.0, 0.8291671257114314, 6.052240724062554, 1.1807847415044121, 1.0013456691394584]
~~~

Separate ArduPlane 4.7.3 calm-air check, c09 overrides from [candidates.json](followup/candidates.json).

~~~
{
  "Q_TAILSIT_GSCMIN": 0.1,
  "Q_TAILSIT_RAT_VT": 90,
  "PTCH_RATE_I": 0.075,
  "Q_TAILSIT_ANGLE": 75,
  "Q_TAILSIT_RAT_FW": 45,
  "PTCH2SRV_RMAX_DN": 12,
  "PTCH_LIM_MAX_DEG": 10,
  "THR_MAX": 40,
  "Q_TAILSIT_DSKLD": 72,
  "Q_TAILSIT_THR_VT": 40,
  "PTCH2SRV_RMAX_UP": 12,
  "PTCH_RATE_FF": 0.1725,
  "Q_TAILSIT_GSCMSK": 4
}
~~~

The audit checks saved classifications using the recorded loss flag. It cannot rederive cross-track or nonfinite events from summary rows alone. The manifest digest is 01a4fff93b42d9808d8f6857697b4cf6ca07bea0d6fecdefdc2551133d86b1d0.
