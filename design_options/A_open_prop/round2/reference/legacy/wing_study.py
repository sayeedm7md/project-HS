"""Wing height and wing position study. python wing_study.py signs | static | fly FIRST COUNT KEY...   (3 workers at most)"""
import json, math, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import designs as D, model as M, mission as X, trials as TR, options_study as O
HERE = Path(__file__).resolve().parent; BASE = ("A11w", "A11nw", "Bsw"); G = M.G
ZW = -0.050                     # wing chord line: half the 82 mm body plus about half of an 18 mm thick root [E]
PZ = 0.005                      # packs lowered: a 52 x 47 mm pack in the 78 mm bore can go down 5.6 mm before its corners touch
DCDA = 2e-4                     # extra drag of the wing-body joint and saddle, m2 [E, 0 to 6e-4]
def clb(zw, f=1.0): return f * 1.2 * math.sqrt(D.planform(D.C4_)[3]) * (zw / D.SPAN) * (2 * D.BODY / D.SPAN)      # handbook formula from memory, per rad [E, 0 to 2 times]
VAR = {}
def add(b, tag, **k): e = dict(O.OPT[b], **k); e["key"] = b + tag; VAR[e["key"]] = e
for b in BASE:
    ws = O.OPT[b]["wshift"]; pk = O.build(O.OPT[b])[1]["packs"]; top = dict(zw=ZW, dcda=DCDA, clb=clb(ZW))
    add(b, ":C")                                                      # present aircraft
    add(b, ":T", **top, packs=pk)                                     # only the wing goes up
    add(b, ":Td", **top, packs=pk, packz=PZ)                          # and the packs go down 5 mm
    add(b, ":Thi", zw=ZW, dcda=6e-4, clb=clb(ZW, 2.0), packs=pk, packz=PZ)      # pessimistic estimates
    for s in (50, 100):
        add(b, f":C{s}", wshift=ws - s / 1e3)                         # centre wing forward, packs moved as far as the spar lets them
        add(b, f":T{s}", **top, packz=PZ, free=1, wshift=ws - s / 1e3)      # top wing forward, packs free to slide past it
    for q in range(int(round(1e3 * ws)), -200, -5):                   # farthest forward top wing that still holds 8% balance
        e = dict(O.OPT[b], **top, packz=PZ, free=1, wshift=q / 1e3)
        if O.build(e)[1]["margin"] < 0.0799: break
        best = q
    add(b, ":Tf", **top, packz=PZ, free=1, wshift=best / 1e3)
O.OPT.update(VAR); TR.BY.update(VAR)
Z = np.zeros(3)

def side(p, w):
    """Holding still with w m/s of wind on belly (+) or back (-): balanced lean, then the worst vane use (stall angle and end stop)."""
    r = X.trim_tables(p, np.array([float(w)]), np.array([0.0]), np.array([0.0]))[0, 0, 0]; th, T, u = r
    sk = M.skew(p, np.array([w * math.cos(th), 0, w * math.sin(th)]), Z, T)[1] if p.kskew > 0 else 0.0
    return dict(lean=90 - math.degrees(th), T=T, u=u, use=max(abs(u) / p.travel, abs(u + sk)))
def lateral(p, w):
    """Nose straight up, wind along the wing: left-right vane use and roll use."""
    T = p.m * G; F, Q = M.aero(p, np.array([0., w, 0.]), Z, T); cap = M.vane_cap(p, T, 0.0); u = Q[2] / ((p.xvane - p.xcg) * cap); sk = M.skew(p, np.array([0., w, 0.]), Z, T)[0] if p.kskew > 0 else 0.0
    return max(abs(u) / p.travel, abs(u + sk)), (abs(Q[0]) + p.qres) / M.roll_cap(p, T, np.array([0., w, 0.]))
def static(k):
    p, i, tab, vc, vs = TR.nominal(k); b = k.split(":")[0]; ref = O.build(O.OPT[b])[1]
    r = X.trim_tables(p, np.array([vc]), np.array([0.0]), np.array([0.0]))[0, 0, 0]; th, T, u = r; va = np.array([vc * math.cos(th), 0, vc * math.sin(th)]); cap = M.vane_cap(p, T, va[0])
    def mom(da, beta=0.0):
        a = th + da; return M.total(p, np.array([vc * math.cos(a) * math.cos(beta), vc * math.sin(beta), vc * math.sin(a) * math.cos(beta)]), Z, T, 0.0, u, 0.0)
    e = 1e-3; F, Q = mom(0.0); Fs, Ms = mom(0.0, math.radians(5)); pw = M.elec(p, T, va[0], 0.5 * p.cap)[0]
    j = {a: int(round((a + 4) / 0.5)) for a in (-2, 0, 2)}; az = 3; lim = p.travel
    hov = {w: side(p, w) for w in (-8, -6, -4, -2, 0, 2, 4, 6, 8)}; lat = lateral(p, 8.0)
    return dict(mass_g=1e3 * p.m, wing_shift_mm=1e3 * O.OPT[k]["wshift"], xcg_mm=1e3 * p.xcg, zcg_mm=1e3 * p.zcg, margin_pct=100 * i["margin"], front_pack=1e3 * i["packs"][0], rear_pack=1e3 * i["packs"][1], iyy=p.iyy,
        thrust_line_Nm_hover=-p.zcg * p.m * G, thrust_line_use_hover=-p.zcg * p.m * G / (M.vane_cap(p, p.m * G, 0.0) * (p.xvane - p.xcg)), cruise_pitch_deg=math.degrees(th), cruise_drag_T=T, cruise_W=pw, cruise_vane=u, residual_Nm=Q[1],
        stiffness_Nm_deg=(mom(e)[1][1] - mom(-e)[1][1]) / 2 / math.degrees(e), roll_use_5deg_slip=abs(Ms[0] - Q[0]) / M.roll_cap(p, T, va),
        trans_vane_0=float(np.abs(tab[:, j[0], az, 2]).max()) / lim, trans_vane_acc2=float(np.abs(tab[:, j[2], az, 2]).max()) / lim, trans_vane_brake2=float(np.abs(tab[:, j[-2], az, 2]).max()) / lim, trans_V_at_max0=float(np.abs(tab[:, j[0], az, 2]).argmax()),
        **{f"hover_{w}": h["use"] for w, h in hov.items()}, hover_lean8=hov[8]["lean"], side8=lat[0], side8_roll=lat[1])
def signs():
    p = TR.nominal("A11nw:T")[0]; c = TR.nominal("A11nw:C")[0]; q = 0.5 * M.RHO * 25 ** 2 * p.S
    ze = p._replace(clb=0.0, zcg=0.0); z0 = ze._replace(zw=0.0); f = lambda P, va, om=Z: M.aero(P, np.array(va, float), np.array(om, float), 5.0)
    al = -p.iw; v = [25 * math.cos(al), 0, 25 * math.sin(al)]      # wing at zero lift: only profile drag
    dM = f(ze, v)[1][1] - f(z0, v)[1][1]; hand = 0.050 * q * p.cd0w * math.cos(al); print(f"drag of a top wing pitches nose up (+): sim {dM:+.5f}, hand {hand:+.5f} N m")
    dM = M.total(p, Z, Z, p.m * G, 0., 0., 0.)[1][1]; print(f"c.g. above the thrust line, thrust pitches nose up (+): sim {dM:+.5f}, hand {-p.zcg * p.m * G:+.5f} N m")
    r = f(p._replace(zcg=0.0), [25, 25 * math.radians(5), 0])[1][0] - f(ze, [25, 25 * math.radians(5), 0])[1][0]; print(f"air from the right rolls a top wing left (-): sim {r:+.5f}, hand {q * D.SPAN * p.clb * math.radians(5):+.5f} N m")
    a = f(ze, [25, 0, 0], [0, 1.0, 0]); b_ = f(z0, [25, 0, 0], [0, 1.0, 0]); print(f"nose-up rate moves a top wing backward, less air speed, less lift: dFz {a[0][2] - b_[0][2]:+.4f} N (+ = less lift), hand {2 * 0.05 / 25 * abs(b_[0][2]):.3f} at most, dMy {a[1][1] - b_[1][1]:+.4f}")
    a = f(ze, [20, 0, 2], [0, 0, 0.5]); b_ = f(z0, [20, 0, 2], [0, 0, 0.5]); print("yaw rate and roll, force and moment change from height only:", np.round(a[0] - b_[0], 5), np.round(a[1] - b_[1], 5))
    F, Q = M.total(p, np.array([0., 0., 0.]), Z, p.m * G, 0.5, 0., 0.); F0, Q0 = M.total(p, Z, Z, p.m * G, 0., 0., 0.); print(f"vane push right below the c.g. rolls: sim {Q[0] - Q0[0]:+.5f}, hand {p.zcg * (F[1] - F0[1]):+.5f}")
    print("zcg by hand", -(0.2303 + 0.040) * 0.050 / p.m, "model", p.zcg)
def job(a):
    k, s, g = a; m = O.job((k, s, g, 1.0, {"sn": 1.0})); return dict(m, key=k)
def gains(b): return json.load(open(HERE / f"gains/snap/OPT_{b}.json"))["gains"]
if __name__ == "__main__":
    t0 = time.time(); what = sys.argv[1]
    if what == "signs": signs()
    if what == "static":
        o = {k: static(k) for k in VAR}; json.dump(o, open(HERE / "results/wing_static.json", "w"), indent=1)
        for b in BASE:
            ks = [k for k in VAR if k.startswith(b + ":")]; print(f"\n{b:24s}" + "".join(f"{k.split(':')[1]:>9s}" for k in ks))
            for n in o[ks[0]]: print(f"{n:24s}" + "".join(f"{o[k][n]:9.3f}" for k in ks))
    if what == "fly":
        a, n = int(sys.argv[2]), int(sys.argv[3]); assert a + n <= 1000; tag = time.strftime("%H%M%S")
        with ProcessPoolExecutor(3) as ex:
            for k in sys.argv[4:]:
                g = gains(k.split(":")[0]); r = list(ex.map(job, [(k, s, g) for s in range(a, a + n)], chunksize=4)); dn = [x for x in r if x["completed"]]; md = lambda q, S=dn: round(float(np.nanmedian([x[q] for x in S])), 4) if S else None
                print(k, json.dumps(dict(down=len(dn), full=sum(x["full"] for x in r), standing_full=sum(x["full"] and not x["fell"] for x in r), fell=sum(x["fell"] for x in r), reserve=md("reserve"), energy=md("energy_Wh"), radius=md("hover_radius_m"), hdev=md("height_dev_m"), over_s=md("vane_over_limit_s", r), over_1s=sum(x["vane_over_limit_s"] > 1 for x in r)), default=float), round(time.time() - t0), "s", flush=True)
                json.dump(r, open(HERE / f"results/wing_{k.replace(':', '_')}_{a}_{n}.json", "w"), default=float)
    print(round(time.time() - t0), "s")
