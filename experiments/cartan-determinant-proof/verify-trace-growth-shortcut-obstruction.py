#!/usr/bin/env python3
"""Verify one fixed local-algebra obstruction to a proposed Betti-growth bound.

The algebra has five loops, normal quadratic words x_i x_j for i<j,
and zero cubic words. This is an auxiliary proof obstruction, not a
Cartan-determinant candidate or a search over algebras.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
from importlib.metadata import version
from itertools import combinations, product
import json
from pathlib import Path
import sys

import qpa
import sympy as sp


LETTERS = tuple(f"x{i}" for i in range(1, 6))


def verify() -> dict:
    field = qpa.Field.rational()
    quiver = qpa.Quiver(["v"], [("v", "v", x) for x in LETTERS])
    path_algebra = qpa.PathAlgebra(field, quiver)
    relations = [
        (LETTERS[i], LETTERS[j])
        for i in range(5) for j in range(i + 1)
    ] + list(combinations(LETTERS, 3))
    algebra = path_algebra.quotient([
        path_algebra.element(quiver.path(list(w))) for w in relations
    ])
    assert algebra.dimension() == "16"
    generators = {x: algebra.generator(x) for x in LETTERS}
    for a, b, c in product(LETTERS, repeat=3):
        assert (generators[a] * generators[b] * generators[c]).is_zero

    # Each nonzero quadratic word is precisely [x_i,x_j], for i<j.
    quadratics = list(combinations(LETTERS, 2))
    elements = {(x,): generators[x] for x in LETTERS}
    for a, b in quadratics:
        assert (generators[b] * generators[a]).is_zero
        elements[(a, b)] = generators[a] * generators[b]
        assert not elements[(a, b)].is_zero
    projective = algebra.indecomposable_projectives()[0]
    unit = projective.minimal_generating_set()[0]
    maps = {
        w: unit.act_by_quotient_element(element).hom_from_projective()
        for w, element in elements.items()
    }
    inclusions = {w: f.image_inclusion() for w, f in maps.items()}
    for w, inc in inclusions.items():
        assert inc.source.top().dimension == 1
        if len(w) == 2 or w == (LETTERS[-1],):
            assert inc.source.dimension == 1
            assert inc.source.radical_series() == [[1]]

    kernel_checks = []
    matrix = []
    # These five decompositions are the explicit formulas in the proof.
    for i, x in enumerate(LETTERS):
        words = [(y,) for y in LETTERS[:i + 1]]
        words += list(combinations(LETTERS[i + 1:], 2))
        summands = [inclusions[w].source for w in words]
        total = qpa.MatrixModule.direct_sum(summands)
        assert total is not None
        embedding = total.homomorphism_to(projective, [[
            row for w in words for row in inclusions[w].vertex_matrices[0]
        ]])
        cover = maps[(x,)]
        assert cover.source.is_identical(projective)
        assert embedding.kernel().is_zero
        assert embedding.compose(cover).is_zero
        assert total.dimension == cover.kernel().dimension == 11 + i
        row = [sum(w == (y,) for w in words) for y in LETTERS]
        row[-1] += sum(len(w) == 2 for w in words)
        matrix.append(row)
        kernel_checks.append({
            "path_ideal": x,
            "kernel_generators": [list(w) for w in words],
            "summand_dimensions": [m.dimension for m in summands],
            "kernel_dimension": total.dimension,
            "embedding_injective": True,
            "composition_zero": True,
        })

    transition = sp.Matrix(matrix)
    lower = sp.Matrix(list(map(sp.Rational, [
        "911/106", "335/53", "525/106", "250/53", "625/106",
    ])))
    upper = sp.Matrix(list(map(sp.Rational, [
        "1095685/32117", "2437630/96351", "1929980/96351",
        "615160/32117", "2284880/96351",
    ])))
    assert all(v > 0 for v in lower) and all(v > 0 for v in upper)
    assert transition * lower - 5 * lower == sp.ones(5, 1)
    assert sp.Rational(26, 5) * upper - transition * upper == sp.ones(5, 1)
    X = sp.Symbol("X")
    polynomial = transition.charpoly(X).as_expr()
    assert polynomial == X**5 - 5*X**4 - 5*X**2 + 4*X - 1
    return {
        "relations": [list(w) for w in relations],
        "dimension": 16,
        "radical_layers": [1, 5, 10],
        "hh0_dimension": 6,
        "kernel_checks": kernel_checks,
        "matrix": matrix,
        "simple_state_index": 4,
        "characteristic_polynomial": str(polynomial),
        "lower_bound_strict": "5",
        "lower_weights": [str(v) for v in lower],
        "upper_bound_strict": "26/5",
        "upper_weights": [str(v) for v in upper],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(
        "data/cartan-determinant-proof/trace-growth-shortcut-obstruction.json"
    ))
    parser.add_argument("--check-certificate", type=Path)
    args = parser.parse_args()
    result = verify()
    if args.check_certificate:
        payload = json.loads(args.check_certificate.read_text())
        assert payload["schema"] == "cartan-trace-growth-shortcut-obstruction-v1"
        assert payload["result"] == result
        print("Fixed certificate verified: five exact kernels; 5 < gamma < 26/5.")
        return
    payload = {
        "schema": "cartan-trace-growth-shortcut-obstruction-v1",
        "date": datetime.now(timezone.utc).isoformat(),
        "agent": "/root",
        "field": "QQ",
        "backend": "source-faithful Python QPA (Rust engine)",
        "qpa_version": version("qpa-rust"),
        "sympy_version": sp.__version__,
        "python_version": sys.version.split()[0],
        "result": result,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps({
        "output": str(args.output), "dimension": 16, "hh0_dimension": 6,
        "exact_kernel_checks": 5, "growth_interval_strict": ["5", "26/5"],
    }))


if __name__ == "__main__":
    main()
