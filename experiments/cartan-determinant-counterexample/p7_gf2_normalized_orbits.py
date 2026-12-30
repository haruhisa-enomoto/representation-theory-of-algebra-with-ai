#!/usr/bin/env python3
"""Exact factor-normalized GF(2) orbit plan for pure-q P7.

The four ordered line-incidence types are normalized first.  Only the fixed
outer-factor slices are enumerated, and their small residual stabilizers are
then used on the incidence/tail records.  No 259,455-flag raw batch is
materialized.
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
    gf2_apply_linear_map,
    gf2_canonical_basis,
    gf2_image_basis,
    gf2_intersection_basis,
    gf2_invertible_column_matrices,
    gf2_span,
    gf2_tensor_endomorphism_columns,
)

import p7_pure_incidence as I  # noqa: E402


@lru_cache(maxsize=None)
def tensor_columns(left, right):
    return gf2_tensor_endomorphism_columns(left, right)


def triple_columns(first, second, third):
    return tensor_columns(tensor_columns(first, second), third)


def canonical_tail(tail, e, s):
    return min(tail ^ shift for shift in gf2_span((*e, *s)))


def fires_in_gauge_coset(e, f, s, tail):
    r0 = I.annihilator(e, 6)
    r1 = I.annihilator(f, 6)
    for shift in gf2_span(s):
        k0 = I.actual_kernel(r0, e, tail ^ shift)
        tests = I.top_tests(k0, r1)
        test1 = gf2_intersection_basis(
            r0,
            I.gf2_tensor_subspace(I.U, tests[0], 2),
        )
        test3 = gf2_intersection_basis(
            r0,
            I.gf2_tensor_subspace(tests[2], I.V, 2),
        )
        if test1 or tests[1] or test3 or tests[3]:
            return True
    return False


def enumerate_slice(a, u, b, c):
    records = set()
    uc = I.tensor((u, 3), (c, 2))
    ab = I.tensor((a, 3), (b, 2))
    d = gf2_canonical_basis((uc, ab))
    if len(d) == 2:
        e_iter = (d,)
    else:
        e_iter = tuple(e for e in I.UV_PLANES if uc in gf2_span(e))
    bu = I.tensor((b, 2), (u, 3))
    abu = I.tensor((a, 3), (b, 2), (u, 3))
    for e in e_iter:
        s, _residual_dimension = I.tail_gauge_space(a, c, e)
        for f in I.f_choices(bu):
            t_space = I.universal_cubic(e, f)
            if len(t_space) < 4:
                continue
            for p in I.p_choices(t_space, abu):
                for tail in I.canonical_tail_representatives(e, s):
                    records.add((e, f, p, canonical_tail(tail, e, s)))
    return frozenset(records)


def stabilizer(a, u, b, c):
    return tuple(
        (gu, gv)
        for gu in gf2_invertible_column_matrices(3)
        for gv in gf2_invertible_column_matrices(2)
        if gf2_apply_linear_map(gu, a) == a
        and gf2_apply_linear_map(gu, u) == u
        and gf2_apply_linear_map(gv, b) == b
        and gf2_apply_linear_map(gv, c) == c
    )


def transform(record, gu, gv, a, c):
    e, f, p, tail = record
    uv = tensor_columns(gu, gv)
    vu = tensor_columns(gv, gu)
    uvu = triple_columns(gu, gv, gu)
    e_new = gf2_image_basis(uv, e)
    f_new = gf2_image_basis(vu, f)
    p_new = gf2_image_basis(uvu, p)
    tail_new = gf2_apply_linear_map(uv, tail)
    s_new, _dimension = I.tail_gauge_space(a, c, e_new)
    return (
        e_new,
        f_new,
        p_new,
        canonical_tail(tail_new, e_new, s_new),
    )


def orbit_census(a, u, b, c, outer_tuple_count):
    started = time.monotonic()
    universe = enumerate_slice(a, u, b, c)
    group = stabilizer(a, u, b, c)
    remaining = set(universe)
    orbit_sizes = Counter()
    outcome_orbits = Counter()
    outcome_records = Counter()
    representative_rows = []
    while remaining:
        seed = min(remaining)
        orbit = {
            transform(seed, gu, gv, a, c)
            for gu, gv in group
        }
        if not orbit <= universe:
            raise RuntimeError("stabilizer moved a record outside its slice")
        e, f, _p, tail = seed
        s, residual_dimension = I.tail_gauge_space(a, c, e)
        outcome = (
            residual_dimension,
            tail == 0,
            fires_in_gauge_coset(e, f, s, tail),
        )
        for record in orbit:
            e2, f2, _p2, tail2 = record
            s2, residual2 = I.tail_gauge_space(a, c, e2)
            comparison = (
                residual2,
                tail2 == 0,
                fires_in_gauge_coset(e2, f2, s2, tail2),
            )
            if comparison != outcome:
                raise RuntimeError(
                    "top-test outcome changed inside an orbit: "
                    f"seed={seed!r}, transformed={record!r}, "
                    f"seed_outcome={outcome!r}, transformed_outcome={comparison!r}"
                )
        orbit_sizes[len(orbit)] += 1
        outcome_orbits[outcome] += 1
        outcome_records[outcome] += len(orbit)
        if len(representative_rows) < 8:
            representative_rows.append(
                {
                    "orbit_size": len(orbit),
                    "tail_quotient_dimension": residual_dimension,
                    "tail_zero": tail == 0,
                    "some_exact_top_test_fires": outcome[2],
                }
            )
        remaining.difference_update(orbit)
    outcome_rows = [
        {
            "tail_quotient_dimension": key[0],
            "tail_zero": key[1],
            "some_exact_top_test_fires": key[2],
            "orbit_count": value,
            "record_count": outcome_records[key],
            "expanded_record_count": outer_tuple_count
            * outcome_records[key],
        }
        for key, value in sorted(outcome_orbits.items())
    ]
    return {
        "normalized_outer_factors": {"a": a, "u": u, "b": b, "c": c},
        "outer_factor_tuple_count": outer_tuple_count,
        "normalized_homogeneous_flag_count": len(
            {(e, f, p) for e, f, p, _tail in universe}
        ),
        "normalized_flag_tail_record_count": len(universe),
        "expanded_flag_tail_record_count": outer_tuple_count * len(universe),
        "residual_stabilizer_order": len(group),
        "orbit_count": sum(orbit_sizes.values()),
        "orbit_size_distribution": dict(sorted(orbit_sizes.items())),
        "outcome_orbit_distribution": outcome_rows,
        "sample_representative_metadata": representative_rows,
        "seconds": time.monotonic() - started,
    }


def main():
    branches = (
        ("a_ne_u_b_ne_c", 1, 2, 1, 2, 42 * 6),
        ("a_ne_u_b_eq_c", 1, 2, 1, 1, 42 * 3),
        ("a_eq_u_b_ne_c", 1, 1, 1, 2, 7 * 6),
        ("a_eq_u_b_eq_c", 1, 1, 1, 1, 7 * 3),
    )
    rows = []
    for label, a, u, b, c, outer_tuple_count in branches:
        row = orbit_census(a, u, b, c, outer_tuple_count)
        row["branch"] = label
        rows.append(row)
    expanded_total = sum(
        row["expanded_flag_tail_record_count"] for row in rows
    )
    expanded_exposed = sum(
        outcome["expanded_record_count"]
        for row in rows
        for outcome in row["outcome_orbit_distribution"]
        if outcome["some_exact_top_test_fires"]
    )
    expanded_homogeneous = sum(
        row["outer_factor_tuple_count"]
        * row["normalized_homogeneous_flag_count"]
        for row in rows
    )
    if (
        expanded_homogeneous != 249_039
        or expanded_total != 976_500
        or expanded_exposed != 349_776
    ):
        raise RuntimeError("expanded exact totals failed their audit values")
    print(
        json.dumps(
            {
                "scope": (
                    "pure-q P7 over GF(2), normalized by the four ordered "
                    "outer-line incidence types and then quotiented by each "
                    "residual stabilizer"
                ),
                "rows": rows,
                "totals": {
                    "normalized_flag_tail_records": sum(
                        row["normalized_flag_tail_record_count"]
                        for row in rows
                    ),
                    "residual_stabilizer_orbits": sum(
                        row["orbit_count"] for row in rows
                    ),
                    "expanded_pure_q_homogeneous_flags": expanded_homogeneous,
                    "expanded_pure_q_flag_tail_cosets": expanded_total,
                    "expanded_exact_top_test_exposed_cosets": expanded_exposed,
                    "expanded_exact_top_test_residual_cosets": (
                        expanded_total - expanded_exposed
                    ),
                },
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
