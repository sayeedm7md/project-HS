"""Part plugins. A plugin module must define:

    build(params) -> Geometry          make the CAD (and any section data the sim needs)
    checks(params, geom) -> [Check]    expected (analytic / reference) vs measured on the CAD
    simulate(params, geom, sim_cfg, out_dir) -> dict   run the solver(s), write CSV + plots
    constraint_values(params, geom) -> dict            values to compare with prototype limits

Register a new part by adding it to PARTS. Fuselage, duct, fin, vane... follow the same shape.
"""
from importlib import import_module

PARTS = {
    "airfoil_section": "workflow.parts.airfoil",
    "wing_planform": "workflow.parts.wing",
}


def get(part_type: str):
    if part_type not in PARTS:
        raise KeyError(f"unknown part type '{part_type}'. Known: {sorted(PARTS)}")
    return import_module(PARTS[part_type])
