"""Full mission with JSBSim as the equations of motion (6 degrees of freedom, WGS-84 gravity, rotating earth).

JSBSim integrates the motion. Forces come from model.total() and commands from mission.control(), the same compiled
functions the fast code uses. Comparing both runs checks the fast integrator that does the random trials.
"""
import math, os, tempfile
from pathlib import Path
import numpy as np, jsbsim
import model as M, mission as X

XML = """<?xml version="1.0"?><fdm_config name="ts" version="2.0" release="BETA">
<metrics><wingarea unit="M2">{S}</wingarea><wingspan unit="M">{b}</wingspan><chord unit="M">{c}</chord>
<location name="AERORP" unit="M"><x>0</x><y>0</y><z>0</z></location><location name="EYEPOINT" unit="M"><x>0</x><y>0</y><z>0</z></location>
<location name="VRP" unit="M"><x>0</x><y>0</y><z>0</z></location></metrics>
<mass_balance><ixx unit="KG*M2">{ixx}</ixx><iyy unit="KG*M2">{iyy}</iyy><izz unit="KG*M2">{izz}</izz><emptywt unit="KG">{m}</emptywt>
<location name="CG" unit="M"><x>0</x><y>0</y><z>0</z></location></mass_balance><ground_reactions/><propulsion/>
<flight_control name="f">{props}</flight_control><aerodynamics>{ax}</aerodynamics></fdm_config>"""
N2LB, NM2FT, FT = 0.2248089431, 0.7375621493, 0.3048
NAMES = ("X", "Y", "Z", "ROLL", "PITCH", "YAW")

def setup(p, dt):
    root = Path(tempfile.mkdtemp()); (root / "aircraft/ts").mkdir(parents=True)
    ax = "".join(f'<axis name="{n}"><function name="aero/ext/{n}"><property>ext/{n}</property></function></axis>' for n in NAMES)
    props = "".join(f'<property value="0">ext/{n}</property>' for n in NAMES)
    (root / "aircraft/ts/ts.xml").write_text(XML.format(S=p.S, b=p.span, c=p.mac, ixx=p.ixx, iyy=p.iyy, izz=p.izz, m=p.m, ax=ax, props=props))
    f = jsbsim.FGFDMExec(str(root)); f.set_debug_level(0); f.load_model("ts"); f.set_dt(dt)
    f["simulation/integrator/rate/rotational"] = 3
    return f

LAT0 = math.radians(33.3)      # central Iraq, used only for gravity and earth rotation
def fly(p, pn, tab, g, vc, dt, tend, wind=lambda t: np.zeros(3), nn=np.zeros(1), every=5):
    s, c = X.init_state(p, 0); f = setup(p, dt)
    for k, v in {"lat-geod-rad": LAT0, "long-gc-rad": 0, "h-sl-ft": 0.0, "psi-true-rad": 0, "theta-rad": math.pi / 2, "phi-rad": 0, "u-fps": 0, "v-fps": 0, "w-fps": 0,
                 "p-rad_sec": 0, "q-rad_sec": 0, "r-rad_sec": 0}.items(): f["ic/" + k] = v
    f.run_ic(); pr = f.get_propagate(); a, e2 = 6378137.0, 6.69437999014e-3; sl = math.sin(LAT0)
    RN = a * (1 - e2) / (1 - e2 * sl * sl) ** 1.5; RE = a / math.sqrt(1 - e2 * sl * sl) * math.cos(LAT0); h0 = f["position/geod-alt-ft"]
    n = int(tend / dt); cd = max(int(round(0.008 / dt)), 1); log = np.zeros((n // every + 2, X.LOG)); k = 0; cmd = np.zeros(4)
    tmax, I, Vb, pw, th, ur = 1e3, 0.0, 0.0, 0.0, 0.0, 0.0; e = np.zeros(3)
    def read():
        s[0] = (f["position/lat-geod-rad"] - LAT0) * RN; s[1] = f["position/long-gc-rad"] * RE; s[2] = -(f["position/geod-alt-ft"] - h0) * FT
        B = np.asarray(pr.get_Tl2b()).T; q = np.zeros(4)                       # body -> world
        tr = np.trace(B); w = [tr, B[0, 0], B[1, 1], B[2, 2]]; i = int(np.argmax(w))
        if i == 0: q[0] = math.sqrt(1 + tr) / 2; q[1:] = np.array([B[2, 1] - B[1, 2], B[0, 2] - B[2, 0], B[1, 0] - B[0, 1]]) / (4 * q[0])
        else:
            i -= 1; j, l = (i + 1) % 3, (i + 2) % 3; r = math.sqrt(1 + B[i, i] - B[j, j] - B[l, l]); q[i + 1] = r / 2
            q[0] = (B[l, j] - B[j, l]) / (2 * r); q[j + 1] = (B[j, i] + B[i, j]) / (2 * r); q[l + 1] = (B[l, i] + B[i, l]) / (2 * r)
        s[3:7] = q; s[7:10] = np.asarray(pr.get_uvw()).ravel() * FT
        s[10:13] = f["velocities/p-rad_sec"], f["velocities/q-rad_sec"], f["velocities/r-rad_sec"]
    for i in range(n):
        t = i * dt; read(); w = wind(t); R = M.rot(s[3:7]); va = s[7:10] - R.T @ w
        if i % cd == 0:
            T, uy, uz, urc, th, e, ur = X.control(pn, tab, g, s, c, va, t, cd * dt, vc, tmax, 0.0, nn); cmd[:] = T, uy, uz, urc
        tmax, I, Vb, pw = M.actuators(p, s, cmd, va[0], dt)
        if i % every == 0: X.fill(p, log[k], t, s, c, cmd, va, w, th, e, ur, tmax, I, Vb, pw, R); k += 1
        F, Mo = M.total(p, va, s[10:13].copy(), s[13], s[14], s[15], s[16])
        for n_, v in zip(NAMES, (F[0] * N2LB, F[1] * N2LB, F[2] * N2LB, Mo[0] * NM2FT, Mo[1] * NM2FT, Mo[2] * NM2FT)): f["ext/" + n_] = v
        f.run()
        if c[0] == X.DONE or s[2] > 0.5: break
    read(); R = M.rot(s[3:7]); X.fill(p, log[k], t, s, c, cmd, s[7:10] - R.T @ w, w, th, e, ur, tmax, I, Vb, pw, R)
    return log[:k + 1], s, c
