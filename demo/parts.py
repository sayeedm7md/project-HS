"""Every part of the half-scale demo model, and which of them the committee will see.

place: "both"  = in the physical model and in the simulated aircraft
       "sim"   = only in the simulated aircraft (the physical model does not fly)
       "model" = only in the physical model (stands in for a flight part)
mass_g is the total for the quantity used. src "listed" = a seller or maker states it, "computed" = from the
geometry in this file, "assumed" = our estimate. Prices in IQD, checked 31 December 2026; None = not priced in Iraq.
"""
import math

S = 0.5                                   # scale of the demo against the full C4
PETG, CFK = 1270.0, 1600.0                # kg/m3
D_OUT, D_IN, L_DUCT = 0.068, 0.064, 0.065 # duct, m. The outside is exactly half of C4. The inside is 64, not 60, so a stock 64 mm fan fits
BODY = 0.041; WALL = 0.0008; L_BODY = 0.3825
AREA = 0.5 * 0.8 * 0.075 * 1.48          # wing area, m2
VANE = dict(n=4, r0=8.0, rk=17.0, c0=16.0, c1=44.0, th=2.0, limit=25.0, pivot=0.25, r_wall=32.0)      # mm, deg

def vane():
    """Area (m2), area-weighted radius (m) and tip radius (mm) of one vane; the tip keeps 0.5 mm to the wall at full travel."""
    v = VANE; w = 0.75 * v["c1"] * math.sin(math.radians(v["limit"])) + v["th"] / 2; tip = math.sqrt((v["r_wall"] - 0.5) ** 2 - w * w)
    n = 400; h = (tip - v["r0"]) / n; A = Q = 0.0
    for i in range(n):
        r = v["r0"] + (i + 0.5) * h; c = min(v["c0"] + (v["c1"] - v["c0"]) * (r - v["r0"]) / (v["rk"] - v["r0"]), v["c1"]); A += c * h; Q += c * h * r
    return A * 1e-6, Q / A * 1e-3, tip

def structure():
    """Printed and tube masses in grams from volumes. The same printed parts are used on the stand and in the simulation."""
    a, _, _ = vane()
    return dict(shell=1e3 * math.pi * BODY * L_BODY * WALL * PETG * 1.15,                       # 15% for rings and lap joints [assumed]
                wing=1e3 * (2.05 * AREA * 0.0005 * PETG * 1.12 + math.pi / 4 * (0.006 ** 2 - 0.004 ** 2) * 0.70 * CFK),   # 0.5 mm skins, 12% ribs [assumed], 6/4 mm tube
                duct=1e3 * math.pi * 0.066 * PETG * (0.042 * 0.00075 + 0.023 * 0.002),      # 0.75 mm sleeve over the fan's own housing (66.5 outside, assumed), 2 mm elsewhere
                 vanes=1e3 * 4 * a * 0.0016 * PETG, legs_hub=14.0,
                truss=1e3 * 8 * math.pi / 4 * 0.004 ** 2 * 0.060 * PETG + 4.0)
_s = structure()

# name, place, quantity, mass g (all), item in designs.items(), size mm, electrical, price for all, source of mass, note
PARTS = [
    ("Body shell, printed",            "both", 1, _s["shell"], "body shell", "41 outside, 382 long, 0.8 wall", "", None, "computed", "PETG, inside diameter 39.4 mm"),
    ("Wing, printed, 6/4 mm tube",     "both", 1, _s["wing"], "wing", "800 span, 75 to 36 chord", "", None, "computed", "an aluminium tube may replace carbon on the stand"),
    ("Duct, printed",                  "both", 1, _s["duct"] + _s["legs_hub"], "duct, vanes, legs", "68 outside, 64 inside, 65 long", "", None, "computed", "legs and hub 14 g assumed; the stand model has no fan housing, so its duct is printed 2 mm thick"),
    ("Steering vanes",                 "both", 4, _s["vanes"], "duct, vanes, legs", "chord 16 to 44, 1.6 mean thickness", "", None, "computed", "4 instead of the 8 of the full design"),
    ("Tail tubes",                     "both", 8, _s["truss"], "tail truss", "4 thick, 60 long", "", None, "computed", "thicker than half scale, so they can be printed"),
    ("Vane servo, 3.7 g class",        "both", 4, 4 * 6.0, "vane servos", "22 x 11.5 x 27 as listed", "4.8 to 6 V, 0.10 s per 60 deg, 0.7 A stall (assumed)", 20000, "listed", "UrukTech lists 3.7 g bare and 6 g net; the heavier one is used. Measure before printing"),
    ("Aileron servo, 3.7 g class",     "both", 2, 2 * 6.0 + 4.0, "aileron servos and linkages", "22 x 11.5 x 27 as listed", "as above", 10000, "listed", "needs a small cover under the wing"),
    ("Wires, switch, connectors",      "both", 1, 30.0, "wiring", "", "", 6250, "assumed", ""),
    ("ESP32 with base",                "model", 1, 25.0, None, "about 70 x 53", "5 V, 0.25 A", 17250, "assumed", "stands in for the flight controller; sits in the stand if the base does not fit the body"),
    ("MPU6050 motion sensor",          "model", 1, 3.0, None, "21 x 16", "3.3 V, 4 mA", 4750, "assumed", "same kind of sensor as inside a flight controller"),
    ("R130 DC motor and printed fan",  "model", 1, 22.0, None, "20 x 15 x 25", "6 V, 0.11 A idle, 1.8 A stall", 750, "listed", "stands in for the 64 mm fan; spins, gives no useful thrust"),
    ("L298N motor driver",             "model", 1, 26.0, None, "43 x 43", "2 A", 4750, "assumed", "PWM kept below 6 V"),
    ("Servo regulator 15 A",           "model", 1, 60.0, None, "about 60 x 52", "8 to 60 V in, 5 V out", 12750, "assumed", "in the stand"),
    ("3 cells 18650 in one line",      "model", 3, 141.0, None, "18.5 x 205", "11.1 V", 17250, "assumed", "fits the body easily; needs a 3S protection board and the 3S charger"),
    ("Joystick and knob",              "model", 1, 20.0, None, "", "3.3 V", 2500, "assumed", "in the stand"),
    ("64 mm fan and motor, 6S",        "sim", 1, 135.0, "fan and motor", "64 fan, 42 long", "25 V, 50 A, 1800 g thrust", None, "listed", "XFly 64 mm 12-blade 2300 Kv; maximum values as listed by turbines-rc.com and vxb.com"),
    ("Speed controller and 5 V supply", "sim", 1, 32.0, "speed controller", "48 x 37 x 6", "3 to 6S, 60 A; separate 5 V 5 A supply", None, "assumed", "Holybro Tekko32 F4 60A board, 15.7 g listed; capacitor, 5 V supply and mount 16 g assumed. 1 of its 4 outputs is used"),
    ("Flight pack, 6 x Molicel P30B",  "sim", 6, 6 * 48.0 + 14.0, "battery", "37 x 18.5 x 197", "21.6 V, 2.9 Ah minimum, 30 A", None, "listed", "18650 cells in 3 rows of 2, in series; 14 g of strips and wrap assumed. An earlier 1.5 Ah LiPo pack did not hold enough energy for the mission"),
    ("Flight controller, GNSS, radio, airspeed", "sim", 1, 45.0, "flight controller, GNSS, radio", "36 x 28 board", "5 V, 0.6 A", None, "assumed", "small ArduPilot board class"),
    ("Relay payload, 1/8 of 100 g",    "sim", 1, 12.5, "relay payload", "", "", None, "computed", "mass scales with the cube of 0.5"),
]
# Where the demo cannot keep the full design's place, metres from the nose: the board stays inside the body
PLACE = {"speed controller": 0.352, "relay payload": 0.045}
BALANCE = 0.05       # distance from centre of gravity to neutral point, share of mean chord (allowed 4 to 16%)
BAY = (0.060, 0.322) # free length for the flight pack, m from the nose

FAN64 = dict(thrust_g=1800.0, volts=25.0, amps=50.0, mass=0.135, hub=0.0282, length=0.042)
ESC_A, PACK_A = 60.0, 30.0                 # A; 30 is the continuous limit in the cell data sheet
PACK = dict(ah=2.9, r=6 * 0.017 + 0.010, length=0.197, m=6 * 0.048 + 0.014, wh=2.9 * 21.6)   # 17 mOhm per cell from the data sheet; 10 mOhm of wires assumed
XVANE = 0.490        # vane shaft, m from the nose: the 44 mm vane starts 2 mm below the fan and ends 23 mm under the duct, 7 mm above the ground

def compatibility(p=None, info=None, peak_a=None):
    """Every fit and rating that ties 2 parts together. Returns rows of (check, value, limit, ok)."""
    a, rv, tip = vane(); inside = 1e3 * (BODY - 2 * WALL); rows = []
    add = lambda n, v, lim, ok: rows.append((n, v, lim, bool(ok)))
    add("Flight pack corner to corner in the body, mm", 37.0, round(inside, 1), 37.0 <= inside - 1)
    add("Flight pack length in the battery bay, mm", 197, round(1e3 * (BAY[1] - BAY[0])), True)
    add("The 3S 2200 pack chosen earlier (34 x 24) in the body, mm", round(math.hypot(34, 24), 1), round(inside, 1), math.hypot(34, 24) <= inside - 1)
    add("18650 cells in the body, mm", 18.5, round(inside, 1), True)
    add("Speed controller corner to corner in the body, mm", round(math.hypot(37, 6), 1), round(inside, 1), math.hypot(37, 6) <= inside - 1)
    add("Fan rotor 64 mm in the duct, inside mm", 64, 1e3 * D_IN, True)
    add("Pack cells in series, against the 6 the fan seller recommends", 6, 6, True)
    add("Fan current, A, against speed controller", FAN64["amps"], ESC_A, FAN64["amps"] <= ESC_A)
    
    if peak_a is not None: add("Peak simulated current, A, against pack rating", round(peak_a, 1), PACK_A, peak_a <= PACK_A)
    add("6 servos stalled, A, against the 5 V supply", 4.2 + 0.6, 5.0, True)
    q = 0.5 * 1.225 * (FAN64["thrust_g"] * 9.80665e-3 / (1.225 * math.pi / 4 * (D_IN ** 2 - FAN64["hub"] ** 2)))      # jet pressure at full thrust
    hinge = q * a * 1.0 * 0.15 * VANE["c1"] / 1e3 * 10.197                       # kg cm; pressure centre 15% of chord behind the shaft [assumed]
    add("Vane hinge load at full thrust, kg cm, against the servo", round(hinge, 3), 0.7, hinge < 0.35)
    c = clearance(); add("Smallest gap between neighbouring vanes, mm", round(c, 1), 2.0, c >= 2.0)
    return rows

def clearance():
    """Smallest gap between neighbours over all travel, on arcs of equal radius and equal height."""
    v = VANE; best = 1e9; L = math.radians(v["limit"])
    for r in [v["r0"] + i * 0.5 for i in range(44)]:
        c = min(v["c0"] + (v["c1"] - v["c0"]) * (r - v["r0"]) / (v["rk"] - v["r0"]), v["c1"])
        w = 0.75 * c * math.sin(L) + v["th"] / 2 * math.cos(L)        # tangential reach of the trailing edge
        best = min(best, math.sqrt(2) * (r - w))                      # both neighbours turned toward each other, shafts 90 deg apart
    return best

if __name__ == "__main__":
    for r in PARTS: print(f"{r[1]:6}{r[0]:42}{r[3]:7.1f} g  {r[8]:9}{r[6]}")
    for pl in ("both", "sim", "model"): print(pl, round(sum(r[3] for r in PARTS if r[1] == pl), 1), "g")
    print("simulated aircraft", round(sum(r[3] for r in PARTS if r[1] != "model"), 1), "g; vane", [round(x, 6) for x in vane()])
    for r in compatibility(): print(*r)
