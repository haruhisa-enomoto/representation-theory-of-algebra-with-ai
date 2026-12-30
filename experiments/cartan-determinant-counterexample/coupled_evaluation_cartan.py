"""Exact Cartan arithmetic for the specified coupled evaluation constructions.

Modules, all Hom formulas, and basicness are symbolic inputs from the proof
notes. This program checks only the assembled integer matrices and Schur
identities. It performs no algebra/module operations or parameter search.
"""

import json
import platform
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/cartan-determinant-counterexample/2026-10-25-coupled-evaluation-cartan.json"
d, s, m = sp.symbols("d s m", integer=True)
old = sp.Matrix([[d + 1, d, d - 1],
                 [d + 2, d + 1, d],
                 [d + 4, d + 3, d + 1]])
zcolumn = sp.Matrix([0, 1, 1])
p = sp.Matrix([1, 0, 2])
trow = sp.Matrix([[d + 3, d + 2, d]])
tcolumn = old[:, 2] - sp.Matrix([0, 0, 1])
values = {d: 318351, s: 297, m: 2 * 318351 - 5}


def assemble(column, row, z_to_e, e_to_z, end_e):
    return old.row_join(zcolumn).row_join(column).col_join(
        sp.ones(1, 3).row_join(sp.Matrix([[1, z_to_e]]))
    ).col_join(row.row_join(sp.Matrix([[e_to_z, end_e]])))


def schur(matrix):
    return (matrix[3:, 3:] - matrix[3:, :3] * old.inv()
            * matrix[:3, 3:]).applyfunc(sp.simplify)


asymmetric = assemble(
    sp.Matrix([7 * d - s - 1, 7 * d - s + 6, 7 * d + 12]),
    sp.Matrix([[3 * d + 10, 3 * d + 7, 3 * d + 2]]),
    8, 2, 21 * d - s + 34,
)
assert schur(asymmetric) == sp.Matrix([[0, 1], [-1, 4]])

column = old * sp.Matrix([2, 0, m + 5]) - sp.Matrix([s, s, 4])
row = p.T * old + sp.Matrix([[2 * d, 2 * d, 2 * d - 1]]) + m * trow
common = (m * m + 12 * m + 35) * d
coupled = assemble(column, row, m + 8, m + 4, common + 5 * m + 10 - s)
orthogonal = assemble(column, row, m + 8, m + 4, common + 4 * m + 9 - s)
full_domain = assemble(column - sp.Matrix([0, 0, s - 1]), row,
                       m + 8, m + 4, common + 5 * m + 13 - (m + 5) * s)
assert schur(coupled) == sp.Matrix([[0, 1], [m + 4 - 2 * d, 3 * m - s + 4]])
assert schur(orthogonal) == sp.Matrix([[0, 1], [m + 4 - 2 * d, 2 * m - s + 3]])
assert schur(full_domain) == sp.Matrix([[0, 1], [m + 4 - 2 * d, 2 * m - 2 * s + 4]])

# The targeted old T_z adjunction to the direct-sum coupled construction.
border_column = tcolumn.col_join(sp.Matrix([2, (m + 5) * d - 3]))
border_row = trow.row_join(sp.Matrix([[1, (m + 7) * d + 5]]))
adjoined = coupled.row_join(border_column).col_join(
    border_row.row_join(sp.Matrix([[d]])))
assert schur(adjoined) == sp.Matrix([
    [0, 1, 1], [m + 4 - 2 * d, 3 * m - s + 4, m], [1, 3, 1],
])

cases = []
specifications = [
    ("asymmetric_augmentation_rows", asymmetric, -sp.S.One),
    ("direct_sum_attached_quotient", coupled, m + 4 - 2 * d),
    ("distinct_target_tower", orthogonal, m + 4 - 2 * d),
    ("distinct_target_full_domain", full_domain, m + 4 - 2 * d),
    ("direct_sum_with_T_z_adjoined", adjoined, 4 * d - s - 4),
]
for label, symbolic, determinant in specifications:
    assert sp.simplify(symbolic.det() - determinant) == 0
    actual = symbolic.subs(values)
    assert all(entry >= 0 for entry in actual)
    assert actual.rank() == actual.rows
    cases.append({
        "construction": label,
        "objects": ["P0_R", "P1_R", "P2_R", "Z_path", "E"]
                   + (["T_z"] if actual.rows == 6 else []),
        "Hom_matrix": [[int(entry) for entry in line] for line in actual.tolist()],
        "symbolic_Schur_matrix": [[str(entry) for entry in line]
                                   for line in schur(symbolic).tolist()],
        "determinant_formula": str(determinant),
        "dimension_formula": str(sp.expand(sum(symbolic))),
        "rank": actual.rank(),
        "determinant": int(actual.det()),
        "algebra_dimension": int(sum(actual)),
    })
assert [case["determinant"] for case in cases] == [-1, -1, -1, -1, 1273103]
output = {
    "date": "2026-10-25",
    "agent": "/root",
    "field": "Q",
    "scope": "Exact scalar assembly for five specified constructions and their symbolic Hom-matrix formulas. No parameter enumeration, module computation, or finite-global-dimension certificate.",
    "python_version": platform.python_version(),
    "sympy_version": sp.__version__,
    "coefficient_dimension": values[d],
    "augmentation_projective_dimension": values[s],
    "coupling_multiplicity": values[m],
    "cases": cases,
}
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps([{key: case[key] for key in
                  ("construction", "rank", "determinant", "algebra_dimension")}
                 for case in cases]))
