"""Exact scalar check for the symbolically constructed full-row completion.

Run from the repository root with uv run python <this file>.
The six-simple resolution is a separate symbolic proof, not checked here.
"""

import json
import platform
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/cartan-determinant-counterexample/2026-10-25-triangular-full-row-completion-arithmetic.json"
H = sp.Matrix([
    [4, 3, 2, 2, 0, 1],
    [5, 4, 3, 2, 1, 1],
    [7, 6, 4, 2, 1, 1],
    [1, 1, 1, 1, 0, 0],
    [2, 2, 2, 1, 1, 1],
    [2, 2, 1, 1, 0, 1],
])
r = sp.Matrix([-1, 2, -2, 1, 1, 0])
augmentation_simple = sp.Matrix([0, 0, 0, 0, 0, 1])
assert sum(H) == 69
assert H.det() == 1
assert H.rank() == 6
assert H * r == augmentation_simple
output = {
    "date": "2026-10-25",
    "agent": "/root",
    "constructing_agent": "/root/geometric_orientation",
    "field": "Q",
    "scope": "One symbolically constructed source-row Hom matrix; exact dimension, determinant, rank, and augmentation-defect column identity only.",
    "python_version": platform.python_version(),
    "sympy_version": sp.__version__,
    "objects": ["P0", "P1", "P2", "J_e", "Z", "Q_f"],
    "Hom_matrix": [[int(x) for x in row] for row in H.tolist()],
    "dimension": 69,
    "determinant": 1,
    "rank": 6,
    "column_coefficients": [int(x) for x in r],
    "column_result": [int(x) for x in augmentation_simple],
}
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps({"dimension": 69, "determinant": 1, "rank": 6}))
