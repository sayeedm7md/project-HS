"""Parametric airframe STUB (CadQuery). Geometry comes from config.

This is a proportion stub for print-envelope and packaging checks,
not an aerodynamic shape: body = cylinder with nose cone, straight
rectangular wing, four cruciform tail fins, and a duct ring around the tail-mounted
pusher fan (omitted only for the open_propeller sensitivity case). Axis: +Z is the nose
(tail-sitting pose, sitting on the fins).
"""
from __future__ import annotations

import sys
from pathlib import Path

import cadquery as cq

import config


def build(v: dict, ducted: bool) -> cq.Assembly:
    g = v["geometry"]
    r_body = g["body_diameter_m"] / 2 * 1000          # work in mm
    length = g["body_length_m"] * 1000
    nose = 2.0 * r_body
    rotor_r = g["rotor_diameter_m"] / 2 * 1000
    duct_chord = g["duct_chord_m"] * 1000
    duct_wall = max(2.0, 0.03 * rotor_r)

    body = (cq.Workplane("XY").circle(r_body).extrude(length - nose)
            .faces(">Z").workplane()
            .circle(r_body).workplane(offset=nose).circle(0.15 * r_body).loft())

    span = g["wing_span_m"] * 1000
    chord = g["wing_chord_m"] * 1000
    wing_z = 0.55 * length
    wing = (cq.Workplane("XZ").center(0, wing_z)
            .rect(span, chord).extrude(0.06 * chord, both=True))

    fin_span = g["tail_fin_span_m"] * 1000
    fin_chord = g["tail_fin_chord_m"] * 1000
    fins = None
    for ang in (45, 135, 225, 315):
        f = (cq.Workplane("XZ").center(r_body + fin_span / 2, fin_chord / 2)
             .rect(fin_span, fin_chord).extrude(0.05 * fin_chord, both=True)
             .rotate((0, 0, 0), (0, 0, 1), ang))
        fins = f if fins is None else fins.union(f)

    asm = cq.Assembly(name="tailsitter_stub")
    asm.add(body, name="body", color=cq.Color("gray"))
    asm.add(wing, name="wing", color=cq.Color("lightgray"))
    asm.add(fins, name="fins", color=cq.Color("gray"))
    if ducted:
        duct = (cq.Workplane("XY").workplane(offset=0.10 * length)
                .circle(rotor_r + duct_wall).circle(rotor_r + 0.5)
                .extrude(duct_chord))
        asm.add(duct, name="duct", color=cq.Color("orange"))
    return asm


def main(out_dir: str = "outputs") -> list[Path]:
    cfg = config.load()
    ducted = cfg["propulsor"] == "ducted_fan"
    Path(out_dir).mkdir(exist_ok=True)
    paths = []
    for name in cfg["variants"]:
        asm = build(config.variant(cfg, name), ducted)
        path = Path(out_dir, f"airframe_{name}.stl")
        cq.exporters.export(asm.toCompound(), str(path))
        print(f"[cad] wrote {path} ({path.stat().st_size // 1024} KiB)")
        paths.append(path)
    return paths


if __name__ == "__main__":
    main(*sys.argv[1:])
