"""LR1-A mass and CG table, battery position and payload effect.

Status: ESTIMATE (masses are not weighed; stations are layout intent).
Target CG 554 mm from the nose = VLM neutral point 569 mm - 8% MAC (lr1_vlm_results.json).
Run: python3 lr1/lr1a_cg.py -> lr1/lr1a_cg.json
"""
import json
from pathlib import Path

X_CG_TARGET = 0.554
BATT_M, BATT_L = 1.70, 0.42      # 12S2P 21700, 24 cells, about 420 mm long [E]
PAY_X = 0.615                    # payload bay 565-665 mm, centre [A]
ITEMS = {                        # kg, station of the item's centre in m from the nose [E]
    "fan_unit": (0.710, 0.93),
    "duct_shroud_vanes_legs": (0.300, 0.94),
    "servos_vanes": (0.120, 0.92),
    "esc": (0.200, 0.80),
    "wiring_misc": (0.120, 0.60),
    "wing": (0.365, 0.60),
    "fuselage_shell": (0.451, 0.43),     # same value as lr1_sizing.py
    "fc_gnss_rx_telemetry": (0.150, 0.08),
    "companion_computer": (0.070, 0.12),
}

def battery_centre(m_pay):
    m = sum(v[0] for v in ITEMS.values()) + m_pay + BATT_M
    mom = sum(v[0] * v[1] for v in ITEMS.values()) + m_pay * PAY_X
    return (X_CG_TARGET * m - mom) / BATT_M, m

if __name__ == "__main__":
    out = {"target_cg_m": X_CG_TARGET, "items": {k: dict(kg=v[0], x_m=v[1]) for k, v in ITEMS.items()}}
    for mp in (0.10, 0.20, 0.30):
        xb, m = battery_centre(mp)
        out[f"payload_{int(mp*1000)}g"] = dict(total_kg=round(m, 3), battery_centre_m=round(xb, 3),
                                              battery_span_m=[round(xb - BATT_L / 2, 3), round(xb + BATT_L / 2, 3)])
    # CG shift if the battery is NOT moved when the relay goes from 100 g to 300 g
    xb, m1 = battery_centre(0.10)
    m3 = m1 + 0.20
    x3 = (X_CG_TARGET * m1 + 0.20 * PAY_X) / m3
    out["cg_shift_100_to_300g_without_battery_move_mm"] = round((x3 - X_CG_TARGET) * 1000, 1)
    out["battery_slide_per_mm_cg_mm"] = round((m1 / BATT_M), 2)
    Path(__file__).with_name("lr1a_cg.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))
