"""Exact corner Hom tables and positive forms for the two 13-dimensional models.

Run from the repository root with uv run python. QPA computes all module Hom
spaces over QQ. Partial-permutation action matrices make their intertwining
ranks characteristic-independent, by the symbolic argument in the linked note.
This is not an enumeration of all modules or a proof of the restriction lists.
"""
from __future__ import annotations

import importlib.metadata
import json
import platform
from datetime import datetime
from fractions import Fraction as F
from pathlib import Path

import qpa


OUTPUT = Path("data/brick-semibrick-bicompact/square-zero-old13-restrictions.json")


def chain_matrix(lengths: list[int]) -> list[list[int]]:
    n = sum(lengths)
    matrix = [[0] * n for _ in range(n)]
    offset = 0
    for length in lengths:
        for i in range(length - 1):
            matrix[offset + i][offset + i + 1] = 1
        offset += length
    return matrix


def partial_permutation(matrix: list[list[int]]) -> bool:
    return (
        all(value in (0, 1) for row in matrix for value in row)
        and all(sum(row) <= 1 for row in matrix)
        and all(sum(column) <= 1 for column in zip(*matrix))
    )


def module(algebra, lengths, extra=None):
    y = chain_matrix(lengths)
    actions = [("y", y)]
    if extra is not None:
        z = [[0] * len(y) for _ in y]
        if extra:
            z[extra[0]][extra[1]] = 1
        actions.append(("z", z))
    assert all(partial_permutation(matrix) for _, matrix in actions)
    return algebra.module_from_integer_matrices([len(y)], actions)


def table(modules):
    result = [[source.hom_dimension_to(target) for target in modules] for source in modules]
    assert all(isinstance(entry, int) for row in result for entry in row)
    return result


def positive_form(h, old_h, framing):
    n = len(h)
    matrix = [[F(0) for _ in range(n + 2)] for _ in range(n + 2)]
    for i in range(n):
        for j in range(n):
            matrix[i][j] = F(h[i][j] + h[j][i], 2)
        for j in range(2):
            matrix[i][n+j] = matrix[n+j][i] = -F(framing[i][j], 2)
    for i in range(2):
        for j in range(2):
            matrix[n+i][n+j] = F(old_h[i][j] + old_h[j][i], 2)
    # Exact symmetric elimination of a real quadratic form, not a module operation.
    reduced = [row[:] for row in matrix]
    pivots = []
    for k in range(n + 2):
        pivot = reduced[k][k]
        assert pivot > 0, (k, pivot)
        pivots.append(pivot)
        for i in range(k + 1, n + 2):
            for j in range(k + 1, n + 2):
                reduced[i][j] -= reduced[i][k] * reduced[k][j] / pivot
    return {
        "symmetric_matrix": [[str(entry) for entry in row] for row in matrix],
        "ldl_pivots": [str(entry) for entry in pivots],
        "positive_definite": True,
    }


def main():
    field = qpa.Field.rational()
    path = qpa.PathAlgebra(field, qpa.Quiver(["v"], [("v", "v", "y"), ("v", "v", "z")]))
    y, z = path.generator("y"), path.generator("z")
    b = path.quotient([y*y*y, y*z, z*y, z*z])
    r = path.quotient([y*y, y*z, z*y, z*z])
    assert int(b.dimension()) == 4 and int(r.dimension()) == 3
    source = [module(b, lengths, edge) for lengths, edge in
              [([1], ()), ([2], ()), ([3], ()), ([3, 1], (0, 3)),
               ([3, 2], (0, 4)), ([3, 3], (0, 5))]]
    h = table(source)
    assert h == [[1,1,1,2,2,2], [1,2,2,3,4,4], [1,2,3,3,4,5],
                 [1,2,3,4,5,6], [2,3,4,5,7,8], [2,4,5,6,8,10]]
    injective_actions = [("y", [[0,0,1],[0,0,0],[0,0,0]]),
                         ("z", [[0,0,0],[0,0,1],[0,0,0]])]
    assert all(partial_permutation(matrix) for _, matrix in injective_actions)
    injective = r.module_from_integer_matrices([3], injective_actions)
    simple = r.module_from_integer_matrices([1], [])
    old_h = table([injective, simple])
    assert old_h == [[3, 2], [1, 1]]
    framing = [[h[i][5], h[i][2]] for i in range(6)]
    nonmonogenic = {"names": ["S", "C2", "C3", "D4", "D5", "C6"],
                   "hom_table": h, "framing_dimensions": framing,
                   **positive_form(h, old_h, framing)}
    assert nonmonogenic["ldl_pivots"] == ["1", "1", "1", "1/2", "3/8", "1/3", "1/2", "1/8"]

    p = qpa.PathAlgebra(field, qpa.Quiver(["v"], [("v", "v", "y")]))
    y = p.generator("y")
    b4 = p.quotient([y*y*y*y])
    chains = [module(b4, [i]) for i in range(1, 5)]
    dual_input = qpa.MatrixModule.direct_sum([chains[3], chains[1]])
    h4 = table(chains)
    assert h4 == [[min(i, j) for j in range(1, 5)] for i in range(1, 5)]
    f4 = [[v.hom_dimension_to(dual_input), v.hom_dimension_to(chains[2])] for v in chains]
    assert f4 == [[2,1], [4,2], [5,3], [6,3]]
    monogenic = {"names": ["C1", "C2", "C3", "C4"], "hom_table": h4,
                 "framing_dimensions": f4, **positive_form(h4, old_h, f4)}
    assert monogenic["ldl_pivots"] == ["1", "1", "1", "1", "1/2", "1/8"]
    result = {
        "date": datetime.now().astimezone().isoformat(),
        "engine": "qpa-rust", "version": importlib.metadata.version("qpa-rust"),
        "python": platform.python_version(), "field": "QQ",
        "conventions": "right row-action modules over commutative corner algebras",
        "scope": "corner Hom tables and positive-definite lower-branch multiplicity forms",
        "old_names": ["DR", "S"], "old_hom_table": old_h,
        "nonmonogenic": nonmonogenic, "monogenic": monogenic,
        "all_checks_passed": True,
        "characteristic_independence": "proved symbolically from partial-permutation intertwiner equations; not inferred from field samples",
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"output": str(OUTPUT), "all_checks_passed": True,
                      "ldl_pivots": [nonmonogenic["ldl_pivots"], monogenic["ldl_pivots"]]}, indent=2))


if __name__ == "__main__":
    main()
