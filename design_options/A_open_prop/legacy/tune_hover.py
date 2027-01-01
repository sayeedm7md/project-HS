"""Second tuning stage, the same for every entry, development seeds only: the 3 hover pitch gains.
200 random choices are screened with the F5 step test; the 8 that change the first-stage gains least are scored with the full tuning cost.
The first-stage gains stay a candidate, and failing F5 costs 2 points. Usage: python tune_hover.py KEY"""
import json, sys
import numpy as np
from tune import total
import gates as GT
key = sys.argv[1]; d = json.load(open(f"gains/{key}.json")); g = np.array(d["gains"]); rng = np.random.default_rng(21)
def f5(q): s = GT.step_test(key, q)[0]; return s["overshoot_pct"] <= 15 and s["settle_s"] <= 1.6 and s["damping_from_overshoot"] >= 0.4
C = []
for e in 0.45 * rng.standard_normal((200, 3)):
    q = g.copy(); q[6:9] *= np.exp(e)
    if f5(q): C.append((float(np.abs(e).sum()), q))
C = [g] + [q for _, q in sorted(C, key=lambda x: x[0])[:8]]
J = [total(key, q, range(14)) + 2.0 * (not f5(q)) for q in C]; k = int(np.argmin(J))
d.update(gains=[float(x) for x in C[k]], stage2_cost=J[k], stage2_choice=k); json.dump(d, open(f"gains/{key}.json", "w"), indent=1)
print(key, "choice", k, [round(x, 2) for x in J], "pitch gains", [round(x, 2) for x in C[k][6:9]], GT.step_test(key, C[k])[0])
