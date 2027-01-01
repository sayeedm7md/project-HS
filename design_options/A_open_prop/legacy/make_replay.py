"""Chooses the missions to show and builds replay/flight_replay.html. Usage: python make_replay.py KEY [KEY...]
Shown: the calm mission (JSBSim), the windiest random mission that met every limit, a failed one, and every other entry in calm air."""
import csv, json, math, sys
from pathlib import Path
import numpy as np
import trials as TR, build_replay as BR
from gates import gains
HERE = Path(__file__).resolve().parent; KEYS = [e["key"] for e in TR.D.ENTRIES]
R = {k: json.load(open(HERE / f"results/{k}_gates.json")) for k in KEYS}
def windy(seed): L = TR.random_trial(K, seed, g, log=True)[1]; _, ws, wd, *_ = TR.sample(seed); return L, (ws * math.cos(wd), ws * math.sin(wd)), ws
def calmrun(k): return np.load(HERE / f"logs/{k}_calm_jsbsim.npz")["log"]
def name(k): return f"{k}, {TR.BY[k]['name'][0].lower() + TR.BY[k]['name'][1:]}"
def gate(k): f = [q for q, v in R[k]["gates"].items() if not v]; return "It passes all 9 flight gates." if not f else "It fails " + ", ".join(f) + "."
def outcome(k):
    m = R[k]["mission"]
    return f"{'Lands at the pad' if m['completed'] else 'Control is lost and the mission ends early'}. {gate(k)}"
runs = []
for K in sys.argv[1:]:
    g = gains(K); T = list(csv.DictReader(open(HERE / f"results/{K}_trials.csv")))
    runs.append((f"Entry {name(K)}: still air", K, f"JSBSim run at 0.0005 s. {outcome(K)}", calmrun(K), (0, 0)))
    full = [t for t in T if t["full"] == "True"]; land = [t for t in T if t["completed"] == "True"]; lost = [t for t in T if t["completed"] != "True"]
    if full or land:
        t = max(full or land, key=lambda t: float(t["wind_m_s"])); s = int(float(t["seed"])); L, w, ws = windy(s)
        runs.append((f"Entry {K}: {ws:.1f} m/s wind, {'every limit met' if full else 'landed'}", K, f"Random mission {s}: wind, turbulence, a 3 m/s gust in the hover and hardware that differs from the plan. {'The windiest of the ' + str(len(full)) + ' missions that met every limit.' if full else 'No random mission met every limit; this is the windiest that landed.'}", L, w))
    if lost:
        t = lost[len(lost) // 2]; s = int(float(t["seed"])); L, w, ws = windy(s)
        runs.append((f"Entry {K}: a failed mission, {ws:.1f} m/s wind", K, f"Random mission {s}, 1 of {len(lost)} in 200 that did not land at the pad. The replay stops where the simulation stopped.", L, w))
for k in KEYS:
    if k not in sys.argv[1:]: runs.append((f"Entry {name(k)}: still air", k, f"JSBSim run at 0.0005 s. {outcome(k)}", calmrun(k), (0, 0)))
S = list(csv.DictReader(open(HERE / "results/scores.csv")))
def f(x, d): return "no data" if x in ("", "None") else f"{float(x):.{d}f}"
rows = []
for s in S:
    r = R[s["entry"]]; ok = r["mission"]["completed"]
    rows.append([name(s["entry"]), f(s["thrust_to_weight"], 2) if ok else "no data", f"{100 * float(s['reserve']):.0f}%" if ok else "no data", r["random_completed"]["count"], r["random_full"]["count"], s["gates_failed"], s["total"]])
BR.build(runs, dict(head=["Entry", "Lowest thrust to weight (needs 1.25)", "Energy reserve (needs 20%)", "Landed, of 200", "Met every limit, of 200", "Gates failed", "Score"], rows=rows,
    foot="Random missions use the same 200 cases for every entry, with wind up to 8 m/s. Sensors are perfect in the simulation. Standards: docs/sim_standards.md."), HERE / "replay/flight_replay.html")
