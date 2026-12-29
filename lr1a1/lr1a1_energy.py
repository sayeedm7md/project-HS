"""LR1-A1 mission energy with one battery state across all phases.

Corrections against a92555c (ChatGPT review accd20d): central case is the headline, a continuous
avionics + relay load is charged in every phase, vertical time is the coded 110 s, and a deficit is
reported as a negative number instead of being clipped to zero.
Status: ESTIMATE. Run: python3 lr1a1/lr1a1_energy.py -> lr1a1/out/energy_cases.csv
"""
import csv
from pathlib import Path
from common import SZ, CASES, T_VERTICAL_S, evaluate_case

AUX_W = (0.0, 10.0, 20.0)   # hypothetical continuous electrical load (flight controller, radios, relay) [A]
STATIONS = [("none", 0), ("orbit", 10), ("orbit", 20), ("orbit", 30), ("hover", 1), ("hover", 2), ("hover", 5)]

def mission(r, aux, mode, minutes):
    E = r["E_usable_case_Wh"]
    reserve = 0.20 * E
    P_h, P_c, V = r["hover_W"], r["cruise"]["P"], r["cruise"]["V"]
    e_vert = (1.10 * P_h + aux) * T_VERTICAL_S / 3600
    p_station = {"none": 0.0, "orbit": 1.15 * P_c, "hover": P_h}[mode]
    e_station = (p_station + aux) * minutes / 60
    e_transit = E - reserve - e_vert - e_station          # may be negative: deficit
    t_transit_h = e_transit / (P_c + aux)
    radius_km = t_transit_h * V * 3.6 / 2
    return e_vert, e_station, e_transit, radius_km

if __name__ == "__main__":
    out = Path(__file__).with_name("out"); out.mkdir(exist_ok=True)
    rows = []
    for d in SZ.DESIGNS[:2]:
        for case in CASES:
            r = evaluate_case(d, case)
            for aux in AUX_W:
                for mode, mins in STATIONS:
                    ev, es, et, rad = mission(r, aux, mode, mins)
                    rows.append(dict(payload_g=round(d.m_payload * 1000), case=case, aux_W=aux, station=mode,
                                     minutes=mins, usable_Wh=round(r["E_usable_case_Wh"], 1),
                                     vertical_Wh=round(ev, 1), station_Wh=round(es, 1), transit_Wh=round(et, 1),
                                     radius_km=round(rad, 1), feasible=et > 0, hover_W=r["hover_W"],
                                     cruise_W=round(r["cruise"]["P"], 1), V_cruise=r["cruise"]["V"],
                                     V_stall_CL105=round(r["V_stall_aligned"], 1)))
    with open(out / "energy_cases.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    for r in rows:
        if r["case"] == "central" and r["aux_W"] in (0.0, 20.0):
            print(r["payload_g"], r["aux_W"], r["station"], r["minutes"], r["transit_Wh"], r["radius_km"])
