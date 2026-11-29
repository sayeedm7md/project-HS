"""Generic check engine: compare a measured value against an expected one with a tolerance."""
from __future__ import annotations

from dataclasses import asdict, dataclass


@dataclass
class Check:
    name: str
    expected: float | None
    actual: float | None
    unit: str
    tol: float | None          # allowed |actual-expected| (abs) or fraction (rel)
    mode: str = "rel"          # rel | abs | max (actual <= expected) | min (actual >= expected) | info
    expected_kind: str = "analytic"
    actual_kind: str = "cad"
    note: str = ""

    @property
    def status(self) -> str:
        if self.mode == "info":
            return "info"
        if self.expected is None or self.actual is None:
            return "unknown"
        if self.mode == "max":
            return "pass" if self.actual <= self.expected else "fail"
        if self.mode == "min":
            return "pass" if self.actual >= self.expected else "fail"
        err = abs(self.actual - self.expected)
        if self.mode == "rel":
            err = err / abs(self.expected) if self.expected else float("inf")
        return "pass" if err <= self.tol else "fail"

    @property
    def error(self) -> float | None:
        if self.expected is None or self.actual is None:
            return None
        return self.actual - self.expected

    def row(self) -> dict:
        d = asdict(self)
        d["status"] = self.status
        d["error"] = self.error
        return d


def summarize(checks: list[Check]) -> dict:
    out = {"pass": 0, "fail": 0, "unknown": 0, "info": 0}
    for c in checks:
        out[c.status] += 1
    return out
