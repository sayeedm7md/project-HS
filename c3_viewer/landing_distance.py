"""Reruns the stored random missions of a design (C3 unless named: python landing_distance.py C4) and measures how far from the pad centre each one ends.
The simulator calls a mission completed when it reaches the ground after the return leg; it does not test the distance itself."""
import csv, json, math, sys
from pathlib import Path
import numpy as np
K = sys.argv[1] if len(sys.argv) > 1 else "C3"; HERE = Path(__file__).resolve().parent; FS = HERE.parent / "flight_sim"; sys.path.insert(0, str(FS))
import trials as TR
g = np.array(json.load(open(FS / f"gains/{K}.json"))["gains"]); done = []; missed = []; wrong = 0; T = list(csv.DictReader(open(FS / f"results/{K}_trials.csv")))
for t in T:
    m, L = TR.random_trial(K, int(float(t["seed"])), g, log=True); wrong += str(m["completed"]) != t["completed"]
    if m["completed"]: done.append(math.hypot(L[-1, 1], L[-1, 2])); missed += [dict(seed=int(float(t["seed"])), distance_m=round(done[-1], 2), counted_as_full=t["full"] == "True")] if done[-1] > 1.5 else []
d = np.sort(done); out = dict(missions=len(T), reached_ground=len(d), results_that_differ_from_table=wrong, median_m=round(float(np.median(d)), 2), p95_m=round(float(np.percentile(d, 95)), 2), worst_m=round(float(d[-1]), 2), within_pad_1_5m=int((d <= 1.5).sum()), missed_pad=missed); c = np.load(FS / f"logs/{K}_calm_jsbsim.npz")["log"]; out["still_air_m"] = round(math.hypot(c[-1, 1], c[-1, 2]), 3)
json.dump(out, open(HERE / ("landing_distance.json" if K == "C3" else f"landing_distance_{K}.json"), "w"), indent=1); print(out)
