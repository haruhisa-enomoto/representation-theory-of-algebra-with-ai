"""QPA checks for the local Nakayama one-point-extension classification.

The accompanying proof handles every n and extension module. These checks
cover the displayed finite brick lists and family parameters over GF(2),GF(3).
"""

from __future__ import annotations

import importlib.metadata
import json
from datetime import datetime
from pathlib import Path

import qpa


def jordan(size):
    return [[int(j == i + 1) for j in range(size)] for i in range(size)]


def make_algebra(field, n, r):
    path = qpa.PathAlgebra(field, qpa.Quiver(["0", "1"], [("0", "1", "a"), ("1", "1", "t")]))
    a, t = path.generator("a"), path.generator("t")
    power = t
    powers = {1: t}
    for exponent in range(2, n + 1):
        power = power * t
        powers[exponent] = power
    relations = [powers[n]]
    if r < n:
        relations.append(a * powers[r])
    algebra = path.quotient(relations)
    assert int(algebra.dimension()) == n + r + 1
    return algebra


def mixed(algebra, length, rows):
    return algebra.module_from_integer_matrices([len(rows), length], [("a", rows), ("t", jordan(length))])


def check_field(p):
    field = qpa.Field.prime(p)
    finite_cases = []
    # n=r and n=5 check the brick-preserving reduction when E is shorter than B.
    for r in (1, 2, 3):
        for n in sorted({r, 5}):
            algebra = make_algebra(field, n, r)
            modules = [algebra.module_from_integer_matrices([1, 0], []),
                       algebra.module_from_integer_matrices([0, 1], [("t", [[0]])])]
            modules.extend(mixed(algebra, j, [[1] + [0] * (j - 1)]) for j in range(1, r + 1))
            if r == 3:
                modules.append(mixed(algebra, 3, [[1, 0, 0], [0, 1, 0]]))
            assert len(modules) == {1: 3, 2: 4, 3: 6}[r]
            assert all(len(m.hom_basis_to(m)) == 1 for m in modules)
            assert all(not m.isomorphic_to(other) for i, m in enumerate(modules) for other in modules[i + 1:])
            finite_cases.append({"n": n, "r": r, "brick_dimension_vectors": [m.dimension_vector for m in modules],
                                 "end_dimensions": [len(m.hom_basis_to(m)) for m in modules]})
    families = []
    for n, r in ((4, 4), (5, 4), (5, 5)):
        algebra = make_algebra(field, n, r)
        modules = [mixed(algebra, 4, [[1, 0, 0, 0], [0, 1, 0, lam]]) for lam in range(p)]
        hom = [[len(m.hom_basis_to(other)) for other in modules] for m in modules]
        assert hom == [[int(i == j) for j in range(p)] for i in range(p)]
        families.append({"n": n, "r": r, "parameters": list(range(p)), "dimension_vector": [2, 4],
                         "hom_dimensions": hom})
    return {"field": f"GF({p})", "finite_cases": finite_cases, "families": families}


def main():
    result = {"date": datetime.now().astimezone().isoformat(timespec="seconds"),
              "engine": "qpa Python bindings to Rust QPA", "version": importlib.metadata.version("qpa-rust"),
              "module_side": "right", "path_convention": "traversal order; row-action matrices",
              "scope": "Displayed lists and family Hom matrices only, GF(2) and GF(3). Uniform completeness and infinitude are proved symbolically in the note.",
              "checks": [check_field(p) for p in (2, 3)]}
    output = Path("data/brick-conjectures/local-nakayama-extensions.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"Passed six finite-list and three family checks per field over GF(2), GF(3); wrote {output}")


if __name__ == "__main__":
    main()
