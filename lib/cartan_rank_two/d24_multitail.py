"""Exact multi-jump tail helpers for the binary dimension-24 frontier.

The maintained one-jump filtered API records tails from degree ``d`` to
``d+2``.  Longer Loewy profiles also require the same minimal relation to
carry independent reduced tails in degrees ``d+4``, ``d+6``, and so on.
This module supplies the shared exact cover, truncated-ideal, structural, and
QPA boundaries used by the `(2,2)`-arrow dimension-24 workflow.

The cover deliberately keeps redundant filtered presentations so that no
algebra is omitted.  Filtered changes of arrows and relations may be
quotiented later.  QPA remains the algebra and module engine at the
verification boundary.
"""

from __future__ import annotations

import collections
from dataclasses import dataclass
from functools import lru_cache

import qpa

from .flags import bipartite_words, gf2_primal_representatives_dual_to
from .gf2 import (
    gf2_canonical_basis,
    gf2_full_left_factor_space,
    gf2_full_right_factor_space,
    gf2_image_basis,
    gf2_intersection_basis,
    gf2_span,
    gf2_tensor_endomorphism_columns,
    gf2_tensor_subspace,
)
from .gradings import (
    equation_rref,
    positive_integral_weight,
    saorin_guard_sequence,
)
from .qpa import gf2_bipartite_qpa_quotient


ARROWS = (2, 2)
ARROW_NAMES = (("a", "b"), ("c", "d"))
TARGET_DIMENSION = 24
TARGET_CARTAN = ((5, 6), (6, 7))
GROUP_ORDER = 36
D24_PROFILES = {
    "P4": {
        "label": "D24-S04-(2,2)-P4",
        "layers": [
            [2, 2],
            [1, 2],
            [1, 2],
            [1, 2],
            [1, 1],
            [1, 1],
            [1, 1],
            [1, 1],
            [1, 0],
        ],
        "raw_flags": 9,
        "one_jump_cover": 32,
        "loewy_length": 10,
    },
    "P14": {
        "label": "D24-S04-(2,2)-P14",
        "layers": [
            [2, 2],
            [1, 4],
            [2, 2],
            [1, 1],
            [1, 1],
            [1, 1],
            [1, 1],
            [1, 0],
        ],
        "raw_flags": 9,
        "one_jump_cover": 2,
        "loewy_length": 9,
    },
}


@dataclass(frozen=True)
class MultiTailSlot:
    """One reduced tail coordinate for a minimal homogeneous relation."""

    degree: int
    start: int
    relation_index: int
    relation: int
    target_degree: int
    target_index: int
    target_representative: int


def deserialize_signature(serialized):
    return tuple(
        (
            tuple(int(value) for value in layer["h0_basis"]),
            tuple(int(value) for value in layer["h1_basis"]),
        )
        for layer in serialized
    )


def serialize_signature(signature):
    return [
        {
            "h0_basis": list(layer[0]),
            "h1_basis": list(layer[1]),
        }
        for layer in signature
    ]


def all_same_parity_tail_slots(signature, minimal):
    """Return every reduced tail coordinate in degrees ``d+2,d+4,...``."""

    slots = []
    for degree in range(2, len(minimal) + 1):
        for target_degree in range(degree + 2, len(signature) + 1, 2):
            for start in (0, 1):
                dual = signature[target_degree - 1][start]
                primal = gf2_primal_representatives_dual_to(
                    dual,
                    len(bipartite_words(ARROWS, start, target_degree)),
                )
                for relation_index, relation in enumerate(
                    minimal[degree - 1][start]
                ):
                    for target_index, representative in enumerate(primal):
                        slots.append(
                            MultiTailSlot(
                                degree=degree,
                                start=start,
                                relation_index=relation_index,
                                relation=relation,
                                target_degree=target_degree,
                                target_index=target_index,
                                target_representative=representative,
                            )
                        )
    return tuple(slots)


def filtered_relation_components(minimal, slots, tail):
    if tail < 0 or tail >= 1 << len(slots):
        raise ValueError("the tail vector lies outside its coordinate space")
    by_relation = {}
    for slot_index, slot in enumerate(slots):
        if not tail >> slot_index & 1:
            continue
        key = (slot.degree, slot.start, slot.relation_index)
        targets = by_relation.setdefault(key, {})
        target_key = (slot.target_degree, slot.start)
        targets[target_key] = (
            targets.get(target_key, 0) ^ slot.target_representative
        )

    relations = []
    for degree in range(2, len(minimal) + 1):
        for start in (0, 1):
            for relation_index, leading in enumerate(
                minimal[degree - 1][start]
            ):
                components = [(start, degree, int(leading))]
                for (target_degree, target_start), bits in sorted(
                    by_relation.get(
                        (degree, start, relation_index),
                        {},
                    ).items()
                ):
                    if target_start != start:
                        raise RuntimeError("a tail changed its source")
                    if bits:
                        components.append((start, target_degree, bits))
                relations.append(tuple(components))
    return tuple(relations)


@lru_cache(maxsize=None)
def block_offsets(max_degree):
    offsets = {}
    cursor = 0
    for degree in range(2, max_degree + 1):
        for start in (0, 1):
            width = len(bipartite_words(ARROWS, start, degree))
            offsets[(degree, start)] = (cursor, width)
            cursor += width
    return offsets, cursor


def embed(max_degree, degree, start, bits):
    offset, width = block_offsets(max_degree)[0][(degree, start)]
    if bits < 0 or bits >= 1 << width:
        raise ValueError("path vector lies outside its block")
    return bits << offset


@lru_cache(maxsize=None)
def word_index(start, degree):
    return {
        word: index
        for index, word in enumerate(bipartite_words(ARROWS, start, degree))
    }


def multiply_block(bits, start, degree, left_word, right_word):
    old_words = bipartite_words(ARROWS, start, degree)
    new_start = (start - len(left_word)) % 2
    new_degree = degree + len(left_word) + len(right_word)
    lookup = word_index(new_start, new_degree)
    answer = 0
    for index, word in enumerate(old_words):
        if bits >> index & 1:
            answer ^= 1 << lookup[left_word + word + right_word]
    return new_start, new_degree, answer


@lru_cache(maxsize=None)
def multiplier_words(relation_start, relation_degree, max_degree):
    relation_end = (relation_start + relation_degree) % 2
    rows = []
    for added in range(max_degree - relation_degree + 1):
        for left_degree in range(added + 1):
            right_degree = added - left_degree
            left_start = (relation_start - left_degree) % 2
            for left_word in bipartite_words(
                ARROWS,
                left_start,
                left_degree,
            ):
                for right_word in bipartite_words(
                    ARROWS,
                    relation_end,
                    right_degree,
                ):
                    rows.append((left_word, right_word))
    return tuple(rows)


def row_templates(minimal, slots, max_degree):
    local_slots = collections.defaultdict(list)
    for slot_index, slot in enumerate(slots):
        local_slots[
            (slot.degree, slot.start, slot.relation_index)
        ].append((slot_index, slot))

    templates = []
    for degree in range(2, len(minimal) + 1):
        for start in (0, 1):
            for relation_index, leading in enumerate(
                minimal[degree - 1][start]
            ):
                relation_slots = local_slots.get(
                    (degree, start, relation_index),
                    (),
                )
                for left_word, right_word in multiplier_words(
                    start,
                    degree,
                    max_degree,
                ):
                    new_start, new_degree, base = multiply_block(
                        leading,
                        start,
                        degree,
                        left_word,
                        right_word,
                    )
                    base = embed(max_degree, new_degree, new_start, base)
                    effects = []
                    for slot_index, slot in relation_slots:
                        target_degree = (
                            slot.target_degree
                            + len(left_word)
                            + len(right_word)
                        )
                        if target_degree > max_degree:
                            continue
                        (
                            target_start,
                            checked_degree,
                            effect,
                        ) = multiply_block(
                            slot.target_representative,
                            start,
                            slot.target_degree,
                            left_word,
                            right_word,
                        )
                        if checked_degree != target_degree:
                            raise RuntimeError("tail-product degree changed")
                        effects.append(
                            (
                                slot_index,
                                embed(
                                    max_degree,
                                    target_degree,
                                    target_start,
                                    effect,
                                ),
                            )
                        )
                    templates.append((base, tuple(effects)))
    return tuple(templates)


def fast_rank(vectors):
    pivots = {}
    for vector in vectors:
        value = vector
        while value:
            pivot = value.bit_length() - 1
            row = pivots.get(pivot)
            if row is None:
                pivots[pivot] = value
                break
            value ^= row
    return len(pivots)


def truncated_dimension(templates, tail, max_degree):
    def evaluated_rows():
        for base, effects in templates:
            row = base
            for slot_index, effect in effects:
                if tail >> slot_index & 1:
                    row ^= effect
            yield row

    ideal_rank = fast_rank(evaluated_rows())
    ambient = block_offsets(max_degree)[1]
    return 2 + sum(ARROWS) + ambient - ideal_rank


def actual_quadratic_kernels(minimal, slots, tail):
    answer = []
    for start in (0, 1):
        relations = minimal[1][start]
        coordinates = sorted(
            {
                (slot.target_degree, slot.target_index)
                for slot in slots
                if slot.degree == 2 and slot.start == start
            }
        )
        coordinate_index = {
            coordinate: index for index, coordinate in enumerate(coordinates)
        }
        columns = [0] * len(relations)
        for slot_index, slot in enumerate(slots):
            if (
                slot.degree == 2
                and slot.start == start
                and tail >> slot_index & 1
            ):
                columns[slot.relation_index] ^= 1 << coordinate_index[
                    (slot.target_degree, slot.target_index)
                ]
        actual = []
        for coefficients in range(1 << len(relations)):
            target = 0
            leading = 0
            for relation_index, relation in enumerate(relations):
                if coefficients >> relation_index & 1:
                    target ^= columns[relation_index]
                    leading ^= relation
            if target == 0:
                actual.append(leading)
        answer.append(gf2_canonical_basis(actual))
    return tuple(answer)


def top_dimensions(minimal, slots, tail):
    r0, r1 = actual_quadratic_kernels(minimal, slots, tail)
    forward, backward = ARROWS
    left0 = gf2_full_left_factor_space(
        gf2_span(r0),
        forward,
        backward,
    )
    right0 = gf2_full_right_factor_space(
        gf2_span(r0),
        forward,
        backward,
    )
    left1 = gf2_full_left_factor_space(
        gf2_span(r1),
        backward,
        forward,
    )
    right1 = gf2_full_right_factor_space(
        gf2_span(r1),
        backward,
        forward,
    )
    standard = (1, 2)
    tests = (
        gf2_intersection_basis(
            r0,
            gf2_tensor_subspace(standard, left1, backward),
        ),
        gf2_intersection_basis(
            r1,
            gf2_tensor_subspace(standard, left0, forward),
        ),
        gf2_intersection_basis(
            r0,
            gf2_tensor_subspace(right1, standard, backward),
        ),
        gf2_intersection_basis(
            r1,
            gf2_tensor_subspace(right0, standard, forward),
        ),
    )
    return tuple(len(test) for test in tests)


def arrow_count_vector(start, word):
    counts = [0, 0, 0, 0]
    vertex = start
    for arrow_index in word:
        counts[2 * vertex + arrow_index] += 1
        vertex = 1 - vertex
    return tuple(counts)


def support_pattern(relations):
    supports = []
    for relation in relations:
        support = []
        for start, degree, bits in relation:
            words = bipartite_words(ARROWS, start, degree)
            support.extend(
                arrow_count_vector(start, word)
                for index, word in enumerate(words)
                if bits >> index & 1
            )
        if len(support) >= 2:
            supports.append(tuple(sorted(support)))
    return tuple(sorted(supports))


def rational_json(value):
    return int(value) if value.q == 1 else f"{value.p}/{value.q}"


def classify(minimal, slots, tail):
    tests = top_dimensions(minimal, slots, tail)
    side_mask = sum(
        (dimension != 0) << index
        for index, dimension in enumerate(tests)
    )
    if side_mask:
        return (
            "quadratic_top_socle",
            {
                "tail": tail,
                "top_test_dimensions": list(tests),
                "top_side_mask": side_mask,
            },
        )

    relations = filtered_relation_components(minimal, slots, tail)
    support = support_pattern(relations)
    rref = equation_rref(support, 4)
    weight = positive_integral_weight(rref, 4)
    if weight is not None:
        return (
            "path_length_graded" if tail == 0 else "positive_weight",
            {
                "tail": tail,
                "positive_integral_weight": list(weight),
                "equation_rref": [
                    [rational_json(value) for value in row] for row in rref
                ],
            },
        )
    guard = saorin_guard_sequence(support, 4)
    if guard is not None:
        return (
            "saorin_guard_only",
            {
                "tail": tail,
                "guard_sequence": [step.to_dict() for step in guard],
            },
        )
    return (
        "qpa_residual",
        {
            "tail": tail,
            "top_test_dimensions": list(tests),
            "support_pattern": [
                [list(vector) for vector in relation] for relation in support
            ],
            "equation_rref": [
                [rational_json(value) for value in row] for row in rref
            ],
        },
    )


def tensor_columns(*factors):
    answer = tuple(factors[0])
    for factor in factors[1:]:
        answer = gf2_tensor_endomorphism_columns(answer, factor)
    return answer


@lru_cache(maxsize=None)
def action_columns(g0, g1, start, degree):
    factors = []
    vertex = start
    for _ in range(degree):
        factors.append(g0 if vertex == 0 else g1)
        vertex = 1 - vertex
    return tensor_columns(*factors)


def transform_signature(signature, g0, g1):
    return tuple(
        (
            gf2_image_basis(
                action_columns(g0, g1, 0, degree),
                layer[0],
            ),
            gf2_image_basis(
                action_columns(g0, g1, 1, degree),
                layer[1],
            ),
        )
        for degree, layer in enumerate(signature, start=1)
    )


def build_qpa_quotient(minimal, slots, tail):
    return gf2_bipartite_qpa_quotient(
        filtered_relation_components(minimal, slots, tail),
        ARROWS,
        names_by_start=ARROW_NAMES,
    )


def qpa_structure(quotient):
    dimension = quotient.dimension()
    if dimension is None:
        return {
            "dimension": None,
            "is_admissible": bool(quotient.is_admissible),
            "loewy_length": None,
            "qpa_row_projective_cartan": None,
            "repository_cartan": None,
        }
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    qpa_cartan = tuple(
        tuple(int(value) for value in row)
        for row in algebra.cartan_matrix()
    )
    repository_cartan = tuple(
        tuple(qpa_cartan[column][row] for column in range(2))
        for row in range(2)
    )
    return {
        "dimension": int(dimension),
        "is_admissible": bool(quotient.is_admissible),
        "loewy_length": int(quotient.loewy_length),
        "qpa_row_projective_cartan": [
            list(row) for row in qpa_cartan
        ],
        "repository_cartan": [
            list(row) for row in repository_cartan
        ],
    }


def canonical_groebner_signature(quotient):
    basis = quotient.groebner_basis
    if basis is None:
        raise RuntimeError("QPA quotient has no attached Gröbner basis")
    reduced = basis.completely_reduced_basis()
    return tuple(sorted(relation.print_obj() for relation in reduced.relations))


def assert_target_structure(structure, expected_loewy_length):
    if (
        structure["dimension"] != TARGET_DIMENSION
        or not structure["is_admissible"]
        or structure["loewy_length"] != expected_loewy_length
        or tuple(
            tuple(row)
            for row in structure["repository_cartan"]
        )
        != TARGET_CARTAN
    ):
        raise RuntimeError(f"unexpected QPA structure: {structure}")
