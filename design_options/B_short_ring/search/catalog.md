# Parts catalog for the relay drone design search (1 January 2027)

Full fields, URLs and notes are in `catalog.json`. Nothing was bought and no seller was contacted.

## Read first

- Every thrust, current and mass figure is a maker or seller claim. I found no independent bench test for any row. Static thrust without a ring or vanes.

- Some motor rows give only a nominal voltage (32 V or 29.6 V). `voltage_source` says which. Do not treat those as measured v0.

- Internal resistance is null for every pack.

- No 12 in combination with a readable 8S table was found.

- Propeller mass is known only for the HQ 11 in (32 g, and the page does not say it is the bench prop). All others are null.

- Availability in Iraq: only the MG90S servo has a listing. No 4S pack of 6 Ah or more was found locally. Shipping to Iraq was not confirmed for any seller.

- WORKING_RULES rule 11 (available, shippable to Iraq, or buildable): every row is seller-found, but only the MG90S has a Baghdad listing. Shipping to Iraq is unconfirmed for all other rows, so none of them yet meets the rule.

- sim_standards F9 limits motor current to the lower of the motor and controller limits. Motor current limits are not recorded in this catalog, so F9 cannot be judged from it.

## Motors and propellers

| Combination | N | V | A | g/W | motor g | prop g | USD | voltage |
|---|---|---|---|---|---|---|---|---|
| EMAX ECO II 3220 700KV + Gemfan 1050 3-blade | 56.34 | 31.32 | 76.58 | 2.4 | 171 | null | 68.99 | measured column |
| EMAX ECO II 3220 700KV + HQ 1145 3-blade | 61.55 | 31.28 | 81.52 | 2.46 | 171 | 32.0 | 68.99 | measured column |
| EMAX ECO II 3220 700KV + HQ 1050 3-blade | 58.62 | 31.26 | 82.84 | 2.31 | 171 | null | 68.99 | measured column |
| T-Motor Velox V3120 700KV + HQ 1145 3-blade | 61.15 | 31 | 77.34 | 2.6 | 148.1 | 32.0 | 49.9 | maker column, whole volts |
| T-Motor Velox V3120 700KV + T-Motor T10.5x5 3-blade | 59.11 | 31 | 79.41 | 2.45 | 148.1 | null | 49.9 | maker column, whole volts |
| T-Motor Velox V3120 700KV + HQ 1050 3-blade | 57.59 | 31 | 76.84 | 2.47 | 148.1 | null | 49.9 | maker column, whole volts |
| iFlight XING2 3616 760KV + HQ 11x4.5x3 | 59.37 | 31.22 | 78.57 | 2.47 | 166.3 | 32.0 | 59.99 | measured column |
| iFlight XING2 3616 760KV + Gemfan 1050 3-blade | 52.45 | 31.31 | 78.2 | 2.18 | 166.3 | null | 59.99 | measured column |
| AOS Supernova 3220 700KV + Gemfan 1050 3-blade | 57.46 | 32.0 | 66.1 | 2.77 | 170 | null | 59.99 | nominal 32 V only (no per-row voltage) |
| AOS Supernova 3220 700KV + HQ 1050 3-blade | 57.38 | 32.0 | 69.2 | 2.64 | 170 | null | 59.99 | nominal 32 V only (no per-row voltage) |
| Xnova Cinelifter 3220 700KV + HQ 10x5x3 | 50.6 | 29.6 | 67.0 | 2.6 | 155 | null | 71.99 | nominal 29.6 V |
| EMAX ECO II 3115 640KV + HQ 10x5x3 | 49.13 | 32.0 | 62.3 | 2.51 | 106 | null | 26.99 | nominal 32 V only (no per-row voltage) |
| EMAX ECO II 3115 640KV + Gemfan 1050 3-blade | 48.15 | 32.0 | 58.1 | 2.64 | 106 | null | 26.99 | nominal 32 V only (no per-row voltage) |
| EMAX E3 3115 640KV + HQ 1050 3-blade | 46.68 | 32.0 | 58.2 | 2.56 | 111 | null | 49.89 | nominal 32 V only (no per-row voltage) |
| EMAX E3 3115 640KV + Gemfan 1050 3-blade | 45.5 | 32.0 | 54.3 | 2.67 | 111 | null | 49.89 | nominal 32 V only (no per-row voltage) |
| T-Motor Velox V3115 640KV + T-Motor T10.5x5 3-blade | 47.04 | 31 | 61.83 | 2.5 | 113.3 | null | 45.9 | maker column, whole volts |
| T-Motor Velox V3115 640KV + HQ 1050 3-blade | 46.02 | 31 | 60.77 | 2.49 | 113.3 | null | 45.9 | maker column, whole volts |
| UM3220 700KV + 10.1x5.5x3 | 41.7 | 29.6 | 64.0 | 2.24 | 148.0 | null | 67.99 | nominal test voltage |
| UM3220 700KV + 10x4.5x3 | 42.69 | 33.6 | 59.0 | 2.2 | 148.0 | null | 67.99 | nominal test voltage |

At full throttle the T-Motor V3120 with HQ 1145 gives about the same thrust as the design's EMAX 3220 (6236 g against 6276 g), with about 4 A less current and 23 g less motor (claims from two different makers' benches, so treat the difference as uncertain).

## Battery packs (per pack; two in series)

| Pack | mAh | pair g | L | W | H | C | USD | EUR | 70 A |
|---|---|---|---|---|---|---|---|---|---|
| Tattu 6750 4S 25C XT90 | 6750 | 1116 | 138 | 42 | 43 | 25C cont / 50C burst | null | 99.99 | claimed (C rating) |
| Gens ace G-Tech 6750 4S 60C hardcase | 6750 | 1188 | 138 | 46 | 49 | 60C | null | 89.99 | claimed (C rating) |
| Gens ace G-Tech 6750 4S 60C PC case | 6750 | 1302 | 181 | 49 | 34 | 60C | null | 99.99 | claimed (C rating) |
| Gens ace G-Tech 7000 4S 60C | 7000 | 1176 | 138 | 46 | 49 | 60C | null | 65.99 | claimed (C rating) |
| Gens ace Redline 6300 4S HV 140C | 6300 | 896 | 138 | 46 | 37 | 140C | null | 129.99 | claimed (C rating) |
| Zeee 4S 6500 80C hardcase | 6500 | 1224 | 138 | 47 | 48 | 80C | 67.99 | null | claimed (C rating) |
| Zeee 4S 6000 100C soft (2-pack) | 6000 | 1160 | 154 | 48.5 | 34.5 | 100C | 59.5 | null | claimed (C rating) |
| CNHL Racing 8000 4S 120C hardcase | 8000 | 1304 | 139 | 47 | 48 | 120C | 88.99 | null | claimed (C rating) |
| CNHL Racing 6200 4S 90C | 6200 | 1202 | 160.5 | 46 | 39 | 90C cont / 180C burst | 63.99 | null | claimed (C rating) |
| CNHL Racing 5200 4S 90C | 5200 | 1048 | 160 | 45 | 37 | 90C cont / 180C burst | 37.99 | null | claimed (C rating) |
| CNHL Black 5000 4S 65C | 5000 | 1042 | 147 | 51 | 35 | 65C | 53.99 | null | claimed (C rating) |
| CNHL G+Plus 5000 4S 70C XT90 | 5000 | 984 | 148 | 51 | 33 | 70C cont / 140C burst | 54.99 | null | claimed (C rating) |
| Ovonic Rebel 6000 4S 100C | 6000 | 1110 | 138 | 47 | 49 | 100C | 43.68 | null | claimed (C rating) |
| Ovonic 6500 4S 50C hardcase | 6500 | 1044 | 139 | 47 | 49 | 50C | 48.56 | null | claimed (C rating) |
| Tattu 6000 4S 35C | 6000 | 1180 | 147 | 45 | 43.3 | 35C cont / 70C burst | 118.99 | null | claimed (C rating) |
| Lumenier 6000 4S 35C | 6000 | 1080 | 135 | 40 | 45 | 35C | null | null | claimed (C rating) |
| CNHL Long Range 5000 4S1P 21700 Li-ion | 5000 | 593.0 | 73.5 | 43 | 43 | null | 69.99 | null | NO: page gives 25 A / 40 A cell-level conditions only |
| Upgrade Energy RED V4 4S2P 10Ah | 10000 | 1190 | 145 | 43 | 43 | 2.5C | 147.0 | null | NO: 25 A continuous stated |

- Size check uses nominal sizes: length up to 185 mm, cross-section 52 x 47 mm, pack may be turned. Several rows have 0 to 1 mm margin, and sellers state tolerances of 1 to 5 mm. Measure before committing.

- No Li-ion pack found that gives 70 A continuous. The two Li-ion rows are listed so the search does not use them.

## Servos

| Servo | g | s/60 | kg.cm | V | USD | Iraq |
|---|---|---|---|---|---|---|
| Tower Pro MG90S | 13.4 | 0.08 | 2.2 | speed 6.0 V, torque 6.6 V (4.8 V: 0.10 s, 1.8 kg.cm) | null | verified_listing |
| Tower Pro MG92B | 13.8 | 0.08 | 3.5 | 6.0 V (5.0 V: 0.13 s, 3.1 kg.cm) | null | likely_guess |
| EMAX ES08MA II | 12 | 0.1 | 2.0 | 6.0 V (4.8 V: 0.12 s, 1.6 kg.cm) | 13.49 | unknown |
| EMAX ES3054 | 20.1 | 0.13 | 3.5 | 6.0 V (4.8 V: 0.15 s, 3.0 kg.cm) | 11.99 | unknown |
| Hitec HS-65MG+ | 12.5 | 0.11 | 2.2 | 6.0 V (4.8 V: 0.14 s, 1.8 kg.cm) | 44.99 | unknown |

Speeds are no-load claims. Under vane load the servo will be slower.

## Speed controllers (8S)

| ESC | A | g | USD | Iraq |
|---|---|---|---|---|
| iFlight Blitz E80A 2-8S | 80 | 9.5 | 85.49 | unknown |
| Skystars Jupiter 80A 2-8S | 80 | 15 | 53.99 | unknown |
| Lumenier Siege 100A 3-8S | 100 | null | 79.99 | unknown |
| Hobbywing Platinum 80A V5 (3-8S) | 80 | null | 93.99 | unknown |
| TBS Lucid 90A 3-12S (does not strictly meet 80 A continuous) | 70 | 19 | 74.99 | unknown |

- These are small FPV boards. Their 80 A figures assume strong airflow. Several motor rows draw 77 to 83 A at full throttle, which leaves no margin on an 80 A part.

- The XXD 80 A sold in Baghdad states no voltage limit, so it is not listed. Do not run it on 8S without a stated rating.

## Not covered

SunnySky X3520 (page says 6S max), MN4014 (test page gave no readable numbers), MAD HUNTER 3220 (mostly 7 to 10 in 2-blade data), APD, T-Motor and Flycolor speed controllers (pages not reached). Web search was unavailable (HTTP 402, then rate limit), so coverage is limited to pages I could open directly.
