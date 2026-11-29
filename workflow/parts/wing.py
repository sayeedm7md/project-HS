"""Tapered/swept wing (or fin) planform: ruled loft of NACA 4-digit sections + AeroSandbox aero.

CAD axes: x chordwise (aft), y spanwise, z up. Sections at y = -b/2, 0, +b/2, ruled loft, so volume is
V = A_unit * b * (cr^2 + cr*ct + ct^2) / 3 exactly (A_unit = section area for chord 1). Sweep is a shear
and does not change the volume.
Simulation (no external binaries): AeroSandbox VortexLatticeMethod (inviscid) and AeroBuildup
(adds viscous drag and a stall model). Both are low fidelity; trends, not final numbers.
"""
from __future__ import annotations

import csv
import math
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from workflow.checks import Check
from workflow.parts.airfoil import naca4, loop, polygon_area, tight_bbox


@dataclass
class Geometry:
    solid: object
    b: float; cr: float; ct: float; sweep_off: float
    a_unit: float
    files: dict = field(default_factory=dict)


def _ref_loop(code, n=121):
    xu, zu, xl, zl = naca4(code, n, True)
    return loop(xu, zu, xl, zl)


def _planform(p):
    b, cr = float(p["span_mm"]), float(p["root_chord_mm"])
    ct = cr * float(p["taper_ratio"])
    off = b / 2 * math.tan(math.radians(float(p.get("sweep_le_deg", 0.0))))
    return b, cr, ct, off


def build(params: dict) -> Geometry:
    import cadquery as cq

    b, cr, ct, off = _planform(params)
    x, z = _ref_loop(str(params["airfoil"]["code"]))
    x, z = x[:-1], z[:-1]

    def section(y, chord, xle):
        pts = [cq.Vector(xle + xi * chord, y, zi * chord) for xi, zi in zip(x, z)]
        return cq.Wire.makePolygon(pts, close=True)

    wires = [section(-b / 2, ct, off), section(0, cr, 0), section(b / 2, ct, off)]
    solid = cq.Workplane("XY").add(cq.Solid.makeLoft(wires, True))
    return Geometry(solid, b, cr, ct, off, polygon_area(*_ref_loop(str(params["airfoil"]["code"]), 4001)))


def export(geom, out_dir: Path, stem: str):
    import cadquery as cq

    step, stl = out_dir / f"{stem}.step", out_dir / f"{stem}.stl"
    cq.exporters.export(geom.solid, str(step))
    cq.exporters.export(geom.solid, str(stl), tolerance=0.02, angularTolerance=0.1)
    geom.files.update(step=step, stl=stl)
    return geom.files


def checks(params, geom):
    tol = params.get("tolerances", {})
    v = geom.solid.val()
    bx, by, bz = tight_bbox(v)
    exp_vol = geom.a_unit * geom.b * (geom.cr ** 2 + geom.cr * geom.ct + geom.ct ** 2) / 3
    t = int(str(params["airfoil"]["code"])[2:]) / 100
    return [
        Check("solid is valid", 1, float(v.isValid()), "-", 0, "abs"),
        Check("number of solids", 1, float(len(geom.solid.solids().vals())), "-", 0, "abs"),
        Check("volume vs ruled-loft formula", exp_vol, v.Volume(), "mm3", tol.get("volume_rel", 2e-3),
              note="V = A_unit b (cr^2 + cr ct + ct^2) / 3"),
        Check("bbox span (Y)", geom.b, by, "mm", tol.get("bbox_rel", 5e-3)),
        Check("bbox chordwise (X) = cr + sweep offset at tip, if tip sticks out", max(geom.cr, geom.sweep_off + geom.ct),
              bx, "mm", tol.get("bbox_rel", 5e-3)),
        Check("max thickness ~ t x root chord", t * geom.cr, bz, "mm", 0.02, note="approx, thickness peaks at root"),
    ]


def _airplane(params, geom):
    import aerosandbox as asb

    af = asb.Airfoil(f"naca{params['airfoil']['code']}")
    m = 1e-3
    wing = asb.Wing(name="wing", symmetric=True, xsecs=[
        asb.WingXSec(xyz_le=[0, 0, 0], chord=geom.cr * m, airfoil=af),
        asb.WingXSec(xyz_le=[geom.sweep_off * m, geom.b / 2 * m, 0], chord=geom.ct * m, airfoil=af)])
    return asb, asb.Airplane(name="wing", wings=[wing], xyz_ref=[0.25 * geom.cr * m, 0, 0]), wing


def _stats(a, cl, cd):
    ok = np.isfinite(cl) & np.isfinite(cd) & (cd > 0)
    if not ok.any():
        return None
    ld = cl[ok] / cd[ok]
    i = int(np.argmax(ld))
    return {"cl_max": round(float(cl[ok].max()), 4), "alpha_cl_max_deg": float(a[ok][np.argmax(cl[ok])]),
            "cd_min": round(float(cd[ok].min()), 5), "ld_max": round(float(ld[i]), 1),
            "alpha_ld_max_deg": float(a[ok][i]), "points_converged": f"{int(ok.sum())}/{len(ok)}"}


def simulate(params, geom, sim_cfg, flight, out_dir: Path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    asb, plane, wing = _airplane(params, geom)
    a_cfg = sim_cfg["alpha_deg"]
    alphas = np.round(np.arange(a_cfg["start"], a_cfg["stop"] + 1e-9, a_cfg["step"]), 4)
    V = float(flight["speed_ms"])
    res = {"vlm": {"a": alphas, "cl": [], "cd": [], "cm": []}, "aerobuildup": {"a": alphas, "cl": [], "cd": [], "cm": []}}
    for a in alphas:
        op = asb.OperatingPoint(velocity=V, alpha=float(a), atmosphere=asb.Atmosphere(altitude=0))
        r = asb.VortexLatticeMethod(plane, op, spanwise_resolution=int(sim_cfg.get("span_panels", 8)),
                                    chordwise_resolution=int(sim_cfg.get("chord_panels", 6))).run()
        for k, d in (("vlm", r), ("aerobuildup", asb.AeroBuildup(plane, op).run())):
            res[k]["cl"].append(float(np.ravel(d["CL"])[0])); res[k]["cd"].append(float(np.ravel(d["CD"])[0])); res[k]["cm"].append(float(np.ravel(d["Cm"])[0]))
    for k in res:
        for q in ("cl", "cd", "cm"):
            res[k][q] = np.array(res[k][q])
        with open(out_dir / f"polar_{k}.csv", "w", newline="") as f:
            f.write(f"# kind=simulation, solver={k} (AeroSandbox {asb.__version__}), V={V} m/s (illustrative), planform inputs illustrative\n")
            w = csv.writer(f); w.writerow(["alpha_deg", "cl", "cd", "cm"])
            for i in range(len(alphas)):
                w.writerow([alphas[i], f"{res[k]['cl'][i]:.6g}", f"{res[k]['cd'][i]:.6g}", f"{res[k]['cm'][i]:.6g}"])
    fig, ax = plt.subplots(1, 3, figsize=(13, 4))
    for k in res:
        ax[0].plot(alphas, res[k]["cl"], ".-", label=k); ax[1].plot(res[k]["cd"], res[k]["cl"], ".-", label=k)
        ax[2].plot(alphas, res[k]["cm"], ".-", label=k)
    for a_, (xl, yl) in zip(ax, [("α [deg]", "CL"), ("CD", "CL"), ("α [deg]", "Cm")]):
        a_.set_xlabel(xl); a_.set_ylabel(yl); a_.grid(alpha=.3); a_.legend()
    fig.suptitle(f"{params.get('_id', '')}: SIMULATION (AeroSandbox VLM + AeroBuildup), V = {V} m/s illustrative")
    fig.tight_layout(); fig.savefig(out_dir / "polar.png", dpi=130); plt.close(fig)
    S = (geom.cr + geom.ct) / 2 * geom.b / 1e6
    return {"res": res, "alphas": alphas, "skipped": [], "S_m2": S, "AR": (geom.b / 1e3) ** 2 / S}


def sim_checks(params, sim, sim_cfg):
    a, AR = sim["alphas"], sim["AR"]
    lin = np.abs(a) <= 4
    out = []
    expected = 2 * math.pi * AR / (2 + math.sqrt(4 + AR ** 2)) * math.pi / 180   # Helmbold, per deg, unswept
    sweep = float(params.get("sweep_le_deg", 0.0))
    for k, r in sim["res"].items():
        slope = float(np.polyfit(a[lin], r["cl"][lin], 1)[0])
        out.append(Check(f"{k}: CL slope vs Helmbold lifting-line (AR {AR:.2f})", expected, slope, "1/deg",
                         sim_cfg.get("slope_rel_tol", 0.15 if sweep < 10 else 0.25), "rel", "analytic", "simulation",
                         note="Helmbold is for unswept wings; rough sanity check for swept ones"))
    d = np.abs(sim["res"]["vlm"]["cl"][lin] - sim["res"]["aerobuildup"]["cl"][lin]).max()
    out.append(Check("max |CL vlm - CL aerobuildup|, |α|<=4°", sim_cfg.get("cl_abs_tol", 0.08), float(d), "-", None,
                     "max", "simulation", "simulation"))
    return out


def sim_summary(sim):
    out = {"Re": "-", "AR": round(sim["AR"], 2), "S_m2": round(sim["S_m2"], 5)}
    for k, r in sim["res"].items():
        s = _stats(sim["alphas"], r["cl"], r["cd"])
        if s:
            out[k] = s
    return out


def constraint_values(params, geom):
    v = geom.solid.val()
    bx, by, bz = tight_bbox(v)
    mat = params.get("material", {})
    mass = v.Volume() / 1000 * mat.get("density_g_cm3", 1.24) * mat.get("fill_fraction", 1.0)
    return {"bbox_mm": [round(bx, 2), round(by, 2), round(bz, 2)], "mass_g": round(mass, 1),
            "mass_kind": mat.get("kind", "input_illustrative")}
