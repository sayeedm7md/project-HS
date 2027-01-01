"""LR1-A central case audit. Run with Python from any directory. No measured inputs."""
import csv
import sys
from math import isclose
import lr1_sizing as sizing


def cases():
    for design in sizing.DESIGNS[:2]:
        base = sizing.evaluate(design)
        central = next(r for r in sizing.sensitivity(design) if r["case"] == "central")
        hover = sizing.hover_power(sizing.FANS[design.fan],
            sum(sizing.mass_breakdown(design).values()) * sizing.G, sizing.RHO_HOT)
        usable = design.m_batt * central["batt_Whkg"] * design.batt_usable
        vertical_s = 110  # inherited time allowance
        cruise = central["cruise_W"]
        for aux in (0, 20):  # hypothetical continuous electrical load in W
            for mode, minutes, watts in (("none", 0, 0), ("orbit", 20, 1.15 * cruise),
                                         ("hover", 2, hover), ("hover", 5, hover)):
                remaining = (usable * 0.8 - (1.10 * hover + aux) * vertical_s / 3600
                             - (watts + aux) * minutes / 60)
                if mode == "none" and aux == 0:
                    assert isclose(hover, base["hover_W"], abs_tol=0.51)
                yield (round(design.m_payload * 1000), aux, mode, minutes,
                       round(remaining, 2), "DEFICIT" if remaining < 0 else
                       round(60 * remaining / (cruise + aux), 2))


if __name__ == "__main__":
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["payload_g", "aux_W", "station", "minutes", "transit_budget_Wh",
                     "combined_transit_minutes_or_deficit"])
    writer.writerows(cases())
