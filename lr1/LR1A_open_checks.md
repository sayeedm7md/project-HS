# LR1-A open checks

Nothing below has been measured. Ordered by effect on the design.

| # | Check | Why it matters | How it could be done | Owner |
|---|---|---|---|---|
| 1 | Fan thrust and power at 5 to 15% throttle, static and with airflow | Range moves from 14 to 47 km radius across the assumed efficiency band | Thrust stand; airflow from a duct blower if available | team |
| 2 | Duct lip moment in crosswind | Not in the transition model; can limit hover wind and transition | Fixed gimbal rig with guard and blower, after safety review (no hand-held or string tests, per shared review) | team + supervisor |
| 3 | Wing through stall and reattachment, 15 to 20 m/s | Weakest part of the transition model | CFD or wind tunnel; flight data later | team |
| 4 | Real masses and CG | CG range at 8% margin is narrow (5 to 15% margin = 559 to 541 mm) | Weigh printed parts, wing, pack | team |
| 5 | Battery pack | 60 to 64 A hover, about 30 A per cell, heat | Cell datasheet, pack build, discharge test | team |
| 6 | Relay size, mass and power draw | Payload bay 565 to 665 mm in a 75 mm body | Relay team interface record | relay team |
| 7 | Length limit endpoints (G1) | 1 m taken as nose tip to duct exit | College wording or supervisor | user |
| 8 | Powered neutral point (fan on) | VLM is fan off; hand estimate adds about 7 mm aft | Panel code with actuator disk, or test | team |
| 9 | Relay at station: loiter or hover | 2 min hover cuts optimistic radius from 47 to 15 km | Team decision | user + relay team |
| 10 | Ground handling | Tips over near 7 m/s wing face-on | Launch stand or wider feet | team |
| 11 | Wing structure | 1.6 m span, AR 9, root bending in hover gusts | Spar sizing | team |
