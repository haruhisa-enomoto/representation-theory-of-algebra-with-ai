"""Exact Cartan arithmetic for two specified terminal-action choices.

The algebra/module and Hom-block constructions are symbolic inputs.
This program checks their scalar assembly, not finite global dimension.
Run from the repository root with uv run python <this file>.
"""

import json
import platform
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/cartan-determinant-counterexample/2026-10-25-encoded-regular-tor-carrier-cartan.json"

# The completed ordinary algebra Gamma, then its specified one-point extension.
H6 = sp.Matrix([
    [4, 3, 2, 2, 0, 1],
    [5, 4, 3, 2, 1, 1],
    [7, 6, 4, 2, 1, 1],
    [1, 1, 1, 1, 0, 0],
    [2, 2, 2, 1, 1, 1],
    [2, 2, 1, 1, 0, 1],
])
f = 5
augmentation6 = sp.eye(6)[:, f]
H = H6.row_join(augmentation6).col_join(sp.zeros(1, 6).row_join(sp.ones(1, 1)))
assert sum(H6) == 69 and H6.det() == 1
assert sum(H) == 71 and H.det() == 1
assert H.inv()[f, f] == 0

amplification = 74
m = sp.Matrix([amplification] * 5 + [1, 1])
d = int((m.T * H * m)[0])
assert d == 58 * amplification**2 + 10 * amplification + 3 == 318351
n = H.T * m  # Dimensions of the seven coefficient projectives after Morita encoding.
t = H * m   # Dimensions of Hom_T(C_i,T).
c = sp.eye(7)[:, f]
r = n - c
assert (c.T * m)[0] == 1
assert all(x >= 0 for x in r)

# Source-row Hom convention throughout. The old source R has three simples.
A = sp.Matrix([[d + 1, d, d - 1],
               [d + 2, d + 1, d],
               [d + 4, d + 3, d + 1]])
assert A.det() == -1
assert sum(A) == 9 * d + 11 == 2865170
p = [sp.Matrix([r[i], c[i], 0]) for i in range(7)]
x_columns = [sp.Matrix([r[i], n[i], n[i]]) for i in range(7)]
P_to_E = sp.Matrix.hstack(*(2 * A * p[i] - x_columns[i] for i in range(7)))
E_to_P = sp.Matrix.vstack(*(t[i] * sp.ones(1, 3) + p[i].T * A for i in range(7)))
E_to_E = sp.Matrix(7, 7, lambda i, j:
    H[i, j] + 2 * t[i] * n[j]
    + 2 * (p[i].T * A * p[j])[0] - (p[i].T * x_columns[j])[0])
P_to_Z = sp.Matrix([0, 1, 1])
Z_to_P = sp.ones(1, 3)  # a=dim Hom_T(k_aug,T)=1, supplied by the module proof.
E_to_Z = 2 * c
Z_to_E = 2 * n.T
matrix = A.row_join(P_to_E).row_join(P_to_Z).col_join(
    E_to_P.row_join(E_to_E).row_join(E_to_Z)
).col_join(Z_to_P.row_join(Z_to_E).row_join(sp.ones(1, 1)))
assert matrix.shape == (11, 11)
assert all(entry >= 0 for entry in matrix)

S = H + t * c.T
expected_schur = S.row_join(c - t).col_join(c.T.row_join(sp.zeros(1, 1)))
actual_schur = matrix[3:, 3:] - matrix[3:, :3] * A.inv() * matrix[:3, 3:]
assert actual_schur == expected_schur
assert expected_schur.det() == 1
assert matrix.det() == -1
assert matrix.rank() == 11


def integer_rows(value):
    return [[int(entry) for entry in row] for row in value.tolist()]


output = {
    "date": "2026-10-25",
    "agent": "/root",
    "field": "Q",
    "scope": "Exact scalar assembly of the complete basic eleven-object Hom matrix shared by the specified nilpotent-action source and its idempotent-action repair. Checks Schur complement and dimensions, not projective resolutions or CDC counterexample certification.",
    "python_version": platform.python_version(),
    "sympy_version": sp.__version__,
    "ordinary_completion_Hom_matrix": integer_rows(H6),
    "one_point_Hom_matrix": integer_rows(H),
    "coefficient_projective_multiplicities": [int(v) for v in m],
    "coefficient_projective_dimensions": [int(v) for v in n],
    "coefficient_Hom_into_regular": [int(v) for v in t],
    "coefficient_dimension": d,
    "ordinary_source_dimension": int(sum(A)),
    "objects": ["P0_R", "P1_R", "P2_R"]
        + [f"E_C{i}" for i in range(7)] + ["Z_path"],
    "Hom_matrix": integer_rows(matrix),
    "Schur_matrix": integer_rows(expected_schur),
    "algebra_dimension": int(sum(matrix)),
    "rank": 11,
    "determinant": -1,
    "global_dimension_status": {
        "nilpotent_left_actions": "infinite by the separate symbolic E_f-loop proof",
        "idempotent_left_action_repair": "infinite by the separate symbolic attached-row return proof",
    },
}
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps({key: output[key] for key in
                  ("coefficient_dimension", "ordinary_source_dimension", "algebra_dimension", "rank", "determinant", "global_dimension_status")}))
