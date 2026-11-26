"""Hover pitch-attitude model of a tailsitter with exit vanes + PID baseline.

Model (single axis, small angles, translation ignored, linear vane lift):
    I * theta_ddot = M_vane(delta) + M_cg + M_gust
    M_vane = n * (0.5 rho V_s^2) * S_v * CL_alpha * delta * l_v
    M_cg   = m g d_cg            (constant torque from lateral payload CG offset)
    delta_dot = (sat(delta_cmd) - delta) / tau_servo
V_s is the slipstream velocity from sizing (momentum theory). The PID acts
on attitude error and commands vane deflection. This is a baseline for
later comparisons (e.g. the AI-control study), not a validated flight model.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

import config
from sizing import estimate


def vane_gain(cfg: dict, v: dict) -> float:
    """Vane control torque per radian of deflection [N m / rad]."""
    env, c, p = cfg["environment"], v["control"], v["propulsion"]
    w = estimate.total_mass(v) * env["g"]
    vs = estimate.exit_velocity(w, estimate.rotor_area(v), env["rho"],
                                cfg["layout"] == "ducted_single_rotor",
                                p["duct_expansion_ratio"])
    q = 0.5 * env["rho"] * vs ** 2
    return c["vane_count_pitch"] * q * c["vane_area_m2"] * c["vane_cl_alpha_per_rad"] * c["vane_arm_m"]


def simulate(cfg: dict, v: dict, cg_offset: bool = True) -> dict:
    s, pid, c = cfg["sim"], cfg["sim"]["pid"], v["control"]
    dt, n = s["dt_s"], int(s["duration_s"] / s["dt_s"])
    k_v = vane_gain(cfg, v)
    d_max = math.radians(c["vane_max_deflection_deg"])
    m_cg = (estimate.total_mass(v) * cfg["environment"]["g"] * c["payload_cg_offset_m"]
            if cg_offset else 0.0)
    m_gust = s["disturbance_torque_frac"] * k_v * d_max

    t = np.arange(n) * dt
    ref = np.where(t >= 0.2, math.radians(s["step_deg"]), 0.0)
    theta = np.zeros(n); q = np.zeros(n); delta = np.zeros(n); cmd = np.zeros(n)
    # Start from hover trim: the integrator already holds the vane deflection
    # that cancels the CG torque (the payload is installed before take-off).
    delta_trim = -m_cg / k_v
    delta[0] = cmd[0] = delta_trim
    integ = delta_trim / pid["ki"] if pid["ki"] else 0.0
    for i in range(1, n):
        err = ref[i - 1] - theta[i - 1]
        u_prev = cmd[i - 1]
        if abs(u_prev) < d_max - 1e-9 or np.sign(err) != np.sign(u_prev):
            # conditional integration (anti-windup): freeze while saturated
            integ = float(np.clip(integ + err * dt, -pid["integral_limit"], pid["integral_limit"]))
        # derivative on measurement (no derivative kick on reference steps)
        derr = -(theta[i - 1] - theta[i - 2]) / dt if i > 1 else 0.0
        cmd[i] = float(np.clip(pid["kp"] * err + pid["ki"] * integ + pid["kd"] * derr, -d_max, d_max))
        delta[i] = delta[i - 1] + dt * (cmd[i] - delta[i - 1]) / c["servo_time_constant_s"]
        gust = m_gust if s["disturbance_time_s"] <= t[i] < s["disturbance_time_s"] + s["disturbance_duration_s"] else 0.0
        acc = (k_v * delta[i] + m_cg + gust) / c["pitch_inertia_kgm2"]
        q[i] = q[i - 1] + acc * dt                     # semi-implicit Euler
        theta[i] = theta[i - 1] + q[i] * dt
    return {"t": t, "ref": ref, "theta": theta, "delta": delta, "cmd": cmd,
            "k_vane": k_v, "d_max": d_max, "delta_trim": delta_trim}


def metrics(r: dict, cfg: dict) -> dict:
    t, th, ref = r["t"], np.degrees(r["theta"]), np.degrees(r["ref"])
    step = cfg["sim"]["step_deg"]
    win = (t >= 0.2) & (t < cfg["sim"]["disturbance_time_s"])
    err = th[win] - ref[win]
    outside = np.where(np.abs(err) > 0.02 * step)[0]
    settle = (t[win][outside[-1]] - 0.2) if outside.size else 0.0
    return {
        "vane_torque_gain_nm_per_rad": round(r["k_vane"], 4),
        "trim_deflection_deg": round(math.degrees(r["delta_trim"]), 2),
        "authority_left_pct": round((1 - abs(r["delta_trim"]) / r["d_max"]) * 100, 1),
        "overshoot_pct": round(float(max(0.0, (th[win].max() - step) / step * 100)), 1),
        "settling_time_2pct_s": round(float(settle), 3),
        "rms_error_deg": round(float(np.sqrt(np.mean((th - ref)[t >= 0.2] ** 2))), 3),
        "peak_gust_deviation_deg": round(float(np.abs(th - ref)[t >= cfg["sim"]["disturbance_time_s"]].max()), 3),
        "saturation_fraction": round(float(np.mean(np.abs(r["cmd"]) >= r["d_max"] - 1e-9)), 3),
    }


def main(out_dir: str = "outputs") -> dict:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    cfg = config.load()
    name = cfg["meta"]["active_variant"]
    v = config.variant(cfg, name)
    runs = {"nominal_cg": simulate(cfg, v, cg_offset=False),
            "payload_cg_offset": simulate(cfg, v, cg_offset=True)}
    out = {k: metrics(r, cfg) for k, r in runs.items()}

    Path(out_dir).mkdir(exist_ok=True)
    fig, ax = plt.subplots(2, 1, figsize=(8, 6), sharex=True)
    r0 = runs["nominal_cg"]
    ax[0].plot(r0["t"], np.degrees(r0["ref"]), "k--", lw=1, label="reference")
    for k, r in runs.items():
        ax[0].plot(r["t"], np.degrees(r["theta"]), label=k)
        ax[1].plot(r["t"], np.degrees(r["delta"]), label=k)
    ax[1].axhline(math.degrees(r0["d_max"]), color="gray", lw=0.8, ls=":")
    ax[1].axhline(-math.degrees(r0["d_max"]), color="gray", lw=0.8, ls=":")
    ax[0].set_ylabel("pitch angle [deg]"); ax[1].set_ylabel("vane deflection [deg]")
    ax[1].set_xlabel("time [s]")
    ax[0].set_title(f"Hover pitch, PID baseline - {v['label']}\n"
                    "SIMULATION with illustrative parameters (not flight data)", fontsize=9)
    for a in ax:
        a.grid(alpha=0.3); a.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(Path(out_dir, "sim_hover_pitch.png"), dpi=130)
    Path(out_dir, "sim_metrics.json").write_text(json.dumps({"variant": name, **out}, indent=2))
    for k, m in out.items():
        print(f"[sim] {k}: {m}")
    return out


if __name__ == "__main__":
    main(*sys.argv[1:])
