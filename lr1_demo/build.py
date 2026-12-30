"""Build the self-contained LR1-A offline demonstration using Python 3."""
import copy
import csv
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "lr1a1"))
from common import SZ, evaluate_case  # noqa: E402
from lr1a1_energy import mission  # noqa: E402


def clamp(value, limit):
    return max(-limit, min(limit, value))


def response(mass, hover_w, inertia, lag, resistance, step=0.01):
    """Illustrative pitch dynamics on a virtual pivot, with a separate thrust plant."""
    angle = rate = integral = actual_torque = energy = 0.0
    weight = mass * SZ.G
    thrust = weight
    rows = []
    for tick in range(round(8 / step) + 1):
        t = tick * step
        target = math.radians(10 if 1 <= t < 4 else 0)
        error = target - angle
        unsat = 5.0 * error + 1.2 * integral - 1.55 * rate
        torque = clamp(unsat, 1.0)
        gust = -0.25 if 5 <= t < 5.35 else 0
        thrust_target = weight * (1.08 if 1 <= t < 4 else 1.0)
        power = hover_w * (thrust / weight) ** 1.5 + 20
        discriminant = 44.4 ** 2 - 4 * resistance * power
        voltage = (44.4 + math.sqrt(discriminant)) / 2 if discriminant >= 0 else None
        current = power / voltage if voltage is not None else None
        rows.append({
            "t": round(t, 4), "command": math.degrees(target), "pitch": math.degrees(angle),
            "torque": actual_torque, "thrust": thrust, "thrust_command": thrust_target,
            "power": power, "voltage": voltage, "current": current, "wh": energy,
            "saturated": unsat != torque, "disturbance": gust,
        })
        if unsat == torque or unsat * error < 0:
            integral += error * step
        rate += (actual_torque + gust - 0.30 * rate) * step / inertia
        angle += rate * step
        actual_torque += (torque - actual_torque) * -math.expm1(-step / lag)
        thrust += (thrust_target - thrust) * -math.expm1(-step / 0.15)
        energy += power * step / 3600
    return rows


def metrics(rows, step):
    rising = [r for r in rows if 1 <= r["t"] < 4]
    crossings = [next((r["t"] for r in rising if r["pitch"] >= level), None)
                 for level in (1, 9)]
    last_outside = max((r["t"] for r in rising if abs(r["pitch"] - 10) > 0.5),
                       default=1 - step)
    settled = last_outside + step
    return {
        "rise_s": round(crossings[1] - crossings[0], 3) if None not in crossings else None,
        "settling_s": round(settled - 1, 3) if settled + 0.25 <= 4 else None,
        "overshoot_deg": round(max(0, max(r["pitch"] for r in rising) - 10), 2),
        "gust_peak_deg": round(max(abs(r["pitch"]) for r in rows if r["t"] >= 5), 2),
        "saturated_s": round(sum(r["saturated"] for r in rows[:-1]) * step, 3),
    }


original_mass_breakdown = SZ.mass_breakdown


def mass_with_catalog_esc(design):
    return original_mass_breakdown(design) | {"esc": 0.310}


SZ.mass_breakdown = mass_with_catalog_esc
mission_rows = []
for original in SZ.DESIGNS[:2]:
    for name, pack_kg, nominal_wh in [
        ("5 Ah listing", 1.542, 222), ("LR1-A1 reference", 1.70, 306),
        ("300 Wh heavy screen", 2.08, 300),
    ]:
        for case in ("pessimistic", "central", "optimistic"):
            design = copy.copy(original)
            design.m_batt = pack_kg
            result = evaluate_case(design, case)
            result["E_usable_case_Wh"] = nominal_wh * 0.8
            vertical, station, transit_budget, radius = mission(result, 20, "hover", 1)
            travel = 2000 / result["cruise"]["V"] * (result["cruise"]["P"] + 20) / 3600
            mission_rows.append({
                "pack": name, "pack_kg": pack_kg, "nominal_wh": nominal_wh,
                "payload_g": round(original.m_payload * 1000), "case": case,
                "aircraft_kg": result["mass_kg"], "thrust_to_weight": result["T_over_W"],
                "hover_w": result["hover_W"], "cruise_w": result["cruise"]["P"],
                "speed_ms": result["cruise"]["V"], "vertical_wh": round(vertical, 2),
                "station_wh": round(station, 2), "travel_wh": round(travel, 2),
                "above_reserve_wh": round(transit_budget - travel, 2),
            })

nominal = next(r for r in mission_rows if r["pack"] == "5 Ah listing"
               and r["payload_g"] == 100 and r["case"] == "central")
runs = []
for name, inertia, lag, resistance in [
    ("Nominal assumptions", 0.27, 0.08, 0.035),
    ("Higher inertia only", 0.38, 0.08, 0.035),
    ("Slower actuator only", 0.27, 0.16, 0.035),
    ("Slower actuator and higher inertia", 0.38, 0.16, 0.035),
    ("Higher pack resistance only", 0.27, 0.08, 0.070),
]:
    args = (nominal["aircraft_kg"], nominal["hover_w"], inertia, lag, resistance)
    rows = response(*args)
    refined = response(*args, step=0.005)
    delta = max(abs(r["pitch"] - fine["pitch"]) for r, fine in zip(rows, refined[::2]))
    runs.append({"name": name, "rows": rows, "metrics": metrics(rows, 0.01),
                 "refined_metrics": metrics(refined, 0.005), "max_refinement_delta_deg": round(delta, 3)})
    assert all(math.isfinite(r["pitch"]) and r["voltage"] is not None for r in rows)

data = {"runs": runs, "mission": mission_rows}
for name in ("trim_points", "packaging", "stability"):
    data[name] = json.loads((ROOT / "lr1a1" / "out" / f"{name}.json").read_text())
(HERE / "LR1-A-demo.html").write_text(
    (HERE / "template.html").read_text().replace("/* EMBED_DATA */", json.dumps(data, allow_nan=False)),
    encoding="utf-8",
)
with (HERE / "mission_cases.csv").open("w", newline="") as stream:
    writer = csv.DictWriter(stream, mission_rows[0], lineterminator="\n")
    writer.writeheader()
    writer.writerows(mission_rows)
with (HERE / "pitch_trace.csv").open("w", newline="") as stream:
    writer = csv.DictWriter(stream, ["scenario", *runs[0]["rows"][0]], lineterminator="\n")
    writer.writeheader()
    for run in runs:
        writer.writerows({"scenario": run["name"], **row} for row in run["rows"])
for run in runs:
    print(run["name"], run["metrics"], "refinement max delta", run["max_refinement_delta_deg"])
