"""Options study: open propeller (A), large ring without fins (B), large ring with small fins (C), on the same missions as C4 and C5.
Usage: python options_study.py facts | tune KEY | fly FIRST COUNT KEY...     Results: results/OPT_*.json
Every value marked [E] is an estimate, not a measurement. Source codes (S1-003 ...) are records in docs/ring_research."""
import json, math, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import designs as D, model as M, trials as TR, c5_study as Z
HERE = Path(__file__).resolve().parent; G = M.G; RHO = M.RHO

# parts found missing from the old mass list (3D model of C3, default branch): motor mount, rails, arming plug, cable, wire cover. No inlet guard on any design
MISSING = {"motor mount, extra": (0.0373, 0.90, 0.011, 0.03), "wire cover": (0.0124, 0.86, 0.10, 0.06), "battery rails, straps": (0.0176, 0.40, 0.33, 0.03),
           "arming plug": (0.0109, 0.097, 0.03, 0.04), "arming cable": (0.0700, 0.300, 0.40, 0.02)}
# largest vane side force at 15 deg as a share of thrust: 0.22 for 8 vanes [E], from 0.129 measured with 1 pair (S3-001). Thrust lost per newton of side force: 0.5 [E],
# between 0.2 (drag of a small wing) and 1.5 (S3-001)
VSHARE, VLOSS = 0.22, 0.5

# motor and propeller, open, maker bench values: thrust N, volts, amps, disc mm, mass of motor and propeller kg [prop 17 g; EMAX motor mass not found, 175 g E]
PROPS = {"10": dict(D=0.254, t0=56.3, v0=31.3, i0=76.6, m=0.192, src="EMAX ECO II 3220 700KV, Gemfan 1050 three-blade (S5-032)"),
         "11": dict(D=0.279, t0=61.5, v0=31.28, i0=81.5, m=0.196, src="EMAX ECO II 3220 700KV, HQ 1145 three-blade (S5-032)")}
PCRUISE = 304 / 0.78                            # battery W for 8 N at 25 m/s: UIUC 10x5 scaled to 3 blades 304 W shaft, motor and controller 78% [E]
BAT = dict(wh=222.0, ah=7.5, m=1.542, r=0.035 * (8 / 12) ** 2 + 0.003, L=0.165)      # the same cells as the 12S pack, as two 4S packs in series, one each side of the spar [E]
HUB, XDISC, FEET, RFOOT = 0.045, 0.905, 1.140, 0.300
BORE = 0.258                                    # ring bore, 1.7 mm gap round a 254.6 mm propeller; not yet shown to survive bending and vibration
def ring_gain(gap_mm):
    """Extra thrust of the ring at equal power: half of what Martin and Tung measured (S1-003, Fig. 8), because the open propeller in that test was poor [E]."""
    return 0.5 * float(np.interp(gap_mm, [1.3, 1.9, 2.5, 3.4, 5.3], [0.32, 0.21, 0.11, 0.08, 0.03]))

def tripod(m, top, low, RFOOT=RFOOT):
    """1 leg of 3 straight carbon tubes 8/6 mm: to the ring top (1) and the lower edge (2, 60 deg apart), meeting at the foot."""
    foot = np.array([FEET, RFOOT, 0.0]); r = low[1]; a = math.radians(30)
    P = [np.array([top[0], top[1], 0.0]), np.array([low[0], r * math.cos(a), r * math.sin(a)]), np.array([low[0], r * math.cos(a), -r * math.sin(a)])]
    d = [p - foot for p in P]; L = np.array([np.linalg.norm(x) for x in d]); U = np.array([x / l for x, l in zip(d, L)]).T
    od, idd = 0.008, 0.006; A = math.pi / 4 * (od ** 2 - idd ** 2); I = math.pi / 64 * (od ** 4 - idd ** 4)
    F = m * G + m * 1.5 ** 2 / 2 / 0.015                       # whole landing at 1.5 m/s on 1 leg, stopped in 15 mm by a rubber foot [E]
    worst = 0.0; push = 0.0
    for q in range(12):
        f = np.array([-F, 0.5 * F * math.cos(q * math.pi / 6), 0.5 * F * math.sin(q * math.pi / 6)]); n = np.linalg.solve(U, -f); worst = max(worst, np.abs(n).max()); push = max(push, (np.maximum(-n, 0) / (math.pi ** 2 * 90e9 * I / L ** 2)).max())      # compression only
    sin = np.sqrt(1 - U[0] ** 2)
    return dict(each_g=1e3 * (A * L.sum() * 1600) + 3 * 2.5 + 4 + 4, tube_mm=[round(1e3 * x) for x in L], stress_MPa=worst / A / 1e6, buckling_use=push, cda=4 * 1.1 * od * float((L * sin ** 3).sum()) * 0.45)      # fittings, foot, slim sleeves; sleeves cut drag to 45% [E]
MAT = {0: (1600, 90e9), 1: (2700, 69e9), 2: (7850, 200e9)}      # carbon tube, aluminium tube, steel tube: kg/m3, Pa
def strut(m, top, low, RFOOT, hoop, mat=0, sleeve=0.25, od=(0.010, 0.008), wall=0.001, stop=0.030):
    """1 leg of 3 straight tubes as in the user's pictures. Upper tube 10 mm, lower 2 tubes 8 mm, 1 mm wall. The foot stops the landing in 30 mm [E]. hoop: radius of the hoop the lower tubes hold on to, 0 when the ring does it."""
    rho, E = MAT[int(mat)]; foot = np.array([FEET, RFOOT, 0.0]); r = low[1]; a = math.radians(30)
    d = [np.array([top[0], top[1], 0.0]) - foot, np.array([low[0], r * math.cos(a), r * math.sin(a)]) - foot, np.array([low[0], r * math.cos(a), -r * math.sin(a)]) - foot]
    L = np.array([np.linalg.norm(x) for x in d]); U = np.array([x / l for x, l in zip(d, L)]).T; o = np.array([od[0], od[1], od[1]]); i = o - 2 * wall
    A = math.pi / 4 * (o ** 2 - i ** 2); I = math.pi / 64 * (o ** 4 - i ** 4); F = m * G + m * 1.5 ** 2 / 2 / stop; s = b = 0.0      # whole landing at 1.5 m/s on 1 leg, plus half of it sideways from any direction
    for q in range(24):
        n = np.linalg.solve(U, -np.array([-F, 0.5 * F * math.cos(q * math.pi / 12), 0.5 * F * math.sin(q * math.pi / 12)])); s = max(s, (np.abs(n) / A).max()); b = max(b, (np.maximum(-n, 0) * L ** 2 / (math.pi ** 2 * E * I)).max())
    hp = math.pi / 4 * (0.008 ** 2 - 0.006 ** 2) * 2 * math.pi * hoop * rho / 4
    return dict(each_g=1e3 * ((A * L).sum() * rho + hp) + 26.0, tube_mm=[round(1e3 * x) for x in L], stress_MPa=s / 1e6, buckling_use=b, cda=4 * 1.1 * float((o * L * (1 - U[0] ** 2) ** 1.5).sum()) * sleeve + 1.1 * 0.008 * 4 * hoop * sleeve)      # 26 g: fittings, wing-shaped sleeves, soft foot; sleeves cut drag to 25%, 0.45 as the bad case [E]
ROPE = {1.0: dict(d=0.0010, kgm=0.0045, breaks=650.0), 1.5: dict(d=0.0015, kgm=0.010, breaks=1500.0)}      # thin steel wire rope, mm: kg/m, breaking load N [E, check the label of the one bought]
def cable_leg(m, top, low, RFOOT, side, mat=0, sleeve=0.35, od=0.010, wall=0.001, stop=0.030, chord=0.024, rope=1.5):
    """1 leg: 1 straight tube pushed, 2 thin steel cables pulled. low: station and radius where the cables end, side: their angle from the leg, deg.
    Tube cover 12 x 24 mm: drag 35% of the round tube [E]. In side wind the wide face counts in full."""
    CABLE = ROPE[rope]; rho, E = MAT[int(mat)]; foot = np.array([FEET, RFOOT, 0.0]); a = math.radians(side); r = low[1]
    d = [np.array([top[0], top[1], 0.0]) - foot, np.array([low[0], r * math.cos(a), r * math.sin(a)]) - foot, np.array([low[0], r * math.cos(a), -r * math.sin(a)]) - foot]
    L = np.array([np.linalg.norm(x) for x in d]); U = np.array([x / l for x, l in zip(d, L)]).T; i = od - 2 * wall; A = math.pi / 4 * (od ** 2 - i ** 2); I = math.pi / 64 * (od ** 4 - i ** 4)
    F = m * G + m * 1.5 ** 2 / 2 / stop; s = b = pull = 0.0; slack = 1e9
    for q in range(24):
        for h in (0.0, 0.25, 0.5):
            n = np.linalg.solve(U, -np.array([-F, h * F * math.cos(q * math.pi / 12), h * F * math.sin(q * math.pi / 12)])); s = max(s, abs(n[0]) / A); b = max(b, max(-n[0], 0) * L[0] ** 2 / (math.pi ** 2 * E * I)); pull = max(pull, n[1], n[2]); slack = min(slack, n[1], n[2])
    sn = np.sqrt(1 - U[0] ** 2); cs = 1.1 * CABLE["d"] * (L[1:] * sn[1:] ** 3).sum(); w = chord if sleeve < 1 else od
    side_ = 2 * 1.2 * w * L[0] + 2 * 1.1 * 0.012 * L[0] * abs(U[0][0]) ** 3 + 4 * 1.1 * CABLE["d"] * L[1:].sum() * 0.6
    return dict(each_g=1e3 * (A * L[0] * rho + CABLE["kgm"] * L[1:].sum()) + 26.0, tube_mm=[round(1e3 * x) for x in L], stress_MPa=s / 1e6, buckling_use=b, cable_use=pull / CABLE["breaks"], cable_least_N=slack, cda=4 * (1.1 * od * L[0] * sn[0] ** 3 * sleeve + cs), side=side_, blade=2 * w * L[0] * 1.25 if sleeve < 1 else 0.0)      # blade: the covers also work as small tail fins, half the slope of a clean swept wing [E]
def rod(m, start, RFOOT=RFOOT):
    l = Z.leg(1e3 * RFOOT, 0.0115, 0.0065, foot_s=1e3 * FEET, m=m, TOP=(1e3 * start[0], 1e3 * start[1])); return dict(each_g=l["each_g"] + 9.0, stress_MPa=l["stress_MPa"], length_mm=l["length_mm"], sink_mm=l["sink_mm"], cda=0.3 * l["cda_round"])

FINS = {"none": dict(yaw=0.0, pitch=0.0, m=0.0, cda=0.0), "tail": dict(yaw=2 * 0.110 * 0.100 * 2.9, pitch=0.8 * 2 * 0.110 * 0.100 * 2.9, m=0.080, cda=0.0005),       # 4 fins in X, 110 x 100 mm, slope 2.9 per rad [E]
        "small": dict(yaw=2 * 0.080 * 0.080 * 2.7, pitch=0.8 * 2 * 0.080 * 0.080 * 2.7, m=0.045, cda=0.0003)}                                                       # 80 x 80 mm

def build(e, **over):
    """over: name = factor; "=name" sets a value; "!name" changes a design assumption without telling the controller or moving the packs."""
    mods = {k[1:]: over.pop(k) for k in list(over) if k[0] == "!"}; sets = {k[1:]: over.pop(k) for k in list(over) if k[0] == "="}
    if mods: e = dict(e, packs=build(e)[1]["packs"], **mods)
    pr = PROPS[e["prop"]]; ring = e["ring"]; fin = FINS[e["fins"]]; d = e.get("bore", BORE) if ring else pr["D"]; gain = e.get("gain", ring_gain(500 * (d - 0.2546))) if ring else 0.0
    CH = e.get("ch", 0.140); LIP = e.get("lip", 0.862); EXIT = LIP + CH
    disc = math.pi / 4 * (d ** 2 - HUB ** 2); ae = disc if ring else disc / 2                    # an open jet shrinks to half the disc, a straight ring keeps it full
    avane = VSHARE * 2 * ae / (4 * 0.85); rout = d / 2 * (0.93 if ring else 0.78); rin = 0.028; vm = 8 * avane * 1.6 + 0.02
    CR, TAPER, S, AR, MAC, CLA = D.planform(D.C4_); w_ = D.C4_["wing"]; ws = e.get("wshift", 0.0); xw = 0.5565 + ws
    rr = d / 2 + (0.010 if ring else 0.016); m0 = e.get("mguess", 4.1)
    if e["legs"] == "strut": lg = strut(m0, (0.888 if ring else 0.845, rr), (min(EXIT, 0.955) if ring else 0.955, rr), e["foot"], 0.0 if ring else rr, e.get("legmat", 0), e.get("sleeve", 0.25))
    elif e["legs"] == "cable": lg = cable_leg(m0, (0.888 if ring else 0.845, rr), (min(EXIT, 0.955) if ring else 0.98, rr), e["foot"], e.get("cableside", 35.0 if ring else 90.0), e.get("legmat", 0), e.get("sleeve", 0.35), rope=1.5 if ring else 1.0)
    else: lg = tripod(m0, (LIP + 0.02, rr), (EXIT if ring else 0.99, rr), e["foot"]) if e["legs"] == "truss" else rod(m0, (LIP + 0.10, rr), e["foot"])
    if ring: frame = 0.175 * (0.25 + 0.75 * CH / 0.140) + 0.050 + 0.015; rcda = e.get("ringcd", 0.065) * CH * d; fcda = 0.0004           # ring 175 g (100 to 250), 4 short arms 50 g, joints [E]
    else: frame = 0.090 + 0.030 + 0.020; rcda = 0.0; fcda = 0.0009                                       # 4 arms that reach round the propeller 90 g, cross that holds the vanes 30 g, joints [E]
    bm, L = e.get("batt", 1.0) * BAT["m"], BAT["L"]; shell = 2.2 * math.pi * D.BODY * 0.80 * 0.88
    it = {"motor and propeller": (pr["m"], XDISC - 0.01, 0.05, 0.02), "speed controller": (0.100, 0.76, 0.08, 0.02), "ring or frame": (frame, 0.93, 0.13, d / 2), "vanes": (vm, 0.98, 0.05, d / 4), "fins": (fin["m"], 0.93, 0.10, d / 2 + 0.05),
          "legs": (4 * lg["each_g"] / 1e3, 1.05, 0.12, 0.7 * e["foot"]), "vane servos": (0.120, 0.93, 0.03, d / 2), "aileron servos and linkages": (0.040, 0.63 + ws, 0.02, 0.45), "wiring": (0.120, 0.60, 0.50, 0.02), "wing": (w_["mass"], 0.60 + ws, 0.15, 0.0),
          "body shell": (shell, 0.40, 0.80, D.BODY / 2), "flight controller, GNSS, radio": (0.150, 0.08, 0.06, 0.02), "relay payload": (0.100, e.get("xpay", 0.18), 0.08, 0.02), **MISSING}
    # tail force per rad and per unit of dynamic pressure, m2. Ring slope 4.35 on inner diameter x chord (S4-017, plot), 24% less in pitch behind the wing (same ratio as the older vortex-lattice value)
    fin = dict(fin, yaw=fin["yaw"] + lg.get("blade", 0.0), pitch=fin["pitch"] + 0.8 * lg.get("blade", 0.0)) if e.get("blade", 1) else fin
    slope = e.get("slope", 4.35); ry = slope * d * CH if ring else 0.0; rp = 0.76 * ry; xr = LIP + 0.27 * CH if ring else XDISC; xf = 0.935
    pit = max(rp + fin["pitch"], 1e-9); yaw = max(ry + fin["yaw"], 1e-9); xp = (rp * xr + fin["pitch"] * xf) / pit; xy = (ry * xr + fin["yaw"] * xf) / yaw
    clat = pit / S; munk = D.CLA * D.MUNK * D.S; xnp = (xw * CLA + clat * xp) / (CLA + clat) - munk / S / (CLA + clat)
    tgt = xnp - 0.08 * MAC; m = sum(v[0] for v in it.values()) + bm; mom = sum(v[0] * v[1] for v in it.values())
    # front pack ends at the spar or earlier, rear pack starts behind it; slide the front pack first, then the rear one
    f_lo, f_hi, r_lo, r_hi = 0.23 + L / 2, 0.545 + ws - L / 2, 0.585 + ws + L / 2, 0.80 - L / 2
    need = 2 * (tgt * m - mom) / bm; r_ = min(max(need - (f_lo + f_hi) / 2, r_lo), max(r_hi, r_lo)); f_ = min(max(need - r_, f_lo), f_hi); r_ = min(max(need - f_, r_lo), max(r_hi, r_lo))
    if "packs" in e: f_, r_ = e["packs"]
    it["front pack"] = (bm / 2, f_, L, 0.02); it["rear pack"] = (bm / 2, r_, L, 0.02)
    xcg = sum(v[0] * v[1] for v in it.values()) / m; margin = (xnp - xcg) / MAC
    iyy = sum(v[0] * ((v[1] - xcg) ** 2 + v[2] ** 2 / 12 + v[3] ** 2 / 2) for v in it.values()); iw = w_["mass"] * D.SPAN ** 2 / 12 * 0.8; ixx = iw + sum(v[0] * v[3] ** 2 for v in it.values())
    # drag area: long body, feet and antennas from the older model with the ring part taken out, then ring, frame, fins, legs
    sz = D.SZ; keep = sz.FANS["EDF120"]; sz.FANS["EDF120"] = dict(keep, OD=1e-6, L=0.10, D=d); base = sz.drag_area_parasite(sz.Design("x", "EDF120", 0.95, D.BODY, D.SPAN, CR, TAPER, 0.1, 1.7), 20.0, RHO) * 1.15; sz.FANS["EDF120"] = keep
    cda = base + rcda + fcda + fin["cda"] + lg["cda"]
    pw = pr["v0"] * pr["i0"] * e.get("power", 1.0); T0 = pr["t0"] * (1 + gain) * e.get("thrust", 1.0); eta_s = 0.5 * T0 * math.sqrt(T0 / (1.225 * ae)) / pw
    ve = 0.5 * (25 + math.sqrt(625 + 4 * 8 / 0.9 / (RHO * ae))); eta_c = 0.5 * 8 / 0.9 * (ve + 25) / PCRUISE
    w = 14500 * 2 * math.pi / 60; ph = 0.5 * m * G * math.sqrt(m * G / (RHO * ae)) / 0.8
    ks_ = float(e.get("kskew", 0.0 if ring else 1.0))        # how much of the side wind reaches the vanes
    v = dict(m=m, ixx=ixx, iyy=iyy, izz=iyy + iw, xcg=xcg, S=S, AR=AR, mac=MAC, cr=CR, taper=TAPER, span=D.SPAN, xwac=xw, iw=math.radians(4), clmax=w_["clmax"], cd0w=w_["cd0"], dfus=D.BODY, lfus=0.85, xfus=0.425, munk=munk, cda=cda, clat=clat, xtail=xp,
             cyt=yaw / S, xct=xy, ae=ae, nfan=1.0, xin=LIP + 0.01 if ring else XDISC, ductproj=(d + 0.02) * CH if ring else 0.005, xvane=0.985, avane=avane, clv=0.85, rvane=(rin + rout) / 2, t0=T0, v0=pr["v0"], i0=pr["i0"] * e.get("power", 1.0), vexp=1.785, vzero=75.0, inst=0.90, eta_s=eta_s, eta_c=eta_c,
             tau_fan=0.10, tau_vane=0.08, rate_vane=20.0, hgyro=1.2e-4 * w, qres=(0.20 if ring else 0.30) * ph / w, cap=BAT["ah"] * e.get("batt", 1.0), r=BAT["r"] / e.get("batt", 1.0), ncell=8.0, aux=20.0, ail=0.45,
             # side wind: a ring turns all the air it swallows (1.0; closest tests 0.7 to 1.3); an open propeller 0.20 to 0.35 and a tilting moment (S4-004, 0.030 m arm gives about 0.07 N m at 8 m/s), and its slanted jet meets the vanes [E]
             kside=e.get("kside", 1.0 if ring else 0.25), hub=0.0 if ring else 0.030, skmax=3.0 if ks_ else 1.0, kskew=ks_, vloss=e.get("vloss", VLOSS), travel=2.0 if ks_ else 1.0, overlap=1.0, legside=lg.get("side", 0.0), xleg=1.02)
    for k, x in over.items():
        if k == "dcg": v["xcg"] += x
        elif k == "aero":
            for kk in ("cda", "clat", "cyt", "munk", "cd0w"): v[kk] *= x
        elif k == "inertia":
            for kk in ("ixx", "iyy", "izz"): v[kk] *= x
        else: v[k] *= x
    v.update(sets)
    return M.P(**{k: float(x) for k, x in v.items()}), dict(mass=m, xnp=xnp, xcg=xcg, margin=margin, fits=0.04 <= margin <= 0.16, wh=BAT["wh"] * e.get("batt", 1.0), items=it, leg=lg, vane_mm=(1e3 * (rout - rin), 1e6 * avane / (1e3 * (rout - rin))), packs=(f_, r_))

def opt(key, name, prop, ring, fins, legs, **k): return dict(key=key, name=name, by="options study", fan=prop, n=1, prop=prop, ring=ring, fins=fins, legs=legs, builder=build, **{"foot": RFOOT, "feet": FEET, **k})
def ref(k):
    e = next(x for x in D.EXTRA if x["key"] == k); f = e["vane"]; ae = math.pi / 4 * (0.12 ** 2 - 0.055 ** 2)
    add = {**MISSING, "fan adapter, lock nut": (0.0220, 0.893, 0.02, 0.005)}
    return dict(e, key=k + "r", add=add, mult=dict(clv=VSHARE * 2 * ae / (4 * f["avane"]) / 0.85, r=0.038 / 0.035), set=dict(vloss=VLOSS, overlap=1.0, kside=1.0), foot=0.24 if k == "C5" else 0.156, feet=1.056 if k == "C5" else 1.060)
L_ = [ref("C4"), ref("C5"), opt("A10", "Open 10-inch, fins, bent legs", "10", 0, "tail", "bent"), opt("A11", "Open 11-inch, fins, bent legs", "11", 0, "tail", "bent"), opt("A10n", "Open 10-inch, no fins", "10", 0, "none", "bent"), opt("A11n", "Open 11-inch, no fins", "11", 0, "none", "bent"),
      opt("B", "Large ring, no fins, bent legs", "10", 1, "none", "bent"), opt("C", "Large ring, small fins, bent legs", "10", 1, "small", "bent"),
      opt("Bs", "Short ring 85 mm, no fins", "10", 1, "none", "bent", ch=0.085, lip=0.885, kside=0.7)]      # side push of a short ring: 0.35 to 1.0 [E]
L_ += [dict(x, key=x["key"] + "t", legs="truss", name=x["name"].replace("bent", "truss")) for x in L_ if x["key"] in ("A10", "A11", "B", "C")]
# round 3: 1 straight tube and 2 cables per leg, feet 450 mm from the centre; Bkw is the short ring with half of the side wind reaching the vanes, and its controller knows it [E]
L_ += [dict(x, key=x["key"] + "w", foot=0.450, legs="cable", name=x["name"].replace(", bent legs", "") + ", straight legs, wide feet") for x in L_ if x["key"] in ("A11", "A11n", "Bs")]
L_ += [dict(x, key="Bkw", kskew=0.5, name="Short ring, wide feet, half the side wind reaches the vanes") for x in L_ if x["key"] == "Bsw"]
L_ += [dict(x, key=x["key"] + "a", legmat=1, gains=x["key"], name=x["name"] + ", aluminium") for x in L_ if x["key"] in ("A11w", "A11nw", "Bsw")]      # flown with the gains of the carbon version
for e in L_[2:]:                                  # one rule for all: move the wing back in 5 mm steps until the balance margin is 8%
    for s in range(0, 155, 5):
        e["wshift"] = s / 1000
        if build(e)[1]["margin"] >= 0.0799: break
OPT = {e["key"]: e for e in L_}; TR.BY.update(OPT)

def facts(k):
    e = OPT[k]; p, i, tab, vc, vs = TR.nominal(k); b, h = e["foot"] * math.cos(math.pi / 4), e["feet"] - p.xcg; t = 0
    while not Z.falls(p, b, h, t, 0.0, 0.0): t += 0.01
    q = 0.5 * RHO * vc ** 2; eps = 1e-3; f = lambda y, a: M.aero(p, np.array([vc, y * vc, a * vc]), np.zeros(3), 8.0)[1]
    V, I, T = M.full_power(p, 0.5 * p.cap); hov = M.elec(p, p.m * G, 0.0, 0.5 * p.cap)[0]; cd = p.cda + p.S * (p.cd0w + (p.m * G / q / p.S) ** 2 / (math.pi * 0.85 * p.AR)); cr = M.elec(p, q * cd, vc, 0.5 * p.cap)[0]
    def use(ws):                                                   # upright in side wind: vane use against stall angle and against end stop
        va = np.array([0., 0., -ws]); raw = -M.aero(p, va, np.zeros(3), p.m * G)[1][1] / (M.vane_cap(p, p.m * G, 0.0) * (p.xvane - p.xcg)); sk = M.skew(p, va, np.zeros(3), p.m * G)[1] if p.kskew > 0 else 0.0
        return max(abs(raw) / p.travel, abs(raw + sk))
    lim = 0.0
    while use(lim) < 1 and lim < 20: lim += 0.1
    o = dict(wing_shift_mm=1e3 * e.get('wshift', 0.0), mass_g=1e3 * p.m, balance=i["margin"], cg_mm=1e3 * p.xcg, thrust_ratio_half_battery=T / (p.m * G), hover_W=hov, cruise_speed=vc, cruise_drag_N=q * cd, cruise_W=cr, nose_up_down_Nm_per_deg=(f(0, eps)[1] - f(0, -eps)[1]) / 2 / math.degrees(eps), nose_left_right_Nm_per_deg=(f(eps, 0)[2] - f(-eps, 0)[2]) / 2 / math.degrees(eps),
             upright_wind_limit=lim, tip_angle_deg=math.degrees(math.atan2(b, h)), wind_that_tips_it=Z.wind_to_tip(p, b, h), slide_that_tips_it=t)
    if "leg" in i: o.update(leg_g=i["leg"]["each_g"], leg_stress=i["leg"]["stress_MPa"], leg_buckling=i["leg"].get("buckling_use", math.nan), leg_drag_cm2=1e4 * i["leg"]["cda"], leg_side_cm2=1e4 * i["leg"].get("side", 0.0), cable_use=i["leg"].get("cable_use", math.nan), cable_least_N=i["leg"].get("cable_least_N", math.nan), vane_span=i["vane_mm"][0], vane_chord=i["vane_mm"][1], front_pack=1e3 * i["packs"][0], rear_pack=1e3 * i["packs"][1])
    return {a: round(float(x), 3) for a, x in o.items()}
def gains(k):
    """Own tuned gains; truss-leg versions fly with the gains of the bent-leg version. No silent stand-in."""
    k = OPT[k].get("gains", k); f = HERE / f"gains/OPT_{k}.json"; f = f if f.exists() else HERE / f"gains/OPT_{k.rstrip('t')}.json"; return np.array(json.load(open(f))["gains"])
_sample = TR.sample
def job(a):
    """1 mission. ks multiplies the side push of the real aircraft; the controller still expects the nominal one."""
    k, s, g, ks = a[:4]; x = a[4] if len(a) > 4 else {}; g = np.array(g); e = OPT[k]; ch = {q: v for q, v in x.items() if q[0] in "=!"}; TR.EXT = {q: v for q, v in x.items() if q[0] not in "=!"}
    if s < 0: return TR.calm(k, g, over=dict(kside=ks, **ch))[0]
    def sample(seed): o = _sample(seed); o[0]["kside"] = ks; o[0].update(ch); return o
    TR.sample = sample
    try: m = TR.random_trial(k, s, g)
    finally: TR.sample = _sample; TR.EXT = {}
    p = e["builder"](e, **sample(s)[0])[0] if "builder" in e else D.build(e, **sample(s)[0])[0]
    m["fell"] = bool(m["completed"] and Z.falls(p, e["foot"] * math.cos(math.pi / 4), e["feet"] - p.xcg, m["touch_side_m_s"], math.radians(m["touch_tilt_deg"]), 0.75 * m["wind_m_s"])); m["fell_full_wind"] = bool(m["completed"] and Z.falls(p, e["foot"] * math.cos(math.pi / 4), e["feet"] - p.xcg, m["touch_side_m_s"], math.radians(m["touch_tilt_deg"]), m["wind_m_s"])); return m
KS = {0: (0.8, 1.0, 1.4), 1: (0.7, 1.0, 1.3)}      # open: 0.20, 0.25, 0.35 of the momentum value; ring: 0.7, 1.0, 1.3
def cost(a):
    import tune as U
    def sample(seed): o = _sample(seed); o[0]["kside"] = KS[OPT[a[0]].get("ring", 1)][seed % 3]; TR.EXT = {"sn": 1.0} if seed % 2 else {}; return o     # every second mission has sensor errors; nobody knows the side push well, so every design is tuned for all 3
    TR.sample = sample
    try: return U.total(a[0], np.array(a[1]), range(24))
    finally: TR.sample = _sample; TR.EXT = {}

if __name__ == "__main__":
    t0 = time.time(); what = sys.argv[1]
    if what == "facts":
        o = {k: facts(k) for k in (sys.argv[2:] or OPT)}; json.dump(o, open(HERE / "results/OPT_facts.json", "w"), indent=1); ks = list(o); names = list(dict.fromkeys(n for k in ks for n in o[k]))
        print(f"{'':28s}" + "".join(f"{k:>9s}" for k in ks))
        for n in names: print(f"{n:28s}" + "".join(f"{o[k].get(n, float('nan')):9.2f}" for k in ks))
    if what == "tune":          # same start (C5), same budget and same development missions (seeds 0 to 23) for every design
        with ProcessPoolExecutor(15) as ex:
            for k in sys.argv[2:]:
                rng = np.random.default_rng(31); g = np.array(json.load(open(HERE / "gains/C5.json"))["gains"]); g = np.append(g, 1.0); sig = 0.15; first = cost((k, g)); n = 0
                Q = [g]                                                 # the same grid of pull-up settings for every design, then a random search from the best
                for a in (0.9, 1.0, 1.1, 1.3):
                    for b in (0.4, 0.85):
                        for c_ in (0.7, 1.0, 1.3): q = g.copy(); q[22], q[20] = a, b; q[10] *= c_; Q.append(q)
                Cc = list(ex.map(cost, [(k, q) for q in Q])); n += len(Q); i = int(np.argmin(Cc)); best, g = Cc[i], Q[i]
                for it in range(20):
                    Q = []
                    for _ in range(15): q = g * np.exp(sig * rng.standard_normal(len(g)) * (rng.random(len(g)) < 0.3)); q[12] = min(q[12], 2.0); q[19] = min(q[19], 2.0); Q.append(q)
                    Cc = list(ex.map(cost, [(k, q) for q in Q])); n += 15; i = int(np.argmin(Cc))
                    if Cc[i] < best: best, g = Cc[i], Q[i]
                    else: sig = max(sig * 0.8, 0.04)
                    json.dump(dict(entry=k, evaluations=n, start_cost=first, cost=best, note="started from C5, missions 0 to 23, side push low, middle, high in turn", gains=[float(x) for x in g]), open(HERE / f"gains/OPT_{k}.json", "w"), indent=1)
                print(k, "cost", round(first, 2), "to", round(best, 2), round(time.time() - t0), "s", flush=True)
    if what == "fly":
        a, n = int(sys.argv[2]), int(sys.argv[3]); out = {}; seeds = {}
        with ProcessPoolExecutor(15) as ex:
            for kk in sys.argv[4:]:                                 # KEY or KEY@1.3 (side push 1.3 times what the controller expects), then +name=value: "+=twist=0.02" sets a value, "+!gain=0" a design assumption, "+fk=1" a fault
                q = kk.split("+"); k, ks = (q[0].split("@") + ["1"])[:2]; ks = float(ks); ext = {}
                for z in q[1:]: n_, v_ = z.rsplit("=", 1); ext[n_] = float(v_)
                g = gains(k)
                r = list(ex.map(job, [(k, s, g, ks, ext) for s in [-1, *range(a, a + n)]], chunksize=4)); m, r = r[0], r[1:]; dn = [x for x in r if x["completed"]]; seeds[kk] = r; med = lambda q: round(float(np.median([x[q] for x in dn])), 3) if dn else None
                out[kk] = dict(calm_done=m["completed"], calm_full=m["full"], calm_reserve=round(100 * float(m["reserve"]), 1), calm_min_tw=round(m["min_thrust_ratio"], 3), calm_vane_over_s=round(m["vane_over_limit_s"], 2), calm_height_dev=round(m["height_dev_m"], 1), max_A=round(m["max_current_A"], 1), of=n, down=len(dn), full=sum(x["full"] for x in r), fell_over=sum(x["fell"] for x in r), fell_full_wind=sum(x["fell_full_wind"] for x in r),
                              down_and_standing=sum(not x["fell"] for x in dn), full_and_standing=sum(x["full"] and not x["fell"] for x in r), med_reserve=med("reserve"), med_hover_radius=med("hover_radius_m"), med_height_dev=med("height_dev_m"),
                              fails=dict(energy=sum(x["reserve"] < 0.2 for x in dn), hover_radius=sum(not x["hover_radius_m"] <= 3 for x in dn), hover_height=sum(not x["hover_height_m"] <= 1 for x in dn), height=sum(not x["height_dev_m"] <= 30 for x in dn), touch_side=sum(x["touch_side_m_s"] > 1 for x in dn), touch_down=sum(x["touch_down_m_s"] > 1.5 for x in dn)))
                print(kk, json.dumps(out[kk], default=float), flush=True)
        tag = f"{a}_{time.strftime('%H%M%S')}"; json.dump(out, open(HERE / f"results/OPT_fly_{tag}.json", "w"), indent=1, default=float); json.dump(seeds, open(HERE / f"results/OPT_seeds_{tag}.json", "w"), default=float)
    print(round(time.time() - t0), "s")

