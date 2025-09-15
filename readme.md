# Technical Screen – Package Sorter

Dispatch packages to the correct stack based on volume and mass.

## Rules
- **Bulky**: volume ≥ 1,000,000 cm³ OR any dimension ≥ 150 cm
- **Heavy**: mass ≥ 20 kg
- **Stacks**:
    - `STANDARD`: neither bulky nor heavy
    - `SPECIAL`: bulky OR heavy (but not both)
    - `REJECTED`: bulky AND heavy

## Project Layout

- src/sorter.py # main function

- tests/test_sorter.py # unit tests

## How to Run
```bash
pip install -r requirements.txt
pytest -q