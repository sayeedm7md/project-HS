"""C5 study: C4 with 4 flat bent arms in place of the 8 tubes, and 4 legs that spread outward. The user's idea, from a reference photo.
Usage: python c5_study.py size | fly FIRST COUNT      Results: results/C5_size.json, results/C5_fly_FIRST.json
Every value marked [E] is an estimate, not a measurement."""
import json, math, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import c4_study as C, designs as D, model as M, trials as TR
HERE = Path(__file__).resolve().parent; C4 = next(x for x in D.EXTRA if x["key"] == "C4"); G = M.G

# ---------------------------------------------------------------- arms: flat plates in the 4 fin planes. (station, inner edge, outer edge), mm from the centre line
ARM = [(705, 38, 40.5), (735, 38, 48.5), (765, 38, 56.5), (790, 43.5, 63.2), (812, 49, 69), (840, 55.5, 69.5), (862, 60.5, 69.5), (884, 63.5, 69.3), (905, 64, 67.8)]
WIDE, WALL = 8.0, 1.0                                   # thickness of the arm and of its carbon skin, mm
E_, G_, RHO_C = 45e9, 12e9, 1550.0                       # woven carbon, mixed directions [E]
FREE = (760.0, 866.0)                                    # the arm is bonded to the body ahead of this and to the duct behind it
edge = lambda s: tuple(np.interp(s, [a[0] for a in ARM], [a[k] for a in ARM]) for k in (1, 2))

def section(s):
    """Closed thin box: area, stiffness for radial bending, for sideways bending, for twist; m."""
    ri, ro = edge(s); h, b, t = (ro - ri) / 1e3, WIDE / 1e3, WALL / 1e3; hi, bi = h - 2 * t, b - 2 * t
    hm, bm = h - t, b - t
    return h * b - hi * bi, (b * h ** 3 - bi * hi ** 3) / 12, (h * b ** 3 - hi * bi ** 3) / 12, 4 * (hm * bm) ** 2 * t / (2 * (hm + bm)), hm * bm, h, b

def arms(F, foot_r, foot_s):
    """Stiffness of the 4 arms together, seen at the duct centre, then stress for a landing force F on 1 leg from any side."""
    xs = np.linspace(*FREE, 107); xs = (xs[1:] + xs[:-1]) / 2; ds = (FREE[1] - FREE[0]) / 106 / 1e3; O = np.array([-0.930, 0, 0]); K = np.zeros((6, 6)); data = []
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2; er, et = np.array([0, math.cos(a), math.sin(a)]), np.array([0, -math.sin(a), math.cos(a)]); Fl = np.zeros((6, 6)); B = []
        for s in xs:
            A, Ir, It, J, Am, h, b = section(s); ri, ro = edge(s); c = np.array([-s / 1e3, 0, 0]) + er * (ri + ro) / 2e3
            r0, r1 = (np.mean(edge(s - 1)), np.mean(edge(s + 1))); ax = np.array([-2.0, 0, 0]) + er * (r1 - r0); ax /= np.linalg.norm(ax); nr = np.cross(et, ax)
            R = np.array([ax, nr, et]); r = O - c; X = np.array([[0, -r[2], r[1]], [r[2], 0, -r[0]], [-r[1], r[0], 0]])
            T = np.zeros((6, 6)); T[:3, :3] = R; T[3:, :3] = R @ X; T[3:, 3:] = R               # force and moment at the duct centre -> in this section
            ln = ds * 2 / abs(2.0) * math.hypot(2.0, r1 - r0) / 2; Fl += T.T @ np.diag([1 / (E_ * A), 1 / (G_ * A * .5), 1 / (G_ * A * .3), 1 / (G_ * J), 1 / (E_ * It), 1 / (E_ * Ir)]) @ T * ln; B.append((T, A, Ir, It, Am, h, b))
        Ka = np.linalg.inv(Fl); K += Ka; data.append((Ka, B))
    def stress(w):
        q = np.linalg.solve(K, w); top = 0
        for Ka, B in data:
            f = Ka @ q
            for T, A, Ir, It, Am, h, b in B:
                n = T @ f; sg = abs(n[0]) / A + abs(n[5]) * h / 2 / Ir + abs(n[4]) * b / 2 / It; ta = abs(n[3]) / (2 * Am * WALL / 1e3) + abs(n[1]) / (A * .5) + abs(n[2]) / (A * .3); top = max(top, math.hypot(sg, math.sqrt(3) * ta))
        return top, q
    worst = 0; move = 0
    for k in range(24):
        t = k * math.pi / 12; foot = np.array([-foot_s, foot_r * math.cos(t), foot_r * math.sin(t)]) - O
        for q in range(12):
            u = q * math.pi / 6; P = np.array([F, .5 * F * math.cos(u), .5 * F * math.sin(u)]); s, d = stress(np.r_[P, np.cross(foot, P)]); worst = max(worst, s); move = max(move, np.linalg.norm(d[:3]))
    mt = 0.71 + 0.264 + 0.12; mb = 4.0 - mt; mr = mt * mb / (mt + mb); It_, Ix = mt * .045 ** 2, mt * .055 ** 2; w2 = np.linalg.eigvals(np.linalg.solve(np.diag([mr, mr, mr, Ix, It_, It_]), K)).real
    vol = sum(section(s)[0] for s in np.arange(705.5, 905)) * 1e-3; core = sum((edge(s)[1] - edge(s)[0] - 2) * (WIDE - 2) for s in np.arange(705.5, 905)) * 1e-9
    return dict(stress_MPa=worst / 1e6, duct_moves_mm=1e3 * move, lowest_shake_Hz=math.sqrt(w2.min()) / 2 / math.pi, skin_g=4e3 * vol * RHO_C, core_g=4e3 * core * 60, thrust_stress_MPa=stress(np.array([75., 0, 0, 0, 0, 0]))[0] / 1e6)

# ---------------------------------------------------------------- legs: tapered glass rods from the fin tips
TOP, ROD_E, ROD_RHO, ROD_OK = (950.0, 156.0), 40e9, 1950.0, 900e6        # start (station, radius) mm; glass rod stiffness, density, breaking stress [E]
def leg(R, d0, d1, foot_s=1056.0, m=4.02, v=1.5, TOP=TOP):
    """1 leg takes the whole landing at v. Bending energy of the rod against energy of the fall."""
    dx, dr = (foot_s - TOP[0]) / 1e3, (R - TOP[1]) / 1e3; L = math.hypot(dx, dr); th = math.atan2(dr, dx); z = np.linspace(0, L, 201); z = (z[1:] + z[:-1]) / 2; d = d0 + (d1 - d0) * z / L; I = math.pi / 64 * d ** 4
    c = np.sum(((L - z) * math.sin(th)) ** 2 / (ROD_E * I)) * L / 200                      # vertical movement per newton of vertical force
    U = 0.5 * m * v * v; P = m * G + math.sqrt((m * G) ** 2 + 2 * U / c); sg = (P * (L - z) * math.sin(th) * d / 2 / I).max(); vol = np.sum(math.pi / 4 * d ** 2) * L / 200
    return dict(foot_radius_mm=R, angle_deg=math.degrees(th), length_mm=1e3 * L, force_N=P, sink_mm=1e3 * P * c, stress_MPa=sg / 1e6, breaks_at_MPa=ROD_OK / 1e6, root_moment_Nm=P * dr,
                each_g=1e3 * vol * ROD_RHO * 1.15 + 5.0, cda_round=4 * 1.1 * (d0 + d1) / 2 * L * math.sin(th) ** 3)       # 15% more rod inside the fin tip; foot 2 g and socket 3 g [E]

# ---------------------------------------------------------------- does it fall over?
def wind_to_tip(p, b, h):
    """Wind on the belly that tips the standing aircraft, fan off. b = distance from centre line to the line between 2 feet."""
    lo, hi = 0.0, 30.0
    for _ in range(40):
        w = (lo + hi) / 2; f = abs(M.aero(p, np.array([0., 0., -w]), np.zeros(3), 0.0)[0][2]); lo, hi = (w, hi) if f * h < p.m * G * b else (lo, w)
    return lo
def falls(p, b, h, v, tilt, wind):
    """Hits the ground sliding at v toward 2 feet, already tilted that way, all energy of the fall lost, wind pushing the same way. Worst direction."""
    L = math.hypot(b, h); be = math.atan2(b, h); f = abs(M.aero(p, np.array([0., 0., -wind]), np.zeros(3), 0.0)[0][2]); g = be - tilt
    if g <= 0: return True
    Ie = p.iyy + p.m * L * L; om = p.m * h * v / Ie; return 0.5 * Ie * om ** 2 > p.m * G * L * (1 - math.cos(g)) - f * L * math.sin(g)

ROD = (0.008, 0.005)
def designs():
    old = 4 * (0.120 * math.pi / 4 * 0.005 ** 2 * 1600 * 1e3 + 2.0)                                  # the straight C4 legs as drawn, g
    out = {"C4": C4}; base = 0.15 * math.pi / 4 * D.BODY ** 2 + 0.5 * 0.042 * 0.030 - 0.0001        # open body end and controller, same as C4
    wet = 4 * 2 * sum(edge(s)[1] - max(edge(s)[0], 41 if s < 765 else 0) for s in np.arange(706, 884)) * 1e-6; fr = 4 * WIDE * 1e-3 * 0.028
    a = arms(400., .240, 1.056); tail = dict(C4["open_tail"], mass=(a["skin_g"] + a["core_g"] + C.T["ring_g"] + 6 + 8) / 1e3, station=0.80, cda=base + 0.008 * wet + 0.10 * fr)      # 8 g glue and fillets [E]; friction 0.008, front 0.10 [E]
    out["arms"] = dict(C4, key="arms", open_tail=tail)
    for R in (200, 240, 280):
        l = leg(R, *ROD); dm = (4 * l["each_g"] - old) / 1e3
        for n, k in (("", 1.0), ("f", 0.3)):                                                              # f: a thin teardrop sleeve on the rod, 30% of the drag [E], 2 g each
            out[f"legs{R}{n}"] = dict(out["arms"], key=f"legs{R}{n}", legs=dict(mass=dm + (0.008 if n else 0), station=1.0, radius=0.2, cda=k * l["cda_round"], foot=R / 1e3))
    # without fins: legs start at the end of the arms, on the outside of the duct. The ring keeps its share of the tail effect (0.108 of 0.207 lift, 52% sideways)
    fin_m, fin_cda = 0.035, 0.0004                                                                          # 4 fins, mass and drag removed, both kept low on purpose [E]
    for R in (200, 220, 240):
        l = leg(R, *BARE_ROD, TOP=DUCT_TOP); dm = (4 * (l["each_g"] + 3.0 + 6.0) - old) / 1e3 - fin_m        # 3 g teardrop sleeve and 6 g fitting on the duct, each [E]
        out[f"bare{R}"] = dict(out["arms"], key=f"bare{R}", no_fins=True, nose_fwd=0.015, legs=dict(mass=dm, station=0.99, radius=0.15, cda=0.3 * l["cda_round"] - fin_cda, foot=R / 1e3))
    return out, a
DUCT_TOP = (915.0, 72.0); BARE_ROD = (0.010, 0.0055)
VAR, ARMS = designs(); TR.BY.update(VAR)
def stance(k): e = VAR[k]; return e["legs"]["foot"] * math.cos(math.pi / 4) if "legs" in e else 0.156 * math.cos(math.pi / 4)
def height(p, k): return (1.056 if "legs" in VAR[k] else 1.060) - p.xcg
def facts(k):
    p, i, _, vc, vs = TR.nominal(k); b, h = stance(k), height(p, k); t = 0
    while not falls(p, b, h, t, 0.0, 0.0): t += 0.01
    return dict(mass_g=1e3 * p.m, balance=i["margin"], cda=p.cda, tip_angle_deg=math.degrees(math.atan2(b, h)), wind_that_tips_it=wind_to_tip(p, b, h), slide_that_tips_it=t)
GAINS = [float(x) for x in C.gains("C4")]
def job(a):
    k, s = a; k, own = (k[:-6], True) if k.endswith("-tuned") else (k, False); g = np.array(json.load(open(HERE / "gains/C5.json"))["gains"]) if own else np.array(GAINS)
    if s < 0: return TR.calm(k, g)[0]
    m = TR.random_trial(k, s, g); p = TR.nominal(k)[0]; m["fell"] = bool(m["completed"] and falls(p, stance(k), height(p, k), m["touch_side_m_s"], math.radians(m["touch_tilt_deg"]), 0.75 * m["wind_m_s"])); return m     # wind near the ground 75% of the 6 m value [E]

if __name__ == "__main__":
    t0 = time.time(); R3 = lambda o: {k: (round(v, 5) if isinstance(v, float) else v) for k, v in o.items()}
    if sys.argv[1] == "size":
        o = dict(arms=R3(ARMS), arm_mass_with_ring_g=round(1e3 * VAR["arms"]["open_tail"]["mass"], 1), arm_cda=VAR["arms"]["open_tail"]["cda"], c4_cda=C4["open_tail"]["cda"], legs={R: R3(leg(R, *ROD)) for R in (200, 240, 280)}, facts={k: R3(facts(k)) for k in VAR})
        json.dump(o, open(HERE / "results/C5_size.json", "w"), indent=1); print(json.dumps(o, indent=1))
    if sys.argv[1] == "bare":
        o = dict(legs={R: R3(leg(R, *BARE_ROD, TOP=DUCT_TOP)) for R in (200, 220, 240)}, facts={}, straight={})
        for k in ("C4", "legs240", "bare200", "bare220", "bare240"):
            p, i, _, vc, vs = TR.nominal(k); e = 1e-3; f = lambda b, a: M.aero(p, np.array([vc, b * vc, a * vc]), np.zeros(3), 15.0)[1]
            o["facts"][k] = R3(dict(facts(k), battery_mm=1e3 * i["xb"], cg_mm=1e3 * i["xcg"], np_mm=1e3 * i["xnp"]))
            o["straight"][k] = R3(dict(nose_left_right_Nm_per_deg=(f(e, 0)[2] - f(-e, 0)[2]) / 2 / math.degrees(e), nose_up_down_Nm_per_deg=(f(0, e)[1] - f(0, -e)[1]) / 2 / math.degrees(e), vanes_can_give_Nm=M.vane_cap(p, 15.0, vc) * (p.xvane - p.xcg)))
        json.dump(o, open(HERE / "results/C5_bare.json", "w"), indent=1); print(json.dumps(o))
    if sys.argv[1] == "fly":
        a, n = int(sys.argv[2]), int(sys.argv[3]); out = {}
        with ProcessPoolExecutor(15) as ex:
            for k in (sys.argv[4:] or VAR):
                r = list(ex.map(job, [(k, s) for s in [-1, *range(a, a + n)]], chunksize=4)); m, r = r[0], r[1:]; dn = [x for x in r if x["completed"]]
                out[k] = dict(calm_full=m["full"], calm_reserve=round(100 * float(m["reserve"]), 1), calm_min_tw=round(m["min_thrust_ratio"], 3), of=n, down=len(dn), full=sum(x["full"] for x in r), fell_over=sum(x["fell"] for x in r), down_and_standing=sum(not x["fell"] for x in dn), full_and_standing=sum(x["full"] and not x["fell"] for x in r), median_reserve=round(100 * float(np.median([x["reserve"] for x in dn])), 1)); print(k, out[k], flush=True)
        json.dump(out, open(HERE / f"results/C5_fly_{a}{'_bare' if 'bare240-tuned' in out else ''}.json", "w"), indent=1)
    print(round(time.time() - t0), "s")
