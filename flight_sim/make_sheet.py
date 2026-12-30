"""Builds docs/model_sheet.xlsx: every number the simulation uses, its unit, origin and status, with live formulas."""
import csv, json, math
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as CL
from openpyxl.formatting.rule import CellIsRule
from openpyxl.worksheet.datavalidation import DataValidation
import trials as TR, designs as D, model as M, mission as X
from gates import LIMIT_A
HERE = Path(__file__).resolve().parent
F = "Arial"; INK = "1F2933"; HEAD = PatternFill("solid", fgColor="E8EDF1"); INP = Font(name=F, size=10, color="0000FF"); TXT = Font(name=F, size=10, color=INK); LINK = Font(name=F, size=10, color="008000")
thin = Border(bottom=Side(style="thin", color="B8C2CC")); wb = Workbook(); KEYS = [e["key"] for e in D.ENTRIES]; B = {k: TR.nominal(k) for k in KEYS}

def sheet(name, title, note, widths):
    ws = wb.create_sheet(name); ws["A1"] = title; ws["A1"].font = Font(name=F, size=14, bold=True, color=INK); ws["A2"] = note; ws["A2"].font = TXT
    ws.sheet_view.showGridLines = False
    for i, w in enumerate(widths): ws.column_dimensions[CL(i + 1)].width = w
    return ws
def head(ws, r, cells):
    for i, c in enumerate(cells):
        x = ws.cell(r, i + 1, c); x.font = Font(name=F, size=10, bold=True, color=INK); x.fill = HEAD; x.border = thin; x.alignment = Alignment(wrap_text=True, vertical="center")
def put(ws, r, vals, fmt=None):
    for i, v in enumerate(vals):
        x = ws.cell(r, i + 1, v); num = isinstance(v, (int, float)) and not isinstance(v, bool); isf = isinstance(v, str) and v.startswith("=")
        x.font = INP if num else (LINK if isf and "!" in v else TXT); x.alignment = Alignment(wrap_text=not (num or isf), vertical="top")
        if (num or isf) and fmt: x.number_format = fmt

# ------------------------------------------------------------------ inputs
wi = sheet("Inputs", "Inputs shared by all entries", "Blue numbers are inputs. Status: supplier, calculated, assumed or unknown. No value has been measured on this aircraft.", [38, 12, 12, 13, 70])
head(wi, 4, ["Quantity", "Value", "Unit", "Status", "Source or basis"]); wi.freeze_panes = "A5"
I = [("Length, nose to duct exit", 1.0, "m", "assumed", "User decision: keep the 1 m body"), ("Body diameter", D.BODY, "m", "assumed", "Packaging choice. Raised from 0.075 because the 6.0 Ah pack is 73.6 mm corner to corner"),
 ("Wing span", D.SPAN, "m", "assumed", "Design choice, lr1a1/inputs_si.csv"), ("Wing root chord", D.CR, "m", "assumed", "Design choice"), ("Wing taper ratio", D.TAPER, "-", "assumed", "Design choice, tip chord 126.5 mm"),
 ("Wing setting angle", 4, "deg", "assumed", "Vortex-lattice trim study, lr1a1"), ("Wing maximum lift coefficient", 1.05, "-", "assumed", "NeuralFoil MH 45 section, reduced for a 3D wing"), ("Wing profile drag coefficient", .012, "-", "assumed", "NeuralFoil polar at Reynolds 270,000"),
 ("Span efficiency", .85, "-", "assumed", "Typical value"), ("Aileron effectiveness, full travel", .45, "-", "assumed", "Lift coefficient change on the outer 60% of the wing"), ("Wing aerodynamic centre station", .5565, "m", "calculated", "Vortex-lattice, lr1a1"),
 ("Static margin target", .08, "MAC", "assumed", "LR1-A1 choice"), ("Air density", M.RHO, "kg/m3", "assumed", "45 C at sea-level pressure"), ("Gravity", M.G, "m/s2", "standard", "Standard gravity"),
 ("Installed thrust fraction", .90, "-", "assumed", "Body blockage and vanes in the jet"), ("Fan and motor efficiency in cruise", .52, "-", "assumed", "Central case, range 0.40 to 0.65"), ("Always-on electrical load", 20, "W", "unknown", "Relay team has not specified it"),
 ("Usable part of battery", .80, "-", "assumed", "Common practice for LiPo life"), ("Cells in series", 12, "-", "supplier", "All packs are 12S"), ("Fan response time", .10, "s", "assumed", "No test data"), ("Vane response time", .08, "s", "assumed", "Digital servo under load, not measured"),
 ("Vane maximum lift coefficient", .85, "-", "assumed", "Small plate vanes in the jet"), ("Vane station", .965, "m", "calculated", "Drawing, lr1_drawing"), ("Relay hover time", X.T_HOVER, "s", "standard", "docs/sim_standards.md"), ("Relay distance", X.DIST, "m", "standard", "User decision: 1 km"), ("Working height", X.H0, "m", "standard", "docs/sim_standards.md")]
ROW = {}
for r, v in enumerate(I, 5): put(wi, r, v); ROW[v[0]] = r; wi.cell(r, 2).number_format = "General"
def ref(n): return f"Inputs!$B${ROW[n]}"
r = 5 + len(I) + 1; put(wi, r, ["LiPo rest voltage per cell"]); wi.cell(r, 1).font = Font(name=F, size=10, bold=True, color=INK); head(wi, r + 1, ["Charge left", "Volts", "Unit", "Status", "Source or basis"])
VR = (r + 2, r + 2 + len(M.SOC_X) - 1)
for k, (a, b) in enumerate(zip(M.SOC_X, M.SOC_V)): put(wi, r + 2 + k, [float(a), float(b), "V", "assumed", "Typical LiPo curve, not measured on the chosen pack"]); wi.cell(r + 2 + k, 1).number_format = "0%"; wi.cell(r + 2 + k, 2).number_format = "0.00"

# ------------------------------------------------------------------ propulsion
wp = sheet("Fans and batteries", "Fans, controllers and batteries", "Conflicts between sellers are written in the note, not hidden.", [34, 16, 16, 10, 13, 62])
head(wp, 4, ["Fan data", "120 mm fan", "412 mm ducted propeller", "Unit", "Status", "Note"])
ff = [("Duct inner diameter", "D", "m", "supplier", "Propeller duct is the 16 inch propeller plus 3 mm clearance per side (assumed)"), ("Hub diameter", "hub", "m", "assumed", "Sellers disagree on the fan hub: 42 or 50 mm"), ("Duct outer diameter", "OD", "m", "assumed", "136 mm for the fan"),
 ("Mass of fan and motor", "mass", "kg", "supplier", "Fan: sellers list 550 g and 710 g, the heavier is used. Propeller 60 g is assumed"), ("Bench thrust", "t0", "N", "supplier", "Fan 7.5 kgf; propeller 6.395 kgf"), ("Bench voltage", "v0", "V", "supplier", ""), ("Bench current", "i0", "A", "supplier", ""), ("Bench power", "pw", "W", "supplier", ""),
 ("Speed controller mass", "esc", "kg", "supplier", "JP-150A 310 g; 120 g for the propeller is assumed"), ("Duct, vanes and legs mass", "duct", "kg", "assumed", ""), ("One vane area", "avane", "m2", "assumed", "8 vanes per duct"), ("Rotor inertia", "J", "kg m2", "assumed", "")]
FR = {}
for k, (n, q, u, st, nt) in enumerate(ff): put(wp, 5 + k, [n, D.FAN["EDF120"][q], D.FAN["PROP16"][q], u, st, nt]); FR[q] = 5 + k
FR["src"] = 5 + len(ff); put(wp, FR["src"], ["Source", D.FAN["EDF120"]["src"], D.FAN["PROP16"]["src"], "", "", ""])
FR["lim"] = FR["src"] + 1; put(wp, FR["lim"], ["Current limit used in F9", LIMIT_A["EDF120"], LIMIT_A["PROP16"], "A", "supplier", "120 mm fan motor 130 A (provisional); propeller motor 60 A for 180 s"])
b0 = FR["lim"] + 3; head(wp, b0 - 1, ["Battery", "Capacity Ah", "Nominal Wh", "Mass kg", "Resistance ohm", "Status"]); BR = {}
for k, (n, b) in enumerate(D.BATT.items()): put(wp, b0 + k, [n, b["ah"], b["wh"], b["m"], b["r"], b["status"]]); BR[n] = b0 + k; wp.cell(b0 + k, 2).number_format = "0.00"; wp.cell(b0 + k, 5).number_format = "0.0000"
wp.freeze_panes = "B5"

# ------------------------------------------------------------------ mass
wm = sheet("Mass and balance", "Mass and balance of the 7 entries", "Station is the distance from the nose. Totals and balance are formulas: change a blue mass and they follow.", [34] + [11] * 14 + [13])
head(wm, 4, ["Item"] + [x for k in KEYS for x in (f"{k} mass kg", f"{k} station m")] + ["Status"]); names = list(B["A"][1]["items"]); st = {"fan and motor": "supplier", "speed controller": "supplier", "battery": "see battery table", "relay payload": "unknown"}
for r, n in enumerate(names, 5):
    v = [n.capitalize() if n != "flight controller, GNSS, radio" else "Flight controller, GNSS, radio"]
    for k in KEYS: it = B[k][1]["items"][n]; v += [round(it[0], 4), round(it[1], 4)]
    put(wm, r, v + [st.get(n, "assumed")], "0.000")
    if n == "battery":
        for j, e in enumerate(D.ENTRIES): c = wm.cell(r, 2 + 2 * j, f"='Fans and batteries'!$D${BR[e['batt']]}"); c.font = LINK; c.number_format = "0.000"
e0, e1 = 5, 4 + len(names); rt = e1 + 1; labels = ["Total mass, kg", "Centre of gravity, m from nose", "Neutral point, m from nose (calculated)", "Static margin, % of mean chord", "Battery place, away from ideal, mm"]
for i, n in enumerate(labels): put(wm, rt + i, [n]); wm.cell(rt + i, 1).font = Font(name=F, size=10, bold=True, color=INK)
for j, k in enumerate(KEYS):
    a, b = CL(2 + 2 * j), CL(3 + 2 * j); inf = B[k][1]
    for i, (v, fm) in enumerate([(f"=SUM({a}{e0}:{a}{e1})", "0.000"), (f"=SUMPRODUCT({a}{e0}:{a}{e1},{b}{e0}:{b}{e1})/{a}{rt}", "0.000"), (round(inf["xnp"], 4), "0.000"), (f"=({a}{rt+2}-{a}{rt+1})/Entries!$B$6", "0.0%"), (round(1000 * abs(inf["xb"] - inf["xb_ideal"]), 1), "0.0")]):
        c = wm.cell(rt + i, 2 + 2 * j, v); c.font = INP if not str(v).startswith("=") else TXT; c.number_format = fm
wm.freeze_panes = "B5"

# ------------------------------------------------------------------ entries, hand check of thrust and energy
we = sheet("Entries", "Entries and hand checks", "These are independent spreadsheet estimates at a flat 44.4 V. The simulation uses the full battery curve, so its numbers differ; see Results.", [44, 14, 14, 14, 14, 14, 14, 14, 40])
put(we, 4, ["Wing area, m2", f"={ref('Wing span')}*{ref('Wing root chord')}*(1+{ref('Wing taper ratio')})/2"], "0.0000"); put(we, 5, ["Aspect ratio", f"={ref('Wing span')}^2/B4"], "0.00")
t = ref("Wing taper ratio"); put(we, 6, ["Mean chord, m", f"=2/3*{ref('Wing root chord')}*(1+{t}+{t}^2)/(1+{t})"], "0.0000")
head(we, 8, ["Quantity"] + KEYS + ["Basis"]); H = {}
rowsE = ["Name", "Proposed by", "What is different", "Total mass, kg", "Number of fans", "Battery, Wh", "Full-throttle thrust at 44.4 V with sag, N", "Thrust to weight, flat 44.4 V", "Stall speed, m/s", "Cruise speed used, m/s", "Cruise / stall", "Usable energy, Wh"]
bas = ["", "", "", "Mass sheet", "", "Battery table", "Seller point scaled by voltage, density and installed fraction; one step of sag at bench current", "Limit F1 is 1.25", "Lift equation", "The higher of 20.5 m/s and 1.25 x stall", "Limit F7 is 1.2", "80% of nominal"]
for i, n in enumerate(rowsE): H[n] = 9 + i; put(we, 9 + i, [n]); put_c = we.cell(9 + i, 9, bas[i]); put_c.font = TXT; put_c.alignment = Alignment(wrap_text=True, vertical="top")
P = "'Fans and batteries'!"
for j, e in enumerate(D.ENTRIES):
    c = CL(2 + j); fc = "B" if e["fan"] == "EDF120" else "C"; br = BR[e["batt"]]; mt = f"'Mass and balance'!{CL(2+2*j)}{rt}"
    V = [e["name"], e["by"], e["note"], f"={mt}", e["n"], f"={P}$C${br}",
         f"={c}13*{P}{fc}${FR['t0']}*((44.4-{P}$E${br}*{c}13*{P}{fc}${FR['i0']}*(44.4/{P}{fc}${FR['v0']})^1.6)/{P}{fc}${FR['v0']})^1.785*{ref('Air density')}/1.225*{ref('Installed thrust fraction')}",
         f"={c}15/({c}12*{ref('Gravity')})", f"=SQRT(2*{c}12*{ref('Gravity')}/({ref('Air density')}*$B$4*{ref('Wing maximum lift coefficient')}))", f"=MAX(20.5,1.25*{c}17)", f"={c}18/{c}17", f"={c}14*{ref('Usable part of battery')}"]
    fm = [None, None, None, "0.000", "0", "0.0", "0.0", "0.00", "0.0", "0.0", "0.00", "0.0"]
    for i, v in enumerate(V):
        x = we.cell(9 + i, 2 + j, v); x.font = LINK if isinstance(v, str) and v.startswith("=") and "!" in v else (INP if isinstance(v, (int, float)) else TXT); x.alignment = Alignment(wrap_text=i < 3, vertical="top")
        if fm[i]: x.number_format = fm[i]
we.freeze_panes = "B9"

# ------------------------------------------------------------------ all coefficients as the simulator receives them
wc = sheet("Simulator values", "Every value the simulator receives", "Written straight from flight_sim/designs.py. SI units, radians.", [18, 46] + [13] * 7)
desc = dict(m="mass kg", ixx="roll inertia kg m2", iyy="pitch inertia kg m2", izz="yaw inertia kg m2", xcg="centre of gravity station m", S="wing area m2", AR="aspect ratio", mac="mean chord m", cr="root chord m", taper="taper ratio", span="span m", xwac="wing aerodynamic centre station m", iw="wing setting angle rad", clmax="wing maximum lift coefficient", cd0w="wing profile drag coefficient",
 dfus="body diameter m", lfus="body length m", xfus="body middle station m", munk="body pitching term m3", cda="parasite drag area m2", clat="duct and fin lift slope x area ratio per rad", xtail="tail lift station m", cyt="tail side-force slope x area ratio per rad", xct="tail side-force station m", ae="fan exit area m2", nfan="number of fans", xin="duct inlet station m", ductproj="duct side area m2",
 xvane="vane station m", avane="one vane area, all ducts m2", clv="vane maximum lift coefficient", rvane="vane distance from axis m", t0="bench thrust per fan N", v0="bench voltage V", i0="bench current per fan A", vexp="thrust to voltage exponent", vzero="airspeed of zero thrust at full power m/s", inst="installed thrust fraction", eta_s="efficiency at rest, from bench data", eta_c="efficiency in cruise",
 tau_fan="fan lag s", tau_vane="vane lag s", rate_vane="vane rate, full travels per s", hgyro="rotor angular momentum kg m2/s", qres="leftover rotor torque N m", cap="battery Ah", r="battery resistance ohm", ncell="cells in series", aux="always-on load W", ail="aileron effectiveness")
head(wc, 4, ["Symbol", "Meaning"] + KEYS)
for r, n in enumerate(M.FIELDS, 5):
    put(wc, r, [n, desc[n]] + [float(getattr(B[k][0], n)) for k in KEYS], "General")
    for j in range(7): wc.cell(r, 3 + j).number_format = "0.0000E+00" if 0 < abs(float(getattr(B[KEYS[j]][0], n))) < 1e-3 else "0.0000"
r = 6 + len(M.FIELDS); gn = ["position", "velocity", "velocity integral", "height", "climb rate", "climb integral", "pitch and yaw angle", "pitch and yaw rate", "pitch and yaw integral", "roll integral", "pull-up start, s before point", "transition acceleration, m/s2", "pitch rate limit, rad/s", "heading rate limit, rad/s", "roll angle", "roll rate", "side position in cruise", "side velocity in cruise", "side integral in cruise", "pull-up pitch rate, rad/s", "extra thrust for vanes, weights", "coast time, s", "highest pull-up airspeed, stall speeds"]
head(wc, r, ["Gain", "Tuned controller gain"] + KEYS)
for i, n in enumerate(gn): put(wc, r + 1 + i, [f"g{i}", n] + [json.load(open(HERE / f"gains/{k}.json"))["gains"][i] for k in KEYS], "0.000")
wc.freeze_panes = "C5"

# ------------------------------------------------------------------ results
wr = sheet("Results", "Simulated results", "Simulated, not validated. Written from flight_sim/results. Limits are in docs/sim_standards.md version 4.", [48, 12] + [13] * 7)
head(wr, 4, ["Quantity", "Limit"] + KEYS); R = {k: json.load(open(HERE / f"results/{k}_gates.json")) for k in KEYS}
S = {s["entry"]: s for s in csv.DictReader(open(HERE / "results/scores.csv"))}
def step(k, q): return R[k]["step"][q]
Q = [("F1 lowest thrust to weight", ">= 1.25", lambda k: R[k]["mission"]["min_thrust_ratio"], "0.00"), ("F2 energy reserve", ">= 20%", lambda k: R[k]["mission"]["reserve"], "0%"), ("F3 largest height change in transitions, m", "<= 30", lambda k: R[k]["mission"]["height_dev_m"], "0.0"),
 ("F4 worst hover drift in wind, m", "<= 3", lambda k: None if any(x["radius_m"] is None for x in R[k]["hover_wind"]) else max(x["radius_m"] for x in R[k]["hover_wind"]), "0.00"), ("F4 worst hover height error in wind, m", "<= 1", lambda k: None if any(x["height_m"] is None for x in R[k]["hover_wind"]) else max(x["height_m"] for x in R[k]["hover_wind"]), "0.00"),
 ("F5 pitch step overshoot, %", "<= 20", lambda k: step(k, "overshoot_pct"), "0.0"), ("F5 settling time, s", "<= 2", lambda k: step(k, "settle_s"), "0.00"), ("F6 vane use, steady hover", "<= 70%", lambda k: R[k]["steady_vane_hover"], "0%"), ("F6 vane use, cruise", "<= 70%", lambda k: R[k]["steady_vane_cruise"], "0%"),
 ("F6 longest vane command above 100%, s", "<= 0.5", lambda k: R[k]["mission"]["vane_over_limit_s"], "0.00"), ("F7 cruise / stall speed", ">= 1.2", lambda k: R[k]["cruise_speed"] / R[k]["stall_speed"], "0.00"), ("F8 touchdown speed, m/s", "<= 1.0", lambda k: R[k]["mission"]["touch_down_m_s"], "0.00"), ("F9 highest current per motor, A", "see limit", lambda k: R[k]["mission"]["max_current_A"] / B[k][0].nfan, "0"),
 ("Mission completed in calm air", "", lambda k: "yes" if R[k]["mission"]["completed"] else "no", None), ("Mission energy, Wh", "", lambda k: R[k]["mission"]["energy_Wh"], "0.0"), ("Hover power, W", "", lambda k: R[k]["hover_power_W"], "0"), ("Cruise power, W", "", lambda k: R[k]["cruise_power_W"], "0"),
 ("Random missions completed, of 200", "", lambda k: R[k]["random_completed"]["count"], "0"), ("Random missions safe, of 200", "", lambda k: R[k]["random_safe"]["count"], "0"), ("Random missions full pass, of 200", "", lambda k: R[k]["random_full"]["count"], "0"),
 ("Gates failed", "none", lambda k: S[k]["gates_failed"], None), ("Can win", "", lambda k: "yes" if S[k]["eligible"] == "True" else "no", None)]
for r, (n, l, f, fm) in enumerate(Q, 5): put(wr, r, [n, l] + [("no data" if f(k) is None else f(k)) for k in KEYS], fm)
r = 5 + len(Q) + 1; head(wr, r, ["Score", "Points"] + KEYS)
for i, (n, p) in enumerate((("thrust", 25), ("energy", 25), ("control", 25), ("evidence", 15), ("packing", 10))): put(wr, r + 1 + i, [n.capitalize(), p] + [float(S[k][n]) for k in KEYS], "0.0")
put(wr, r + 6, ["Total", f"=SUM(B{r+1}:B{r+5})"] + [f"=SUM({CL(3+j)}{r+1}:{CL(3+j)}{r+5})" for j in range(7)], "0.0")
for j in range(9): wr.cell(r + 6, 1 + j).font = Font(name=F, size=10, bold=True, color=INK)
put(wr, r + 7, ["A design that fails any gate cannot win, whatever its total."]); wr.freeze_panes = "C5"

# ------------------------------------------------------------------ open items
wo = sheet("Not known yet", "What is not known, and what would settle it", "Each line can change the ranking.", [40, 46, 60])
head(wo, 4, ["Unknown", "Used now", "What settles it"])
for r, v in enumerate([("Installed thrust with sag", "Seller point x 0.90, 45 C, assumed resistance", "Static bench test with the real pack, duct and controller: thrust, volts, amps, temperature"), ("Battery resistance", "35 milliohm assumed for the 5.0 Ah pack", "Pulse test of the pack at 3 charge levels"), ("Vane shape", "32 x 48 mm in the contest; these touch at full travel. Follow-up C3 tapers from 15 mm (13 mm out) to 36 mm (22 to 58 mm out), same area within 1%", "Fixed by vane_clearance.py; check on the 3D model"), ("Vane force and lag", "Lift coefficient 0.85, 0.08 s", "Vanes in the jet on a load cell, with step commands"),
  ("Masses of wing, shell and duct", "Estimated from areas", "Weigh printed or laid-up samples"), ("Fan mass and hub size", "710 g, 55 mm", "Written confirmation from the seller"), ("Controller continuous current", "130 A (provisional)", "Written confirmation, then a temperature run"), ("Cruise efficiency of the fan", "0.52", "Wind tunnel or car test"), ("Cruise drag", "Area build-up x 1.15, gives a lift to drag ratio near 15, which may be optimistic", "Glide test or wind tunnel"), ("Load of the relay equipment", "20 W, 100 g", "Specification from the relay team"),
  ("Sensor errors", "Not modelled: position, speed and attitude are ideal", "Autopilot in the loop with sensor noise")], 5): put(wo, r, v)

w0 = wb["Sheet"]; w0.title = "Read me"; w0.sheet_view.showGridLines = False; w0.column_dimensions["A"].width = 26; w0.column_dimensions["B"].width = 100
w0["A1"] = "1 m relay aircraft: model sheet"; w0["A1"].font = Font(name=F, size=14, bold=True, color=INK)
for r, v in enumerate([("What this is", "Every number used by the flight simulation in flight_sim, with unit, origin and status"), ("Aircraft", "Unarmed ducted-fan tailsitter carrying a 100 g relay payload, 1 m from nose to duct exit"), ("Colours", "Blue: typed input. Black: formula or text. Green: formula that reads another sheet"), ("Status words", "supplier: a seller states it. calculated: from our own analysis. assumed: engineering judgement. unknown: nobody has given a value"), ("Limits of this sheet", "Nothing has been measured, bought, built or flown. The results are simulated, not validated"), ("How it was made", "python flight_sim/make_sheet.py, from the same files the simulator reads")], 3): put(w0, r, v); w0.cell(r, 1).font = Font(name=F, size=10, bold=True, color=INK)
wb._sheets = [wb[n] for n in ("Read me", "Results", "Entries", "Mass and balance", "Fans and batteries", "Inputs", "Simulator values", "Not known yet")]
for ws in wb: ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
out = HERE.parent / "docs/model_sheet.xlsx"; wb.save(out); print(out)
