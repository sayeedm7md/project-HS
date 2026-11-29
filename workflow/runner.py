"""Run one design iteration end to end.

    python -m workflow run designs/airfoil/airfoil_v001.yaml
    python -m workflow new designs/airfoil/airfoil_v001.yaml          # copy to the next ID
    python -m workflow list

Steps (identical for every part type):
  1. load + validate the iteration config
  2. build CAD (part plugin), export STEP/STL
  3. geometry checks: expected (analytic / reference) vs measured on the CAD
  4. simulation (part plugin), CSV + plots, simulation checks
  5. compare with prototype constraints (config/prototype_constraints.yaml); unknown stays unknown
  6. write results/<id>/report.md + results.json, update the auto block of designs/LOG.md
Exit code 1 if any check fails, so scripts and CI can stop on it.
"""
from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import yaml

from workflow import parts
from workflow.checks import Check, summarize

ROOT = Path(__file__).resolve().parents[1]
CONSTRAINTS = ROOT / "config" / "prototype_constraints.yaml"
LOG = ROOT / "designs" / "LOG.md"
REQUIRED = ("id", "part_type", "status", "request", "changes", "params")
ID_RE = re.compile(r"^[a-z0-9_]+_v\d{3}$")


# ----------------------------------------------------------------------------- config

def load_iteration(path: str | Path) -> dict:
    cfg = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    missing = [k for k in REQUIRED if k not in cfg]
    if missing:
        raise ValueError(f"{path}: missing keys {missing}")
    if not ID_RE.match(cfg["id"]):
        raise ValueError(f"id '{cfg['id']}' must look like <name>_v001")
    if Path(path).stem != cfg["id"]:
        raise ValueError(f"file name {Path(path).name} must match id {cfg['id']}")
    if cfg["status"] not in ("illustrative", "measured", "approved"):
        raise ValueError("status must be illustrative | measured | approved")
    cfg["params"]["_id"] = cfg["id"]
    return cfg


def load_constraints() -> dict:
    return yaml.safe_load(CONSTRAINTS.read_text(encoding="utf-8")) if CONSTRAINTS.exists() else {}


def _cval(c: dict, key: str):
    """Constraint entries are {value, source, kind}; value null = not decided yet."""
    e = c.get(key)
    return e.get("value") if isinstance(e, dict) else e


# ----------------------------------------------------------------------------- constraints

def constraint_checks(cfg: dict, values: dict, cons: dict, plugin) -> list[Check]:
    out = []
    env = _cval(cons, "print_envelope_mm")
    bbox = sorted(values.get("bbox_mm", []), reverse=True)
    if bbox:
        if env:
            fits = all(b <= e for b, e in zip(bbox, sorted(env, reverse=True)))
            out.append(Check("fits print envelope (any orientation of the bbox)", 1, float(fits), "-", 0, "abs",
                             "input_illustrative", "cad", note=f"part {bbox} vs printer {env}"))
        else:
            out.append(Check("fits print envelope", None, max(bbox), "mm", None, "rel", note="printer not set"))
    budget = (_cval(cons, "part_mass_budget_g") or {}).get(cfg["part_type"])
    if "mass_g" in values:
        out.append(Check("part mass vs budget", budget, values["mass_g"], "g", None, "max",
                         "input_illustrative", values.get("mass_kind", "input_illustrative"),
                         note="mass = CAD volume x density x fill fraction (not weighed)"))
    if hasattr(plugin, "constraint_checks"):
        out += plugin.constraint_checks(cfg["params"], values, cons)
    return out


# ----------------------------------------------------------------------------- report

def _fmt(v):
    if v is None:
        return "—"
    if isinstance(v, float):
        return f"{v:.6g}"
    return str(v)


def _table(checks: list[Check]) -> list[str]:
    icon = {"pass": "PASS", "fail": "**FAIL**", "unknown": "unknown", "info": "info"}
    rows = ["| Check | Expected | Actual | Unit | Status | Kinds (exp / act) | Note |",
            "|---|---|---|---|---|---|---|"]
    for c in checks:
        exp = _fmt(c.expected) + (f" (±{c.tol:g}{' rel' if c.mode == 'rel' else ''})" if c.tol not in (None, 0) else "")
        if c.mode in ("max", "min"):
            exp = ("≤ " if c.mode == "max" else "≥ ") + _fmt(c.expected)
        name, note = c.name.replace("|", "\\|"), c.note.replace("|", "\\|")
        rows.append(f"| {name} | {exp} | {_fmt(c.actual)} | {c.unit} | {icon[c.status]} | "
                    f"{c.expected_kind} / {c.actual_kind} | {note} |")
    return rows


def write_report(cfg, out: Path, geo, simc, conc, sim_sum, values, files, skipped) -> str:
    allc = geo + simc + conc
    s = summarize(allc)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        f"# {cfg['id']}  ({cfg['part_type']})",
        "",
        f"Run {now}. Config status: **{cfg['status']}**. Parent: `{cfg.get('parent') or '—'}`.",
        "",
        f"**Request:** {cfg['request']}",
        "",
        f"**Changes vs parent:** {cfg['changes']}",
        "",
        f"**Checks:** {s['pass']} pass, {s['fail']} fail, {s['unknown']} unknown.",
        "",
        "> Data kinds: `analytic` = closed-form expected value, `cad` = measured on the generated model,",
        "> `cad_external` = measured in another CAD tool, `simulation` = solver output,",
        "> `input_illustrative` = placeholder input. Nothing in this report is a physical measurement",
        "> unless it is marked `input_measured`.",
        "",
        "## 1. Geometry checks", "", *_table(geo), "",
        "## 2. Simulation", "",
        f"Solvers run: {', '.join(sim_sum and [k for k, v in sim_sum.items() if isinstance(v, dict)]) or 'none'}"
        + (f"; skipped (not installed): {', '.join(skipped)}" if skipped else ""), "",
        "```json", json.dumps(sim_sum, indent=2), "```", "",
        *_table(simc), "",
        "![polar](polar.png)", "",
        "## 3. Prototype constraints", "",
        "Unknown = the limit is not decided yet (see `config/prototype_constraints.yaml`).", "",
        *_table(conc), "",
        "## 4. Files", "",
        *[f"- `{Path(p).name}`" for p in files.values()],
        *[f"- `{p.name}`" for p in sorted(out.glob('polar_*.csv'))], "",
    ]
    (out / "report.md").write_text("\n".join(lines), encoding="utf-8")
    return "\n".join(lines)


def update_log(cfg, geo, simc, conc, sim_sum, out: Path):
    allc = geo + simc + conc
    s = summarize(allc)
    fails = [f"  - FAIL: {c.name}: expected {_fmt(c.expected)}, got {_fmt(c.actual)} {c.unit}. {c.note}".rstrip()
             for c in allc if c.status == "fail"]
    unknown = [c.name for c in allc if c.status == "unknown"]
    key = {k: v for k, v in sim_sum.items() if isinstance(v, dict)}
    auto = "\n".join([
        f"<!-- auto:{cfg['id']} start -->",
        f"- Run: {datetime.now(timezone.utc):%Y-%m-%d %H:%M UTC}, config `{cfg['id']}.yaml`, "
        f"parent `{cfg.get('parent') or '—'}`, status `{cfg['status']}`",
        f"- Changed: {cfg['changes']}",
        f"- Checks: {s['pass']} pass, {s['fail']} fail, {s['unknown']} unknown "
        f"([report](../results/{cfg['id']}/report.md))",
        f"- Numbers (simulation, Re {sim_sum.get('Re', '—')}): "
        + "; ".join(f"{k}: CLmax {v['cl_max']}, CDmin {v['cd_min']}, L/Dmax {v['ld_max']}" for k, v in key.items()),
        *(fails or ["  - no failed checks"]),
        *([f"  - unknown (limits not set): {', '.join(unknown)}"] if unknown else []),
        f"<!-- auto:{cfg['id']} end -->",
    ])
    text = LOG.read_text(encoding="utf-8") if LOG.exists() else "# Design iteration log\n"
    pat = re.compile(rf"<!-- auto:{cfg['id']} start -->.*?<!-- auto:{cfg['id']} end -->", re.S)
    if pat.search(text):
        text = pat.sub(lambda _: auto, text)
    else:
        text += "\n".join([
            "", f"## {cfg['id']}", "", auto, "",
            "- What failed / what the loop missed: TODO",
            "- Fix: TODO",
            "- Next config: TODO", "",
        ])
    LOG.write_text(text, encoding="utf-8")


def _jsonable(o):
    if isinstance(o, np.ndarray):
        return o.tolist()
    if isinstance(o, (np.floating, np.integer, np.bool_)):
        return o.item()
    if isinstance(o, Path):
        return str(o.relative_to(ROOT)) if o.is_absolute() and ROOT in o.parents else str(o)
    raise TypeError(type(o))


# ----------------------------------------------------------------------------- commands

def run(path: str, skip_sim: bool = False) -> int:
    cfg = load_iteration(path)
    plugin = parts.get(cfg["part_type"])
    out = ROOT / "results" / cfg["id"]
    out.mkdir(parents=True, exist_ok=True)

    print(f"[1/5] build CAD      {cfg['id']}")
    geom = plugin.build(cfg["params"])
    files = plugin.export(geom, out, cfg["id"])
    print("[2/5] geometry checks")
    geo = plugin.checks(cfg["params"], geom)
    simc, sim_sum, skipped = [], {}, []
    if not skip_sim and "sim" in cfg:
        print("[3/5] simulation")
        sim = plugin.simulate(cfg["params"], geom, cfg["sim"], cfg.get("flight", {}), out)
        simc, sim_sum, skipped = plugin.sim_checks(cfg["params"], sim, cfg["sim"]), plugin.sim_summary(sim), sim["skipped"]
    print("[4/5] constraints")
    values = plugin.constraint_values(cfg["params"], geom)
    conc = constraint_checks(cfg, values, load_constraints(), plugin)
    print("[5/5] report + LOG")
    write_report(cfg, out, geo, simc, conc, sim_sum, values, files, skipped)
    update_log(cfg, geo, simc, conc, sim_sum, out)
    (out / "results.json").write_text(json.dumps({
        "id": cfg["id"], "status": cfg["status"], "constraint_values": values, "sim_summary": sim_sum,
        "checks": [c.row() for c in geo + simc + conc]}, indent=2, default=_jsonable))
    s = summarize(geo + simc + conc)
    print(f"[done] {s['pass']} pass, {s['fail']} fail, {s['unknown']} unknown -> {out.relative_to(ROOT)}/report.md")
    for c in geo + simc + conc:
        if c.status == "fail":
            print(f"   FAIL {c.name}: expected {_fmt(c.expected)} got {_fmt(c.actual)} {c.unit}")
    return 1 if s["fail"] else 0


def new(path: str, new_id: str | None = None) -> Path:
    src = Path(path).resolve()
    cfg = load_iteration(src)
    base, n = cfg["id"].rsplit("_v", 1)
    new_id = new_id or f"{base}_v{int(n) + 1:03d}"
    dst = src.with_name(f"{new_id}.yaml")
    if dst.exists():
        raise FileExistsError(dst)
    text = src.read_text(encoding="utf-8")
    text = re.sub(r"^id:.*$", f"id: {new_id}", text, count=1, flags=re.M)
    text = re.sub(r"^parent:.*$", f"parent: {cfg['id']}", text, count=1, flags=re.M)
    text = re.sub(r"^changes:.*$", 'changes: "TODO: say what changed and why"', text, count=1, flags=re.M)
    dst.write_text(text, encoding="utf-8")
    print(f"[new] {dst.relative_to(ROOT)} (edit params + changes, then run it)")
    return dst


def list_iterations():
    for p in sorted((ROOT / "designs").glob("*/*.yaml")):
        cfg = yaml.safe_load(p.read_text(encoding="utf-8"))
        res = ROOT / "results" / cfg["id"] / "results.json"
        state = "not run"
        if res.exists():
            r = json.loads(res.read_text())
            st = [c["status"] for c in r["checks"]]
            state = f"{st.count('pass')} pass / {st.count('fail')} fail / {st.count('unknown')} unknown"
        print(f"{cfg['id']:<22} {cfg['part_type']:<18} parent={cfg.get('parent') or '—':<16} {state}")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] not in ("run", "new", "list"):
        print(__doc__)
        return 2
    cmd, rest = argv[0], argv[1:]
    if cmd == "run":
        return run(rest[0], skip_sim="--skip-sim" in rest)
    if cmd == "new":
        new(rest[0], rest[1] if len(rest) > 1 else None)
        return 0
    list_iterations()
    return 0
