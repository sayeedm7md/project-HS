"""LR1-B: same mission, fuselage limited to 500 mm (nose tip to duct exit), wing free.

Status: ESTIMATE (sizing, packing, transition) and SIMULATION (VLM, fan off).
Reuses lr1_sizing.py and lr1_transition.py models with LR1-B inputs.
Run: python3 lr1/lr1b_500.py -> lr1/lr1b_results.json, lr1/img/lr1b_layout.png
"""
import json, math, copy, sys
from pathlib import Path
import numpy as np
import aerosandbox as asb
sys.path.insert(0, str(Path(__file__).parent))
import lr1_sizing as SZ
import lr1_transition as TR

L = 0.500                    # nose tip to duct exit [user limit, provisional, endpoints as stated by user]
DUCT_C, DUCT_R = 0.13, 0.064
X_DUCT_LIP = L - DUCT_C       # 0.37: fuselage ahead of the duct is 370 mm long
D_FUS = 0.075
GAP = 0.010                   # wing root trailing edge must end 10 mm ahead of the duct lip [A]
FIN_SPAN, FIN_CR, FIN_CT = 0.09, 0.10, 0.07

# 12S2P 18650 high-drain pack: 24 cells, 8 per layer (7 around 1) fits a 61 mm circle, 3 layers x 65 mm = 195 mm [E]
BATT_L, BATT_M = 0.195, 1.20  # mass incl. nickel, BMS leads, wrap [E]; 24 x ~10 Wh = ~240 Wh nominal [A, cell datasheet to confirm]
PAY_L = 0.075                 # payload bay length, about 0.25 L inside a 68 mm bore [E]

def fuselage_xsecs():
    r = D_FUS / 2
    return [(0, 0.0), (0.03, 0.022), (0.08, 0.034), (0.11, r), (0.33, r), (0.36, 0.031), (X_DUCT_LIP, 0.0275)]

def layout(m_pay, payload_first):
    """Station plan (x of centres, m) for the 370 mm body. Nose holds ESC + FC + GNSS."""
    if payload_first:
        x_pay = 0.10 + PAY_L / 2; x_bat = 0.10 + PAY_L + BATT_L / 2
    else:
        x_bat = 0.10 + BATT_L / 2; x_pay = 0.10 + BATT_L + PAY_L / 2
    end = 0.10 + BATT_L + PAY_L
    return dict(x_bat=x_bat, x_pay=x_pay, packed_to=end)

def masses(span, c_root, taper, x_le, m_pay, payload_first):
    S = span * c_root * (1 + taper) / 2
    lay = layout(m_pay, payload_first)
    m_wing = S * (1.0 if span < 1.7 else 1.15) + 0.08
    items = {
        "fan_unit": (0.710, X_DUCT_LIP + 0.040),
        "duct_shroud_vanes_legs": (0.30, X_DUCT_LIP + 0.075),
        "servos_vanes": (0.12, L - 0.035),
        "esc_in_nose": (0.20, 0.060),
        "fc_gnss_rx_telemetry": (0.15, 0.050),
        "wiring_misc": (0.10, 0.25),
        "fuselage_shell": (2.2 * math.pi * D_FUS * X_DUCT_LIP, 0.19),
        "battery": (BATT_M, lay["x_bat"]),
        "payload_relay": (m_pay, lay["x_pay"]),
        "wing": (m_wing, x_le + 0.42 * c_root),
    }
    m = sum(v[0] for v in items.values()); x = sum(v[0] * v[1] for v in items.values()) / m
    return items, m, x, S, lay

Y_CUT = 0.10                  # root trailing-edge cut-out reaches 100 mm from the centreline [A]

def airplane(span, c_root, taper, x_le, i_w=4.0, foil="mh45", cutout=True):
    af = asb.Airfoil(foil); ct = c_root * taper; sw = (c_root - ct) / 4
    xs = []
    if cutout and x_le + c_root > X_DUCT_LIP - GAP:
        c_in = X_DUCT_LIP - GAP - x_le                      # root chord clipped to clear the duct lip
        f = Y_CUT / (span / 2)
        xs.append(asb.WingXSec(xyz_le=[x_le, 0, 0], chord=c_in, twist=i_w, airfoil=af))
        xs.append(asb.WingXSec(xyz_le=[x_le + sw * f, Y_CUT, 0], chord=c_root + (ct - c_root) * f,
                               twist=i_w - f, airfoil=af))
    else:
        xs.append(asb.WingXSec(xyz_le=[x_le, 0, 0], chord=c_root, twist=i_w, airfoil=af))
    xs.append(asb.WingXSec(xyz_le=[x_le + sw, span / 2, 0], chord=ct, twist=i_w - 1.0, airfoil=af))
    wing = asb.Wing(name="wing", symmetric=True, xsecs=xs)
    n = 16
    ring = asb.Wing(name="duct", symmetric=False, xsecs=[asb.WingXSec(
        xyz_le=[X_DUCT_LIP, DUCT_R * math.cos(2 * math.pi * i / n), DUCT_R * math.sin(2 * math.pi * i / n)],
        chord=DUCT_C, airfoil=asb.Airfoil("naca0012")) for i in range(n + 1)])
    wings = [wing, ring]
    r0 = DUCT_R + 0.008; x0 = L - FIN_CR - 0.005
    for k in range(4):
        ph = math.radians(45 + 90 * k); cy, cz = math.cos(ph), math.sin(ph)
        wings.append(asb.Wing(name=f"fin{k}", symmetric=False, xsecs=[
            asb.WingXSec(xyz_le=[x0, r0 * cy, r0 * cz], chord=FIN_CR, airfoil=asb.Airfoil("naca0008")),
            asb.WingXSec(xyz_le=[x0 + FIN_CR - FIN_CT, (r0 + FIN_SPAN) * cy, (r0 + FIN_SPAN) * cz],
                         chord=FIN_CT, airfoil=asb.Airfoil("naca0008"))]))
    fus = asb.Fuselage(xsecs=[asb.FuselageXSec(xyz_c=[x, 0, 0], radius=r) for x, r in fuselage_xsecs()])
    return asb.Airplane(wings=wings, fuselages=[fus], s_ref=wing.area(), c_ref=wing.mean_aerodynamic_chord(),
                        b_ref=span, xyz_ref=[0.25, 0, 0])

def vlm_np(span, c_root, taper, x_le, i_w=4.0):
    ap = airplane(span, c_root, taper, x_le, i_w)
    global LAST_S; LAST_S = ap.wings[0].area()
    a = asb.VortexLatticeMethod(airplane=ap, op_point=asb.OperatingPoint(velocity=21.0, alpha=2.0),
                                spanwise_resolution=8, chordwise_resolution=6).run_with_stability_derivatives(
                                    alpha=True, beta=True, p=False, q=False, r=False)
    return float(a["x_np"]), float(a["Cnb"]), float(a["Clb"]), ap.wings[0].mean_aerodynamic_chord()

def trim(span, c_root, taper, x_le, x_cg, i_w):
    res = []
    for al in (0.0, 3.0):
        ap = airplane(span, c_root, taper, x_le, i_w); ap.xyz_ref = [x_cg, 0, 0]
        r = asb.VortexLatticeMethod(airplane=ap, op_point=asb.OperatingPoint(velocity=21.0, alpha=al),
                                    spanwise_resolution=8, chordwise_resolution=6).run()
        res.append((al, float(r["CL"]), float(r["Cm"])))
    (a0, c0, m0), (a1, c1, m1) = res
    at = a0 - m0 * (a1 - a0) / (m1 - m0)
    return at, c0 + (c1 - c0) * (at - a0) / (a1 - a0), (m1 - m0) / math.radians(a1 - a0)

def place_wing(span, c_root, taper, m_pay, payload_first, sm=0.08):
    """Find x_le so that CG(x_le) = NP(x_le) - sm*MAC (VLM NP is near-linear in x_le)."""
    pts = []
    for x_le in (0.12, 0.20):
        xnp, cnb, clb, mac = vlm_np(span, c_root, taper, x_le)
        _, m, xcg, S, lay = masses(span, c_root, taper, x_le, m_pay, payload_first)
        pts.append((x_le, xnp - sm * mac - xcg))
    (xa, fa), (xb, fb) = pts
    x_le = xa - fa * (xb - xa) / (fb - fa)
    xnp, cnb, clb, mac = vlm_np(span, c_root, taper, x_le)
    items, m, xcg, S, lay = masses(span, c_root, taper, x_le, m_pay, payload_first)
    return dict(x_le=x_le, x_np=xnp, x_cg=xcg, SM=(xnp - xcg) / mac, mac=mac, mass=m, S=S, Cnb=cnb, Clb=clb,
                te_root=x_le + c_root, te_ok=x_le + c_root <= X_DUCT_LIP - GAP, items=items, lay=lay)

SPAN, C_ROOT, TAPER = 1.80, 0.17, 0.65      # chosen from the span sweep in the design note
SM_TARGET = 0.06                            # 6% MAC: with 8% the trim CL at 6 deg incidence is only 0.46 [VLM]
I_W = 7.0                                   # wing incidence, deg: trims at the best-range CL 0.70 [VLM]

def to_py(o):
    if isinstance(o, dict): return {k: to_py(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [to_py(v) for v in o]
    if isinstance(o, (np.floating, np.integer)): return float(o)
    if isinstance(o, np.bool_): return bool(o)
    return o

if __name__ == "__main__":
    out = {}
    # 1) span sweep for range (wing position fixed near its final place for the mass estimate)
    sweep = []
    for span, cr, tp in ((1.6, 0.19, 0.6), (1.8, 0.17, 0.65), (2.0, 0.16, 0.65)):
        items, m, xcg, S, lay = masses(span, cr, tp, 0.24, 0.10, False)
        d = SZ.Design("LR1-B", "EDF120", L_total=L, d_fus=D_FUS, span=span, c_root=cr, taper=tp, m_payload=0.10, m_batt=BATT_M)
        SZ.mass_breakdown = lambda dd, items=items: {k: v[0] for k, v in items.items()}
        sweep.append(dict(span=span, c_root=cr, taper=tp, eval=SZ.evaluate(d), sensitivity=SZ.sensitivity(d)))
    out["span_sweep"] = sweep
    # 2) chosen wing: place it for 8% static margin, check the duct-lip clearance
    best = None
    for pf in (False, True):
        r = place_wing(SPAN, C_ROOT, TAPER, 0.10, pf, sm=SM_TARGET)
        if best is None or r["x_cg"] < best["x_cg"]: best = r; best["payload_first"] = pf
    r = best
    out["placement"] = {k: v for k, v in r.items() if k != "items"}
    out["placement"]["S_with_cutout"] = LAST_S
    out["mass_items"] = {k: dict(kg=round(v[0], 3), x=round(v[1], 3)) for k, v in r["items"].items()}
    # payload swing 100 -> 300 g
    _, m3, xcg3, _, _ = masses(SPAN, C_ROOT, TAPER, r["x_le"], 0.30, r["payload_first"])
    out["cg_shift_100_to_300g_mm"] = (xcg3 - r["x_cg"]) * 1000
    # 3) trim: pick wing incidence so trim CL matches the best-range CL
    ev = next(s_ for s_ in sweep if s_["span"] == SPAN)["eval"]
    cl_target = ev["cruise"]["CL"]
    trims = []
    for iw in (5.0, 6.0, 7.0):
        at, clt, cma = trim(SPAN, C_ROOT, TAPER, r["x_le"], r["x_cg"], iw)
        trims.append(dict(i_w=iw, trim_alpha=at, CL_trim=clt, Cm_alpha_per_rad=cma))
    out["trim"] = trims; out["cl_target_best_range"] = cl_target
    # 4) transition with LR1-B inputs
    TR.I_W = math.radians(I_W); TR.M = r["mass"]; TR.W = TR.M * TR.G; TR.S = LAST_S; TR.AR = SPAN ** 2 / LAST_S; TR.MAC = r["mac"]
    TR.CLA = 2 * math.pi * TR.AR / (2 + math.sqrt(TR.AR ** 2 + 4))
    TR.X_CG = r["x_cg"]; TR.X_WING_AC = r["x_np"] - 0.012; TR.X_FUS_C = 0.19
    TR.X_DUCT_IN = X_DUCT_LIP + 0.01; TR.X_VANE = L - 0.035; TR.L_FUS = X_DUCT_LIP
    corr = []
    for V in [0.0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20]:
        if V == 0:
            Ve = math.sqrt(TR.W / (TR.RHO * TR.AE))
            corr.append(dict(V=0, theta_deg=90.0, T_over_Tmax=TR.W / TR.T_MAX, vane_use=0.0, vane_cap_Nm=TR.vane_moment_cap(Ve))); continue
        for th, T, Mz, Ve in TR.solve(V):
            cap = TR.vane_moment_cap(Ve)
            corr.append(dict(V=V, theta_deg=th, T_over_Tmax=T / TR.T_MAX, M_aero_Nm=Mz, vane_cap_Nm=cap, vane_use=abs(Mz) / cap))
    out["transition"] = corr
    h_cg = L - r["x_cg"]; r_feet = DUCT_R + 0.008 + FIN_SPAN
    out["ground_tipover_wind_ms_face_on"] = math.sqrt(TR.W * r_feet * math.cos(math.radians(45)) / (0.5 * 1.2 * LAST_S * 1.2 * h_cg))
    out["cg_height_above_feet_m"] = h_cg
    Path(__file__).with_name("lr1b_results.json").write_text(json.dumps(to_py(out), indent=1))
    print(json.dumps(to_py({k: v for k, v in out.items() if k not in ("span_sweep", "transition")}), indent=1))
    for c in corr: print({k: round(v, 2) for k, v in c.items()})
