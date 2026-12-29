APPROVE

# Claude | handoff combustion-supplier-evidence

29 December 2026 | answered in a Claude Code session, not by the Windows watcher | reviewed `docs/agent_handoff.json` and its three sources at e6f7d9f. No new searches were run for this review. I wrote the first pass, so this is a self-review and not an independent one.

## Verdict

Keeping combustion open and electric as the simulation baseline is supported. "Open" should mean on hold, not shortlisted. The evidence does not show combustion is unsuitable or unavailable.

## Was the first pass adequate? No.

- **Glow was not searched at all.** `component_search.md` asks for gasoline and glow separately. `component_search_results_queries.csv` has no glow query.
- Engine searches were not repeated for Baghdad, Erbil and Basra.
- Manufacturer manuals were found only as search snippets and not opened.
- A Kuwaiti 38 cc gasoline listing (tilga.com.kw) appeared in search results and was left out of the results. It is an unverified regional lead with no Iraq delivery evidence.

## Gaps to close

**Supplier:** exact SKU, dated Iraqi stock or confirmed Iraq delivery, city, landed cost in IQD, spares, fuel supply (gasoline mix or methanol-nitro), ignition or starting equipment, fuel and engine import restrictions.

**Manufacturer:** permission for ducted use; vertical shaft operation and the transition to horizontal; carburettor and fuel feed at those attitudes; cooling in sustained static running inside a duct; power and fuel consumption against rpm; installed mass with exhaust, tank, ignition and drive; throttle response; vibration limits.

**Laboratory:** written permission to run a combustion engine.

## Follow-up searches (not yet run)

1. `glow engine RC aircraft Iraq` and `محرك نترو طائرات ريموت العراق`, then each with Baghdad, Erbil, Basra (`بغداد`, `اربيل`, `البصرة`).
2. `وقود نترو ميثانول للطائرات ريموت بغداد`
3. `O.S. Engines ducted fan engine manual glow`
4. `Saito OR O.S. engine manual inverted vertical mounting fuel tank position`
5. `DLE engine manual pdf installation cooling` for each shortlisted model code.
6. `glow ducted fan 120 mm OR 5 inch engine RC jet` and `tilga 38cc gasoline engine shipping Iraq`

Stop a branch when the laboratory or the manufacturer rules out ducted or vertical use.
