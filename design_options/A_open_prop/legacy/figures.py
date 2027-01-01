"""Report-ready graphs from results/ and logs/. Usage: python figures.py KEY  (KEY is the entry shown in detail). Writes docs/figures/*.png at 300 dpi."""
import csv, json, math, sys
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import trials as TR
from gates import noseup
HERE = Path(__file__).resolve().parent; OUT = HERE.parent / "docs/figures"; OUT.mkdir(parents=True, exist_ok=True)
INK, INK2, GRID, BLUE, ORANGE, AQUA = "#191919", "#555555", "#e1e4e6", "#257de0", "#f47230", "#00b894"
plt.rcParams.update({"font.family": ["Liberation Sans"], "font.size": 9.5, "text.color": INK, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2, "axes.edgecolor": GRID, "axes.grid": True,
                     "grid.color": GRID, "grid.linewidth": .8, "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False, "axes.axisbelow": True, "xtick.major.size": 0, "ytick.major.size": 0, "lines.linewidth": 2, "lines.solid_capstyle": "round"})
NAME = {e["key"]: f"{e['key']}, {e['name'][0].lower() + e['name'][1:]}" for e in TR.D.ENTRIES}; KEYS = [e["key"] for e in TR.D.ENTRIES]
R = {k: json.load(open(HERE / f"results/{k}_gates.json")) for k in KEYS}
def b(x): return x == "True"
def rows(p): return [{k: (b(v) if v in ("True", "False") else float(v) if v else math.nan) for k, v in x.items()} for x in csv.DictReader(open(p))]
def save(f, n): f.savefig(OUT / f"{n}.png", dpi=300, bbox_inches="tight", facecolor="white"); plt.close(f); print(n)
def title(f, t, s, y=1.0): f.text(0.01, y, t, fontsize=12, fontweight="bold", va="bottom"); f.text(0.01, y - .008, s, fontsize=9.5, color=INK2, va="top")
def limit(ax, v, txt, axis="y", **k):
    (ax.axhline if axis == "y" else ax.axvline)(v, color=INK2, lw=1.5, ls=(0, (4, 2.7)), zorder=1.5)
    if axis == "y": ax.annotate(txt, (k.get("x", .99), v), xycoords=("axes fraction", "data"), ha="right", va=k.get("va", "bottom"), fontsize=8.5, color=INK2, xytext=(0, 2 if k.get("va", "bottom") == "bottom" else -3), textcoords="offset points")
    else: ax.annotate(txt, (v, 1.0), xycoords=("data", "axes fraction"), ha="center", va="bottom", fontsize=8.5, color=INK2, xytext=(0, 2), textcoords="offset points")

def mission(k):
    L = np.load(HERE / f"logs/{k}_calm_jsbsim.npz")["log"]; t = L[:, 0]
    f, A = plt.subplots(5, 1, figsize=(7.2, 8.6), sharex=True, gridspec_kw=dict(hspace=.42))
    P = [("Height, m", -L[:, 3]), ("Airspeed, m/s", L[:, 15]), ("Nose angle above horizon, deg", noseup(L)), ("Fan thrust, N", L[:, 11]), ("Largest vane or aileron command, % of full travel", 100 * L[:, 21])]
    ed = [(0, 0, "Climb"), (1, 0, "Outbound"), (2, None, "Hover 60 s"), (1, 1, "Return"), (3, None, "Landing")]
    for i, (n, y) in enumerate(P):
        A[i].plot(t, y, color=BLUE); A[i].set_title(n, loc="left", fontsize=9.5, color=INK, pad=4 if i else 16); A[i].set_ylim(min(0, np.nanmin(y) * 1.05), np.nanmax(y) * 1.12); A[i].margins(x=0)
        for p, l, nm in ed:
            q = t[(L[:, 16] == p) & ((L[:, 24] == l) if l is not None else True)]
            if len(q):
                if q[0] > 1: A[i].axvline(q[0], color="#b8bfc5", lw=1)
                if i == 0: A[i].annotate(nm, ((q[0] + q[-1]) / 2, 1.0), xycoords=("data", "axes fraction"), ha="center", va="bottom", fontsize=8.5, color=INK2, xytext=(0, 1), textcoords="offset points")
    A[0].title.set_position((0, 1)); A[0].set_title("Height, m", loc="left", fontsize=9.5, pad=18); limit(A[4], 100, "limit of the hardware"); A[4].set_xlabel("Time, s")
    title(f, f"Calm-air mission, entry {NAME[k]}", "JSBSim at 0.0005 s. Simulated, not measured.", .955); save(f, f"1_mission_{k}")

def entries():
    f, A = plt.subplots(1, 2, figsize=(7.6, 3.5), sharey=True, gridspec_kw=dict(wspace=.1)); y = np.arange(len(KEYS))[::-1]
    for ax, q, l, lt, sc, n in ((A[0], "min_thrust_ratio", 1.25, "limit 1.25", 1, "Lowest thrust to weight"), (A[1], "reserve", 20, "limit 20%", 100, "Energy reserve, % of usable")):
        for i, k in zip(y, KEYS):
            m = R[k]["mission"]
            if m["completed"]: v = m[q] * sc; ax.barh(i, v, height=.55, color=BLUE); ax.annotate(f"{v:.2f}" if sc == 1 else f"{v:.0f}", (v, i), xytext=(4, 0), textcoords="offset points", va="center", fontsize=9, bbox=dict(fc="white", ec="none", pad=.8))
            else: ax.annotate("mission not completed", (0, i), xytext=(4, 0), textcoords="offset points", va="center", fontsize=9, color=INK2)
        limit(ax, l, lt, "x"); ax.grid(axis="y", visible=False); ax.set_title(n, loc="left", fontsize=9.5, pad=17); ax.margins(x=.12)
    A[0].set_yticks(y, [NAME[k] for k in KEYS], color=INK); title(f, "Thrust and energy of the 7 entries in calm air", "Full mission in JSBSim. Left of the dashed line fails the limit.", 1.06); save(f, "2_entries")

def randoms():
    f, ax = plt.subplots(figsize=(7.2, 5.4)); y = np.arange(len(KEYS))[::-1]
    for j, (q, c, n) in enumerate((("completed", BLUE, "Landed at the pad"), ("safe", ORANGE, "and kept height, battery not empty"), ("full", AQUA, "and met every mission limit"))):
        v = np.array([R[k]["random_" + q]["count"] for k in KEYS]); w = np.array([R[k]["random_" + q]["wilson95"] for k in KEYS]) * 200; yy = y + .25 - .25 * j
        ax.hlines(yy, w[:, 0], w[:, 1], color=c, lw=2); ax.plot(v, yy, "o", ms=7, color=c, mec="white", mew=1.2, label=n)
        for a, d, e in zip(v, yy, w[:, 1]): ax.annotate(int(a), (e, d), xytext=(5, 0), textcoords="offset points", va="center", fontsize=8.5)
    ax.set_yticks(y, [NAME[k] for k in KEYS], color=INK); ax.set_xlim(-4, 212); ax.grid(axis="y", visible=False); ax.set_xlabel("Missions out of 200, with 95% Wilson interval"); ax.legend(loc="upper center", bbox_to_anchor=(.38, -.11), ncol=3, frameon=False, fontsize=9, handletextpad=.3)
    title(f, "Random missions with wind up to 8 m/s and uncertain hardware", "Same 200 unseen cases for every entry.", .97); save(f, "3_random")

def wind(k):
    X = rows(HERE / f"results/{k}_trials.csv"); W = np.array([x["wind_m_s"] for x in X]); f, A = plt.subplots(1, 2, figsize=(7.6, 3.3), gridspec_kw=dict(wspace=.28)); e = np.arange(0, 9, 2)
    for q, c, n in (("completed", BLUE, "Landed at the pad"), ("full", ORANGE, "Met every limit")):
        v = [100 * np.mean([x[q] for x, w in zip(X, W) if a <= w < a + 2]) for a in e[:-1]]; A[0].plot(e[:-1] + 1, v, "-o", color=c, ms=7, mec="white", mew=1.2, clip_on=False, label=n)
    A[0].set_ylim(0, 105); A[0].legend(loc="upper center", bbox_to_anchor=(.5, -.22), ncol=2, frameon=False, handletextpad=.4); A[0].set_xticks(e[:-1] + 1, [f"{a} to {a+2}" for a in e[:-1]]); A[0].set_xlabel("Mean wind at 6 m height, m/s"); A[0].set_title("Success rate, %", loc="left", fontsize=9.5)
    g = [x for x in X if x["completed"]]; A[1].plot([x["wind_m_s"] for x in g], [100 * x["reserve"] for x in g], "o", ms=5, color=BLUE, mec="white", mew=.6); limit(A[1], 20, "limit 20%"); A[1].set_title("Energy reserve on missions that landed, %", loc="left", fontsize=9.5); A[1].set_xlabel("Mean wind at 6 m height, m/s")
    title(f, f"Effect of wind, entry {NAME[k]}", "200 random missions, seeds 1000 to 1199.", 1.04); save(f, f"4_wind_{k}")

def stress(k):
    S = [dict(test="nothing changed", **{q: R[k]["mission_fast_code"][q] for q in ("completed", "safe", "reserve", "min_thrust_ratio")})] + R[k]["stress"]; y = np.arange(len(S))[::-1]
    f, A = plt.subplots(1, 2, figsize=(7.6, 3.6), sharey=True, gridspec_kw=dict(wspace=.1))
    for ax, q, l, lt, sc, n in ((A[0], "min_thrust_ratio", 1.25, "limit 1.25", 1, "Lowest thrust to weight"), (A[1], "reserve", 20, "limit 20%", 100, "Energy reserve, % of usable")):
        for i, s in zip(y, S):
            if s["completed"]: v = s[q] * sc; ax.barh(i, v, height=.55, color=BLUE); ax.annotate(f"{v:.2f}" if sc == 1 else f"{v:.0f}", (max(v, 0), i), xytext=(4, 0), textcoords="offset points", va="center", fontsize=9, bbox=dict(fc="white", ec="none", pad=.8))
            else: ax.annotate("mission not completed", (0, i), xytext=(4, 0), textcoords="offset points", va="center", fontsize=9, color=INK2)
        limit(ax, l, lt, "x"); ax.grid(axis="y", visible=False); ax.set_title(n, loc="left", fontsize=9.5, pad=17); ax.margins(x=.12)
    A[0].set_yticks(y, [s["test"].capitalize() if not s["test"].startswith("CG") else s["test"] for s in S], color=INK); title(f, f"One fault at a time in calm air, entry {NAME[k]}", "Each line changes one property and flies the full mission again.", 1.06); save(f, f"5_faults_{k}")

def hover(k):
    f, A = plt.subplots(1, 2, figsize=(7.6, 3.2), gridspec_kw=dict(wspace=.25)); H = R[k]["hover_wind"]; x = [h["wind_to_deg"] for h in H]
    A[0].bar(x, [h["radius_m"] or 0 for h in H], width=24, color=BLUE); limit(A[0], 3, "limit 3 m"); A[0].set_ylim(0, 3.5); A[0].set_xticks(x); A[0].grid(axis="x", visible=False); A[0].set_title("Largest drift in 60 s, m", loc="left", fontsize=9.5); A[0].set_xlabel("Direction the 5 m/s wind blows to, deg")
    z = np.load(HERE / f"logs/{k}_step.npz"); A[1].plot(z["t"], 10 * z["y"], color=BLUE); limit(A[1], 12, "overshoot limit 20%"); limit(A[1], 10, "demand 10 deg", va="top"); A[1].set_xlim(0, 3); A[1].set_ylim(0, 13); A[1].set_title("Lean angle after a 10 deg demand, deg", loc="left", fontsize=9.5); A[1].set_xlabel("Time, s")
    title(f, f"Hover control, entry {NAME[k]}", "Left: 5 m/s wind, turbulence and two 3 m/s gusts. Right: step test in hover.", 1.04); save(f, f"6_hover_{k}")

def ai(k):
    p = HERE / f"results/{k}_ai_trials.csv"
    if not p.exists(): return
    P, A_ = rows(HERE / f"results/{k}_trials.csv"), rows(p); J = json.load(open(HERE / f"results/{k}_ai.json")); f, A = plt.subplots(1, 2, figsize=(7.6, 3.5), gridspec_kw=dict(wspace=.3)); y = np.arange(3)[::-1]
    for j, (q, c, n) in enumerate((("pid", BLUE, "PID"), ("ai", ORANGE, "PID with AI"))):
        v = [J[m][q] for m in ("completed", "safe", "full")]; A[0].barh(y + .19 - .38 * j, v, height=.34, color=c, label=n); [A[0].annotate(a, (a, b_), xytext=(4, 0), textcoords="offset points", va="center", fontsize=9) for a, b_ in zip(v, y + .19 - .38 * j)]
    A[0].set_yticks(y, ["Landed", "Safe", "Every limit"], color=INK); A[0].set_xlim(0, 225); A[0].grid(axis="y", visible=False); A[0].set_title("Missions of 200", loc="left", fontsize=9.5); A[0].legend(loc="upper center", bbox_to_anchor=(.5, -.1), ncol=2, frameon=False)
    q = [(a["hover_radius_m"], c["hover_radius_m"]) for a, c in zip(P, A_) if a["completed"] and c["completed"]]; q = np.array(q); m = min(np.percentile(q, 99.5) * 1.1, q.max() * 1.05); A[1].plot([0, m], [0, m], color=INK2, lw=1.5, ls=(0, (4, 2.7))); A[1].plot(q[:, 0], q[:, 1], "o", ms=4.5, color=BLUE, mec="white", mew=.5); A[1].set_xlim(0, m); A[1].set_ylim(0, m)
    A[1].set_xlabel("PID, m"); A[1].set_title("Hover drift with AI, m (below the line: AI better)", loc="left", fontsize=9.5); title(f, f"PID against PID with AI, entry {NAME[k]}", "Same 200 unseen missions. The network may add at most 20% of vane travel.", 1.04); save(f, f"7_ai_{k}")

if __name__ == "__main__":
    k = sys.argv[1]; mission(k); entries(); randoms(); wind(k); stress(k); hover(k); ai(k)
