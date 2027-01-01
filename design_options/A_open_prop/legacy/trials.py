"""Wind, random trials, gate measurements. Seeds below 1000 are for tuning, 1000 to 1199 are the contest set."""
import math
import numpy as np
import designs as D, model as M, mission as X

Z3 = np.zeros(3); CALM = np.zeros((1, 3)); NONN = np.zeros(1); NOSTEP = np.array([1e9, 0.0])
NOMDUR = np.array([0.0, 2.0])
BY = {e["key"]: e for e in D.ENTRIES + D.EXTRA}
_cache = {}
EXT = {}          # extra conditions for one trial: fk, ft (s after the start of the hover), fv, sn (see mission.fly), gdur (s), gsize (m/s)

def nominal(key):
    """Nominal aircraft, its info, trim tables and cruise airspeed."""
    if key not in _cache:
        p, info = D.build(BY[key]); vs = math.sqrt(2 * p.m * M.G / (M.RHO * p.S * p.clmax))
        _cache[key] = (p, info, X.trim_tables(p, X.VG, X.AXG, X.AZG), max(20.5, 1.25 * vs), vs)
    return _cache[key]

def dryden(rng, wspeed, wdir, T=420.0, dt=0.02, h=60.0, V=12.0):
    """Dryden turbulence, MIL-F-8785C low-altitude form, for a 6 m wind of wspeed m/s and a 60 m height; frozen speed V past the gusts."""
    if wspeed <= 0: return CALM
    hf = h / 0.3048; a = 0.177 + 0.000823 * hf; sw = 0.1 * wspeed; su = sw / a ** 0.4; Lu = h / a ** 1.2; Lw = h
    n = int(T / dt); e = rng.standard_normal((n, 3)); out = np.zeros((n, 3))
    ku = math.exp(-V * dt / Lu); u = 0.0
    from scipy.signal import lfilter
    u = lfilter([su * math.sqrt(1 - ku * ku)], [1, -ku], e[:, 0])
    def second(s, L, w):   # (1 + sqrt(3) L/V s) / (1 + L/V s)^2, discretised by state space and scaled to the right variance
        t = L / V; k = math.exp(-dt / t); x = lfilter([1 - k], [1, -k], w); y = lfilter([1 - k], [1, -k], x)
        z = math.sqrt(3) * x + (1 - math.sqrt(3)) * y
        gain = math.sqrt(2 * L / V / dt) * s / math.sqrt(2) * 1.0
        return z * gain
    v = second(su, Lu, e[:, 1]); w = second(sw, Lw, e[:, 2])
    c, s = math.cos(wdir), math.sin(wdir)
    out[:, 0] = c * u - s * v; out[:, 1] = s * u + c * v; out[:, 2] = w
    return out

RANGES = dict(m=(0.98, 1.10), t0=(0.90, 1.03), r=(1.0, 2.0), cap=(0.90, 1.0), tau_vane=(1.0, 2.0), inertia=(0.8, 1.2), dcg=(-0.010, 0.010), aero=(0.8, 1.2))

def sample(seed):
    rng = np.random.default_rng(seed)
    over = {k: float(rng.uniform(*v)) for k, v in RANGES.items()}
    if over["m"]: over["inertia"] *= over["m"]
    ws = float(rng.uniform(0, 8)); wd = float(rng.uniform(0, 2 * math.pi)); gd = float(rng.uniform(0, 2 * math.pi)); tg = float(rng.uniform(5, 55))
    return over, ws, wd, 3.0 * np.array([math.cos(gd), math.sin(gd), 0.0]), tg, rng

def metrics(L, s, c, info, energy=1.0):
    """Gate quantities from one flight log."""
    done = c[0] == X.DONE; h = -L[:, 3]; ph = L[:, 16]
    out = dict(completed=bool(done), time_s=float(L[-1, 0]), energy_Wh=float(s[18]), reserve=1 - s[18] / (0.8 * info["wh"] * energy))
    o = ph == X.OUT; hv = ph == X.HOVER
    dev = 0.0
    for leg in (0, 1):
        k = o & (L[:, 24] == leg)
        if k.any(): dev = max(dev, float(np.abs(h[k] - h[k][0]).max()))
    out["height_dev_m"] = dev if o.any() else math.nan
    out["hover_radius_m"] = float(np.hypot(L[hv, 1] - X.DIST, L[hv, 2]).max()) if hv.any() else math.nan
    out["hover_height_m"] = float(np.abs(h[hv] - X.H0).max()) if hv.any() else math.nan
    sat = L[:, 21] > 1.0; run = best = 0
    for x in sat: run = run + 1 if x else 0; best = max(best, run)
    dt = L[1, 0] - L[0, 0]
    out["vane_over_limit_s"] = best * dt
    vert = np.abs(np.arcsin(np.clip(2 * (L[:, 4] * L[:, 6] - L[:, 5] * L[:, 7]), -1, 1))) > math.radians(60)
    out["min_thrust_ratio"] = float(L[vert, 22].min()); out["max_current_A"] = float(L[:, 18].max()); out["min_voltage_V"] = float(L[:, 19].min())
    R = M.rot(s[3:7]); v = R @ s[7:10]
    out["touch_down_m_s"] = float(v[2]) if done else math.nan; out["touch_side_m_s"] = float(math.hypot(v[0], v[1])) if done else math.nan
    out["touch_tilt_deg"] = math.degrees(math.acos(min(1, -R[2, 0]))) if done else math.nan
    out["safe"] = bool(done and dev <= 30 and out["reserve"] > -0.25)          # -25% of usable = nominal pack empty
    out["full"] = bool(out["safe"] and out["reserve"] >= 0.20 and out["hover_radius_m"] <= 3 and out["hover_height_m"] <= 1
                       and out["touch_down_m_s"] <= 1.5 and out["touch_side_m_s"] <= 1.0)
    return out

def random_trial(key, seed, g=X.GAINS, nn=NONN, log=False, dt=X.DT):
    pn, info, tab, vc, vs = nominal(key); over, ws, wd, gust, tg, rng = sample(seed)
    p, _ = D.build(BY[key], **over); pn = pn._replace(thover=p.thover); tend = 360.0 + p.thover; turb = dryden(rng, ws, wd, tend); x = EXT; gust = gust * x.get("gsize", 3.0) / 3.0; dur = np.array([0.0, x["gdur"]]) if "gdur" in x else NOMDUR
    # the gust time is counted from the start of the hover; a calm flight reaches it at a repeatable time
    t0 = hover_start(key, g)
    L, s, c = X.fly(p, pn, tab, g, vc, dt, tend, np.array([math.cos(wd), math.sin(wd), 0.0]) * ws, turb, 0.02, gust, t0 + tg, dur, 0, 0.0, NOSTEP, nn, 0.0, int(round(0.02 / dt)),
                  int(x.get("fk", 0)), float(t0 + x.get("ft", 1e9)), float(x.get("fv", 0.0)), float(x.get("sn", 0.0)), seed)
    m = metrics(L, s, c, info, over["cap"]); m.update(seed=seed, wind_m_s=ws, **{"x_" + k: v for k, v in over.items()})
    return (m, L) if log else m

_hs = {}
def calm(key, g=X.GAINS, dt=X.DT, every=5, over=None, nn=NONN):
    pn, info, tab, vc, vs = nominal(key); p = D.build(BY[key], **over)[0] if over else pn
    L, s, c = X.fly(p, pn, tab, g, vc, dt, 360.0 + p.thover, Z3, CALM, 0.02, Z3, 1e9, NOMDUR, 0, 0.0, NOSTEP, nn, 0.0, every)
    return metrics(L, s, c, info, (over or {}).get("cap", 1.0)), L, s, c
def hover_start(key, g):
    k = (key, tuple(g))
    if k not in _hs:
        L = calm(key, g)[1]; i = np.where(L[:, 16] == X.HOVER)[0]; _hs[k] = float(L[i[0], 0]) if len(i) else 96.0
    return _hs[k]
