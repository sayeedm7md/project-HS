"""LR1-A1 shared helpers. Loads lr1/ models unchanged (a92555c baseline) and applies LR1-A1 corrections
by parameter, never by editing the old files."""
import sys, math, copy
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "lr1"))
import lr1_sizing as SZ  # noqa: E402

CLMAX_3D = 1.05          # aligned: lr1_sizing.py used 1.15 for stall, lr1_transition.py used 1.05 [E]
T_VERTICAL_S = 110.0     # as coded in lr1_sizing.py (the a92555c note said "about 120 s") [A]
CASES = {                # cruise fan+motor+ESC efficiency, drag factor, pack Wh/kg [A]
    "pessimistic": (0.40, 1.35, 150.0),
    "central": (0.52, 1.15, 180.0),
    "optimistic": (0.65, 1.00, 200.0),
}

def evaluate_case(design, case, rho=SZ.RHO_HOT):
    """Run lr1_sizing.evaluate under one case without changing lr1_sizing.py on disk."""
    eta, k, whkg = CASES[case]
    keep = (SZ.ETA_CRUISE_FAN, SZ.drag_area_parasite, SZ.wing_cd0)
    SZ.ETA_CRUISE_FAN = eta
    base_d, base_w = keep[1], keep[2]
    SZ.drag_area_parasite = lambda d_, V, r_: base_d(d_, V, r_) * k
    SZ.wing_cd0 = lambda Re: base_w(Re) * k
    d = copy.copy(design); d.batt_Whkg = whkg
    try:
        r = SZ.evaluate(d, rho)
    finally:
        SZ.ETA_CRUISE_FAN, SZ.drag_area_parasite, SZ.wing_cd0 = keep
    W = r["mass_kg"] * SZ.G
    r["V_stall_aligned"] = math.sqrt(2 * W / (rho * design.S * CLMAX_3D))
    r["E_usable_case_Wh"] = d.m_batt * whkg * d.batt_usable
    return r
