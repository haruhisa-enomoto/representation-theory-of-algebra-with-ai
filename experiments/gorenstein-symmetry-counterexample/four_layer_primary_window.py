"""Compute the cohomology between the outer layers of the primary dg window."""

from collections import Counter
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import platform

import qpa
import sympy as sp


def next_layer(label):
    return label[:-1] + str(int(label[-1]) + 1)


source = Path("data/auslander-reiten-counterexample/six-vertex-odd-cycle-windows.json")
spec = json.loads(source.read_text())["charts"]["full"]
vertices = [f"{label}{level}" for level in range(4) for label in ("P", "B")]
arrows = list(map(tuple, spec["arrows"]))
third_interval = [
    tuple(next_layer(value) for value in arrow)
    for arrow in arrows
    if arrow[0].endswith("1")
]
field = qpa.Field.rational()
paths = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows + third_interval))
relations = []
for equation in spec["relations"]:
    for level in (0, 1):
        relation = paths.zero()
        for coefficient, word in equation:
            first, second = map(next_layer, word) if level else word
            monomial = paths.generator(first) * paths.generator(second)
            relation += monomial.scale_left(field.element(coefficient))
        relations.append(relation)
quotient = paths.quotient(relations)
counts = Counter(
    (str(vector.leading_monomial.source), str(vector.leading_monomial.target))
    for vector in quotient.canonical_basis()
)
# Rows are targets, columns are sources. The degree-zero free letters and
# degree-minus-one relation cells exclude powers of the commuting layer link.
old_arrows = sp.Matrix([[4, 10], [7, 12]])
cells = sp.Matrix([[4, 10], [7, 11]])
degree_zero = sum((old_arrows**i for i in range(4)), sp.zeros(2))
degree_minus_one = cells + old_arrows * cells + cells * old_arrows
h_zero = sp.Matrix([[counts[(s + "0", t + "3")] for s in "PB"] for t in "PB"])
h_minus_one = h_zero - degree_zero + degree_minus_one


def entries(matrix):
    return [[int(value) for value in row] for row in matrix.tolist()]


result = {
    "field": "Q",
    "backend": "qpa-rust",
    "backend_version": version("qpa-rust"),
    "python": platform.python_version(),
    "sympy": sp.__version__,
    "input": str(source),
    "input_sha256": sha256(source.read_bytes()).hexdigest(),
    "levels": 4,
    "labels_at_each_level": ["P", "B"],
    "rows": "targets",
    "ordinary_quotient_dimension": int(quotient.dimension()),
    "free_letter_counts": entries(old_arrows),
    "relation_cell_counts": entries(cells),
    "outer_layer_degree_zero": entries(degree_zero),
    "outer_layer_degree_minus_one": entries(degree_minus_one),
    "outer_layer_h_zero": entries(h_zero),
    "outer_layer_h_minus_one": entries(h_minus_one),
}
output = Path("data/gorenstein-symmetry-counterexample/four_layer_primary_window.json")
output.write_text(json.dumps(result, indent=2) + "\n")
print(output, result["ordinary_quotient_dimension"], result["outer_layer_h_minus_one"])
