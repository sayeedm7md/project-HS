import json, numpy as np
from scipy.stats import binomtest
ok = lambda x: bool(x["full"] and not x["fell"])
for b, ks in (("A11nw", ("15br", "25a", "25aw", "75br", "75bwr")), ("Bsw", ("35br", "35bwr", "25a", "25aw", "75br", "75bwr", "noside", "0a_Bs_old", "0a_A11nw", "0a_0.7", "0a_1.3"))):
    C = json.load(open(f"results/wing_{b}_C_200_120.json"))
    for k in ks:
        R = json.load(open(f"results/tail_{b}_{k}.json")); assert [x["seed"] for x in R] == [x["seed"] for x in C]
        for nm, f in (("landed", lambda x: bool(x["completed"])), ("full+standing", ok)):
            w = sum(f(x) and not f(y) for x, y in zip(R, C)); l = sum(f(y) and not f(x) for x, y in zip(R, C)); print(b, k, nm, sum(map(f, R)), "of 120, was", sum(map(f, C)), "won", w, "lost", l, "p %.4f" % (binomtest(min(w, l), w + l).pvalue if w + l else 1))
        if b == "Bsw": print("   lost by wind 0-2,2-4,4-6,6-8:", [sum(a <= x["wind_m_s"] < a + 2 and not x["completed"] for x in R) for a in (0, 2, 4, 6)])
