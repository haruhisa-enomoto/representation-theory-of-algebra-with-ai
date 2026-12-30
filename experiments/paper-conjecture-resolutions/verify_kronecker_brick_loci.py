"""Check the three explicit brick families at n=1,2,3 using QPA.

This checks the brick-locus construction over Q, not the large generic
counterexample or its enumerative count. Matrices in the proof act on columns;
they are transposed at the boundary to QPA's right row-action modules.
"""

from __future__ import annotations

import argparse
from importlib.metadata import version
import json
from pathlib import Path
import platform

import qpa


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    algebra = qpa.PathAlgebra(
        qpa.Field.rational(),
        qpa.Quiver(["1", "2"], [("1", "2", name) for name in "abc"]),
    )
    checks = []
    for n in (1, 2, 3):
        identity = [[int(i == j) for j in range(n)] for i in range(n)]
        diagonal = [[(i + 1) * int(i == j) for j in range(n)] for i in range(n)]
        ones = [[1] * n for _ in range(n)]
        zero = [[0] * n for _ in range(n)]

        def blocks(rows):
            return [sum((block[i] for block in row), [])
                    for row in rows for i in range(n)]

        families = [
            ("submodule", [n, n], [identity, diagonal, ones]),
            ("quotient", [2 * n, n], [
                blocks([[identity, zero]]), blocks([[zero, identity]]),
                blocks([[diagonal, ones]]),
            ]),
            ("ambient", [3 * n, 2 * n], [
                blocks([[identity, zero, zero], [zero, identity, zero]]),
                blocks([[zero, identity, zero], [zero, zero, identity]]),
                blocks([[diagonal, ones, zero], [zero, identity, zero]]),
            ]),
        ]
        for family, dimension_vector, matrices in families:
            module = algebra.module_from_integer_matrices(
                dimension_vector,
                [(name, [list(row) for row in zip(*matrix)])
                 for name, matrix in zip("abc", matrices)],
            )
            end_dimension = algebra.hom(module, module).dimension
            assert end_dimension == 1, (family, n, end_dimension)
            checks.append({"family": family, "n": n,
                           "dimension_vector": dimension_vector,
                           "endomorphism_dimension": end_dimension})
    output = {
        "engine": "QPA Rust Python binding", "version": version("qpa-rust"),
        "python_version": platform.python_version(), "field": "Q",
        "module_side": "right, row action; proof matrices transposed",
        "presentation": "Path algebra of three arrows 1 -> 2, no relations",
        "scope": "Nine explicit bricks, three families at n=1,2,3",
        "checks": checks,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
