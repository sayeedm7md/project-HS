"""Scores all entries with the frozen rules in docs/sim_standards.md. Writes results/scores.csv."""
import csv, json
from pathlib import Path
import trials as TR
HERE = Path(__file__).resolve().parent
# evidence points per part: 5 seller states every figure used, 2 one figure missing or conflicting, 0 no product
EVID = {"EDF120": (2, "seller figures conflict (550/710 g, 42/50 mm hub)"), "PROP16": (5, "maker bench table")}
ESC = {"EDF120": (2, "JP-150A: listed 130 A continuous not confirmed"), "PROP16": (0, "generic 60 A controller, no product chosen")}
BAT = {"5.0Ah": (5, "listed"), "6.0Ah": (5, "listed, Gens ace GEA6012S80SX9GT"), "306Wh": (0, "no product"), "300Wh": (0, "no product")}
def lin(x, a, b, pts): return round(pts * min(max((x - a) / (b - a), 0), 1), 1)
rows = []
for e in TR.D.ENTRIES:
    r = json.load(open(HERE / f"results/{e['key']}_gates.json")); m = r["mission"]; ok = m["completed"]; i = TR.nominal(e["key"])[1]; n1 = e["n"] == 1
    off = abs(i["xb"] - i["xb_ideal"]); g = r["gates"]
    s = dict(entry=e["key"], name=e["name"], by=e["by"], gates_passed=sum(g.values()), gates_failed=" ".join(k for k, v in g.items() if not v) or "none",
             thrust=lin(m["min_thrust_ratio"], 1.25, 1.75, 25) if ok else 0.0, energy=lin(m["reserve"], 0.2, 0.6, 25) if ok else 0.0, control=lin(r["random_full"]["rate"], 0.5, 1.0, 25),
             evidence=EVID[e["fan"]][0] + ESC[e["fan"]][0] + BAT[e["batt"]][0],
             packing=(4 if off < 0.001 else 2 if off <= 0.040 else 0) + (3 if n1 else 0) + (3 if e["fan"] == "EDF120" else 0))
    s["total"] = round(sum(s[k] for k in ("thrust", "energy", "control", "evidence", "packing")), 1); s["eligible"] = all(g.values())
    s.update(thrust_to_weight=m["min_thrust_ratio"], reserve=m["reserve"], completed_rate=r["random_completed"]["rate"], safe_rate=r["random_safe"]["rate"], full_rate=r["random_full"]["rate"])
    rows.append(s)
rows.sort(key=lambda s: (-s["eligible"], -s["total"]))
with open(HERE / "results/scores.csv", "w", newline="") as f: w = csv.DictWriter(f, rows[0], lineterminator="\n"); w.writeheader(); w.writerows(rows)
for s in rows: print(s["entry"], s["name"], "| total", s["total"], "| eligible", s["eligible"], "| failed", s["gates_failed"], "|", {k: s[k] for k in ("thrust", "energy", "control", "evidence", "packing")}, "| completed/safe/full", s["completed_rate"], s["safe_rate"], s["full_rate"])
