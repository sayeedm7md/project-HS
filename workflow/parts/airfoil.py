"""Airfoil test section (extruded 2D profile).

Axes: chord along +X (LE at x=0), thickness along Z, span along -Y (extrude).
Lesson from the SolidWorks NACA 0012 trial (Part18): one closed spline rounds the
trailing edge, so the upper and lower surfaces are separate splines that meet at a
sharp TE vertex. The checks below would catch a rounded TE (face count, TE thickness,
profile deviation).
"""
from __future__ import annotations

import contextlib
import csv
import math
import os
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from workflow.checks import Check

# ----------------------------------------------------------------------------- geometry

NACA4_A = (0.2969, -0.1260, -0.3516, 0.2843)
A4_OPEN, A4_CLOSED = -0.1015, -0.1036


def naca4(code: str, n: int, closed_te: bool = True):
    """Return (xu, zu, xl, zl) for chord 1, both LE -> TE, cosine spacing, n points per side."""
    m, p, t = int(code[0]) / 100, int(code[1]) / 10, int(code[2:]) / 100
    beta = np.linspace(0, math.pi, n)
    x = 0.5 * (1 - np.cos(beta))
    a4 = A4_CLOSED if closed_te else A4_OPEN
    yt = 5 * t * (NACA4_A[0] * np.sqrt(x) + NACA4_A[1] * x + NACA4_A[2] * x**2
                  + NACA4_A[3] * x**3 + a4 * x**4)
    if m == 0:
        yc, dyc = np.zeros_like(x), np.zeros_like(x)
    else:
        yc = np.where(x < p, m / p**2 * (2 * p * x - x**2), m / (1 - p) ** 2 * ((1 - 2 * p) + 2 * p * x - x**2))
        dyc = np.where(x < p, 2 * m / p**2 * (p - x), 2 * m / (1 - p) ** 2 * (p - x))
    th = np.arctan(dyc)
    xu, zu = x - yt * np.sin(th), yc + yt * np.cos(th)
    xl, zl = x + yt * np.sin(th), yc - yt * np.cos(th)
    if closed_te:
        zu[-1] = zl[-1] = yc[-1]
    return xu, zu, xl, zl


def polygon_area(x, z):
    return 0.5 * abs(np.dot(x, np.roll(z, -1)) - np.dot(z, np.roll(x, -1)))


def loop(xu, zu, xl, zl):
    """Closed loop TE(upper) -> LE -> TE(lower), Selig order."""
    return np.r_[xu[::-1], xl[1:]], np.r_[zu[::-1], zl[1:]]


@dataclass
class Geometry:
    solid: object                          # cadquery Workplane
    xu: np.ndarray; zu: np.ndarray; xl: np.ndarray; zl: np.ndarray   # chord-1 coordinates
    chord: float; span: float; closed_te: bool
    files: dict = field(default_factory=dict)


def _profile(params, n):
    pr = params["profile"]
    if pr["family"] != "naca4":
        raise NotImplementedError("only naca4 for now; add a .dat loader here for other profiles")
    return naca4(str(pr["code"]), n, pr.get("closed_te", True))


def build(params: dict) -> Geometry:
    import cadquery as cq

    c, s = float(params["chord_mm"]), float(params["span_mm"])
    xu, zu, xl, zl = _profile(params, int(params.get("points_per_side", 81)))
    closed = params["profile"].get("closed_te", True)
    up = [(c * a, c * b) for a, b in zip(xu[::-1], zu[::-1])]      # TE -> LE
    lo = [(c * a, c * b) for a, b in zip(xl, zl)]                   # LE -> TE

    def unit(v):
        v = np.asarray(v, float)
        return tuple(v / np.linalg.norm(v))

    t_le = unit((up[-1][0] - up[-2][0], up[-1][1] - up[-2][1]))   # direction arriving at LE
    t_le = (0.0, -1.0) if abs(t_le[0]) < 0.2 else t_le
    wp = (cq.Workplane("XZ").moveTo(*up[0])
          .spline(up[1:], includeCurrent=True,
                  tangents=[unit(np.subtract(up[1], up[0])), t_le], scale=False)
          .spline(lo[1:], includeCurrent=True,
                  tangents=[t_le, unit(np.subtract(lo[-1], lo[-2]))], scale=False))
    wp = wp.close()                                                 # open TE: straight TE base
    solid = wp.extrude(s)
    return Geometry(solid, xu, zu, xl, zl, c, s, closed)


# ----------------------------------------------------------------------------- measurement

def _dense_reference(params, c):
    xu, zu, xl, zl = _profile(params, 20001)
    x, z = loop(xu, zu, xl, zl)
    return c * x, c * z


def _end_cap_points(geom: Geometry, n_per_edge=600):
    face = geom.solid.faces(">Y").val()       # extrusion goes -Y, so >Y is the sketch plane
    pts = []
    for e in face.Edges():
        for p in e.positions(np.linspace(0, 1, n_per_edge)):
            pts.append((p.x, p.z))
    return np.array(pts)


def _dist_to_polyline(pts, rx, rz, chunk=200):
    ax, az = rx[:-1], rz[:-1]
    dx, dz = rx[1:] - ax, rz[1:] - az
    L2 = dx * dx + dz * dz
    out = np.empty(len(pts))
    for i in range(0, len(pts), chunk):
        p = pts[i:i + chunk]
        t = ((p[:, :1] - ax) * dx + (p[:, 1:] - az) * dz) / L2
        t = np.clip(t, 0, 1)
        d = np.hypot(p[:, :1] - (ax + t * dx), p[:, 1:] - (az + t * dz))
        out[i:i + chunk] = d.min(axis=1)
    return out


def tight_bbox(shape):
    """Exact bounding box (x, y, z lengths). CadQuery's default BoundingBox is padded."""
    from OCP.Bnd import Bnd_Box
    from OCP.BRepBndLib import BRepBndLib

    b = Bnd_Box()
    BRepBndLib.AddOptimal_s(shape.wrapped, b, False, False)
    x0, y0, z0, x1, y1, z1 = b.Get()
    return x1 - x0, y1 - y0, z1 - z0


def _thickness_at(pts, x0):
    """Thickness at x0 from sampled section points (upper z>0 branch minus lower branch)."""
    up, lo = pts[pts[:, 1] >= 0], pts[pts[:, 1] <= 0]
    up, lo = up[np.argsort(up[:, 0])], lo[np.argsort(lo[:, 0])]
    return float(np.interp(x0, up[:, 0], up[:, 1]) - np.interp(x0, lo[:, 0], lo[:, 1]))


def checks(params: dict, geom: Geometry) -> list[Check]:
    tol = params.get("tolerances", {})
    c, s = geom.chord, geom.span
    val = geom.solid.val()
    bx, by, bz = tight_bbox(val)
    rx, rz = _dense_reference(params, c)
    area = polygon_area(rx, rz)
    perim = float(np.sum(np.hypot(np.diff(rx), np.diff(rz))))
    te_base = 0.0 if geom.closed_te else float(abs(rz[0] - rz[-1]))
    exp_faces = 4 if geom.closed_te else 5          # upper, lower, (TE base), two end caps

    pts = _end_cap_points(geom)
    dev = _dist_to_polyline(pts, rx, rz)
    x_te = c * 0.995
    te_thk = _thickness_at(pts, x_te)
    ref_pts = np.c_[rx, rz]
    te_thk_exp = _thickness_at(ref_pts, x_te)

    out = [
        Check("solid is valid", 1, float(val.isValid()), "-", 0, "abs"),
        Check("number of solids", 1, float(len(geom.solid.solids().vals())), "-", 0, "abs"),
        Check("number of faces (sharp TE -> 4)", exp_faces, float(len(geom.solid.faces().vals())), "-", 0, "abs",
              note="a fifth face or a fillet means the TE is not what the profile asks for"),
        Check("volume", area * s, val.Volume(), "mm3", tol.get("volume_rel", 1e-3)),
        Check("surface area", 2 * area + (perim + te_base) * s, val.Area(), "mm2", tol.get("area_rel", 5e-3)),
        Check("bbox chord (X)", c, bx, "mm", tol.get("bbox_rel", 5e-3)),
        Check("bbox span (Y)", s, by, "mm", tol.get("bbox_rel", 5e-3)),
        Check("bbox thickness (Z)", float(np.ptp(rz)), bz, "mm", tol.get("bbox_rel", 5e-3)),
        Check("max profile deviation CAD vs equation", tol.get("profile_dev_mm", 0.05), float(dev.max()), "mm",
              None, "max", note=f"mean {dev.mean():.4f} mm over {len(pts)} points on the end cap"),
        Check("thickness at x = 0.995c", te_thk_exp, te_thk, "mm", tol.get("te_abs_mm", 0.05), "abs",
              note="catches a rounded or blunt TE"),
    ]
    for ref in params.get("references", []):
        actual = {"volume_mm3": val.Volume(), "area_mm2": val.Area()}.get(ref["quantity"])
        out.append(Check(f"CAD vs {ref['name']}", ref["value"], actual, ref["quantity"].split("_")[-1],
                         ref.get("tol_rel", 1e-3), "rel", ref.get("kind", "cad_external"), "cad",
                         note=ref.get("source", "")))
    return out


def export(geom: Geometry, out_dir: Path, stem: str):
    import cadquery as cq

    step, stl = out_dir / f"{stem}.step", out_dir / f"{stem}.stl"
    cq.exporters.export(geom.solid, str(step))
    cq.exporters.export(geom.solid, str(stl), tolerance=0.01, angularTolerance=0.1)
    geom.files.update(step=step, stl=stl)
    # chord-1 coordinates in Selig order, usable in XFOIL / SolidWorks curve-through-XYZ
    x, z = loop(geom.xu, geom.zu, geom.xl, geom.zl)
    dat = out_dir / f"{stem}.dat"
    dat.write_text(f"{stem}\n" + "\n".join(f"{a:.6f} {b:.6f}" for a, b in zip(x, z)) + "\n")
    geom.files["dat"] = dat
    return geom.files


# ----------------------------------------------------------------------------- simulation

@contextlib.contextmanager
def _quiet_fortran():
    """XFOIL writes to file descriptor 1 from Fortran; Python redirection does not catch it."""
    fd = os.dup(1)
    with open(os.devnull, "w") as dn:
        os.dup2(dn.fileno(), 1)
        try:
            yield
        finally:
            os.dup2(fd, 1)
            os.close(fd)


def reynolds(flight: dict, chord_mm: float) -> float:
    return flight["rho"] * flight["speed_ms"] * chord_mm / 1000 / flight["mu"]


def _run_xfoil(x, z, alphas, re, sc):
    from xfoil import XFoil
    from xfoil.model import Airfoil

    xf = XFoil()
    with _quiet_fortran():
        xf.print = False
        xf.airfoil = Airfoil(x, z)
        xf.repanel(n_nodes=int(sc.get("panels", 200)))
        xf.Re, xf.M = re, 0.0
        xf.n_crit = sc.get("ncrit", 9.0)
        xf.xtr = tuple(sc.get("xtr", [1.0, 1.0]))      # forced transition x/c (upper, lower); 1 = free
        xf.max_iter = int(sc.get("max_iter", 200))
        rows = []
        # sweep outward from 0 deg so each point starts from a converged neighbour
        for branch in (alphas[alphas >= 0], alphas[alphas < 0][::-1]):
            xf.reset_bls()
            for a in branch:
                cl, cd, cm, cp = xf.a(float(a))
                if np.isnan(cl):
                    # one retry: fresh boundary layer, approach from a nearby angle
                    xf.reset_bls()
                    xf.a(float(a) + (0.5 if a >= 0 else -0.5))
                    cl, cd, cm, cp = xf.a(float(a))
                rows.append((float(a), cl, cd, cm))
    rows.sort()
    a, cl, cd, cm = (np.array(v, float) for v in zip(*rows))
    conv = ~np.isnan(cl)
    return {"alpha": a, "cl": cl, "cd": cd, "cm": cm, "converged": conv}


def _run_neuralfoil(x, z, alphas, re, sc):
    import neuralfoil as nf

    r = nf.get_aero_from_coordinates(np.c_[x, z], alpha=alphas, Re=re,
                                     n_crit=sc.get("ncrit", 9.0),
                                     xtr_upper=sc.get("xtr", [1.0, 1.0])[0], xtr_lower=sc.get("xtr", [1.0, 1.0])[1],
                                     model_size=sc.get("neuralfoil_model", "xlarge"))
    return {"alpha": alphas, "cl": np.asarray(r["CL"]), "cd": np.asarray(r["CD"]), "cm": np.asarray(r["CM"]),
            "converged": np.ones_like(alphas, bool), "confidence": np.asarray(r["analysis_confidence"])}


SOLVERS = {"xfoil": _run_xfoil, "neuralfoil": _run_neuralfoil}


def _available(name):
    try:
        __import__({"xfoil": "xfoil", "neuralfoil": "neuralfoil"}[name])
        return True
    except ImportError:
        return False


def simulate(params: dict, geom: Geometry, sim_cfg: dict, flight: dict, out_dir: Path) -> dict:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    a_cfg = sim_cfg["alpha_deg"]
    alphas = np.round(np.arange(a_cfg["start"], a_cfg["stop"] + 1e-9, a_cfg["step"]), 4)
    re = reynolds(flight, geom.chord)
    x, z = loop(geom.xu, geom.zu, geom.xl, geom.zl)
    results, skipped = {}, []
    for name in sim_cfg.get("solvers", ["xfoil", "neuralfoil"]):
        if not _available(name):
            skipped.append(name)
            continue
        results[name] = _run_solver(name, x, z, alphas, re, sim_cfg)

    for name, r in results.items():
        with open(out_dir / f"polar_{name}.csv", "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["# kind=simulation", f"solver={name}", f"Re={re:.0f}", f"ncrit={sim_cfg.get('ncrit', 9)}",
                        f"xtr={sim_cfg.get('xtr', [1.0, 1.0])}",
                        f"flight_inputs={flight.get('kind', 'input_illustrative')}"])
            cols = ["alpha_deg", "cl", "cd", "cm", "converged"] + (["confidence"] if "confidence" in r else [])
            w.writerow(cols)
            for i in range(len(r["alpha"])):
                row = [r["alpha"][i], r["cl"][i], r["cd"][i], r["cm"][i], int(r["converged"][i])]
                if "confidence" in r:
                    row.append(r["confidence"][i])
                w.writerow([f"{v:.6g}" if isinstance(v, float) else v for v in row])

    fig, ax = plt.subplots(1, 3, figsize=(14, 4.2))
    for name, r in results.items():
        ok = r["converged"]
        ax[0].plot(r["alpha"][ok], r["cl"][ok], ".-", label=name)
        ax[1].plot(r["cd"][ok], r["cl"][ok], ".-", label=name)
        ax[2].plot(r["alpha"][ok], r["cm"][ok], ".-", label=name)
    ax[0].plot(alphas, 2 * math.pi * np.radians(alphas), "k--", lw=0.8, label="thin airfoil 2π")
    for a_, (xl_, yl_) in zip(ax, [("α [deg]", "CL"), ("CD", "CL"), ("α [deg]", "Cm (c/4)")]):
        a_.set_xlabel(xl_); a_.set_ylabel(yl_); a_.grid(alpha=0.3); a_.legend(fontsize=8)
    xtr = sim_cfg.get("xtr", [1.0, 1.0])
    trip = "free transition" if min(xtr) >= 1 else f"forced transition x/c = {xtr[0]:g}/{xtr[1]:g}"
    fig.suptitle(f"{params.get('_id', '')}: SIMULATION, Re = {re:,.0f}, {trip} (flight inputs illustrative)")
    fig.tight_layout()
    fig.savefig(out_dir / "polar.png", dpi=130)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 2.6))
    ax.plot(x * geom.chord, z * geom.chord, "k-", lw=1)
    ax.set_aspect("equal"); ax.grid(alpha=0.3); ax.set_xlabel("x [mm]"); ax.set_ylabel("z [mm]")
    ax.set_title("profile used for CAD and simulation")
    fig.tight_layout(); fig.savefig(out_dir / "profile.png", dpi=130); plt.close(fig)

    return {"re": re, "alphas": alphas, "results": results, "skipped": skipped}


def _run_solver(name, x, z, alphas, re, sim_cfg):
    return SOLVERS[name](x, z, alphas, re, sim_cfg)


def sim_checks(params: dict, sim: dict, sim_cfg: dict) -> list[Check]:
    cmp_ = sim_cfg.get("compare", {})
    lo, hi = cmp_.get("alpha_window_deg", [-6, 6])
    out = []
    code = str(params["profile"]["code"])
    symmetric = code[0] == "0"
    for name, r in sim["results"].items():
        a, cl, ok = r["alpha"], r["cl"], r["converged"]
        out.append(Check(f"{name}: converged fraction", sim_cfg.get("min_converged", 0.9), float(ok.mean()), "-",
                         None, "min", "analytic", "simulation"))
        lin = ok & (np.abs(a) <= cmp_.get("slope_window_deg", 4))
        if lin.sum() >= 3:
            slope = float(np.polyfit(a[lin], cl[lin], 1)[0])
            out.append(Check(f"{name}: lift slope (|α|<=4°) vs thin-airfoil 2π", 2 * math.pi * math.pi / 180, slope,
                             "1/deg", cmp_.get("slope_rel_tol", 0.15), "rel", "analytic", "simulation",
                             note="thin-airfoil theory ignores thickness and viscosity; this is a sanity check only"))
        if symmetric:
            # symmetric profile: CL(-α) = -CL(α). Uses only pairs where both points converged.
            amap = {round(float(ai), 4): float(ci) for ai, ci, oi in zip(a, cl, ok) if oi}
            pairs = [abs(amap[k] + amap[-k]) for k in amap if k > 0 and -k in amap]
            out.append(Check(f"{name}: symmetry max|CL(α)+CL(-α)|", cmp_.get("cl0_abs_tol", 0.01),
                             max(pairs) if pairs else None, "-", None, "max", "analytic", "simulation",
                             note=f"{len(pairs)} converged ± pairs"))
        if name == "neuralfoil" and "confidence" in r:
            w = (a >= lo) & (a <= hi)
            out.append(Check("neuralfoil: min analysis confidence in window", cmp_.get("min_confidence", 0.8),
                             float(r["confidence"][w].min()), "-", None, "min", "analytic", "simulation"))
    if {"xfoil", "neuralfoil"} <= set(sim["results"]):
        X, N = sim["results"]["xfoil"], sim["results"]["neuralfoil"]
        w = X["converged"] & (X["alpha"] >= lo) & (X["alpha"] <= hi)
        dcl = np.abs(X["cl"][w] - N["cl"][w])
        out.append(Check(f"|CL xfoil - CL neuralfoil| max, α in [{lo},{hi}]°", cmp_.get("cl_abs_tol", 0.05),
                         float(dcl.max()) if w.any() else None, "-", None, "max", "simulation", "simulation",
                         note=f"worst at α = {X['alpha'][w][dcl.argmax()]:.1f}°" if w.any() else ""))
        rel = np.abs(X["cd"][w] - N["cd"][w]) / X["cd"][w]
        out.append(Check(f"|CD xfoil - CD neuralfoil|/CD max, α in [{lo},{hi}]°", cmp_.get("cd_rel_tol", 0.25),
                         float(rel.max()) if w.any() else None, "-", None, "max", "simulation", "simulation",
                         note=f"worst at α = {X['alpha'][w][rel.argmax()]:.1f}°" if w.any() else ""))
    return out


def sim_summary(sim: dict) -> dict:
    out = {"Re": round(sim["re"])}
    for name, r in sim["results"].items():
        ok = r["converged"]
        a, cl, cd = r["alpha"][ok], r["cl"][ok], r["cd"][ok]
        if not len(a):
            continue
        ld = cl / cd
        i = int(np.argmax(ld))
        out[name] = {"cl_max": round(float(cl.max()), 4), "alpha_cl_max_deg": float(a[np.argmax(cl)]),
                     "cd_min": round(float(cd.min()), 5), "ld_max": round(float(ld[i]), 1),
                     "alpha_ld_max_deg": float(a[i]), "points_converged": f"{int(ok.sum())}/{len(ok)}"}
    return out


# ----------------------------------------------------------------------------- constraints

def constraint_values(params: dict, geom: Geometry) -> dict:
    v = geom.solid.val()
    bx, by, bz = tight_bbox(v)
    mat = params.get("material", {})
    mass = v.Volume() / 1000 * mat.get("density_g_cm3", 1.24) * mat.get("fill_fraction", 1.0)
    return {"bbox_mm": [round(bx, 2), round(by, 2), round(bz, 2)],
            "mass_g": round(mass, 1), "mass_kind": mat.get("kind", "input_illustrative")}
