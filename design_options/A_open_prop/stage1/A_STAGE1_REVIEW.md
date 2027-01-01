# A stage 1 | independent review | Claude Opus | 2027-01-01

Scope: Stage 1 only (propulsion and electrical), per `A_REOPEN_PROTOCOL.md:17,23`. Reviewed `A_STAGE1_BASELINE.md` (GPT Astra), `A_STAGE1_SOURCES.md` (source agent), `round2/VERDICT_opus.md`, `parts.md`, legacy `model.py`, `options_study.py`, `trials.py`, `gates.py`, and HS `docs/sim_standards.md` v4. This file repeats neither the baseline rebuild nor the parts search. No flights, seeds, geometry, hardware or powered tests. None is approved by this review.

Method: I re-derived the legacy full-throttle point with my own script (`%TEMP%\opencode\stage1_review\f1_check.py`, `f1_extra.py`, Python 3.12.10, run with `-I`). The script uses bisection on loaded voltage, not the project's 12-step averaging. It does not import the project's code. Inputs were copied by hand from `legacy/options_study.py:20,22,112-113` and `legacy/model.py:16,35,156-162`.

## Claim check

| Claim | Who | My check | Result |
|---|---|---|---|
| The legacy model gives 44.573 N at half charge for A11w | Protocol :23; Baseline :7 | Own bisection gives 44.573 N at SOC 0.5, 29.28 V, 73.32 A | CONFIRMED |
| 44.573 N is a half-charge model estimate, not measured thrust and not F1 | Protocol :23; Sources :7 | F1 is defined at the lowest charge reached above 60° nose-up (`sim_standards.md:34`). Half charge is not that state | CONFIRMED |
| F1 requirement is 48.63 N at 3.96727 kg and 49.86 N at +100 g | Protocol :23; Baseline :30; Sources :7 | 1.25 × 3.96727 × 9.80665 = 48.632 N; at 4.06727 kg it is 49.858 N | CONFIRMED |
| The mass ceiling at unchanged thrust is 3.63615 kg | Baseline :30 | 44.573 / 12.2583 = 3.6362 kg | CONFIRMED |
| A 10% thrust gain misses the +100 g case by 0.828 N | Baseline :30 | 1.10 × 44.573 = 49.030 N, against 49.858 N | CONFIRMED |
| "At least 10% more thrust for at most +100 g" is enough to reopen A | `round2/VERDICT_opus.md:16,28` | By the same arithmetic it still fails 1.25 even at half charge (T/W 1.229) | WRONG (the protocol already says not to screen on it, :23) |
| Formal F1 fails at 44.57/(3.967·g) = 1.146 | `round2/VERDICT_opus.md:10` | The ratio arithmetic is right, but it is evaluated at half charge, and the lowest nose-up charge is UNKNOWN. This is a static-screen fail, not a formal F1 result | Arithmetic CONFIRMED; "formal F1" WRONG as labelled. Baseline :38 says the same |
| The sensitivity rows at 20%, 80%, 2×R, zero R and f 0.90/1.03 | Baseline :22-28 | My script gives 42.37 N (20%), 48.49 N (80%) and 41.40 N (2×R) | CONFIRMED (the rows I recomputed) |
| Hot installed thrust is 50.154 N at the coded 31.28 V point | Baseline :32 | 61.5 × (1.11/1.225) × 0.90 = 50.154 N | CONFIRMED |
| `trials.py` uses absolute pitch above 60°, which also counts nose-down | Baseline :38 | `round2/reference/legacy/trials.py:62` applies `np.abs(np.arcsin(...)) > 60°` | CONFIRMED |
| Current margin is 9.48 A below the 82.8 A motor peak | Baseline :38 | True at half charge only (73.32 A). The legacy model reaches 84.65 A at full charge and crosses 82.8 A above SOC 0.941 (NEW, below) | CONFIRMED for the stated point; incomplete as an F9 screen |
| The seller row is 6,276 gf = 61.55 N at 31.28 V, 81.52 A; the code uses 61.5 N and 81.5 A | Sources :17; Baseline :14 | 6.276 × 9.80665 = 61.547 N. The code rounds it 0.08% low | CONFIRMED (seller page not reopened by me) |
| EMAX Option 2 draws 82.84 A, which must not be rounded under 82.8 A | Sources :19 | 82.84 > 82.8 | CONFIRMED |
| The seller rows do not state duration, temperature, density, pack, ESC, rig or uncertainty | Sources :24 | Not re-opened by me. Nothing in the repo records these conditions | NOT CHECKED at source; consistent with repo |
| The pack is the legacy 12S resistance scaled to 8S (18.556 mΩ); there is no pack-specific sag data | Baseline :12-13; VERDICT :13 | 0.035 × (8/12)² + 0.003 = 0.018556 Ω. The SOC curve is the generic legacy table. The Pichler swap changed mass only | CONFIRMED |
| JCGM 100:2008 is general uncertainty guidance, with no pass criteria and no thrust-stand procedure | Sources :38 | Opened https://www.bipm.org/en/doi/10.59161/JCGM100-2008E and https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf. The scope covers evaluating and expressing measurement uncertainty. It sets no acceptance limits | CONFIRMED |
| NASA-STD-7009 governs the credibility of models and simulations, with no project limits | `sim_standards.md:78` | Opened https://standards.nasa.gov/standard/NASA/NASA-STD-7009: "Standard for Models and Simulations", revision B, 03/05/2024, status active. I loaded the PDF (https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf), but I do not quote its scope paragraph here and did not check it word for word | Title, revision and status CONFIRMED; scope wording NOT CHECKED |

## New results (NEW, UNCHECKED: another agent must recheck them before they are used)

All are calculated with the legacy model, which is an assumption and not a measurement. Inputs:
- seller row t0 = 61.5 N, v0 = 31.28 V, i0 = 81.5 A;
- ring gain 0, thrust factor 1;
- assumed: voltage exponent 1.785, current exponent 1.6, installation factor 0.90, density 1.11 kg/m³ scaled linearly from 1.225;
- assumed pack: 8S, 7.5 Ah, R = 0.018556 Ω;
- assumed per-cell rest curve at SOC 0 to 1: 3.30, 3.65, 3.72, 3.76, 3.79, 3.83, 3.88, 3.95, 4.02, 4.10, 4.20 V;
- mass 3.96727 kg (A8 ledger), g = 9.80665.

1. **Full-throttle thrust by SOC:**

   | SOC | Thrust | T/W | Thrust factor needed (A8) | Factor needed (+100 g) |
   |---:|---:|---:|---:|---:|
   | 1.0 | 52.32 N | 1.345 | 0.93 | 0.95 |
   | 0.8 | 48.49 N | 1.246 | 1.003 | 1.028 |
   | 0.5 | 44.573 N | 1.146 | 1.091 | 1.119 |
   | 0.36 | 43.53 N | 1.119 | 1.117 | 1.146 |
   | 0.16 | 41.82 N | 1.075 | 1.163 | 1.192 |

   Each extra 100 g adds about 0.0275 to the factor needed at SOC 0.5.
2. **Crossover charge.** The model meets 1.25 only above SOC 0.809 at A8 mass, and above SOC 0.881 at +100 g. Nose-up flight above 60° at landing cannot be at that charge if F2 is kept.
3. **Likely limiting state.** F2 (`sim_standards.md:35`) requires at least 20% of usable energy left, where usable is 80% of nominal. The landing floor is SOC 0.16 if usable is counted from zero. It is SOC 0.36 if the 20% reserve sits below usable. The wording does not settle which, so it is UNKNOWN. The gap at landing is 11.7-16.3% (14.6-19.2% at +100 g), not the 9.1% quoted at half charge. This bounds the case only if the aircraft lands near the F2 floor. The actual lowest nose-up SOC comes only from a mission run, and that was NOT RUN.
4. **F9 at full charge.** The model draws 84.65 A at SOC 1.0 and crosses the 82.8 A motor peak above SOC 0.941, at 31.59 V loaded. The highest current occurs at the start of the mission, not at half charge.
5. **Density law.** The model scales thrust linearly with density at fixed voltage. Momentum theory at fixed shaft power scales it as ρ^(1/3). Applying that instead gives 47.6 N at SOC 0.5, against 44.57 N. The 3 N spread between these two assumptions is as large as the gap being judged. Neither law has been checked for this motor and propeller.
6. **Other sensitivities at SOC 0.5:**
   - installation factor 0.85 gives 42.10 N; 0.95 gives 47.05 N;
   - voltage exponent 2.0 gives 43.94 N; 1.6 gives 45.12 N.

## Concerns

1. **Wrong state for the headline gap.** Every reopen number the project quotes (44.57 N, +9.1%, +11.9%) sits at half charge. F1 is judged at the lowest nose-up charge, which for a tailsitter is at or near landing. Under the same model that state is lower and the gap is larger (item 3).
2. **Legacy pack.** F1 says pack resistance and the rest curve are "listed in the model sheet" (`sim_standards.md:34`). The listed values are generic legacy values scaled from 12S. None is a Pichler C7384 value. Sag at the landing state therefore rests on unsourced numbers.
3. **Bench transfer is not defined.** The seller row gives no ambient temperature, density, duration, pack, ESC, rig or uncertainty (Sources :24). Corrections applied without those conditions may count the same loss twice or leave one out:
   - the 0.90 installation factor has no recorded source;
   - the linear density ratio is an assumption;
   - nothing models 45 C motor, ESC and pack heating. Hot-pack sag is not separated from the air-density effect.
4. **Current and duration.** F9 has no verified duration or temperature limit (`sim_standards.md:42`). The 82.8 A motor peak carries no stated duration (Sources :22). The 110 A ESC figure was not rechecked (HTTP 429, Sources :29). The full-charge state exceeds 82.8 A in the model (item 4).
5. **Mass inputs.** The motor mass is a 175 g allowance against a seller-listed 171 g. The propeller's 21 g is an allowance for no named SKU. Any candidate must carry its own mass into the factor table above, because the requirement is mass-dependent.
6. **Measurement uncertainty.** JCGM 100 only says how to state uncertainty. A future bench result counts toward F1 only if its lower bound, after the documented corrections, clears the mass-dependent threshold at the limiting state. No uncertainty can be computed from the seller rows.

## What would justify moving past Stage 1

Stage 1 may close in one of two ways. A closure as BLOCKED is not a pass, and it does not make A eligible for the later stages.

**Close with a candidate.** All of the following are needed for one named motor, propeller, ESC and pack set:
- thrust, loaded voltage and current measured for that set, with the rig, ambient temperature, pressure, duration and uncertainty recorded;
- a stated correction to 45 C and 1.11 kg/m³, applied once;
- pack-specific resistance and a rest curve at the limiting SOC;
- installed thrust at the limiting state, minus its uncertainty, of at least 1.25 × (candidate mass) × g;
- current at or below min(motor, ESC) listed limits at every state, including full charge, with the duration recorded. Thermal checks stay separate and unsettled, per F9.

**Close as BLOCKED.** This is the protocol's option at :23. Record the gap as quantified above. At A8 mass the thrust factor needed on the legacy half-charge figure is at least 1.091, and 1.117-1.163 at the F2-floor landing states. Each 100 g adds about 0.0275. All of this is under the assumed legacy pack.

The current package supports only the BLOCKED closure. The baseline already recommends that (:40).

## Final answer

The legacy 44.57 N is reproduced correctly, and so are the F1 thresholds of 48.63 and 49.86 N. But 44.57 N is a half-charge number from a generic pack model. F1 is judged at the lowest charge while nose-up, near landing. Under the same model the shortfall there is roughly 12-16%, not 9%. The "10% more thrust for 100 g" rule from round 2 fails even at half charge, so it cannot be used. No seller data matches the project's F1 conditions, and the actual Pichler pack's sag is unknown. The same model also puts full-charge current above the 82.8 A motor limit. Stage 1 should close as BLOCKED with the gap quantified. It has no candidate to carry into Stage 2.

**Still unknown:**
- the real lowest nose-up SOC, which needs a mission run;
- the Pichler pack's resistance and rest curve;
- the seller bench conditions and uncertainty;
- the correct density and temperature correction for this propeller;
- the basis for the 0.90 installation factor;
- current duration limits for the motor and ESC;
- the exact propeller SKU and mass;
- Iraq availability;
- the exact wording of the NASA-STD-7009B scope paragraph.

## Verdict: REVISE

The baseline's reproduction and its BLOCKED recommendation are sound. The Stage 1 criteria and the record around them need these corrections:

1. In `round2/VERDICT_opus.md:16,28`, mark the "≥10% for ≤100 g" reopen rule as superseded and wrong. It still gives T/W 1.229 < 1.25 at half charge.
2. In the Stage 1 closeout, state the gap at the F1 state, not only at half charge:
   - half charge: factor ≥ 1.091 (A8), plus about 0.0275 per 100 g;
   - F2-floor landing states: 1.117-1.163 (1.146-1.192 at +100 g).
   - Label all of these as legacy-model calculations.
3. Relabel `round2/VERDICT_opus.md:10` as a half-charge static-screen fail, not a formal F1 fail.
4. Record that F1 and F9 reporting must use nose-up pitch above 60°, not absolute pitch (`trials.py:62`), before any formal F1 run.
5. Extend the F9 screen to full charge. The legacy model gives 84.65 A, above 82.8 A, at SOC above 0.941.
6. Require the bench conditions (temperature, density, duration, pack, ESC, rig, uncertainty) before applying the installation and density factors. State that the density law is an assumption with a ±3 N effect.
7. Replace, or flag as unsourced, the legacy pack resistance and SOC curve in the model sheet until Pichler-specific data exist.
8. Have the two F2 interpretations (landing floor SOC 0.16 or 0.36) resolved by whoever owns `sim_standards.md`. Do not pick one here.

LIMITS: No simulation of the mission, F1-F9 gates, stress tests or thermal checks was run. The only calculations are my static legacy-model re-derivation, and its results are NEW, UNCHECKED until rechecked. I did not reopen the EMAX, Hobbywing or Pichler pages. I did not quote the NASA-STD-7009B scope text. I did not inspect Stages 2-5. No seeds were allocated. No repo file other than this one was written. No failed runs.
