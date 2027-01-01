"""Replay the lost Bsw missions with a full log and find where control was lost."""
import json, math
import numpy as np
from collections import Counter
import wing_study as W, trials as TR, model as M
g = np.array(W.gains("Bsw")); R = json.load(open("results/wing_Bsw_C_200_120.json")); TR.EXT = {"sn": 1.0}; out = []
ph = {0: "climb", 1: "out", 2: "hover", 3: "descent", 4: "done"}
for x in R:
    if x["completed"]: continue
    m, L = TR.random_trial("Bsw:C", x["seed"], g, log=True); assert not m["completed"]
    h = -L[:, 3]; t = L[:, 0]; nose = np.array([M.rot(q)[:, 0] for q in L[:, 4:8]]); el = np.degrees(np.arcsin(np.clip(-nose[:, 2], -1, 1)))
    # loss: from here on the height never comes back to within 20 m of 60 m
    ok = np.where(np.abs(h - 60) < 20)[0]; i = ok[-1] if len(ok) else 0
    # onset: nose more than 25 deg away from the wanted pitch, last run that leads into the loss
    dem = np.degrees(L[:, 17]); err = np.abs(((el - dem) + 180) % 360 - 180); j = i
    while j > 0 and err[j] > 25: j -= 1
    w0 = max(j - 150, 0); seg = L[w0:j + 1]; uy, uz = seg[:, 12], seg[:, 13]
    cross = lambda u: int((np.diff(np.sign(u - np.median(u))) != 0).sum()); rev = max(cross(uy), cross(uz)); amp = max(np.ptp(uy), np.ptp(uz))
    hd = math.degrees(math.atan2(*(M.rot(L[j, 4:8]) @ np.array([0, 0, 1.0]))[[1, 0]]))
    out.append(dict(seed=x["seed"], wind=round(x["wind_m_s"], 1), wdir=None, phase=ph[int(L[j, 16])], leg=int(L[j, 24]), end=ph[int(L[-1, 16])], t_loss=round(float(t[j]), 1), t_end=round(float(t[-1]), 1), h=round(float(h[j])), air=round(float(L[j, 15]), 1), north=round(float(L[j, 1])), pitch=round(float(el[j])), want=round(float(dem[j])), use3s=round(float(np.mean(seg[:, 21] > 1)), 2), rev3s=rev, amp3s=round(float(amp), 2), alpha=round(math.degrees(float(L[j, 26]))), off=round(float(np.hypot(L[-1, 2], 0))), tv=round(x["x_tau_vane"], 2), dcg=round(1e3 * x["x_dcg"], 1), aero=round(x["x_aero"], 2), t0=round(x["x_t0"], 2), mass=round(x["x_m"], 2)))
for o in out: print(o)
print(Counter((o["phase"], o["leg"]) for o in out)); json.dump(out, open("results/Bsw_failures.json", "w"), indent=1, default=float)
C = [x for x in R if x["completed"]]; F = [x for x in R if not x["completed"]]
for q in ("wind_m_s", "x_tau_vane", "x_dcg", "x_aero", "x_t0", "x_m", "x_inertia"): print(q, "lost", round(np.mean([x[q] for x in F]), 4), "landed", round(np.mean([x[q] for x in C]), 4))
for a, b in ((0, 2), (2, 4), (4, 6), (6, 8)): print("wind", a, b, "lost", sum(a <= x["wind_m_s"] < b for x in F), "of", sum(a <= x["wind_m_s"] < b for x in R))
