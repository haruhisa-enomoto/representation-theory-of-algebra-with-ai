#!/usr/bin/env python3
"""Certify the finite monomial lemma used to exclude Cartan peak excess three.

Scope: local monomial algebras with three loops, exactly three normal
quadratic words, a vertex of outdegree two and a vertex of indegree two
in the quadratic continuation graph, and dimension from seven to ten.
Arrow permutations and opposition identify equivalent growth calculations.

QPA supplies quotient multiplication, projective modules, maps, images,
kernels and direct sums. Python generates the presentations; SymPy checks
rational inequalities for the resulting nonnegative transition matrices.
"""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
from importlib.metadata import version
from itertools import combinations, permutations
import json
from pathlib import Path
import sys
import time

import qpa
import sympy as sp


LETTERS = "xyz"
PERMUTATIONS = [dict(zip(LETTERS, p)) for p in permutations(LETTERS)]
BOUNDS = {
    7: sp.Rational(177, 50),
    8: sp.Rational(37, 10),
    9: sp.Rational(3853, 1000),
    10: sp.Rational(3999, 1000),
}
EXPECTED_COUNTS = {7: 5, 8: 12, 9: 20, 10: 34}


def word_key(word: str) -> tuple[int, str]:
    return len(word), word


def canonical(words: set[str]) -> tuple[str, ...]:
    return min(
        tuple(sorted(
            ("".join(p[a] for a in w)[::sign] for w in words),
            key=word_key,
        ))
        for p in PERMUTATIONS for sign in (1, -1)
    )


def candidates() -> list[tuple[str, ...]]:
    pairs = [a + b for a in LETTERS for b in LETTERS]
    level = {
        canonical({"", *LETTERS, *quadratics})
        for quadratics in combinations(pairs, 3)
        if max(sum(w[0] == a for w in quadratics) for a in LETTERS) >= 2
        and max(sum(w[1] == a for w in quadratics) for a in LETTERS) >= 2
    }
    result = sorted(level)
    for size in (8, 9, 10):
        following = set()
        for row in level:
            words = set(row)
            extensions = {
                w + a for w in words for a in LETTERS
                if len(w + a) >= 3 and w + a not in words
                and (w + a)[1:] in words
            }
            for word in extensions:
                following.add(canonical(words | {word}))
        level = following
        assert all(len(words) == size for words in level)
        result.extend(sorted(level))
    assert dict(Counter(map(len, result))) == EXPECTED_COUNTS
    for row in result:
        words = set(row)
        assert sum(len(w) == 2 for w in words) == 3
        assert all(w[:-1] in words and w[1:] in words for w in words if w)
    return result


def analyze(row: tuple[str, ...]) -> dict:
    words = set(row)
    field = qpa.Field.rational()
    quiver = qpa.Quiver(["v"], [("v", "v", a) for a in LETTERS])
    path_algebra = qpa.PathAlgebra(field, quiver)
    forbidden = sorted({
        w + a for w in words for a in LETTERS
        if w + a not in words and (w + a)[1:] in words
    }, key=word_key)
    algebra = path_algebra.quotient([
        path_algebra.element(quiver.path(list(w))) for w in forbidden
    ])
    assert int(algebra.dimension()) == len(row)
    projective = algebra.indecomposable_projectives()[0]
    unit = projective.minimal_generating_set()[0]
    elements = {
        w: algebra.element(path_algebra.element(quiver.path(list(w))))
        for w in row if w
    }
    elements[""] = algebra.generator("v")
    maps = {
        w: unit.act_by_quotient_element(elements[w]).hom_from_projective()
        for w in row if w
    }
    inclusions = {w: f.image_inclusion() for w, f in maps.items()}

    # The word labels propose a direct sum. QPA certifies the actual maps
    # and kernels below, including that the sum is direct and exhaustive.
    transitions = {"*": list(LETTERS)}
    for word in row:
        if word:
            transitions[word] = [
                suffix for suffix in row if suffix
                and (elements[word] * elements[suffix]).is_zero
                and not (elements[word] * elements[suffix[:-1]]).is_zero
            ]
    kernel_checks = {}
    for word, successors in transitions.items():
        cover = projective.top_projection() if word == "*" else maps[word]
        assert cover.source.is_identical(projective)
        kernel = cover.kernel()
        total = qpa.MatrixModule.direct_sum([
            inclusions[u].source for u in successors
        ])
        assert total is not None
        block_rows = [
            vector for u in successors
            for vector in inclusions[u].vertex_matrices[0]
        ]
        embedding = total.homomorphism_to(projective, [block_rows])
        assert embedding.kernel().is_zero
        assert embedding.compose(cover).is_zero
        assert total.dimension == kernel.dimension
        if word != "*":
            assert inclusions[word].source.top().dimension == 1
        kernel_checks[word] = {
            "kernel_dimension": kernel.dimension,
            "sum_dimension": total.dimension,
            "embedding_kernel_dimension": 0,
            "composition_zero": True,
        }

    states = ["*"]
    for state in states:
        for successor in transitions[state]:
            if successor not in states:
                states.append(successor)
    matrix = [[transitions[s].count(t) for t in states] for s in states]
    transition = sp.Matrix(matrix)
    bound = BOUNDS[len(row)]
    weights = (bound * sp.eye(len(states)) - transition).inv() * sp.ones(len(states), 1)
    assert all(value > 0 for value in weights)
    assert bound > 1 and bound * bound - bound < len(row) + 2
    assert bound * weights - transition * weights == sp.ones(len(states), 1)
    return {
        "normal_words": list(row),
        "relations": forbidden,
        "states": states,
        "transitions": transitions,
        "matrix": matrix,
        "bound": str(bound),
        "weights": [str(value) for value in weights],
        "kernel_checks": kernel_checks,
    }


def check_certificate(payload: dict) -> None:
    """Check coverage and exact matrix certificates in an existing output.

    This checks the combinatorial and rational part. Run the default mode
    again to replay the QPA kernel calculations; this is not a second
    implementation of the module calculations.
    """
    rows = payload["cases"]
    assert [tuple(row["normal_words"]) for row in rows] == candidates()
    for row in rows:
        states = row["states"]
        edges = row["transitions"]
        assert row["matrix"] == [[edges[s].count(t) for t in states] for s in states]
        reachable = ["*"]
        for state in reachable:
            for successor in edges[state]:
                if successor not in reachable:
                    reachable.append(successor)
        assert states == reachable
        bound = sp.Rational(row["bound"])
        weights = sp.Matrix([sp.Rational(v) for v in row["weights"]])
        transition = sp.Matrix(row["matrix"])
        dimension = len(row["normal_words"])
        assert bound == BOUNDS[dimension]
        assert bound > 1 and bound * bound - bound < dimension + 2
        assert all(v > 0 for v in weights)
        assert bound * weights - transition * weights == sp.ones(len(states), 1)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path,
        default=Path("data/cartan-determinant-proof/small-trace-corner-growth.json"),
    )
    parser.add_argument("--check-certificate", type=Path)
    args = parser.parse_args()
    if args.check_certificate:
        check_certificate(json.loads(args.check_certificate.read_text()))
        print("Coverage and rational certificates verified: 71 cases.")
        return
    started = time.monotonic()
    rows = [analyze(row) for row in candidates()]
    payload = {
        "schema": "cartan-small-trace-corner-growth-v1",
        "date": datetime.now(timezone.utc).isoformat(),
        "agent": "/root",
        "field": "QQ",
        "backend": "source-faithful Python QPA (Rust engine)",
        "qpa_version": version("qpa-rust"),
        "sympy_version": sp.__version__,
        "python_version": sys.version.split()[0],
        "counts_by_dimension": EXPECTED_COUNTS,
        "cases": rows,
    }
    check_certificate(payload)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps({
        "cases": len(rows), "counts_by_dimension": EXPECTED_COUNTS,
        "all_kernel_and_growth_checks_passed": True,
        "output": str(args.output),
        "seconds": round(time.monotonic() - started, 3),
    }))


if __name__ == "__main__":
    main()
