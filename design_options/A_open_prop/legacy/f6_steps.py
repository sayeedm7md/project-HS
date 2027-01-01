"""F6 (vane use) of the calm mission at 3 step sizes. Usage: python f6_steps.py KEY -> results/KEY_f6.json"""
import json, math, sys
import numpy as np
from gates import HERE, J, X, gains, noseup, r
from trials import nominal, metrics
key = sys.argv[1]; g = gains(key); pn, info, tab, vc, vs = nominal(key); out = {}
for h in (0.001, 0.0005, 0.00025):
    L, s, c = J.fly(pn, pn, tab, g, vc, h, 420.0, every=int(round(0.02 / h))); m = metrics(L, s, c, info); hv = L[L[:, 16] == X.HOVER]; hs = hv[len(hv) // 3:]
    cr = L[(L[:, 16] == X.OUT) & (np.abs(np.abs(L[:, 8]) - vc) < 0.6) & (noseup(L) < 12)]
    a = float(np.abs(hs[:, 12:15]).max()) if len(hs) else math.nan; b = float(np.percentile(np.abs(cr[:, 12:15]).max(1), 50)) if len(cr) else math.nan; o = m["vane_over_limit_s"]
    out[str(h)] = dict(hover=r(a), cruise=r(b), over_limit_s=r(o), peak_current_A=r(m["max_current_A"]), F6=bool(m["completed"] and a <= 0.7 and b <= 0.7 and o <= 0.5))
json.dump(out, open(HERE / f"results/{key}_f6.json", "w"), indent=1); print(key, out)
