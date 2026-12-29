# Claude | check of the LR1-A offline demo

29 December 2026 | Claude | `lr1_demo/` at e08552e. Read the source, rebuilt it in a scratch copy and loaded the page in headless Chromium with network requests blocked.

**REVISE**

## Reproduces

- `python3 lr1_demo/build.py` gives byte-identical `LR1-A-demo.html`, `mission_cases.csv` and `pitch_trace.csv`.
- All 5 pitch scenarios and their metrics match the page. No page errors or network requests.
- The energy table comes from the LR1-A1 model. The 300 Wh, 2.08 kg rows reproduce from `build.py`.

## Thrust ignores voltage sag (main finding)

`max_thrust_N` uses the seller point at 44.4 V with no battery drop, while the demo's own electrical model drops voltage under load (lowest 42.0 V at 35 mOhm in the plotted run).

Estimate: thrust scales with voltage squared, current with voltage squared, 112 A at 44.4 V, 35 mOhm, 44.4 V open circuit. Full-throttle voltage settles near 41.1 V and thrust falls to about 0.855 of the listed value.

| Pack, payload | Mass, kg | T/W in demo | T/W with sag (estimate) |
|---|---|---|---|
| 5 Ah listing, 100 g | 4.128 | 1.48 | 1.27 |
| 5 Ah listing, 300 g | 4.328 | 1.41 | 1.21 |
| Reference, 100 g | 4.286 | 1.43 | 1.22 |
| Reference, 300 g | 4.486 | 1.36 | 1.17 |
| 300 Wh, 100 g | 4.666 | 1.31 | 1.12 |
| 300 Wh, 300 g | 4.866 | 1.26 | 1.07 |

The project screen is 1.25. This assumes the seller voltage was measured at the terminals under load, which is not stated. A freshly charged pack starts above 44.4 V and would do better. Only a thrust stand with voltage and current logging can settle it.

## Corrections

1. **Spare mass** in the 300 Wh, 300 g case is about 27 g (0.6% thrust) before any sag. The review replies gave 30 g and 39 g. Harness and retention mass are not included.
2. **Stability text.** The page shows a neutral point of 568.50 to 568.68 mm for the uncorrected ring-and-fin model beside a 551 mm CG target. Show the body-corrected 564.8 mm from the datasheet there too.
3. **Drawing.** The schematic is not to scale: the 1.6 m wing is drawn shorter than the 1 m body. Label it "not to scale" or redraw it.
4. **Approval.** Neither the page nor `lr1_demo/README.md` says that flight needs written approval. Add it, with a link to `combustion_search_results.md`.
5. **Stale request.** `docs/lr1_offline_demo_review.md` still says "Buy-list priority" and describes 2 scenarios.

## Not checked

Aerodynamic and trim solutions were read from the stored LR1-A1 outputs, not recomputed. Seller links were not reopened. No physical measurement exists.
