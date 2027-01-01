"""Does a wing close to the duct replace the tail? python tail_study.py static | fly KEY...  Keys: BASE:shift(a|b)(w), n = ring lift removed."""
import json, math, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import designs as D, model as M, mission as X, trials as TR, options_study as O, wing_study as W
HERE = Path(__file__).resolve().parent; Z = np.zeros(3); G = M.G; CR, TAPER, S, AR, MAC, CLA = D.planform(D.C4_)
WL = dict(wl=0.024, swl=0.00648, zwl=-0.023)        # 80 mm up, 30 mm down, chord 72 to 45 mm; 12 g a side [E, 8 to 20]
V2 = {}
def add(k, base, **c): e = dict(O.OPT[base], **c); e["key"] = k; V2[k] = e
SH = (-50, 0, 25, 50, 75, 100)
for name, base, x in (("A11nw", "A11nw", {}), ("Bsw", "Bsw", {}), ("Bn", "Bsw", dict(slope=0.0))):
    ws = O.OPT[base]["wshift"]; cg = O.build(O.OPT[base])[1]["xcg"]
    for s in SH:
        add(f"{name}:{s}a", base, wshift=ws + s / 1e3, hold=cg, **x); add(f"{name}:{s}b", base, wshift=ws + s / 1e3, follow=1, **x)
        add(f"{name}:{s}aw", base, wshift=ws + s / 1e3, hold=cg, **x, **WL)
for k, x in (("noside", dict(noside=1)),): add("Bsw:" + k, "Bsw", **x)
O.OPT.update(V2); TR.BY.update(V2)

def deriv(p, v, th, T, u):
    e = 1e-3
    def f(da, db): a = th + da; return M.total(p, np.array([v * math.cos(a) * math.cos(db), v * math.sin(db), v * math.sin(a) * math.cos(db)]), Z, T, 0.0, u, 0.0)[1]
    return (f(e, 0)[1] - f(-e, 0)[1]) / 2 / math.degrees(e), (f(0, e)[2] - f(0, -e)[2]) / 2 / math.degrees(e)      # nose-up moment per deg (stable < 0), nose-right moment per deg of air from the right (stable > 0)
def split(k, th, T, u, v):
    e = O.OPT[k]; p = TR.nominal(k)[0]; none = dict(cda=0.0, dfus=0.0, munk=0.0, clat=0.0, cyt=0.0, kside=0.0, ductproj=0.0, legside=0.0, hub=0.0, kskew=0.0, swl=0.0, vloss=0.0); w0 = np.array(deriv(p._replace(**none), v, th, T, 0.0))
    only = lambda *ks: np.array(deriv(p._replace(**{q: (getattr(p, q) if q in ks else z) for q, z in none.items()}), v, th, T, 0.0)) - w0
    nb = O.build(dict(e, blade=0, packs=O.build(e)[1]["packs"], slope=e.get("slope", 4.35)))[0]; xt = dict(clat=nb.clat, cyt=nb.cyt, xtail=nb.xtail, xct=nb.xct)
    ring = np.array(deriv(p._replace(**{**none, **xt}), v, th, T, 0.0)) - w0; tail = only("clat", "cyt")
    vane = np.array(deriv(p, v, th, T, u)) - np.array(deriv(p._replace(kskew=0.0), v, th, T, u)) if p.kskew > 0 else np.zeros(2)
    if p.nfan and e["fins"] != "none": raise ValueError
    o = dict(wing=w0, winglets=only("swl"), body=only("dfus", "munk", "cda"), ring_surface=ring, air_turned_by_ring_or_prop=only("kside", "ductproj", "hub"), leg_covers=tail - ring + only("legside"), vanes=vane); tot = np.array(deriv(p, v, th, T, u)); o["unassigned"] = tot - sum(o.values()); o["total"] = tot
    return o
def static(k):
    p, i, tab, vc, vs = TR.nominal(k); e = O.OPT[k]; th, T, u = X.trim_tables(p, np.array([vc]), np.array([0.0]), np.array([0.0]))[0, 0, 0]; lim = p.travel; te = p.xwac + 0.75 * CR; front = 0.885 if e["ring"] else 0.905 - 0.008
    sp = split(k, th, T, u, vc); hov = {w: W.side(p, w)["use"] for w in (-8, 8)}; lat = W.lateral(p, 8.0); m = p.m; it = i["items"]; bm = 2 * it["front pack"][0]; need = (p.xcg * m - sum(v[0] * v[1] for n, v in it.items() if "pack" not in n or n == "battery rails, straps")) / bm
    return dict(gap_mm=1e3 * (front - te), gap_chords=(front - te) / CR, mass_g=1e3 * m, xcg_mm=1e3 * p.xcg, margin_pct=100 * i["margin"], front_pack=1e3 * i["packs"][0], rear_pack=1e3 * i["packs"][1], packs_mean_needed=1e3 * need, ixx=p.ixx, izz=p.izz, pitch_stiff=sp["total"][0], yaw_stiff=sp["total"][1], cruise_W=M.elec(p, T, vc * math.cos(th), 0.5 * p.cap)[0], cruise_vane=u,
        trans_0=float(np.abs(tab[:, 8, 3, 2]).max()) / lim, trans_acc2=float(np.abs(tab[:, 12, 3, 2]).max()) / lim, trans_speeds_over_95=float((np.abs(tab[:, 8, 3, 2]) > 0.95 * lim).sum()), hover_back8=hov[-8], hover_belly8=hov[8], hover_side8=lat[0],
        **{"P_" + n: x[0] for n, x in sp.items()}, **{"Y_" + n: x[1] for n, x in sp.items()})
def job(a):
    k, s, g, ks, ext = a; return dict(O.job((k, s, g, ks, ext)), key=k)
def gsnap(n): return json.load(open(HERE / f"gains/snap/OPT_{n}.json"))["gains"]
if __name__ == "__main__":
    t0 = time.time(); what = sys.argv[1]
    if what == "static":
        with ProcessPoolExecutor(3) as ex: ks = [k for k in V2 if "noside" not in k]; o = dict(zip(ks, ex.map(static, ks)))
        json.dump(o, open(HERE / "results/tail_static.json", "w"), indent=1)
        for b in ("A11nw", "Bsw", "Bn"):
            for c in ("a", "b", "aw"):
                q = [f"{b}:{s}{c}" for s in SH]; print(f"\n{b + ' ' + c:32s}" + "".join(f"{s:>9d}" for s in SH))
                for n in o[q[0]]:
                    if any(abs(o[k][n]) > 5e-7 for k in q): print(f"{n:32s}" + "".join(f"{o[k][n]:9.4f}" if n[1] == "_" or "stiff" in n or n[:2] in ("ix", "iz") else f"{o[k][n]:9.3f}" for k in q))
    if what == "fly":       # KEY[/gains name][@side push][+sn=0]
        with ProcessPoolExecutor(3) as ex:
            for kk in sys.argv[2:]:
                z = kk.split("+"); ext = {"sn": 1.0}; ext.update({q.split("=")[0]: float(q.split("=")[1]) for q in z[1:]}); a, _, ks = z[0].partition("@"); k, _, gn = a.partition("/"); gn = gn or ("Bsw" if k.startswith("B") else "A11nw"); g = gsnap(gn)
                r = list(ex.map(job, [(k, s, g, float(ks or 1), ext) for s in range(200, 320)], chunksize=4)); dn = [x for x in r if x["completed"]]; md = lambda q: round(float(np.median([x[q] for x in dn])), 3) if dn else None
                print(kk, dict(down=len(dn), full=int(sum(x["full"] for x in r)), standing_full=int(sum(x["full"] and not x["fell"] for x in r)), fell=int(sum(x["fell"] for x in r)), reserve=md("reserve"), hdev=md("height_dev_m"), radius=md("hover_radius_m")), round(time.time() - t0), "s", flush=True)
                json.dump(r, open(HERE / ("results/tail_" + kk.translate(str.maketrans(":/@+=", "_____")) + ".json"), "w"), default=float)
    print(round(time.time() - t0), "s")
