"""V3 failed at 0.001 s for some entries (peak current, energy). This reruns the calm mission for every entry at 0.0005 s and checks it against 0.00025 s.
The mission gates are then judged at 0.0005 s with unchanged limits; the 0.001 s values stay in the file as mission_1ms. Usage: python refine.py KEY"""
import json, sys, math
import numpy as np
from gates import HERE, LIMIT_A, BY, J, X, gains, noseup, r
from trials import nominal, metrics
key = sys.argv[1]; P = HERE / f"results/{key}_gates.json"; out = json.load(open(P)); g = gains(key); pn, info, tab, vc, vs = nominal(key)
def fly(h): L, s, c = J.fly(pn, pn, tab, g, vc, h, 420.0, every=int(round(0.02 / h))); return L, s, metrics(L, s, c, info)
L, s, m = fly(0.0005); _, _, m2 = fly(0.00025); np.savez_compressed(HERE / f"logs/{key}_calm_jsbsim.npz", log=L.astype(np.float32))
if "mission_1ms" not in out: out["mission_1ms"], out["V3_at_1ms"], out["gates_at_1ms"] = out["mission"], out["V3"], dict(out["gates"])
out["mission"] = {k: r(v) for k, v in m.items()}; out["mission_half_step"] = {k: r(v) for k, v in m2.items()}; v3 = {}
for k, ab in (("time_s", 0.1), ("energy_Wh", 0.1), ("height_dev_m", 0.1), ("hover_radius_m", 0.1), ("hover_height_m", 0.1), ("min_thrust_ratio", 0.001), ("max_current_A", 0.1), ("reserve", 0.001)):
    d = abs(m[k] - m2[k]); v3[k] = None if math.isnan(d) else bool(d <= max(ab, 0.01 * abs(m2[k])))        # None: the mission never reached this quantity
out["V3"] = v3; out["V4_error_pct"] = r(100 * abs(np.trapezoid(L[:, 18] * L[:, 19], L[:, 0]) / 3600 / s[18] - 1), 4)
ph = L[:, 16]; hv = L[ph == X.HOVER]; n = len(hv); hs = hv[n // 3:]; ok = m["completed"]
cr = L[(ph == X.OUT) & (np.abs(np.abs(L[:, 8]) - vc) < 0.6) & (noseup(L) < 12)]
sh = float(np.abs(hs[:, 12:15]).max()) if n else math.nan; sc = float(np.percentile(np.abs(cr[:, 12:15]).max(1), 50)) if len(cr) else math.nan
out.update(steady_vane_hover=r(sh), steady_vane_cruise=r(sc), step_s=0.0005)
out["gates"].update(F1=bool(ok and m["min_thrust_ratio"] >= 1.25), F2=bool(ok and m["reserve"] >= 0.2), F3=bool(ok and m["height_dev_m"] <= 30), F6=bool(ok and sh <= 0.7 and sc <= 0.7 and m["vane_over_limit_s"] <= 0.5),
    F8=bool(ok and m["touch_down_m_s"] <= 1 and m["touch_side_m_s"] <= 0.5 and m["touch_tilt_deg"] <= 5), F9=bool(m["max_current_A"] / BY[key]["n"] <= LIMIT_A[BY[key]["fan"]]))
json.dump(out, open(P, "w"), indent=1)
ch = {k: (out["gates_at_1ms"][k], v) for k, v in out["gates"].items() if out["gates_at_1ms"][k] != v}
print(key, "V3 fails:", {k: (m[k], m2[k]) for k, v in v3.items() if v is False}, "gate changes:", ch, "over", m["vane_over_limit_s"], m2["vane_over_limit_s"], "failed:", [k for k, v in out["gates"].items() if not v])
