#!/usr/bin/env python3
"""Verify the finite part of the all-(-1)-curve formal-hull obstruction.

Run from the repository root with

    uv run python \
      experiments/phantom-counterexample/verify-minus-one-curve-formal-hulls.py \
      data/phantom-counterexample/minus-one-curve-formal-hulls.json

The companion mathematical note proves symbolically that the two infinite
twist tails, and all middle twists for curve degree at least 25, violate the
complete Golod--Shafarevich necessary inequality.  This program checks the
projection path formula, the tail calibrations, and every remaining numerical
(-1)-class type of degree at most 24 using exact integer arithmetic.
"""

from __future__ import annotations

import json
import platform
import sys
from collections import defaultdict
from functools import lru_cache
from math import isqrt
from pathlib import Path


MAX_FINITE_DEGREE = 24


def endpoint_left(a: int, restriction_degree: int) -> tuple[int, int] | None:
    """Return (Ext degree, dimension) for RHom(K_a, L)."""
    if a <= restriction_degree - 1:
        return (1, restriction_degree - a)
    if a >= restriction_degree + 1:
        return (2, a - restriction_degree)
    return None


def endpoint_right(a: int, restriction_degree: int) -> tuple[int, int] | None:
    """Return (Ext degree, dimension) for RHom(L, K_a)."""
    if a <= restriction_degree - 2:
        return (1, restriction_degree - a - 1)
    if a >= restriction_degree:
        return (0, a - restriction_degree + 1)
    return None


@lru_cache(maxsize=None)
def path_data(
    curve_degree: int, multiplicities: tuple[int, ...]
) -> tuple[dict[str, int], tuple[tuple[tuple[str, ...], int], ...]]:
    """Restriction degrees and weighted directed paths in Mattoo's graph."""
    vertices = ("A", "B", *(f"C{i}" for i in range(10)), "O")
    restrictions = {
        "A": 2 * curve_degree + 12,
        "B": curve_degree + 6,
        "O": 0,
        **{f"C{i}": multiplicities[i] + 2 for i in range(10)},
    }
    edges: dict[str, dict[str, int]] = {vertex: {} for vertex in vertices}
    edges["A"]["B"] = 3
    edges["A"]["O"] = 6
    edges["B"]["O"] = 3
    for index in range(10):
        vertex = f"C{index}"
        edges["A"][vertex] = 5
        edges["B"][vertex] = 2
        edges[vertex]["O"] = 1

    weighted_paths: list[tuple[tuple[str, ...], int]] = []

    def extend(path: tuple[str, ...], weight: int) -> None:
        weighted_paths.append((path, weight))
        for target, edge_weight in edges[path[-1]].items():
            extend((*path, target), weight * edge_weight)

    for vertex in vertices:
        extend((vertex,), 1)
    return restrictions, tuple(weighted_paths)


def ext_vector(
    curve_degree: int, multiplicities: tuple[int, ...], a: int
) -> tuple[int, ...]:
    """Compute the exact self-Ext vector of the projected curve object."""
    restrictions, weighted_paths = path_data(curve_degree, multiplicities)
    dimensions: dict[int, int] = defaultdict(int)
    dimensions[0] = 1
    for path, weight in weighted_paths:
        left = endpoint_left(a, restrictions[path[0]])
        right = endpoint_right(a, restrictions[path[-1]])
        if left is None or right is None:
            continue
        left_degree, left_dimension = left
        right_degree, right_dimension = right
        total_degree = left_degree + right_degree + len(path) - 2
        assert total_degree >= 0
        dimensions[total_degree] += weight * left_dimension * right_dimension
    return tuple(dimensions[index] for index in range(max(dimensions) + 1))


@lru_cache(maxsize=None)
def partitions_with_sum_and_square(
    slots: int, maximum: int, total: int, square_total: int
) -> tuple[tuple[int, ...], ...]:
    """Enumerate nonincreasing nonnegative tuples with two fixed moments."""
    if slots == 0:
        return ((),) if total == 0 and square_total == 0 else ()
    if total < 0 or square_total < 0:
        return ()
    if total > slots * maximum or square_total > slots * maximum * maximum:
        return ()
    if total * total > slots * square_total:
        return ()

    remaining = total
    largest_possible_square_sum = 0
    for _ in range(slots):
        entry = min(maximum, remaining)
        largest_possible_square_sum += entry * entry
        remaining -= entry
    if remaining or square_total > largest_possible_square_sum:
        return ()

    answers: list[tuple[int, ...]] = []
    lower = max(0, (total + slots - 1) // slots)
    upper = min(maximum, total, isqrt(square_total))
    for first in range(upper, lower - 1, -1):
        tails = partitions_with_sum_and_square(
            slots - 1,
            first,
            total - first,
            square_total - first * first,
        )
        answers.extend((first, *tail) for tail in tails)
    return tuple(answers)


def exceptional_types(curve_degree: int) -> tuple[tuple[int, ...], ...]:
    """All sorted numerical (-1)-class multiplicity types of fixed degree."""
    if curve_degree == 0:
        return ((0, 0, 0, 0, 0, 0, 0, 0, 0, -1),)
    return partitions_with_sum_and_square(
        10,
        curve_degree,
        3 * curve_degree - 1,
        curve_degree * curve_degree + 1,
    )


def low_tail_ext12(curve_degree: int, b: int) -> tuple[int, int]:
    assert b >= 1
    return (
        13 * b * b
        + (12 * curve_degree + 61) * b
        + 6 * curve_degree * curve_degree
        + 66 * curve_degree
        + 180,
        92 * b * b
        + (168 * curve_degree + 924) * b
        + 42 * curve_degree * curve_degree
        + 372 * curve_degree
        + 719,
    )


def high_tail_ext12(curve_degree: int, b: int) -> tuple[int, int]:
    assert b >= 0
    return (
        13 * b * b
        + (40 * curve_degree + 251) * b
        + 34 * curve_degree * curve_degree
        + 424 * curve_degree
        + 1320,
        92 * b * b
        + (200 * curve_degree + 1284) * b
        + 74 * curve_degree * curve_degree
        + 924 * curve_degree
        + 2879,
    )


def verify_calibrations() -> dict[str, object]:
    original_exceptional = (0, 0, 0, 0, 0, 0, 0, 0, 0, -1)
    expected = {
        -2: (1, 354, 2935, 3422, 840),
        -1: (1, 254, 1735, 1482),
        0: (1, 289, 1656, 1368),
        1: (1, 377, 1696, 1320),
    }
    observed = {
        a: ext_vector(0, original_exceptional, a) for a in expected
    }
    assert observed == expected

    tail_checks = 0
    for curve_degree in range(MAX_FINITE_DEGREE + 1):
        for multiplicities in exceptional_types(curve_degree):
            for b in (1, 2, 3):
                ext = ext_vector(curve_degree, multiplicities, -b)
                assert (ext[1], ext[2]) == low_tail_ext12(curve_degree, b)
                tail_checks += 1
            for b in (0, 1, 2):
                a = 2 * curve_degree + 12 + b
                ext = ext_vector(curve_degree, multiplicities, a)
                assert (ext[1], ext[2]) == high_tail_ext12(curve_degree, b)
                tail_checks += 1

    # This is the first value needed for the symbolic large-degree estimate.
    assert 62**4 // 4 > 924 * 63**2
    return {
        "p27_ext_vectors": {str(a): list(vector) for a, vector in observed.items()},
        "tail_formula_checks": tail_checks,
        "large_degree_boundary": {
            "curve_degree": 25,
            "maximum_restriction_degree": 62,
            "lhs": 62**4 // 4,
            "rhs": 924 * 63**2,
        },
    }


def audit_finite_middle() -> dict[str, object]:
    degree_rows: list[dict[str, object]] = []
    total_types = 0
    total_pairs = 0
    global_best: tuple[int, int, tuple[int, ...], int, tuple[int, ...]] | None = None

    for curve_degree in range(MAX_FINITE_DEGREE + 1):
        types = exceptional_types(curve_degree)
        degree_best: tuple[int, int, tuple[int, ...], int, tuple[int, ...]] | None = None
        pair_count = 0
        for multiplicities in types:
            for a in range(2 * curve_degree + 12):
                ext = ext_vector(curve_degree, multiplicities, a)
                ext1 = ext[1] if len(ext) > 1 else 0
                ext2 = ext[2] if len(ext) > 2 else 0
                delta = 4 * ext2 - ext1 * ext1
                row = (delta, curve_degree, multiplicities, a, ext)
                if degree_best is None or row[0] > degree_best[0]:
                    degree_best = row
                if global_best is None or row[0] > global_best[0]:
                    global_best = row
                pair_count += 1

        assert degree_best is not None
        assert degree_best[0] < 0
        total_types += len(types)
        total_pairs += pair_count
        degree_rows.append(
            {
                "curve_degree": curve_degree,
                "multiplicity_types": len(types),
                "middle_pairs": pair_count,
                "maximum_4ext2_minus_ext1_squared": degree_best[0],
                "witness_twist": degree_best[3],
                "witness_ext_vector": list(degree_best[4]),
            }
        )

    assert global_best is not None
    assert total_types == 1095
    assert total_pairs == 56520
    assert global_best[0] == -76897
    return {
        "maximum_curve_degree": MAX_FINITE_DEGREE,
        "total_multiplicity_types": total_types,
        "total_middle_pairs": total_pairs,
        "global_maximum_4ext2_minus_ext1_squared": global_best[0],
        "global_witness": {
            "curve_degree": global_best[1],
            "multiplicities": list(global_best[2]),
            "twist": global_best[3],
            "ext_vector": list(global_best[4]),
        },
        "by_degree": degree_rows,
    }


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("expected one output JSON path")

    payload = {
        "schema_version": 1,
        "backend": {
            "implementation": platform.python_implementation(),
            "python_version": platform.python_version(),
            "arithmetic": "exact integers",
        },
        "scope": {
            "finite_middle_curve_degrees": [0, MAX_FINITE_DEGREE],
            "middle_twists_for_degree_n": "0 <= a < 2*n+12",
            "enumeration": (
                "all sorted nonnegative solutions of sum(m_i)=3*n-1 and "
                "sum(m_i^2)=n^2+1, plus the original degree-zero class"
            ),
        },
        "calibrations": verify_calibrations(),
        "finite_middle_audit": audit_finite_middle(),
    }

    output_path = Path(sys.argv[1])
    output_path.parent.mkdir(parents=True, exist_ok=True)
    encoded = json.dumps(payload, indent=2, sort_keys=True) + "\n"
    output_path.write_text(encoded, encoding="utf-8")
    print(encoded, end="")


if __name__ == "__main__":
    main()
