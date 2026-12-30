"""Check three symbolically constructed Cartan matrices over the rationals.

Run from the repository root with uv run python <this file>.
This is exact scalar arithmetic, not an algebra/module computation or search.
The accompanying result record supplies the symbolic Hom-space proofs.
"""

import json
import platform
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/cartan-determinant-counterexample/2026-10-24-triangular-coefficient-cartan-arithmetic.json"

# Source-row Hom convention, with the same source/target object ordering.
H5 = sp.Matrix([
    [4, 3, 2, 2, 0],
    [5, 4, 3, 2, 1],
    [7, 6, 4, 2, 1],
    [1, 1, 1, 1, 0],
    [2, 2, 2, 1, 1],
])
H4 = H5[:4, :4]
inflated_to_evaluation = sp.Matrix([
    [14, 6, 8], [18, 7, 11], [26, 11, 15], [4, 2, 2], [8, 4, 6]
])
evaluation_to_inflated = sp.Matrix([
    [9, 7, 5, 5, 0], [7, 6, 5, 3, 2], [4, 3, 2, 2, 0]
])
UU = sp.Matrix([[16, 6, 10], [10, 4, 6], [8, 3, 6]])
UK = sp.Matrix([[12, 6, 6], [8, 3, 5], [6, 3, 3]])
XU = sp.Matrix([[2, 1, 1], [4, 2, 3], [0, 0, 0]])
operators = sp.Matrix([[1, 0, 1], [1, 1, 0], [0, 0, 1]])
evaluation_block = 2 * XU + UU + UK + operators
assert evaluation_block == sp.Matrix([[33, 14, 19], [27, 12, 17], [14, 6, 10]])
raw = H5.row_join(inflated_to_evaluation).col_join(
    evaluation_to_inflated.row_join(evaluation_block)
)
order = [0, 1, 2, 5, 6, 7, 3, 4]
H8 = raw.extract(order, order)
right_kernel = sp.Matrix([-1, 2, -2, 0, 0, 0, 1, 1])
left_kernel = sp.Matrix([[0, 0, 0, 1, -1, -1, -2, 2]])
assert H8 * right_kernel == sp.zeros(8, 1)
assert left_kernel * H8 == sp.zeros(1, 8)


def integer_rows(matrix):
    return [[int(x) for x in row] for row in matrix.tolist()]


def record(label, matrix, objects, dimension, rank, determinant):
    actual = (int(sum(matrix)), matrix.rank(), int(matrix.det()))
    assert actual == (dimension, rank, determinant), (label, actual)
    return {
        "label": label,
        "objects": objects,
        "Hom_matrix": integer_rows(matrix),
        "algebra_dimension": dimension,
        "rank": rank,
        "determinant": determinant,
    }


records = [
    record("direct_row_adjunction", H4, ["P0", "P1", "P2", "J_e"], 48, 4, -1),
    record("additional_Z", H5, ["P0", "P1", "P2", "J_e", "Z"], 58, 4, 0),
    record("balanced_image_completion", H8,
           ["P0", "P1", "P2", "E_e", "E_f", "E_s", "J_e", "Z"], 412, 7, 0),
]
records[-1].update({
    "operator_dimensions": integer_rows(operators),
    "primitive_right_kernel": [int(x) for x in right_kernel],
    "primitive_left_kernel": [int(x) for x in left_kernel],
})
output = {
    "date": "2026-10-24",
    "agent": "/root",
    "constructing_agents": ["/root/geometric_orientation", "/root/field_reductions"],
    "scope": "Exact scalar checks of three symbolically constructed Hom matrices; no module oracle, resolution computation, or source search.",
    "field": "Q",
    "convention": "source-row Hom matrices",
    "python_version": platform.python_version(),
    "sympy_version": sp.__version__,
    "records": records,
    "checked": ["all_matrix_determinants_ranks_and_dimensions", "evaluation_block_assembly", "both_H8_nullvectors"],
}
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps([{key: row[key] for key in ("label", "algebra_dimension", "rank", "determinant")} for row in records]))
