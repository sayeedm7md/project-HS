"""B1 = short ring, top wing 35 mm aft with the balance point following, packs 5 mm lower, no leg covers. Variants isolate one change at a time."""
import json, sys, time
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import wing_study as W, options_study as O, trials as TR
B = O.OPT["Bsw"]; NEW = {}
def add(k, s=0.0, top=False, cover=True, **x):
    e = dict(B, wshift=B["wshift"] + s, **x)
    if top: e.update(zw=W.ZW, dcda=W.DCDA, clb=W.clb(W.ZW), packz=W.PZ, free=1)
    if not cover: e["sleeve"] = 1.0
    e["key"] = k; NEW[k] = e
add("B:base"); add("B:nocover", cover=False)
for s in (0, 20, 35, 50, 75): add(f"B:top{s}", s / 1e3, True); add(f"B:top{s}nc", s / 1e3, True, False)
O.OPT.update(NEW); TR.BY.update(NEW); G = O.gains("Bsw")
def job(a): k, s, g, ks, x = a; return O.job((k, s, np.array(g), ks, {"sn": 1.0, **x}))
if __name__ == "__main__":
    out = {}
    for k in NEW:
        try: r = W.static(k); out[k] = r; print(k, {q: round(float(r[q]), 3) for q in ("mass_g", "xcg_mm", "zcg_mm", "margin_pct", "front_pack", "rear_pack", "stiffness_Nm_deg", "cruise_W", "trans_vane_0", "trans_vane_acc2", "trans_vane_brake2", "hover_-8", "hover_8", "side8")}, flush=True)
        except Exception as e: print(k, "FAILED", repr(e), flush=True)
    json.dump(out, open("results/b1_static.json", "w"), indent=1, default=float); t = time.time()
    with ProcessPoolExecutor(14) as ex:
        for lead in (1.0, 2.0):
            for k in NEW:
                g = G.copy(); g[23] = lead; r = list(ex.map(job, [(k, s, g, 1.0, {}) for s in range(200, 320)], chunksize=2)); print("lead", lead, k, dict(landed=sum(bool(q["completed"]) for q in r), full=sum(bool(q["full"]) for q in r), full_standing=sum(bool(q["full"] and not q["fell"]) for q in r)), round(time.time() - t), "s", flush=True)
