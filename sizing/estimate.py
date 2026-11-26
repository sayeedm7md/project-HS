"""First-order sizing: mass build-up, hover power (momentum theory),
cruise power (parabolic drag polar) and endurance.

Assumptions (state them in the report):
- Ideal hover power from actuator-disk momentum theory.
  Open rotor:   P_i = T^1.5 / sqrt(2 rho A)
  Ducted rotor: P_i = T^1.5 / sqrt(4 sigma rho A), sigma = A_exit/A_rotor
  (duct carries part of the thrust; see Pereira 2008, Leishman 2006).
- Actual shaft power = P_i / FM; electrical/fuel power = shaft / efficiency.
- Forward flight: D = q S (CD0 + CL^2 / (pi AR e)), L = W (wing-borne).
All results inherit the "illustrative" status of the config inputs.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import config


def total_mass(v: dict) -> float:
    return float(sum(v["mass_kg"].values()))


def rotor_area(v: dict) -> float:
    return math.pi * (v["geometry"]["rotor_diameter_m"] / 2) ** 2


def ideal_hover_power(thrust_n: float, area_m2: float, rho: float,
                      ducted: bool, sigma: float = 1.0) -> float:
    if ducted:
        return thrust_n ** 1.5 / math.sqrt(4 * sigma * rho * area_m2)
    return thrust_n ** 1.5 / math.sqrt(2 * rho * area_m2)


def exit_velocity(thrust_n: float, area_m2: float, rho: float,
                  ducted: bool, sigma: float = 1.0) -> float:
    """Slipstream velocity over the vanes (far wake for open rotor,
    duct exit for ducted rotor)."""
    if ducted:
        return math.sqrt(thrust_n / (rho * sigma * area_m2))
    v_i = math.sqrt(thrust_n / (2 * rho * area_m2))
    return 2 * v_i


def cruise_power(v: dict, weight_n: float, rho: float) -> float:
    g, a = v["geometry"], v["aero"]
    s = g["wing_span_m"] * g["wing_chord_m"]
    ar = g["wing_span_m"] ** 2 / s
    q = 0.5 * rho * a["cruise_speed_ms"] ** 2
    cl = weight_n / (q * s)
    cd = a["cd0"] + cl ** 2 / (math.pi * ar * a["oswald_e"])
    drag = q * s * cd
    return drag * a["cruise_speed_ms"] / a["propulsive_efficiency"]


def run(cfg: dict, name: str) -> dict:
    v = config.variant(cfg, name)
    env = cfg["environment"]
    ducted = cfg["propulsor"] == "ducted_fan"
    p = v["propulsion"]
    m = total_mass(v)
    w = m * env["g"]
    a = rotor_area(v)
    p_ideal = ideal_hover_power(w, a, env["rho"], ducted, p["duct_expansion_ratio"])
    p_shaft = p_ideal / p["figure_of_merit"]
    p_hover = p_shaft / p["motor_esc_efficiency"]
    p_cruise = cruise_power(v, w, env["rho"]) / p["motor_esc_efficiency"]

    e = v["energy"]
    if e["type"] == "electric":
        energy_wh = e["battery_wh"] * e["usable_fraction"]
    else:  # fuel: BSFC maps fuel mass to engine-output (shaft) energy;
        # p_hover/p_cruise are already engine-output powers (shaft / transmission eff.)
        energy_wh = e["fuel_kg"] * e["usable_fraction"] / e["bsfc_kg_per_kwh"] * 1000

    return {
        "variant": name,
        "label": v["label"],
        "validated": v["validated"],
        "propulsor": cfg["propulsor"],
        "status": cfg["meta"]["status"],
        "mass_kg": round(m, 3),
        "weight_n": round(w, 2),
        "disk_loading_n_m2": round(w / a, 1),
        "hover_power_ideal_w": round(p_ideal, 1),
        "hover_power_input_w": round(p_hover, 1),
        "slipstream_velocity_ms": round(exit_velocity(w, a, env["rho"], ducted,
                                                      p["duct_expansion_ratio"]), 2),
        "cruise_power_input_w": round(p_cruise, 1),
        "hover_endurance_min": round(energy_wh / p_hover * 60, 1),
        "cruise_endurance_min": round(energy_wh / p_cruise * 60, 1),
        "max_thrust_n": round(w * p["max_thrust_to_weight"], 1),
    }


def main(out_dir: str = "outputs") -> list[dict]:
    cfg = config.load()
    results = [run(cfg, n) for n in cfg["variants"]]
    Path(out_dir).mkdir(exist_ok=True)
    Path(out_dir, "sizing.json").write_text(json.dumps(results, indent=2))
    for r in results:
        print(f"[sizing] {r['label']}")
        for k in ("mass_kg", "hover_power_input_w", "hover_endurance_min",
                  "cruise_endurance_min", "slipstream_velocity_ms"):
            print(f"    {k:26s} {r[k]}")
    return results


if __name__ == "__main__":
    main(*sys.argv[1:])
