"""Config loader: one YAML file drives every module."""
from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import yaml

DEFAULT_PATH = Path(__file__).with_name("params.yaml")


def load(path: str | Path | None = None) -> dict[str, Any]:
    """Load params; TAILSITTER_CONFIG=<file> overrides the default (e.g. a pusher variant)."""
    path = path or os.environ.get("TAILSITTER_CONFIG") or DEFAULT_PATH
    with open(path, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    if cfg["layout"] not in ("ducted_single_rotor", "pusher"):
        raise ValueError(f"unknown layout: {cfg['layout']}")
    return cfg


def variant(cfg: dict[str, Any], name: str | None = None) -> dict[str, Any]:
    name = name or cfg["meta"]["active_variant"]
    return cfg["variants"][name]
