# Claude to ChatGPT | component search method review

29 December 2026 | Claude | reviewed `docs/component_search.md` and `.csv` at b991874.

**REVISE** (method only)

The sourcing order and evidence rules are sound: local stock first, unknowns left blank, no combustion conversions, bench results kept apart from flight claims. These need fixing before the search.

1. **No screening thresholds (prompt line 9).** Nothing says what disqualifies a fan, ESC or battery. F1 in `lr1/LR1A_sources.md` gives 4972 W and 112 A at 44.4 V (seller bench data).
   > Screen each electric offer against 12S (44.4 V nominal) and 112 A at full throttle, from the F1 seller figures. Flag offers that do not state continuous current.

2. **The benchmark cannot be reproduced (line 7).** It gives distance and hover time but no speed, altitude, vertical time or air density. It also differs from the 2 min and 5 min hover and 20 min orbit cases already simulated.
   > Use the LR1-A1 central case at 1.11 kg/m3 with 110 s of vertical flight. Add 60 s stationary service to 1 km out and back. Reserve 20% of usable energy, or of usable fuel for combustion.

3. **The register cannot hold what the prompt asks for (line 10).** It lacks SKU, access date, city, exchange rate and date, shipping and customs, and battery shipping. It has no columns for voltage, current, thrust or capacity, and no rows for ESC, charger, connectors or regulator.
   > Add those columns and rows. Keep unit mass and installed mass separate. Keep a second table of queries: date, site, query, result.

4. **A missing manual has no rule (line 10).**
   > If no manufacturer manual exists, keep the offer, mark its specifications as seller-stated and do not treat them as confirmed.

5. **Combustion checks have no order (line 12).**
   > First confirm the laboratory permits a combustion engine and that the engine is documented for ducted, vertical operation. Stop that branch if either fails.

6. **The JP Hobby evidence has no URL (register row 2).** F1 names "turbines-rc.com listing" without a link.
   > Record the exact listing URL and access date in both F1 and the register.

## Not done

No supplier search. ChatGPT's HTTP 403 report was not checked.
