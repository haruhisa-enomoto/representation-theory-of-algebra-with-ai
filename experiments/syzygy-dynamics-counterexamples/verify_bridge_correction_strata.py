#!/usr/bin/env python3
"""Verify two bounded correction-block censuses for the Extension campaign."""

from __future__ import annotations

import argparse
from collections import Counter
import importlib.metadata
from itertools import product
import json
from pathlib import Path

import qpa


XI_EDGES = (
    (1, 1, "a"), (1, 2, "b"), (2, 1, "c"),
    (2, 2, "x0"), (2, 2, "x1"), (2, 2, "x2"),
)
ABSORBER_EDGES = (
    (1, 1, "x"), (1, 2, "a"), (2, 1, "b"), (2, 2, "y"),
    (2, 3, "c"), (3, 3, "z"), (3, 1, "d"),
)


def paths(edges, generators, length):
    rows = [(start, end, generators[name]) for start, end, name in edges]
    for _ in range(1, length):
        rows = [
            (start, edge_end, element * generators[name])
            for start, end, element in rows
            for edge_start, edge_end, name in edges
            if end == edge_start
        ]
    return [element for _, _, element in rows]


def dim_vec(module):
    return tuple(int(str(entry)) for entry in module.dimension_vector)


def marked_profile(algebra, depth):
    module = list(algebra.simple_modules())[0]
    profile = []
    for _ in range(depth + 1):
        profile.append(dim_vec(module.top())[0])
        module = module.first_syzygy()
    return tuple(profile)


def profile_rows(counter):
    return [
        {"marked_profile": list(profile), "cases": count}
        for profile, count in sorted(counter.items())
    ]


def reverse_transport_census():
    field = qpa.Field.prime(2)
    parent = qpa.PathAlgebra(field, qpa.Quiver.indexed(2, list(XI_EDGES)))
    g = {name: parent.generator(name) for _, _, name in XI_EDGES}
    a, b, c, x0, x1, x2 = (
        g[name] for name in ("a", "b", "c", "x0", "x1", "x2")
    )
    w = x0 + x1 + x2
    corner_relations = [
        x1 * x0, x1 * x1, x1 * x2, x2 * x2, x0 * x0,
        x0 * x1 + x2 * x0, x0 * x2 + x2 * x1,
    ]
    radical_basis = (x0, x1, x2, x2 * x0, x2 * x1)
    truncation = paths(XI_EDGES, g, 7)
    profiles = Counter()
    minimum_rows = []
    for coefficients in product((0, 1), repeat=5):
        u = parent.zero()
        for coefficient, basis_element in zip(coefficients, radical_basis):
            if coefficient:
                u = u + basis_element
        algebra = parent.quotient(
            corner_relations
            + [
                a * a + b * c,
                a * b + b * w,
                c * b + w * w,
                b * w,
                c * a + u * c,
            ]
            + truncation
        )
        profile = marked_profile(algebra, 7)
        profiles[profile] += 1
        if profile[4] == 1:
            minimum_rows.append(list(coefficients))
    expected = Counter(
        {
            (1, 1, 1, 1, 1, 1, 1, 1): 8,
            (1, 1, 1, 1, 2, 2, 2, 3): 12,
            (1, 1, 1, 2, 5, 8, 13, 25): 12,
        }
    )
    assert profiles == expected
    return {
        "field": "GF(2)",
        "cases": sum(profiles.values()),
        "reverse_transport_basis": ["x0", "x1", "x2", "x2*x0", "x2*x1"],
        "profiles": profile_rows(profiles),
        "minimum_degree_four": min(profile[4] for profile in profiles),
        "coefficient_rows_with_minimum": minimum_rows,
    }


def absorber_census():
    field = qpa.Field.prime(2)
    parent = qpa.PathAlgebra(
        field, qpa.Quiver.indexed(3, list(ABSORBER_EDGES))
    )
    g = {name: parent.generator(name) for _, _, name in ABSORBER_EDGES}
    x, a, b, y, c, z, d = (
        g[name] for name in ("x", "a", "b", "y", "c", "z", "d")
    )
    base = [x*x+a*b, x*a+a*y, y*y, b*a, a*c, y*c, c*z, z*z]
    return_terms = (y*b*x, b*x, y*b)
    truncation = paths(ABSORBER_EDGES, g, 7)
    profiles = Counter()
    cases = 0
    for return_coefficients, transport_dx, kill_da in product(
        product((0, 1), repeat=3), (0, 1), (0, 1)
    ):
        if not any(return_coefficients):
            continue
        return_relation = c * d
        for coefficient, term in zip(return_coefficients, return_terms):
            if coefficient:
                return_relation = return_relation + term
        relations = base + [return_relation]
        if transport_dx:
            relations.append(z*d+d*x)
        else:
            relations.extend((z*d, d*x))
        if kill_da:
            relations.append(d*a)
        algebra = parent.quotient(relations + truncation)
        profiles[marked_profile(algebra, 8)] += 1
        cases += 1
    expected = Counter(
        {
            (1,1,1,1,4,7,14,28,53): 2,
            (1,1,1,1,3,5,8,13,22): 5,
            (1,1,1,1,3,4,7,13,23): 2,
            (1,1,1,1,2,2,2,3,4): 5,
            (1,1,1,1,4,7,13,25,48): 2,
            (1,1,1,1,3,4,6,10,18): 2,
            (1,1,1,1,2,4,7,9,14): 2,
            (1,1,1,1,2,4,7,11,17): 2,
            (1,1,1,1,1,1,2,2,3): 2,
            (1,1,1,1,1,1,1,1,1): 2,
            (1,1,1,1,3,4,7,11,20): 1,
            (1,1,1,1,2,1,2,4,8): 1,
        }
    )
    assert profiles == expected
    assert cases == 28
    return {
        "field": "GF(2)",
        "cases": cases,
        "return_relation": "c*d + alpha*y*b*x + beta*b*x + gamma*y*b",
        "transport_options": ["z*d=d*x", "z*d=d*x=0"],
        "kill_d*a_options": [False, True],
        "profiles": profile_rows(profiles),
        "degreewise_minimum": [
            min(profile[degree] for profile in profiles) for degree in range(9)
        ],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(
            "data/syzygy-dynamics-counterexamples/bridge-correction-strata.json"
        ),
    )
    args = parser.parse_args()
    payload = {
        "engine": "qpa Python binding backed by qpa-rust",
        "qpa_version": importlib.metadata.version("qpa-rust"),
        "module_side": "right",
        "path_convention": "traversal order",
        "censuses": [reverse_transport_census(), absorber_census()],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
