"""Contest entries. Every number carries its origin in SHEET (used to build the model sheet)."""
import math, sys
from pathlib import Path
import numpy as np
from model import P, RHO, G
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "lr1"))
import lr1_sizing as SZ  # noqa: E402

KG = 9.80665
# rv: middle of the vane. A 48 mm vane in a 60 mm radius duct spans 12 to 60 mm, so the motor needs a tail cone that narrows to 24 mm.
FAN = {
    "EDF120": dict(D=0.120, hub=0.055, OD=0.136, L=0.080, mass=0.710, t0=7.5 * KG, v0=44.4, i0=112.0, pw=4972.0, vexp=1.785,
                   vzero=90.0, tau=0.10, J=2.2e-4, rpm_hover=25500, qres_frac=0.15, esc=0.310, xfan=0.93, xin=0.870,
                   avane=0.032 * 0.048, rv=0.036, duct=0.300, src="turbines-rc.com JP Hobby 120 mm 12S 760 Kv; JP-150A controller 310 g"),
    # open-propeller bench data; no credit is taken for the duct
    "PROP16": dict(D=0.412, hub=0.060, OD=0.436, L=0.070, mass=0.408 + 0.060, t0=6.395 * KG, v0=43.78, i0=38.25, pw=1674.45, vexp=1.785,
                   vzero=33.0, tau=0.10, J=6.0e-4, rpm_hover=7300, qres_frac=0.30, esc=0.120, xesc=0.845, xfan=0.93, xin=0.880,
                   avane=0.070 * 0.160, rv=0.115, duct=0.480, src="T-Motor AT4130 KV230 with APC 16x8 bench table"),
}
BATT = {
    "5.0Ah": dict(ah=5.0, wh=222.0, m=1.542, r=0.035, L=0.33, sec=(0.052, 0.047), status="seller mass and capacity; size from a similar listed pack, 324 x 52 x 47 mm; resistance assumed"),
    "6.0Ah": dict(ah=6.0, wh=266.4, m=1.723, r=0.035 * 5 / 6, L=0.330, sec=(0.053, 0.051), status="Gens ace GEA6012S80SX9GT, maker lists 330 x 53 x 51 mm; resistance assumed, scaled by capacity"),
    "306Wh": dict(ah=306 / 44.4, wh=306.0, m=1.700, r=0.035, L=0.42, sec=(0.050, 0.050), status="assumed pack, no product"),
    "300Wh": dict(ah=300 / 44.4, wh=300.0, m=2.080, r=0.035, L=0.42, sec=(0.050, 0.050), status="assumed pack, no product"),
}
SPAN, CR, TAPER = 1.60, 0.230, 0.55
S = SPAN * CR * (1 + TAPER) / 2; AR = SPAN ** 2 / S; MAC = 2 / 3 * CR * (1 + TAPER + TAPER ** 2) / (1 + TAPER)
CLA = 2 * math.pi * AR / (2 + math.sqrt(AR ** 2 + 4))

# Body: a listed 6.0 Ah pack measures 330 x 53 x 51 mm (gensace.de), 73.6 mm corner to corner, and does not fit the older 75 mm body.
# 82 mm outside with a 2 mm wall leaves 78 mm inside: about 2 mm each side at the pack corners.
BODY = 0.082
MUNK = 0.0038 * (BODY / 0.075) ** 2        # neutral-point shift from the body, scaled with its section area from the 75 mm value

def entry(key, name, by, fan="EDF120", n=1, batt="5.0Ah", payload=0.100, companion=0.070, scale=1.0, wshift=0.0, xpay=0.635, note=""):
    return dict(key=key, name=name, by=by, fan=fan, n=n, batt=batt, payload=payload, companion=companion, scale=scale, wshift=wshift, xpay=xpay, note=note)

ENTRIES = [
    entry("A", "Baseline, 222 Wh pack", "Claude and ChatGPT", note="current LR1-A with the listed 5.0 Ah pack"),
    entry("B", "Baseline, 266 Wh pack", "Claude", batt="6.0Ah", note="same aircraft with a listed 6.0 Ah pack"),
    entry("C", "Light build, 222 Wh pack", "Claude", companion=0.0, scale=0.88, note="no companion computer; wing, shell and duct masses 12% lower (assumed)"),
    entry("D", "Twin fans side by side, 266 Wh pack", "Claude", n=2, batt="6.0Ah", wshift=0.065, xpay=0.545, note="user's side-by-side option; second fan, controller and duct added; wing 65 mm further aft, relay bay ahead of the spar"),
    entry("E", "Large ducted propeller, 222 Wh pack", "Claude", fan="PROP16", wshift=-0.012, note="412 mm duct, T-Motor AT4130 and 16x8 propeller, 70 x 160 mm vanes"),
    entry("G1", "Baseline, assumed 306 Wh pack", "ChatGPT", batt="306Wh", note="ChatGPT entry B: battery is not a product"),
    entry("G2", "Baseline, assumed 300 Wh pack", "ChatGPT", batt="300Wh", note="ChatGPT entry C: battery is not a product"),
]

# Follow-up after the contest, not a contest entry: C with vanes that clear each other at full travel (vane_clearance.py). C2: 36 mm chord, 22 to 58.1 mm from the duct centre line
EXTRA = [dict(entry("C2", "Light build with vanes that fit", "Claude", companion=0.0, scale=0.88, note="C with 36 x 36 mm vanes from 22 to 58 mm; tuned again"), vane=dict(avane=0.036 * 0.0361, rv=0.04005)),
    # tapered: 15 mm chord at 13 mm radius, 36 mm from 22 mm radius to the tip at 58.1 mm. Same area and arm as the contest vane within 2%
    dict(entry("C3", "Light build with tapered vanes", "Claude", companion=0.0, scale=0.88, note="C with vanes that taper toward the root; controller of C, not tuned again"), vane=dict(avane=0.001529, rv=0.0367))]
# C4: C3 with a 150 mm wing and the closed rear shell replaced by 8 carbon tubes. Chosen and sized in c4_study.py, which explains every number here
EXTRA.append(dict(EXTRA[1], key="C4", name="Narrow wing, open tube truss", by="user's idea, sized by Claude, checked by ChatGPT", note="tuned in c4_study.py",
    wing=dict(cr=0.15, taper=0.48, mass=0.2303, cd0=0.01282, clmax=1.0004), open_tail=dict(end=0.765, lside=0.8, mass=0.0555, station=0.82, old_struts=0.0, cda=0.00166)))
# C5: C4 with 4 flat bent arms in place of the tubes, no tail fins, and 4 legs on the duct that spread to a 480 mm circle. Electronics and battery limit 15 mm further forward for balance. Sized and compared in c5_study.py
C4_ = next(x for x in EXTRA if x["key"] == "C4")
EXTRA.append(dict(C4_, key="C5", name="Bent arms, wide legs, no fins", by="user's idea from a reference photo, sized by Claude", note="tuned in c5_tune.py",
    open_tail={'end': 0.765, 'lside': 0.8, 'mass': 0.071375, 'station': 0.8, 'old_struts': 0.0, 'cda': 0.001556},
    legs={'mass': 0.093335, 'station': 0.99, 'radius': 0.15, 'cda': 0.000608, 'foot': 0.24}, no_fins=True, nose_fwd=0.015))

def planform(e):
    """Wing sizes of an entry: root chord, taper, area, aspect ratio, mean chord, lift slope. Entries without their own wing use the shared one."""
    w = e.get("wing", {}); cr, tp = w.get("cr", CR), w.get("taper", TAPER)
    if (cr, tp) == (CR, TAPER): return CR, TAPER, S, AR, MAC, CLA
    s = SPAN * cr * (1 + tp) / 2; ar = SPAN ** 2 / s
    return cr, tp, s, ar, 2 / 3 * cr * (1 + tp + tp ** 2) / (1 + tp), 2 * math.pi * ar / (2 + math.sqrt(ar ** 2 + 4))

def items(e):
    f, b, k, n = FAN[e["fan"]], BATT[e["batt"]], e["scale"], e["n"]
    lf = 1.0 - f["L"] - 0.05; tail = e.get("open_tail"); w = e.get("wing", {})
    if tail: lf = tail["end"]                     # the shell stops here and tubes carry the duct
    shell = 2.2 * math.pi * BODY * lf
    out = {  # name: kg, station m, own length m, radius m
        "fan and motor": (n * f["mass"], f["xfan"], f["L"], f["D"] / 2 * 0.5),
        "duct, vanes, legs": ((n if n > 1 else 1) * f["duct"] * k * (0.9 if n > 1 else 1), 0.94, 0.13, f["OD"] / 2),
        "vane servos": (0.120, 0.92, 0.03, 0.05),
        "speed controller": (n * f["esc"], f.get("xesc", 0.80), 0.08, 0.02),
        "aileron servos and linkages": (0.040, 0.63 + e["wshift"], 0.02, 0.45),
        "wiring": (0.120, 0.60, 0.50, 0.02),
        "wing": (w.get("mass", 0.365 * k), 0.60 + e["wshift"], 0.15, 0.0),
        "body shell": (shell * k, lf / 2 if tail else 0.43, lf, BODY / 2),
        "flight controller, GNSS, radio": (0.150, 0.08 - e.get("nose_fwd", 0.0), 0.06, 0.02),
        "companion computer": (e["companion"], 0.12, 0.05, 0.02),
        "relay payload": (e["payload"], e["xpay"], 0.08, 0.02),
        "battery": (b["m"], None, b["L"], 0.02),
        **e.get("add", {}),
    }
    if tail:
        d = out["duct, vanes, legs"]; out["duct, vanes, legs"] = (d[0] - tail["old_struts"], *d[1:])
        out["tail truss"] = (tail["mass"], tail["station"], 0.11, 0.05)
    if "legs" in e: out["wide legs, extra"] = (e["legs"]["mass"], e["legs"]["station"], 0.11, e["legs"]["radius"])
    return out

def build(e, **over):
    """Return (P, info). over: multipliers or shifts used by the stress tests."""
    if "builder" in e: return e["builder"](e, **over)      # options_study.py brings its own
    f, b, n = dict(FAN[e["fan"]], **e.get("vane", {})), BATT[e["batt"]], e["n"]
    it = items(e); CR, TAPER, S, AR, MAC, CLA = planform(e); w_, tail = e.get("wing", {}), e.get("open_tail")
    ae = n * math.pi / 4 * (f["D"] ** 2 - f["hub"] ** 2)
    # tail lift: ring part scaled with annular-wing theory from the project's VLM value (0.108 for one 120 mm duct), fins 0.099
    def ring(D, c): a = D / c; return 2 * 2 * math.pi * a / (2 + math.sqrt(a * a + 4)) * D * c
    c = f["L"] + 0.05
    clr = 0.108 * n * ring(f["OD"], c) / ring(0.136, 0.13); clf = 0.0 if e.get("no_fins") else 0.099
    # tail and body coefficients are written per wing area, but the tail and body do not change with the wing: rs keeps their real forces the same
    S0, CLA0 = globals()["S"], globals()["CLA"]; rs = S0 / S
    clat = (clr + clf) * rs; xt = 0.848
    munk = CLA0 * MUNK * S0
    xnp = ((0.5565 + e["wshift"]) * CLA + clat * xt) / (CLA + clat) - MUNK * CLA0 * rs / (CLA + clat)
    xcg_t = xnp - 0.08 * MAC
    m = sum(v[0] for v in it.values()); mom = sum(v[0] * v[1] for v in it.values() if v[1] is not None)
    xb = (xcg_t * m - mom) / b["m"]
    end = 0.555 + e["wshift"] if e["wshift"] <= 0 else e["xpay"] - 0.055
    lo, hi = 0.115 - e.get("nose_fwd", 0.0) + b["L"] / 2, end - b["L"] / 2         # clear of avionics, spar and relay bay
    # the pack must also clear the spar: if the ideal place is not available, use the nearest one and report the balance
    xbu = min(max(xb, lo), hi)
    it["battery"] = (b["m"], xbu, b["L"], 0.02)
    xcg = sum(v[0] * v[1] for v in it.values()) / m
    margin = (xnp - xcg) / MAC; fits = 0.04 <= margin <= 0.16
    iyy = sum(v[0] * ((v[1] - xcg) ** 2 + v[2] ** 2 / 12 + v[3] ** 2 / 2) for v in it.values())
    mw = it["wing"][0]; iw = mw * SPAN ** 2 / 12 * 0.8       # tapered wing, mass nearer the root
    ixx = iw + sum(v[0] * v[3] ** 2 for v in it.values())
    if n > 1: ixx += (it["fan and motor"][0] + it["duct, vanes, legs"][0] + it["speed controller"][0]) * 0.075 ** 2
    D = SZ.Design("x", "EDF120", 1.0, BODY, SPAN, CR, TAPER, 0.1, 1.7)
    keep = SZ.FANS["EDF120"]
    SZ.FANS["EDF120"] = dict(keep, OD=f["OD"] * n, L=f["L"], D=f["D"])
    cda = SZ.drag_area_parasite(D, 20.0, RHO) * 1.15 + (tail["cda"] if tail else 0.0) + e.get("legs", {}).get("cda", 0.0); SZ.FANS["EDF120"] = keep
    T0r = f["t0"]; ae1 = ae / n
    eta_s = 0.5 * T0r * math.sqrt(T0r / (1.225 * ae1)) / f["pw"]
    if e["fan"] == "PROP16": eta_s = 0.5 * 43.22 * math.sqrt(43.22 / (1.225 * ae1)) / 865.5   # 80% row, near hover thrust
    w = f["rpm_hover"] * 2 * math.pi / 60
    ph = 0.5 * m * G / n * math.sqrt(m * G / n / (RHO * ae1)) / 0.8
    single = 1.0 if n == 1 else 0.0                          # twin fans counter-rotate
    v = dict(m=m, ixx=ixx, iyy=iyy, izz=iyy + iw, xcg=xcg, S=S, AR=AR, mac=MAC, cr=CR, taper=TAPER, span=SPAN, xwac=0.5565 + e["wshift"],
             iw=math.radians(4), clmax=w_.get("clmax", 1.05), cd0w=w_.get("cd0", 0.012), dfus=BODY, lfus=tail["lside"] if tail else 0.87, xfus=tail["lside"] / 2 if tail else 0.43, munk=munk, cda=cda, clat=clat, xtail=xt,
             cyt=0.36 * (1 + (clr / 0.108 - 1) * 0.52 - (0.48 if e.get("no_fins") else 0.0)) * rs, xct=0.848, ae=ae, nfan=float(n), xin=f["xin"], ductproj=n * f["OD"] * c,
             xvane=0.965, avane=n * f["avane"], clv=0.85, rvane=f["rv"], t0=f["t0"], v0=f["v0"], i0=f["i0"], vexp=f["vexp"],
             vzero=f["vzero"], inst=0.90, eta_s=eta_s, eta_c=0.52, tau_fan=f["tau"], tau_vane=0.08, rate_vane=20.0,
             hgyro=single * f["J"] * w, qres=single * f["qres_frac"] * ph / w, cap=b["ah"], r=b["r"], ncell=12.0, aux=20.0, ail=0.45)
    for k, x in e.get("mult", {}).items(): v[k] *= x
    v.update(e.get("set", {}))
    for k, x in over.items():
        if k == "dcg": v["xcg"] += x
        elif k == "aero":
            for kk in ("cda", "clat", "cyt", "munk", "cd0w"): v[kk] *= x
        elif k == "inertia":
            for kk in ("ixx", "iyy", "izz"): v[kk] *= x
        else: v[k] *= x
    p = P(**{k: float(x) for k, x in v.items()})
    return p, dict(mass=m, xnp=xnp, xcg=xcg, xb=xbu, xb_ideal=xb, fits=fits, margin=margin, wh=b["wh"], items=it, batt=b, fan=f, eta_s=eta_s)
