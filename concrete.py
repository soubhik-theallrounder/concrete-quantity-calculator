"""Material quantities for nominal mix concrete. Standard library only.

Uses the common site method: wet volume x dry volume factor, split by the mix ratio.
"""
MIXES = {"M7.5": (1, 4, 8), "M10": (1, 3, 6), "M15": (1, 2, 4), "M20": (1, 1.5, 3), "M25": (1, 1, 2)}
DRY_FACTOR = 1.54          # dry volume is about 1.54 times the wet volume
BAG_VOLUME_M3 = 0.0347     # one 50 kg bag of cement, about 1440 kg per cubic metre
CUBIC_M_TO_CFT = 35.3147


def volume_slab(length, width, thickness):
    return length * width * thickness


def volume_column(width, depth, height, count=1):
    return width * depth * height * count


def volume_circular(diameter, height, count=1):
    import math
    return math.pi * (diameter / 2) ** 2 * height * count


def quantities(wet_volume_m3, grade="M20", wastage_pct=5.0):
    if grade not in MIXES:
        raise ValueError(f"unknown grade {grade}")
    if wet_volume_m3 < 0:
        raise ValueError("volume cannot be negative")
    c, s, a = MIXES[grade]
    total = c + s + a
    dry = wet_volume_m3 * DRY_FACTOR * (1 + wastage_pct / 100)
    cement_m3 = dry * c / total
    return {
        "grade": grade,
        "dry_volume_m3": dry,
        "cement_m3": cement_m3,
        "cement_bags": cement_m3 / BAG_VOLUME_M3,
        "sand_m3": dry * s / total,
        "aggregate_m3": dry * a / total,
    }
