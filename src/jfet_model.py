"""N-channel JFET transfer model. Units: mA, V, kOhm."""
from math import isfinite


def current(idss, vp, vgs):
    """Return ID in mA, assuming sufficient VDS for saturation."""
    if not isfinite(idss) or idss <= 0:
        raise ValueError("IDSS must be finite and > 0 mA")
    if not isfinite(vp) or vp >= 0:
        raise ValueError("VP must be finite and < 0 V")
    if not isfinite(vgs) or vgs > 0:
        raise ValueError("VGS must be finite and <= 0 V")
    if vgs <= vp:
        return 0.0
    return idss * (1 - vgs / vp) ** 2


def curve(idss, vp, start, stop):
    """Sample 201 (VGS, ID) pairs including both endpoints."""
    if not start < stop:
        raise ValueError("VGS start must be less than stop")
    voltages = [start + (stop - start) * (i / 200) for i in range(200)]
    return [(v, current(idss, vp, v)) for v in voltages + [stop]]
