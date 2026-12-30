"""AI-assisted control: a 12-neuron network adds at most 20% of vane travel to the tuned PID.
Trained by evolution strategy on development seeds 100-899 only; contest seeds 1000-1199 are never touched.
Usage: python train_ai.py KEY generations  -> gains/KEY_ai.json"""
import json, sys, time
from multiprocessing import Pool
from pathlib import Path
import numpy as np
import trials as TR
from gates import gains
from tune import cost_one

def evaluate(a):
    key, g, w, seeds = a
    return float(np.mean([cost_one(TR.random_trial(key, s, g, w, dt=0.008), False) for s in seeds]))

if __name__ == "__main__":
    key, gen = sys.argv[1], int(sys.argv[2]); g = gains(key); rng = np.random.default_rng(11)
    n = 156; w = np.zeros(n); w[:132] = 0.3 * rng.standard_normal(132)      # output layer zero: starts exactly as the PID
    val = list(range(900, 940)); hist = []; best = None; m = np.zeros(n); t0 = time.time()
    with Pool(4) as pool:
        def valid(w): return float(np.mean(pool.map(evaluate, [(key, g, w, val[i::4]) for i in range(4)])))
        base = valid(np.zeros(1)); best = (base, w.copy()); print("PID on validation seeds", base, flush=True)
        for k in range(gen):
            seeds = [int(x) for x in rng.integers(100, 900, 6)]; E = rng.standard_normal((10, n)); sg = 0.10
            r = np.array(pool.map(evaluate, [(key, g, w + s * sg * e, seeds) for e in E for s in (1, -1)])).reshape(10, 2)
            d = r[:, 0] - r[:, 1]; d = np.clip(d / (np.std(d) + 1e-6), -2, 2); grad = (d @ E) / 10
            m = 0.7 * m + 0.3 * grad; w = w - 0.10 * m
            if k % 5 == 4:
                v = valid(w); hist.append([k + 1, v]); print(k + 1, v, round(time.time() - t0), "s", flush=True)
                if v < best[0]: best = (v, w.copy())
    json.dump(dict(entry=key, pid_validation_cost=base, ai_validation_cost=best[0], history=hist, weights=[round(float(x), 5) for x in best[1]]), open(Path(__file__).parent / f"gains/{key}_ai.json", "w"))
