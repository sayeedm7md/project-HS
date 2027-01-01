"""First moment of trouble in the lost Bsw missions: first time in a slow phase (pull-up or hover) that the nose is >25 deg off for 0.5 s, and vanes at the stop."""
import json, math
import numpy as np
from collections import Counter
import wing_study as W, trials as TR, model as M
g = np.array(W.gains("Bsw")); R = json.load(open("results/wing_Bsw_C_200_120.json")); TR.EXT = {"sn": 1.0}; out = []
def look(seed):
    m, L = TR.random_trial("Bsw:C", seed, g, log=True); t = L[:, 0]; nose = np.array([M.rot(q)[:, 0] for q in L[:, 4:8]]); el = np.degrees(np.arcsin(np.clip(-nose[:, 2], -1, 1))); dem = np.degrees(L[:, 17]); dem = np.where(dem > 90, 180 - dem, dem); err = np.abs(el - dem); az = np.degrees(np.unwrap(np.arctan2(nose[:, 1], nose[:, 0])))
    full = np.maximum(np.abs(L[:, 13]), np.abs(L[:, 14 - 1 + 0])) if False else np.maximum(np.abs(L[:, 12]), np.abs(L[:, 13]))
    return m, L, t, el, dem, err, full, az
for x in R:
    m, L, t, el, dem, err, full, az = look(x["seed"]); ph = L[:, 16]; slow = (ph == 1) | (ph == 2)
    bad = slow & (err > 25); run = 0; j = None
    for i, b in enumerate(bad):
        run = run + 1 if b else 0
        if run >= 25: j = i - 24; break
    pull = slow & (dem > 60) & (L[:, 15] > 6) & (L[:, 15] < 18); sat = float((full[pull] > 0.97).mean()) if pull.any() else 0
    d = dict(seed=x["seed"], lost=not x["completed"], wind=round(x["wind_m_s"], 1), sat_pullup=round(sat, 3), max_err=round(float(err[slow].max())))
    if j is not None:
        k = slice(max(j - 100, 0), j + 1); a = L[k]; tgt = 1000 if L[j, 24] == 0 else 0
        d.update(t=round(float(t[j]), 1), leg=int(L[j, 24]), hover=bool(ph[j] == 2), air=round(float(L[j, 15]), 1), pitch=round(float(el[j])), want=round(float(dem[j])), to_go=round(float((tgt - L[j, 1]) * (1 if tgt else -1))), north_v=round(float(L[j, 8]), 1), h=round(float(-L[j, 3])), stop_y=round(float((np.abs(a[:, 12]) > .97).mean()), 2), stop_z=round(float((np.abs(a[:, 13]) > .97).mean()), 2), mean_z=round(float(a[:, 13].mean()), 2), mean_y=round(float(a[:, 12].mean()), 2), roll_stop=round(float((np.abs(a[:, 14]) > .9).mean()), 2), rev=int((np.diff(np.sign(a[:, 13] - np.median(a[:, 13]))) != 0).sum()), end="ground/out" if L[-1, 0] < 419 else "time ran out")
    out.append(d)
for d in out:
    if d["lost"]: print(d)
F = [d for d in out if d["lost"]]; C = [d for d in out if not d["lost"]]
print("lost: end", Counter(d.get("end") for d in F), "leg", Counter(d.get("leg") for d in F)); print("vane at stop during the pull-up, share of time: lost", np.mean([d["sat_pullup"] for d in F]), "landed", np.mean([d["sat_pullup"] for d in C])); print("landed missions with the same upset", sum("t" in d for d in C), "of", len(C))
json.dump(out, open("results/Bsw_first_trouble.json", "w"), indent=1)
