# A Stage 1: propulsion source record

1 January 2027. Scope: source collection for the unarmed university relay aircraft only. No simulation or hardware test was run. This is not a qualification, a candidate selection, or a prediction of an F1 pass.

## Reference and comparison boundary

The round-2 reference is the 700KV motor and 11-inch propeller below, two Pichler 4S packs in series, and the Hobbywing ESC. The project's nominal mass is 3.96727 kg. Its F1 requirement is 1.25 × mass × 9.80665 = **48.63 N**; with 0.100 kg added it is **49.86 N**. The protocol's 44.57 N is a legacy **model estimate** at half charge, not measured thrust or an F1 result. This source task did not independently reproduce that estimate or trace the legacy electrical model.

F1 is full-throttle installed static thrust at the project's 45 °C, 1.11 kg/m³ assumption, with sag at the lowest battery state reached while nose-up more than 60°. The manufacturer's rows below are **not** at established F1 conditions. No propeller larger than the existing 11-inch diameter is included. They compare documented motor/propeller pairs, not complete demonstrated aircraft powertrains.

## Manufacturer load-test rows

The same primary source was opened for every row: [EMAX ECO II 3220 specifications and load-test tables](https://emaxmodel.com/motor-detail-dark.html?motor=eco-ii-3220), accessed 2027-01-01. EMAX calls these load-test measurements and warns that battery, environment and installation affect results. All rows below are its 100% throttle rows. Thrust in newtons is converted from the manufacturer's gram-force figures using standard gravity, not an independently measured quantity.

| Role | Actual motor / propeller in EMAX table | V | A | Thrust, source g-force (converted N) | W; rpm | Change and limitations |
|---|---|---:|---:|---:|---|---|
| Unchanged reference | ECO II 3220 **700KV**, HQ 11 × 4.5, 3-blade | 31.28 | 81.52 | 6,276 (61.55 N) | 2,549.9; 16,392 | Same named motor/prop pair, not shown with A's ESC or pack |
| Option 1 | ECO II 3220 **700KV**, GF 10 × 5, 3-blade | 31.32 | 76.58 | 5,745 (56.34 N) | 2,398.5; 16,779 | Smaller prop, same motor; not an 11-inch equal-geometry comparison |
| Option 2 | ECO II 3220 **700KV**, HQ 10 × 5, 3-blade | 31.26 | 82.84 | 5,978 (58.62 N) | 2,589.6; 16,314 | Smaller prop, same motor; source variant specification rounds peak current to 82.8 A, so 82.84 A must not be silently treated as under that rounded limit |
| Option 3 | ECO II 3220 **500KV**, HQ 11 × 4.5, 3-blade | 47.32 | 71.56 | 7,242 (71.02 N) | 3,386.2; 18,010 | Different winding and **12S** configuration: not directly comparable to the existing 8S pack and cannot use those two packs as-is |

EMAX lists 171 g **including wires** for the motor family, and recommends 6–8S for 700KV and 12S for 500KV. It gives the 700KV peak as 82.8 A at 8S without a verified duration; this is not a verified continuous current. The A model used 175 g motor and 21 g propeller allowances; the latter is **not a verified mass for any specific propeller above**. It is not established whether the 171 g figure applies identically to both windings. ESC, battery, propeller exact product SKU and mass, connector and mounting masses, and total installed powertrain mass for each manufacturer's test are **not stated in the opened motor table**. The model's existing ESC and pack masses below must not be substituted as measured test-setup masses.

For all four rows: test duration and duty, motor/ESC temperature, ambient temperature, pressure, density, location, airflow, installed clearances, battery model/state of charge, source impedance, ESC model/settings, measurement instruments/calibration, repeats and uncertainty were **not stated in the opened table**. Static test setup is not described sufficiently here to assume it matches the installed aircraft. In particular, nominal 8S does not identify the terminal voltage at A's actual landing state; no density correction or thrust extrapolation is justified by this table alone.

## Existing pack and controller evidence

* **Pichler C7384, two packs:** project [parts.md](parts.md) records a seller's indexed specification of 4S, 7.5 Ah, 14.8 V nominal, 635 g each with cables and 139 × 47 × 48 mm. In series this is 8S, 7.5 Ah, 29.6 V nominal and 222 Wh nominal, with 1,270 g for packs alone. The cited [seller product page](https://www.rc-race-shop.de/pichler/c7384-lipo-148v-7500-hardcase) was not directly verified for this source record; a manufacturer battery test table, discharge duration, temperature, resistance versus state of charge and current, and production tolerances remain **unverified**. The 31.28 V EMAX row is not evidence that these packs produced it.
* **Hobbywing FlyFun 110A HV SBEC V5, item 30201700:** [parts.md](parts.md) records 110 A continuous, 6–14S, 180 g, and 92.7 × 45.6 × 27 mm, from its [Hobbywing Direct listing](https://www.hobbywingdirect.com/products/flyfun-v5-hv-esc?variant=18669856915571). The manufacturer-store page returned HTTP 429 on this check; these figures are previously recorded, not independently reverified here. The manufacturer motor table does not name this ESC. Its continuous rating does not prove installed cooling, motor heating, throttle response or system compatibility.
* Source comparisons include neither a proven alternative battery nor ESC. Adding a 12S-capable controller does not make the two existing 4S packs a 12S battery. All extra pack, cable, connector and mounting mass for that option is unknown.

## Iraq availability

**Not verified** for the exact motor, each named propeller, ESC, or the specified LiPo packs. EMAX's [shipping policy](https://shop.emaxmodel.com/pages/shipping-policy) was opened; an Iraq-specific route for these exact products was not established. The previously recorded [pack seller shipping table](https://www.rc-race-shop.de/versand-und-zahlung/) did not list Iraq, according to [parts.md](parts.md); that historical observation is not proof that no other shipper exists. Battery dangerous-goods delivery must be confirmed separately. No seller was contacted, and no price or stock is claimed.

## Measurement guidance and outstanding checks

[BIPM JCGM publications](https://www.bipm.org/en/committees/jc/jcgm/publications), opened 2027-01-01, identifies **JCGM 100:2008**, *Evaluation of measurement data — Guide to the expression of uncertainty in measurement*, and its 2026 amendment on nonlinearity. It is general measurement-uncertainty guidance, not a motor/ESC qualification or a prescribed thrust-stand procedure. A future test should define the measured quantities and model, document calibration, repeatability, resolution and relevant correlations, and report a defensible uncertainty; no uncertainty can be calculated from the source rows alone.

No directly applicable motor/ESC electrical test standard's official scope was established in this search, so none is invoked. Manufacturer ratings and a citation to the GUM are not evidence of standards compliance.

| Check | Status | Reason |
|---|---|---|
| Exact baseline motor/prop source row | FOUND | Manufacturer's table; setup incomplete |
| Same-source alternative motor/prop rows | FOUND | Three pairs above, 500KV requires a different voltage system |
| Actual pack and ESC in the manufacturer motor tests | NOT VERIFIED | Neither identified in opened EMAX data |
| Landing-state thrust under project F1 conditions | NOT RUN | No matched installed measurements or mission state |
| Current-duration and thermal suitability | NOT RUN | Duty, cooling and component temperatures missing |
| Iraq sourcing and LiPo transport | NOT VERIFIED | No exact confirmed route |
| Stage 1 closure or candidate pass | NOT DETERMINED | Source collection only; legacy estimate reproduction, mass-dependent integration and independent review remain |

No flight, new seed, simulation, or change to any shared design is implied by this record.
