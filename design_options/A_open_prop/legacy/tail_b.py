"""Aft wing with the c.g. following it (packs really moved, not wished): with and without winglets."""
import sys, json, time
import numpy as np
from concurrent.futures import ProcessPoolExecutor
import options_study as O, trials as TR, tail_study as T
NEW = {}
for b in ("A11nw", "Bsw"):
    for s in (0, 15, 35, 50, 75):
        for c, x in (("b", {}), ("bw", T.WL)):
            k = f"{b}:{s}{c}r"; e = dict(O.OPT[b], wshift=O.OPT[b]["wshift"] + s / 1e3, **x); e["key"] = k; NEW[k] = e
O.OPT.update(NEW); TR.BY.update(NEW)
if __name__ == "__main__":
    if sys.argv[1] == "static":
        for k in NEW:
            r = T.static(k); print(k, {q: round(r[q], 3) for q in ("mass_g", "gap_mm", "gap_chords", "xcg_mm", "margin_pct", "front_pack", "rear_pack", "pitch_stiff", "yaw_stiff", "cruise_W", "cruise_vane", "trans_0", "trans_acc2", "hover_back8", "hover_belly8", "hover_side8")})
    else:
        t0 = time.time()
        with ProcessPoolExecutor(3) as ex:
            for kk in sys.argv[2:]:
                k, _, gn = kk.partition("/"); g = T.gsnap(gn or k.split(":")[0])
                r = list(ex.map(T.job, [(k, s, g, 1.0, {"sn": 1.0}) for s in range(200, 320)], chunksize=4)); dn = [x for x in r if x["completed"]]
                print(kk, dict(down=len(dn), full_standing=int(sum(x["full"] and not x["fell"] for x in r)), fell=int(sum(x["fell"] for x in r)), hdev=float(np.median([x["height_dev_m"] for x in dn])) if dn else None), round(time.time() - t0), "s", flush=True)
                json.dump(r, open("results/tail_" + kk.replace(":", "_").replace("/", "_") + ".json", "w"), default=float)
