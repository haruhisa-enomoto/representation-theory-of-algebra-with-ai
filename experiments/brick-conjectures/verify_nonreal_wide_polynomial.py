"""Generate or verify the eight-vertex D4--D5 real-rootedness counterexample.

Run from the repository root with PYTHONPATH=.; all module operations use QPA.
The verifier reconstructs the certificate modules, computes their Hom spaces,
and counts semibricks by ordered clique enumeration. Discovery used a different
clique-polynomial recursion and a zero-node polynomial identity.
"""

from __future__ import annotations

import argparse
import importlib.metadata
import json
from datetime import datetime
from pathlib import Path

import qpa
import sympy as sp

from lib.ar_knitting_qpa import knit_indecomposables
from lib.finite_cliques import graph_cliques


EDGES = [(0, 1), (0, 2), (0, 3), (4, 0), (4, 5), (4, 6), (7, 6)]
ARROWS = [(str(a), str(b), f"a{a}_{b}") for a, b in EDGES]
COEFFICIENTS = [1, 31, 231, 689, 980, 689, 231, 31, 1]
DEFAULT = Path("data/brick-conjectures/nonreal-wide-polynomial.json")


def algebra(field):
    return qpa.QuotientAlgebra.truncated(
        field, qpa.Quiver(list(map(str, range(8))), ARROWS), 2
    )


def hom_table(modules):
    return [[len(a.hom_basis_to(b)) for b in modules] for a in modules]


def counts(hom, indices=None):
    vertices = list(range(len(hom))) if indices is None else list(indices)
    edges = {
        (i, j)
        for i in vertices
        for j in vertices
        if i < j and not hom[i][j] and not hom[j][i]
    }
    out = [1] + [0] * 8
    for clique in graph_cliques(vertices, edges, 1, 8):
        out[len(clique)] += 1
    while not out[-1]:
        out.pop()
    return out


def generate(path):
    field = qpa.Field.rational()
    a = algebra(field)
    descriptions = [
        {"dimensions": m.dimension_vector, "actions": []}
        for m in a.simple_modules()
    ]
    root_counts = []
    for vertices, arrows, expected in [
        ([0, 1, 2, 3], ARROWS[:3], 12),
        ([0, 4, 5, 6, 7], ARROWS[3:], 20),
    ]:
        b = qpa.PathAlgebra(field, qpa.Quiver(list(map(str, vertices)), arrows))
        seen = set()
        for projective in b.indecomposable_projectives():
            m = projective
            while not m.is_zero:
                dimension = tuple(m.dimension_vector)
                assert dimension not in seen
                seen.add(dimension)
                if sum(dimension) > 1:
                    dims = [0] * 8
                    for v, dim in zip(vertices, dimension):
                        dims[v] = dim
                    actions = []
                    for (s, t, name), matrix in zip(arrows, m.arrow_matrices):
                        if dims[int(s)] and dims[int(t)]:
                            assert all(
                                int(z.denominator) == 1 for row in matrix for z in row
                            )
                            actions.append(
                                (name, [[int(z.numerator) for z in row] for row in matrix])
                            )
                    descriptions.append({"dimensions": dims, "actions": actions})
                m = m.tr_d()
        assert len(seen) == expected
        root_counts.append(len(seen))
    modules = [
        a.module_from_integer_matrices(d["dimensions"], d["actions"])
        for d in descriptions
    ]
    hom = hom_table(modules)
    assert len(modules) == 31
    assert all(hom[i][i] == 1 for i in range(31))
    assert counts(hom) == COEFFICIENTS
    result = {
        "date": datetime.now().astimezone().isoformat(),
        "agent": "/root",
        "engine": "qpa Python bindings (source-faithful Rust QPA port)",
        "qpa_version": importlib.metadata.version("qpa-rust"),
        "sympy_version": sp.__version__,
        "field": "Q",
        "module_side": "right, row-vector arrow actions",
        "vertices": list(range(8)),
        "arrows": ARROWS,
        "relations": "every path of length two is zero",
        "dimension": int(a.dimension()),
        "dynkin_root_counts": root_counts,
        "modules": descriptions,
        "hom": hom,
        "coefficients": COEFFICIENTS,
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(f"Generated {path}: 31 rational modules, dimension {a.dimension()}")


def verify(path):
    certificate = json.loads(path.read_text())
    assert certificate["vertices"] == list(range(8))
    assert certificate["arrows"] == [list(a) for a in ARROWS]
    assert certificate["relations"] == "every path of length two is zero"
    descriptions = certificate["modules"]
    assert len(descriptions) == 31
    assert len({tuple(d["dimensions"]) for d in descriptions}) == 31
    checks = []
    for name, field in [("Q", qpa.Field.rational()), ("F2", qpa.Field.prime(2)), ("F5", qpa.Field.prime(5))]:
        a = algebra(field)
        assert int(a.dimension()) == certificate["dimension"] == 15
        modules = [
            a.module_from_integer_matrices(
                d["dimensions"], [(s, matrix) for s, matrix in d["actions"]]
            )
            for d in descriptions
        ]
        hom = hom_table(modules)
        assert hom == certificate["hom"]
        assert all(hom[i][i] == 1 for i in range(31))
        assert counts(hom) == certificate["coefficients"] == COEFFICIENTS
        knitting = None
        if name != "Q":
            knit = knit_indecomposables(a, expected_count=31)
            assert knit.complete and knit.module_count == 31
            assert all(any(m.isomorphic_to(k) for k in knit.modules if m.dimension_vector == k.dimension_vector) for m in modules)
            knitting = {"complete": knit.complete, "indecomposables": knit.module_count}
        checks.append({"field": name, "bricks": 31, "hom_entries": 961, "knitting": knitting})
    hom = certificate["hom"]
    support_sets = [{0, 1, 2, 3}, {0, 4, 5, 6, 7}, {4, 5, 6, 7}]
    expected_parts = [[1, 12, 24, 12, 1], [1, 20, 70, 70, 20, 1], [1, 10, 20, 10, 1]]
    part_counts = []
    for support, expected in zip(support_sets, expected_parts):
        indices = [i for i, d in enumerate(descriptions) if all(not dim or v in support for v, dim in enumerate(d["dimensions"]))]
        actual = counts(hom, indices)
        assert actual == expected
        part_counts.append(actual)
    x, y = sp.symbols("x y")
    polynomial = sum(c * x**i for i, c in enumerate(COEFFICIENTS))
    d4, d5, a4 = [sum(c * x**i for i, c in enumerate(row)) for row in part_counts]
    assert sp.expand(d4 * a4 + (1 + x)**3 * d5 - (1 + x)**4 * a4) == polynomial
    quartic = y**4 + 31*y**3 + 227*y**2 + 596*y + 520
    assert sp.expand(x**4 * quartic.subs(y, x + 1/x)) == polynomial
    discriminant = sp.discriminant(quartic, y)
    assert discriminant == -94385808
    intervals = sp.Poly(polynomial, x).intervals()
    assert sum(multiplicity for _, multiplicity in intervals) == 4
    output = {
        "date": datetime.now().astimezone().isoformat(),
        "agent": "/root", "qpa_version": importlib.metadata.version("qpa-rust"),
        "sympy_version": sp.__version__, "checks": checks,
        "coefficients": COEFFICIENTS, "part_coefficients": part_counts,
        "quartic_discriminant": int(discriminant),
        "real_root_intervals": [[str(a), str(b), m] for (a, b), m in intervals],
        "real_roots": 4, "nonreal_roots": 4,
    }
    destination = path.with_name(path.stem + ".verification.json")
    destination.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", action="store_true")
    parser.add_argument("--certificate", type=Path, default=DEFAULT)
    args = parser.parse_args()
    if args.generate:
        generate(args.certificate)
    else:
        verify(args.certificate)
