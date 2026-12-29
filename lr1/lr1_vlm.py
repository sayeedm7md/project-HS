"""LR1-A cruise stability: vortex-lattice check (AeroSandbox VLM, unpowered).

Status: SIMULATION (inviscid VLM, fan off, duct modelled as a 16-panel ring wing).
It is a verification-level estimate of the neutral point, not validation.
Run: python3 lr1/lr1_vlm.py  -> lr1/lr1_vlm_results.json
"""
import json, math
from pathlib import Path
import numpy as np
import aerosandbox as asb

L_TOTAL = 1.00         # nose to duct exit [A]
DUCT_C = 0.13          # duct chord: 80 mm fan unit + 50 mm vane/stator section [E]
DUCT_R = 0.064         # mean duct radius (120 mm ID / 136 mm OD) [S]/[E]
SPAN, C_ROOT, TAPER = 1.60, 0.230, 0.55
X_LE_ROOT = 0.50       # wing root leading edge from nose [A] chosen from the trim sweep
I_W = 4.0              # wing incidence to fuselage axis, deg [A] (decalage against the duct)

AIRFOIL = "mh45"        # [A] reflexed, NeuralFoil at Re 2.7e5, CL 0.55: CM -0.010, CD 0.0093, CLmax 1.22

FIN_SPAN, FIN_CR, FIN_CT = 0.09, 0.10, 0.07   # four X-fins on the duct that double as landing legs [A]

def airplane(x_le=X_LE_ROOT, duct=True, i_w=None, foil=None, fins=True):
    af = asb.Airfoil(foil or AIRFOIL); i_w = I_W if i_w is None else i_w
    c_tip = C_ROOT * TAPER
    sweep_le = (C_ROOT - c_tip) / 4  # straight quarter-chord line
    wing = asb.Wing(name="wing", symmetric=True, xsecs=[
        asb.WingXSec(xyz_le=[x_le, 0, 0], chord=C_ROOT, twist=i_w, airfoil=af),
        asb.WingXSec(xyz_le=[x_le + sweep_le, SPAN / 2, 0], chord=c_tip, twist=i_w - 1.0, airfoil=af),
    ])
    wings = [wing]
    if duct:
        n = 16
        xs = [asb.WingXSec(xyz_le=[L_TOTAL - DUCT_C, DUCT_R * math.cos(2 * math.pi * i / n),
                                   DUCT_R * math.sin(2 * math.pi * i / n)], chord=DUCT_C,
                           airfoil=asb.Airfoil("naca0012")) for i in range(n + 1)]
        wings.append(asb.Wing(name="duct_ring", symmetric=False, xsecs=xs))
    if duct and fins:
        r0 = DUCT_R + 0.008
        x0 = L_TOTAL - FIN_CR - 0.005
        for k in range(4):
            ph = math.radians(45 + 90 * k)
            cy, cz = math.cos(ph), math.sin(ph)
            wings.append(asb.Wing(name=f"fin{k}", symmetric=False, xsecs=[
                asb.WingXSec(xyz_le=[x0, r0 * cy, r0 * cz], chord=FIN_CR, airfoil=asb.Airfoil("naca0008")),
                asb.WingXSec(xyz_le=[x0 + (FIN_CR - FIN_CT), (r0 + FIN_SPAN) * cy, (r0 + FIN_SPAN) * cz],
                             chord=FIN_CT, airfoil=asb.Airfoil("naca0008"))]))
    fus = asb.Fuselage(name="fuselage", xsecs=[
        asb.FuselageXSec(xyz_c=[x, 0, 0], radius=r) for x, r in
        [(0, 0.0), (0.03, 0.022), (0.10, 0.034), (0.18, 0.0375), (0.70, 0.0375), (0.80, 0.031), (0.87, 0.0275)]])
    return asb.Airplane(name="LR1-A", wings=wings, fuselages=[fus], s_ref=wing.area(), c_ref=wing.mean_aerodynamic_chord(),
                        b_ref=wing.span(), xyz_ref=[0.55, 0, 0])

def run(x_le=X_LE_ROOT, duct=True, alpha=3.0, V=21.5):
    ap = airplane(x_le, duct)
    op = asb.OperatingPoint(velocity=V, alpha=alpha)
    vlm = asb.VortexLatticeMethod(airplane=ap, op_point=op, spanwise_resolution=10, chordwise_resolution=8)
    a = vlm.run_with_stability_derivatives(alpha=True, beta=True, p=False, q=False, r=False)
    return ap, a

if __name__ == "__main__":
    out = {}
    ap, a = run()
    w = ap.wings[0]
    mac = w.mean_aerodynamic_chord(); xac_w = w.aerodynamic_center()[0]
    out["wing"] = dict(S=round(w.area(), 4), mac=round(mac, 4), AR=round(w.aspect_ratio(), 2), x_ac=round(xac_w, 4))
    out["with_duct"] = {k: float(np.squeeze(a[k])) for k in ("CL", "CD", "Cm", "CLa", "Cma", "Cnb", "Clb", "x_np") if k in a}
    _, a0 = run(duct=False)
    out["wing_fuselage_only"] = {k: float(np.squeeze(a0[k])) for k in ("CL", "Cm", "CLa", "Cma", "Cnb", "x_np") if k in a0}
    xnp = out["with_duct"]["x_np"]
    out["duct_shift_of_np_m"] = round(xnp - out["wing_fuselage_only"]["x_np"], 4)
    for sm in (0.05, 0.08, 0.10, 0.15):
        out[f"x_cg_for_SM_{int(sm*100)}pct"] = round(xnp - sm * mac, 4)
    # trim alpha for cruise CL 0.57 about the 10% SM CG, fan thrust on axis (no thrust moment)
    xcg = xnp - 0.08 * mac
    out["x_cg_used"] = round(xcg, 4)
    rows = []
    for al in np.arange(-2, 9, 1.0):
        ap2 = airplane(); ap2.xyz_ref = [xcg, 0, 0]
        r = asb.VortexLatticeMethod(airplane=ap2, op_point=asb.OperatingPoint(velocity=21.5, alpha=float(al)),
                                    spanwise_resolution=10, chordwise_resolution=8).run()
        rows.append(dict(alpha=float(al), CL=round(float(r["CL"]), 3), Cm=round(float(r["Cm"]), 4)))
    out["alpha_sweep_about_cg_SM8"] = rows
    Path(__file__).with_name("lr1_vlm_results.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))
