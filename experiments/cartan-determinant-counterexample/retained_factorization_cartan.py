"""Exact scalar Cartan borders for three specified retained objects.

The symbolic Hom formulas and basicness come from constructing proofs.
This checks scalar matrices, not modules or finite global dimension.
The unknown X_f-to-T_w Hom dimension remains a symbolic variable.
"""

import json
import platform
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/cartan-determinant-counterexample/2026-10-25-retained-factorization-cartan.json"
d, s, t, m, a_w = sp.symbols("d s t m a_w", integer=True)
old = sp.Matrix([[d + 1, d, d - 1],
                 [d + 2, d + 1, d],
                 [d + 4, d + 3, d + 1]])
column = old * sp.Matrix([2, 0, m + 5]) - sp.Matrix([s, s, s + 3])
row = (sp.Matrix([[1, 0, 2]]) * old
       + sp.Matrix([[2 * d, 2 * d, 2 * d - 1]])
       + m * sp.Matrix([[d + 3, d + 2, d]]))
end_e = (m * m + 12 * m + 35) * d + 5 * m + 13 - (m + 5) * s
base = old.row_join(sp.Matrix([0, 1, 1])).row_join(column).col_join(
    sp.ones(1, 3).row_join(sp.Matrix([[1, m + 8]]))
).col_join(row.row_join(sp.Matrix([[m + 4, end_e]])))
values = {d: 318351, s: 297, t: 446, m: 318347}


def adjoin(incoming, outgoing, end):
    return base.row_join(sp.Matrix(incoming)).col_join(
        sp.Matrix([outgoing + [end]]))


def schur(matrix):
    return (matrix[3:, 3:] - matrix[3:, :3] * old.inv()
            * matrix[:3, 3:]).applyfunc(sp.simplify)


terminal = adjoin([0, 0, 1, 0, m + 4],
                  [d, d, d, 1, (m + 7) * d - s - 1], 1)
attached = adjoin([s, s, s + 2, 0, (m + 5) * s + m + 4],
                  [2 * d + 1, 2 * d + 1, 2 * d, 2,
                   (2 * m + 14) * d - 2 * s], 2 * s + 1)
exchange = attached.extract([0, 1, 2, 4, 5], [0, 1, 2, 4, 5])
augmentation = adjoin([s - 1, s, s, 0, (m + 5) * s - 1],
                      [t, t, t, 1, (m + 6) * t - 1 + a_w], 1)

assert old.det() == -1
assert schur(terminal) == sp.Matrix([
    [0, 1, 0], [m + 4 - 2 * d, 2 * m - 2 * s + 4, 1],
    [1 - d, -s - 1, 1],
])
assert schur(attached) == sp.Matrix([
    [0, 1, 0], [m + 4 - 2 * d, 2 * m - 2 * s + 4, -m + 2 * s - 2],
    [3 - 2 * d, 1 - 2 * s, 2 * s - 1],
])
assert schur(augmentation) == sp.Matrix([
    [0, 1, -1], [m + 4 - 2 * d, 2 * m - 2 * s + 4, m + 2 * s + 2 - 2 * d],
    [1 - t, a_w - t - 1, 1 - t],
])

cases = []
for label, symbolic, objects, determinant in [
    ("retain_S2", terminal, ["P0", "P1", "P2", "Z", "E", "S2"], m + 3 - d),
    ("retain_A", attached, ["P0", "P1", "P2", "Z", "E", "A"],
     2 * (m + 1) * (s + 1 - d)),
    ("exchange_Z_for_A", exchange, ["P0", "P1", "P2", "E", "A"],
     -(2 * s - 1) * (m + 2)),
]:
    assert sp.simplify(symbolic.det() - determinant) == 0
    actual = symbolic.subs(values)
    assert all(entry >= 0 for entry in actual)
    assert actual.rank() == actual.rows
    cases.append({
        "construction": label,
        "objects": objects,
        "Hom_matrix": [[int(entry) for entry in line] for line in actual.tolist()],
        "symbolic_Schur_matrix": [[str(entry) for entry in line]
                                   for line in schur(symbolic).tolist()],
        "determinant_formula": str(determinant),
        "dimension_formula": str(sp.expand(sum(symbolic))),
        "rank": actual.rank(),
        "determinant": int(actual.det()),
        "algebra_dimension": int(sum(actual)),
    })
assert cases[0]["determinant"] == -1

x_det = (m + 4 - 2 * d) * a_w + 2 * d * t + 2 * d + m * t - 3 * m - 2 * t - 6
assert sp.simplify(augmentation.det() - x_det) == 0
original = sp.expand(x_det.subs(m, 2 * d - 5))
interval = [int(original.subs({a_w: s * d}).subs(values)),
            int(original.subs({a_w: t + 1}).subs(values))]
assert interval == [472111420, 566661220]
retuned = sp.expand(x_det.subs(m, d - 4))
assert sp.expand(retuned + d * a_w - (3 * d - 6) * t + d - 6) == 0
residue = int(retuned.subs({a_w: 0}).subs(values)) % values[d]
assert residue == values[d] - 2670
assert residue not in (1, values[d] - 1)

beta, gamma, eta = sp.symbols("beta gamma eta")
general = sp.Matrix([[0, 1, 0], [beta + 1, eta, gamma], [1 - d, -s - 1, 1]])
assert sp.expand(-general.det() - (beta + 1 + (d - 1) * gamma)) == 0
output = {
    "date": "2026-10-25",
    "agent": "/root",
    "field": "Q",
    "module_side": "right",
    "matrix_convention": "source-row Hom matrix; determinant equals basic Cartan determinant",
    "scope": "Exact scalar assembly for the S2 and A adjunctions and Z-to-A exchange, with symbolic X_f border and exact nonunit bounds. No module computation, parameter search, or finite-global-dimension certificate.",
    "python_version": platform.python_version(),
    "sympy_version": sp.__version__,
    "parameters": {str(key): value for key, value in values.items()},
    "cases": cases,
    "X_f_border": {
        "unknown": "a_w = dim Hom_R(X_f,T_w), not evaluated",
        "bounds": "t+1 <= a_w <= s*d",
        "symbolic_Hom_matrix": [[str(entry) for entry in line]
                                for line in augmentation.tolist()],
        "symbolic_Schur_matrix": [[str(entry) for entry in line]
                                   for line in schur(augmentation).tolist()],
        "determinant_formula": str(x_det),
        "interval_at_m_2d_minus_5": interval,
        "determinant_at_m_d_minus_4": str(retuned),
        "residue_mod_d_at_m_d_minus_4": residue,
    },
    "arbitrary_W_with_S2": {
        "scope": "N=T_w, D=A_C; W nonzero with no ordinary projective summand",
        "determinant": "beta(W)+1+(d-1)*gamma(W)",
    },
}
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps([{key: case[key] for key in
                  ("construction", "rank", "determinant", "algebra_dimension")}
                 for case in cases]))
