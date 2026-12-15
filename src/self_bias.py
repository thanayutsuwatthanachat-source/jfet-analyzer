"""Grounded gate, negligible gate current; mA * kOhm = V."""
from dataclasses import dataclass
from math import isfinite, isclose

from .jfet_model import current


@dataclass(frozen=True)
class Candidate:
    id_ma: float
    vgs: float
    vds: float
    minimum_vds: float

    @property
    def valid(self):
        return self.vds >= self.minimum_vds or isclose(
            self.vds, self.minimum_vds, rel_tol=1e-12
        )


def solve(idss, vp, vdd, rd, rs):
    """Find the unique intersection of Shockley and ID = -VGS/RS."""
    current(idss, vp, 0)
    for name, value in (("VDD", vdd), ("RD", rd), ("RS", rs)):
        if not isfinite(value) or value <= 0:
            raise ValueError(f"{name} must be finite and > 0")

    low, high = vp, 0.0
    for _ in range(80):
        vgs = (low + high) / 2
        residual = vgs + rs * current(idss, vp, vgs)
        if residual == 0:
            break
        if residual < 0:
            low = vgs
        else:
            high = vgs

    drain = -vgs / rs
    vds = vdd - drain * (rd + rs)
    if not isfinite(vds) or not isclose(drain, current(idss, vp, vgs), rel_tol=1e-9):
        raise ValueError("Numerical range exceeded; check parameters and units")
    return Candidate(drain, vgs, vds, vgs - vp)
