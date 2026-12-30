#!/usr/bin/env python3
"""Verify the complete coherent GF(3) two-reverse-bridge transport stratum."""

from __future__ import annotations

import argparse
from collections import Counter
import importlib.metadata
from itertools import product
import json
from pathlib import Path

import qpa


PRIME = 3
Q = 1
GAMMA1 = 2
EXPECTED_COUNTS = {
    "period_four": 171,
    "period_one_after_first": 45,
    "additive_growth": 18,
}


def dim_vec(module):
    return tuple(int(str(entry)) for entry in module.dimension_vector)


def product_coefficient(left, right):
    """Coefficient of uv in (a*u+b*v)(c*u+d*v)."""
    a, b = left
    c, d = right
    return (a * d + Q * b * c) % PRIME


def matrix_square(matrix):
    return tuple(
        tuple(
            sum(
                product_coefficient(matrix[row][middle], matrix[middle][column])
                for middle in range(2)
            )
            % PRIME
            for column in range(2)
        )
        for row in range(2)
    )


def coherent_matrices():
    forms = tuple(product(range(PRIME), repeat=2))
    result = []
    for raw in product(forms, repeat=4):
        matrix = ((raw[0], raw[1]), (raw[2], raw[3]))
        square = matrix_square(matrix)
        if square[0][0] != GAMMA1 or square[0][1] != 0 or square[1][1] != 0:
            continue
        result.append((matrix, square[1][0]))
    return result


def scaled(term, coefficient, field):
    return term.scale_left(field.element(coefficient))


def linear_form(pair, u, v, field):
    result = scaled(u, 0, field)
    if pair[0]:
        result = result + scaled(u, pair[0], field)
    if pair[1]:
        result = result + scaled(v, pair[1], field)
    return result


def build_algebra(matrix, gamma2):
    field = qpa.Field.prime(PRIME)
    parent = qpa.PathAlgebra(
        field,
        qpa.Quiver.indexed(
            2,
            [
                (1, 1, "a"),
                (1, 2, "b"),
                (2, 1, "c1"),
                (2, 1, "c2"),
                (2, 2, "u"),
                (2, 2, "v"),
            ],
        ),
    )
    a, b, c1, c2, u, v = (
        parent.generator(name) for name in ("a", "b", "c1", "c2", "u", "v")
    )
    c = (c1, c2)
    relations = [
        u * u,
        v * v,
        v * u - scaled(u * v, Q, field),
        a * a - b * c1,
        a * b - b * u - b * v,
        c1 * b - scaled(u * v, GAMMA1, field),
        c2 * b - scaled(u * v, gamma2, field),
    ]
    for row in range(2):
        transported = linear_form(matrix[row][0], u, v, field) * c1
        transported = transported + linear_form(matrix[row][1], u, v, field) * c2
        relations.append(c[row] * a - transported)
    return parent.quotient(relations)


def top_profile(syzygies):
    return tuple(dim_vec(module.top())[0] for module in syzygies)


def classify(algebra):
    if int(algebra.dimension()) not in (24, 25, 26):
        raise RuntimeError("unexpected algebra dimension")
    projectives = algebra.indecomposable_projectives()
    if dim_vec(projectives[1]) != (8, 4):
        raise RuntimeError("the reverse bridge block collapsed")

    syzygies = [algebra.simple_modules()[0]]
    for _ in range(5):
        syzygies.append(syzygies[-1].first_syzygy())
    profile = top_profile(syzygies)

    if syzygies[4].isomorphic_to(syzygies[0]):
        if int(algebra.dimension()) != 24 or profile != (1, 1, 1, 0, 1, 1):
            raise RuntimeError("unexpected period-four case")
        return "period_four", profile

    if syzygies[2].isomorphic_to(syzygies[1]):
        if int(algebra.dimension()) != 26 or profile != (1, 1, 1, 1, 1, 1):
            raise RuntimeError("unexpected period-one case")
        return "period_one_after_first", profile

    comparison = qpa.MatrixModule.direct_sum([syzygies[2], syzygies[1]])
    if comparison is None or not syzygies[5].isomorphic_to(comparison):
        raise RuntimeError("unclassified coherent transport")
    if int(algebra.dimension()) != 25 or profile != (1, 1, 1, 1, 2, 2):
        raise RuntimeError("unexpected additive-growth case")
    return "additive_growth", profile


def verify():
    matrices = coherent_matrices()
    if len(matrices) != 234:
        raise RuntimeError(f"coherent matrix count {len(matrices)} != 234")

    counts = Counter()
    representatives = {}
    for matrix, gamma2 in matrices:
        algebra = build_algebra(matrix, gamma2)
        if not algebra.is_finite_dimensional:
            raise RuntimeError("a coherent transport was infinite-dimensional")
        outcome, profile = classify(algebra)
        counts[outcome] += 1
        representatives.setdefault(
            outcome,
            {
                "matrix": matrix,
                "gamma2": gamma2,
                "algebra_dimension": int(algebra.dimension()),
                "marked_profile_through_degree_5": profile,
            },
        )

    if dict(counts) != EXPECTED_COUNTS:
        raise RuntimeError(f"outcome counts {dict(counts)} != {EXPECTED_COUNTS}")
    return {
        "raw_coefficient_matrices": PRIME**8,
        "coherent_matrices": len(matrices),
        "finite_full_width_algebras": len(matrices),
        "outcome_counts": dict(counts),
        "representatives": representatives,
        "all_degree_certificates": {
            "period_four": "Omega^4(S) is isomorphic to S",
            "period_one_after_first": "Omega^2(S) is isomorphic to Omega(S)",
            "additive_growth": "Omega^5(S) is isomorphic to Omega^2(S) direct-sum Omega(S)",
        },
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/syzygy-dynamics-counterexamples/two-bridge-transport-stratum.json"),
    )
    args = parser.parse_args()
    payload = {
        "engine": "qpa Python binding backed by qpa-rust",
        "qpa_version": importlib.metadata.version("qpa-rust"),
        "field": "GF(3)",
        "quantum_parameter_q": Q,
        "module_side": "right",
        "path_convention": "traversal order",
        "stratum": verify(),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
