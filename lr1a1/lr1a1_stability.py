"""LR1-A1 cruise stability checks.

1. Mesh convergence of the a92555c VLM model (wing + ring duct + X-fins, fan off).
2. Component build-up: wing alone, + ring, + ring + fins (separated, as ChatGPT asked).
3. Fuselage effect: AeroSandbox VLM ignores fuselages, so AeroBuildup (semi-empirical, includes the
   body) is run with and without the fuselage and its shift is applied to the VLM neutral point.
4. Powered duct: momentum-drag normal-force slope m_dot*V added at the duct inlet (hand model).
Status: SIMULATION (VLM, AeroBuildup) and ESTIMATE (powered term). Not validation.
Run: python3 lr1a1/lr1a1_stability.py -> lr1a1/out/stability.json
"""
import json, math, warnings
from pathlib import Path
import numpy as np
import aerosandbox as asb
from common import ROOT
import sys; sys.path.insert(0, str(ROOT / "lr1"))
import lr1_vlm as V  # noqa: E402
warnings.filterwarnings("ignore")

OP = asb.OperatingPoint(velocity=21.5, alpha=2.7)
X_CG = 0.554

def np_vlm(ap, sres, cres):
    a = asb.VortexLatticeMethod(airplane=ap, op_point=OP, spanwise_resolution=sres,
                                chordwise_resolution=cres).run_with_stability_derivatives(
                                    alpha=True, beta=True, p=False, q=False, r=False)
    return dict(x_np=float(a["x_np"]), CLa=float(a["CLa"]), Cma=float(a["Cma"]), Cnb=float(a["Cnb"]))

def np_buildup(ap):
    a = asb.AeroBuildup(airplane=ap, op_point=OP).run_with_stability_derivatives(
        alpha=True, beta=True, p=False, q=False, r=False)
    return dict(x_np=float(np.squeeze(a["x_np"])), CLa=float(np.squeeze(a["CLa"])), Cnb=float(np.squeeze(a["Cnb"])))

def strip(ap, keep_names, fus=True):
    return asb.Airplane(name=ap.name, wings=[w for w in ap.wings if w.name in keep_names or
                                             any(w.name.startswith(k) for k in keep_names)],
                        fuselages=ap.fuselages if fus else [], s_ref=ap.s_ref, c_ref=ap.c_ref, b_ref=ap.b_ref,
                        xyz_ref=[X_CG, 0, 0])

if __name__ == "__main__":
    out = {}
    full = V.airplane(); mac = full.c_ref
    # 1 mesh convergence
    mesh = []
    for s, c in ((6, 4), (10, 8), (14, 10), (20, 14)):
        r = np_vlm(full, s, c); r.update(spanwise=s, chordwise=c); mesh.append(r); print("mesh", r)
    out["mesh"] = mesh
    # 2 components (VLM, finest practical mesh)
    comp = {}
    for label, names in (("wing", ["wing"]), ("wing+ring", ["wing", "duct_ring"]),
                         ("wing+ring+fins", ["wing", "duct_ring", "fin"])):
        comp[label] = np_vlm(strip(full, names), 14, 10); print(label, comp[label])
    out["components_vlm"] = comp
    # 3 fuselage via AeroBuildup
    try:
        with_f = np_buildup(strip(full, ["wing", "duct_ring", "fin"], fus=True))
        no_f = np_buildup(strip(full, ["wing", "duct_ring", "fin"], fus=False))
        out["aerobuildup"] = dict(with_fuselage=with_f, without_fuselage=no_f,
                                  fuselage_shift_m=with_f["x_np"] - no_f["x_np"])
        print("buildup", out["aerobuildup"])
        dfus = with_f["x_np"] - no_f["x_np"]
    except Exception as e:
        out["aerobuildup_error"] = repr(e); dfus = None; print("buildup failed", e)
    # Raymer fuselage Cm_alpha cross-check: K_f W^2 L / (c S) per deg, K_f ~0.02 to 0.025 for wing 1/4 chord near 55-60% of body [E]
    Wf, Lf, S = 0.075, 0.87, full.s_ref
    cma_f = [k * Wf ** 2 * Lf / (mac * S) * 180 / math.pi for k in (0.020, 0.025)]
    CLa = mesh[-1]["CLa"]
    out["raymer_fuselage_shift_m"] = [-c / CLa * mac for c in cma_f]
    # 4 powered duct momentum-drag slope at cruise
    rho, AE = 1.11, math.pi / 4 * (0.12 ** 2 - 0.055 ** 2)
    T, Vc = 4.8, 21.5                                        # central-case cruise thrust about 4.8 N [E]
    Ve = (Vc + math.sqrt(Vc ** 2 + 4 * T / (rho * AE))) / 2
    mdot = rho * AE * Ve
    q = 0.5 * rho * Vc ** 2
    dN = mdot * Vc                                           # N per rad
    x_in = 0.87
    x_np0 = mesh[-1]["x_np"]
    out["powered_shift_m"] = dN * (x_in - x_np0) / (q * S * CLa)
    total = x_np0 + (dfus if dfus is not None else out["raymer_fuselage_shift_m"][0]) + out["powered_shift_m"]
    out["np_best_estimate_m"] = total
    out["static_margin_at_554_pct"] = (total - X_CG) / mac * 100
    out["x_cg_for_8pct_m"] = total - 0.08 * mac
    Path(__file__).with_name("out").mkdir(exist_ok=True)
    Path(__file__).with_name("out").joinpath("stability.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({k: v for k, v in out.items() if k not in ("mesh", "components_vlm")}, indent=1))
