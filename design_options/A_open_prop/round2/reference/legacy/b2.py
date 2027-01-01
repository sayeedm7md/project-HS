"""B's two worst cases on the new layouts: real side push 1.43 x what the controller expects, and thrust 10% low. Development seeds 200-319."""
import json, time
from concurrent.futures import ProcessPoolExecutor
import b1 as B
if __name__ == "__main__":
    t = time.time(); out = {}
    with ProcessPoolExecutor(9) as ex:
        for name, ks, x in (("push1.43", 1.43, {}), ("push1.2", 1.2, {}), ("thrust0.9", 1.0, {"!thrust": 0.9})):
            for k in ("B:base", "B:top50", "B:top50nc", "B:top75", "B:top75nc"):
                r = list(ex.map(B.job, [(k, s, B.G, ks, x) for s in range(200, 320)], chunksize=2))
                out[f"{name} {k}"] = o = dict(landed=sum(bool(q["completed"]) for q in r), full=sum(bool(q["full"]) for q in r)); print(name, k, o, round(time.time() - t), "s", flush=True)
    json.dump(out, open("results/b2_stress.json", "w"), indent=1)
