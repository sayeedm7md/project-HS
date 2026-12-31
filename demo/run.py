"""Flight tests of D1. Usage: python run.py tune ROUNDS | gates | random FIRST COUNT | steps       Results: demo/results, demo/gains"""
import csv, json, math, sys, time
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import virtual as W
from virtual import TR, HERE, M
import tune as U, gates as GT, mission as X
GT.HERE = HERE; GT.LIMIT_A["EDF64"] = W.Q.PACK_A          # the pack is weaker than the fan (50 A)
GT.STRESS[:] = [(n.replace("10 mm", "5 mm"), {k: (v / 2 if k == "dcg" else v) for k, v in o.items()}) for n, o in GT.STRESS]
KEY, DEV = "D1", list(range(24))
def dump(o, f): json.dump(o, open(HERE / f"results/{f}.json", "w"), indent=1, default=lambda x: x.item())
def gains(): return np.array(json.load(open(HERE / f"gains/{KEY}.json"))["gains"])
def cost(g):
    """The original tuning cost, plus a charge for calm-air current above the pack limit."""
    g = np.array(g); return U.total(KEY, g, DEV) + 0.3 * max(TR.calm(KEY, g, dt=0.008, every=3)[0]["max_current_A"] - W.Q.PACK_A + 0.5, 0)
def one(a): return TR.random_trial(a[0], a[1], np.array(a[2]))
def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; a = p + z * z / (2 * n); b = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)); return [round((a - b) / d, 3), round((a + b) / d, 3)]

def tune(rounds, pop=15):
    """Random search in parallel. Starts from C4's controller."""
    f = HERE / f"gains/{KEY}.json"; old = json.load(open(f)) if f.exists() else None; done = old["evaluations"] if old else 0; rng = np.random.default_rng(31 + done)
    g = np.array(old["gains"]) if old else np.array(json.load(open(HERE.parent / "flight_sim/gains/C4.json"))["gains"]); sig = 0.15 if old else 0.25
    with ProcessPoolExecutor(pop) as ex:
        best = list(ex.map(cost, [list(g)]))[0]; first = old["start_cost"] if old else best; print("start", round(best, 3), flush=True)
        for i in range(rounds):
            Q = []
            for j in range(pop):
                q = g * np.exp(sig * (0.4 + 1.2 * j / pop) * rng.standard_normal(len(g)) * (rng.random(len(g)) < 0.35)); q[12] = min(q[12], 2.0); q[19] = min(q[19], 2.0); Q.append(q)
            c = list(ex.map(cost, [list(q) for q in Q])); k = int(np.argmin(c))
            if c[k] < best: best, g = c[k], Q[k]
            else: sig = max(sig * 0.85, 0.06)
            json.dump(dict(entry=KEY, evaluations=done + (i + 1) * pop, start_cost=first, cost=best, gains=[float(x) for x in g]), open(f, "w"), indent=1); print(i, round(best, 3), round(sig, 3), flush=True)

def summary(R):
    n = len(R); out = dict(of=n)
    for q in ("completed", "safe", "full"): k = sum(x[q] for x in R); out[q] = dict(count=k, rate=round(k / n, 3), wilson95=wilson(k, n))
    d = [x for x in R if x["completed"]]; q = lambda k, p: round(float(np.percentile([x[k] for x in d], p)), 3)
    out["why_not_full"] = dict(did_not_land=n - len(d), energy_below_20pct=sum(x["reserve"] < 0.2 for x in d), hover_radius_over_3m=sum(not x["hover_radius_m"] <= 3 for x in d), hover_height_over_1m=sum(not x["hover_height_m"] <= 1 for x in d),
        height_change_over_30m=sum(x["height_dev_m"] > 30 for x in d), touchdown_side_over_1=sum(x["touch_side_m_s"] > 1 for x in d), touchdown_down_over_1p5=sum(x["touch_down_m_s"] > 1.5 for x in d))
    for lo, hi in ((0, 3), (3, 5), (5, 8)): b = [x for x in R if lo <= x["wind_m_s"] < hi]; out[f"wind_{lo}_{hi}"] = dict(of=len(b), completed=sum(x["completed"] for x in b), full=sum(x["full"] for x in b))
    if d: out["median"] = {k: q(k, 50) for k in ("reserve", "hover_radius_m", "height_dev_m", "min_thrust_ratio", "max_current_A")}
    return out

if __name__ == "__main__":
    t0 = time.time(); what = sys.argv[1]; (HERE / "results").mkdir(exist_ok=True); (HERE / "gains").mkdir(exist_ok=True); (HERE / "logs").mkdir(exist_ok=True)
    if what == "tune": tune(int(sys.argv[2]))
    if what == "gates": GT.main(KEY, 1, 0)                          # the random part is flown by "random"
    if what == "steps":
        sys.argv = ["f6_steps.py", KEY]; import f6_steps            # peak current and vane use at 3 time steps
    if what == "random":
        a, n = int(sys.argv[2]), int(sys.argv[3]); g = [float(x) for x in gains()]; g4 = json.load(open(HERE.parent / "flight_sim/gains/C4.json"))["gains"]; out = {}
        with ProcessPoolExecutor(15) as ex:
            for k, q in ((KEY, g), ("C4", g4)):
                R = list(ex.map(one, [(k, s, q) for s in range(a, a + n)], chunksize=4)); out[k] = summary(R); print(k, json.dumps(out[k]), flush=True)
                with open(HERE / f"results/{k}_random_{a}.csv", "w", newline="") as fh:
                    w = csv.DictWriter(fh, R[0], lineterminator="\n"); w.writeheader(); w.writerows([{i: GT.r(v, 4) for i, v in x.items()} for x in R])
        dump(out, f"random_{a}")
    print(round(time.time() - t0), "s")
