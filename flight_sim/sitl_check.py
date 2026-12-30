"""Cross-check with real autopilot code: ArduPlane 4.7.3 (software in the loop) flies this force model through its JSON physics link.
Usage: python sitl_check.py KEY path/to/arduplane [seconds]. Writes results/KEY_sitl.json and logs/KEY_sitl.npz.
ArduPlane does its own estimation, control and mission logic; only the physics is ours."""
import json, math, os, socket, struct, subprocess, sys, tempfile, threading, time
from pathlib import Path
import numpy as np
os.environ["MAVLINK20"] = "1"
from pymavlink import mavutil
import model as M, trials as TR
HERE = Path(__file__).resolve().parent
INST = int(os.environ.get('SITL_INSTANCE', 0))          # separate ports, so several runs can go side by side
HOME = (33.3, 44.4, 34.0)

PARAM = dict(ARMING_CHECK=0, ARMING_SKIPCHK=-1, Q_ENABLE=1, Q_FRAME_CLASS=10, Q_TAILSIT_ENABLE=1, Q_TAILSIT_ANGLE=60, Q_TAILSIT_ANG_VT=60, Q_TAILSIT_RAT_FW=60, Q_TAILSIT_RAT_VT=90, Q_TAILSIT_THR_VT=8, RLL_RATE_P=0.05, RLL_RATE_I=0.05, RLL_RATE_D=0.0, RLL_RATE_FF=0.10, Q_TRANSITION_MS=3000,
             SERVO1_FUNCTION=4, SERVO2_FUNCTION=19, SERVO3_FUNCTION=70, SERVO4_FUNCTION=21, SERVO1_MIN=1000, SERVO1_MAX=2000, SERVO2_MIN=1000, SERVO2_MAX=2000, SERVO3_MIN=1000, SERVO3_MAX=2000, SERVO4_MIN=1000, SERVO4_MAX=2000,
             Q_TAILSIT_VHGAIN=1.0, Q_TAILSIT_GSCMSK=1, Q_A_RAT_PIT_P=0.35, Q_A_RAT_PIT_I=0.35, Q_A_RAT_PIT_D=0.012, Q_A_RAT_RLL_P=0.35, Q_A_RAT_RLL_I=0.35, Q_A_RAT_RLL_D=0.012, Q_A_RAT_YAW_P=0.30, Q_A_RAT_YAW_I=0.10, Q_A_RAT_YAW_D=0.0,  # in hover the copter roll axis is the aircraft yaw axis
            
             Q_A_ANG_PIT_P=4.0, Q_A_ANG_RLL_P=4.0, Q_A_ANG_YAW_P=3.0, Q_M_THST_HOVER=0.75, Q_M_THST_EXPO=0.0, Q_M_SPIN_MIN=0.10, Q_M_SPIN_ARM=0.05, Q_ANGLE_MAX=3000, Q_WP_SPEED=400, Q_WP_SPEED_UP=200, Q_WP_SPEED_DN=150,
             AIRSPEED_CRUISE=20.5, AIRSPEED_MIN=17.5, AIRSPEED_MAX=28, TRIM_THROTTLE=8, THR_MAX=100, ARSPD_USE=1, ARSPD_TYPE=100, PTCH_LIM_MAX_DEG=25, PTCH_LIM_MIN_DEG=-20, WP_RADIUS=40, Q_TKOFF_FAIL_SCL=0, Q_ASSIST_SPEED=-1, FS_LONG_ACTN=0, FS_SHORT_ACTN=3, THR_FAILSAFE=0, BATT_MONITOR=0, SIM_WIND_SPD=0)

class Physics(threading.Thread):
    """Answers every servo packet with one physics step (lock step, so speed does not matter)."""
    def __init__(self, key, tend):
        super().__init__(daemon=True); self.p = TR.nominal(key)[0]; self.tend = tend; self.log = []; self.t = 0.0; self.stop = False
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); self.sock.bind(("127.0.0.1", 9002 + 10 * INST)); self.sock.settimeout(1.0); self.note = ""
    def run(self):
        p = self.p; s = np.zeros(M.NS); s[3] = s[5] = math.sqrt(0.5); s[13] = 0.04 * p.m * M.G; last = None; Z = np.zeros(3); fc0 = None
        while not self.stop:
            try: b, a = self.sock.recvfrom(256)
            except socket.timeout: continue
            magic, rate, fc = struct.unpack("<HHI", b[:8]); pwm = struct.unpack("<16H", b[8:40])
            if magic != 18458: continue
            dt = 1.0 / max(rate, 200); n = max(int(round(dt / 0.0025)), 1); h = dt / n
            u = [(x - 1500) / 500 if x else 0.0 for x in pwm]; thr = max((pwm[2] - 1000) / 1000, 0.0) if pwm[2] else 0.0
            R = M.rot(s[3:7]); v0 = R @ s[7:10]
            for _ in range(n):
                tmax = M.full_power(p, s[17])[2]; cmd = np.array([thr * tmax, -u[3], u[1], u[0]]); M.actuators(p, s, cmd, s[7], h)
                M.rk4(p, s, Z, h)
                if s[2] >= 0:                                    # on the pad: legs hold it upright until thrust lifts it
                    R = M.rot(s[3:7]); v = R @ s[7:10]
                    if v[2] >= 0: s[2] = 0.0; s[7:13] = 0; s[3:7] = 0; s[3] = s[5] = math.sqrt(0.5)
            self.t += dt; R = M.rot(s[3:7]); v = R @ s[7:10]; F, _ = M.total(p, s[7:10].copy(), s[10:13].copy(), s[13], s[14], s[15], s[16]); acc = F / p.m
            if s[2] >= 0: acc = R.T @ np.array([0, 0, -M.G])
            out = dict(timestamp=self.t, imu=dict(gyro=s[10:13].tolist(), accel_body=acc.tolist()), position=s[0:3].tolist(), quaternion=s[3:7].tolist(), velocity=v.tolist(), airspeed=float(max(s[7], 0.0)))
            self.sock.sendto(("\n" + json.dumps(out) + "\n").encode(), a)
            k = int(self.t / 0.05)
            if k != last:
                last = k; V, I, _ = M.full_power(p, s[17])
                self.log.append([self.t, *s[0:7], *v, s[13], *s[14:17], float(np.linalg.norm(s[7:10])), s[18]])

def main(key, exe, tend):
    ph = Physics(key, tend); ph.start(); d = tempfile.mkdtemp(); f = Path(d) / "p.parm"; f.write_text("\n".join(f"{k} {v}" for k, v in PARAM.items()))
    lg = open(Path(d) / "sitl.txt", "w"); pr = subprocess.Popen([exe, "--model", "JSON:127.0.0.1", "--speedup", "20", "--defaults", str(f), "-w", "--home", f"{HOME[0]},{HOME[1]},{HOME[2]},0", f"-I{INST}"], cwd=d, stdout=lg, stderr=subprocess.STDOUT)
    msgs = []; modes = []
    try:
        m = mavutil.mavlink_connection(f"tcp:127.0.0.1:{5760 + 10 * INST}", retries=20, autoreconnect=False); m.wait_heartbeat(timeout=60)
        def pump(cond, wall):
            e = time.time() + wall
            while time.time() < e:
                x = m.recv_match(blocking=True, timeout=0.5)
                if x is None: continue
                if x.get_type() == "STATUSTEXT": msgs.append((round(ph.t, 1), x.text)); print(round(ph.t, 1), x.text, flush=True)
                if x.get_type() == "HEARTBEAT" and x.get_srcComponent() == 1: m.target_system = x.get_srcSystem()
                if cond(x): return True
            return False
        m.mav.request_data_stream_send(m.target_system, 1, 0, 4, 1)
        N = 1000 / 111319.5; q = lambda c, x=0, y=0, z=0, p1=0, p2=0: (c, p1, p2, x, y, z)
        items = [q(16), q(84, HOME[0], HOME[1], 60), q(3000, p1=4), q(16, HOME[0] + 1.0 * N * 111319.5 / 110920, HOME[1], 60), q(3000, p1=3), q(19, HOME[0] + N * 111319.5 / 110920, HOME[1], 60, p1=60), q(3000, p1=4), q(16, HOME[0], HOME[1], 60), q(85, HOME[0], HOME[1], 0)]
        pump(lambda x: ph.t > 25, 60)
        m.mav.mission_count_send(m.target_system, 1, len(items), 0); got = 0
        def feed(x):
            if x.get_type() in ("MISSION_REQUEST", "MISSION_REQUEST_INT"):
                c, p1, p2, la, lo, al = items[x.seq]; m.mav.mission_item_int_send(m.target_system, 1, x.seq, 3, c, 0, 1, p1, p2, 0, 0, int(la * 1e7), int(lo * 1e7), al, 0)
            if x.get_type() == "MISSION_ACK": print("ack", x.type, flush=True)
            if x.get_type() in ("MISSION_REQUEST", "MISSION_REQUEST_INT"): print("asked", x.seq, end=" ")
            return x.get_type() == "MISSION_ACK"
        print("mission accepted", pump(feed, 30)); pump(lambda x: ph.t > 45, 90)
        m.set_mode("QLOITER"); pump(lambda x: ph.t > 47, 10); m.mav.command_long_send(m.target_system, 1, 400, 0, 1, 21196, 0, 0, 0, 0, 0); pump(lambda x: ph.t > 50, 10)
        m.set_mode("AUTO"); m.mav.command_long_send(m.target_system, 1, 300, 0, 0, 0, 0, 0, 0, 0, 0)
        pump(lambda x: ph.t > tend or (ph.t > 60 and ph.log[-1][3] > -0.05), 400)
    finally: ph.stop = True; pr.kill()
    L = np.array(ph.log); (HERE / "logs").mkdir(exist_ok=True); np.savez_compressed(HERE / f"logs/{key}_sitl{INST or ''}.npz", log=L.astype(np.float32)); json.dump(dict(entry=key, messages=msgs), open(HERE / f"logs/{key}_sitl{INST or ''}.json", "w"))
    print((Path(d) / "sitl.txt").read_text()[-600:])
    for r in L[:: max(len(L) // 45, 1)]: print("t%6.1f n%7.1f e%6.1f h%6.1f nose %5.1f air%5.1f T%5.1f u %5.2f %5.2f %5.2f" % (r[0], r[1], r[2], -r[3], math.degrees(math.asin(np.clip(2 * (r[4] * r[6] - r[5] * r[7]), -1, 1))), r[15], r[11], *r[12:15]))
# extra NAME=VALUE arguments override parameters, for tuning trials
if __name__ == "__main__":
    PARAM.update({a.split("=")[0]: float(a.split("=")[1]) for a in sys.argv[4:]}); main(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 420.0)
