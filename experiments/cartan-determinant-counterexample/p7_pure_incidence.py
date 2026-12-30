#!/usr/bin/env python3
"""Compressed exact GF(2) incidence count for the pure-q P7 residual."""

from __future__ import annotations

import json
import sys
from collections import Counter
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_canonical_basis,
    gf2_full_left_factor_space,
    gf2_full_right_factor_space,
    gf2_intersection_basis,
    gf2_span,
    gf2_subspaces,
    gf2_subspaces_inside,
    gf2_tensor,
    gf2_tensor_subspace,
)


U = tuple(1 << index for index in range(3))
V = tuple(1 << index for index in range(2))
U_NONZERO = tuple(range(1, 8))
V_NONZERO = tuple(range(1, 4))
UV_PLANES = gf2_subspaces(6, 2)
VU_FOUR_PLANES = gf2_subspaces(6, 4)


def tensor(*factors):
    value, _dimension = factors[0]
    for right, dimension in factors[1:]:
        value = gf2_tensor(value, right, dimension)
    return value


def planes_containing(line, ambient_planes):
    return tuple(
        plane for plane in ambient_planes if line in gf2_span(plane)
    )


@lru_cache(maxsize=None)
def f_choices(bu):
    return tuple(
        f for f in VU_FOUR_PLANES if bu in gf2_span(f)
    )


@lru_cache(maxsize=None)
def p_choices(t_space, abu):
    return tuple(
        p
        for p in gf2_subspaces_inside(t_space, 4)
        if abu in gf2_span(p)
    )


def universal_cubic(e, f):
    return gf2_intersection_basis(
        gf2_tensor_subspace(e, U, 3),
        gf2_tensor_subspace(U, f, 6),
    )


@lru_cache(maxsize=None)
def annihilator(space, ambient_dimension):
    span = gf2_span(space)
    return gf2_canonical_basis(
        value
        for value in range(1, 1 << ambient_dimension)
        if all((value & vector).bit_count() % 2 == 0 for vector in span)
    )


@lru_cache(maxsize=None)
def tail_gauge_space(a, c, e):
    s = gf2_canonical_basis(
        (
            *gf2_tensor_subspace(U, (c,), 2),
            *gf2_tensor_subspace((a,), V, 2),
        )
    )
    # Tail functionals on R0 are represented by (U tensor V)/E.
    return s, len(gf2_intersection_basis(e, s))


@lru_cache(maxsize=None)
def actual_kernel(r0, e, tail_representative):
    # A quotient-dual tensor t represents the functional r |-> <t,r>.
    return gf2_canonical_basis(
        relation
        for relation in gf2_span(r0)
        if (relation & tail_representative).bit_count() % 2 == 0
    )


@lru_cache(maxsize=None)
def top_tests(k0, r1):
    lx0 = gf2_full_left_factor_space(gf2_span(k0), 3, 2)
    ry0 = gf2_full_right_factor_space(gf2_span(k0), 3, 2)
    ly1 = gf2_full_left_factor_space(gf2_span(r1), 2, 3)
    rx1 = gf2_full_right_factor_space(gf2_span(r1), 2, 3)
    # The candidate R0 relation can carry a quartic tail; J^5=0 makes
    # tests one and three tail-valid on the full graded R0.
    return (
        ly1,
        gf2_intersection_basis(
            r1,
            gf2_tensor_subspace(V, lx0, 3),
        ),
        rx1,
        gf2_intersection_basis(
            r1,
            gf2_tensor_subspace(ry0, U, 3),
        ),
    )


@lru_cache(maxsize=None)
def canonical_tail_representatives(e, s):
    whole = gf2_canonical_basis((*e, *s))
    quotient_representatives = {}
    for value in range(1 << 6):
        coset = min(value ^ shift for shift in gf2_span(whole))
        quotient_representatives.setdefault(coset, value)
    return tuple(sorted(quotient_representatives))


def main():
    counts = Counter()
    top_counts = Counter()
    ef_seen = set()
    raw_flags = 0
    ef_pairs = 0
    for a in U_NONZERO:
        for u in U_NONZERO:
            for b in V_NONZERO:
                for c in V_NONZERO:
                    uc = tensor((u, 3), (c, 2))
                    ab = tensor((a, 3), (b, 2))
                    d = gf2_canonical_basis((uc, ab))
                    e_choices = (
                        (d,)
                        if len(d) == 2
                        else (
                            tuple(
                                e
                                for e in UV_PLANES
                                if uc in gf2_span(e)
                            ),
                        )
                    )
                    # Flatten the two tuple shapes above.
                    if len(d) == 2:
                        e_iter = (d,)
                    else:
                        e_iter = e_choices[0]
                    bu = tensor((b, 2), (u, 3))
                    abu = tensor((a, 3), (b, 2), (u, 3))
                    for e in e_iter:
                        s, residual_dimension = tail_gauge_space(a, c, e)
                        branch = (
                            a == u,
                            b == c,
                            len(gf2_intersection_basis(e, s)),
                        )
                        r0 = annihilator(e, 6)
                        tail_representatives = canonical_tail_representatives(e, s)
                        assert len(tail_representatives) == 1 << residual_dimension
                        for f in f_choices(bu):
                            t_space = universal_cubic(e, f)
                            if len(t_space) < 4:
                                continue
                            choices = p_choices(t_space, abu)
                            if not choices:
                                continue
                            ef_pairs += 1
                            flag_weight = len(choices)
                            raw_flags += flag_weight
                            counts[
                                (
                                    branch,
                                    len(t_space),
                                    residual_dimension,
                                )
                            ] += flag_weight
                            r1 = annihilator(f, 6)
                            for tail in tail_representatives:
                                fires = False
                                for shift in gf2_span(s):
                                    k0 = actual_kernel(r0, e, tail ^ shift)
                                    tests = top_tests(k0, r1)
                                    # Tests one and three require an actual
                                    # intersection with R0, not merely a
                                    # nonzero full-factor space.
                                    test1 = gf2_intersection_basis(
                                        r0,
                                        gf2_tensor_subspace(U, tests[0], 2),
                                    )
                                    test3 = gf2_intersection_basis(
                                        r0,
                                        gf2_tensor_subspace(tests[2], V, 2),
                                    )
                                    if test1 or tests[1] or test3 or tests[3]:
                                        fires = True
                                        break
                                top_counts[
                                    (
                                        branch,
                                        residual_dimension,
                                        tail == 0,
                                        fires,
                                    )
                                ] += flag_weight
                            ef_seen.add((e, f, a, u, b, c))

    print(
        json.dumps(
            {
                "pure_q_raw_flag_count": raw_flags,
                "parameterized_ef_incidence_count": ef_pairs,
                "unique_ef_core_count": len(ef_seen),
                "flag_count_distribution": [
                    {
                        "branch_a_eq_u_b_eq_c_intersection": list(key[0]),
                        "universal_cubic_dimension": key[1],
                        "tail_gauge_quotient_dimension": key[2],
                        "flag_count": value,
                    }
                    for key, value in sorted(counts.items())
                ],
                "top_test_weighted_distribution": [
                    {
                        "branch_a_eq_u_b_eq_c_intersection": list(key[0]),
                        "tail_gauge_quotient_dimension": key[1],
                        "tail_zero": key[2],
                        "some_exact_top_test_fires": key[3],
                        "flag_tail_count": value,
                    }
                    for key, value in sorted(top_counts.items())
                ],
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
