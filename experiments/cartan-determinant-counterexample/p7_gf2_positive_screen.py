#!/usr/bin/env python3
"""Exact sufficient positive-weight screen on normalized pure-q P7 orbits.

This works only after the four outer-factor normalizations and residual
stabilizer quotient.  For each tail coset not already exposed by the exact
top tests, every cubic-arrow gauge representative is tried.  A reported
positive weight homogenizes an explicit generating relation basis, hence is
a sufficient Wilson certificate.  Failure is only residual, not a negative
grading theorem.
"""

from __future__ import annotations

import json
import sys
import time
from collections import Counter
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    equation_rref,
    gf2_minimal_bipartite_relation_layers,
    gf2_span,
    positive_integral_weight,
)

import p7_gf2_normalized_orbits as O  # noqa: E402
import p7_pure_incidence as I  # noqa: E402


def arrow_count_vector(start, word):
    counts = [0] * 5
    vertex = start
    for index in word:
        counts[index if vertex == 0 else 3 + index] += 1
        vertex = 1 - vertex
    return tuple(counts)


@lru_cache(maxsize=None)
def relation_support(start, degree, bits):
    return tuple(
        sorted(
            arrow_count_vector(start, word)
            for index, word in enumerate(
                bipartite_words((3, 2), start, degree)
            )
            if bits >> index & 1
        )
    )


@lru_cache(maxsize=None)
def positive_weight_for_support_pattern(support_pattern):
    reduced = equation_rref(support_pattern, 5)
    return positive_integral_weight(reduced, 5)


@lru_cache(maxsize=None)
def homogeneous_minimal_relations(e, f, p, q, w0):
    signature = (
        (I.U, I.V),
        (e, f),
        (p, (q,)),
        ((w0,), ()),
    )
    return gf2_minimal_bipartite_relation_layers(signature, (3, 2))


@lru_cache(maxsize=None)
def presentation_positive_weight(e, f, p, q, w0, tail):
    minimal = homogeneous_minimal_relations(e, f, p, q, w0)
    r0 = I.annihilator(e, 6)
    if tail == 0:
        return (1, 1, 1, 1, 1)
    k0 = I.actual_kernel(r0, e, tail)
    tailed = next(
        relation
        for relation in sorted(gf2_span(r0))
        if (relation & tail).bit_count() % 2
    )
    if len(I.gf2_canonical_basis((*k0, tailed))) != len(r0):
        raise RuntimeError("adapted quadratic relation basis is incomplete")

    support_pattern = []
    adapted_quadratics = (k0, minimal[1][1])
    for start, relations in enumerate(adapted_quadratics):
        for leading in relations:
            support = relation_support(start, 2, leading)
            if len(support) >= 2:
                support_pattern.append(support)
    tailed_support = tuple(
        sorted(
            (
                *relation_support(0, 2, tailed),
                *relation_support(0, 4, w0),
            )
        )
    )
    support_pattern.append(tailed_support)
    for degree in range(3, 5):
        for start in (0, 1):
            for leading in minimal[degree - 1][start]:
                support = relation_support(start, degree, leading)
                if len(support) >= 2:
                    support_pattern.append(support)
    return positive_weight_for_support_pattern(tuple(sorted(support_pattern)))


def some_gauge_positive(e, f, p, q, w0, s, tail):
    for shift in gf2_span(s):
        weight = presentation_positive_weight(
            e, f, p, q, w0, tail ^ shift
        )
        if weight is not None:
            return weight
    return None


def branch_screen(label, a, u, b, c, outer_tuple_count):
    started = time.monotonic()
    universe = O.enumerate_slice(a, u, b, c)
    group = O.stabilizer(a, u, b, c)
    remaining = set(universe)
    orbit_categories = Counter()
    record_categories = Counter()
    expanded_categories = Counter()
    examples = {}
    q = I.tensor((b, 2), (u, 3), (c, 2))
    w0 = I.tensor((a, 3), (b, 2), (u, 3), (c, 2))
    while remaining:
        seed = min(remaining)
        orbit = {
            O.transform(seed, gu, gv, a, c) for gu, gv in group
        }
        e, f, p, tail = seed
        s, residual_dimension = I.tail_gauge_space(a, c, e)
        if O.fires_in_gauge_coset(e, f, s, tail):
            category = "exact_top_test"
            weight = None
        elif tail == 0:
            category = "path_length_grading"
            weight = (1, 1, 1, 1, 1)
        else:
            weight = some_gauge_positive(e, f, p, q, w0, s, tail)
            category = (
                "positive_weight_nonzero_tail"
                if weight is not None
                else "residual"
            )
        orbit_categories[category] += 1
        record_categories[category] += len(orbit)
        expanded_categories[category] += outer_tuple_count * len(orbit)
        examples.setdefault(
            category,
            {
                "tail_quotient_dimension": residual_dimension,
                "tail_representative": tail,
                "positive_weight": weight,
                "orbit_size": len(orbit),
            },
        )
        remaining.difference_update(orbit)
    return {
        "branch": label,
        "outer_factor_tuple_count": outer_tuple_count,
        "normalized_record_count": len(universe),
        "residual_stabilizer_order": len(group),
        "orbit_category_counts": dict(sorted(orbit_categories.items())),
        "normalized_record_category_counts": dict(
            sorted(record_categories.items())
        ),
        "expanded_record_category_counts": dict(
            sorted(expanded_categories.items())
        ),
        "examples": examples,
        "seconds": time.monotonic() - started,
    }


def main():
    branches = (
        ("a_ne_u_b_ne_c", 1, 2, 1, 2, 42 * 6),
        ("a_ne_u_b_eq_c", 1, 2, 1, 1, 42 * 3),
        ("a_eq_u_b_ne_c", 1, 1, 1, 2, 7 * 6),
        ("a_eq_u_b_eq_c", 1, 1, 1, 1, 7 * 3),
    )
    rows = [branch_screen(*branch) for branch in branches]
    orbit_totals = Counter()
    normalized_totals = Counter()
    expanded_totals = Counter()
    for row in rows:
        orbit_totals.update(row["orbit_category_counts"])
        normalized_totals.update(row["normalized_record_category_counts"])
        expanded_totals.update(row["expanded_record_category_counts"])
    if sum(orbit_totals.values()) != 2_283:
        raise RuntimeError("orbit total changed from the normalized census")
    if sum(normalized_totals.values()) != 21_224:
        raise RuntimeError("normalized record total changed")
    if sum(expanded_totals.values()) != 976_500:
        raise RuntimeError("expanded record total changed")
    print(
        json.dumps(
            {
                "scope": (
                    "all pure-q P7 GF(2) factor-normalized stabilizer "
                    "orbits; top test and sufficient generator-basis "
                    "positive-weight screens, including every arrow-gauge "
                    "representative"
                ),
                "rows": rows,
                "totals": {
                    "orbit_category_counts": dict(sorted(orbit_totals.items())),
                    "normalized_record_category_counts": dict(
                        sorted(normalized_totals.items())
                    ),
                    "expanded_record_category_counts": dict(
                        sorted(expanded_totals.items())
                    ),
                },
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
