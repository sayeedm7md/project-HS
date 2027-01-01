"""Automatic PID tuning for one entry. Same budget and same development seeds (0-13) for every entry; contest seeds are never used.
Usage: python tune.py A 200   -> gains/A.json"""
import json, sys, math
from pathlib import Path
import numpy as np
import trials as TR, mission as X

def cost_one(m, calm):
    if not m["completed"]: return 14.0 - 4.0 * min(m["time_s"] / 260, 1.0)
    c = m["height_dev_m"] / 15 + min(m["hover_radius_m"], 12) / 3 + min(m["hover_height_m"], 6) + 6 * max(0.30 - m["reserve"], 0) + min(m["vane_over_limit_s"], 4) + min(m["touch_side_m_s"], 3)
    c += 3.0 * (m["height_dev_m"] > 28) + 1.0 * (m["hover_radius_m"] > 2.8)
    if calm: c += 6.0 * (m["vane_over_limit_s"] > 0.45)
    return c

def fixed(key, g):
    """Cost of the pitch step (F5) and the hover in wind (F4)."""
    import gates as GT
    st = GT.step_test(key, g)[0]; h = GT.hover_test(key, g, winds=(1, 3, 6))
    c = min(st["overshoot_pct"], 100) / 20 + st["settle_s"] / 2 + 3 * (st["overshoot_pct"] > 18) + 3 * (st["settle_s"] > 1.8)
    for x in h: c += 4.0 if x["radius_m"] is None else min(x["radius_m"], 12) / 3 + min(x["height_m"], 4) + 2 * (not x["passed"])
    return c

def total(key, g, seeds):
    k = (key, tuple(g)); TR._hs[k] = 96.0                      # gust time only, avoids an extra run
    m = TR.calm(key, g, dt=0.008, every=3)[0]; c = 3 * cost_one(m, True) + 1.5 * fixed(key, g)
    for s in seeds: c += cost_one(TR.random_trial(key, s, g, dt=0.008), False)
    return c / (3 + len(seeds))

if __name__ == "__main__":
    key, n = sys.argv[1], int(sys.argv[2]); rng = np.random.default_rng(7); seeds = range(14)
    g = np.array(json.load(open(f"start/{key}.json"))["gains"]); g[6:9] = 36, 11, 10; best = total(key, g, seeds); first = best; sig = 0.22; hist = [best]
    for i in range(n):
        d = np.exp(sig * rng.standard_normal(len(g)) * (rng.random(len(g)) < 0.3)); q = g * d
        q[12] = min(q[12], 2.0); q[19] = min(q[19], 2.0)
        c = total(key, q, seeds)
        if c < best: best, g = c, q; sig = min(sig * 1.25, 0.4)
        else: sig = max(sig * 0.985, 0.06)
        hist.append(best)
        if i % 10 == 0 or i == n - 1:
            Path("gains").mkdir(exist_ok=True); json.dump(dict(entry=key, evaluations=i + 1, start_cost=first, cost=best, gains=[float(x) for x in g]), open(f"gains/{key}.json", "w"), indent=1)
    print(key, first, best)
