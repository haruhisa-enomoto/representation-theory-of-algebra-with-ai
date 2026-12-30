#!/usr/bin/env python3
"""Small exact GF(2) audit of the rigid direct-(3,2) P1/P2 tail boxes."""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_canonical_basis,
    gf2_intersection_basis,
    gf2_minimal_bipartite_relation_layers,
    gf2_primal_representatives_dual_to,
    gf2_span,
    gf2_standard_basis,
    gf2_subspaces,
    gf2_tensor,
    gf2_tensor_subspace,
)


ARROWS = (3, 2)
U = gf2_standard_basis(3)
V = gf2_standard_basis(2)
U_PLANES = gf2_subspaces(3, 2)


def tensor(*factors: tuple[int, int] | int) -> int:
    """Tensor vectors supplied as ``(value, dimension)`` pairs."""

    values = tuple(factors)
    answer, _dimension = values[0]
    for value, dimension in values[1:]:
        answer = gf2_tensor(answer, value, dimension)
    return answer


def span_nonzero(basis):
    return tuple(sorted(gf2_span(basis) - {0}))


def planes_containing(vector: int, ambient_dimension: int):
    return tuple(
        plane
        for plane in gf2_subspaces(ambient_dimension, 2)
        if vector in gf2_span(plane)
    )


def dot(left: int, right: int) -> int:
    return (left & right).bit_count() & 1


def substitute_arrow(
    relation: int,
    *,
    relation_start: int,
    relation_degree: int,
    arrow_start: int,
    arrow_index: int,
    lift: int,
    lift_degree: int,
) -> int:
    old_words = bipartite_words(ARROWS, relation_start, relation_degree)
    lift_words = bipartite_words(ARROWS, arrow_start, lift_degree)
    target_degree = relation_degree + lift_degree - 1
    target_words = bipartite_words(ARROWS, relation_start, target_degree)
    target_index = {word: index for index, word in enumerate(target_words)}
    answer = 0
    for relation_word_index, word in enumerate(old_words):
        if not relation >> relation_word_index & 1:
            continue
        vertex = relation_start
        for position, local_arrow in enumerate(word):
            if vertex == arrow_start and local_arrow == arrow_index:
                for lift_word_index, lift_word in enumerate(lift_words):
                    if lift >> lift_word_index & 1:
                        changed = word[:position] + lift_word + word[position + 1 :]
                        answer ^= 1 << target_index[changed]
            vertex = 1 - vertex
    return answer


def tail_slots(signature, minimal):
    slots = []
    for degree in (2, 3):
        for start in (0, 1):
            for relation_index, relation in enumerate(minimal[degree - 1][start]):
                target_degree = degree + 2
                dual = signature[target_degree - 1][start]
                primal = gf2_primal_representatives_dual_to(
                    dual,
                    len(bipartite_words(ARROWS, start, target_degree)),
                )
                for target_index, representative in enumerate(primal):
                    slots.append(
                        {
                            "degree": degree,
                            "start": start,
                            "relation_index": relation_index,
                            "relation": relation,
                            "target_degree": target_degree,
                            "target_index": target_index,
                            "target_representative": representative,
                        }
                    )
    return slots


def gauge_data(signature):
    truncated = (*signature, ((), ()))
    # Only degrees two and three can carry a nonzero higher tail here.
    # Avoid constructing the much larger irrelevant degree-four-to-six
    # relation spaces.
    minimal = gf2_minimal_bipartite_relation_layers(
        truncated[:3],
        ARROWS,
    )
    slots = tail_slots(truncated, minimal)
    columns = []
    parameter_blocks = Counter()
    for arrow_start in (0, 1):
        quotient_lifts = gf2_primal_representatives_dual_to(
            truncated[2][arrow_start],
            len(bipartite_words(ARROWS, arrow_start, 3)),
        )
        for arrow_index in range(ARROWS[arrow_start]):
            for lift_index, lift in enumerate(quotient_lifts):
                column = 0
                for slot_index, slot in enumerate(slots):
                    variation = substitute_arrow(
                        slot["relation"],
                        relation_start=slot["start"],
                        relation_degree=slot["degree"],
                        arrow_start=arrow_start,
                        arrow_index=arrow_index,
                        lift=lift,
                        lift_degree=3,
                    )
                    dual = truncated[slot["target_degree"] - 1][slot["start"]]
                    if dot(dual[slot["target_index"]], variation):
                        column |= 1 << slot_index
                columns.append(column)
                if column:
                    parameter_blocks[(arrow_start, lift_index)] += 1

    gauge_basis = gf2_canonical_basis(columns)
    quadratic_mask = sum(
        1 << index for index, slot in enumerate(slots) if slot["degree"] == 2
    )
    cubic_mask = sum(
        1 << index for index, slot in enumerate(slots) if slot["degree"] == 3
    )
    quadratic_rank = len(
        gf2_canonical_basis(column & quadratic_mask for column in columns)
    )
    cubic_rank = len(
        gf2_canonical_basis(column & cubic_mask for column in columns)
    )
    return {
        "minimal_dims": tuple(
            (len(layer[0]), len(layer[1])) for layer in minimal
        ),
        "tail_dims": (
            sum(slot["degree"] == 2 for slot in slots),
            sum(slot["degree"] == 3 for slot in slots),
        ),
        "gauge_rank": len(gauge_basis),
        "quadratic_gauge_rank": quadratic_rank,
        "cubic_gauge_rank": cubic_rank,
        "gauge_quotient_dim": len(slots) - len(gauge_basis),
        "nonzero_parameter_blocks": tuple(sorted(parameter_blocks.items())),
    }


def signature_p1(b, l_plane, u, e_plane):
    ub = tensor((u, 3), (b, 2))
    q = tensor((b, 2), (u, 3), (b, 2))
    f = gf2_tensor_subspace((b,), l_plane, 3)
    p = gf2_tensor_subspace((ub,), l_plane, 3)
    w0 = (tensor((u, 3), (b, 2), (u, 3), (b, 2)),)
    w1 = gf2_tensor_subspace((q,), l_plane, 3)
    z0 = gf2_tensor_subspace(w0, l_plane, 3)
    return (
        (U, V),
        (e_plane, f),
        (p, (q,)),
        (w0, w1),
        (z0, ()),
    )


def signature_p2(b, l_plane, u, e0, a, p, n):
    e = gf2_tensor_subspace(e0, (b,), 2)
    q = tensor((b, 2), (u, 3), (b, 2))
    f = gf2_tensor_subspace((b,), l_plane, 3)
    w0 = (tensor((a, 3), (b, 2), (u, 3), (b, 2)),)
    w1 = gf2_tensor_subspace((q,), l_plane, 3)
    z0 = (tensor((a, 3), (b, 2), (u, 3), (b, 2), (n, 3)),)
    return (
        (U, V),
        (e, f),
        (p, (q,)),
        (w0, w1),
        (z0, ()),
    )


def enumerate_p1():
    summary = Counter()
    examples = {}
    count = 0
    for b in span_nonzero(V):
        for l_plane in U_PLANES:
            for u in span_nonzero(l_plane):
                ub = tensor((u, 3), (b, 2))
                for e_plane in planes_containing(ub, 6):
                    e0 = tuple(
                        x
                        for x in span_nonzero(U)
                        if tensor((x, 3), (b, 2)) in gf2_span(e_plane)
                    )
                    e0_basis = gf2_canonical_basis(e0)
                    l_tensor_v = gf2_tensor_subspace(l_plane, V, 2)
                    e_l_dim = len(gf2_intersection_basis(e_plane, l_tensor_v))
                    label = (len(e0_basis), e_l_dim)
                    data = gauge_data(signature_p1(b, l_plane, u, e_plane))
                    key = (label, json.dumps(data, sort_keys=True))
                    summary[key] += 1
                    examples.setdefault(key, (b, l_plane, u, e_plane))
                    count += 1
    return count, summary, examples


def enumerate_p2():
    summary = Counter()
    examples = {}
    count = 0
    for b in span_nonzero(V):
        for l_plane in U_PLANES:
            for u in span_nonzero(l_plane):
                for e0 in U_PLANES:
                    if u not in gf2_span(e0):
                        continue
                    ambient = gf2_tensor_subspace(
                        gf2_tensor_subspace(e0, (b,), 2),
                        l_plane,
                        3,
                    )
                    forced_u = gf2_tensor_subspace(
                        (tensor((u, 3), (b, 2)),),
                        l_plane,
                        3,
                    )
                    for a in span_nonzero(e0):
                        forced_a = (
                            tensor((a, 3), (b, 2), (u, 3)),
                        )
                        forced = gf2_canonical_basis((*forced_u, *forced_a))
                        # Enumerate three-planes in the represented four-space
                        # through the forced core directly from ambient vectors.
                        p_choices_set = set()
                        for v in gf2_span(ambient):
                            candidate = gf2_canonical_basis((*forced, v))
                            if len(candidate) == 3:
                                p_choices_set.add(candidate)
                        p_choices = tuple(sorted(p_choices_set))
                        for p in p_choices:
                            extra_line = None
                            if a == u:
                                outside = next(
                                    value
                                    for value in span_nonzero(e0)
                                    if value not in gf2_span((u,))
                                )
                                extra_line = next(
                                    value
                                    for value in span_nonzero(l_plane)
                                    if tensor(
                                        (outside, 3), (b, 2), (value, 3)
                                    )
                                    in gf2_span(p)
                                )
                            for n in span_nonzero(l_plane):
                                label = (
                                    e0 == l_plane,
                                    a == u,
                                    n == u,
                                    a == n,
                                    (
                                        n == extra_line
                                        if extra_line is not None
                                        else None
                                    ),
                                )
                                data = gauge_data(
                                    signature_p2(
                                        b, l_plane, u, e0, a, p, n
                                    )
                                )
                                key = (label, json.dumps(data, sort_keys=True))
                                summary[key] += 1
                                examples.setdefault(
                                    key, (b, l_plane, u, e0, a, p, n)
                                )
                                count += 1
    return count, summary, examples


def serialize(counter, examples):
    rows = []
    for (label, encoded), multiplicity in sorted(
        counter.items(), key=lambda item: (item[0][0], item[0][1])
    ):
        rows.append(
            {
                "label": label,
                "multiplicity": multiplicity,
                "data": json.loads(encoded),
                "example": examples[(label, encoded)],
            }
        )
    return rows


def main():
    p1_count, p1_summary, p1_examples = enumerate_p1()
    p2_count, p2_summary, p2_examples = enumerate_p2()
    assert p1_count == 1953
    assert p2_count == 2835
    print(
        json.dumps(
            {
                "p1_raw_flags": p1_count,
                "p1_rows": serialize(p1_summary, p1_examples),
                "p2_raw_flags": p2_count,
                "p2_rows": serialize(p2_summary, p2_examples),
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
