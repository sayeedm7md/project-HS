# Tests for the half-scale demo model, fixed before the final flights

31 December 2026 | Claude | Version 1

The demo stands on a table and does not fly. Two simulations go with it:

1. **D1, the aircraft it represents.** The same printed parts plus the flight parts the demo leaves out, flown through every test the full design had to pass.
2. **The stand.** The parts the committee will see, from hand tilt to vane movement, and the battery that runs them.

## D1 flights

The rules are those of `docs/sim_standards.md` version 4: same mission (60 m height, 2 x 1 km, 60 s hover), same gates F1 to F9, same checks V3 and V4, same 8 stress tests, same random ranges, same definition of a full pass. The wind is not made weaker for the smaller aircraft.

3 things differ, each because of size:

- Centre of gravity shift is 5 mm instead of 10 mm, which is the same share of the length.
- F9 uses the weakest part of the demo's power line, the flight pack: 30 A.
- 400 random missions, seeds 5000 to 5399, flown once. Controller tuning uses seeds 0 to 23 only.

V1 (JSBSim against NASA check cases) and V2 (trim regression) test the simulator, which is unchanged, so their results carry over.

If the final flights fail a gate, the failure is reported. A design change after that needs new seeds.

## Stand tests

| ID | Quantity | Limit (project choice) |
|---|---|---|
| B1 | Time from a 20 deg hand tilt to 90% of the vane movement | 0.30 s or less |
| B2 | Vane angle error once still | 2 deg or less |
| B3 | Vane shake while the model is still | 0.5 deg rms or less |
| B4 | Lowest battery voltage with everything moving | 9 V or more; the regulator needs 8 V |
| B5 | Highest battery current averaged over 1 s | 3 A or less, the working limit of the 3-cell pack sold locally |
| B6 | Run time with the demo repeated without a pause | 45 min or more |
| B7 | Sideways push at the wing tip that tips the stand | 5 N or more |

1,000 virtual builds with spread in servo speed, linkage play, sensor noise and offset, and cell capacity. 95% of the builds must pass each limit.

## What we may claim

Results are called "simulated". Nothing has been measured. The stand can later be measured with a phone camera at 240 frames per second (B1, B2) and a multimeter (B4, B5), which would be the first real data in this project.
