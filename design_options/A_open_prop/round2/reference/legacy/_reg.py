import json,numpy as np,trials as T
for k in ("C4","C5"):
    g=np.array(json.load(open(f"gains/{k}.json"))["gains"]); m=T.calm(k,g)[0]; r=T.random_trial(k,7000,g)
    print(k,repr(m["energy_Wh"]),repr(m["height_dev_m"]),repr(r["energy_Wh"]),repr(r["hover_radius_m"]))
