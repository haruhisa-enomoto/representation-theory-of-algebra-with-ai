"""Exact scalar matrices for the nonsplit evaluation constructions.

All modules, map counts, and basicness are symbolic constructing inputs.
No algebra/module operations or finite-global-dimension computation is done.
"""

import json
import platform
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/cartan-determinant-counterexample/2026-10-25-nonsplit-evaluation-cartan.json"
d, s, m = sp.symbols("d s m", integer=True)
old = sp.Matrix([[d + 1, d, d - 1],
                 [d + 2, d + 1, d],
                 [d + 4, d + 3, d + 1]])
soc = (m + 1) * d + s - m + 1
column = sp.Matrix([(m + 1) * d - m + s,
                    (m + 1) * d + s + 2,
                    (m + 1) * d + s + 7])
row = sp.Matrix([[4 * d + 1, 4 * d + 1, 4 * d]]) + m * sp.Matrix([[d + 3, d + 2, d]])
end_e = (m + 4) * soc + 3 * m + 2
identity = old.row_join(sp.Matrix([0, 1, 1])).row_join(column).row_join(sp.Matrix([0, 0, 1]))
identity = identity.col_join(sp.Matrix([[1, 1, 1, 1, m + 1, 0]]))
identity = identity.col_join(row.row_join(sp.Matrix([[m + 4, end_e, m + 4]])))
identity = identity.col_join(sp.Matrix([[d, d, d, 1, soc, 1]]))


def schur(matrix):
    return (matrix[3:, 3:] - matrix[3:, :3] * old.inv()
            * matrix[:3, 3:]).applyfunc(sp.simplify)


assert old.det() == -1
assert schur(identity) == sp.Matrix([
    [0, -1, 0],
    [m + 5 - 4 * d, -4 * d - 4 * m + 4 * s + 3, 3],
    [1 - d, s - m + 1 - d, 1],
])
assert sp.factor(identity.det()) == d - m - 2

# The earlier retained-S2 matrix, used only for the actual one-column
# transformation proved for the two-projective nonsplit target.
base_column = old * sp.Matrix([2, 0, m + 5]) - sp.Matrix([s, s, s + 3])
base_row = (sp.Matrix([[1, 0, 2]]) * old
            + sp.Matrix([[2 * d, 2 * d, 2 * d - 1]])
            + m * sp.Matrix([[d + 3, d + 2, d]]))
base_end = (m * m + 12 * m + 35) * d + 5 * m + 13 - (m + 5) * s
base = old.row_join(sp.Matrix([0, 1, 1])).row_join(base_column).row_join(sp.Matrix([0, 0, 1]))
base = base.col_join(sp.Matrix([[1, 1, 1, 1, m + 8, 0]]))
base = base.col_join(base_row.row_join(sp.Matrix([[m + 4, base_end, m + 4]])))
base = base.col_join(sp.Matrix([[d, d, d, 1, (m + 7) * d - s - 1, 1]]))
projective_extension = base.copy()
projective_extension[:, 4] = base[:, 4] + base[:, 2]
assert sp.factor(projective_extension.det()) == m + 3 - d

# General two-quotient formula; eta and the incoming S2 defect cancel.
a, b, c, eta, v = sp.symbols("a b c eta v")
generic = sp.Matrix([[0, a, 0], [b, eta, c], [1 - d, v, 1]])
assert sp.expand(-generic.det() - a * (b + (d - 1) * c)) == 0

cases = []
for label, symbolic, multiplicity, determinant, homological_status in [
    ("opposite_corner_pushout_identity_domain", identity, 318350,
     d - m - 2, "infinite global dimension by the separate unaudited A-kernel extension proof"),
    ("two_projective_nonsplit_target", projective_extension, 318347,
     m + 3 - d, "infinite global dimension by separate unaudited agent proof"),
]:
    values = {d: 318351, s: 297, m: multiplicity}
    actual = symbolic.subs(values)
    assert all(entry >= 0 for entry in actual)
    assert actual.rank() == 6
    assert actual.det() == -1
    cases.append({
        "construction": label,
        "objects": ["P0", "P1", "P2", "Z", "E", "S2"],
        "parameters": {str(key): value for key, value in values.items()},
        "Hom_matrix": [[int(entry) for entry in line] for line in actual.tolist()],
        "symbolic_Hom_matrix": [[str(entry) for entry in line] for line in symbolic.tolist()],
        "symbolic_Schur_matrix": [[str(entry) for entry in line]
                                   for line in schur(symbolic).tolist()],
        "determinant_formula": str(determinant),
        "dimension_formula": str(sp.expand(sum(symbolic))),
        "rank": actual.rank(),
        "determinant": int(actual.det()),
        "algebra_dimension": int(sum(actual)),
        "homological_status_external_to_computation": homological_status,
    })

output = {
    "date": "2026-10-25",
    "agent": "/root",
    "field": "Q",
    "module_side": "right",
    "matrix_convention": "source-row Hom matrix; determinant equals basic Cartan determinant",
    "scope": "Two specified scalar Hom matrices and their symbolic Schur identities. No module computation, parameter search, or finite-global-dimension certificate.",
    "python_version": platform.python_version(),
    "sympy_version": sp.__version__,
    "general_identity": "-det([[0,a,0],[b,eta,c],[1-d,v,1]]) = a*(b+(d-1)*c)",
    "cases": cases,
}
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps([{key: case[key] for key in
                  ("construction", "rank", "determinant", "algebra_dimension")}
                 for case in cases]))
