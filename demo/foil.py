"""Wing data for the small chord. MH 45 section from NeuralFoil at C4's and the demo's Reynolds number; writes foil.json.

C4's own numbers (clmax, cd0) stay as they are. The demo gets C4's numbers changed by the ratio between the 2 Reynolds numbers."""
import json, sys
from pathlib import Path
import numpy as np, neuralfoil as nf, aerosandbox as asb
HERE = Path(__file__).resolve().parent; NU = 1.75e-5
C4_CLMAX, C4_CD0 = 1.0004, 0.01282                       # flight_sim/designs.py, entry C4
a = np.linspace(-6, 14, 81); af = asb.Airfoil("mh45")
def section(Re):
    r = nf.get_aero_from_airfoil(af, a, Re, model_size="xlarge"); cl, cd = np.ravel(r["CL"]), np.ravel(r["CD"]); k = int(np.argmax(cl))
    return dict(Re=Re, clmax=float(cl[k]), cd_at_06=float(np.interp(0.6, cl[:k], cd[:k])), confidence=float(np.ravel(r["analysis_confidence"])[20:k].min()))
mean = 0.111; full, demo = section(25.0 * mean / NU), section(23.0 * mean / 2 / NU)
used = dict(clmax=round(C4_CLMAX * min(demo["clmax"] / full["clmax"], 1.0), 4), cd0=round(C4_CD0 * demo["cd_at_06"] / full["cd_at_06"], 5))
out = dict(section="MH 45", source="NeuralFoil xlarge, smooth surface, Ncrit 9; not a measurement", C4=full, demo=demo, sweep=[section(x) for x in (5e4, 6e4, 8e4, 1e5)], used=used)
json.dump(out, open(HERE / "foil.json", "w"), indent=1); print(json.dumps(out, indent=1))
