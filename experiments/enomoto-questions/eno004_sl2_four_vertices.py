"""Exact QPA check of the first three modules in the four-vertex sl2 family.

QPA uses right modules, row matrices and traversal-order path products.
This is the opposite of the note's column-action algebra convention.
"""

import argparse
import importlib.metadata
import json
from pathlib import Path

import qpa


def check():
    field = qpa.Field.rational()
    letters = ("t", "e", "f", "h")
    quiver = qpa.Quiver(
        [str(i) for i in range(4)],
        [(str(i), str(i + 1), f"{x}{i}") for i in range(3) for x in letters],
    )
    path = qpa.PathAlgebra(field, quiver)
    g = {(x, i): path.generator(f"{x}{i}") for i in range(3) for x in letters}
    relations = []
    for i in range(2):
        for x in ("e", "f", "h"):
            relations.append(g["t", i] * g[x, i + 1] - g[x, i] * g["t", i + 1])
        relations.extend([
            g["e", i] * g["f", i + 1] - g["f", i] * g["e", i + 1]
            + g["h", i] * g["t", i + 1],
            g["h", i] * g["e", i + 1] - g["e", i] * g["h", i + 1]
            + (g["e", i] + g["e", i]) * g["t", i + 1],
            g["h", i] * g["f", i + 1] - g["f", i] * g["h", i + 1]
            - (g["f", i] + g["f", i]) * g["t", i + 1],
        ])
    algebra = path.quotient(relations)
    assert algebra.dimension() == "56", "Unexpected algebra dimension"

    def module(n):
        size = n + 1
        matrices = {x: [[0] * size for _ in range(size)] for x in letters}
        for j in range(size):
            matrices["t"][j][j] = 1
            matrices["h"][j][j] = n - 2 * j
            if j:
                matrices["e"][j][j - 1] = j
            if j < n:
                matrices["f"][j][j + 1] = n - j
        return algebra.module_from_integer_matrices(
            [size] * 4,
            [(f"{x}{i}", matrices[x]) for i in range(3) for x in letters],
        )

    modules = [module(n) for n in range(3)]
    syzygies = []
    module_rows = []
    for n, obj in enumerate(modules):
        row = [obj]
        for _ in range(3):
            row.append(row[-1].first_syzygy())
        syzygies.append(row)
        expected = [[n + 1] * 4,
                    [0, 3 * (n + 1), 9 * (n + 1), 19 * (n + 1)],
                    [0, 0, 3 * (n + 1), 11 * (n + 1)],
                    [0, 0, 0, n + 1]]
        actual = [x.dimension_vector for x in row]
        assert actual == expected, (n, actual)
        pd = obj.projective_dimension(4)
        assert pd == 3, (n, pd)
        module_rows.append({"highest_weight": n, "syzygy_dimensions": actual, "pd": pd})

    pairs = []
    for m, source in enumerate(modules):
        for n, target in enumerate(modules):
            dims = [len(source.hom_basis_to(target) or [])]
            dims.extend(syzygies[m][d - 1].ext1(target).dimension for d in range(1, 4))
            expected = [1, 0, 0, 1] if m == n else [0, 0, 0, 0]
            assert dims == expected, (m, n, dims)
            pairs.append({"source": m, "target": n, "ext_degrees_0_to_3": dims})
    return {
        "backend": "qpa-rust", "version": importlib.metadata.version("qpa-rust"),
        "field": "Q", "algebra_dimension": 56, "vertices": 4,
        "convention": "right modules; row matrices; traversal-order paths; opposite of note",
        "modules": module_rows, "ordered_pairs": pairs, "status": "PASS",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = check()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"PASS: dimension 56; three modules; nine ordered Ext profiles; {args.output}")
