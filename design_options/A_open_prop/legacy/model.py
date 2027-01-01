"""Forces, power and actuators for a 1 m single-body ducted-fan tailsitter (unarmed relay aircraft).

Everything here is an estimate: no part of this aircraft has been measured. The same functions are used
by the JSBSim runs (reference) and by the fast compiled runs (random trials), so they cannot drift apart.

Body axes: x to the nose, y to the right wing, z to the belly. World axes: north, east, down. SI units.
Baseline aerodynamics follow lr1/lr1_transition.py and lr1a1/lr1a1_trim_points.py; additions are the
strip-wise wing (roll, yaw and rate effects), tail lift, crosswind, battery, fan lag and gyroscopic terms.
"""
import math
from collections import namedtuple
import numpy as np
from numba import njit

G = 9.80665
RHO = 1.11                      # about 45 C near Baghdad [assumed]
FIELDS = ("m ixx iyy izz xcg S AR mac cr taper span xwac iw clmax cd0w "
          "dfus lfus xfus munk cda clat xtail cyt xct "
          "ae nfan xin ductproj xvane avane clv rvane "
          "t0 v0 i0 vexp vzero inst eta_s eta_c tau_fan tau_vane rate_vane hgyro qres "
          "cap r ncell aux ail kside kskew vloss travel overlap hub skmax kge thover rolld twist legside xleg").split()
# kside: share of the momentum side force of the fan in side wind (1 = full, older model). kskew: how far side wind reaches the vanes
# (0 = the duct straightens it). vloss: axial force lost by the vanes, per newton of full side force, grows with use squared.
# travel: largest vane command in units of the 15 deg stall angle; above 1 only where side wind reaches the vanes and they must turn with it.
P = namedtuple("P", FIELDS, defaults=(1.0, 0.0, 0.0, 1.0, 0.0, 0.0, 1.0, 0.0, 60.0, 1.0, 0.0, 0.0, 1.0))
# hub: steady tilting moment of an open propeller in side wind, as extra lever arm of its side force, m. skmax: largest jet slant that reaches the vanes, in units of 15 deg
# (1 = older model). kge: change of thrust on the ground, fades with height. thover: hover time over the relay point, s.
# rolld: roll damping of the wing (1 = strip theory). twist: right wing set at this many radians more than the left (building error).
# legside: drag area of the legs in side wind, m2, acting at station xleg (0 = legs left out, older model).
# overlap: 1 takes the air that flows through anyway (speed u) out of the side push, because the slope of the empty ring already holds it; 0 = older model.
# state vector: 0-2 NED position, 3-6 quaternion body->world (w,x,y,z), 7-9 body velocity, 10-12 body rates,
#               13 thrust N, 14-16 vane use y,z,roll (-1..1), 17 Ah drawn, 18 Wh delivered, 19 Wh lost in pack resistance
NS = 20
SOC_X = np.linspace(0, 1, 11)
SOC_V = np.array([3.30, 3.65, 3.72, 3.76, 3.79, 3.83, 3.88, 3.95, 4.02, 4.10, 4.20])  # LiPo rest voltage per cell [assumed typical]
NSTRIP = 12

@njit(cache=True)
def wing_coeff(a, AR, clmax, cd0, mac):
    """Lift, drag, aft shift of the pressure centre. Same blend as lr1_transition.wing()."""
    cla = 2 * math.pi * AR / (2 + math.sqrt(AR * AR + 4))
    ast = clmax / cla
    if abs(a) <= ast:
        cl = cla * a
        return cl, cd0 + cl * cl / (math.pi * 0.85 * AR), 0.0
    k = min((abs(a) - ast) / math.radians(10), 1.0)
    cn = 1.15 * math.sin(a)
    cl = (1 - k) * math.copysign(clmax, a) + k * cn * math.cos(a)
    cd = cd0 + (1 - k) * clmax ** 2 / (math.pi * 0.85 * AR) + k * cn * math.sin(a)
    return cl, cd, k * 0.20 * mac

@njit(cache=True)
def jet_speed(p, T, u):
    ua = max(u, 0.0)
    return 0.5 * (ua + math.sqrt(ua * ua + 4 * max(T, 0.0) / (RHO * p.ae)))

@njit(cache=True)
def aero(p, va, om, T, da=0.0):
    """Force and moment about the CG from the air, without vanes and without thrust itself.
    va = air-relative body velocity, da = aileron use -1..1 (positive rolls right)."""
    F = np.zeros(3); M = np.zeros(3)
    dy = p.span / NSTRIP
    for i in range(NSTRIP):
        y = -p.span / 2 + (i + 0.5) * dy
        c = p.cr * (1 - (1 - p.taper) * abs(y) / (p.span / 2))
        u = va[0] - om[2] * y; w = va[2] + om[0] * y * p.rolld - om[1] * (p.xcg - p.xwac)
        V2 = u * u + w * w
        if V2 < 1e-9: continue
        V = math.sqrt(V2)
        cl, cd, sh = wing_coeff(math.atan2(w, u) + p.iw + (0.5 * p.twist if y > 0 else -0.5 * p.twist), p.AR, p.clmax, p.cd0w, p.mac)
        if abs(y) > 0.4 * p.span / 2 and u > 0:        # outboard ailerons; mostly lost once the wing stalls
            dcl = -p.ail * da * (1.0 if y > 0 else -1.0) * (1 - 0.8 * sh / (0.20 * p.mac)); cl += dcl; cd += abs(dcl) * 0.05
        q = 0.5 * RHO * V2 * c * dy
        fx = q * (cl * w - cd * u) / V; fz = q * (-cl * u - cd * w) / V
        F[0] += fx; F[2] += fz
        M[0] += y * fz; M[1] += -(p.xcg - p.xwac - sh) * fz; M[2] += -y * fx
    # body cross-flow in 6 slices, equal total to the single-point term of the older model
    n = 6; dl = p.lfus / n
    for i in range(n):
        x = p.xcg - (p.xfus - p.lfus / 2 + (i + 0.5) * dl)
        v = va[1] + om[2] * x; w = va[2] - om[1] * x
        k = 0.5 * RHO * math.sqrt(v * v + w * w) * p.dfus * dl
        F[1] -= k * v; F[2] -= k * w
        M[1] += x * k * w; M[2] -= x * k * v
    u = va[0]
    F[0] -= 0.5 * RHO * u * abs(u) * p.cda
    # body pitching tendency (moves the neutral point forward), tail lift and tail side force
    k = 0.5 * RHO * abs(u)
    M[1] += k * va[2] * p.munk; M[2] -= k * va[1] * p.munk
    x = p.xcg - p.xtail
    fz = -k * p.S * p.clat * (va[2] - om[1] * x); F[2] += fz; M[1] += -x * fz
    x = p.xcg - p.xct
    fy = -k * p.S * p.cyt * (va[1] + om[2] * x); F[1] += fy; M[2] += x * fy
    # duct: turning the incoming air (momentum drag) at the inlet, plus outside cross-flow
    x = p.xcg - p.xin
    v = va[1] + om[2] * x; w = va[2] - om[1] * x
    k = p.kside * RHO * p.ae * (jet_speed(p, T, u) - p.overlap * max(u, 0.0)) + 0.5 * RHO * math.sqrt(v * v + w * w) * p.ductproj * 1.2
    F[1] -= k * v; F[2] -= k * w
    M[1] += x * k * w; M[2] -= x * k * v
    if p.legside > 0:
        x = p.xcg - p.xleg; v = va[1] + om[2] * x; w = va[2] - om[1] * x; k = 0.5 * RHO * math.sqrt(v * v + w * w) * p.legside
        F[1] -= k * v; F[2] -= k * w; M[1] += x * k * w; M[2] -= x * k * v
    if p.hub > 0:                          # same direction as the moment of the side force (S4-004)
        kp = p.hub * p.kside * RHO * p.ae * (jet_speed(p, T, u) - p.overlap * max(u, 0.0)); M[1] -= kp * w; M[2] += kp * v
    if p.kskew > 0:                        # no duct: side wind bends the jet and pushes the vanes even at zero command
        sy, sz = skew(p, va, om, T); cap = vane_cap(p, T, u); x = p.xcg - p.xvane
        F[1] += cap * sy; F[2] += cap * sz; M[1] -= x * cap * sz; M[2] += x * cap * sy
    return F, M

VMAX = math.radians(15)                    # vane angle at full command
@njit(cache=True)
def skew(p, va, om, T):
    x = p.xcg - p.xvane; k = p.kskew / max(0.8 * jet_speed(p, T, va[0]), 2.0) / VMAX
    if p.skmax > 1:                        # true angle of the slanted jet, not cut at the stall angle
        a = -math.atan(k * VMAX * (va[1] + om[2] * x)) / VMAX; b = -math.atan(k * VMAX * (va[2] - om[1] * x)) / VMAX
        return min(max(a, -p.skmax), p.skmax), min(max(b, -p.skmax), p.skmax)
    return min(max(-k * (va[1] + om[2] * x), -1.0), 1.0), min(max(-k * (va[2] - om[1] * x), -1.0), 1.0)

@njit(cache=True)
def vane_cap(p, T, u):
    """Largest vane side force per axis, N (4 effective vanes per axis)."""
    ve = jet_speed(p, T, u)
    return 4 * 0.5 * RHO * ve * ve * p.avane * p.clv

@njit(cache=True)
def total(p, va, om, T, uy, uz, ur):
    F, M = aero(p, va, om, T, ur)
    cap = vane_cap(p, T, va[0]); L = p.xvane - p.xcg
    F[0] += T
    if p.vloss > 0:
        sy, sz = skew(p, va, om, T) if p.kskew > 0 else (0.0, 0.0)
        ey = min(max(uy + sy, -1.0), 1.0); ez = min(max(uz + sz, -1.0), 1.0); uy = ey - sy; uz = ez - sz      # a vane stalls on its total angle
        F[0] -= p.vloss * cap * (ey * ey + ez * ez + 0.5 * ur * ur)
    F[1] += cap * uy; F[2] += cap * uz
    M[1] += L * cap * uz; M[2] -= L * cap * uy
    fr = math.sqrt(max(T, 0.0) / (p.m * G))
    M[0] += 2 * cap * p.rvane * ur + p.qres * max(T, 0.0) / (p.m * G)
    H = p.hgyro * fr                      # rotor angular momentum along +x, scales with rotor speed
    M[1] -= om[2] * H; M[2] += om[1] * H  # -(omega x H)
    return F, M

@njit(cache=True)
def roll_cap(p, T, va):
    """Rolling moment at full roll command: vanes in the jet plus ailerons on the unstalled wing, N m."""
    q = 0.5 * RHO * max(va[0], 0.0) ** 2
    a = abs(math.atan2(va[2], max(va[0], 0.1)) + p.iw); k = min(max((a - 0.2) / 0.17, 0.0), 1.0)
    # integral of chord x arm over both ailerons (40% to 100% of the half span)
    h = p.span / 2; A = 2 * p.cr * h * h * ((1 - 0.16) / 2 - (1 - p.taper) * (1 - 0.064) / 3)
    return 2 * vane_cap(p, T, va[0]) * p.rvane + q * p.ail * A * (1 - 0.8 * k)

@njit(cache=True)
def voc(p, ah):
    return p.ncell * np.interp(1 - ah / p.cap, SOC_X, SOC_V)

@njit(cache=True)
def full_power(p, ah):
    """Loaded voltage, current and static thrust at full throttle (seller curve: thrust ~ V^vexp, current ~ V^1.6)."""
    V0 = voc(p, ah); V = V0
    for _ in range(12):
        V = 0.5 * V + 0.5 * (V0 - p.r * p.nfan * p.i0 * (max(V, 5.0) / p.v0) ** 1.6)
    I = p.nfan * p.i0 * (V / p.v0) ** 1.6
    return V, I, p.nfan * p.t0 * (V / p.v0) ** p.vexp * (RHO / 1.225) * p.inst

@njit(cache=True)
def elec(p, T, u, ah):
    """Electrical power, current and voltage for thrust T at axial airspeed u."""
    Tr = max(T, 0.0) / p.inst; ua = max(u, 0.0)
    ve = 0.5 * (ua + math.sqrt(ua * ua + 4 * Tr / (RHO * p.ae)))
    b = min(ua / 15.0, 1.0)
    pw = 0.5 * RHO * p.ae * ve * (ve * ve - ua * ua) / (p.eta_s + b * (p.eta_c - p.eta_s)) + p.aux
    V0 = voc(p, ah); d = max(V0 * V0 - 4 * p.r * pw, 0.0)
    V = 0.5 * (V0 + math.sqrt(d)); return pw, pw / V, V

@njit(cache=True)
def actuators(p, s, cmd, u, dt):
    """Fan lag and thrust limit, vane lag and rate limit, battery. cmd = thrust N, uy, uz, ur."""
    V, I, Ts = full_power(p, s[17]); tmax = Ts * max(1 - max(u, 0.0) / p.vzero, 0.0)
    s[13] += (min(max(cmd[0], 0.04 * p.m * G), tmax) - s[13]) * (1 - math.exp(-dt / p.tau_fan))
    s[13] = min(s[13], tmax)
    for i in range(3):
        lim = p.travel if i < 2 else 1.0; d = (min(max(cmd[1 + i], -lim), lim) - s[14 + i]) * (1 - math.exp(-dt / p.tau_vane)); m = p.rate_vane * dt
        s[14 + i] += min(max(d, -m), m)
    pw, I, V = elec(p, s[13], u, s[17])
    s[17] += I * dt / 3600; s[18] += pw * dt / 3600; s[19] += I * I * p.r * dt / 3600
    return tmax, I, V, pw

@njit(cache=True)
def rot(q):
    w, x, y, z = q
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y)],
                     [2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x)],
                     [2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)]])

@njit(cache=True)
def cross(a, b):
    return np.array([a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]])

@njit(cache=True)
def deriv(p, s, wind):
    q = s[3:7]; R = rot(q); v = s[7:10].copy(); om = s[10:13].copy()
    va = v - R.T @ wind
    F, M = total(p, va, om, s[13], s[14], s[15], s[16])
    d = np.zeros(13)
    d[0:3] = R @ v
    w, x, y, z = q; a, b, c = om
    d[3] = 0.5 * (-x * a - y * b - z * c); d[4] = 0.5 * (w * a + y * c - z * b)
    d[5] = 0.5 * (w * b - x * c + z * a); d[6] = 0.5 * (w * c + x * b - y * a)
    d[7:10] = F / p.m + R.T @ np.array([0.0, 0.0, G]) - cross(om, v)
    I = np.array([p.ixx, p.iyy, p.izz])
    d[10:13] = (M - cross(om, I * om)) / I
    return d

@njit(cache=True)
def rk4(p, s, wind, dt):
    x0 = s[:13].copy(); k1 = deriv(p, s, wind)
    s[:13] = x0 + 0.5 * dt * k1; k2 = deriv(p, s, wind)
    s[:13] = x0 + 0.5 * dt * k2; k3 = deriv(p, s, wind)
    s[:13] = x0 + dt * k3; k4 = deriv(p, s, wind)
    s[:13] = x0 + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    s[3:7] /= math.sqrt((s[3:7] ** 2).sum())
