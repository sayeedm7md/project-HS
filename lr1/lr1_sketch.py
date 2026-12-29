"""Draw the LR1-A layout (top and side views, standing pose). Schematic, not CAD."""
import math
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle

L, DUCT_C, R_O, R_I = 1.00, 0.13, 0.068, 0.060
SPAN, CR, TAPER, XLE = 1.60, 0.230, 0.55, 0.50
CT = CR * TAPER; SW = (CR - CT) / 4
FUS = [(0, 0.0), (0.03, 0.022), (0.10, 0.034), (0.18, 0.0375), (0.70, 0.0375), (0.80, 0.031), (0.87, 0.0275)]
XCG, XNP = 0.554, 0.5685

fig, ax = plt.subplots(1, 3, figsize=(13, 5.2), gridspec_kw=dict(width_ratios=[2.2, 1.6, 0.9]))
# top view (x right = aft)
a = ax[0]
up = [(x, r) for x, r in FUS]; lo = [(x, -r) for x, r in reversed(FUS)]
a.add_patch(Polygon(up + lo, closed=True, fc="#d9d4c7", ec="k", lw=1))
for s in (1, -1):
    a.add_patch(Polygon([(XLE, 0.0375 * s), (XLE + SW, SPAN / 2 * s), (XLE + SW + CT, SPAN / 2 * s), (XLE + CR, 0.0375 * s)],
                        closed=True, fc="#9fb8c9", ec="k", lw=1))
a.add_patch(Rectangle((L - DUCT_C, -R_O), DUCT_C, 2 * R_O, fc="#7f8c8d", ec="k"))
for s in (1, -1):
    a.add_patch(Polygon([(L - 0.105, R_O * s), (L - 0.005, (R_O + 0.064) * s), (L, (R_O + 0.064) * s), (L - 0.005, R_O * s)],
                        closed=True, fc="#7f8c8d", ec="k", lw=0.8))
a.add_patch(Rectangle((0.14, -0.03), 0.42, 0.06, fc="none", ec="#c0392b", ls="--"))
a.annotate("battery 12S2P Li-ion,\nslides to set CG", xy=(0.25, 0.03), xytext=(0.0, 0.32), fontsize=8, color="#c0392b", arrowprops=dict(arrowstyle="-", color="#c0392b"))
a.add_patch(Rectangle((0.565, -0.032), 0.10, 0.064, fc="none", ec="#27ae60", ls=":"))
a.annotate("payload drawer\n(relay, swappable)", xy=(0.615, -0.032), xytext=(0.0, -0.40), fontsize=8, color="#27ae60", arrowprops=dict(arrowstyle="-", color="#27ae60"))
a.annotate("avionics", xy=(0.07, 0.02), xytext=(0.0, 0.16), fontsize=8, arrowprops=dict(arrowstyle="-"))
a.plot([XCG], [0], "k+", ms=12, mew=2); a.annotate("CG 554 mm", xy=(XCG, 0), xytext=(0.78, -0.30), fontsize=8, arrowprops=dict(arrowstyle="-"))
a.plot([XNP], [0], "kx", ms=8); a.annotate("neutral point 569 mm (VLM)", xy=(XNP, 0), xytext=(0.74, 0.30), fontsize=8, arrowprops=dict(arrowstyle="-"))
a.annotate("", xy=(0, -0.86), xytext=(L, -0.86), arrowprops=dict(arrowstyle="<->"))
a.text(L / 2, -0.84, "1000 mm nose to duct exit", ha="center", fontsize=9)
a.annotate("", xy=(1.08, -0.8), xytext=(1.08, 0.8), arrowprops=dict(arrowstyle="<->"))
a.text(1.10, 0, "1600 mm span", rotation=90, va="center", fontsize=9)
a.set_xlim(-0.05, 1.2); a.set_ylim(-0.92, 0.88); a.set_aspect("equal"); a.set_title("Top view, cruise (fan at the tail)")
a.axis("off")
# side view
b = ax[1]
b.add_patch(Polygon(up + lo, closed=True, fc="#d9d4c7", ec="k"))
b.add_patch(Rectangle((XLE, -0.008), CR, 0.016, fc="#9fb8c9", ec="k"))
b.add_patch(Rectangle((L - DUCT_C, -R_O), DUCT_C, 2 * R_O, fc="#7f8c8d", ec="k"))
b.add_patch(Rectangle((L - DUCT_C + 0.005, -R_I), 0.075, 2 * R_I, fc="#bdc3c7", ec="k", lw=0.5))
b.text(L - DUCT_C + 0.04, 0.0, "fan\n120", ha="center", va="center", fontsize=7)
for xv in (0.95, 0.975):
    b.plot([xv, xv], [-R_I + 0.01, R_I - 0.01], color="#e67e22", lw=2)
b.text(0.955, R_O + 0.02, "stators + 8 vanes", fontsize=7, ha="center")
b.text(0.5, 0.06, "d = 75 mm (fineness 11.6)", fontsize=8)
b.set_xlim(-0.03, 1.05); b.set_ylim(-0.25, 0.25); b.set_aspect("equal"); b.set_title("Side view"); b.axis("off")
# standing pose
c = ax[2]
c.add_patch(Polygon([(r, x) for x, r in FUS] + [(-r, x) for x, r in reversed(FUS)], closed=True, fc="#d9d4c7", ec="k"))
c.add_patch(Rectangle((-0.115, XLE), 0.23, CR, fc="#9fb8c9", ec="k", alpha=0.6))
c.add_patch(Rectangle((-R_O, L - DUCT_C), 2 * R_O, DUCT_C, fc="#7f8c8d", ec="k"))
for s in (1, -1):
    c.plot([s * R_O, s * (R_O + 0.064 * 0.707 + 0.04)], [L - 0.1, L + 0.0], "k-", lw=2)
c.plot([-0.25, 0.25], [L, L], "k-", lw=0.8)
c.plot([0], [XCG], "k+", ms=12, mew=2); c.text(0.02, XCG, "CG 446 mm\nabove feet", fontsize=7)
c.set_ylim(L + 0.05, -0.05); c.set_xlim(-0.3, 0.3); c.set_aspect("equal"); c.set_title("Standing, hover axis"); c.axis("off")
fig.suptitle("LR1-A layout sketch (schematic, mm from the nose)", fontsize=11)
fig.tight_layout()
Path(__file__).with_name("img").mkdir(exist_ok=True)
fig.savefig(Path(__file__).with_name("img") / "lr1_layout.png", dpi=140)
