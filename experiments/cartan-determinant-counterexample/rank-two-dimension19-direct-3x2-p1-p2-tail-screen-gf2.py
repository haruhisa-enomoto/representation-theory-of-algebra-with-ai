#!/usr/bin/env python3
"""Check the four exact quadratic self-syzygy tests on selected P1/P2 flags."""

from __future__ import annotations

import importlib.util
import json
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "tail_audit",
    HERE / "rank-two-dimension19-direct-3x2-p1-p2-tail-gauge-gf2.py",
)
AUDIT = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(AUDIT)

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    equation_rref,
    gf2_canonical_basis,
    gf2_full_left_factor_space,
    gf2_full_right_factor_space,
    gf2_intersection_basis,
    gf2_minimal_bipartite_relation_layers,
    gf2_primal_representatives_dual_to,
    gf2_span,
    gf2_tensor_subspace,
    positive_integral_weight,
)


def gauge_structure(signature):
    truncated = (*signature, ((), ()))
    minimal = gf2_minimal_bipartite_relation_layers(
        truncated[:3],
        AUDIT.ARROWS,
    )
    slots = AUDIT.tail_slots(truncated, minimal)
    columns = []
    for arrow_start in (0, 1):
        quotient_lifts = gf2_primal_representatives_dual_to(
            truncated[2][arrow_start],
            len(bipartite_words(AUDIT.ARROWS, arrow_start, 3)),
        )
        for arrow_index in range(AUDIT.ARROWS[arrow_start]):
            for lift in quotient_lifts:
                column = 0
                for slot_index, slot in enumerate(slots):
                    variation = AUDIT.substitute_arrow(
                        slot["relation"],
                        relation_start=slot["start"],
                        relation_degree=slot["degree"],
                        arrow_start=arrow_start,
                        arrow_index=arrow_index,
                        lift=lift,
                        lift_degree=3,
                    )
                    dual = truncated[slot["target_degree"] - 1][slot["start"]]
                    if AUDIT.dot(
                        dual[slot["target_index"]],
                        variation,
                    ):
                        column |= 1 << slot_index
                columns.append(column)
    return minimal, slots, gf2_canonical_basis(columns)


def actual_quadratic_kernel(minimal, slots, tail_bits, start):
    relations = minimal[1][start]
    target_dimension = 1 if start == 0 else 2
    columns = [0] * len(relations)
    for slot_index, slot in enumerate(slots):
        if slot["degree"] != 2 or slot["start"] != start:
            continue
        if tail_bits >> slot_index & 1:
            columns[slot["relation_index"]] ^= 1 << slot["target_index"]
    actual = []
    for coefficients in range(1 << len(relations)):
        tail = 0
        relation = 0
        for index, leading in enumerate(relations):
            if coefficients >> index & 1:
                tail ^= columns[index]
                relation ^= leading
        if tail == 0:
            actual.append(relation)
    assert all(column < 1 << target_dimension for column in columns)
    return gf2_canonical_basis(actual)


def top_test_fires(minimal, slots, tail_bits):
    r0 = actual_quadratic_kernel(minimal, slots, tail_bits, 0)
    r1 = actual_quadratic_kernel(minimal, slots, tail_bits, 1)
    lx0 = gf2_full_left_factor_space(gf2_span(r0), 3, 2)
    ry0 = gf2_full_right_factor_space(gf2_span(r0), 3, 2)
    ly1 = gf2_full_left_factor_space(gf2_span(r1), 2, 3)
    rx1 = gf2_full_right_factor_space(gf2_span(r1), 2, 3)
    tests = (
        gf2_intersection_basis(
            r0,
            gf2_tensor_subspace(AUDIT.U, ly1, 2),
        ),
        gf2_intersection_basis(
            r1,
            gf2_tensor_subspace(AUDIT.V, lx0, 3),
        ),
        gf2_intersection_basis(
            r0,
            gf2_tensor_subspace(rx1, AUDIT.V, 2),
        ),
        gf2_intersection_basis(
            r1,
            gf2_tensor_subspace(ry0, AUDIT.U, 3),
        ),
    )
    return tuple(len(test) for test in tests)


def arrow_count_vector(start, word):
    counts = [0] * sum(AUDIT.ARROWS)
    vertex = start
    for index in word:
        coordinate = index if vertex == 0 else AUDIT.ARROWS[0] + index
        counts[coordinate] += 1
        vertex = 1 - vertex
    return tuple(counts)


@lru_cache(maxsize=None)
def relation_support(start, degree, bits):
    return tuple(
        sorted(
            arrow_count_vector(start, word)
            for index, word in enumerate(
                bipartite_words(AUDIT.ARROWS, start, degree)
            )
            if bits >> index & 1
        )
    )


def necessary_positive_weight(minimal, slots, tail_bits):
    additions = {}
    for slot_index, slot in enumerate(slots):
        if not tail_bits >> slot_index & 1:
            continue
        key = (slot["degree"], slot["start"], slot["relation_index"])
        additions.setdefault(key, []).append(
            (slot["target_degree"], slot["target_representative"])
        )
    support_pattern = []
    for degree in (2, 3):
        for start in (0, 1):
            for relation_index, leading in enumerate(minimal[degree - 1][start]):
                support = list(relation_support(start, degree, leading))
                for target_degree, target in additions.get(
                    (degree, start, relation_index),
                    (),
                ):
                    support.extend(
                        relation_support(start, target_degree, target)
                    )
                if len(support) >= 2:
                    support_pattern.append(tuple(sorted(support)))
    rref = equation_rref(tuple(sorted(support_pattern)), sum(AUDIT.ARROWS))
    return positive_integral_weight(rref, sum(AUDIT.ARROWS))


def orbit_screen(name, signature):
    minimal, slots, gauge_basis = gauge_structure(signature)
    translations = gf2_span(gauge_basis)
    seen = set()
    coset_counts = {
        "some_gauge_fires": 0,
        "no_gauge_fires_some_partial_positive_weight": 0,
        "no_gauge_fires_no_partial_positive_weight": 0,
    }
    examples = {}
    for tail in range(1 << len(slots)):
        representative = min(tail ^ translation for translation in translations)
        if representative in seen:
            continue
        seen.add(representative)
        outcomes = {
            top_test_fires(minimal, slots, representative ^ translation)
            for translation in translations
        }
        if any(any(test) for test in outcomes):
            category = "some_gauge_fires"
        else:
            weights = {
                necessary_positive_weight(
                    minimal,
                    slots,
                    representative ^ translation,
                )
                for translation in translations
            }
            category = (
                "no_gauge_fires_some_partial_positive_weight"
                if any(weight is not None for weight in weights)
                else "no_gauge_fires_no_partial_positive_weight"
            )
        coset_counts[category] += 1
        examples.setdefault(
            category,
            {
                "tail_representative": representative,
                "test_dimension_vectors": sorted(outcomes),
                "partial_positive_weights": (
                    sorted(weight for weight in weights if weight is not None)
                    if not category == "some_gauge_fires"
                    else None
                ),
            },
        )
    return {
        "name": name,
        "tail_dimension": len(slots),
        "gauge_rank": len(gauge_basis),
        "coset_count": len(seen),
        "coset_counts": coset_counts,
        "examples": examples,
    }


def selected_flags():
    b = 1
    u = 1
    v = 2
    w = 4
    c = 2
    l_plane = gf2_canonical_basis((u, v))
    e_aligned = AUDIT.gf2_tensor_subspace(l_plane, (b,), 2)
    e_nonaligned = gf2_canonical_basis(
        (
            AUDIT.tensor((u, 3), (b, 2)),
            AUDIT.tensor((w, 3), (c, 2)),
        )
    )
    p1_aligned = AUDIT.signature_p1(b, l_plane, u, e_aligned)
    p1_nonaligned = AUDIT.signature_p1(b, l_plane, u, e_nonaligned)

    q = AUDIT.tensor((b, 2), (u, 3), (b, 2))
    _ = q
    ub = AUDIT.tensor((u, 3), (b, 2))
    forced_u = AUDIT.gf2_tensor_subspace((ub,), l_plane, 3)

    # P2, a != u: the forced core is already the unique three-plane.
    a = v
    p_distinct = gf2_canonical_basis(
        (
            *forced_u,
            AUDIT.tensor((a, 3), (b, 2), (u, 3)),
        )
    )
    p2_distinct_n_u = AUDIT.signature_p2(
        b, l_plane, u, l_plane, a, p_distinct, u
    )
    p2_distinct_n_a = AUDIT.signature_p2(
        b, l_plane, u, l_plane, a, p_distinct, a
    )
    p2_distinct_n_third = AUDIT.signature_p2(
        b, l_plane, u, l_plane, a, p_distinct, u ^ a
    )

    e0_transverse = gf2_canonical_basis((u, w))
    a_transverse = w
    p_transverse = gf2_canonical_basis(
        (
            *forced_u,
            AUDIT.tensor(
                (a_transverse, 3), (b, 2), (u, 3)
            ),
        )
    )
    p2_distinct_transverse_n_u = AUDIT.signature_p2(
        b,
        l_plane,
        u,
        e0_transverse,
        a_transverse,
        p_transverse,
        u,
    )
    p2_distinct_transverse_n_v = AUDIT.signature_p2(
        b,
        l_plane,
        u,
        e0_transverse,
        a_transverse,
        p_transverse,
        v,
    )
    p2_distinct_transverse_n_third = AUDIT.signature_p2(
        b,
        l_plane,
        u,
        e0_transverse,
        a_transverse,
        p_transverse,
        u ^ v,
    )

    # P2, a=u: choose the extra cubic line S=kv, and compare N=S and N=ku.
    extra = AUDIT.tensor((v, 3), (b, 2), (v, 3))
    p_equal = gf2_canonical_basis((*forced_u, extra))
    p2_equal_n_s = AUDIT.signature_p2(
        b, l_plane, u, l_plane, u, p_equal, v
    )
    p2_equal_n_not_s = AUDIT.signature_p2(
        b, l_plane, u, l_plane, u, p_equal, u
    )
    return (
        ("P1 nonaligned E", p1_nonaligned),
        ("P1 aligned E", p1_aligned),
        ("P2 E0=L, a!=u, N=u", p2_distinct_n_u),
        ("P2 E0=L, a!=u, N=a", p2_distinct_n_a),
        ("P2 E0=L, a!=u, N=third", p2_distinct_n_third),
        (
            "P2 E0!=L, a!=u, N=u",
            p2_distinct_transverse_n_u,
        ),
        (
            "P2 E0!=L, a!=u, N!=u",
            p2_distinct_transverse_n_v,
        ),
        (
            "P2 E0!=L, a!=u, N=third",
            p2_distinct_transverse_n_third,
        ),
        ("P2 a=u, N=S", p2_equal_n_s),
        ("P2 a=u, N!=S", p2_equal_n_not_s),
    )


def main():
    rows = [
        orbit_screen(name, signature)
        for name, signature in selected_flags()
    ]
    distinct_rows = [row for row in rows if "a!=u" in row["name"]]
    assert len(distinct_rows) == 6
    assert all(row["tail_dimension"] == 13 for row in distinct_rows)
    assert all(row["gauge_rank"] == 5 for row in distinct_rows)
    assert sum(
        row["coset_counts"]["some_gauge_fires"] for row in distinct_rows
    ) == 888
    assert sum(
        row["coset_counts"][
            "no_gauge_fires_some_partial_positive_weight"
        ]
        for row in distinct_rows
    ) == 648
    assert sum(
        row["coset_counts"]["no_gauge_fires_no_partial_positive_weight"]
        for row in distinct_rows
    ) == 0
    print(
        json.dumps(
            rows,
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
