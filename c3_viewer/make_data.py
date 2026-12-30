"""Collects the flights and design numbers of 1 design for its 3D page: data.json for C3, data_C4.json for C4. Usage: python make_data.py [C4]
 Needs numpy, numba, scipy.
Still air: the stored JSBSim log. Wind cases: rerun from their seeds, and compared with the stored trial table before use.
Also flies C3 with the extra drag and mass of the reference-photo features (what_if), to show what each would cost."""
import base64, csv, json, math, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; FS = HERE.parent / "flight_sim"; sys.path.insert(0, str(FS))
import trials as TR
K = sys.argv[1] if len(sys.argv) > 1 else "C3"; g = np.array(json.load(open(FS / f"gains/{K}.json"))["gains"])
COLS = "t n e d qw qx qy qz airspeed thrust uy uz ur phase leg pitch watts wh amps volts".split()

def pack(L, dt=0.1):
    step = max(int(round(dt / (L[1, 0] - L[0, 0]))), 1); L = np.vstack([L[::step], L[-1]]).astype(float); q = L[:, 4:8].copy()
    for i in range(1, len(q)):
        if q[i] @ q[i - 1] < 0: q[i] *= -1          # same attitude, sign kept continuous so the page can blend
    pitch = np.degrees(np.arcsin(np.clip(2 * (q[:, 0] * q[:, 2] - q[:, 1] * q[:, 3]), -1, 1)))
    X = np.column_stack([L[:, 0:4], q, L[:, 15], L[:, 11], L[:, 12:15], L[:, 16], L[:, 24], pitch, L[:, 23], L[:, 20], L[:, 18], L[:, 19]])
    return dict(n=len(X), b64=base64.b64encode(X.astype("<f4").tobytes()).decode())

T = list(csv.DictReader(open(FS / f"results/{K}_trials.csv"))); runs = []
still = 100 * json.load(open(FS / f"results/{K}_gates.json"))["mission_half_step"]["reserve"]
runs.append(dict(name="Still air", wind=[0, 0], note=f"JSBSim run at 0.0005 s. Lands on the pad with {still:.0f}% of usable energy left.", **pack(np.load(FS / f"logs/{K}_calm_jsbsim.npz")["log"])))
full = [t for t in T if t["full"] == "True"]; lost = [t for t in T if t["completed"] != "True"]
def rerun(row):
    s = int(float(row["seed"])); m, L = TR.random_trial(K, s, g, log=True); _, ws, wd, *_ = TR.sample(s)
    if str(m["completed"]) != row["completed"]: raise SystemExit(f"seed {s}: rerun does not match the stored result")
    if abs(m["time_s"] - float(row["time_s"])) > 0.5: print("seed", s, "time differs:", m["time_s"], row["time_s"])
    return s, L, ws, [ws * math.cos(wd), ws * math.sin(wd)]
s, L, ws, w = rerun(max(full, key=lambda t: float(t["wind_m_s"])))
runs.append(dict(name=f"{ws:.1f} m/s wind", wind=w, note=f"Random mission {s}, with turbulence, a gust and hardware that differs from the plan. The windiest of the {len(full)} missions, out of {len(T)}, that met every limit.", **pack(L)))
s, L, ws, w = rerun(lost[len(lost) // 2])
runs.append(dict(name=f"Failed mission, {ws:.1f} m/s wind", wind=w, note=f"Random mission {s}, 1 of {len(lost)} in {len(T)} that never reached the ground. The replay stops where the simulation stopped.", **pack(L)))

# ---- cost of reference features. Tubes and wires: drag area = 1.1 * diameter * length * sin(angle to the flow)^3 (cross-flow rule)
p, info, *_ = TR.nominal(K)
def tube(d, a, b): dr, dz = b[0] - a[0], b[1] - a[1]; Ln = math.hypot(dr, dz); return 1.1 * d * Ln * (abs(dr) / Ln) ** 3, Ln
braced = [tube(.006, (.068, .060), (.230, -.060)), tube(.006, (.068, .120), (.230, -.060)), tube(.006, (.068, .120), (.230, -.060))]
leg_cda = 4 * sum(x[0] for x in braced); leg_m = 4 * sum(x[1] for x in braced) * math.pi / 4 * (.006 ** 2 - .004 ** 2) * 1600
# 8 servo covers, 16 x 24 mm front each, Cd 0.15 on frontal area; 4 lip struts 3 mm thick, 60 mm exposed, Cd 0.1 on frontal area; 2 antenna rods along the flow, taken as 10% of side-on drag
detail_cda = 8 * .016 * .024 * .15 + 4 * .003 * .060 * .1 + 2 * 1.1 * .002 * .130 * .1
def fly(dc, dm):
    m = TR.calm(K, g, over=dict(cda=1 + dc / p.cda, m=1 + dm / p.m))[0]
    return dict(cda_added_m2=round(dc, 5), mass_added_g=round(1000 * dm), completed=m["completed"], full=m["full"], energy_Wh=round(m["energy_Wh"], 1), reserve_pct=round(100 * m["reserve"], 1), min_tw=round(m["min_thrust_ratio"], 3))
what = dict(baseline=fly(0, 0)) if K != "C3" else dict(baseline=fly(0, 0), photo_legs=fly(leg_cda, leg_m), chosen_details=fly(detail_cda, .030))
json.dump(dict(cols=COLS, runs=runs, xcg=1000 * p.xcg, mass=p.m, cda_body=p.cda, cda_wing=p.cd0w * p.S, what_if=what, counts=dict(all=len(T), landed=len(T) - len(lost), full=len(full))), open(HERE / ("data.json" if K == "C3" else f"data_{K}.json"), "w"))
print(json.dumps(what, indent=1), "body+wing CdA", p.cda + p.cd0w * p.S, [r["name"] for r in runs], [r["n"] for r in runs])
