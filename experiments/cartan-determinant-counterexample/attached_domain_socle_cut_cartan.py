"""Exact Cartan arithmetic for the specified attached-domain socle cut.

All module, Hom, and indecomposability statements are symbolic inputs.
This checks their scalar assembly over the integers, without module operations.
"""

import json
import platform
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/cartan-determinant-counterexample/2026-10-25-attached-domain-socle-cut-cartan.json"
d, s = sp.symbols("d s", integer=True)
old = sp.Matrix([[d + 1, d, d - 1],
                 [d + 2, d + 1, d],
                 [d + 4, d + 3, d + 1]])
p = sp.Matrix([1, 0, 2])
into = 2 * old * p - sp.Matrix([s, s, 4])
out_of = p.T * old + (2 * d - 1) * sp.ones(1, 3)
endomorphisms = 30 * d - s + 8
# Order: P0, P1, P2, Z, E_cut. Z->E has the genuinely new seventh map.
matrix = old.row_join(sp.Matrix([0, 1, 1])).row_join(into).col_join(
    sp.Matrix([[1, 1, 1, 1, 7]])
).col_join(out_of.row_join(sp.Matrix([[4, endomorphisms]])))
schur = (matrix[3:, 3:] - matrix[3:, :3] * old.inv() * matrix[:3, 3:]).applyfunc(sp.simplify)
assert schur == sp.Matrix([[0, 1], [3 - 2 * d, 0]])
assert sp.simplify(matrix.det()) == 3 - 2 * d
assert sp.simplify(sum(matrix)) == 72 * d - 3 * s + 59
actual = matrix.subs({d: 318351, s: 297})
assert all(value >= 0 for value in actual)
assert actual.rank() == 5 and actual.det() == -636699
assert sum(actual) == 22920440
output = {
    "date": "2026-10-25",
    "agent": "/root",
    "field": "Q",
    "scope": "Exact scalar assembly for the single specified z=fy socle cut of the attached-domain evaluator. Symbolic Hom and basicness inputs; no parameter search or module computation.",
    "python_version": platform.python_version(),
    "sympy_version": sp.__version__,
    "coefficient_dimension": 318351,
    "augmentation_projective_dimension": 297,
    "objects": ["P0_R", "P1_R", "P2_R", "Z_path", "E_socle_cut"],
    "Hom_matrix": [[int(entry) for entry in row] for row in actual.tolist()],
    "symbolic_Schur_matrix": [[str(entry) for entry in row] for row in schur.tolist()],
    "determinant_formula": "3-2*d",
    "dimension_formula": "72*d-3*s+59",
    "rank": 5,
    "determinant": -636699,
    "algebra_dimension": 22920440,
}
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps({key: output[key] for key in
                  ("rank", "determinant", "algebra_dimension", "symbolic_Schur_matrix")}))
