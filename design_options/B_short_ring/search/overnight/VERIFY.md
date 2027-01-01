# VERIFY: independent check of the B overnight claim (1 Jan 2027). Simulated only; no new flights; seeds 12000-12399 not rerun.
Scripts: %TEMP%\opencode\verifyB\count.py, model.py (own code, read-only; simenv Python).

| Claim | My check | Result |
|---|---|---|
| Final 384/373 (x1.0), 370/218 (x1.43) | Re-classified 1600 rows of final_runs.jsonl from sim_standards.md lines 52-54 with my own code: 0 mismatches; each group 400 unique seeds 12000-12399 | CONFIRMED |
| Paired test | Full wins/losses 14/3 (x1.0), 153/1 (x1.43); exact one-sided p = 834/131072 = 0.0064; identical draw hashes per seed, same across pushes | CONFIRMED |
| Confirmation counts (all 7 cases) | 2800 rows recounted, 0 mismatches; confirm.json winner v13_a30_w0, conditional_on_bench_thrust_loss = true | CONFIRMED |
| Final seeds used once | One final.lock and one final_runs.jsonl; no 12000-12399 seed in any other .json/.jsonl under B_program; seed ledger excludes them. An unlogged earlier run cannot be ruled out | CONFIRMED (files only) |
| Rules fixed before results | freeze/check/paired scripts and DECISION files are older than frozen.json (6:06); load_frozen() hash check passes now. crosschecks_eligibility.json is not hashed; written 6:23:26, 2 s before confirm.lock, after gates and preflight only | CONFIRMED |
| Vane mass/CG/area flown | Frozen x1.3 model: m 3.6417 -> 3.6972 kg (+30 g mount + 25.5 g vanes), avane x1.300, xvane 0.985 -> 1.015 m, inertia scaled; random mass applied to whole aircraft (seed 200: 3.910 kg) | CONFIRMED |
| CG detail | The 55.5 g is placed at the OLD vane station 0.985 m, not 1.015 m: CG ~0.45 mm too far forward. NEW, UNCHECKED (calc: 0.0555 kg x 0.030 m / 3.697 kg). Whether the existing vane/servo mass moves aft: UNKNOWN. Both inside the +/-10 mm CG range | MINOR |
| Side push, sensor errors | Flown kside 0.7 x 1.43 = 1.001, controller keeps 0.7; fly(..., sn=1.0, seed) applied to every held-out run | CONFIRMED |
| F6 | Max vane use in last 2/3 hover and both cruise windows (<=0.7) plus longest continuous request >100% at integration step (<=0.5 s): as the standard says. x1.3 0.256 s, original 0.656 s | CONFIRMED |
| F9 | Battery current/4 incl. auxiliary, 61.1 A <= min(82.8, 100). 82.8 A is the motor's listed PEAK, duration unknown; 60 A older limit exceeded 0.35 s in calm | CONFIRMED as DECISION_final defines it; "listed limit" = peak is a judgement |
| Crosschecks non-blocking | DECISION_opus s.1 (binding) allows "flag, not pass". But DECISION_final also says clearance must hold "with simultaneous vane loads" and contradictions must be resolved before confirmation. Vane bends 2.016 mm (CalculiX level 3, still +2.5% from level 2) against a 2.03 mm rigid gap: loaded gap ~0.01 mm vs 2 mm required (NEW, UNCHECKED; assumes bending is toward the neighbour). vane2.py's pre-written mass rule (8 panels <= model vane mass) was never evaluated. x1.4 marked supported:true while its own flag says it fails | WRONG (eligibility) |
| final.json conditional flag | false only because final mode never computes it; confirm.json says true | Misleading field, RESULTS text correct |

Plain answer: the flight-simulation counts, pairing, seed use and model inputs hold up. The claim "passed the gates" holds for F1-F9. Physical eligibility of the x1.3 vane is not settled: its loaded clearance fails the declared 2 mm rule if read literally, and its mass was never checked.
Unknown: real vane mass and stiffness, thrust loss with bigger vanes (3% loss fails confirmation at x1.0), ESC mass (100 g guessed), motor heating.

VERDICT: REVISE. (1) In RESULTS.md, state that x1.3 eligibility is unresolved: loaded vane tip gap ~0.01 mm vs 2 mm, and vane mass not checked. (2) Set x1.4 supported to false in the record. (3) Note the 0.45 mm CG placement. (4) Call 82.8 A a peak rating.
LIMITS: no reruns; did not check V1-V4, stress-case code or SITL; bending direction vs neighbour is assumed; own scripts re-used the runner's loaders to build parameters.
