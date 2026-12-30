"""Exact scalar borders for the specified attached augmentation row.

The Hom formulas and basicness are symbolic inputs from the linked proof.
This program reads the earlier complete Cartan certificate; it performs no
algebra/module operations and does not compute projective resolutions.
"""

import hashlib
import json
import platform
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data/cartan-determinant-counterexample/2026-10-25-encoded-regular-tor-carrier-cartan.json"
OUTPUT = ROOT / "data/cartan-determinant-counterexample/2026-10-25-attached-augmentation-row-cartan.json"
source_bytes = SOURCE.read_bytes()
source = json.loads(source_bytes)
matrix = sp.Matrix(source["Hom_matrix"])
coefficient = sp.Matrix(source["one_point_Hom_matrix"])
n = sp.Matrix(source["coefficient_projective_dimensions"])
d = source["coefficient_dimension"]
f, g = 5, 6
s = n[f]
socle = sp.eye(7)[:, g]
assert matrix.shape == (11, 11) and matrix.det() == -1
assert coefficient.shape == (7, 7) and coefficient.det() == 1
assert d == 318351 and s == 297

# Source-row Hom convention. The new ordinary module is A=J_f+kc+kd,
# with cJ=fJ and dJ=hJ. These formulas apply to that specified repair.
column = sp.Matrix([s, s, s + 2]).col_join(
    coefficient[:, f] + s * n
).col_join(sp.zeros(1, 1))
row = sp.Matrix([[2 * d + 1, 2 * d + 1, 2 * d]]).row_join(
    (4 * d + 1) * n.T + socle.T
).row_join(sp.Matrix([[2]]))
corner = 1 + 2 * s
bordered = matrix.row_join(column).col_join(row.row_join(sp.Matrix([[corner]])))
schur = corner - (row * matrix.inv() * column)[0]
assert all(entry >= 0 for entry in bordered)
assert bordered.det() == matrix.det() * schur == 954158


def integer_rows(value):
    return [[int(entry) for entry in line] for line in value.tolist()]


cases = []
for label, deleted in [("adjoin_A", None), ("exchange_E_f_for_A", 3 + f),
                       ("exchange_Z_for_A", 10)]:
    selected = [i for i in range(12) if i != deleted]
    current = bordered.extract(selected, selected)
    objects = source["objects"] + ["A_attached"]
    cases.append({
        "operation": label,
        "objects": [objects[i] for i in selected],
        "Hom_matrix": integer_rows(current),
        "determinant": int(current.det()),
        "rank": current.rank(),
        "algebra_dimension": int(sum(current)),
    })
assert [case["determinant"] for case in cases] == [954158, 0, 953271]

output = {
    "date": "2026-10-25",
    "agent": "/root",
    "field": "Q",
    "scope": "Exact scalar assembly of the attached-row Hom border and two specified exchanges. Symbolic Hom formulas and basicness are inputs, not computationally verified module claims.",
    "python_version": platform.python_version(),
    "sympy_version": sp.__version__,
    "input": str(SOURCE.relative_to(ROOT)),
    "input_sha256": hashlib.sha256(source_bytes).hexdigest(),
    "attached_module_dimension": int(3 * s + 2),
    "Hom_into_A": [int(entry) for entry in column],
    "Hom_from_A": [int(entry) for entry in row],
    "End_A_dimension": int(corner),
    "Schur_scalar": int(schur),
    "cases": cases,
}
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps({"attached_module_dimension": output["attached_module_dimension"],
                  "Schur_scalar": output["Schur_scalar"],
                  "cases": [{key: case[key] for key in
                             ("operation", "determinant", "rank", "algebra_dimension")}
                            for case in cases]}))
