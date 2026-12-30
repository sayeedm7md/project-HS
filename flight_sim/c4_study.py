"""C4 study: narrower V-BAT style wings and an open tube truss between body and duct, against C3.
The user's idea: a thinner wing catches less wind in hover, and an open truss cools the motor and saves weight. This tests both, one at a time and together.
Usage: python c4_study.py truss | study | tune KEY N | final KEY     Results: results/C4_*.json
Every value marked [E] is an estimate, not a measurement."""
import json, math, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import designs as D, model as M
import lr1_sizing as SZ
HERE = Path(__file__).resolve().parent; S0 = D.S

# ---------------------------------------------------------------- the truss: 8 carbon tubes in 4 V pairs, body end ring to duct lip
END, LIP, RB, RD, OD_, ID_ = 0.765, 0.874, 0.036, 0.066, 0.005, 0.003
def truss():
    ang = [k * math.pi / 2 for k in range(4)]; fin = [math.pi / 4 + a for a in ang]
    mem = [((-END, RB * math.sin(ang[j]), RB * math.cos(ang[j])), (-LIP, RD * math.sin(f), RD * math.cos(f))) for i, f in enumerate(fin) for j in (i, (i + 1) % 4)]
    A = np.zeros((6, 8)); Ls = []
    for i, (a, b) in enumerate(mem):
        a, b = np.array(a), np.array(b); d = b - a; L = np.linalg.norm(d); Ls.append(L); A[:3, i] = d / L; A[3:, i] = np.cross(a - np.array([-END, 0, 0]), d / L)
    # hard landing [E]: touch-down at 1.5 m/s (the mission limit) stopped in 10 mm, all on 1 leg, plus half as much sideways at the foot
    m_up = 2.9; F = m_up * 1.5 ** 2 / 2 / 0.010; foot = np.array([-1.060 + END, 0, 0]); worst = 0
    for k in range(36):
        t = k * math.pi / 18; f = foot + 0.156 * np.array([0, math.sin(t), math.cos(t)])
        for q in range(12):
            u = q * math.pi / 6; P = np.array([F, 0.5 * F * math.sin(u), 0.5 * F * math.cos(u)]); w = np.r_[P, np.cross(f, P)]
            worst = max(worst, np.abs(np.linalg.pinv(A) @ w).max())
    area = math.pi / 4 * (OD_ ** 2 - ID_ ** 2); I = math.pi / 64 * (OD_ ** 4 - ID_ ** 4); L = float(np.mean(Ls)); sin = math.sqrt(1 - ((LIP - END) / L) ** 2)
    tubes = 8 * area * L * 1600; ring = math.pi * (0.039 ** 2 - 0.027 ** 2) * 0.002 * 1600; joints = 16 * 0.0014; tray = 0.006      # 16 printed sockets of 1.4 g, controller tray [E]
    cda = 8 * 1.1 * OD_ * L * sin ** 3 + 0.15 * math.pi / 4 * D.BODY ** 2 + 0.5 * 0.042 * 0.030 - 0.0001      # tubes in slanted flow, base of the cut-off body, controller half exposed at Cd 1, less friction of the removed shell [E]
    old = 4 * 0.685 * 0.030 * 0.003 * 0.080 * 1250                                              # the 4 solid struts that the truss replaces; not credited, because C3's duct mass is 1 lump estimate that does not list them
    shell = 2.2 * math.pi * D.BODY * (0.87 - END) * 0.88
    return dict(tubes_g=1e3 * tubes, sockets_g=1e3 * joints, ring_g=1e3 * ring, tray_g=6.0, new_g=1e3 * (tubes + ring + joints + tray), shell_removed_g=1e3 * shell, struts_removed_g=1e3 * old,
                net_change_g=1e3 * (tubes + ring + joints + tray - shell), net_change_if_struts_counted_g=1e3 * (tubes + ring + joints + tray - shell - old), tube_length_mm=1e3 * L, landing_force_N=F, worst_tube_N=float(worst), stress_MPa=worst / area / 1e6,
                buckling_N=math.pi ** 2 * 90e9 * I / L ** 2, socket_bond_MPa=worst / (math.pi * OD_ * 0.012) / 1e6, cda_added_m2=cda, wires_free_opening_cm2=1e4 * 2 * math.pi * 0.05 * (LIP - END))
T = truss()
OPEN = dict(end=END, lside=0.80, mass=T["new_g"] / 1e3, station=0.82, old_struts=0.0, cda=T["cda_added_m2"])

def wing(cr, tp):
    s = D.SPAN * cr * (1 + tp) / 2; V = max(20.5, 1.25 * math.sqrt(2 * 4.0 * D.G / (D.RHO * s * 1.03))); c = s / D.SPAN; re = V * c / 1.75e-5; re0 = 20.5 * S0 / D.SPAN / 1.75e-5
    # skin follows area, a quarter (spar, joints) does not [E]; smaller chord means lower Reynolds number: more section drag, slightly less maximum lift [E]
    return dict(cr=cr, taper=tp, mass=0.365 * 0.88 * (0.75 * s / S0 + 0.25), cd0=0.012 * SZ.wing_cd0(re) / SZ.wing_cd0(re0), clmax=1.05 - 0.05 * min((1 - s / S0) / 0.38, 1.2))
WINGS = {"230": None, "200": wing(0.200, 0.52), "175": wing(0.175, 0.50), "150": wing(0.150, 0.48)}
def make(key, w, o):
    e = dict(next(x for x in D.EXTRA if x["key"] == "C3"), key=key, name=key)
    if w: e["wing"] = w
    if o: e["open_tail"] = OPEN
    return e
def dump(o, f): json.dump(o, open(HERE / f"results/{f}.json", "w"), indent=1, default=lambda x: x.item())
import trials as TR                                                                                # after D, shares its entries
VAR = {f"w{k}{'o' if o else ''}": make(f"w{k}{'o' if o else ''}", w, o) for k, w in WINGS.items() for o in (0, 1)}
VAR["C4"] = next(x for x in D.EXTRA if x["key"] == "C4")                                              # the saved design; its sizes are rounded, and that alone flips 2 of 400 missions
VAR["w150s"] = make("w150s", WINGS["150"], 0)                                                       # closed tail flown with C4's controller, to separate the truss from the tuning
TR.BY.update(VAR)

def hover_force(p, ws):
    """Side force from a steady wind on the belly and on the wing tip side, standing still in hover."""
    T_ = p.m * M.G; a = M.aero(p, np.array([0.0, 0.0, -ws]), np.zeros(3), T_)[0]; b = M.aero(p, np.array([0.0, -ws, 0.0]), np.zeros(3), T_)[0]; return abs(a[2]), abs(b[1])
def gains(k):
    if k == "w150s": k = "C4"
    f = HERE / f"gains/{k}.json"; return np.array(json.load(open(f if f.exists() else HERE / "gains/C3.json"))["gains"])
def facts(k):
    p, i, _, vc, vs = TR.nominal(k); fb, fs = hover_force(p, 5.0); f8, _ = hover_force(p, 8.0)
    return dict(mass_g=round(1000 * i["mass"]), area_m2=round(p.S, 4), balance_mm=round(1000 * i["xcg"], 1), battery_mm=round(1000 * i["xb"], 1), battery_ideal_mm=round(1000 * i["xb_ideal"], 1), margin=round(i["margin"], 3), stall=round(vs, 2), cruise=round(vc, 2), wind5_belly_N=round(fb, 2), wind5_side_N=round(fs, 2), wind8_belly_N=round(f8, 2), cdo=round(p.cda + p.cd0w * p.S, 5))
def job(a):
    k, seeds, g = a; g = np.array(g); m = TR.calm(k, g)[0]; R = [TR.random_trial(k, s, g) for s in seeds]
    return m, R
def run(k, seeds, g, ex, n=8):
    parts = [list(seeds)[i::n] for i in range(n)]; return [ex.submit(job, (k, q, [float(x) for x in g])) for q in parts]
def gather(fs):
    r = [f.result() for f in fs]; m = r[0][0]; R = sorted((x for q in r for x in q[1]), key=lambda x: x["seed"]); full = [x["full"] for x in R]
    why = dict(not_down=sum(not x["completed"] for x in R), energy=sum(x["completed"] and x["reserve"] < 0.2 for x in R), hover_radius=sum(x["completed"] and not x["hover_radius_m"] <= 3 for x in R), height=sum(x["completed"] and x["height_dev_m"] > 30 for x in R), touch_side=sum(x["completed"] and x["touch_side_m_s"] > 1 for x in R))
    q = lambda k: float(np.nanmedian([x[k] for x in R])); hi = [x for x in R if x["wind_m_s"] > 5]
    return dict(calm_done=m["completed"], calm_full=m["full"], reserve=round(100 * m["reserve"], 1), height_dev=round(m["height_dev_m"], 1), vane_over_s=round(m["vane_over_limit_s"], 2), min_tw=round(m["min_thrust_ratio"], 3), down=sum(x["completed"] for x in R), full=sum(full), of=len(R), down_windy=sum(x["completed"] for x in hi), full_windy=sum(x["full"] for x in hi), windy=len(hi), med_hover_radius=round(q("hover_radius_m"), 2), med_reserve=round(100 * q("reserve"), 1), fails=why), R

if __name__ == "__main__":
    what = sys.argv[1]; t0 = time.time()
    if what == "truss": json.dump({k: round(v, 5) for k, v in T.items()}, open(HERE / "results/C4_truss.json", "w"), indent=1); print(json.dumps({k: round(v, 5) for k, v in T.items()}, indent=1))
    if what == "study":
        out = {}
        with ProcessPoolExecutor(15) as ex:
            js = {k: run(k, range(3000, 3100), gains("C3"), ex) for k in VAR if k not in ("C4", "w150s")}
            for k, f in js.items(): out[k] = dict(facts(k), **gather(f)[0]); print(k, out[k], flush=True)
        dump(out, "C4_study")
    if what == "tune":                        # same start (C3's gains), budget and development missions (seeds 0 to 23) for every variant
        import tune as U
        k, n = sys.argv[2], int(sys.argv[3]); f = HERE / f"gains/{k}.json"; old = json.load(open(f)) if f.exists() else None; i0 = old["evaluations"] if old else 0      # a stopped run carries on from its saved settings
        rng = np.random.default_rng(11 + i0); g = np.array(old["gains"]) if old else gains("C3"); seeds = range(24); best = U.total(k, g, seeds); first = old["start_cost"] if old else best; sig = 0.12 if old else 0.2
        for i in range(i0, n):
            q = g * np.exp(sig * rng.standard_normal(len(g)) * (rng.random(len(g)) < 0.3)); q[12] = min(q[12], 2.0); q[19] = min(q[19], 2.0); c = U.total(k, q, seeds)
            if c < best: best, g = c, q; sig = min(sig * 1.25, 0.4)
            else: sig = max(sig * 0.985, 0.06)
            if i % 10 == 9: json.dump(dict(entry=k, evaluations=i + 1, start_cost=first, cost=best, gains=[float(x) for x in g]), open(HERE / f"gains/{k}.json", "w"), indent=1)
        print(k, "cost", round(first, 2), "to", round(best, 2))
    if what == "compare":                     # tuned gains, missions not used for tuning
        out = {}
        with ProcessPoolExecutor(15) as ex:
            js = {k: run(k, range(int(sys.argv[-1]), int(sys.argv[-1]) + 200), gains(k), ex) for k in sys.argv[2:-1]}
            for k, f in js.items(): out[k] = dict(facts(k), **gather(f)[0]); print(k, {q: out[k][q] for q in ("reserve", "height_dev", "vane_over_s", "min_tw", "down", "full", "down_windy", "full_windy", "windy", "med_hover_radius", "med_reserve", "fails")}, flush=True)
        dump(out, "C4_compare" + ("" if sys.argv[-1] == "3000" else "_" + sys.argv[-1]))
    print(round(time.time() - t0), "s")
