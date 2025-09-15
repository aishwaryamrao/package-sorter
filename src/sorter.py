STANDARD = "STANDARD"
SPECIAL = "SPECIAL"
REJECTED = "REJECTED"

from math import isfinite

def _validate_dimension(value, name):
    try:
        v = float(value)
    except Exception as e:
        raise ValueError(f"{name} must be a number, got {type(value).__name__}") from e
    if not isfinite(v):
        raise ValueError(f"{name} must be a finite number")
    if v < 0:
        raise ValueError(f"{name} must be >= 0")
    return v

def _validate_mass(value):
    return _validate_dimension(value, "mass")

def sort(width, height, length, mass):
    """
    Bulky: volume >= 1_000_000 cm^3 OR any dimension >= 150 cm
    Heavy: mass >= 20 kg
    REJECTED: bulky and heavy
    SPECIAL: (bulky or heavy) and not both
    STANDARD: neither bulky nor heavy
    """
    w = _validate_dimension(width, "width")
    h = _validate_dimension(height, "height")
    l = _validate_dimension(length, "length")
    m = _validate_mass(mass)

    volume = w * h * l

    bulky = False
    if volume >= 1_000_000:
        bulky = True
    if w >= 150 or h >= 150 or l >= 150:
        bulky = True

    heavy = False
    if m >= 20:
        heavy = True

    if bulky and heavy:
        return REJECTED
    if bulky or heavy:
        return SPECIAL
    return STANDARD
