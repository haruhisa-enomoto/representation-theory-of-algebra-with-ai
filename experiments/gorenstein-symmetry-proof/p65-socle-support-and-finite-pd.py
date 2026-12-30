#!/usr/bin/env python3
"""P-65: check Lemma P65-3 on a closed list of small GF(2) algebras.

Lemma P65-3: if a f.g. RIGHT module `N` has `pd N = m >= 1`, then the
last term `Q_m` of its minimal projective resolution has no summand
`e_i A` with `S_i` embedded in `_A A`.

The test therefore computes, for each algebra:

- the socle support of the LEFT regular module (as the right regular
  module over the opposite algebra);
- for every simple right module of finite projective dimension, the
  vertex support of the last projective in its minimal resolution;

and asserts the two are disjoint.  It also records `findim` over the
tested simples, so the "full socle support => findim 0" half of
Theorem P65-4 is visible.
"""

from __future__ import annotations

import argparse
import json
import platform
from importlib.metadata import version
from pathlib import Path

import qpa


# (name, vertices, arrows, relations as lists of arrow-name sequences)
ALGEBRAS = [
    ("A2-hereditary", ["1", "2"], [("1", "2", "a")], []),
    ("A3-hereditary", ["1", "2", "3"], [("1", "2", "a"), ("2", "3", "b")], []),
    ("A3-radical-square-zero", ["1", "2", "3"], [("1", "2", "a"), ("2", "3", "b")], [["a", "b"]]),
    ("cycle2-radical-square-zero", ["1", "2"], [("1", "2", "a"), ("2", "1", "b")], [["a", "b"], ["b", "a"]]),
    ("cycle2-radical-cube-zero", ["1", "2"], [("1", "2", "a"), ("2", "1", "b")], [["a", "b", "a"], ["b", "a", "b"]]),
    ("loop-square-zero", ["1"], [("1", "1", "x")], [["x", "x"]]),
    ("two-loops-square-zero", ["1"], [("1", "1", "x"), ("1", "1", "y")],
     [["x", "x"], ["x", "y"], ["y", "x"], ["y", "y"]]),
    ("A2-with-loop", ["1", "2"], [("1", "2", "a"), ("2", "2", "y")],
     [["y", "y"], ["a", "y"]]),
]


def build(field, vertices, arrows, relations):
    parent = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    if not relations:
        return parent.quotient([])
    products = []
    for word in relations:
        element = parent.generator(word[0])
        for name in word[1:]:
            element = element * parent.generator(name)
        products.append(element)
    return parent.quotient(products)


def socle_support(algebra) -> list[int]:
    """Vertices i with S_i inside the regular module of `algebra`."""

    regular = qpa.MatrixModule.direct_sum(algebra.indecomposable_projectives())
    socle = regular.socle()
    return [i for i, value in enumerate(socle.dimension_vector) if value > 0]


def analyse(name, vertices, arrows, relations) -> dict[str, object]:
    field = qpa.Field.prime(2)
    algebra = build(field, vertices, arrows, relations)
    opposite_vertices = vertices
    opposite_arrows = [(target, source, label) for source, target, label in arrows]
    opposite_relations = [list(reversed(word)) for word in relations]
    opposite = build(field, opposite_vertices, opposite_arrows, opposite_relations)

    # QPA modules are right modules, so the LEFT regular module of `algebra`
    # is the right regular module of `opposite`.
    left_socle_support = socle_support(opposite)

    rows = []
    for index, simple in enumerate(algebra.simple_modules()):
        current = simple
        last_support = None
        projective_dimension = None
        for step in range(8):
            if current.dimension > 200:
                break
            if current.is_projective:
                projective_dimension = step
                last_support = [
                    i for i, value in enumerate(current.top().dimension_vector)
                    if value > 0
                ]
                break
            current = current.first_syzygy()
        rows.append(
            {
                "simple_right_module": index,
                "pd": projective_dimension,
                "last_projective_support": last_support,
                "clash": (
                    None
                    if projective_dimension in (None, 0)
                    else sorted(set(last_support) & set(left_socle_support))
                ),
            }
        )
    return {
        "algebra": name,
        "left_socle_support": left_socle_support,
        "left_socle_support_is_full": len(left_socle_support) == len(vertices),
        "rows": rows,
        "violations": [row for row in rows if row["clash"]],
        "max_finite_pd": max(
            (row["pd"] for row in rows if row["pd"] is not None), default=None
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    arguments = parser.parse_args()

    results = []
    for entry in ALGEBRAS:
        result = analyse(*entry)
        results.append(result)
        print(
            f"{result['algebra']}: left socle support {result['left_socle_support']} "
            f"(full={result['left_socle_support_is_full']}) "
            f"max finite pd on simples = {result['max_finite_pd']} "
            f"violations={len(result['violations'])}",
            flush=True,
        )
        for row in result["rows"]:
            print(
                f"    simple {row['simple_right_module']}: pd={row['pd']} "
                f"last projective at {row['last_projective_support']} "
                f"clash={row['clash']}",
                flush=True,
            )

    payload = {
        "schema_version": 1,
        "engine": {"package": "qpa-rust", "version": version("qpa-rust"),
                   "python": platform.python_version()},
        "scope": {
            "field": "GF(2)",
            "algebras": [entry[0] for entry in ALGEBRAS],
            "modules": "the simple right modules of each algebra",
            "test": (
                "Lemma P65-3: the last projective of a finite minimal "
                "resolution of a right module avoids every vertex whose "
                "simple left module embeds in the left regular module"
            ),
        },
        "results": results,
        "total_violations": sum(len(result["violations"]) for result in results),
    }
    arguments.out.parent.mkdir(parents=True, exist_ok=True)
    arguments.out.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"total violations: {payload['total_violations']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
