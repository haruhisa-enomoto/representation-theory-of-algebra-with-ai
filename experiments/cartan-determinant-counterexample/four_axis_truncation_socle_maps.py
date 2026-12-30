"""Verify the two integral maps through the old truncation Z/J²."""

import json
from pathlib import Path
import sys

from sympy import Matrix, zeros

root = next(path for path in Path(__file__).resolve().parents if (path / "lib/four_axis_integral_qpa.py").is_file())
sys.path.insert(0, str(root))
from lib.four_axis_integral_qpa import generator_models


def arrows(model):
    degrees, entries = model
    size = len(degrees)
    return [Matrix(size, size, lambda i, j: action.get((i, j), 0)) for action in entries]


def through_truncation(quotient, top_image, radical_vector, required_image):
    target = arrows(quotient)
    top = Matrix([top_image])
    quotient_map = Matrix.vstack(top, *(top * arrow for arrow in target))
    simple_map = Matrix([radical_vector])
    for left, right in zip(truncation, target):
        assert simple_map * left == zeros(1, 5)
        assert left * quotient_map == quotient_map * right
    assert simple_map * quotient_map == Matrix([required_image])
    return {"simple_to_T2": radical_vector, "T2_to_branch": [list(map(int, row)) for row in quotient_map.tolist()]}


if __name__ == "__main__":
    names, models = generator_models()
    truncation = arrows(models[names.index("T2")])
    k_degrees, k_arrows = models[names.index("K")]

    def branch(drop):
        basis = [i for i in range(9) if i != drop]
        return [k_degrees[i] for i in basis], [
            {(basis.index(i), basis.index(j)): a for (i, j), a in action.items() if i != drop and j != drop}
            for action in k_arrows
        ]

    y = through_truncation(branch(6), [-1, 0, 1, 0, 0, 0, 0, 0], [0, 1, -1, 0, 0], [0, 0, 0, 0, 0, 1, 0, 0])
    conjugate = through_truncation(branch(8), [-1, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 1, -1], [0, 0, 0, 0, 0, 0, 0, 1])
    print(json.dumps({"Y": y, "gY": conjugate}))
