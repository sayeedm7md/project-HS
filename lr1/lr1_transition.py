"""LR1-A first transition and hover-in-wind estimate (quasi-static, 2-D pitch plane).

Status: ESTIMATE. Steady level flight at each airspeed V, body angle theta above the
horizon (90 deg = hover). Forces: thrust on the body axis, wing (linear lift to stall,
flat-plate normal force after), fuselage and duct cross-flow drag, and duct momentum
drag m_dot * V_normal (Graf 2005 measured momentum drag as the main duct drag term).
No lip-separation moment, no slipstream on the wing (wing sits ahead of the duct),
no dynamics, no gusts. Holding position in a steady wind w with the belly turned into
the wind is the same balance as flying at airspeed w, so the corridor also answers
"how much steady wind can it hover in" for that heading.
Run: python3 lr1/lr1_transition.py -> lr1/lr1_transition.json, lr1/img/lr1_corridor.png
"""
import json, math
from pathlib import Path
import numpy as np

RHO = 1.11; G = 9.80665
M = 4.29; W = M * G                              # LR1-A, 100 g relay (lr1_sizing.py)
S, AR, MAC = 0.2852, 8.98, 0.183
I_W = math.radians(4.0)                          # wing incidence (lr1_vlm.py trim)
CLA = 2 * math.pi * AR / (2 + math.sqrt(AR ** 2 + 4))
CLMAX = 1.05                                     # 3-D, MH 45 (2-D 1.22 NeuralFoil) [E]
CD0W = 0.012
AE = math.pi / 4 * (0.120 ** 2 - 0.055 ** 2)      # fan exit annulus
T_MAX = 7.5 * G * (RHO / 1.225) * 0.90           # hot day, installed [E]
X_CG, X_WING_AC, X_FUS_C, X_DUCT_IN, X_VANE = 0.554, 0.557, 0.43, 0.88, 0.965   # lr1_vlm.py
D_FUS, L_FUS = 0.075, 0.87
DUCT_PROJ = 0.136 * 0.13
N_VANE_EFF, A_VANE, CL_VANE_MAX = 4.0, 0.032 * 0.048, 0.85   # 8 radial vanes 32 x 48 mm, 4 effective per axis [E]; Hogge 2008 area fraction f = 0.92 (target >= 0.83)

def wing(alpha):
    """Return CL, CD, x of centre of pressure along the body (m)."""
    a_stall = CLMAX / CLA
    cl_lin = CLA * alpha
    cn_fp = 1.15 * math.sin(alpha)
    if abs(alpha) <= a_stall:
        cl, cd = cl_lin, CD0W + cl_lin ** 2 / (math.pi * 0.85 * AR); xcp = X_WING_AC
    else:
        k = min((abs(alpha) - a_stall) / math.radians(10), 1.0)
        cl_fp = cn_fp * math.cos(alpha)
        cl = (1 - k) * math.copysign(CLMAX, alpha) + k * cl_fp
        cd = CD0W + (1 - k) * CLMAX ** 2 / (math.pi * 0.85 * AR) + k * cn_fp * math.sin(alpha)
        xcp = X_WING_AC + k * 0.20 * MAC           # CP moves toward ~45% chord post-stall [E]
    return cl, cd, xcp

def balance(V, th, T):
    """Net force (x horizontal forward, y up) and pitch moment about CG (+ nose up)."""
    b = np.array([math.cos(th), math.sin(th)]); nrm = np.array([-math.sin(th), math.cos(th)])
    F = T * b + np.array([0.0, -W]); Mz = 0.0
    q = 0.5 * RHO * V * V
    a_w = th + I_W
    cl, cd, xcp = wing(a_w)
    Lw = np.array([0.0, q * S * cl]); Dw = np.array([-q * S * cd, 0.0])
    F = F + Lw + Dw
    fw = Lw + Dw
    Mz += -(xcp - X_CG) * np.dot(fw, nrm)          # force behind CG with + normal -> nose down
    # fuselage cross-flow (cylinder Cd 1.0) at its centroid
    vn = V * math.sin(th)
    Ff = 0.5 * RHO * vn * vn * D_FUS * L_FUS * 1.0
    # relative wind (-V,0) has a normal component +V sin(th) along nrm, so cross-flow drag acts along +nrm
    F = F + Ff * nrm
    Mz += -(X_FUS_C - X_CG) * Ff
    # duct: momentum drag + external cross-flow
    Vax = V * math.cos(th)
    Ve = (Vax + math.sqrt(Vax ** 2 + 4 * T / (RHO * AE))) / 2
    mdot = RHO * AE * Ve
    Fd = mdot * vn + 0.5 * RHO * vn * vn * DUCT_PROJ * 1.2
    F = F + Fd * nrm                                  # momentum drag acts along the inflow normal velocity
    Mz += -(X_DUCT_IN - X_CG) * Fd
    return F, Mz, Ve

def solve(V):
    """Find body angle and thrust for steady level flight at V (scan + bisection)."""
    sols = []
    ths = np.radians(np.concatenate([np.linspace(0.5, 89, 360), np.linspace(89.02, 89.999, 60)]))
    def resid(th):
        # thrust from the along-velocity balance by 1-D search
        lo, hi = 0.0, 2.5 * W
        for _ in range(60):
            T = 0.5 * (lo + hi)
            F, _, _ = balance(V, th, T)
            if F[0] > 0: hi = T
            else: lo = T
        F, Mz, Ve = balance(V, th, T)
        return F[1], T, Mz, Ve
    prev = None
    for th in ths:
        r = resid(th)
        if prev is not None and np.sign(r[0]) != np.sign(prev[1][0]):
            a, b2 = prev[0], th
            for _ in range(40):
                mid = 0.5 * (a + b2); rm = resid(mid)
                if np.sign(rm[0]) == np.sign(resid(a)[0]): a = mid
                else: b2 = mid
            rm = resid(mid)
            sols.append((math.degrees(mid), rm[1], rm[2], rm[3]))
        prev = (th, r)
    return sols

def vane_moment_cap(Ve):
    qj = 0.5 * RHO * Ve * Ve
    return N_VANE_EFF * qj * A_VANE * CL_VANE_MAX * (X_VANE - X_CG)

if __name__ == "__main__":
    rows = []
    for V in [0.0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22]:
        if V == 0:
            T = W; Ve = math.sqrt(T / (RHO * AE))
            rows.append(dict(V=0, theta_deg=90.0, T_N=round(T, 1), T_over_Tmax=round(T / T_MAX, 2),
                             M_aero_Nm=0.0, vane_cap_Nm=round(vane_moment_cap(Ve), 2), vane_use=0.0))
            continue
        for th, T, Mz, Ve in solve(V):
            cap = vane_moment_cap(Ve)
            rows.append(dict(V=V, theta_deg=round(th, 1), T_N=round(T, 1), T_over_Tmax=round(T / T_MAX, 2),
                             M_aero_Nm=round(Mz, 2), vane_cap_Nm=round(cap, 2), vane_use=round(abs(Mz) / cap, 2)))
    for r in rows: print(r)
    # hover: rotate about the body axis to turn the belly into the wind
    m_wing = 0.365; span = 1.60
    Ixx = m_wing * span ** 2 / 12 + 0.6 * M * (0.03 ** 2)      # wing + slender body [E]
    Ve_h = math.sqrt(W / (RHO * AE)); qj = 0.5 * RHO * Ve_h ** 2
    r_v = (0.055 / 2 + 0.060) / 2
    Q_roll = 8 * qj * A_VANE * CL_VANE_MAX * r_v              # all 8 vanes deflected together
    acc = 0.5 * Q_roll / Ixx                                  # half the authority kept for swirl trim [E]
    t90 = 2 * math.sqrt((math.pi / 2) / acc)
    hover = dict(Ixx=round(Ixx, 4), vane_roll_torque_Nm=round(Q_roll, 3), roll_acc_rad_s2=round(acc, 1),
                 t_90deg_bang_bang_s=round(t90, 2), t_90deg_at_30deg_per_s=3.0)
    # ground tip-over in wind, wing face-on, before take-off
    r_feet = 0.068 + 0.008 + 0.09; h_cp = 0.45
    w_tip = math.sqrt(W * r_feet * math.cos(math.radians(45)) / (0.5 * 1.2 * S * 1.2 * h_cp))
    hover["ground_tipover_wind_ms_face_on"] = round(w_tip, 1)
    print(hover)
    Path(__file__).with_name("lr1_transition.json").write_text(json.dumps(dict(corridor=rows, hover=hover), indent=1))
    try:
        import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
        Path(__file__).with_name("img").mkdir(exist_ok=True)
        fig, ax = plt.subplots(1, 2, figsize=(9, 3.4))
        V_all = sorted(set(r["V"] for r in rows))
        hi = [max((r for r in rows if r["V"] == v), key=lambda r: r["theta_deg"]) for v in V_all]
        lo = [min((r for r in rows if r["V"] == v), key=lambda r: r["theta_deg"]) for v in V_all if v >= 16]
        ax[0].plot([r["V"] for r in hi], [r["theta_deg"] for r in hi], "o-", label="powered branch (wing stalled)")
        ax[0].plot([r["V"] for r in lo], [r["theta_deg"] for r in lo], "s-", label="wing-borne branch")
        ax[0].legend(frameon=False, fontsize=8)
        ax[0].set_xlabel("airspeed (or steady wind, belly into wind), m/s"); ax[0].set_ylabel("body angle above horizon, deg")
        for br, mk, nm in ((hi, "o-", "powered"), (lo, "s-", "wing-borne")):
            ax[1].plot([r["V"] for r in br], [r["T_over_Tmax"] for r in br], mk, color="C0", label=f"thrust/max, {nm}")
            ax[1].plot([r["V"] for r in br], [r["vane_use"] for r in br], mk, color="C1", label=f"vane use, {nm}")
        ax[1].axhline(1.0, color="k", lw=0.8); ax[1].set_xlabel("airspeed, m/s"); ax[1].legend(frameon=False, fontsize=7)
        fig.suptitle("LR1-A level transition, quasi-static estimate (not validated)")
        fig.tight_layout(); fig.savefig(Path(__file__).with_name("img") / "lr1_corridor.png", dpi=130)
    except Exception as e:
        print("plot skipped", e)
