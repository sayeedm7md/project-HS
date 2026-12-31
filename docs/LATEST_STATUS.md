# Project HS: latest work and where it stopped

31 December 2026. Branch `work/claude`. The half-scale demo is on `demo/half-scale`.

Everything here is simulated or calculated. Nothing has been built, measured or flown.

## The aircraft today

Unarmed relay drone, about 1 m long and 4.1 kg. It takes off standing on its tail and flies like a plane. One fan at the back, four pairs of steering vanes below it.

The current trial design is **C5**: narrow 1.6 m wing, four bent arms holding the fan ring, wide legs, no tail fins. It is not confirmed as the final design. C4 (tube frame, tail fins) is kept to compare with.

| Same 400 random missions, wind 0 to 8 m/s | C4 | C5 |
|---|---|---|
| Reached the ground under control | 390 | 391 |
| Then fell over on the ground | 133 | 70 |
| Passed every check | 191 | 126 |
| Battery left in calm air | 31.6% | 28.6% |
| Mass | 4,023 g | 4,133 g |

C5 lands better. C4 uses less energy and passes more checks. Neither reaches the project's own target.

Open the 3D model: `c3_viewer/HS-C5.html`. Numbers: `flight_sim/results/C5_*.json`.

## What was finished since C5

- **Source search on ring fans:** 132 records, 114 separate sources, checked by a second reviewer. The search is not exhaustive. See `docs/ring_research/SHORTLIST.md`.
- **Wind in open areas of Iraq, December to May:** daytime average is about 4 to 5 m/s in the centre and south. It passes 7 to 8 m/s about 10% of the time. These are weather-model values, not station measurements. See `docs/ring_research/IRAQ_WIND.md`.
- **Simulator:** it can now include weaker or stronger side push on the fan, side wind reaching the vanes, thrust lost by the vanes, and larger vane travel. C4 and C5 give exactly the same results as before.

## Where it stopped

The next step is to simulate three layouts on the same missions. **None of them has been flown in the simulator yet.**

| Option | Layout |
|---|---|
| A | Open 10-inch or 11-inch propeller with tail fins |
| B | Large ring, 254 mm inside and 140 mm long, no fins |
| C | The same ring with small fins |

Each will be compared on flight performance, looks and how hard it is to build, with bent legs and with tube-frame legs. The user then chooses. The main design does not change before that.

## Half-scale demo

The files are on `demo/half-scale`. The model stands on a table and does not fly. The table-stand simulation passed its seven checks with an older servo choice. The flight controller was tuned after the last full flight check, so that check must be run again.

## Known problems

- The default branch uses the names C4 and C5 for different aircraft (C3 with an inlet guard and extra parts). The two lines of work are not merged.
- That work found about 0.2 kg of parts missing from the mass estimate used here. They still need to be added.
- The simulator does not model the fan's own wake during descent.
- No matched test of a ringed and an open fan was found at this size and cruise speed.
