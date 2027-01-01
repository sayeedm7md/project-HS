# A stage 1 | GPT Astra | 2027-01-01

Finned A11w, round-2 A8 ledger. `A_REOPEN_PROTOCOL.md:3,17,23` supersedes the shortcut in `round2/VERDICT_opus.md:16,28`. Code paths start at `round2/reference/legacy/`. HS `docs/` refers to `HS-Work/main`.

**Rule fixed before calculation.** Stop unless `full_power` at half charge agrees with every A8 `available_T` in `round2/torque.json:1` within 0.000001 N and summed mass and CG match `round2/installed.json:1` within 0.000001 kg and m. Screen against T >= 1.25 mg, g = 9.80665 m/s², at assumed 45 C, sea-level pressure, density 1.11 kg/m³. Formal F1 needs the lowest charge reached above 60 degrees nose-up. Check one input at a time (`docs/sim_standards.md` v4:34,42,48-50).

**Reproduction PASS. Static screen FAIL.** Stored and rebuilt: **44.573049888 N** on all 8 A8 rows, maximum difference 0 N. Simulated full throttle: 29.27961 V, 73.322 A, 1.14567 times A8 weight. Calculated shortfall **4.059 N**. Formal F1 and F9 **NOT RUN**.

## Inputs and arithmetic

- Calculated from `round2/installed.json:1`: Σm = 3.967273643 kg, Σmx/Σm = 0.642385610 m from nose (both match A8 before repositioning). Legacy `A11w` built at 3.632316602 kg, CG 0.585421989 m, 8% margin. I substituted A8 mass and CG for screening. Neither enters `full_power`. No balanced fit assumed.
- `parts.md:9-11,28` records seller claims, unverified here: 2 Pichler C7384 packs in series, each 4S, 14.8 V, 7.5 Ah, 635 g. Calculated 8S, 29.6 V nominal, 7.5 Ah, 222 Wh. Ledger replaces 1.542 kg by 1.270 kg and 100 g ESC by 180 g FlyFun 30201700 (net -192 g). Legacy capacity matches. **No pack-specific sag data.**
- Built as intended: assumed total R = 35(8/12)² + 3 = 18.55556 mΩ, already scaled once from an assumed 12S resistance. No extra series or mass correction. At 3.75 Ah drawn the assumed curve gives 8 × 3.83 = 30.64 V open circuit (`designs.py:22`, `options_study.py:22,87-88,101,113`, `model.py:31-35,152-153`).
- `options_study.py:18-20,76,107-113,131-143,149` uses 1 open EMAX ECO II 3220 700KV / HQ 1145 3-blade, seller point as coded 61.5 N at 31.28 V, 81.5 A (rounded from the project's 81.52 A record). Assumed laws: I = 81.5(V/31.28)^1.6 A, T = 61.5 f (V/31.28)^1.785 (1.11/1.225) × 0.90 N. Installation factor applied once, no ring gain. `model.py:15-16,156-162` starts at open voltage and averages V with Voc - RI 12 times. Independent bisection gives 44.57269 N, 0.00036 N lower from iteration error.

## Static sensitivity

All rows use the A8 mass and CG above, built capacity 7.5 Ah, installation 0.90. Built R and thrust multiplier f matched intent. Charge states and stresses are assumptions, outputs simulated, margins calculated against 48.63208 N. No random draws (`trials.py:37`, `gates.py:41`).

| Change only | Charge % | R mΩ | f | V loaded | A | T N | Margin N | Screen |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Reference | 50 | 18.556 | 1 | 29.280 | 73.32 | 44.573 | -4.059 | FAIL |
| Lower charge | 20 | 18.556 | 1 | 28.460 | 70.07 | 42.370 | -6.262 | FAIL |
| Higher charge | 80 | 18.556 | 1 | 30.693 | 79.07 | 48.486 | -0.146 | FAIL |
| Double R | 50 | 37.111 | 1 | 28.093 | 68.63 | 41.401 | -7.231 | FAIL |
| Ideal zero sag bound | 50 | 0 | 1 | 30.640 | 78.85 | 48.337 | -0.295 | FAIL |
| Lower thrust | 50 | 18.556 | 0.90 | 29.280 | 73.32 | 40.116 | -8.516 | FAIL |
| Upper thrust | 50 | 18.556 | 1.03 | 29.280 | 73.32 | 45.910 | -2.722 | FAIL |

Calculated requirement = 12.2583125 N/kg × installed mass. At unchanged thrust the ceiling is **3.63615 kg**, 331.1 g below A8. At A8 mass and +100 g respectively, require **48.632 / 49.858 N** (+9.11 / +11.86%). A 10% gain buys only 32.5 g and misses the +100 g case by 0.828 N. With 3% additional blockage alone, divide the respective targets by 0.97: **50.136 / 51.400 N** before that extra loss (`round2/PLAN_A2.md:49`).

At the coded 31.28 V reference, calculated hot installed thrust is 50.154 N, leaving only 0.017 N at A8 after 3% extra loss. No evidence the packs sustain this voltage. Inverting the assumed laws without extra loss gives 30.745 V loaded at 79.28 A for A8, requiring 32.216 V open (~80.9% charge at assumed R). Even zero R cannot do this at assumed half charge. This is a model threshold, not a measured discharge curve. No credit for voltage above the reference point.

## Electrical decision

Using stored drag terms (`round2/torque.json:1`), (mg + support + panel + roll losses)/(1 - extra loss) reproduces 44.975 / 46.590 N at lift 1 and 45.407 / 47.054 N at lift 0.6 (0 / 3% extra, both swirl angles). All exceed available thrust. `elec` reproduces 29.298 V and 72.33 A at the largest infeasible demand. At 44.573 N it gives 66.50 A versus 73.32 A from `full_power`. Only `elec` uses the efficiency model and assumed 20 W auxiliaries (`model.py:156-185`). F1 excludes these separate trim drag charges.

`mission.py:311-313` logs thrust ratio and simulated draw separately. `trials.py:62-63` uses absolute pitch above 60 degrees (check against nose-up only) and peak logged current. Lowest nose-up charge is UNKNOWN, so the formal failure claimed in `round2/VERDICT_opus.md:10,16` is unproven. Project limit min(82.8 A motor peak, 110 A ESC continuous) = 82.8 A (`parts.md:10-11`), leaving 9.48 A at this static point only. `gates.py:9,45` has no limit for fan key `11`. Duration, cooling, wiring and simultaneous servo load remain UNKNOWN.

**Recommendation: keep this baseline blocked.** Reconsider with measured installed thrust, loaded voltage and current for the exact pack pair, ESC and propeller at the limiting charge and hot condition, with uncertainty small enough to clear the mass-dependent threshold and applicable current limits. No stage advancement from this calculation.

Reproduce from `round2/reference/legacy` using `HANDOFF_A.md:14` Python 3.12.10, NumPy 2.5.5, Numba 0.68.1 with JIT disabled, PowerShell:

```powershell
$env:NUMBA_DISABLE_JIT='1'
& "$env:TEMP\opencode\simenv\Scripts\python.exe" -B -c "import json,options_study as O,model as M; p,_=O.build(O.OPT['A11w']); a=json.load(open('../../installed.json'))['items'].values(); m=sum(x[0] for x in a); p=p._replace(m=m,xcg=sum(x[0]*x[1] for x in a)/m); print(p,M.full_power(p,p.cap/2),1.25*m*M.G)"
```

LIMITS: No failed calculation runs. V1-V4, F1-F9, mission stresses and thermal checks NOT RUN. No seeds, control changes, hardware work or approvals. Public-source verification and independent review separate.
