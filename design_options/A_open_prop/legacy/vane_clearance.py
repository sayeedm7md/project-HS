"""Can neighbouring vanes touch? 8 flat vanes in one duct, 45 degrees apart, chord 32 mm, 3 mm thick, turning about a radial shaft.
For each inner radius: smallest gap between neighbours over every mixer command, and the tip radius that keeps 0.5 mm to a 60 mm wall."""
import math
import numpy as np
C, TH, LIM, RW = 32.0, 3.0, math.radians(25), 60.0
A = np.radians(45 * np.arange(8))
G = [(p, y, r) for p in np.linspace(-1, 1, 9) for y in np.linspace(-1, 1, 9) for r in (-1, -.5, 0, .5, 1)]
def outline(ang, r, d, piv):
    """Section of a vane at span station r, seen in the plane across its shaft: points as x, y (duct plane) and z (axis)."""
    c = np.linspace(-piv * C, (1 - piv) * C, 33); out = []
    for t in (-TH / 2, TH / 2):
        w = c * math.sin(d) + t * math.cos(d); z = c * math.cos(d) - t * math.sin(d)
        out.append(np.c_[r * math.cos(ang) - w * math.sin(ang), r * math.sin(ang) + w * math.cos(ang), z])
    return np.vstack(out)
def gap(r0, piv, mixer=True):
    best = 1e9
    cases = [LIM * np.clip(p * np.sin(A) + y * np.cos(A) + 0.6 * r, -1, 1) for p, y, r in G] if mixer else [LIM * np.array([1, -1] * 4)]
    pairs = {(round(d[i], 3), round(d[(i + 1) % 8], 3)) for d in cases for i in range(8)}
    for a, b in pairs:
        # both sections at the same height z: tangential offset of each face, in the neighbour's sense
        for r in (r0, r0 + 4, r0 + 10):
            P, Q = outline(0, r, a, piv), outline(math.pi / 4, r, b, piv)
            z = np.linspace(max(P[:, 2].min(), Q[:, 2].min()), min(P[:, 2].max(), Q[:, 2].max()), 15)
            f = lambda S, k: np.array([S[np.abs(S[:, 2] - h) < 1.2] [:, :2] for h in z], dtype=object)
            for u, v in zip(f(P, 0), f(Q, 1)):
                if len(u) and len(v):
                    # signed: angular order must hold, else they overlap
                    au, av = np.arctan2(u[:, 1], u[:, 0]).max(), np.arctan2(v[:, 1], v[:, 0]).min()
                    best = min(best, 2 * r * math.sin((av - au) / 2) if av > au else r * (av - au))
    return best
def tip(piv): w = max(piv, 1 - piv) * C * math.sin(LIM) + TH / 2; return math.sqrt((RW - .5) ** 2 - w ** 2)
if __name__ == "__main__":
    for piv in (0.25, 0.4, 0.5):
        print("shaft at", piv, "tip radius", round(tip(piv), 1), {r0: (round(gap(r0, piv), 1), round(gap(r0, piv, False), 1)) for r0 in (12, 16, 18, 20, 22, 24, 28, 32)})

def tapered(cmax=40.0, piv=0.25, need=2.0, r0=13, off=22.5):
    """Widest chord at each radius that keeps `need` mm to the neighbours, up to cmax. Returns radii, chords, area mm2, mean radius mm."""
    global C, A
    A = np.radians(off + 45 * np.arange(8)); C = cmax; t = tip(piv); R = np.arange(r0, t + 1e-6, 1.0); K = []
    for r in R:
        c = cmax
        if K and K[-1] == cmax: K.append(cmax); continue
        while c > 4:
            C = c; w = [LIM * np.clip(p * np.sin(A) + y * np.cos(A) + 0.6 * q, -1, 1) for p, y, q in G]; best = 1e9
            for a, b in {(round(d[i], 3), round(d[(i + 1) % 8], 3)) for d in w for i in range(8)}:
                P, Q = outline(0, r, a, piv), outline(math.pi / 4, r, b, piv)
                for h in np.linspace(max(P[:, 2].min(), Q[:, 2].min()), min(P[:, 2].max(), Q[:, 2].max()), 15):
                    u, v = P[np.abs(P[:, 2] - h) < 1.2], Q[np.abs(Q[:, 2] - h) < 1.2]
                    if len(u) and len(v):
                        au, av = np.arctan2(u[:, 1], u[:, 0]).max(), np.arctan2(v[:, 1], v[:, 0]).min(); best = min(best, r * (av - au))
            if best >= need: break
            c -= 1.0
        K.append(c)
    C = 32.0; K = np.array(K); a = np.trapezoid(K, R); return R, K, a, np.trapezoid(K * R, R) / a, t
