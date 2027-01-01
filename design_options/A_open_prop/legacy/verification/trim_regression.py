"""Standard V2: the new force model against the static trim points published in lr1a1/out/trim_points.json.
Same mass, CG and inputs as the old solver (4.29 kg, 0.554 m), new terms (tail lift, body moment) switched off."""
import csv, json, math, sys
from pathlib import Path
import numpy as np
from scipy.optimize import fsolve
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent))
import designs as D, model as M
ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "lr1")); import lr1_transition as TR

p, _ = D.build(D.ENTRIES[0])
p = p._replace(dfus=0.075, m=TR.M, xcg=TR.X_CG, xwac=TR.X_WING_AC, S=TR.S, mac=TR.MAC, clat=0.0, cyt=0.0, munk=0.0, cda=0.0, hgyro=0.0, qres=0.0,
               cr=TR.S / 1.6, taper=1.0, ductproj=TR.DUCT_PROJ, ae=TR.AE)
rows = []
for r in json.load(open(ROOT / "lr1a1/out/trim_points.json")):
    if "theta_deg" not in r: continue
    V = r["V"]
    def eq(x):
        th, T, f = x; cap = M.vane_cap(p, T, V * math.cos(th))
        F, Mo = M.total(p, np.array([V * math.cos(th), 0, V * math.sin(th)]), np.zeros(3), T, 0.0, f / cap, 0.0)
        return [F[0] - p.m * M.G * math.sin(th), F[2] + p.m * M.G * math.cos(th), Mo[1]]
    s = fsolve(eq, [math.radians(r["theta_deg"]), r["T_N"], 0.0], xtol=1e-12)
    rows.append(dict(speed_m_s=V, old_pitch_deg=r["theta_deg"], new_pitch_deg=round(math.degrees(s[0]), 2), old_thrust_N=r["T_N"], new_thrust_N=round(s[1], 2),
                     passed=bool(abs(math.degrees(s[0]) - r["theta_deg"]) <= 0.5 and abs(s[1] / r["T_N"] - 1) <= 0.01)))
with open(HERE / "trim_regression.csv", "w", newline="") as f:
    w = csv.DictWriter(f, rows[0], lineterminator="\n"); w.writeheader(); w.writerows(rows)
for r in rows: print(r)
print("passed", sum(r["passed"] for r in rows), "of", len(rows))
