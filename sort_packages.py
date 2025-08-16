"""
Package Sorting Module

This module contains the `sort` function used in Thoughtful's robotic automation
factory to classify packages into stacks based on their volume and mass.

Rules:
- Bulky: volume >= 1,000,000 cm³ OR any dimension >= 150 cm
- Heavy: mass >= 20 kg
- REJECTED: both bulky and heavy
- SPECIAL: either bulky OR heavy
- STANDARD: neither bulky nor heavy

Includes:
- Strict type hints (Literal for return values)
- Input validation for non-negative dimensions and mass
- Comprehensive test cases including edge thresholds

Usage:
    python sort_packages.py
    or
    python3 sort_packages.py
"""
from typing import Literal

# Constants
BULKY_VOLUME_THRESHOLD = 1_000_000
BULKY_DIMENSION_THRESHOLD = 150
HEAVY_MASS_THRESHOLD = 20

def sort(
    width: int,
    height: int,
    length: int,
    mass: int
) -> Literal["STANDARD", "SPECIAL", "REJECTED"]:
    """
    Classify a package based on dimensions and weight.
    
    Args:
        width (int): Width in cm (>= 0)
        height (int): Height in cm (>= 0)
        length (int): Length in cm (>= 0)
        mass (int): Mass in kg (>= 0)
    
    Returns:
        Literal["STANDARD", "SPECIAL", "REJECTED"]: Stack name
    """
    # Input validation
    if any(x < 0 for x in (width, height, length, mass)):
        raise ValueError("Dimensions and mass must be non-negative")

    volume = width * height * length
    bulky = (
        volume >= BULKY_VOLUME_THRESHOLD
        or max(width, height, length) >= BULKY_DIMENSION_THRESHOLD
    )
    heavy = mass >= HEAVY_MASS_THRESHOLD

    if bulky and heavy:
        return "REJECTED"
    elif bulky or heavy:
        return "SPECIAL"
    return "STANDARD"


# --- Test Cases ---
def run_tests() -> None:
    # STANDARD
    assert sort(10, 10, 10, 5) == "STANDARD"
    # Bulky only
    assert sort(200, 50, 50, 10) == "SPECIAL"
    assert sort(150, 10, 10, 5) == "SPECIAL"
    assert sort(100, 100, 100, 5) == "SPECIAL"  # volume exactly threshold
    # Heavy only
    assert sort(10, 10, 10, 20) == "SPECIAL"  # mass exactly threshold
    # Both
    assert sort(200, 50, 50, 25) == "REJECTED"
    assert sort(150, 10, 10, 20) == "REJECTED"
    # Edge case: zero dimensions or mass
    assert sort(0, 0, 0, 0) == "STANDARD"
    print("✅ All tests passed!")


if __name__ == "__main__":
    run_tests()
