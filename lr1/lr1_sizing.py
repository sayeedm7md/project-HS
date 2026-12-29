"""LR1: mission-first sizing of a single-duct electric tail-sitter relay UAV.

Status of every result: ESTIMATE (first-order models, no measured data from
this airframe). Nothing here is validation. Each input carries a tag:
  [S] sourced (see lr1/LR1_design_note.md, source table)
  [E] engineering estimate (reasoned, not measured)
  [A] assumption (chosen, must be confirmed by the team)

Run:  python3 lr1/lr1_sizing.py   -> prints tables, writes lr1/lr1_results.json
"""
from __future__ import annotations
import json, math
from dataclasses import dataclass, asdict, field
from pathlib import Path

G = 9.80665
RHO_ISA = 1.225          # [S] ISA sea level
RHO_HOT = 1.11           # [E] about 45 C at Baghdad elevation (~35 m), hot-day design

# ---------------------------------------------------------------- fans
# Bench figures as listed by sellers (not independent tests).
FANS = {
    # [S] JP Hobby 120 mm 12-blade, 12S, turbines-rc.com listing: 7.5 kg at 44.4 V, 4972 W, 710 g with lip
    "EDF120": dict(D=0.120, d_hub=0.055, T_kgf=7.5, P_W=4972.0, V=44.4, m=0.710, OD=0.136, L=0.080),
    # [S] Dr. Mad Thrust 90 mm 12-blade, 6S, hobbyking.com listing: 3.40 kg max, 2350 W max, 645 g
    "EDF90": dict(D=0.090, d_hub=0.040, T_kgf=3.40, P_W=2350.0, V=22.2, m=0.645, OD=0.104, L=0.075),
}
# d_hub: [A] not listed by either seller; 120 mm motor is 42-50 mm (seller conflict) -> 55 mm hub assumed.

def fan_area(f):  # annulus exit area, sigma=1 assumed [A]
    return math.pi / 4 * (f["D"] ** 2 - f["d_hub"] ** 2)

def fan_static_eff(f, rho=RHO_ISA):
    """Overall electric->jet efficiency implied by the seller bench point [E]."""
    T = f["T_kgf"] * G
    Ae = fan_area(f)
    Pid = 0.5 * T * math.sqrt(T / (rho * Ae))
    return Pid / f["P_W"]

INSTALL_LOSS = 0.90      # [E] thrust kept after fuselage inlet blockage + vanes (Graf 2005: lip/flow sensitivity)
T_MARGIN = 1.25          # [S] US 9365290: "preferably 25% more thrust than the maximum vehicle weight"

def hover_power(f, W_N, rho):
    """Electrical power to hover at thrust W (momentum theory, calibrated eff)."""
    Ae = fan_area(f)
    T_raw = W_N / INSTALL_LOSS
    Pid = 0.5 * T_raw * math.sqrt(T_raw / (rho * Ae))
    return Pid / fan_static_eff(f)

def max_thrust_N(f, rho):
    return f["T_kgf"] * G * (rho / RHO_ISA) * INSTALL_LOSS   # thrust ~ rho at fixed rpm [E]

ETA_CRUISE_FAN = 0.65    # [A] fan aero x motor x ESC at part throttle; static bench value is ~0.6
def cruise_power(f, T_N, V, rho):
    """Electrical power for net thrust T at airspeed V (ideal duct momentum + eff)."""
    Ae = fan_area(f)
    # T = rho Ae Ve (Ve - V)  -> Ve
    a = rho * Ae
    Ve = (V + math.sqrt(V * V + 4 * T_N / a)) / 2
    P_jet = 0.5 * rho * Ae * Ve * (Ve ** 2 - V ** 2)
    eta_p = 2 * V / (V + Ve)
    return P_jet / ETA_CRUISE_FAN, eta_p, Ve

# ---------------------------------------------------------------- design
@dataclass
class Design:
    name: str
    fan: str
    L_total: float           # nose to duct exit, m
    d_fus: float             # fuselage max diameter, m
    span: float              # m
    c_root: float            # m
    taper: float             # tip/root
    m_payload: float         # kg relay payload
    m_batt: float            # kg
    batt_Whkg: float = 200.0 # [A] high-drain 21700 Li-ion pack level; LiPo ~150
    batt_usable: float = 0.80   # [A]
    extra: dict = field(default_factory=dict)

    @property
    def S(self):
        return self.span * self.c_root * (1 + self.taper) / 2
    @property
    def AR(self):
        return self.span ** 2 / self.S
    @property
    def mac(self):
        t = self.taper
        return 2 / 3 * self.c_root * (1 + t + t * t) / (1 + t)

def mass_breakdown(d: Design):
    f = FANS[d.fan]
    big = d.fan == "EDF120"
    m = {
        "fan_unit": f["m"],                                   # [S]
        "esc": 0.20 if big else 0.12,                         # [E] 120-130 A 12S / 100 A 6S ESC
        "battery": d.m_batt,
        "payload_relay": d.m_payload,                         # [A] 0.10 placeholder .. 0.30 Claude default
        "flight_controller_gps_rx_telemetry": 0.15,          # [E] Pixhawk 6C class + GNSS + links
        "companion_computer": 0.07,                           # [E] Pi 5 class, optional AI loop
        "servos_vanes": 0.12 if big else 0.08,               # [E] 4-8 micro servos
        "wing": 0.30 * d.S / 0.30 * (1.0 if d.span < 1.7 else 1.15) + 0.08,  # [E] foam/glass + carbon spar ~1 kg/m2 + joiner
        "fuselage": 2.2 * math.pi * d.d_fus * (d.L_total - f["L"] - 0.05),  # [E] ~2.2 kg/m2 shell (print/glass)
        "duct_shroud_vanes_legs": 0.30 if big else 0.20,     # [E]
        "wiring_misc": 0.12 if big else 0.08,                # [E]
    }
    return m

def drag_area_parasite(d: Design, V, rho):
    """Sum of CD*A (m2) excluding induced and wing profile (handled separately)."""
    f = FANS[d.fan]
    nu = 1.6e-5
    def cf(Re): return 0.455 / (math.log10(Re) ** 2.58)          # turbulent flat plate [S textbook]
    Lf = d.L_total - f["L"] - 0.05
    Re_f = V * Lf / nu
    fin = Lf / d.d_fus
    FF_f = 1 + 60 / fin ** 3 + 0.0025 * fin                      # Raymer body form factor [S textbook]
    Swet_f = 0.85 * math.pi * d.d_fus * Lf
    CDA_f = cf(Re_f) * FF_f * Swet_f
    Ld = f["L"] + 0.05
    Re_d = V * Ld / nu
    CDA_duct = cf(Re_d) * 1.4 * (math.pi * f["OD"] * Ld)         # outer skin + lip, FF 1.4 [E]
    CDA_misc = 0.0012 + 0.0004                                   # [E] four feet/fins + antennas
    return 1.10 * (CDA_f + CDA_duct + CDA_misc)                  # +10% interference [E]

def wing_cd0(Re):
    """Profile drag of a 9-12% low-Re airfoil at cruise CL [E]; NeuralFoil check in lr1_vlm.py."""
    return 0.0095 * (2e5 / Re) ** 0.25 + 0.001

def cruise_sweep(d: Design, W, rho, e=0.85):
    f = FANS[d.fan]
    best = None; rows = []
    for Vx10 in range(100, 361, 5):
        V = Vx10 / 10
        q = 0.5 * rho * V * V
        CL = W / (q * d.S)
        if CL > 1.0:
            continue
        Re = V * d.mac / 1.6e-5
        CD = wing_cd0(Re) + CL * CL / (math.pi * e * d.AR) + 0.004 * CL ** 2  # profile CL^2 rise [E]
        D = q * (d.S * CD + drag_area_parasite(d, V, rho))
        P, eta_p, Ve = cruise_power(f, D, V, rho)
        r = dict(V=V, CL=CL, LD=W / D, D=D, P=P, eta_p=eta_p, m_per_Wh=V * 3600 / P)
        rows.append(r)
        if best is None or r["m_per_Wh"] > best["m_per_Wh"]:
            best = r
    return best, rows

def evaluate(d: Design, rho=RHO_HOT):
    f = FANS[d.fan]
    m = mass_breakdown(d); mt = sum(m.values()); W = mt * G
    Tmax = max_thrust_N(f, rho)
    TW = Tmax / W
    P_h = hover_power(f, W, rho)
    I_h = P_h / f["V"]
    Vs = math.sqrt(2 * W / (rho * d.S * 1.15))                   # CLmax 3D 1.15 [E]
    best, rows = cruise_sweep(d, W, rho)
    E = d.m_batt * d.batt_Whkg * d.batt_usable
    # vertical phases: take-off climb to 60 m at 2 m/s + transition (~10 s) + back-transition + descent at 1 m/s
    t_vert = (60 / 2 + 10) + (10 + 60 / 1.0)                       # s [A]
    E_vert = P_h * 1.10 * t_vert / 3600                           # +10% control margin [E]
    E_res = 0.20 * E                                              # 20% reserve [A]
    E_cruise = max(E - E_vert - E_res, 0)
    range_km = E_cruise * best["m_per_Wh"] / 1000
    loiter_P = best["P"] * 1.15                                   # circling at ~30 deg bank [E]
    out = dict(
        name=d.name, fan=d.fan, L_total=d.L_total, d_fus=d.d_fus, span=d.span, S=round(d.S, 4),
        AR=round(d.AR, 2), mac=round(d.mac, 4), mass_kg=round(mt, 3), mass=dict((k, round(v, 3)) for k, v in m.items()),
        T_max_N=round(Tmax, 1), T_over_W=round(TW, 2), meets_1p25=TW >= T_MARGIN,
        hover_W=round(P_h), hover_A=round(I_h), batt_C_hover=round(I_h / (d.m_batt * d.batt_Whkg / f["V"]), 1),
        V_stall=round(Vs, 1), V_trans_end_1p25Vs=round(1.25 * Vs, 1),
        cruise=dict((k, round(v, 3)) for k, v in best.items()),
        E_usable_Wh=round(E), E_vertical_Wh=round(E_vert), E_reserve_Wh=round(E_res), E_cruise_Wh=round(E_cruise),
        still_air_range_km=round(range_km, 1), radius_no_loiter_km=round(range_km / 2, 1),
        loiter_W=round(loiter_P), hover_vs_cruise_power=round(P_h / best["P"], 1),
        hover_1min_Wh=round(P_h / 60), loiter_1min_Wh=round(loiter_P / 60, 1),
    )
    # radius vs time on station (loiter) table
    tab = []
    for t_min in (0, 10, 20, 30):
        Eo = E_cruise - loiter_P * t_min / 60
        tab.append(dict(time_on_station_min=t_min, radius_km=round(max(Eo, 0) * best["m_per_Wh"] / 2000, 1)))
    out["radius_vs_station_loiter"] = tab
    tab2 = []
    for t_min in (0, 2, 5):
        Eo = E_cruise - P_h * t_min / 60
        tab2.append(dict(time_hovering_on_station_min=t_min, radius_km=round(max(Eo, 0) * best["m_per_Wh"] / 2000, 1)))
    out["radius_vs_station_hover"] = tab2
    return out

DESIGNS = [
    # LR1-A: recommended, 1.0 m nose-to-duct-exit, slender fuselage
    Design("LR1-A (1.0 m)", "EDF120", L_total=1.00, d_fus=0.075, span=1.60, c_root=0.230, taper=0.55,
           m_payload=0.10, m_batt=1.70),
    Design("LR1-A (1.0 m) 300 g relay", "EDF120", L_total=1.00, d_fus=0.075, span=1.60, c_root=0.230, taper=0.55,
           m_payload=0.30, m_batt=1.70),
    # LR1-B: forced to 0.5 m nose-to-duct-exit
    Design("LR1-B (0.5 m)", "EDF90", L_total=0.50, d_fus=0.060, span=0.90, c_root=0.190, taper=0.6,
           m_payload=0.10, m_batt=0.55),
    Design("LR1-B (0.5 m) 300 g relay", "EDF90", L_total=0.50, d_fus=0.060, span=0.90, c_root=0.190, taper=0.6,
           m_payload=0.30, m_batt=0.55),
    # LR1-C: 0.5 m with the 120 mm fan (fuselage must grow fatter to hold the battery)
    Design("LR1-C (0.5 m, 120 fan)", "EDF120", L_total=0.50, d_fus=0.095, span=1.20, c_root=0.200, taper=0.6,
           m_payload=0.10, m_batt=1.00),
    # v0.7-like reference (short, thick) for comparison
    Design("v0.7-like ref (0.49 m, 120 fan)", "EDF120", L_total=0.49, d_fus=0.130, span=0.90, c_root=0.200, taper=0.7,
           m_payload=0.10, m_batt=1.00),
]

def sensitivity(d: Design):
    """Range of LR1-A under pessimistic / central / optimistic inputs [E]."""
    global ETA_CRUISE_FAN
    import copy
    out = []
    keep = ETA_CRUISE_FAN
    for label, eta, dragx, whkg in (("pessimistic", 0.40, 1.35, 150.0), ("central", 0.52, 1.15, 180.0),
                                     ("optimistic", 0.65, 1.00, 200.0)):
        ETA_CRUISE_FAN = eta
        dd = copy.copy(d); dd.batt_Whkg = whkg
        global drag_area_parasite
        base = drag_area_parasite
        def scaled(d_, V, rho, base=base, k=dragx): return base(d_, V, rho) * k
        drag_area_parasite = scaled
        _wcd = globals()["wing_cd0"]
        globals()["wing_cd0"] = lambda Re, f=_wcd, k=dragx: f(Re) * k
        r = evaluate(dd)
        drag_area_parasite = base; globals()["wing_cd0"] = _wcd
        out.append(dict(case=label, eta_cruise=eta, drag_factor=dragx, batt_Whkg=whkg, LD=r["cruise"]["LD"],
                        cruise_W=r["cruise"]["P"], range_km=r["still_air_range_km"], radius_km=r["radius_no_loiter_km"],
                        radius_20min_loiter_km=r["radius_vs_station_loiter"][2]["radius_km"]))
    ETA_CRUISE_FAN = keep
    return out

if __name__ == "__main__":
    res = []
    for d in DESIGNS:
        r = evaluate(d); res.append(r)
        print(f"\n== {r['name']}  fan {r['fan']}  mass {r['mass_kg']} kg  S {r['S']} m2  AR {r['AR']}")
        print(f"   T/W {r['T_over_W']} (needs 1.25: {r['meets_1p25']})  hover {r['hover_W']} W, {r['hover_A']} A, {r['batt_C_hover']}C")
        c = r["cruise"]
        print(f"   best-range V {c['V']} m/s  CL {c['CL']}  L/D {c['LD']}  P {c['P']:.0f} W  eta_p {c['eta_p']}")
        print(f"   Vs {r['V_stall']}  end of transition {r['V_trans_end_1p25Vs']} m/s  hover/cruise power x{r['hover_vs_cruise_power']}")
        print(f"   energy usable {r['E_usable_Wh']} Wh, vertical {r['E_vertical_Wh']}, reserve {r['E_reserve_Wh']}, cruise {r['E_cruise_Wh']}")
        print(f"   still-air range {r['still_air_range_km']} km, radius {r['radius_no_loiter_km']} km")
        print("   loiter", r["radius_vs_station_loiter"]); print("   hover ", r["radius_vs_station_hover"])
    for rho in (RHO_ISA,):
        r = evaluate(DESIGNS[0], rho); print("\nISA check LR1-A:", r["T_over_W"], r["still_air_range_km"])
    sens = {d.name: sensitivity(d) for d in DESIGNS[:2]}
    for k, v in sens.items():
        print("\nSensitivity", k)
        for row in v: print("  ", row)
    Path(__file__).with_name("lr1_results.json").write_text(json.dumps(dict(designs=res, sensitivity=sens), indent=1))
