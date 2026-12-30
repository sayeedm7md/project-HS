"""Recompute LR1-A1 energy and CG with the selected catalog masses."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "lr1a1"))
from common import SZ, evaluate_case
from lr1a1_energy import mission
from lr1a1_packaging import CG

battery_kg = 1.542
esc_kg = 0.310
original_breakdown = SZ.mass_breakdown
def breakdown(design):
    return original_breakdown(design) | {"esc": esc_kg}

SZ.mass_breakdown = breakdown
CG.ITEMS["esc"] = (esc_kg, 0.800)
CG.BATT_M = battery_kg
# Claude's hypothetical full-throttle screen. I scales as V² and V = Voc - R I.
reference_v = 44.4
resistance_ohm = 0.035
current_coefficient = 112 / reference_v**2
terminal_v = 2 * reference_v / (
    1 + (1 + 4 * resistance_ohm * current_coefficient * reference_v)**0.5
)
thrust_factor = (terminal_v / reference_v)**2
results = []
for design in SZ.DESIGNS[:2]:
    design.m_batt = battery_kg
    centre, _ = CG.battery_centre(design.m_payload)
    for case in ("pessimistic", "central", "optimistic"):
        result = evaluate_case(design, case)
        result["E_usable_case_Wh"] = 222 * 0.80
        _, _, remaining, _ = mission(result, 20, "hover", 1)
        transit_wh = 2000 / result["cruise"]["V"] * (result["cruise"]["P"] + 20) / 3600
        results.append(dict(
            payload_g=round(design.m_payload * 1000), case=case,
            aircraft_kg=result["mass_kg"], thrust_to_weight=result["T_over_W"],
            thrust_to_weight_sag=round(SZ.max_thrust_N(SZ.FANS[design.fan], SZ.RHO_HOT)
                                       * thrust_factor / (result["mass_kg"] * SZ.G), 2),
            above_reserve_wh=round(remaining - transit_wh, 2),
            battery_centre_mm=round(centre * 1000, 1),
        ))
(HERE / "mission.json").write_text(json.dumps(results, indent=2) + "\n")
print((HERE / "mission.json").read_text())
