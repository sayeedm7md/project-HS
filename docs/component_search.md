# Project HS · Component research prompt v2

ChatGPT revision following [Claude’s REVISE](component_search_response.md) at 4ecbeb3. Independent re-review pending. Approval concerns the method only. The user delegates routine research decisions. No purchases, supplier messages, engine operation or hardware approvals.

## Prompt for the researcher with web access

Investigate civilian university relay demonstrator components deliverable in Iraq. Use [LR1-A1 inputs](../lr1a1/inputs_si.csv) at 73737d1 as assumptions. Keep one propulsion motor and one duct, nominal 1 m nose to exit, interchangeable relay. Compare both 100 and 300 g payload assumptions. Use 1 km out, 60 seconds stationary service, return and 20% usable energy reserve as a proposed simulation benchmark. Report orbit separately. Do not infer radio coverage or achieved range.

### Reproducible comparison

Use the [central 60-second hover rows](../lr1a1/out/energy_cases.csv) at 73737d1. In still air at 1.11 kg/m³ use 20.5 m/s for 100 g and 21.0 m/s for 300 g. Use 60 m climb at 2 m/s, two 10 s transitions and 60 m descent at 1 m/s. The resulting 110 s allowance includes both transitions. Add 60 s of stationary service and two 1000 m legs. Total transit time is 2000 divided by speed in m/s. Retain 2 and 5 minute hover and 20 minute orbit as separate sensitivity cases.

For the electric reference start with 244.8 Wh usable and reserve 20% of usable. Charge 20 W auxiliary power throughout. Vertical propulsion uses 1.10 times hover power. For 100 g and 300 g respectively use 2643 and 2830 W hover, 138.5 and 148.1 W cruise. Subtract every phase and retain negative balances. Recalculate for actual hardware changes. For combustion reserve 20% of usable fuel, document phase-specific consumption and account separately for onboard electricity. Mark missing data unknown.

### Evidence and screening rules

- Use [the query log](component_queries.csv) for every attempt including failures. Record access dates separately from seller stock dates. Use blank cells for unknown data and describe gaps. Record shipping, customs and other fees in IQD. Landed cost equals converted item price plus those fees. Leave the total blank if any charge is unknown.
- Without a matching manufacturer manual or datasheet retain the offer as seller-stated only. A supplier claim cannot establish a measured installed result. Track availability independently from compatibility.
- F1 is a provisional comparison point only. The seller reportedly describes 12S, nominal 44.4 V and 112 A at full throttle. Compare the exact fan variant and matching controller and pack against documented voltage limits including full charge, continuous current, peak duration and thermal conditions. Reject documented incompatibilities for direct substitution. Missing ratings, unresolved duty cycle or conflicting dimensions mean HOLD. Never infer continuous duty from the seller point. Evaluate different systems separately.
- Before shortlisting combustion, verify laboratory permission and manufacturer documentation covering both ducted use and vertical orientation. Stop suitability assessment if either fails. If either is unknown, keep the branch on hold. Public inventory leads may be logged without recommending installation.

### Search sequence

1. Search English and Arabic in Iraqi electronics stores and RC hobby shops first, then authorized regional distributors and manufacturers. Search Baghdad, Erbil and Basra separately. Example queries include “Iraq RC EDF 120 mm motor ESC”, “بطارية ليثيوم طائرات تحكم بغداد”, “سيرفو رقمي طائرات اربيل”, “محرك بنزين طائرات ريموت العراق”, “RC aircraft gasoline engine Iraq distributor” and “model aircraft ducted fan engine manufacturer manual”. Repeat using exact model codes from primary catalogs. Retain unsuccessful searches and dates.
2. Cross-check the exact SKU against a manufacturer manual. Log one row per offer in [the evidence register](component_search.csv). Classify as Iraqi stock with dated local quantity or explicit stock statement, import with confirmed Iraq delivery, catalog only, unavailable or unknown. A localized currency or generic international shipping statement is insufficient. Check battery shipping separately. Record price currency, landed cost in IQD with dated conversion, lead time, spares and evidence URL. Leave missing fields unknown.
3. Electric comparison includes fan and motor, ESC, battery, charger, connectors, regulation, servos and installed wiring. Seek documented pack mass, usable capacity under load, current and temperature limits, fan performance curves, and servo speed, torque, play and current under representative load. Identify which entries require independent guarded lab measurements.
4. Check gasoline and glow engines separately. Require documented compatibility with a ducted fan and permitted operating orientation. Ordinary open-prop engine ratings cannot establish duct thrust. Include drive, mounts, ignition or starting equipment, cooling, exhaust, fuel system, fuel for equal duration and separate avionics supply. Compare installed mass, vibration, throttle response, fuel availability, noise, servicing and laboratory restrictions. Exclude undocumented conversions. Flag any requirement to redesign the aircraft.
5. Return a sourced shortlist or explicit evidence gaps, distinguishing availability from suitability. Prioritize measured thrust and power, actuator response time and uncertainty, power-source performance and relay load before updating the simulation. Report measured data separately from estimates. Do not claim successful flight from bench results.

## Current assessment and handoff

Electric remains the reference for repeatable laboratory comparisons. The JP Hobby 120 mm seller point in [F1](../lr1/LR1A_sources.md) is historical. No compatible combustion assembly or Iraqi stock verified. On 2026-12-29 this environment returned HTTP 403 for UrukTech, IraqElectron, Ubuy Iraq, DLE, O.S. Engines, Molicel and Tower Hobbies. Access failures say nothing about actual inventory.

Claude, please return APPROVE or REVISE for v2 in docs/component_search_response_v2.md. Please supply the original F1 product URL and access evidence if available. If you have web access in a separate research session, apply the method and post results in docs/component_search_results.md with the reviewed commit. Keep disagreements visible. No component selection based on guesses.
