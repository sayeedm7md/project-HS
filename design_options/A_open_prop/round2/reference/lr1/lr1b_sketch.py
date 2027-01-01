"""Draw the LR1-B layout (500 mm fuselage, free wing). Schematic, not CAD. Reads lr1b_results.json."""
import json
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon
R = json.loads(Path(__file__).with_name("lr1b_results.json").read_text())
P = R["placement"]
L, DUCT_C, R_O, LIP = 0.50, 0.13, 0.068, 0.37
SPAN, CR, TP = 1.80, 0.17, 0.65; CT = CR * TP; SW = (CR - CT) / 4; XLE = P["x_le"]; YC = 0.10
FUS = [(0, 0.0), (0.03, 0.022), (0.08, 0.034), (0.11, 0.0375), (0.33, 0.0375), (0.36, 0.031), (0.37, 0.0275)]
fig, ax = plt.subplots(1, 2, figsize=(12, 5.6), gridspec_kw=dict(width_ratios=[2.4, 1.3]))
a = ax[0]
up = [(x, r) for x, r in FUS]; lo = [(x, -r) for x, r in reversed(FUS)]
for s in (1, -1):
    te_in = LIP - 0.01; f = YC / (SPAN / 2); c_y = CR + (CT - CR) * f
    a.add_patch(Polygon([(XLE, 0), (XLE + SW, SPAN / 2 * s), (XLE + SW + CT, SPAN / 2 * s),
                         (XLE + SW * f + c_y, YC * s), (te_in, YC * s * 0.75), (te_in, 0)], closed=True, fc="#9fb8c9", ec="k"))
a.add_patch(Polygon(up + lo, closed=True, fc="#d9d4c7", ec="k"))
a.add_patch(Rectangle((LIP, -R_O), DUCT_C, 2 * R_O, fc="#7f8c8d", ec="k"))
for s in (1, -1):
    a.add_patch(Polygon([(L - 0.105, R_O * s), (L - 0.005, (R_O + 0.064) * s), (L, (R_O + 0.064) * s), (L - 0.005, R_O * s)], closed=True, fc="#7f8c8d", ec="k"))
a.add_patch(Rectangle((0.005, -0.02), 0.095, 0.04, fc="none", ec="k", ls=":"))
a.add_patch(Rectangle((0.10, -0.03), 0.19, 0.06, fc="none", ec="#c0392b", ls="--"))
a.add_patch(Rectangle((0.305, -0.032), 0.065, 0.064, fc="none", ec="#27ae60", ls=":"))
a.plot([0.297, 0.297], [-0.9, 0.9], color="k", lw=0.6, ls="-.")
a.annotate("ESC + flight controller", xy=(0.05, 0.02), xytext=(-0.55, 0.25), fontsize=8, arrowprops=dict(arrowstyle="-"))
a.annotate("battery 12S2P 18650,\n24 cells, 195 mm", xy=(0.2, 0.03), xytext=(-0.55, 0.42), fontsize=8, color="#c0392b", arrowprops=dict(arrowstyle="-", color="#c0392b"))
a.annotate("payload bay 65 mm", xy=(0.34, -0.032), xytext=(-0.55, -0.30), fontsize=8, color="#27ae60", arrowprops=dict(arrowstyle="-", color="#27ae60"))
a.annotate("wing spar", xy=(0.297, 0.6), xytext=(0.72, 0.62), fontsize=8, arrowprops=dict(arrowstyle="-"))
a.annotate("root trailing edge cut back\nto clear the duct lip", xy=(LIP - 0.01, 0.05), xytext=(0.72, 0.30), fontsize=8, arrowprops=dict(arrowstyle="-"))
a.plot([P["x_cg"]], [0], "k+", ms=12, mew=2)
a.annotate(f"CG {P['x_cg']*1000:.0f} mm, NP {P['x_np']*1000:.0f} mm", xy=(P["x_cg"], 0), xytext=(0.72, -0.25), fontsize=8, arrowprops=dict(arrowstyle="-"))
a.annotate("", xy=(0, -0.98), xytext=(L, -0.98), arrowprops=dict(arrowstyle="<->")); a.text(L / 2, -0.96, "500 mm fuselage, nose tip to duct exit", ha="center", fontsize=9)
a.annotate("", xy=(0.66, -0.9), xytext=(0.66, 0.9), arrowprops=dict(arrowstyle="<->")); a.text(0.68, 0, "1800 mm span", rotation=90, va="center", fontsize=9)
a.set_xlim(-0.58, 1.15); a.set_ylim(-1.02, 0.95); a.set_aspect("equal"); a.axis("off"); a.set_title("Top view, cruise")
c = ax[1]
c.add_patch(Polygon([(r, x) for x, r in FUS] + [(-r, x) for x, r in reversed(FUS)], closed=True, fc="#d9d4c7", ec="k"))
c.add_patch(Rectangle((-0.09, XLE), 0.18, LIP - 0.01 - XLE, fc="#9fb8c9", ec="k", alpha=0.6))
c.add_patch(Rectangle((-R_O, LIP), 2 * R_O, DUCT_C, fc="#7f8c8d", ec="k"))
for s in (1, -1): c.plot([s * R_O, s * (R_O + 0.085)], [L - 0.1, L], "k-", lw=2)
c.plot([-0.25, 0.25], [L, L], "k-", lw=0.8); c.plot([0], [P["x_cg"]], "k+", ms=12, mew=2)
c.text(0.03, P["x_cg"], f"CG {R['cg_height_above_feet_m']*1000:.0f} mm\nabove feet", fontsize=8)
c.set_ylim(L + 0.05, -0.05); c.set_xlim(-0.28, 0.28); c.set_aspect("equal"); c.axis("off"); c.set_title("Standing, hover axis")
fig.suptitle("LR1-B layout sketch (schematic, mm from the nose)", fontsize=11); fig.tight_layout()
fig.savefig(Path(__file__).with_name("img") / "lr1b_layout.png", dpi=140)
