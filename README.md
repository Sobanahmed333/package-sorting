# Package Sorting Function

This project implements a sorting function for Thoughtful's robotic automation factory.  
It classifies packages into the correct stack based on volume and mass.

## Rules
- **Bulky**: Volume ≥ 1,000,000 cm³ **or** any dimension ≥ 150 cm
- **Heavy**: Mass ≥ 20 kg
- **REJECTED**: Both bulky and heavy
- **SPECIAL**: Either bulky or heavy
- **STANDARD**: Neither bulky nor heavy

## Files
- `sort_packages.py` — main script with function, type hints, validation, and tests.

## Requirements
Python 3.8+ (tested on Python 3.12.3)

## Run Tests
```bash
  python3 sort_packages.py
```