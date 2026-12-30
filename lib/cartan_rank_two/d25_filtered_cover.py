#!/usr/bin/env python3
"""Exact filtered-cover engine for the Claim-171 dimension-25 profiles."""

from __future__ import annotations

import argparse
import collections
import json
import platform
import shlex
import sys
import time
from dataclasses import asdict, dataclass
from functools import lru_cache
from importlib.metadata import version
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.bounded_global_dimension_qpa import (  # noqa: E402
    bounded_right_global_dimension,
)
from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    equation_rref,
    gf2_apply_linear_map,
    gf2_bipartite_qpa_quotient,
    gf2_canonical_basis,
    gf2_full_left_factor_space,
    gf2_full_right_factor_space,
    gf2_image_basis,
    gf2_intersection_basis,
    gf2_inverse_columns,
    gf2_invertible_column_matrices,
    gf2_minimal_bipartite_relation_layers,
    gf2_primal_representatives_dual_to,
    gf2_span,
    gf2_tensor_endomorphism_columns,
    gf2_tensor_subspace,
    gf2_transpose_columns,
    positive_integral_weight,
    saorin_guard_sequence,
)


ARROWS = (3, 1)
ARROW_NAMES = (("x0", "x1", "x2"), ("y0",))
TARGET_DIMENSION = 25
TARGET_QPA_CARTAN = ((5, 9), (4, 7))
TARGET_REPOSITORY_CARTAN = ((5, 4), (9, 7))
RADICAL_ZERO_DEGREE = 9
TRUNCATED_MAX_PATH_DEGREE = RADICAL_ZERO_DEGREE - 1
LIFT_DEGREES = (3, 5, 7)
EXPECTED_RAW_FLAGS = 21
EXPECTED_HOMOGENEOUS_ORBITS = 1
EXPECTED_STABILIZER_ORDER = 8


@dataclass(frozen=True)
class D25FilteredProfile:
    """Configuration for one exact Claim-171 filtered cover."""

    label: str
    arrows: tuple[int, int]
    arrow_names: tuple[tuple[str, ...], tuple[str, ...]]
    layers: tuple[tuple[int, int], ...]
    radical_zero_degree: int
    lift_degrees: tuple[int, ...]
    raw_flags: int
    homogeneous_orbits: int
    stabilizer_order: int
    tail_bits: int
    raw_tails: int
    schema: str
    candidate_schema: str
    scope: str


P18_PROFILE = D25FilteredProfile(
    label="D25-S14-(3,1)-P18",
    arrows=(3, 1),
    arrow_names=(("x0", "x1", "x2"), ("y0",)),
    layers=(
        (3, 1),
        (1, 3),
        (3, 1),
        (1, 2),
        (2, 1),
        (1, 1),
        (1, 1),
        (1, 0),
    ),
    radical_zero_degree=9,
    lift_degrees=(3, 5, 7),
    raw_flags=21,
    homogeneous_orbits=1,
    stabilizer_order=8,
    tail_bits=7,
    raw_tails=128,
    schema="rank-two-dimension25-p18-gf2-complete-v1",
    candidate_schema="rank-two-dimension25-p18-gf2-candidate-v1",
    scope=(
        "the unique homogeneous arrow-change orbit of Claim-171 P18 "
        "and all 128 same-parity multi-jump tail assignments over GF(2)"
    ),
)

P5_PROFILE = D25FilteredProfile(
    label="D25-S14-(3,1)-P5",
    arrows=(3, 1),
    arrow_names=(("x0", "x1", "x2"), ("y0",)),
    layers=(
        (3, 1),
        (1, 2),
        (2, 1),
        (1, 2),
        (2, 1),
        (1, 2),
        (2, 1),
        (1, 0),
    ),
    radical_zero_degree=9,
    lift_degrees=(3, 5, 7),
    raw_flags=21,
    homogeneous_orbits=1,
    stabilizer_order=8,
    tail_bits=10,
    raw_tails=1_024,
    schema="rank-two-dimension25-p5-gf2-complete-v1",
    candidate_schema="rank-two-dimension25-p5-gf2-candidate-v1",
    scope=(
        "the unique homogeneous arrow-change orbit of Claim-171 P5 "
        "and all 1,024 same-parity multi-jump tail assignments over GF(2)"
    ),
)


P2_PROFILE = D25FilteredProfile(
    label="D25-S12-(2,2)-P2",
    arrows=(2, 2),
    arrow_names=(("a", "b"), ("c", "d")),
    layers=(
        (2, 2),
        (2, 2),
        (3, 1),
        (2, 2),
        (4, 1),
        (0, 2),
    ),
    radical_zero_degree=7,
    lift_degrees=(3, 5),
    raw_flags=9,
    homogeneous_orbits=1,
    stabilizer_order=4,
    tail_bits=17,
    raw_tails=131_072,
    schema="rank-two-dimension25-p2-gf2-complete-v1",
    candidate_schema="rank-two-dimension25-p2-gf2-candidate-v1",
    scope=(
        "the unique homogeneous arrow-change orbit of Claim-171 P2 and "
        "all 131,072 same-parity multi-jump tails, with exact staged "
        "validity and QPA checks on every terminal-flat tail"
    ),
)


def _activate_profile(configuration: D25FilteredProfile) -> None:
    global ARROWS
    global ARROW_NAMES
    global RADICAL_ZERO_DEGREE
    global TRUNCATED_MAX_PATH_DEGREE
    global LIFT_DEGREES
    global EXPECTED_RAW_FLAGS
    global EXPECTED_HOMOGENEOUS_ORBITS
    global EXPECTED_STABILIZER_ORDER

    ARROWS = configuration.arrows
    ARROW_NAMES = configuration.arrow_names
    RADICAL_ZERO_DEGREE = configuration.radical_zero_degree
    TRUNCATED_MAX_PATH_DEGREE = RADICAL_ZERO_DEGREE - 1
    LIFT_DEGREES = configuration.lift_degrees
    EXPECTED_RAW_FLAGS = configuration.raw_flags
    EXPECTED_HOMOGENEOUS_ORBITS = configuration.homogeneous_orbits
    EXPECTED_STABILIZER_ORDER = configuration.stabilizer_order
    for cached in (
        block_offsets,
        word_index,
        multiplier_words,
        action_columns,
        transformed_word,
        radical_power_relations,
    ):
        cached.cache_clear()


@dataclass(frozen=True)
class MultiTailSlot:
    degree: int
    start: int
    relation_index: int
    relation: int
    target_degree: int
    target_index: int
    target_representative: int


def serialize_relations(relations):
    return [
        [list(map(int, component)) for component in relation]
        for relation in relations
    ]


def deserialize_signature(rows):
    return tuple(
        (
            tuple(map(int, row["h0_basis"])),
            tuple(map(int, row["h1_basis"])),
        )
        for row in rows
    )


def filtered_relation_components(minimal, slots, tail):
    if tail < 0 or tail >= 1 << len(slots):
        raise ValueError("tail lies outside the complete P18 cover")
    targets = collections.defaultdict(dict)
    for slot_index, slot in enumerate(slots):
        if not tail >> slot_index & 1:
            continue
        key = (slot.degree, slot.start, slot.relation_index)
        old = targets[key].get(slot.target_degree, 0)
        targets[key][slot.target_degree] = (
            old ^ slot.target_representative
        )

    relations = []
    for degree in range(2, len(minimal) + 1):
        for start in (0, 1):
            for relation_index, leading in enumerate(
                minimal[degree - 1][start]
            ):
                components = [(start, degree, int(leading))]
                components.extend(
                    (start, target_degree, bits)
                    for target_degree, bits in sorted(
                        targets[
                            (degree, start, relation_index)
                        ].items()
                    )
                    if bits
                )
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


def reduced_binary_span(vectors):
    basis = {}
    for vector in vectors:
        value = int(vector)
        while value:
            pivot = value.bit_length() - 1
            row = basis.get(pivot)
            if row is None:
                basis[pivot] = value
                break
            value ^= row
    for pivot in sorted(basis):
        row = basis[pivot]
        for old_pivot in tuple(basis):
            if old_pivot > pivot and basis[old_pivot] >> pivot & 1:
                basis[old_pivot] ^= row
    return tuple(
        basis[pivot] for pivot in sorted(basis, reverse=True)
    )


def truncated_ideal_signature(relations):
    rows = []
    for relation in relations:
        relation_start, leading_degree, _bits = relation[0]
        for left_word, right_word in multiplier_words(
            int(relation_start),
            int(leading_degree),
            TRUNCATED_MAX_PATH_DEGREE,
        ):
            row = 0
            added_degree = len(left_word) + len(right_word)
            for start, degree, bits in relation:
                target_degree = int(degree) + added_degree
                if target_degree > TRUNCATED_MAX_PATH_DEGREE:
                    continue
                new_start, checked_degree, product = multiply_block(
                    int(bits),
                    int(start),
                    int(degree),
                    left_word,
                    right_word,
                )
                if checked_degree != target_degree:
                    raise RuntimeError("ideal product degree changed")
                row ^= embed(
                    TRUNCATED_MAX_PATH_DEGREE,
                    target_degree,
                    new_start,
                    product,
                )
            if row:
                rows.append(row)
    return reduced_binary_span(rows)


def truncated_quotient_dimension(ideal_signature):
    return (
        2
        + sum(ARROWS)
        + block_offsets(TRUNCATED_MAX_PATH_DEGREE)[1]
        - len(ideal_signature)
    )


def canonical_groebner_signature(quotient):
    basis = quotient.groebner_basis
    if basis is None:
        raise RuntimeError("QPA quotient has no attached Gröbner basis")
    reduced = basis.completely_reduced_basis()
    return tuple(
        sorted(relation.print_obj() for relation in reduced.relations)
    )


def homogeneous_basis_layers(quotient):
    """Read layers from a QPA-checked homogeneous quotient basis."""

    counts = collections.Counter()
    for element in quotient.canonical_basis():
        path = element.leading_monomial
        degree = int(path.length)
        if degree == 0:
            continue
        start = {"v0": 0, "v1": 1}[path.source]
        counts[(degree, start)] += 1
    top_degree = max(
        (degree for degree, _start in counts),
        default=0,
    )
    return tuple(
        (counts[(degree, 0)], counts[(degree, 1)])
        for degree in range(1, top_degree + 1)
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
            "radical_layers_by_path_start": None,
            "radical_layer_verification": None,
        }
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    qpa_cartan = tuple(
        tuple(map(int, row)) for row in algebra.cartan_matrix()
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
        "radical_layers_by_path_start": None,
        "radical_layer_verification": None,
    }


def is_preliminary_target(structure):
    return (
        structure["dimension"] == TARGET_DIMENSION
        and structure["is_admissible"]
        and structure["loewy_length"] == RADICAL_ZERO_DEGREE
        and tuple(
            tuple(row)
            for row in structure["qpa_row_projective_cartan"]
        )
        == TARGET_QPA_CARTAN
        and tuple(
            tuple(row) for row in structure["repository_cartan"]
        )
        == TARGET_REPOSITORY_CARTAN
    )


def is_exact_target(structure, target_layers):
    return is_preliminary_target(structure) and tuple(
        tuple(layer)
        for layer in structure["radical_layers_by_path_start"]
    ) == target_layers


def validate_flat_target_structure(quotient, relations, target_layers):
    """Validate structure and infer exact layers from dimension flatness."""

    structure = qpa_structure(quotient)
    ideal_signature = None
    if is_preliminary_target(structure):
        ideal_signature = truncated_ideal_signature(relations)
        if truncated_quotient_dimension(
            ideal_signature
        ) != TARGET_DIMENSION:
            raise RuntimeError(
                "host-truncated and QPA dimensions disagree"
            )
        structure["radical_layers_by_path_start"] = [
            list(layer) for layer in target_layers
        ]
        structure["radical_layer_verification"] = (
            "the associated graded quotient is a degreewise quotient of "
            "the fixed 25-dimensional homogeneous leading quotient from "
            "the exact flag census; equality of total dimensions forces "
            "an isomorphism"
        )
    return structure, ideal_signature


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
            coordinate: index
            for index, coordinate in enumerate(coordinates)
        }
        columns = [0] * len(relations)
        for slot_index, slot in enumerate(slots):
            if (
                slot.degree == 2
                and slot.start == start
                and tail >> slot_index & 1
            ):
                columns[slot.relation_index] ^= (
                    1
                    << coordinate_index[
                        (slot.target_degree, slot.target_index)
                    ]
                )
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
    forward_standard = tuple(1 << index for index in range(forward))
    backward_standard = tuple(1 << index for index in range(backward))
    tests = (
        gf2_intersection_basis(
            r0,
            gf2_tensor_subspace(
                forward_standard,
                left1,
                backward,
            ),
        ),
        gf2_intersection_basis(
            r1,
            gf2_tensor_subspace(
                backward_standard,
                left0,
                forward,
            ),
        ),
        gf2_intersection_basis(
            r0,
            gf2_tensor_subspace(
                right1,
                backward_standard,
                backward,
            ),
        ),
        gf2_intersection_basis(
            r1,
            gf2_tensor_subspace(
                right0,
                forward_standard,
                forward,
            ),
        ),
    )
    return tuple(len(test) for test in tests)


def arrow_count_vector(start, word):
    counts = [0] * sum(ARROWS)
    offsets = (0, ARROWS[0])
    vertex = start
    for arrow_index in word:
        counts[offsets[vertex] + arrow_index] += 1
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
    rref = equation_rref(support, sum(ARROWS))
    weight = positive_integral_weight(rref, sum(ARROWS))
    if weight is not None:
        return (
            "path_length_graded" if tail == 0 else "positive_weight",
            {
                "tail": tail,
                "positive_integral_weight": list(weight),
                "equation_rref": [
                    [rational_json(value) for value in row]
                    for row in rref
                ],
            },
        )
    guard = saorin_guard_sequence(support, sum(ARROWS))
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
                [list(vector) for vector in relation]
                for relation in support
            ],
            "equation_rref": [
                [rational_json(value) for value in row] for row in rref
            ],
        },
    )


def identity(dimension):
    return tuple(1 << index for index in range(dimension))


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
            layer[0]
            if degree == 1
            else gf2_image_basis(
                action_columns(g0, g1, 0, degree),
                layer[0],
            ),
            layer[1]
            if degree == 1
            else gf2_image_basis(
                action_columns(g0, g1, 1, degree),
                layer[1],
            ),
        )
        for degree, layer in enumerate(signature, start=1)
    )


def toggle(values, item):
    if item in values:
        values.remove(item)
    else:
        values.add(item)


def identity_arrow_images():
    return tuple(
        tuple(((index,),) for index in range(ARROWS[start]))
        for start in (0, 1)
    )


def linear_arrow_images(g0, g1):
    answer = []
    for dual_matrix in (g0, g1):
        matrix = gf2_transpose_columns(
            gf2_inverse_columns(dual_matrix)
        )
        answer.append(
            tuple(
                tuple(
                    (index,)
                    for index in range(len(matrix))
                    if column >> index & 1
                )
                for column in matrix
            )
        )
    return tuple(answer)


def lift_arrow_images(start, arrow_index, degree, lift):
    images = [
        [((index,),) for index in range(ARROWS[vertex])]
        for vertex in (0, 1)
    ]
    lifted = set(images[start][arrow_index])
    for word_index_value, word in enumerate(
        bipartite_words(ARROWS, start, degree)
    ):
        if lift >> word_index_value & 1:
            toggle(lifted, word)
    images[start][arrow_index] = tuple(sorted(lifted))
    return tuple(tuple(row) for row in images)


@lru_cache(maxsize=None)
def transformed_word(start, word, arrow_images):
    partial = {()}
    vertex = start
    for arrow_index in word:
        next_partial = set()
        for prefix in partial:
            for image_word in arrow_images[vertex][arrow_index]:
                combined = prefix + image_word
                if len(combined) <= TRUNCATED_MAX_PATH_DEGREE:
                    toggle(next_partial, combined)
        partial = next_partial
        vertex = 1 - vertex
    return tuple(sorted(partial))


def transform_relations(relations, arrow_images):
    transformed = []
    for relation in relations:
        blocks = collections.defaultdict(int)
        relation_start = int(relation[0][0])
        for start, degree, bits in relation:
            if int(start) != relation_start:
                raise RuntimeError("relation components changed source")
            for path_index, word in enumerate(
                bipartite_words(ARROWS, int(start), int(degree))
            ):
                if not int(bits) >> path_index & 1:
                    continue
                for image_word in transformed_word(
                    int(start),
                    word,
                    arrow_images,
                ):
                    target_degree = len(image_word)
                    blocks[target_degree] ^= (
                        1
                        << word_index(
                            relation_start,
                            target_degree,
                        )[image_word]
                    )
        components = tuple(
            (relation_start, degree, bits)
            for degree, bits in sorted(blocks.items())
            if bits
        )
        if not components:
            raise RuntimeError("a transformed defining relation vanished")
        transformed.append(components)
    return tuple(transformed)


def compose_columns(left, right):
    return tuple(
        gf2_apply_linear_map(left, column) for column in right
    )


def compose_group_elements(left, right):
    return (
        compose_columns(left[0], right[0]),
        compose_columns(left[1], right[1]),
    )


def generated_subgroup(generators):
    group_identity = (identity(ARROWS[0]), identity(ARROWS[1]))
    subgroup = {group_identity}
    changed = True
    while changed:
        changed = False
        for left in tuple(subgroup):
            for right in generators:
                for product in (
                    compose_group_elements(left, right),
                    compose_group_elements(right, left),
                ):
                    if product not in subgroup:
                        subgroup.add(product)
                        changed = True
    return frozenset(subgroup)


def generator_rows(signature, nonzero_signature):
    group = tuple(
        (tuple(g0), tuple(g1))
        for g0 in gf2_invertible_column_matrices(ARROWS[0])
        for g1 in gf2_invertible_column_matrices(ARROWS[1])
    )
    stabilizer = tuple(
        (g0, g1)
        for g0, g1 in group
        if transform_signature(nonzero_signature, g0, g1)
        == nonzero_signature
    )
    if len(stabilizer) != EXPECTED_STABILIZER_ORDER:
        raise RuntimeError("homogeneous stabilizer order changed")
    selected = []
    for element in stabilizer:
        if element in generated_subgroup(selected):
            continue
        selected.append(element)
        if len(generated_subgroup(selected)) == len(stabilizer):
            break
    if generated_subgroup(selected) != frozenset(stabilizer):
        raise RuntimeError("failed to generate homogeneous stabilizer")

    arrow_identity = identity_arrow_images()
    rows = []
    for index, (g0, g1) in enumerate(selected, start=1):
        images = linear_arrow_images(g0, g1)
        if images == arrow_identity:
            raise RuntimeError("identity entered stabilizer generators")
        rows.append(
            {
                "name": f"homogeneous-{index}",
                "kind": "homogeneous_stabilizer",
                "arrow_images": images,
            }
        )

    for degree in LIFT_DEGREES:
        for start in (0, 1):
            lifts = gf2_primal_representatives_dual_to(
                signature[degree - 1][start],
                len(bipartite_words(ARROWS, start, degree)),
            )
            for arrow_index in range(ARROWS[start]):
                for lift_index, lift in enumerate(lifts):
                    rows.append(
                        {
                            "name": (
                                f"lift-d{degree}-s{start}-a{arrow_index}-"
                                f"q{lift_index}"
                            ),
                            "kind": "filtered_arrow_lift",
                            "degree": degree,
                            "start": start,
                            "arrow_index": arrow_index,
                            "quotient_basis_index": lift_index,
                            "lift_bits": lift,
                            "arrow_images": lift_arrow_images(
                                start,
                                arrow_index,
                                degree,
                                lift,
                            ),
                        }
                    )
    return tuple(rows), len(stabilizer), len(selected)


@lru_cache(maxsize=1)
def radical_power_relations():
    return tuple(
        ((start, RADICAL_ZERO_DEGREE, 1 << path_index),)
        for start in (0, 1)
        for path_index, _word in enumerate(
            bipartite_words(ARROWS, start, RADICAL_ZERO_DEGREE)
        )
    )


def connected_components(adjacency):
    seen = set()
    answer = []
    for seed in range(len(adjacency)):
        if seed in seen:
            continue
        seen.add(seed)
        pending = [seed]
        component = []
        while pending:
            current = pending.pop()
            component.append(current)
            for target in adjacency[current]:
                if target not in seen:
                    seen.add(target)
                    pending.append(target)
        answer.append(tuple(sorted(component)))
    return tuple(answer)


def serializable_images(images):
    return [
        [
            [list(word) for word in arrow_image]
            for arrow_image in row
        ]
        for row in images
    ]


def json_counter(counter):
    return {
        str(key): value
        for key, value in sorted(counter.items(), key=lambda row: str(row[0]))
    }


def write_progress(path, payload):
    if path is not None:
        path.write_text(json.dumps(payload, indent=2) + "\n")


def run_profile(
    configuration: D25FilteredProfile,
    *,
    terminal_tails: tuple[int, ...] | None = None,
    staged_validity: dict | None = None,
) -> None:
    _activate_profile(configuration)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cost", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--progress", type=Path)
    parser.add_argument("--candidate-output", type=Path)
    parser.add_argument("--bound", type=int, default=5)
    args = parser.parse_args()
    if args.bound != 5:
        raise ValueError("this Claim-171 closure is scoped to bound 5")
    if terminal_tails is None:
        scan_tails = tuple(range(configuration.raw_tails))
    else:
        scan_tails = tuple(map(int, terminal_tails))
        if (
            not scan_tails
            or len(set(scan_tails)) != len(scan_tails)
            or any(
                tail < 0 or tail >= configuration.raw_tails
                for tail in scan_tails
            )
        ):
            raise ValueError("terminal tails are not a valid cover subset")
        if staged_validity is None:
            raise ValueError(
                "a terminal-tail subset requires staged-validity evidence"
            )

    started = time.perf_counter()
    cost = json.loads(args.cost.read_text())
    try:
        profile = next(
            row
            for row in cost["profiles"]
            if row["label"] == configuration.label
        )
    except StopIteration as error:
        raise RuntimeError(
            f"cost artifact does not contain {configuration.label}"
        ) from error
    if (
        not profile["completed"]
        or profile["raw_homogeneous_flag_count"] != EXPECTED_RAW_FLAGS
        or profile["arrow_change_orbit_count"]
        != EXPECTED_HOMOGENEOUS_ORBITS
        or len(profile["orbits"]) != EXPECTED_HOMOGENEOUS_ORBITS
    ):
        raise RuntimeError("cost artifact has incompatible homogeneous scope")
    source_orbit = profile["orbits"][0]
    recorded_cover = source_orbit["full_multi_jump"]
    if (
        source_orbit["homogeneous_stabilizer_order"]
        != EXPECTED_STABILIZER_ORDER
        or recorded_cover["tail_slot_count"] != configuration.tail_bits
        or recorded_cover["raw_tail_assignment_count"]
        != configuration.raw_tails
    ):
        raise RuntimeError("cost artifact has an incompatible cover")

    nonzero_signature = deserialize_signature(source_orbit["signature"])
    signature = (*nonzero_signature, ((), ()))
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    slots = tuple(
        MultiTailSlot(**row) for row in recorded_cover["tail_slots"]
    )
    if tuple(
        (len(layer[0]), len(layer[1])) for layer in minimal
    ) != tuple(
        tuple(row)
        for row in source_orbit["minimal_relation_dimensions"]
    ):
        raise RuntimeError("minimal relation reconstruction changed")

    homogeneous_relations = filtered_relation_components(
        minimal,
        slots,
        0,
    )
    homogeneous_quotient = gf2_bipartite_qpa_quotient(
        homogeneous_relations,
        ARROWS,
        names_by_start=ARROW_NAMES,
    )
    homogeneous_structure = qpa_structure(homogeneous_quotient)
    homogeneous_layers = homogeneous_basis_layers(homogeneous_quotient)
    if (
        not is_preliminary_target(homogeneous_structure)
        or homogeneous_layers != configuration.layers
    ):
        raise RuntimeError(
            "QPA homogeneous quotient does not realize the selected flag"
        )

    write_progress(
        args.progress,
        {
            "status": "qpa_structure_scan",
            "completed_raw_tails": 0,
            "total_raw_tails": len(scan_tails),
        },
    )
    structure_rows = []
    valid_rows = []
    dimension_distribution = collections.Counter()
    loewy_distribution = collections.Counter()
    cartan_distribution = collections.Counter()
    for ordinal, tail in enumerate(scan_tails, start=1):
        tail_started = time.perf_counter()
        relations = filtered_relation_components(minimal, slots, tail)
        quotient = gf2_bipartite_qpa_quotient(
            relations,
            ARROWS,
            names_by_start=ARROW_NAMES,
        )
        structure, ideal_signature = validate_flat_target_structure(
            quotient,
            relations,
            configuration.layers,
        )
        exact = is_exact_target(structure, configuration.layers)
        dimension_distribution[structure["dimension"]] += 1
        loewy_distribution[structure["loewy_length"]] += 1
        cartan_key = (
            None
            if structure["repository_cartan"] is None
            else tuple(
                tuple(row) for row in structure["repository_cartan"]
            )
        )
        cartan_distribution[cartan_key] += 1
        row = {
            "tail": tail,
            "relation_components": serialize_relations(relations),
            "structure": structure,
            "exact_target": exact,
            "seconds": time.perf_counter() - tail_started,
        }
        structure_rows.append(row)
        if exact:
            if ideal_signature is None:
                raise RuntimeError("exact target lacks an ideal signature")
            row["host_truncated_ideal_signature"] = list(ideal_signature)
            row["qpa_canonical_groebner_signature"] = list(
                canonical_groebner_signature(quotient)
            )
            valid_rows.append(row)
        if ordinal % 16 == 0:
            write_progress(
                args.progress,
                {
                    "status": "qpa_structure_scan",
                    "completed_raw_tails": ordinal,
                    "total_raw_tails": len(scan_tails),
                    "exact_target_tails": len(valid_rows),
                },
            )
            print(
                f"QPA structures {ordinal}/{len(scan_tails)}: "
                f"{len(valid_rows)} exact target",
                file=sys.stderr,
                flush=True,
            )

    valid_tails = tuple(int(row["tail"]) for row in valid_rows)
    if not valid_tails:
        raise RuntimeError("the selected profile has no exact target")
    valid_by_tail = {int(row["tail"]): row for row in valid_rows}

    host_to_tails = collections.defaultdict(list)
    qpa_to_tails = collections.defaultdict(list)
    for row in valid_rows:
        tail = int(row["tail"])
        host_to_tails[
            tuple(row["host_truncated_ideal_signature"])
        ].append(tail)
        qpa_to_tails[
            tuple(row["qpa_canonical_groebner_signature"])
        ].append(tail)
    host_classes = tuple(
        sorted(tuple(sorted(tails)) for tails in host_to_tails.values())
    )
    qpa_classes = tuple(
        sorted(tuple(sorted(tails)) for tails in qpa_to_tails.values())
    )
    if host_classes != qpa_classes:
        raise RuntimeError(
            "host-truncated and QPA equality partitions disagree"
        )
    equality_classes = host_classes
    class_representatives = tuple(row[0] for row in equality_classes)
    signature_to_class = {
        tuple(valid_by_tail[tail]["host_truncated_ideal_signature"]): index
        for index, tail in enumerate(class_representatives)
    }
    qpa_signature_to_class = {
        tuple(
            valid_by_tail[tail]["qpa_canonical_groebner_signature"]
        ): index
        for index, tail in enumerate(class_representatives)
    }

    structural_rows = {}
    structural_categories = collections.Counter()
    for tail in valid_tails:
        category, witness = classify(minimal, slots, tail)
        structural_rows[tail] = {
            "tail": tail,
            "category": category,
            "witness": witness,
        }
        structural_categories[category] += 1

    generators, stabilizer_order, stabilizer_generator_count = generator_rows(
        signature,
        nonzero_signature,
    )
    adjacency = [set() for _row in equality_classes]
    action_rows = []
    write_progress(
        args.progress,
        {
            "status": "filtered_action",
            "completed_generators": 0,
            "total_generators": len(generators),
            "valid_raw_tails": len(valid_tails),
            "equal_ideal_classes": len(equality_classes),
        },
    )
    for generator_index, generator in enumerate(generators, start=1):
        generator_started = time.perf_counter()
        images = generator["arrow_images"]
        permutation = []
        for class_index, tail in enumerate(class_representatives):
            relations = filtered_relation_components(
                minimal,
                slots,
                tail,
            )
            transformed = transform_relations(relations, images)
            target_signature = truncated_ideal_signature(transformed)
            try:
                target_class = signature_to_class[target_signature]
            except KeyError as error:
                raise RuntimeError(
                    f"{generator['name']} left the complete valid slice"
                ) from error
            permutation.append(target_class)
            adjacency[class_index].add(target_class)
            adjacency[target_class].add(class_index)
        if len(set(permutation)) != len(equality_classes):
            raise RuntimeError(
                f"{generator['name']} did not act bijectively"
            )

        audit_tail = class_representatives[0]
        transformed = transform_relations(
            filtered_relation_components(minimal, slots, audit_tail),
            images,
        )
        audit_quotient = gf2_bipartite_qpa_quotient(
            (*transformed, *radical_power_relations()),
            ARROWS,
            names_by_start=ARROW_NAMES,
        )
        audit_signature = canonical_groebner_signature(audit_quotient)
        if (
            qpa_signature_to_class[audit_signature]
            != permutation[0]
        ):
            raise RuntimeError(
                f"QPA action audit failed for {generator['name']}"
            )
        action_rows.append(
            {
                **{
                    key: value
                    for key, value in generator.items()
                    if key != "arrow_images"
                },
                "arrow_images": serializable_images(images),
                "ideal_class_action": permutation,
                "qpa_audit_source_class": 0,
                "qpa_audit_target_class": permutation[0],
                "seconds": time.perf_counter() - generator_started,
            }
        )
        write_progress(
            args.progress,
            {
                "status": "filtered_action",
                "completed_generators": generator_index,
                "total_generators": len(generators),
                "valid_raw_tails": len(valid_tails),
                "equal_ideal_classes": len(equality_classes),
            },
        )
        print(
            f"filtered generator {generator_index}/{len(generators)} "
            f"{generator['name']}",
            file=sys.stderr,
            flush=True,
        )

    components = connected_components(adjacency)
    filtered_orbits = []
    residual_orbits = []
    for orbit_index, component in enumerate(components, start=1):
        tails = tuple(
            sorted(
                tail
                for class_index in component
                for tail in equality_classes[class_index]
            )
        )
        categories = collections.Counter(
            structural_rows[tail]["category"] for tail in tails
        )
        structural_witness_tail = next(
            (
                tail
                for tail in tails
                if structural_rows[tail]["category"] != "qpa_residual"
            ),
            None,
        )
        row = {
            "filtered_orbit": orbit_index,
            "ideal_class_indices": list(component),
            "raw_tails": list(tails),
            "raw_tail_weight": len(tails),
            "structural_category_distribution": dict(
                sorted(categories.items())
            ),
            "structural_witness_tail": structural_witness_tail,
            "structural_witness": (
                None
                if structural_witness_tail is None
                else structural_rows[structural_witness_tail]
            ),
            "requires_qpa": structural_witness_tail is None,
            "representative_tail": tails[0],
        }
        filtered_orbits.append(row)
        if row["requires_qpa"]:
            residual_orbits.append(row)

    bounded_rows = []
    candidate = None
    write_progress(
        args.progress,
        {
            "status": "bounded_qpa",
            "completed_residual_orbits": 0,
            "total_residual_orbits": len(residual_orbits),
            "filtered_isomorphism_orbits": len(filtered_orbits),
        },
    )
    for ordinal, orbit in enumerate(residual_orbits, start=1):
        tail = int(orbit["representative_tail"])
        relations = filtered_relation_components(minimal, slots, tail)
        quotient = gf2_bipartite_qpa_quotient(
            relations,
            ARROWS,
            names_by_start=ARROW_NAMES,
        )
        structure, _ideal_signature = validate_flat_target_structure(
            quotient,
            relations,
            configuration.layers,
        )
        if not is_exact_target(structure, configuration.layers):
            raise RuntimeError("filtered representative lost target structure")
        algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
        bounded = bounded_right_global_dimension(
            algebra,
            bound=args.bound,
        )
        closure = (
            f"global_dimension_greater_than_{args.bound}"
            if bounded.status == "exceeds_bound"
            else f"candidate_global_dimension_{bounded.global_dimension}"
        )
        bounded_row = {
            "filtered_orbit": orbit["filtered_orbit"],
            "representative_tail": tail,
            "raw_tail_weight": orbit["raw_tail_weight"],
            "relation_components": serialize_relations(relations),
            "structure": structure,
            "bounded_right_global_dimension": bounded.to_dict(),
            "closure": closure,
        }
        bounded_rows.append(bounded_row)
        print(
            f"bounded QPA {ordinal}/{len(residual_orbits)}: {closure}",
            file=sys.stderr,
            flush=True,
        )
        if bounded.status == "finite_within_bound":
            candidate = bounded_row
            if args.candidate_output is not None:
                args.candidate_output.write_text(
                    json.dumps(
                        {
                            "schema": (
                                configuration.candidate_schema
                            ),
                            "status": "verified-computationally",
                            "label": configuration.label,
                            "field": "GF(2)",
                            "candidate": candidate,
                            "stopped_immediately": True,
                        },
                        indent=2,
                    )
                    + "\n"
                )
            break
        write_progress(
            args.progress,
            {
                "status": "bounded_qpa",
                "completed_residual_orbits": ordinal,
                "total_residual_orbits": len(residual_orbits),
                "filtered_isomorphism_orbits": len(filtered_orbits),
            },
        )

    complete = candidate is None and len(bounded_rows) == len(residual_orbits)
    closure_distribution = collections.Counter(
        row["closure"] for row in bounded_rows
    )
    output = {
        "schema": configuration.schema,
        "status": "verified-computationally",
        "complete": complete,
        "outcome": (
            "candidate_found_and_stopped"
            if candidate is not None
            else "full_box_closed_for_global_dimension_at_most_5"
        ),
        "scope": configuration.scope,
        "label": configuration.label,
        "source": str(args.cost),
        "profile": {
            "cartan": [list(row) for row in TARGET_REPOSITORY_CARTAN],
            "arrow_counts": list(ARROWS),
            "radical_layers_by_path_start": [
                list(layer) for layer in configuration.layers
            ],
            "radical_zero_degree": RADICAL_ZERO_DEGREE,
        },
        "homogeneous": {
            "raw_flag_count": EXPECTED_RAW_FLAGS,
            "orbit_count": EXPECTED_HOMOGENEOUS_ORBITS,
            "orbit_raw_weight": source_orbit["raw_flag_weight"],
            "stabilizer_order": stabilizer_order,
            "stabilizer_generator_count": stabilizer_generator_count,
            "signature": source_orbit["signature"],
            "minimal_relation_layers": [
                [list(layer[0]), list(layer[1])] for layer in minimal
            ],
            "tail_slots": [asdict(slot) for slot in slots],
            "qpa_structure_audit": homogeneous_structure,
            "qpa_canonical_basis_layers": [
                list(layer) for layer in homogeneous_layers
            ],
        },
        "counts": {
            "raw_tail_assignments": configuration.raw_tails,
            "exact_target_raw_tails": len(valid_tails),
            "equal_ideal_classes": len(equality_classes),
            "homogeneous_stabilizer_generators": (
                stabilizer_generator_count
            ),
            "filtered_arrow_lift_generators": (
                len(generators) - stabilizer_generator_count
            ),
            "total_filtered_action_generators": len(generators),
            "filtered_isomorphism_orbits": len(filtered_orbits),
            "structural_categories_on_exact_raw_tails": dict(
                sorted(structural_categories.items())
            ),
            "structurally_closed_filtered_orbits": (
                len(filtered_orbits) - len(residual_orbits)
            ),
            "qpa_residual_filtered_orbits": len(residual_orbits),
            "bounded_qpa_checked_orbits": len(bounded_rows),
            "bounded_qpa_closure_distribution": dict(
                sorted(closure_distribution.items())
            ),
            "candidate_count_before_immediate_stop": (
                1 if candidate is not None else 0
            ),
        },
        "raw_structure_distributions": {
            "dimension": json_counter(dimension_distribution),
            "loewy_length": json_counter(loewy_distribution),
            "repository_cartan": json_counter(cartan_distribution),
        },
        "raw_presentations": structure_rows,
        "exact_target_raw_tails": list(valid_tails),
        "equality_classes": [
            {
                "ideal_class": index,
                "raw_tails": list(tails),
                "representative_tail": tails[0],
            }
            for index, tails in enumerate(equality_classes)
        ],
        "structural_rows": [
            structural_rows[tail] for tail in valid_tails
        ],
        "filtered_action_generators": action_rows,
        "filtered_isomorphism_orbits": filtered_orbits,
        "bounded_qpa_rows": bounded_rows,
        "candidate": candidate,
        "conventions": {
            "field": "GF(2)",
            "path_multiplication": "left-to-right",
            "module_side": "right",
            "global_dimension_bound": args.bound,
            "tail_normal_form": (
                "every reduced component in every later nonzero "
                "same-parity quotient layer"
            ),
            "target_test": (
                "QPA dimension, admissibility, Loewy length, and Cartan "
                "matrix, followed by exact dimension-flatness against the "
                "QPA-checked homogeneous radical layers"
            ),
            "ideal_identity_audit": (
                "canonical binary ideal row space in "
                f"KQ/J^{configuration.radical_zero_degree} agrees with "
                "QPA's completely reduced Groebner-basis partition"
            ),
            "filtered_isomorphism_action": (
                "a generating set for the full homogeneous stabilizer plus "
                "every elementary arrow lift into quotient degrees "
                + ", ".join(map(str, configuration.lift_degrees))
            ),
            "higher_lifts": (
                f"degree {configuration.radical_zero_degree} first changes "
                "quadratic relations in degree "
                f"{configuration.radical_zero_degree + 1}, beyond "
                f"J^{configuration.radical_zero_degree}=0"
            ),
            "action_qpa_audit": (
                "one exact ideal-class image per filtered generator, with "
                "an explicit redundant "
                f"J^{configuration.radical_zero_degree} path basis"
            ),
            "structural_certificates": (
                "exact quadratic top-socle, positive integral arrow weight, "
                "and Saorin guard sequence"
            ),
        },
        "software": {
            "python": platform.python_version(),
            "qpa_package": f"qpa-rust {version('qpa-rust')}",
            "qpa_python_binding": str(Path(qpa.__file__).resolve()),
        },
        "preflight_command": (
            "uv --cache-dir /tmp/cartan-uv-cache run python "
            "tools/research_preflight.py --profile qpa --json"
        ),
        "seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    if terminal_tails is not None:
        output["counts"]["terminal_flat_raw_tails"] = len(scan_tails)
        output["staged_validity"] = staged_validity
        output["qpa_checked_terminal_flat_presentations"] = output.pop(
            "raw_presentations"
        )
        output["qpa_checked_structure_distributions"] = output.pop(
            "raw_structure_distributions"
        )
        output["compact_output_note"] = (
            "nonterminal branches are certified by staged exact KQ/J^d "
            "ranks; only terminal-flat tails require actual QPA quotients"
        )
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    write_progress(
        args.progress,
        {
            "status": "candidate_found" if candidate else "complete",
            "outcome": output["outcome"],
            "counts": output["counts"],
            "seconds": output["seconds"],
        },
    )
    print(json.dumps(output["counts"], indent=2))
    print(f"outcome={output['outcome']}")
    print(f"seconds={output['seconds']:.3f}")
