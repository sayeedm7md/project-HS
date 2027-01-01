"""Writes B_shape.svg. Dimensions in mm, copied from options_study.py / overnight/frozen.json (v13_a30_w0) and crosschecks/vane4.json."""
import math
from pathlib import Path

o = []
def line(a, b, w=1.5, c="#222", dash=""):
    o.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
def poly(p, fill="none", c="#222", w=1.5):
    o.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{fill}" stroke="{c}" stroke-width="{w}"/>')
def circ(c, r, fill="none", dash=""):
    o.append(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r:.1f}" fill="{fill}" stroke="#222" stroke-dasharray="{dash}"/>')
def text(x, y, s, size=14, anchor="middle", bold=False):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" font-weight="{"bold" if bold else "normal"}">{s}</text>')
def hdim(x1, x2, y, s, y0=None):
    for x in (x1, x2):
        line((x, y - 5), (x, y + 5), 1, "#06c")
        if y0 is not None: line((x, y0), (x, y), .5, "#06c", "3 3")
    line((x1, y), (x2, y), 1, "#06c"); text((x1 + x2) / 2, y - 5, s, 13)
def vdim(y1, y2, x, s, side=1):
    for y in (y1, y2): line((x - 5, y), (x + 5, y), 1, "#06c")
    line((x, y1), (x, y2), 1, "#06c"); text(x + 9 * side, (y1 + y2) / 2 + 4, s, 13, "start" if side > 0 else "end")

# ---- side view, nose left, 0.9 px/mm ----
k, X0, Y0 = 0.9, 170, 470
S = lambda x, up: (X0 + k * x, Y0 - k * up)
text(30, 30, "B: CONDITIONAL frozen shape (vanes x1.3, 4.5 mm, 30 mm aft; 14/12 carbon legs; packs 22.5 mm forward). Simulation design, not built. mm, stations from the nose tip.", 16, "start", True)
text(30, 52, "Conditional on: thrust stand (3% thrust-loss case FAILS), leg FEA and compression allowable NOT RUN, pack/ESC fit UNKNOWN, CG at the 4% floor.", 13, "start")
text(30, 72, "1. Side view", 15, "start", True)
poly([S(0, 0), S(40, 30), S(100, 41), S(800, 41), S(800, -41), S(100, -41), S(40, -30)], "#eee")   # nose shape is illustrative
# battery packs (light_run/confirm/frozen.json, revised): 165 long, centres 438.5 and 695.0; 47 high, 5 mm below the axis
for xc, name in ((438.5, "front pack 356-521"), (695.0, "rear pack 612-777")):
    poly([S(xc - 82.5, 18.5), S(xc + 82.5, 18.5), S(xc + 82.5, -28.5), S(xc - 82.5, -28.5)], "#fdd", "#a33", 1)
    text(S(xc, 0)[0], Y0 + 62, name, 12)
# speed controller: seller board 39 x 20, model item at 760 (placement and height not designed)
poly([S(740.5, 38), S(779.5, 38), S(779.5, 20), S(740.5, 20)], "#ffd", "#a60", 1.5)
text(S(790, 0)[0], Y0 - 82, "ESC board 741-780", 12)
line(S(770, 38), S(790, 85), .8, "#a60")
poly([S(800, 25), S(895, 25), S(895, -25), S(800, -25)], "#ccc")                                    # motor mount and motor
line(S(905, 127), S(905, -127), 4, "#a33")                                                          # propeller
for s in (1, -1):
    poly([S(862, 129 * s), S(1002, 129 * s), S(1002, 138 * s), S(862, 138 * s)], "#bbb")
    r1, r2 = 450 * math.cos(math.pi / 4), 139 * math.cos(math.pi / 4)
    line(S(888, r2 * s), S(1140, r1 * s), 4); line(S(955, 139 * math.cos(math.radians(80)) * s), S(1140, r1 * s), 1, "#555"); line(S(955, 137 * s), S(1140, r1 * s), 1, "#555")
    circ(S(1140, r1 * s), 5, "#222")
    # vane shown flat in side view: 0.25-chord point at station 1015, shaft at 0.40 chord
    le = 1015 - .25 * 99.4
    poly([S(le + .4 * (99.4 - 46), 28 * s), S(le, 48 * s), S(le, 120 * s), S(le + 99.4, 120 * s), S(le + 99.4, 48 * s), S(le + .4 * (99.4 - 46) + 46, 28 * s)], "none", "#080", 2)
    line(S(le + .4 * 99.4, 28 * s), S(le + .4 * 99.4, 120 * s), 1, "#080", "4 3")
poly([S(584, 50), S(584, 60), S(640, 66), S(734, 50)], "#ddf")                                       # wing root section, 150 chord
hdim(*[S(x, 0)[0] for x in (0, 584)], 110, "584 to wing root leading edge", Y0 - 45)
hdim(S(584, 0)[0], S(734, 0)[0], 110, "root chord 150", Y0 - 50)
hdim(S(862, 0)[0], S(1002, 0)[0], Y0 - 175, "ring 140", Y0 - 125)
hdim(S(0, 0)[0], S(800, 0)[0], Y0 + 140, "body shell 800", Y0 + 38)
hdim(S(0, 0)[0], S(905, 0)[0], Y0 + 280, "propeller plane 905", Y0 + 115)
hdim(S(0, 0)[0], S(1015, 0)[0], Y0 + 320, "vane force station 1015")
hdim(S(0, 0)[0], S(1140, 0)[0], Y0 + 360, "overall length to feet 1140", Y0 + 300)
for x, s, dy in ((630.5, "CG 630.5", 0), (635.1, "", 0)):
    circ(S(x, 0), 4, "#000" if s else "#fff")
line(S(630.5, -5), S(630.5, -80), .8, "#000")
text(S(630, 0)[0], Y0 + 100, "CG 630.5 (black), neutral point 635.1 (white): margin 4.0%, at the model floor", 13)
vdim(S(0, 41)[1], S(0, -41)[1], X0 - 25, "body dia 82", -1)
text(S(1140, 0)[0] + 12, Y0 - 290, "feet: 318 above/below", 13, "start"); text(S(1140, 0)[0] + 12, Y0 - 272, "the axis in this view", 13, "start")
text(S(300, 0)[0], Y0 - 60, "wing chord line 50 above body axis", 13)

# ---- rear view, 0.45 px/mm ----
k2, C = 0.45, (1500, 330)
R = lambda y, up: (C[0] + k2 * y, C[1] - k2 * up)
text(1130, 62, "2. Seen from behind (legs and vanes at assumed angles)", 15, "start", True)
line(R(-800, 50), R(800, 50), 5, "#447")
circ(C, k2 * 41, "#eee"); circ(C, k2 * 129); circ(C, k2 * 138); circ(C, k2 * 127, dash="4 3")
for i in range(8):
    a = i * math.pi / 4
    line(R(28 * math.cos(a), 28 * math.sin(a)), R(120 * math.cos(a), 120 * math.sin(a)), 3, "#080")
for a in (45, 135, 225, 315):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    line(R(139 * c, 139 * s), R(450 * c, 450 * s), 3); circ(R(450 * c, 450 * s), 5, "#222")
hdim(R(-800, 0)[0], R(800, 0)[0], 100, "wing span 1600", C[1] - 25)
f = 450 * math.cos(math.pi / 4)
hdim(R(-f, 0)[0], R(f, 0)[0], 515, "feet 636 apart (radius 450)", R(0, -f)[1])
text(C[0], 550, "ring: bore 258, outside 276 (9 wall, estimate); propeller 254", 13)

# ---- wing planform, 0.5 px/mm ----
k3, W = 0.5, (500, 970)
text(30, 925, "3. Wing from above (straight quarter-chord line assumed)", 15, "start", True)
Q = lambda y, x: (W[0] + k3 * y, W[1] + k3 * x)
poly([Q(-800, 19.5), Q(0, 0), Q(800, 19.5), Q(800, 91.5), Q(0, 150), Q(-800, 91.5)], "#ddf")
line(Q(-800, 37.5), Q(800, 37.5), 1, "#447", "5 4")
hdim(Q(-800, 0)[0], Q(800, 0)[0], 1090, "span 1600, area 0.178 m², mean chord 115.6")
vdim(Q(0, 0)[1], Q(0, 150)[1], Q(0, 0)[0] + 25, "root 150")
vdim(Q(800, 19.5)[1], Q(800, 91.5)[1], Q(800, 0)[0] + 18, "tip 72")

# ---- vane panel, 3.5 px/mm ----
k4 = 3.5
V = lambda x, r: (1160 + k4 * (x + 40), 1245 - k4 * (r - 28))
text(1040, 862, "4. One vane panel (8 needed)", 15, "start", True)
poly([V(-.4 * 46, 28), V(-.4 * 99.4, 48), V(-.4 * 99.4, 120), V(.6 * 99.4, 120), V(.6 * 99.4, 48), V(.6 * 46, 28)], "#dfd", "#080", 2)
line(V(0, 23), V(0, 120), 4, "#444")
text(V(0, 0)[0], V(0, 28)[1] + 75, "dark line: 4 mm carbon rod shaft at 0.40 chord", 13)
hdim(V(-39.8, 0)[0], V(59.6, 0)[0], V(0, 127)[1], "outer chord 99.4", V(0, 120)[1])
hdim(V(-18.4, 0)[0], V(27.6, 0)[0], V(0, 28)[1] + 45, "root chord 46", V(0, 28)[1])
vdim(V(0, 120)[1], V(0, 28)[1], V(-46, 0)[0], "radius 28 to 120", -1)
vdim(V(0, 48)[1], V(0, 28)[1], V(68, 0)[0], "taper 20")
for i, s in enumerate(("4.5 thick: 4.0 balsa", "+ 0.25 carbon fabric", "on each face", "air flows left to right", "travel ±15°")):
    text(V(68, 0)[0], V(0, 100)[1] + 20 * i, s, 13, "start")
text(30, 1146, "Green: vanes. Red boxes: battery packs (model envelope 165 x 52 x 47, no product chosen). Yellow: speed controller board: the rear pack", 14, "start")
text(30, 1168, "covers it for 37 mm, so it can only sit above the pack in a slot at most 19 mm high; this placement, its wiring and cooling are NOT designed.", 14, "start")
text(30, 1190, "Legs: 4, each one 14/12 mm woven carbon tube (Easy Composites CFT-WF-14-12-1, 400 long) and two steel cables (392); 64.1 g per leg, not weighed.", 14, "start")
text(30, 1212, "Nose outline, inner supports, hub, horns and wing saddle are not designed; outlines of them are illustrative or absent.", 14, "start")

Path(__file__).with_name("B_shape.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" width="1900" height="1350" font-family="Arial"><rect width="100%" height="100%" fill="#fff"/>{"".join(o)}</svg>', encoding="utf-8")
