"""Geometry only. No clinical validation or 3D biomechanics asserted."""
from math import acos, degrees, hypot


def angle_2d(a: tuple[float, float], b: tuple[float, float], c: tuple[float, float]) -> float:
    """Joint angle ABC in degrees. Raises on zero-length segments."""
    ba = (a[0] - b[0], a[1] - b[1])
    bc = (c[0] - b[0], c[1] - b[1])
    d = hypot(*ba) * hypot(*bc)
    if d == 0:
        raise ValueError("Cannot calculate angle with coincident landmarks")
    cosine = max(-1.0, min(1.0, (ba[0]*bc[0]+ba[1]*bc[1])/d))
    return degrees(acos(cosine))
