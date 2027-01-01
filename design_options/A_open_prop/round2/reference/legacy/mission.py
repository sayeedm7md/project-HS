"""PID mission controller and full-mission simulation.

Sequence: vertical climb to 60 m, transition, 1 km cruise, transition back to hover, 60 s over the relay point
(turning belly to the way home), transition, 1 km return, transition back, vertical landing.

Control structure (all gains fixed before the contest):
  position -> velocity -> acceleration demand (PI) -> trim table (pitch and thrust for that acceleration at that
  airspeed, from the nominal model) -> attitude PID with gains scaled by vane authority and inertia.
Assumed sensing: ideal position, velocity and attitude at 125 Hz; along-track airspeed is known above 8 m/s only.
"""
import math
import numpy as np
from numba import njit
from model import (G, RHO, NS, aero, vane_cap, full_power, actuators, elec, rot, cross, rk4, roll_cap, jet_speed, skew, VMAX)

DT = 0.004
VG = np.linspace(0, 27, 28); AXG = np.linspace(-4, 4, 17); AZG = np.linspace(-3, 3, 7)
H0, DIST, T_HOVER = 60.0, 1000.0, 60.0

@njit(cache=True)
def trim_tables(p, V_, AX_, AZ_):
    """Pitch (rad), thrust (N) and vane use that give each along-track and upward acceleration in level flight."""
    out = np.zeros((len(V_), len(AX_), len(AZ_), 3)); om = np.zeros(3)
    nth = 300; ths = np.linspace(math.radians(-8), math.radians(135), nth); L = p.xvane - p.xcg
    for i in range(len(V_)):
        for j in range(len(AX_)):
            for k in range(len(AZ_)):
                # when slowing down, keep enough thrust for the vanes to work
                def_tmin = p.m * G * (0.05 + 0.20 * min(max((-AX_[j] - 0.5) / 0.8, 0.0), 1.0) * min(max((17.0 - V_[i]) / 3.0, 0.0), 1.0))
                V = V_[i]; best = 1e9; bT = 0.0; bth = 0.0; bu = 0.0; prev = 0.0; have = False; fbR = 1e9
                pth = 0.0; pT = 0.0; pu = 0.0; ps = 0.0
                for n in range(nth):
                    th = ths[n]; c = math.cos(th); s = math.sin(th)
                    va = np.array([V * c, 0.0, V * s])
                    rx = p.m * (AX_[j] * c + (AZ_[k] + G) * s); rz = p.m * (AX_[j] * s - (AZ_[k] + G) * c)
                    T = p.m * G * 0.5; fv = 0.0; F = np.zeros(3)
                    for _ in range(4):
                        F, M = aero(p, va, om, T); T = max(rx - F[0], def_tmin); fv = -M[1] / L
                    res = rz - F[2] - fv; u = fv / max(vane_cap(p, T, va[0]), 1e-6); sk = skew(p, va, om, T)[1] if p.kskew > 0 else 0.0
                    if abs(res) + abs(rx - F[0] - T) < fbR and best > 1e8:
                        fbR = abs(res) + abs(rx - F[0] - T); bth = th; bT = T; bu = u
                    if have and res * prev < 0:
                        w = prev / (prev - res); Tm = pT + w * (T - pT)
                        cost = Tm + 0.5 * abs(rx - F[0] - T) + 200 * max(max(abs(pu + w * (u - pu)) / p.travel, abs(pu + ps + w * (u + sk - pu - ps))) - 0.8, 0.0)
                        if cost < best: best = cost; bT = Tm; bth = pth + w * (th - pth); bu = pu + w * (u - pu)
                    prev = res; have = True; pth = th; pT = T; pu = u; ps = sk
                out[i, j, k, 0] = bth; out[i, j, k, 1] = bT; out[i, j, k, 2] = min(max(bu, -p.travel), p.travel)
    return out

@njit(cache=True)
def look(tab, V, ax, az):
    fv = min(max(V, 0.0), 26.999); fa = min(max((ax + 4) / 0.5, 0.0), 15.999); fz = min(max(az + 3, 0.0), 5.999)
    i = int(fv); j = int(fa); k = int(fz); a = fv - i; b = fa - j; c = fz - k; r = np.zeros(3)
    for di in range(2):
        for dj in range(2):
            for dk in range(2):
                w = (a if di else 1 - a) * (b if dj else 1 - b) * (c if dk else 1 - c)
                r += w * tab[i + di, j + dj, k + dk]
    return r

# controller memory: 0 phase, 1 time in phase, 2 ax integral, 3 az integral, 4 ay integral, 5-7 attitude integrals,
# 8 belly azimuth, 9 pitch demand, 10 vref, 11 leg, 12 wind estimate along track, 13 bank demand, 14 hold altitude, 15-16 hold N,E, 17 wind est cross
NC = 27                # 24-26: where the controller thinks the vanes are
CLIMB, OUT, HOVER, DESC, DONE = 0, 1, 2, 3, 4

@njit(cache=True)
def lean_wind(p, a, Aw, T):
    """Air speed along one body axis that would need acceleration a to hold still in hover."""
    k2 = 0.5 * RHO * (Aw + p.dfus * p.lfus + 1.2 * p.ductproj); k1 = p.kside * RHO * p.ae * jet_speed(p, T, 0.0); F = p.m * abs(a)
    return math.copysign((-k1 + math.sqrt(k1 * k1 + 4 * k2 * F)) / (2 * k2), a)

@njit(cache=True)
def wrap(a): return (a + math.pi) % (2 * math.pi) - math.pi

@njit(cache=True)
def control(p, tab, g, s, c, va, t, dt, vc, tmaxnow, step_th, nn):
    """One control step. p is the nominal aircraft: the controller never sees the true, perturbed one. Returns thrust and three vane commands (not yet limited), g = gains."""
    R = rot(s[3:7]); vel = R @ s[7:10]; om = s[10:13]; alt = -s[2]
    ph = int(c[0]); c[1] += dt
    leg = 1.0 if c[11] == 0 else -1.0                  # leg 0 flies north, leg 1 flies south
    psi_leg = 0.0 if leg > 0 else math.pi
    # ---------------------------------------------------------------- mission logic
    href = H0; vz_ff = 0.0; target_n = c[15]; psi_t = psi_leg
    if ph == CLIMB:
        c[14] = min(c[14] + 2.0 * dt, H0); href = c[14]; vz_ff = 2.0 if c[14] < H0 else 0.0
        if c[14] >= H0 and c[1] > 1.0 and abs(alt - H0) < 0.5 and abs(vel[2]) < 0.3: c[0] = OUT; c[1] = 0; c[18] = 0; c[2] = 0; c[4] = 0; c[12] = c[21]; c[17] = c[22]
    elif ph == OUT:
        target_n = DIST if leg > 0 else 0.0
        if math.hypot(target_n - s[0], s[1]) < 1.5 and math.hypot(vel[0], vel[1]) < 0.6 and abs(alt - H0) < 0.6 and abs(vel[2]) < 0.4:
            c[15] = target_n; c[16] = 0.0; c[1] = 0
            c[0] = HOVER if leg > 0 else DESC; c[14] = H0
    elif ph == HOVER:
        psi_t = math.pi
        if c[1] > p.thover: c[11] = 1; c[0] = OUT; c[1] = 0; c[18] = 0; c[2] = 0; c[4] = 0; c[12] = -c[21]; c[17] = -c[22]
    elif ph == DESC:
        psi_t = psi_leg
        if c[1] > 3.0:
            r = 2.0 if c[14] > 12 else (1.0 if c[14] > 4 else 0.5)
            c[14] -= r * dt; vz_ff = -r
        href = c[14]
        if alt <= 0.02: c[0] = DONE
    ph = int(c[0])
    # ---------------------------------------------------------------- outer loops along and across the leg
    cs = math.cos(psi_leg); vf = vel[0] * cs; vr = vel[1] * cs; ef = (target_n - s[0]) * cs; er = (c[16] - s[1]) * cs
    hov = ph != OUT or c[18] == 2
    meas = 1.0 if (va[0] > 8.0 and not hov) else 0.0     # pitot reads only in forward flight
    # wind estimate along and across track, frozen when the airspeed sensor is not useful
    if meas > 0:
        wa = R @ va; k = 1 - math.exp(-dt / 1.0)
        c[12] += k * ((vf - wa[0] * cs) - c[12]); c[17] += k * ((vr - wa[1] * cs) - c[17])
    aff = 0.0; flare = False
    if not hov:
        # sub-state 0: accelerate and cruise, 1: pull-up (thrust for vane authority, stalled wing brakes), 2: capture the hover point
        vg = max(vf, 1.0)
        vs = math.sqrt(2 * p.m * G / (RHO * p.S * p.clmax)); vco = 1.10 * vs       # speed to coast down to before the pull-up
        if c[18] == 0 and vf - c[12] > 0.7 * vc and ef < g[10] * vg + g[21] * vg: c[18] = 0.5
        if c[18] == 0.5 and vf - c[12] < (g[22] * vs if ef < g[10] * vg else vco):   # never pull up fast: the vanes cannot turn the nose then
            c[18] = 1; c[2] = 0.0; c[4] = 0.0; c[19] = 0.0
        if c[18] == 1:
            flare = True
            if vf - c[12] < 7.0 or vf < 2.0: c[18] = 2; c[2] = 0.0; c[4] = 0.0; flare = False; hov = True
            if hov and p.overlap > 0: c[21] = c[12] * cs; c[22] = c[17] * cs      # hover starts with the wind measured in cruise
        vdes = (vc if c[18] == 0 else vco - 0.5) + c[12]                         # hold airspeed, not ground speed
        if vdes > c[10]: c[10] = min(c[10] + g[11] * dt, vdes)
        else: c[10] = max(c[10] - (0.7 if c[18] == 0.5 else 2.5) * dt, vdes)
        if c[10] < vdes and c[18] == 0: aff = g[11]
        vref = c[10]
    if hov: vref = min(max(g[0] * ef, -5.0), 5.0); c[10] = 0.0
    ev = vref - vf
    ax = aff + g[1] * ev + c[2]
    al_ = 5.0 if hov else 3.0; il_ = 4.0 if hov else 2.5
    ax = min(max(ax, -al_), al_)
    if abs(ev) < 2.5: c[2] = min(max(c[2] + g[2] * ev * dt, -il_), il_)
    fw = min(max((va[0] - 9.0) / 5.0, 0.0), 1.0)          # 0 powered lift, 1 wing-borne
    kp_l = g[0] + fw * (g[16] - g[0]); kv_l = g[1] + fw * (g[17] - g[1]); ki_l = g[2] + fw * (g[18] - g[2])
    vrr = min(max(kp_l * er, -4.0), 4.0); ay = kv_l * (vrr - vr) + c[4]; ay = min(max(ay, -al_ if hov else -3.5), al_ if hov else 3.5)
    if abs(vrr - vr) < 2.0: c[4] = min(max(c[4] + ki_l * (vrr - vr) * dt, -il_), il_)
    evz = min(max(g[3] * (href - alt), -2.5), 2.5) + vz_ff - (-vel[2]); evz = min(max(evz, -3.0), 3.0)
    az = g[4] * evz + c[3]; az = min(max(az, -3.0), 3.0)
    if not flare: c[3] = min(max(c[3] + g[5] * evz * dt, -3.0), 3.0)
    # ---------------------------------------------------------------- trim table: pitch and thrust
    V = vf - (0.0 if hov else c[12])
    lim = (1.0 if hov or V < 14.0 else 0.94) * tmaxnow      # full thrust is allowed whenever thrust carries the weight
    r = look(tab, V, ax, az)
    axlo = -3.0 if V > 14 else min(ax, 0.0)
    for _ in range(12):                                  # height first: give up forward acceleration if thrust is short
        if r[1] <= lim or ax - 0.4 < axlo: break
        ax -= 0.4; r = look(tab, V, ax, az)
    if V < -0.5: r = look(tab, 0.0, ax, az)
    if flare: r[0] = math.radians(82); r[2] = 0.0
    m = (g[19] if flare else g[12]) * dt; c[9] += min(max(r[0] - c[9], -m), m)
    th = c[9] + step_th
    # thrust closes the vertical equation for the pitch actually flown
    cz = -R[2, 0]
    T = r[1]
    if cz > 0.5: T = r[1] * min(max(math.sin(r[0]) / cz, 0.75), 1.3)
    if not hov:                                          # more thrust when the vanes run short: slowly in cruise, fast in the pull-up
        c[19] += (min(max(1.6 * (c[20] - (0.45 if flare else 0.95)), 0.0), 1.0) - c[19]) * min(dt / (0.08 if flare else 0.8), 1.0)
        T = min(max(T, (0.05 + 0.30 * c[19]) * p.m * G), lim)
    if flare:                                            # thrust makes up what the wing does not carry, never below g[20] x weight
        Fa, _ = aero(p, va, om, s[13]); up = -(R @ Fa)[2]
        T = max((p.m * (G + az) - up) / max(cz, 0.35), (0.25 + g[20] * c[19]) * p.m * G); T = min(T, lim)
    # ---------------------------------------------------------------- desired attitude
    # azimuth: along the leg; in forward flight, along the relative wind (no sideslip)
    dpsi = psi_t
    if not hov and V > 6.0:
        b = min((V - 6.0) / 4.0, 1.0); dpsi = psi_leg + b * math.atan2(min(max(vr - c[17], -8.0), 8.0), max(V, 5.0))
    d = wrap(dpsi - c[8]); m = g[13] * dt; c[8] = wrap(c[8] + min(max(d, -m), m))
    ps = c[8]; f = np.array([math.cos(ps), math.sin(ps), 0.0]); rt = np.array([-math.sin(ps), math.cos(ps), 0.0])
    if hov:                                              # hover: tilt toward the demanded horizontal acceleration in any direction
        aN = ax * cs; aE = ay * cs
        q = look(tab, 0.0, 0.0, az)
        T = q[1] / max(cz, 0.8); af = aN * f[0] + aE * f[1]; ar = aN * rt[0] + aE * rt[1]
        if p.kskew == 0 and abs(vf) < 0.8 and abs(vr) < 0.8 and (ph != CLIMB or c[14] > 20.0):   # wind estimate from the steady lean: belly axis and wing axis
            wb = lean_wind(p, af, 1.15 * p.S, s[13]); wr = lean_wind(p, ar, 0.0, s[13]); k = min(dt / 3.0, 1.0)
            wN = -(wb * f[0] + wr * rt[0]); wE = -(wb * f[1] + wr * rt[1])
            c[21] += k * (wN - c[21]); c[22] += k * (wE - c[22])
        th = math.pi / 2 - math.atan2(af, G) + step_th; lat = math.atan2(ar, G); bank = 0.0; r[2] = 0.0; c[9] = th
    else:
        sth = math.sin(th); w = min(max((V - 7.0) / 6.0, 0.0), 1.0)
        lat = (1 - w) * math.atan2(ay, G) * min(max(sth, 0.0), 1.0); bank = w * math.atan2(ay, G)
        bl = 0.0 if flare else (0.10 if c[18] == 0.5 else 0.6)      # wings nearly level before the pull-up, level during it
        bank = min(max(bank, -bl), bl)
    m = 1.2 * dt; c[13] += min(max(bank - c[13], -m), m); bank = c[13]
    xd = (math.cos(th) * f + np.array([0.0, 0.0, -math.sin(th)])) * math.cos(lat) + rt * math.sin(lat)
    y = rt - (rt @ xd) * xd; y /= math.sqrt(y @ y); z = cross(xd, y)
    yd = y * math.cos(bank) + z * math.sin(bank); zd = cross(xd, yd)
    e = 0.5 * (cross(R[:, 0].copy(), xd) + cross(R[:, 1].copy(), yd) + cross(R[:, 2].copy(), zd)); e = R.T @ e
    # ---------------------------------------------------------------- attitude PID
    L = p.xvane - p.xcg; cap = vane_cap(p, s[13], va[0])
    fade = 1.0
    for i in range(3): c[5 + i] = min(max(c[5 + i] + g[8] * e[i] * dt, -4.0), 4.0) if i > 0 else min(max(c[5] + g[9] * e[0] * dt, -8.0), 8.0)
    # turn rate that goes with the bank angle, so yaw and pitch do not fight a turn
    pd = fw * G * math.tan(bank) / max(V, 8.0); wd = R.T @ np.array([0.0, 0.0, pd])
    al = np.array([g[14] * e[0] - g[15] * (om[0] - wd[0]) + c[5], g[6] * e[1] - g[7] * (om[1] - wd[1]) + c[6], g[6] * e[2] - g[7] * (om[2] - wd[2]) + c[7]])
    sy = 0.0; sz = 0.0
    if hov and p.kskew > 0 and alt > 3.0:                # open propeller: it hardly leans in wind, but wind loads the vanes. Move the steady vane effort into the wind estimate
        ks = p.kskew / max(0.8 * jet_speed(p, s[13], va[0]), 2.0) / VMAX * L * cap; k = min(dt / 1.0, 1.0); a5 = k * c[6]; a6 = k * c[7]; c[6] -= a5; c[7] -= a6
        dw = R @ np.array([0.0, -a6 * p.izz / ks, a5 * p.iyy / ks]); c[21] = min(max(c[21] - dw[0], -15.0), 15.0); c[22] = min(max(c[22] - dw[1], -15.0), 15.0)
    if hov:                                              # hover: cancel the air's moment expected from ground speed and the wind estimate
        ve = R.T @ (vel - np.array([c[21], c[22], 0.0])); Fa, Ma = aero(p, ve, np.zeros(3), s[13])
        if p.kskew > 0: sy, sz = skew(p, ve, np.zeros(3), s[13])
        al[1] -= min(max(Ma[1] / p.iyy, -25.0), 25.0); al[2] -= min(max(Ma[2] / p.izz, -25.0), 25.0)
    if not hov and not flare:                            # the wing damps roll strongly in cruise: add the moment that holds the wanted roll rate
        lp = 0.5 * RHO * max(va[0], 0.0) * 5.0 * p.S * p.span ** 2 * 0.072 / p.ixx
        al[0] += fw * 0.8 * lp * g[14] / g[15] * e[0]
    uz = p.iyy * al[1] / (L * cap) + r[2]; uy = -p.izz * al[2] / (L * cap); ur = p.ixx * al[0] / roll_cap(p, s[13], va)
    if p.kskew > 0 and not hov:                          # no duct: in the pull-up turn the vanes with the side flow (the trim table does this in cruise)
        sy, sz = skew(p, R.T @ (vel - np.array([c[12] * cs, c[17] * cs, 0.0])), om, s[13])
        if flare: uz -= sz; uy -= sy
    # keep integrators from winding up against the vane limit
    ez = max(abs(uz + sz), abs(uz) / p.travel); ey = max(abs(uy + sy), abs(uy) / p.travel)      # a vane runs out at its stall angle to the flow or at its end stop
    c[20] = ez; c[23] = max(ez, ey)
    if ez > 1: c[6] -= g[8] * e[1] * dt
    if ey > 1: c[7] -= g[8] * e[2] * dt
    if abs(ur) > 1: c[5] -= g[9] * e[0] * dt
    if nn.shape[0] > 1:                                  # optional learned correction, limited to 20% of vane travel
        o = np.array([e[1] * 5, e[2] * 5, om[1], om[2], c[6] * 0.3, c[7] * 0.3, (s[15] - uz), (s[14] - uy), va[2] * 0.1, va[1] * 0.1])
        nh = 12; h = np.zeros(nh)
        for i in range(nh):
            a = nn[120 + i]
            for j in range(10): a += nn[i * 10 + j] * o[j]
            h[i] = math.tanh(a)
        a = 0.0; b = 0.0
        for i in range(nh): a += nn[132 + i] * h[i]; b += nn[144 + i] * h[i]
        uz += 0.2 * math.tanh(a); uy += 0.2 * math.tanh(b)
    # share the 4 vanes of each axis with roll, pitch and yaw first
    rl = 1 - max(min(ez, 1.0), min(ey, 1.0)); rl = max(rl, 0.15); ur_c = min(max(ur, -rl), rl)
    if g.shape[0] > 23 and g[23] > 0:                    # push slow vanes earlier: lead (1 + ts)/(1 + ts/(1 + g[23])), same steady command. t = 1.4 x the nominal lag
        o3 = np.array([uy, uz, ur_c]); a = 1 - math.exp(-dt / (1.4 * p.tau_vane))
        for i in range(3):
            lm = p.travel if i < 2 else 1.0; u = min(max(o3[i], -lm), lm); o3[i] = min(max(u + g[23] * (u - c[24 + i]), -lm), lm); c[24 + i] += a * (o3[i] - c[24 + i])
        uy = o3[0]; uz = o3[1]; ur_c = o3[2]
    return T, uy, uz, ur_c, th, e, ur

# 16-18: across-track gains in forward flight; 10: pull-up starts this many seconds before the point
# 22: highest airspeed for a pull-up, in stall speeds; 19: pull-up pitch rate; 20: extra thrust/weight when the vanes run short; 21: coasting time before the pull-up
#            kpos kvel kivel kz  kvz kivz  kp   kd  ki  kir adec aacc rate yaw  kpr kdr
GAINS = np.array([0.55, 1.1, 0.35, 0.9, 1.8, 0.7, 26.0, 8.5, 14.0, 20.0, 4.2, 2.6, 0.9, 0.5, 30.0, 9.0, 0.22, 0.7, 0.05, 1.6, 0.80, 7.0, 1.50])

@njit(cache=True)
def wind_at(t, wmean, turb, dtw, gust, tg, dgust):
    i = min(int(t / dtw), turb.shape[0] - 1); w = wmean + turb[i]
    if tg <= t < tg + dgust[1]: w = w + gust * 0.5 * (1 - math.cos(2 * math.pi * (t - tg) / dgust[1]))
    return w

@njit(cache=True)
def init_state(p, start):
    """start 0: on the pad, thrust = weight, vertical. start 1: hovering at 60 m over the relay point."""
    s = np.zeros(NS); c = np.zeros(NC)
    s[3] = math.sqrt(0.5); s[5] = math.sqrt(0.5)         # nose up, belly north
    s[13] = p.m * G; c[9] = math.pi / 2
    if start == 1: s[0] = DIST; s[2] = -H0; c[0] = HOVER; c[15] = DIST; c[14] = H0; c[1] = -8.0      # 8 s to settle, then the 60 s hover
    return s, c

LOG = 27
@njit(cache=True)
def fly(p, pn, tab, g, vc, dt, tend, wmean, turb, dtw, gust, tg, dgust, start, psi0, step, nn, ah0, every, fk=0.0, ft=1e9, fv=0.0, sn=0.0, seed=0):
    """Fast copy of the whole flight (own RK4). step = (time, size rad): pitch step for test F5."""
    # fk: 1 one vane of 8 stuck at fv (-1..1), 2 motor stops, 3 airspeed reads fv, 4 airspeed reads fv too much, 5 position and velocity frozen for fv s; from time ft on.
    # sn: size of sensor errors (1 = attitude error 0.7 deg, rate noise 0.5 deg/s, position drift 0.5 m, velocity 0.1 m/s, airspeed 0.5 m/s, commands 20 ms late) [E]
    s, c = init_state(p, start); s[17] = ah0
    np.random.seed(seed); sm = s.copy(); vam = np.zeros(3); fz = np.zeros(6); frozen = False; ab = np.zeros(3); gp = np.zeros(3); gv = np.zeros(3); aoff = 0.0
    nd = int(round(0.02 / dt)) if sn > 0 else 0; buf = np.zeros((nd + 1, 4)); buf[:, 0] = s[13]
    if sn > 0:
        for j in range(3): ab[j] = sn * math.radians(0.7) * np.random.normal()
        aoff = 0.5 * sn * np.random.normal()
    if start == 1: c[8] = psi0; h = psi0 / 2; q = s[3:7].copy(); cz, sz = math.cos(h), math.sin(h); s[3] = cz * q[0]; s[4] = -sz * q[2]; s[5] = cz * q[2]; s[6] = sz * q[0]
    n = int(tend / dt); log = np.zeros((n // every + 2, LOG)); k = 0; cmd = np.zeros(4); cd = max(int(round(0.008 / dt)), 1)
    t = 0.0; th = 0.0; e = np.zeros(3); ur = 0.0; tmax = 1e3; I = 0.0; Vb = 0.0; pw = 0.0
    for i in range(n):
        t = i * dt; w = wind_at(t, wmean, turb, dtw, gust, tg, dgust); R = rot(s[3:7]); va = s[7:10] - R.T @ w
        if i % cd == 0:
            st = step[1] if t >= step[0] else 0.0
            bad = fk >= 3 and t >= ft
            if sn > 0 or bad:                            # what the sensors say instead of the truth
                sm[:] = s; vam[:] = va; vw = R @ s[7:10]
                if sn > 0:
                    a1 = math.exp(-cd * dt / 30.0); a2 = math.exp(-cd * dt / 0.5)
                    for j in range(3):
                        gp[j] = a1 * gp[j] + math.sqrt(1 - a1 * a1) * 0.5 * sn * np.random.normal(); gv[j] = a2 * gv[j] + math.sqrt(1 - a2 * a2) * 0.1 * sn * np.random.normal()
                        sm[j] += gp[j] * (0.3 if j == 2 else 1.0) * (min(max(-s[2] / 5.0, 0.0), 1.0) if j == 2 else 1.0); vw[j] += gv[j]; sm[10 + j] += sn * math.radians(0.5) * np.random.normal()
                    qw, qx, qy, qz = s[3], s[4], s[5], s[6]; bx, by, bz = ab[0] / 2, ab[1] / 2, ab[2] / 2
                    sm[3] = qw - qx * bx - qy * by - qz * bz; sm[4] = qx + qw * bx + qy * bz - qz * by; sm[5] = qy + qw * by - qx * bz + qz * bx; sm[6] = qz + qw * bz + qx * by - qy * bx
                    sm[3:7] /= math.sqrt((sm[3:7] ** 2).sum()); vam[0] += aoff
                if bad and fk == 5 and t < ft + fv:
                    if not frozen: fz[0:3] = sm[0:3]; fz[3:6] = vw; frozen = True
                    sm[0:3] = fz[0:3]; vw[:] = fz[3:6]
                sm[7:10] = rot(sm[3:7]).T @ vw
                if bad and fk == 3: vam[0] = fv
                if bad and fk == 4: vam[0] += fv
                T, uy, uz, urc, th, e, ur = control(pn, tab, g, sm, c, vam, t, cd * dt, vc, tmax, st, nn)
            else: T, uy, uz, urc, th, e, ur = control(pn, tab, g, s, c, va, t, cd * dt, vc, tmax, st, nn)
            cmd[0] = T; cmd[1] = uy; cmd[2] = uz; cmd[3] = urc
        if nd > 0:
            buf[i % (nd + 1)] = cmd; tmax, I, Vb, pw = actuators(p, s, buf[(i + 1) % (nd + 1)], va[0], dt)
        else: tmax, I, Vb, pw = actuators(p, s, cmd, va[0], dt)
        if fk == 2 and t >= ft: s[13] = 0.0
        if i % every == 0:
            fill(p, log[k], t, s, c, cmd, va, w, th, e, ur, tmax, I, Vb, pw, R); k += 1
        s13, uy_, uz_, ur_ = s[13], s[14], s[15], s[16]
        if p.kge != 0: s[13] = s13 * (1 + p.kge * math.exp(-max(-s[2], 0.0) / 0.25))
        if fk == 1 and t >= ft: s[15] = 0.75 * uz_ + 0.25 * fv - 0.25 * ur_; s[16] = 0.875 * ur_ + 0.125 * fv - 0.125 * uz_      # the other 7 do not know about it
        rk4(p, s, w, dt); s[13], s[14], s[15], s[16] = s13, uy_, uz_, ur_
        if c[0] == DONE or s[2] > 0.5 or not np.isfinite(s[0]) or abs(s[1]) > 400: break
    R = rot(s[3:7]); fill(p, log[k], t, s, c, cmd, s[7:10] - R.T @ w, w, th, e, ur, tmax, I, Vb, pw, R); k += 1
    return log[:k], s, c

@njit(cache=True)
def fill(p, L, t, s, c, cmd, va, w, th, e, ur, tmax, I, Vb, pw, R):
    v = R @ s[7:10]; Vf, If, Tf = full_power(p, s[17])
    L[0] = t; L[1:4] = s[0:3]; L[4:8] = s[3:7]; L[8:11] = v; L[11] = s[13]; L[12:15] = s[14:17]; L[15] = math.hypot(math.hypot(va[0], va[1]), va[2])
    L[16] = c[0]; L[17] = th; L[18] = I; L[19] = Vb; L[20] = s[18]; L[21] = c[23] if p.kskew > 0 else max(abs(cmd[1]), abs(cmd[2])); L[22] = Tf / (p.m * G); L[23] = pw; L[24] = c[11]; L[25] = max(abs(cmd[3]), 0.0); L[26] = math.atan2(va[2], va[0])
