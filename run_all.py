"""Run the whole loop: config -> sizing -> CAD -> sim -> relay -> outputs/summary.md"""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import config
from relay import link_budget
from sim import hover_pitch
from sizing import estimate


def main(out_dir: str = "outputs", skip_cad: bool = False) -> None:
    cfg = config.load()
    sizing = estimate.main(out_dir)
    stl = []
    if not skip_cad:
        try:
            from cad import airframe
            stl = [str(p) for p in airframe.main(out_dir)]
        except ImportError as e:
            print(f"[cad] skipped: {e} (pip install cadquery)")
    sim = hover_pitch.main(out_dir)
    relay = link_budget.main(out_dir)

    lines = [
        "# Loop summary",
        "",
        f"Generated {datetime.now(timezone.utc):%Y-%m-%d %H:%M UTC} from `config/params.yaml`.",
        f"Config status: **{cfg['meta']['status']}**. Configuration: tail-mounted pusher ducted fan; propulsor model `{cfg['propulsor']}` (supervisor confirmation pending).",
        "",
        "> All numbers below come from ILLUSTRATIVE inputs and simple models.",
        "> They are simulation/estimate outputs, not measurements.",
        "",
        "## Sizing",
        "",
        "```json", json.dumps(sizing, indent=2), "```",
        "",
        f"## Hover pitch sim ({cfg['meta']['active_variant']})",
        "",
        "```json", json.dumps(sim, indent=2), "```",
        "",
        "## Relay link budget",
        "",
        "```json", json.dumps(relay, indent=2), "```",
        "",
        "## CAD",
        "",
        *([f"- `{p}`" for p in stl] or ["- skipped"]),
        "",
    ]
    Path(out_dir, "summary.md").write_text("\n".join(lines))
    print(f"[done] wrote {out_dir}/summary.md")


if __name__ == "__main__":
    main(skip_cad="--skip-cad" in sys.argv)
