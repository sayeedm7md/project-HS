"""PID against PID plus network on the same unseen missions (seeds 1000-1199) and the same fixed tests.
Usage: python compare_ai.py KEY  -> results/KEY_ai.json, results/KEY_ai_trials.csv"""
import csv, json, math, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
import trials as TR
from gates import gains, hover_test, step_test, STRESS, r
HERE = Path(__file__).resolve().parent
KEY = sys.argv[1]; G = gains(KEY); AI = json.load(open(HERE / f"gains/{KEY}_ai.json")); W = np.array(AI["weights"])

def one(a): seed, on = a; return TR.random_trial(KEY, seed, G, W if on else TR.NONN)
def mcnemar(b, c):
    """Exact two-sided test on the missions where only one controller succeeded."""
    n = b + c; return 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)

if __name__ == "__main__":
    S = range(1000, 1200)
    with Pool(4) as p: X = p.map(one, [(s, on) for on in (0, 1) for s in S], chunksize=10)
    P, A = X[:200], X[200:]; out = dict(entry=KEY, pid_validation_cost=AI["pid_validation_cost"], ai_validation_cost=AI["ai_validation_cost"], weights=len(W), limit="20% of vane travel")
    for q in ("completed", "safe", "full"):
        b = sum(x[q] and not y[q] for x, y in zip(P, A)); c = sum(y[q] and not x[q] for x, y in zip(P, A))
        out[q] = dict(pid=sum(x[q] for x in P), ai=sum(x[q] for x in A), only_pid=b, only_ai=c, mcnemar_p=r(mcnemar(b, c), 4))
    rng = np.random.default_rng(3)
    for q in ("hover_radius_m", "hover_height_m", "height_dev_m", "energy_Wh", "touch_side_m_s"):
        d = np.array([(x[q], y[q]) for x, y in zip(P, A) if x["completed"] and y["completed"]]); e = d[:, 1] - d[:, 0]; bs = np.median(e[rng.integers(0, len(e), (4000, len(e)))], axis=1)
        out[q] = dict(pairs=len(d), pid_median=r(np.median(d[:, 0])), ai_median=r(np.median(d[:, 1])), median_change=r(np.median(e), 4), ci95=[r(np.percentile(bs, 2.5), 4), r(np.percentile(bs, 97.5), 4)])
    for n, w in (("pid", TR.NONN), ("ai", W)):
        h = hover_test(KEY, G, w); st = step_test(KEY, G, w)[0]; bad = [t for t, o in STRESS if not TR.calm(KEY, G, over=o, nn=w)[0]["safe"]]
        out["fixed_" + n] = dict(F4=all(x["passed"] for x in h), worst_radius_m=max((x["radius_m"] or math.inf) for x in h), step=st, stress_not_safe=bad)
    json.dump(out, open(HERE / f"results/{KEY}_ai.json", "w"), indent=1)
    with open(HERE / f"results/{KEY}_ai_trials.csv", "w", newline="") as f: w = csv.DictWriter(f, A[0], lineterminator="\n"); w.writeheader(); w.writerows([{k: r(v, 4) for k, v in x.items()} for x in A])
    print(json.dumps(out, indent=1))
