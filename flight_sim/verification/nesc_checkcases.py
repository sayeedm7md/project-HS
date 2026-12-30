"""JSBSim against NASA/TM-2015-218675 atmospheric check cases 1, 2, 3, 6, 7 (standard V1).

Usage: python nesc_checkcases.py <folder with the unzipped NASA Datasets>   (download links in README)
Each case is compared with every NASA simulation. For each variable:
  spread  = largest gap between any NASA simulation and the NASA median
  ours    = largest gap between JSBSim and the NASA median
  pass    = ours <= 2 x spread, or ours <= the small absolute floor listed in FLOOR
"""
import csv, glob, json, math, os, sys, tempfile
from pathlib import Path
import numpy as np, jsbsim

OUT = Path(__file__).resolve().parent
AC = """<?xml version="1.0"?><fdm_config name="{n}" version="2.0" release="BETA">
<metrics><wingarea unit="FT2">{S}</wingarea><wingspan unit="FT">{b}</wingspan><chord unit="FT">{c}</chord>
<location name="AERORP" unit="FT"><x>0</x><y>0</y><z>0</z></location>
<location name="EYEPOINT" unit="FT"><x>0</x><y>0</y><z>0</z></location><location name="VRP" unit="FT"><x>0</x><y>0</y><z>0</z></location></metrics>
<mass_balance><ixx unit="SLUG*FT2">{ixx}</ixx><iyy unit="SLUG*FT2">{iyy}</iyy><izz unit="SLUG*FT2">{izz}</izz>
<emptywt unit="LBS">{w}</emptywt><location name="CG" unit="FT"><x>0</x><y>0</y><z>0</z></location></mass_balance>
<ground_reactions/><propulsion/><flight_control name="none"/>
<aerodynamics>{aero}</aerodynamics></fdm_config>"""
DRAG = """<axis name="DRAG"><function name="aero/force/drag"><product><property>aero/qbar-psf</property><property>metrics/Sw-sqft</property><value>0.1</value></product></function></axis>"""
def damp(ax, rate, L):
    return f"""<axis name="{ax}"><function name="aero/moment/{ax}"><product><property>aero/qbar-psf</property><property>metrics/Sw-sqft</property>
<property>metrics/{L}</property><property>velocities/{rate}-aero-rad_sec</property><property>metrics/{L}</property>
<quotient><value>-0.5</value><max><property>velocities/vt-fps</property><value>0.5</value></max></quotient></product></function></axis>"""
INTEGRATOR = int(os.environ.get('ROT_INTEGRATOR', 3))
G0 = 32.17404855643
SPH = dict(S=0.1963495, b=1, c=1, ixx=3.6, iyy=3.6, izz=3.6, w=G0 * 1.0)
BRK = dict(S=0.22222, b=0.33333, c=0.66667, ixx=0.001894220, iyy=0.006211019, izz=0.007194665, w=G0 * 0.155404754)
CASES = {
    "01": ("Dropped sphere, no drag", SPH, "", 0, 0),
    "02": ("Tumbling brick, no damping", BRK, "", 1, 0),
    "03": ("Tumbling brick, damped", BRK, damp("ROLL", "p", "bw-ft") + damp("PITCH", "q", "cbarw-ft") + damp("YAW", "r", "bw-ft"), 1, 0),
    "06": ("Dropped sphere, drag", SPH, DRAG, 0, 0),
    "07": ("Dropped sphere, drag, steady wind", SPH, DRAG, 0, 20.0),
}
# NASA column -> JSBSim property, floor for "small" differences
VARS = {
    "altitudeMsl_ft": ("position/geod-alt-ft", 1.0),
    "longitude_deg": ("position/long-gc-deg", 1e-7),
    "bodyAngularRateWrtEi_deg_s_Roll": ("velocities/pi-rad_sec", 0.01),
    "bodyAngularRateWrtEi_deg_s_Pitch": ("velocities/qi-rad_sec", 0.01),
    "bodyAngularRateWrtEi_deg_s_Yaw": ("velocities/ri-rad_sec", 0.01),
    "eulerAngle_deg_Yaw": ("attitude/psi-rad", 0.1),
    "eulerAngle_deg_Pitch": ("attitude/theta-rad", 0.1),
    "eulerAngle_deg_Roll": ("attitude/phi-rad", 0.1),
    "trueAirspeed_nmi_h": ("velocities/vtrue-kts", 0.05),
}
RAD = {"pi", "qi", "ri", "psi-rad", "theta-rad", "phi-rad"}
OMEGA = math.degrees(7.292115e-5)

def run(case, root):
    title, m, aero, spin, wind = CASES[case]
    d = Path(root) / "aircraft" / f"c{case}"; d.mkdir(parents=True, exist_ok=True)
    (d / f"c{case}.xml").write_text(AC.format(n=f"c{case}", aero=aero, **m))
    f = jsbsim.FGFDMExec(str(root)); f.set_debug_level(0); f.load_model(f"c{case}")
    dt = 0.001; f.set_dt(dt)
    ic = {"lat-geod-deg": 0, "long-gc-deg": 0, "h-sl-ft": 30000, "psi-true-deg": 0, "theta-deg": 0, "phi-deg": 0,
          "vn-fps": 0, "ve-fps": 0, "vd-fps": 0}
    for k, v in ic.items(): f[f"ic/{k}"] = v
    # NASA rates are relative to the inertial frame, JSBSim initial rates are relative to the local frame.
    # At the equator facing north with zero attitude, earth rotation is along body x.
    r = (10.0, 20.0, 30.0) if spin else (0, 0, 0)
    f["ic/p-rad_sec"], f["ic/q-rad_sec"], f["ic/r-rad_sec"] = (math.radians(r[0] - (OMEGA if spin else 0)), math.radians(r[1]), math.radians(r[2]))
    f["simulation/gravity-model"] = 1
    f["atmosphere/wind-east-fps"] = wind
    # JSBSim's default rotational-rate integrator is rectangular Euler: first-order error, 0.029/0.044/0.012 deg/s in
    # case 2 at dt 0.001 s, halving with dt. Adams-Bashforth 2 (option 3) removes it. The aircraft model uses option 3 too.
    f["simulation/integrator/rate/rotational"] = INTEGRATOR
    f.run_ic(); f["atmosphere/wind-east-fps"] = wind
    rows = {k: [] for k in VARS}; t = []
    for i in range(int(30 / dt) + 1):
        if i % 100 == 0:
            t.append(f.get_sim_time())
            for k, (p, _) in VARS.items():
                v = f[p]; rows[k].append(math.degrees(v) if ("rad" in p) else v)
        f.run()
    return np.array(t), {k: np.array(v) for k, v in rows.items()}

def nasa(folder, case):
    out = {}
    for p in sorted(glob.glob(f"{folder}/**/Atmos_{case}_sim_*.csv", recursive=True)):
        if "__MACOSX" in p: continue
        with open(p) as fh:
            rd = csv.reader(fh); h = next(rd); a = np.array([[float(x) if x else np.nan for x in r] for r in rd if r])
        out[Path(p).stem[-6:]] = {k: a[:, i] for i, k in enumerate(h)}
    return out

if __name__ == "__main__":
    root = tempfile.mkdtemp(); res = []
    for case in CASES:
        t, me = run(case, root); ref = nasa(sys.argv[1], case)
        for k, (_, floor) in VARS.items():
            ang = k.startswith("eulerAngle")
            if not CASES[case][3] and ("Rate" in k or ang): continue
            # Case 7: some tools (JSBSim and one NASA tool) print airspeed before the wind is applied at t = 0, so start at 0.1 s
            i0 = 1 if (case == '07' and k.startswith('true')) else 0
            sims = [np.interp(t, s["time"], np.unwrap(s[k], period=360) if ang else s[k]) for s in ref.values() if k in s and np.isfinite(s[k]).all()]
            if len(sims) < 2: continue
            mine = np.unwrap(me[k], period=360) if ang else me[k]
            if ang: sims = [s - 360 * np.round((s[0] - mine[0]) / 360) for s in sims]
            sims = [s[i0:] for s in sims]; mine = mine[i0:]; med = np.median(sims, axis=0)
            spread = max(np.max(np.abs(s - med)) for s in sims); ours = float(np.max(np.abs(mine - med)))
            res.append(dict(case=int(case), title=CASES[case][0], variable=k, nasa_sims=len(sims), nasa_spread=float(f"{spread:.4g}"),
                            jsbsim_difference=float(f"{ours:.4g}"), floor=floor, passed=bool(ours <= max(2 * spread, floor))))
    with open(OUT / "nesc_results.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, res[0], lineterminator="\n"); w.writeheader(); w.writerows(res)
    for r in res: print(r["case"], r["variable"], "spread", r["nasa_spread"], "ours", r["jsbsim_difference"], "PASS" if r["passed"] else "FAIL")
    print("passed", sum(r["passed"] for r in res), "of", len(res))
