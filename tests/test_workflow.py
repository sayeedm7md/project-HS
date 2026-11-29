import math
from pathlib import Path

import numpy as np
import pytest

from workflow.checks import Check
from workflow.parts import airfoil
from workflow import runner

ROOT = Path(__file__).resolve().parents[1]


def test_check_statuses():
    assert Check("a", 10, 10.005, "mm", 1e-3).status == "pass"
    assert Check("a", 10, 10.2, "mm", 1e-3).status == "fail"
    assert Check("a", None, 3, "mm", 1e-3).status == "unknown"
    assert Check("a", 0.05, 0.01, "mm", None, "max").status == "pass"
    assert Check("a", 0.9, 0.5, "-", None, "min").status == "fail"


def test_naca0012_area_matches_closed_form():
    # integral of the closed-TE thickness polynomial: A/c^2 = 10 t (2/3 a0 + a1/2 + a2/3 + a3/4 + a4/5)
    t = 0.12
    a0, a1, a2, a3 = airfoil.NACA4_A
    exact = 10 * t * (2 / 3 * a0 + a1 / 2 + a2 / 3 + a3 / 4 + airfoil.A4_CLOSED / 5)
    x, z = airfoil.loop(*airfoil.naca4("0012", 20001, True))
    assert airfoil.polygon_area(x, z) == pytest.approx(exact, rel=1e-6)
    assert exact * 200**2 * 100 == pytest.approx(326_824, abs=5)   # matches the SolidWorks trial expectation


def test_reynolds():
    assert airfoil.reynolds({"rho": 1.225, "speed_ms": 12, "mu": 1.81e-5}, 200) == pytest.approx(162_431, rel=1e-4)


def test_config_validation(tmp_path):
    bad = tmp_path / "foo_v001.yaml"
    bad.write_text("id: foo_v001\npart_type: airfoil_section\n")
    with pytest.raises(ValueError):
        runner.load_iteration(bad)


def test_airfoil_v001_geometry_checks_pass():
    pytest.importorskip("cadquery")
    cfg = runner.load_iteration(ROOT / "designs/airfoil/airfoil_v001.yaml")
    geom = airfoil.build(cfg["params"])
    failed = [c.name for c in airfoil.checks(cfg["params"], geom) if c.status != "pass"]
    assert not failed, failed
