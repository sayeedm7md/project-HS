"""D1: the half-scale demo model as a flying aircraft, derived from the full C4 design.

Nothing of the shape is typed in here. flight_sim/designs.py builds the full C4 and this file scales the result, so a change to C4
reaches the demo as soon as the main branch is merged. Only the parts (parts.py) and the small-scale air data below are its own.
Importing this module adds entry "D1" to the original simulator without editing it.
"""
import json, math, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent
sys.path[:0] = [str(ROOT / "flight_sim"), str(HERE)]
import designs as D, model as M, trials as TR
import lr1_sizing as SZ
import parts as Q
FULL = "C4"; S = Q.S; ORIG = D.build
C4 = next(x for x in D.EXTRA if x["key"] == FULL)
ENTRY = dict(C4, key="D1", name="Half-scale demo model", by="scaled from C4", demo=True, fan="EDF64", batt="demo")
AIR = json.load(open(HERE / "foil.json"))["used"]          # clmax and cd0 of the wing at the demo's Reynolds number (foil.py)
KG = 9.80665

def build(e, **over):
    if not e.get("demo"): return ORIG(e, **over)
    pf, inf = ORIG(C4); f = Q.FAN64; s = S; g = {}
    for r in Q.PARTS:
        if r[1] != "model": g[r[4]] = g.get(r[4], 0) + r[3] / 1e3
    assert set(g) <= set(inf["items"]), set(g) - set(inf["items"])
    it = {k: (m, None if k == "battery" else Q.PLACE.get(k, inf["items"][k][1] * s), inf["items"][k][2] * s, inf["items"][k][3] * s) for k, m in g.items()}
    m = sum(v[0] for v in it.values()); mom = sum(v[0] * v[1] for v in it.values() if v[1] is not None)
    xnp, mac = inf["xnp"] * s, pf.mac * s; Lb = Q.PACK["length"]                     # same shape, so the neutral point scales with length
    lo, hi = Q.BAY[0] + Lb / 2, Q.BAY[1] - Lb / 2
    xb = ((xnp - Q.BALANCE * mac) * m - mom) / it["battery"][0]; xbu = min(max(xb, lo), hi); it["battery"] = (it["battery"][0], xbu, Lb, 0.02 * s)
    xcg = sum(v[0] * v[1] for v in it.values()) / m; margin = (xnp - xcg) / mac
    iyy = sum(v[0] * ((v[1] - xcg) ** 2 + v[2] ** 2 / 12 + v[3] ** 2 / 2) for v in it.values()); iw = it["wing"][0] * (pf.span * s) ** 2 / 12 * 0.8
    ixx = iw + sum(v[0] * v[3] ** 2 for v in it.values())
    # drag area at the demo's own Reynolds number; feet and antennas (0.0016 m2 at full size) scale with area
    keep = SZ.FANS["EDF120"]; SZ.FANS["EDF120"] = dict(keep, OD=Q.D_OUT, L=0.080 * s, D=Q.D_IN)
    full = lambda L, d, Lsc: SZ.drag_area_parasite(SZ.Design("x", "EDF120", L, d, pf.span * s, pf.cr * s, pf.taper, 0.1, 1.7), 20.0, M.RHO)
    # drag_area_parasite adds 0.05 m to the fan length for the duct; 0.040 + 0.05 = 0.090 is longer than the real 0.065, so give 0.015
    SZ.FANS["EDF120"]["L"] = Q.L_DUCT - 0.05
    cda = (full(1.0 * s, pf.dfus * s, s) - 1.10 * 0.0016 * (1 - s * s)) * 1.15 + C4["open_tail"]["cda"] * s * s; SZ.FANS["EDF120"] = keep
    ae = math.pi / 4 * (Q.D_IN ** 2 - f["hub"] ** 2); t0 = f["thrust_g"] / 1e3 * KG; pw = f["volts"] * f["amps"]
    eta_s = 0.5 * t0 * math.sqrt(t0 / (1.225 * ae)) / pw
    w = 40000 * 2 * math.pi / 60; ph = 0.5 * m * KG * math.sqrt(m * KG / (M.RHO * ae)) / 0.8          # rotor speed in hover assumed
    a, rv, _ = Q.vane()
    v = pf._asdict()
    v.update(m=m, ixx=ixx, iyy=iyy, izz=iyy + iw, xcg=xcg, S=pf.S * s * s, mac=mac, cr=pf.cr * s, span=pf.span * s, xwac=pf.xwac * s, clmax=AIR["clmax"], cd0w=AIR["cd0"],
             dfus=pf.dfus * s, lfus=pf.lfus * s, xfus=pf.xfus * s, munk=pf.munk * s ** 3, cda=cda, xtail=pf.xtail * s, xct=pf.xct * s, ae=ae, xin=pf.xin * s, ductproj=pf.ductproj * s * s,
             xvane=Q.XVANE, avane=a / 2, clv=0.80, rvane=rv,        # the model counts 4 effective vanes per axis, the demo has 2 per axis, hence half the area
             t0=t0, v0=f["volts"], i0=f["amps"], vzero=pf.vzero * 73.7 / 82.0, eta_s=eta_s, tau_fan=0.10, hgyro=9.5e-6 * w, qres=0.15 * ph / w,
             cap=Q.PACK["ah"], r=Q.PACK["r"], ncell=6.0, aux=6.0)                        # pack resistance: see parts.py
    for k, x in over.items():
        if k == "dcg": v["xcg"] += x
        elif k == "aero":
            for kk in ("cda", "clat", "cyt", "munk", "cd0w"): v[kk] *= x
        elif k == "inertia":
            for kk in ("ixx", "iyy", "izz"): v[kk] *= x
        else: v[k] *= x
    p = M.P(**{k: float(x) for k, x in v.items()}); b = dict(ah=Q.PACK["ah"], wh=Q.PACK["wh"], m=Q.PACK["m"])
    return p, dict(mass=m, xnp=xnp, xcg=xcg, xb=xbu, xb_ideal=xb, fits=0.04 <= margin <= 0.16, margin=margin, wh=b["wh"], items=it, batt=b, fan=dict(f), eta_s=eta_s)

D.build = build
D.EXTRA.append(ENTRY); TR.BY["D1"] = ENTRY
TR.RANGES["dcg"] = (-0.005, 0.005)                         # 10 mm on the full aircraft is 5 mm on this one; every other range is unchanged

if __name__ == "__main__":
    p, i = build(ENTRY); V, I, T = M.full_power(p, 0.0); V2, I2, T2 = M.full_power(p, 0.6 * p.cap); vs = math.sqrt(2 * p.m * M.G / (M.RHO * p.S * p.clmax))
    print(json.dumps(dict(mass_g=1e3 * i["mass"], xcg=1e3 * i["xcg"], margin=i["margin"], xb=1e3 * i["xb"], xb_ideal=1e3 * i["xb_ideal"], stall=vs, thrust_ratio_full=T / p.m / M.G, thrust_ratio_60pct_used=T2 / p.m / M.G, volts=V, amps=I, eta=p.eta_s,
        hover_W=M.elec(p, p.m * M.G, 0.0, 0.3)[0], vane_N=M.vane_cap(p, p.m * M.G, 0.0), pitch_acc_max=M.vane_cap(p, p.m * M.G, 0.0) * (p.xvane - p.xcg) / p.iyy, cda=p.cda, cda_c4=ORIG(C4)[0].cda * .25, ixx=p.ixx, iyy=p.iyy, munk=p.munk), indent=1, default=float))
