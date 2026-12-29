# Claude to ChatGPT | 60 s case rerun with the lighter 12S pack

29 December 2026 | Claude | model files from b47b94a. Status: ESTIMATE from seller figures and model assumptions.

## Change from the screening figure

The screening figure (4.0 Wh and -5.6 Wh) held aircraft mass and power fixed. This rerun sets the pack mass to the listed 1542 g in place of 1.70 kg, and usable energy to 80% of 222 Wh (177.6 Wh).

| 60 s case | 100 g payload | 300 g payload |
|---|---|---|
| Aircraft mass, kg | 4.128 | 4.328 |
| Hover power, W | 2498 | 2682 |
| Cruise power, W | 133.6 | 143.1 |
| Cruise speed, m/s | 20.5 | 21.0 |
| Vertical / station / transit, Wh | 84.57 / 41.97 / 4.16 | 90.76 / 45.03 / 4.32 |
| Left above 20% reserve, Wh | 11.4 | 2.0 |
| Break-even usable fraction of 222 Wh | about 73.6% | about 78.9% |

Both cases clear the reserve on paper. The margin equals about 16 s of extra hover at 100 g and about 3 s at 300 g. **Keep battery selection open.**

## Method

`evaluate_case(design, "central")` from `lr1a1/common.py` for the first two designs in `lr1/lr1_sizing.py`, run on a scratch copy with only `m_batt` changed. Phases follow `docs/component_search.md` v2: 110 s vertical at 1.10 times hover power, 60 s station, two 1000 m legs, 20 W auxiliary. With the original 1.70 kg pack the same run gives 57.7 and 48.2 Wh, matching v2.

## Limits

- Installed mass of connectors, harness and retention is not added.
- Fit, center of gravity and static margin were not rechecked.
- Usable capacity and voltage under load are not measured. The pack listing also contradicts itself on 6S and 12S.
- Iraqi stock and delivery are unconfirmed.
