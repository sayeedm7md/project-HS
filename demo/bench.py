"""The stand the committee sees: hand tilt -> MPU6050 -> ESP32 -> servos -> vanes, with the battery that feeds it.
1,000 virtual builds, tests B1 to B7 of STANDARDS.md. Writes results/bench.json. Values marked [E] are estimates."""
import json, math
from pathlib import Path
import numpy as np
import parts as Q
HERE = Path(__file__).resolve().parent; N = 1000; DT = 0.001; rng = np.random.default_rng(77)
U = lambda lo, hi: rng.uniform(lo, hi, N)

# one draw per build
speed = 600.0 * U(0.6, 1.0)                 # deg/s; maker 0.10 s per 60 deg without load, slower under load [E]
tau = U(0.010, 0.025)                       # servo electronics and start-up lag, s [E]
play = U(0.2, 1.0)                          # total play in gears and rod, deg at the vane [E]
offset = rng.normal(0, 0.5, N)              # horn set by hand and trimmed in software, deg [E]
gyro_n, acc_n = U(0.03, 0.08), U(0.15, 0.4) # sensor noise, deg/s and deg per sample [E, data sheet class]
bias = rng.normal(0, 0.3, N)                # gyro offset left after calibration at start, deg/s [E]
level = rng.normal(0, 0.4, N)               # sensor glued slightly crooked and zeroed at start, deg [E]
cap = U(1.6, 2.6); rcell = U(0.05, 0.09)    # Ah and ohm per cell; the label says 5 Ah, which no 18650 has [E]
GAIN = 1.0                                  # vane degrees per degree of tilt, limited to 25
FS, FILT = 200, 0.98                        # control loop Hz, share of the gyro in the angle filter

def chain(tilt, T):
    """tilt(t) in deg -> vane angle of every build. PWM is refreshed 50 times a second."""
    n = int(T / DT); est = tilt(0.0) + level * 0; cmd = np.zeros(N); pwm = np.zeros(N); lag = np.zeros(N); srv = np.zeros(N); vane = np.zeros(N); out = np.zeros((n, N)); mov = np.zeros((n, N)); old = tilt(0.0); ph = rng.integers(0, 20, N)
    for i in range(n):
        t = i * DT
        if i % int(1 / FS / DT) == 0:
            a = tilt(t); rate = (a - old) * FS + bias + gyro_n * rng.standard_normal(N); old = a
            est = FILT * (est + rate / FS) + (1 - FILT) * (a + level + acc_n * rng.standard_normal(N)); cmd = np.clip(GAIN * est, -25, 25)
        k = (i + ph) % 20 == 0; new = np.round(cmd / 0.09) * 0.09                             # 1 us of pulse is 0.09 deg
        pwm = np.where(k & (np.abs(new - pwm) > 0.18), new, pwm)                              # 2 us dead band [E]
        lag += (pwm - lag) * DT / tau; d = np.clip(lag - srv, -speed * DT, speed * DT); srv = srv + d
        vane = np.clip(vane, srv - play / 2, srv + play / 2); out[i] = vane + offset; mov[i] = np.abs(d) / DT
    return out, mov

def step(t): return 0.0 if t < 0.5 else 20.0 * min((t - 0.5) / 0.05, 1.0)                    # a quick hand tilt, 20 deg in 0.05 s
def wave(t): return 25.0 * math.sin(2 * math.pi * 1.0 * t)                                   # continuous shaking, 1 per second

def main():
    v, _ = chain(step, 3.0); base = v[300:500].mean(0); t90 = np.array([np.argmax(v[500:, j] - base[j] >= 18.0) for j in range(N)]) * DT
    end = v[2500:]; err = np.abs(end.mean(0) - 20.0); s, _ = chain(lambda t: 0.0, 3.0); shake = s[1000:].std(0)
    # vane lag as the flight simulation models it (first order, 0.08 s): the same step through that lag, from the end of the hand movement
    x = 0.0; t = 0.0
    while x < 0.9: x += (1 - x) * DT / 0.08; t += DT
    w, mv = chain(wave, 6.0); mv = mv[2000:]
    # electric load, everything moving. 0.35 A per servo at full speed, 0.01 A at rest [E]; ESP32 0.25 A; motor 6 V, 0.7 A with a printed fan [E]
    i5 = 6 * (0.01 + 0.35 * mv / 600.0) + 0.25 + 0.05; p5 = 5 * i5 / 0.88; pm = 0.7 * (6.0 + 2.0) + 0.1                  # L298N loses about 2 V
    ptot = p5 + pm; r = 3 * rcell + 0.10                                                                              # wires, switch, fuse, protection board 0.10 ohm [E]
    I = lambda V0, P: (V0 - np.sqrt(np.maximum(V0 ** 2 - 4 * r * P, 0))) / (2 * r)
    stall = 5 * (6 * 0.7 + 0.3) / 0.88 + pm; Vlow = 3 * 3.5; i_low = I(Vlow, ptot); one = np.array([i_low[k:k + 1000].mean(0) for k in range(0, 3000, 250)]).max(0); vmin = Vlow - r * I(Vlow, np.full(N, stall))
    mean_i = I(3 * 3.7, ptot.mean(0)); minutes = 60 * 0.8 * cap / mean_i
    # tipping: 300 x 300 mm base; model 0.25 m above the base plate, wing 0.40 m to the side, push downward or sideways at wing height
    model = sum(p[3] for p in Q.PARTS if p[1] == "both") / 1e3 + 0.22; base_m = 1.5; h = 0.30; F = (model + base_m) * 9.81 * 0.15 / h
    lim = [("B1", "tilt to 90% of vane movement, s", t90, 0.30, -1), ("B2", "vane error once still, deg", err, 2.0, -1), ("B3", "vane shake, deg rms", shake, 0.5, -1), ("B4", "lowest battery voltage, all servos stalled, V", vmin, 9.0, 1), ("B5", "battery current over 1 s, A", one, 3.0, -1), ("B6", "run time, min", minutes, 45.0, 1), ("B7", "push that tips the stand, N", np.full(N, F), 5.0, 1)]
    res = {k: dict(what=n, median=round(float(np.median(x)), 3), worst_5pct=round(float(np.percentile(x, 95 if s < 0 else 5)), 3), limit=l, pass_rate=round(float(np.mean(s * (x - l) >= 0)), 3), passed=bool(np.mean(s * (x - l) >= 0) >= 0.95)) for k, n, x, l, s in lim}
    res["link_to_flight_model"] = dict(stand_90pct_after_tilt_ends_s=round(float(np.median(t90)) - 0.05, 3), flight_model_90pct_s=round(t, 3))
    res["stall_current_A"] = round(float(np.median(I(Vlow, np.full(N, stall)))), 2); res["base"] = "300 x 300 mm, 1.5 kg [E]"
    json.dump(res, open(HERE / "results/bench.json", "w"), indent=1); print(json.dumps(res, indent=1))
if __name__ == "__main__": main()
