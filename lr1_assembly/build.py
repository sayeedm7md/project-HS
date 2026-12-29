"""Generate an offline 3D view and an exchange mesh. Geometry coordinates are mm."""
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
parts = []


def part(name, group, color, vertices, faces):
    parts.append(dict(name=name, group=group, color=color, vertices=vertices, faces=faces))


def loft(name, group, color, rings, closed=True):
    size = len(rings[0])
    vertices = [vertex for ring in rings for vertex in ring]
    faces = []
    for i in range(len(rings) - 1):
        for j in range(size):
            k = (j + 1) % size
            faces.append([i * size + j, i * size + k, (i + 1) * size + k, (i + 1) * size + j])
    if closed:
        faces += [list(reversed(range(size))), list(range(len(vertices) - size, len(vertices)))]
    part(name, group, color, vertices, faces)


def circles(name, group, color, sections, closed=True, count=36):
    loft(name, group, color, [
        [(x, r * math.cos(math.tau*j/count), r * math.sin(math.tau*j/count))
         for j in range(count)] for x, r in sections
    ], closed)


def box(name, group, color, dims, centre):
    x, y, z = centre
    a, b, c = [d / 2 for d in dims]
    loft(name, group, color, [
        [(x+sign*a,y-b,z-c),(x+sign*a,y+b,z-c),(x+sign*a,y+b,z+c),(x+sign*a,y-b,z+c)]
        for sign in (-1, 1)
    ])


shell = [(0,0.5),(15,18),(35,30),(72,37.5),(680,37.5),(740,36),(795,33),(845,29),(870,28)]
circles("Fuselage outer envelope", "shell", "#a4c7ca", shell)
duct = [(870,68),(882,69),(990,68),(1000,66),(1000,60),(880,60),(870,61),(870,68)]
circles("Duct ring · nominal 120 mm ID", "structure", "#385360", duct, False)
for sign in (1,-1):
    rings = []
    for span, lead, chord in [(0,500,230),(380,513,181),(800,526,126.5)]:
        # Section envelope inspired by the project wing. No airfoil fidelity implied.
        profile = [(0,0),(.08,.031),(.25,.049),(.54,.04),(.82,.018),(1,0),(.72,-.013),(.32,-.025),(.09,-.021)]
        rings.append([(lead+px*chord,sign*span,pz*chord+(0.25-px)*chord*math.sin(math.radians(4-span/800)))
                      for px,pz in profile])
    loft("Wing envelope " + ("R" if sign==1 else "L"), "structure", "#4ca6a3", rings)
for i in range(4):
    a = math.tau*(i+0.5)/4
    def fin(x, r, offset):
        return (x,r*math.cos(a)-offset*math.sin(a),r*math.sin(a)+offset*math.cos(a))
    loft(f"Tail fin {i+1}", "structure", "#559b9b", [
        [fin(895,67,-2),fin(995,67,-2),fin(995,67,2),fin(895,67,2)],
        [fin(925,158,-1),fin(995,158,-1),fin(995,158,1),fin(925,158,1)],
    ])
circles("EDF motor hub envelope", "fan", "#cb8b44", [(890,27),(942,27)], count=24)
for i in range(12):
    angle=math.tau*i/12
    def blade(x,r,offset):
        return (x,r*math.cos(angle)-offset*math.sin(angle),r*math.sin(angle)+offset*math.cos(angle))
    loft(f"Rotor blade {i+1} · schematic", "fan", "#d8a557", [
        [blade(908,26,-3),blade(923,26,-3),blade(923,26,4),blade(908,26,4)],
        [blade(914,58,3),blade(929,58,3),blade(929,58,7),blade(914,58,7)],
    ])
for i in range(8):
    a=math.tau*i/8
    def vane(x,r,h):
        return (x,r*math.cos(a)-h*math.sin(a),r*math.sin(a)+h*math.cos(a))
    loft(f"Vane {i+1} · schematic", "fan", "#a97949", [
        [vane(955,22,-1),vane(987,22,-1),vane(987,22,1),vane(955,22,1)],
        [vane(955,59,-1),vane(987,59,-1),vane(987,59,1),vane(955,59,1)]
    ])

box("Battery fit budget · 360 × 48 × 44 mm", "battery", "#e4a94e", (360,48,44),(302,0,0))
box("Flight computer bay · fit budget", "avionics", "#5d9be6", (65,32,22),(73,0,0))
box("100 g relay bay · fit budget", "relay", "#d88289", (100,45,32),(635,0,-8))
box("ESC fit budget · 75 × 42 × 30 mm", "esc", "#657fd4", (75,42,30),(800,0,0))
box("Spar station witness", "structure", "#234851", (12,450,10),(569,0,0))
box("CG target witness", "cg", "#f35460", (3,92,3),(551,0,0))

data = dict(parts=parts, cases=json.loads((HERE / "mission.json").read_text()))
template = (HERE / "viewer.template").read_text()
(HERE / "LR1-A-hardware-build.html").write_text(template.replace("/* DATA */",json.dumps(data, separators=(",",":"))),encoding="utf-8")

with (HERE / "LR1-A-hardware-build.obj").open("w",encoding="utf-8") as output:
    output.write("# Project HS LR1-A conceptual packaging geometry, mm\n")
    offset = 1
    for item in parts:
        output.write("o " + item["name"].split(" · ")[0].replace(" ","_") + "\n")
        for vertex in item["vertices"]:
            output.write("v {:.5f} {:.5f} {:.5f}\n".format(*vertex))
        for face in item["faces"]:
            output.write("f " + " ".join(str(index+offset) for index in face) + "\n")
        offset += len(item["vertices"])
print(f"Generated {len(parts)} labeled parts")
