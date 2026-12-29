"""LR1-A1 quasi-static level-flight trim points with the vane force inside the balance.

Changes against lr1/lr1_transition.py (a92555c), following ChatGPT review accd20d:
- three equations (horizontal force, vertical force, pitch moment) with three unknowns
  (body angle theta, thrust T, vane normal force F_v); F_v enters the force balance
- thrust bisection checks its bracket; every root reports its force and moment residuals
- all roots at each speed are listed; a root is rejected if a residual exceeds tolerance,
  thrust exceeds the hot-day maximum, or vane force exceeds the vane capacity
- signed cross-flow terms (v_n |v_n|); duct inlet station 0.870 m (same as the VLM ring leading edge)
These are trim points, not a trajectory. A time-domain model is the next step (LR1-A1 item 3).
Status: ESTIMATE. Run: python3 lr1a1/lr1a1_trim_points.py -> lr1a1/out/trim_points.json
"""
import json, math
from pathlib import Path
import numpy as np
from common import ROOT
import sys; sys.path.insert(0, str(ROOT / "lr1"))
import lr1_transition as TR  # noqa: E402  (reuse geometry constants and the wing model)

TR.X_DUCT_IN = 0.870
L_V = TR.X_VANE - TR.X_CG
TOL_F, TOL_M = 1e-3, 1e-4         # N, N m

def aero(V, th, T):
    """Forces (x fwd, y up) and moment about CG from everything except the vanes."""
    b = np.array([math.cos(th), math.sin(th)]); nrm = np.array([-math.sin(th), math.cos(th)])
    F = T * b + np.array([0.0, -TR.W]); Mz = 0.0
    q = 0.5 * TR.RHO * V * V
    cl, cd, xcp = TR.wing(th + TR.I_W)
    fw = np.array([-q * TR.S * cd, q * TR.S * cl]); F = F + fw
    Mz += -(xcp - TR.X_CG) * np.dot(fw, nrm)
    vn = V * math.sin(th)
    Ff = 0.5 * TR.RHO * vn * abs(vn) * TR.D_FUS * TR.L_FUS
    F = F + Ff * nrm; Mz += -(TR.X_FUS_C - TR.X_CG) * Ff
    Vax = V * math.cos(th)
    Ve = (Vax + math.sqrt(Vax ** 2 + 4 * T / (TR.RHO * TR.AE))) / 2
    mdot = TR.RHO * TR.AE * Ve
    Fd = mdot * vn + 0.5 * TR.RHO * vn * abs(vn) * TR.DUCT_PROJ * 1.2
    F = F + Fd * nrm; Mz += -(TR.X_DUCT_IN - TR.X_CG) * Fd
    return F, Mz, Ve, nrm

def with_vanes(V, th, T):
    F, Mz, Ve, nrm = aero(V, th, T)
    Fv = Mz / L_V                         # vane normal force (along +nrm) that zeroes the moment
    F = F + Fv * nrm
    Mres = Mz - L_V * Fv
    return F, Mres, Fv, Ve

def thrust_for(V, th):
    lo, hi = 0.0, 3.0 * TR.W
    flo, fhi = with_vanes(V, th, lo)[0][0], with_vanes(V, th, hi)[0][0]
    if np.sign(flo) == np.sign(fhi):
        return None                       # no bracket: no thrust balances the along-track force
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if np.sign(with_vanes(V, th, mid)[0][0]) == np.sign(flo): lo = mid
        else: hi = mid
    return 0.5 * (lo + hi)

def vertical_resid(V, th):
    T = thrust_for(V, th)
    if T is None: return None, None
    return with_vanes(V, th, T)[0][1], T

def roots(V):
    out = []
    ths = np.radians(np.concatenate([np.linspace(0.3, 89.0, 450), np.linspace(89.02, 89.999, 50)]))
    prev = None
    for th in ths:
        fy, T = vertical_resid(V, th)
        if fy is None: prev = None; continue
        if prev is not None and np.sign(fy) != np.sign(prev[1]):
            a, b2, fa = prev[0], th, prev[1]
            for _ in range(60):
                m = 0.5 * (a + b2); fm, _ = vertical_resid(V, m)
                if fm is None: break
                if np.sign(fm) == np.sign(fa): a, fa = m, fm
                else: b2 = m
            th_r = 0.5 * (a + b2); T = thrust_for(V, th_r)
            F, Mres, Fv, Ve = with_vanes(V, th_r, T)
            qj = 0.5 * TR.RHO * Ve ** 2
            Fv_max = TR.N_VANE_EFF * qj * TR.A_VANE * TR.CL_VANE_MAX
            a_w = th_r + TR.I_W; a_st = TR.CLMAX / TR.CLA
            regime = "attached" if a_w <= a_st else ("stall blend" if a_w <= a_st + math.radians(10) else "stalled")
            reasons = []
            if abs(F[0]) > TOL_F or abs(F[1]) > TOL_F: reasons.append("force residual")
            if abs(Mres) > TOL_M: reasons.append("moment residual")
            if T > TR.T_MAX: reasons.append("thrust over hot-day max")
            if abs(Fv) > Fv_max: reasons.append("vane force over capacity")
            out.append(dict(V=V, theta_deg=round(math.degrees(th_r), 2), T_N=round(T, 2),
                            T_over_Tmax=round(T / TR.T_MAX, 3), F_vane_N=round(Fv, 3),
                            vane_use=round(abs(Fv) / Fv_max, 3), wing_regime=regime,
                            resid_Fx=float(F[0]), resid_Fy=float(F[1]), resid_M=float(Mres),
                            accepted=not reasons, rejected_because=reasons))
        prev = (th, fy)
    return out

if __name__ == "__main__":
    rows = []
    for V in (1, 2, 4, 6, 8, 10, 12, 14, 15, 16, 17, 18, 19, 20, 22):
        rs = roots(V)
        if not rs: rows.append(dict(V=V, note="no root found in 0.3 to 89.999 deg"))
        rows.extend(rs)
    for r in rows: print({k: r[k] for k in r if k not in ("resid_Fx", "resid_Fy", "resid_M")})
    p = Path(__file__).with_name("out"); p.mkdir(exist_ok=True)
    (p / "trim_points.json").write_text(json.dumps(rows, indent=1))
