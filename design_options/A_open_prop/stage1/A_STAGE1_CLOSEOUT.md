# Design A propulsion review: blocked

1 January 2027. The finned round-2 layout has no documented powertrain that clears the propulsion screen. Do not advance it to the landing-frame stage. Formal F1 and F9, thermal checks and new missions are NOT RUN.

| Static legacy-model case | Thrust | Full-throttle current | Extra thrust needed at 3.96727 kg |
|---|---:|---:|---:|
| Full charge | 52.32 N | 84.65 A | None in this static case |
| Half charge | 44.57 N | 73.32 A | 9.1% |
| 36% charge sensitivity | 43.53 N | 71.78 A | 11.7% |
| 16% charge sensitivity | 41.82 N | 69.25 A | 16.3% |

The lead session independently recalculated these rows using the 12-step voltage iteration documented in the [baseline audit](A_STAGE1_BASELINE.md); they agree with the [Opus review](A_STAGE1_REVIEW.md) to the shown precision. The required thrust is 48.63 N, or 49.86 N with 100 g added. The earlier 10%/+100 g heuristic falls short even at half charge and is superseded. The 84.65 A estimate exceeds the published 82.8 A motor peak. The current limit's duration remains unverified.

The 16% and 36% rows are sensitivity cases, not observed landing charges or interpretations adopted for F2. Before a formal run, record which energy accounting the project uses and check that F1 samples only nose-up pitch above 60 degrees. F9 must cover the whole mission, including the full-charge start. Substituting the proposed fixed-shaft-power density sensitivity yields 47.60 N at half charge; the seller's test setup does not establish which correction applies, and neither figure is a measurement of installed thrust.

The [source record](A_STAGE1_SOURCES.md) identifies a higher-thrust 12S bench combination, but documents neither its complete installed mass nor a compatible pack at the relevant charge. The original pack's resistance and rest-voltage curve remain generic. Reopen propulsion with evidence for an exact motor, propeller, ESC and pack set, including installed thrust/current, loaded voltage, test conditions, measurement uncertainty and current duration. Compare against the mass-dependent requirement and component limits at the relevant states. No prior result, seed reservation or shared design was changed.
