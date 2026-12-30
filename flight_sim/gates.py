"""All gate tests for one entry. Usage: python gates.py A  -> results/A_gates.json, results/A_trials.csv, logs/A_*.npz
Mission gates use JSBSim at 0.001 s; hover, step and random tests use the fast code at 0.004 s."""
import csv, json, math, sys, time
from pathlib import Path
import numpy as np
from trials import *
import jsbsim_run as J

LIMIT_A = {"EDF120": 130.0, "PROP16": 60.0}
HERE = Path(__file__).resolve().parent
def gains(key): return np.array(json.load(open(HERE / f"gains/{key}.json"))["gains"])
def noseup(L): return np.degrees(np.arcsin(np.clip(2 * (L[:, 4] * L[:, 6] - L[:, 5] * L[:, 7]), -1, 1)))
def r(x, n=3): return None if x is None or (isinstance(x, float) and not math.isfinite(x)) else (bool(x) if isinstance(x, (bool, np.bool_)) else round(float(x), n))

def hover_test(key, g, nn=NONN, winds=range(8)):
    """F4: 60 s over the relay point after 8 s to settle, wind from 8 directions, two gusts."""
    pn, info, tab, vc, vs = nominal(key); out = []
    for k in winds:
        wd = k * math.pi / 4; ws = 5.0; rng = np.random.default_rng(500 + k); turb = dryden(rng, ws, wd, T=80)
        # second gust, across the wind, is written into the turbulence record
        t = np.arange(len(turb)) * 0.02; b = (t >= 45) & (t < 47); turb = turb.copy(); amp = 1.5 * (1 - np.cos(math.pi * (t[b] - 45)))
        turb[b, 0] += -math.sin(wd) * amp; turb[b, 1] += math.cos(wd) * amp
        W = np.array([math.cos(wd), math.sin(wd), 0.0]) * ws
        L, s, c = X.fly(pn, pn, tab, g, vc, X.DT, 68.0, W, turb, 0.02, W / ws * 3.0, 25.0, NOMDUR, 1, 0.0, NOSTEP, nn, 0.45 * pn.cap, 5)
        q = L[L[:, 0] > 8]; ok = L[-1, 0] > 59.5
        rad = np.hypot(q[:, 1] - X.DIST, q[:, 2]).max() if ok else math.nan; hh = np.abs(-q[:, 3] - X.H0).max() if ok else math.nan
        ae = np.degrees(np.std(noseup(q) - np.degrees(q[:, 17]))) if ok else math.nan
        out.append(dict(wind_to_deg=k * 45, radius_m=r(rad), height_m=r(hh), rms_radius_m=r(np.sqrt(np.mean((q[:, 1] - X.DIST) ** 2 + q[:, 2] ** 2)) if ok else math.nan),
                        peak_vane=r(q[:, 21].max() if len(q) else math.nan), passed=bool(ok and rad <= 3 and hh <= 1)))
    return out

def step_test(key, g, nn=NONN):
    """F5: 10 deg pitch demand in hover with the position loops off."""
    pn, info, tab, vc, vs = nominal(key); q = g.copy(); q[0] = q[1] = q[2] = 0
    L, s, c = X.fly(pn, pn, tab, q, vc, X.DT, 6.0, Z3, CALM, 0.02, Z3, 1e9, NOMDUR, 1, 0.0, np.array([1.0, math.radians(-10)]), nn, 0.45 * pn.cap, 1)
    y = (90 - noseup(L)) / 10.0; t = L[:, 0]; k = t >= 1.0; y = y[k]; t = t[k] - 1.0
    os_ = max(y.max() - 1, 0.0); out = np.where(np.abs(y - 1) > 0.05)[0]; ts = float(t[out[-1]]) if len(out) else 0.0
    z = 1.0 if os_ < 1e-4 else -math.log(os_) / math.sqrt(math.pi ** 2 + math.log(os_) ** 2)
    return dict(overshoot_pct=r(100 * os_, 1), settle_s=r(ts, 2), damping_from_overshoot=r(z, 2), passed_overshoot=bool(os_ <= 0.2), passed_settle=bool(ts <= 2.0), passed_damping=bool(z >= 0.35)), t, y

STRESS = [("mass +10%", dict(m=1.1)), ("thrust -10%", dict(t0=0.9)), ("pack resistance x2", dict(r=2.0)), ("energy -10%", dict(cap=0.9)), ("vane lag x2", dict(tau_vane=2.0)),
          ("CG 10 mm forward", dict(dcg=-0.010)), ("CG 10 mm aft", dict(dcg=0.010)), ("aero forces +20%", dict(aero=1.2))]

def main(key, trials=200):
    t0 = time.time(); g = gains(key); pn, info, tab, vc, vs = nominal(key); f = LIMIT_A[BY[key]["fan"]]; out = dict(entry=key, name=BY[key]["name"])
    (HERE / "results").mkdir(exist_ok=True); (HERE / "logs").mkdir(exist_ok=True)
    L, s, c = J.fly(pn, pn, tab, g, vc, 0.001, 420.0, every=20); m = metrics(L, s, c, info); np.savez_compressed(HERE / f"logs/{key}_calm_jsbsim.npz", log=L.astype(np.float32))
    L2, s2, c2 = J.fly(pn, pn, tab, g, vc, 0.0005, 420.0, every=40); m2 = metrics(L2, s2, c2, info); mf = calm(key, g)[0]
    out["mission"] = {k: r(v) for k, v in m.items()}; out["mission_half_step"] = {k: r(v) for k, v in m2.items()}; out["mission_fast_code"] = {k: r(v) for k, v in mf.items()}
    v3 = {}
    for k, ab in (("time_s", 0.1), ("energy_Wh", 0.1), ("height_dev_m", 0.1), ("hover_radius_m", 0.1), ("hover_height_m", 0.1), ("min_thrust_ratio", 0.001), ("max_current_A", 0.1), ("reserve", 0.001)):
        d = abs(m[k] - m2[k]); v3[k] = bool(d <= max(ab, 0.01 * abs(m2[k])))
    out["V3"] = v3
    e_log = np.trapezoid(L[:, 18] * L[:, 19], L[:, 0]) / 3600; out["V4_error_pct"] = r(100 * abs(e_log / s[18] - 1), 4)
    ph = L[:, 16]; hv = L[ph == X.HOVER]; n = len(hv); hs = hv[n // 3:] if n else hv
    cr = L[(ph == X.OUT) & (np.abs(np.abs(L[:, 8]) - vc) < 0.6) & (noseup(L) < 12)]
    sh = float(np.abs(hs[:, 12:15]).max()) if n else math.nan; sc = float(np.percentile(np.abs(cr[:, 12:15]).max(1), 50)) if len(cr) else math.nan
    out["steady_vane_hover"] = r(sh); out["steady_vane_cruise"] = r(sc); out["cruise_speed"] = r(vc, 2); out["stall_speed"] = r(vs, 2); out["cruise_power_W"] = r(np.median(cr[:, 23]) if len(cr) else math.nan, 0); out["hover_power_W"] = r(np.median(hs[:, 23]) if n else math.nan, 0)
    h = hover_test(key, g); st, ts, ys = step_test(key, g); np.savez_compressed(HERE / f"logs/{key}_step.npz", t=ts, y=ys); out["hover_wind"] = h; out["step"] = st
    ok = m["completed"]
    out["gates"] = dict(F1=bool(ok and m["min_thrust_ratio"] >= 1.25), F2=bool(ok and m["reserve"] >= 0.2), F3=bool(ok and m["height_dev_m"] <= 30), F4=all(x["passed"] for x in h),
        F5=bool(st["passed_overshoot"] and st["passed_settle"] and st["passed_damping"]), F6=bool(ok and sh <= 0.7 and sc <= 0.7 and m["vane_over_limit_s"] <= 0.5), F7=bool(vc / vs >= 1.2),
        F8=bool(ok and m["touch_down_m_s"] <= 1 and m["touch_side_m_s"] <= 0.5 and m["touch_tilt_deg"] <= 5), F9=bool(m["max_current_A"] / BY[key]["n"] <= f))
    # extra case outside the standards: the project's 3D file draws the vanes 37 mm long, the model uses 48 mm
    a = calm(key, g, over=dict(avane=37 / 48))[0]; out["short_vanes"] = {k: r(a[k]) for k in ("completed", "safe", "reserve", "height_dev_m", "vane_over_limit_s")}
    out["stress"] = []
    for nm, o in STRESS:
        a = calm(key, g, over=o)[0]; out["stress"].append(dict(test=nm, **{k: r(a[k]) for k in ("completed", "safe", "full", "reserve", "min_thrust_ratio", "height_dev_m", "hover_radius_m")}))
    R = [random_trial(key, s_, g) for s_ in range(1000, 1000 + trials)]
    with open(HERE / f"results/{key}_trials.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, R[0], lineterminator="\n"); w.writeheader(); w.writerows([{k: r(v, 4) for k, v in x.items()} for x in R])
    def wil(k, n, z=1.96): p = k / n; d = 1 + z * z / n; a = p + z * z / (2 * n); b = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)); return [r((a - b) / d), r((a + b) / d)]
    for q in ("completed", "safe", "full"): k = sum(x[q] for x in R); out["random_" + q] = dict(count=k, of=trials, rate=r(k / trials), wilson95=wil(k, trials))
    out["seconds"] = r(time.time() - t0, 0); json.dump(out, open(HERE / f"results/{key}_gates.json", "w"), indent=1)
    print(key, out["gates"], "TW", out["mission"]["min_thrust_ratio"], "res", out["mission"]["reserve"], "random", out["random_completed"]["rate"], out["random_safe"]["rate"], out["random_full"]["rate"], "V3", all(v3.values()), out["seconds"], "s")

if __name__ == "__main__": main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 200)
