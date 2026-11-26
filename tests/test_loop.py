import math

import pytest

import config
from relay import link_budget
from sim import hover_pitch
from sizing import estimate


@pytest.fixture(scope="module")
def cfg():
    return config.load()


def test_config_flags_illustrative(cfg):
    assert cfg["meta"]["status"] == "illustrative"
    assert all(v["validated"] is False for v in cfg["variants"].values())


def test_open_rotor_momentum_theory_hand_value():
    # T = 10 N, A = 0.1 m^2, rho = 1.225: P = 10^1.5 / sqrt(2*1.225*0.1) = 63.89 W
    p = estimate.ideal_hover_power(10, 0.1, 1.225, ducted=False)
    assert p == pytest.approx(63.89, abs=0.01)


def test_duct_with_sigma_1_saves_factor_sqrt2():
    open_p = estimate.ideal_hover_power(10, 0.1, 1.225, ducted=False)
    duct_p = estimate.ideal_hover_power(10, 0.1, 1.225, ducted=True, sigma=1.0)
    assert open_p / duct_p == pytest.approx(math.sqrt(2))


def test_sizing_outputs_positive(cfg):
    for name in cfg["variants"]:
        r = estimate.run(cfg, name)
        assert r["hover_power_input_w"] > r["hover_power_ideal_w"] > 0
        assert r["hover_endurance_min"] > 0


def test_fspl_known_value():
    # 2.4 GHz at 1 km is ~100.05 dB
    assert float(link_budget.fspl_db(1000, 2.4e9)) == pytest.approx(100.05, abs=0.01)


def test_pid_baseline_settles(cfg):
    v = config.variant(cfg, "prototype")
    m = hover_pitch.metrics(hover_pitch.simulate(cfg, v, cg_offset=True), cfg)
    assert m["settling_time_2pct_s"] < 1.5
    assert m["overshoot_pct"] < 20
    assert 0 < m["authority_left_pct"] <= 100


def test_cad_exports_stl(tmp_path):
    pytest.importorskip("cadquery")
    from cad import airframe
    paths = airframe.main(str(tmp_path))
    assert paths and all(p.stat().st_size > 1000 for p in paths)
