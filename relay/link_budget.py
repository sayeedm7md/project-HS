"""Free-space link budget for the relay hop (UAV <-> ground node).

    FSPL[dB] = 20 log10(d) + 20 log10(f) + 20 log10(4 pi / c)   (Friis, 1946)
    P_rx = P_tx + G_tx + G_rx - L_cable - FSPL
    margin = P_rx - sensitivity
Radio horizon (4/3 Earth, d in km, h in m): d = 4.12 (sqrt(h1) + sqrt(h2)).

Free space only: no terrain, Fresnel-zone blockage, multipath, rain or
interference. The relay function itself belongs to the evening team's
project; this script only checks numbers exchanged through the ICD.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

import config

C = 299_792_458.0


def fspl_db(d_m, f_hz):
    d_m = np.asarray(d_m, dtype=float)
    return 20 * np.log10(d_m) + 20 * np.log10(float(f_hz)) + 20 * math.log10(4 * math.pi / C)


def radio_horizon_km(h1_m: float, h2_m: float) -> float:
    return 4.12 * (math.sqrt(h1_m) + math.sqrt(h2_m))


def budget(r: dict, d_m):
    p_rx = (r["tx_power_dbm"] + r["tx_antenna_gain_dbi"] + r["rx_antenna_gain_dbi"]
            - r["cable_losses_db"] - fspl_db(d_m, r["frequency_hz"]))
    return p_rx, p_rx - r["rx_sensitivity_dbm"]


def main(out_dir: str = "outputs") -> dict:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    r = config.load()["relay"]
    d = np.linspace(10, r["max_range_km"] * 1000, 2000)
    _, margin = budget(r, d)
    ok = d[margin >= r["fade_margin_required_db"]]
    link_km = float(ok.max() / 1000) if ok.size else 0.0
    horizon = radio_horizon_km(r["relay_altitude_m"], r["ground_antenna_height_m"])
    out = {
        "fspl_at_1km_db": round(float(fspl_db(1000, r["frequency_hz"])), 2),
        "max_range_with_fade_margin_km": round(link_km, 2),
        "radio_horizon_km": round(horizon, 1),
        "usable_range_km": round(min(link_km, horizon), 2),
        "limited_by": "link budget" if link_km < horizon else "radio horizon",
    }
    Path(out_dir).mkdir(exist_ok=True)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(d / 1000, margin, label="link margin (free space)")
    ax.axhline(r["fade_margin_required_db"], color="r", ls="--", lw=1, label="required fade margin")
    ax.axvline(horizon, color="gray", ls=":", label="radio horizon")
    ax.set_xlabel("distance [km]"); ax.set_ylabel("margin [dB]")
    ax.set_title(f"Relay hop link budget @ {r['frequency_hz']/1e9:g} GHz (illustrative inputs)", fontsize=9)
    ax.grid(alpha=0.3); ax.legend(fontsize=8)
    fig.tight_layout(); fig.savefig(Path(out_dir, "relay_link_margin.png"), dpi=130)
    Path(out_dir, "relay.json").write_text(json.dumps(out, indent=2))
    print(f"[relay] {out}")
    return out


if __name__ == "__main__":
    main(*sys.argv[1:])
