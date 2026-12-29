"""LR1-A1 station plan along the body axis, with clearances (1-D only).

Fixes the a92555c clash ChatGPT found: the battery (140 to 560 mm) ran into the wing spar at the
root quarter chord (557.5 mm) and left 5 mm to the payload bay. Here the main spar sits at 30% root
chord (569 mm), the battery stops ahead of it and the payload bay moves 20 mm aft of it.
The CG target moves to 551 mm (8% margin on the fuselage-corrected, fan-off neutral point, see
lr1a1_stability.py). Stations only: cross-sections, harness, retention, cooling and payload removal
are NOT checked. Status: ESTIMATE.
Run: python3 lr1a1/lr1a1_packaging.py -> lr1a1/out/packaging.json
"""
import json
from pathlib import Path
from common import ROOT
import sys; sys.path.insert(0, str(ROOT / "lr1"))
import lr1a_cg as CG  # noqa: E402

CG.X_CG_TARGET = 0.551
CG.PAY_X = 0.635
SPAN = {"avionics_bay": (0.020, 0.110), "spar_tube_12mm": (0.563, 0.575), "payload_bay": (0.585, 0.685),
        "wing_rear_pin": (0.700, 0.710), "esc_in_tail_cone": (0.7625, 0.8375), "duct": (0.870, 1.000)}
MIN_GAP = 0.008   # m, wall, wiring and tolerance between neighbours [A]

if __name__ == "__main__":
    out = {"cg_target_m": CG.X_CG_TARGET, "payload_centre_m": CG.PAY_X}
    for mp in (0.10, 0.30):
        xb, m = CG.battery_centre(mp)
        spans = dict(SPAN); spans["battery_12S2P_21700"] = (xb - CG.BATT_L / 2, xb + CG.BATT_L / 2)
        order = sorted(spans.items(), key=lambda kv: kv[1][0])
        gaps = []
        for (n1, s1), (n2, s2) in zip(order, order[1:]):
            g = s2[0] - s1[1]
            gaps.append(dict(between=f"{n1} / {n2}", gap_mm=round(g * 1000, 1), ok=g >= MIN_GAP))
        out[f"payload_{int(mp*1000)}g"] = dict(total_kg=round(m, 3), battery_m=[round(v, 4) for v in spans["battery_12S2P_21700"]],
                                              stations=[(n, [round(a, 4), round(b, 4)]) for n, (a, b) in order], gaps=gaps,
                                              all_gaps_ok=all(g["ok"] for g in gaps))
    p = Path(__file__).with_name("out"); p.mkdir(exist_ok=True)
    (p / "packaging.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))
