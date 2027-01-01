"""Paired comparison against the present aircraft (:C), same seeds."""
import json, math
from pathlib import Path
import numpy as np
from scipy.stats import binomtest
out = {}
for b in ("A11w", "A11nw", "Bsw"):
    R = lambda t: json.load(open(f"results/wing_{b}_{t}_200_120.json")); C = R("C"); full = lambda r: np.array([x["full"] and not x["fell"] for x in r]); c = full(C)
    for t in ("C", "T", "Td", "Thi", "T50", "C50", "T100", "C100"):
        if not Path(f"results/wing_{b}_{t}_200_120.json").exists(): continue
        r = R(t); assert [x["seed"] for x in r] == [x["seed"] for x in C]; f = full(r); dn = [x["completed"] for x in r]; w = int((f & ~c).sum()); l = int((c & ~f).sum()); both = [(x, y) for x, y in zip(r, C) if x["completed"] and y["completed"]]
        dm = lambda q: float(np.median([x[q] - y[q] for x, y in both])) if both else math.nan
        cr = [x for x in r if x["completed"]]
        o = out[f"{b}:{t}"] = dict(down=sum(dn), full=sum(x["full"] for x in r), full_and_standing=int(f.sum()), won=w, lost=l, p=binomtest(min(w, l), w + l).pvalue if w + l else 1.0, d_energy_Wh=dm("energy_Wh"), d_radius_m=dm("hover_radius_m"), med_reserve=float(np.median([x["reserve"] for x in cr])) if cr else math.nan,
            med_over_s=float(np.median([x["vane_over_limit_s"] for x in r])), not_down=[x["seed"] for x in r if not x["completed"]][:12],
            fails=dict(energy=sum(x["reserve"] < .2 for x in cr), radius=sum(not x["hover_radius_m"] <= 3 for x in cr), hheight=sum(not x["hover_height_m"] <= 1 for x in cr), height=sum(not x["height_dev_m"] <= 30 for x in cr), side=sum(x["touch_side_m_s"] > 1 for x in cr), down=sum(x["touch_down_m_s"] > 1.5 for x in cr), fell=sum(x["fell"] for x in cr)))
        print(f"{b}:{t}", {k: (round(v, 3) if isinstance(v, float) else v) for k, v in o.items()})
json.dump(out, open("results/wing_paired.json", "w"), indent=1)
