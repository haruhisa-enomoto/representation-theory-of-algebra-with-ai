#!/usr/bin/env python3
"""Exact filtered-presentation cover for D20 direct-(2,2)-P22 over GF(2).

The P22 Loewy length is seven, so quadratic relations may have both quartic
and sextic tails.  In particular the maintained one-jump tail helper is not
enough here.  This program keeps every normalized raw tail instead of
quotienting by arrow lifts; that is a redundant but exact cover, and avoids
silently linearizing the genuinely nonlinear action on sextic tails.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from dataclasses import asdict, dataclass
from functools import lru_cache
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    equation_rref,
    gf2_canonical_basis,
    gf2_full_left_factor_space,
    gf2_full_right_factor_space,
    gf2_image_basis,
    gf2_intersection_basis,
    gf2_invertible_column_matrices,
    gf2_minimal_bipartite_relation_layers,
    gf2_primal_representatives_dual_to,
    gf2_span,
    gf2_tensor_endomorphism_columns,
    gf2_tensor_subspace,
    positive_integral_weight,
    saorin_guard_sequence,
)


ARROWS = (2, 2)
ARROW_NAMES = (("a", "b"), ("c", "d"))
TARGET_LABEL = "D20-direct-(2,2)-P22"
EXPECTED_DIMENSION = 20
MAX_DEGREE = 7
SOURCE = (
    ROOT
    / "data/cartan-determinant-counterexample"
    / "rank-two-dimension20-gldim5-gf2-homogeneous-flags.json"
)


@dataclass(frozen=True)
class TailSlot:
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


def tail_slots(signature, minimal):
    """All reduced tails of the same parity through the last nonzero layer."""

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
                            TailSlot(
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
    by_relation = {}
    for slot_index, slot in enumerate(slots):
        if tail >> slot_index & 1:
            key = (slot.degree, slot.start, slot.relation_index)
            target_key = (slot.target_degree, slot.start)
            targets = by_relation.setdefault(key, {})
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
                    if bits:
                        if target_start != start:
                            raise RuntimeError("a tail changed its source")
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


def embed(degree, start, bits):
    offset, width = block_offsets(MAX_DEGREE)[0][(degree, start)]
    if bits < 0 or bits >= 1 << width:
        raise ValueError("path vector outside its block")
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
def multiplier_words(relation_start, relation_degree):
    relation_end = (relation_start + relation_degree) % 2
    rows = []
    for added in range(MAX_DEGREE - relation_degree + 1):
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


def row_templates(minimal, slots):
    """Precompute each ideal row as a base vector plus selected effects."""

    local_slots = {}
    for slot_index, slot in enumerate(slots):
        local_slots.setdefault(
            (slot.degree, slot.start, slot.relation_index),
            [],
        ).append((slot_index, slot))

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
                for left_word, right_word in multiplier_words(start, degree):
                    new_start, new_degree, base = multiply_block(
                        leading,
                        start,
                        degree,
                        left_word,
                        right_word,
                    )
                    base = embed(new_degree, new_start, base)
                    effects = []
                    for slot_index, slot in relation_slots:
                        target_degree = (
                            slot.target_degree
                            + len(left_word)
                            + len(right_word)
                        )
                        if target_degree > MAX_DEGREE:
                            continue
                        target_start, checked_degree, effect = multiply_block(
                            slot.target_representative,
                            start,
                            slot.target_degree,
                            left_word,
                            right_word,
                        )
                        if checked_degree != target_degree:
                            raise RuntimeError("tail product degree changed")
                        effects.append(
                            (
                                slot_index,
                                embed(target_degree, target_start, effect),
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


def truncated_dimension(templates, tail):
    def evaluated_rows():
        for base, effects in templates:
            row = base
            for slot_index, effect in effects:
                if tail >> slot_index & 1:
                    row ^= effect
            yield row

    ideal_rank = fast_rank(evaluated_rows())
    ambient = block_offsets(MAX_DEGREE)[1]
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
    tests = (
        gf2_intersection_basis(
            r0,
            gf2_tensor_subspace((1, 2), left1, backward),
        ),
        gf2_intersection_basis(
            r1,
            gf2_tensor_subspace((1, 2), left0, forward),
        ),
        gf2_intersection_basis(
            r0,
            gf2_tensor_subspace(right1, (1, 2), backward),
        ),
        gf2_intersection_basis(
            r1,
            gf2_tensor_subspace(right0, (1, 2), forward),
        ),
    )
    return tuple(len(test) for test in tests)


def arrow_count_vector(start, degree, word):
    counts = [0, 0, 0, 0]
    vertex = start
    for arrow_index in word:
        counts[2 * vertex + arrow_index] += 1
        vertex = 1 - vertex
    if vertex != (start + degree) % 2:
        raise RuntimeError("path endpoint changed")
    return tuple(counts)


def support_pattern(relations):
    supports = []
    for relation in relations:
        support = []
        for start, degree, bits in relation:
            words = bipartite_words(ARROWS, start, degree)
            support.extend(
                arrow_count_vector(start, degree, word)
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
            "top_side_mask": 0,
            "support_pattern": [
                [list(vector) for vector in relation] for relation in support
            ],
            "equation_rref": [
                [rational_json(value) for value in row] for row in rref
            ],
        },
    )


def dimension_table(minimal):
    return [
        [len(layer[0]), len(layer[1])]
        for layer in minimal
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument(
        "--limit-orbits",
        type=int,
        help="pilot on the first N homogeneous representatives",
    )
    args = parser.parse_args()
    started = time.perf_counter()

    source = json.loads(SOURCE.read_text())
    profile = next(
        row for row in source["profiles"] if row["label"] == TARGET_LABEL
    )
    if (
        profile["raw_homogeneous_flag_count"] != 837
        or profile["arrow_change_orbit_count"] != 41
        or profile["layers"][:7]
        != [[2, 2], [2, 2], [2, 2], [1, 2], [1, 1], [0, 1], [0, 0]]
    ):
        raise RuntimeError("upstream P22 homogeneous census changed")

    representatives = profile["orbit_representatives"]
    if args.limit_orbits is not None:
        if not 1 <= args.limit_orbits <= len(representatives):
            raise ValueError("--limit-orbits is outside 1,...,41")
        representatives = representatives[: args.limit_orbits]

    group = tuple(
        (g0, g1)
        for g0 in gf2_invertible_column_matrices(2)
        for g1 in gf2_invertible_column_matrices(2)
    )
    if len(group) != 36:
        raise RuntimeError("GL(2,2)^2 order changed")

    orbit_rows = []
    aggregate_categories = Counter()
    aggregate_dimensions = Counter()
    residual_rows = []
    homogeneous_orbit_sizes = []
    for orbit_index, serialized in enumerate(representatives, start=1):
        orbit_started = time.perf_counter()
        nonzero_signature = deserialize_signature(serialized)
        signature = (*nonzero_signature, ((), ()))
        dimensions = tuple(
            (len(layer[0]), len(layer[1])) for layer in signature
        )
        if dimensions != (
            (2, 2),
            (2, 2),
            (2, 2),
            (1, 2),
            (1, 1),
            (0, 1),
            (0, 0),
        ):
            raise RuntimeError(f"orbit {orbit_index}: profile changed")

        stabilizer = tuple(
            (g0, g1)
            for g0, g1 in group
            if transform_signature(nonzero_signature, g0, g1)
            == nonzero_signature
        )
        homogeneous_orbit_size = len(group) // len(stabilizer)
        homogeneous_orbit_sizes.append(homogeneous_orbit_size)

        minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
        slots = tail_slots(signature, minimal)
        if len(slots) not in (8, 10):
            raise RuntimeError(f"orbit {orbit_index}: tail count changed")
        templates = row_templates(minimal, slots)

        dimension_counts = Counter()
        category_counts = Counter()
        top_masks = Counter()
        examples = {}
        flat_tails = []
        orbit_residuals = []
        for tail in range(1 << len(slots)):
            dimension = truncated_dimension(templates, tail)
            dimension_counts[dimension] += 1
            aggregate_dimensions[dimension] += 1
            if dimension != EXPECTED_DIMENSION:
                continue
            flat_tails.append(tail)
            category, witness = classify(minimal, slots, tail)
            category_counts[category] += 1
            aggregate_categories[category] += 1
            if category not in examples:
                examples[category] = witness
            if category == "quadratic_top_socle":
                top_masks[str(witness["top_side_mask"])] += 1
            if category == "qpa_residual":
                row = {
                    "homogeneous_orbit": orbit_index,
                    "tail": tail,
                }
                orbit_residuals.append(row)
                residual_rows.append(row)

        orbit_rows.append(
            {
                "homogeneous_orbit": orbit_index,
                "signature": [
                    {
                        "h0_basis": list(layer[0]),
                        "h1_basis": list(layer[1]),
                    }
                    for layer in signature
                ],
                "homogeneous_stabilizer_size": len(stabilizer),
                "homogeneous_orbit_size": homogeneous_orbit_size,
                "minimal_relation_dimensions": dimension_table(minimal),
                "tail_slots": [asdict(slot) for slot in slots],
                "tail_slot_count": len(slots),
                "raw_tail_assignment_count": 1 << len(slots),
                "ideal_row_template_count": len(templates),
                "truncated_quotient_dimension_distribution": {
                    str(key): value
                    for key, value in sorted(dimension_counts.items())
                },
                "pbw_flat_raw_tail_count": len(flat_tails),
                "exclusive_raw_tail_categories": dict(
                    sorted(category_counts.items())
                ),
                "quadratic_top_side_mask_distribution": dict(
                    sorted(top_masks.items())
                ),
                "category_examples": examples,
                "qpa_residual_tails": [
                    row["tail"] for row in orbit_residuals
                ],
                "seconds": time.perf_counter() - orbit_started,
            }
        )

    complete = len(representatives) == 41
    if complete:
        if sum(homogeneous_orbit_sizes) != 837:
            raise RuntimeError("homogeneous orbit sizes do not recover 837 flags")
        if sum(row["raw_tail_assignment_count"] for row in orbit_rows) != 24_320:
            raise RuntimeError("P22 raw tail cover size changed")

    output = {
        "schema": "rank-two-dimension20-p22-gf2-filtered-cover-v1",
        "status": "verified-computationally",
        "scope": (
            "all normalized raw filtered tails on the selected exact "
            "GL(2,2)^2 homogeneous representatives of D20 direct-(2,2)-P22"
        ),
        "complete_41_orbit_run": complete,
        "source": str(SOURCE.relative_to(ROOT)),
        "conventions": {
            "field": "GF(2)",
            "arrows_by_start": [list(row) for row in ARROW_NAMES],
            "path_multiplication": "left-to-right",
            "profile_layers_through_degree_7": [
                [2, 2],
                [2, 2],
                [2, 2],
                [1, 2],
                [1, 1],
                [0, 1],
                [0, 0],
            ],
            "tail_normal_form": (
                "each minimal degree-d relation has arbitrary reduced tails "
                "in every same-parity quotient layer d+2,d+4,...,6"
            ),
            "flatness_test": (
                "rank of the exact two-sided filtered ideal through degree "
                "7, including the terminal J^7 relations"
            ),
            "cover_meaning": (
                "homogeneous GL stabilizers are measured but not quotiented; "
                "arrow lifts are not quotiented because their sextic action "
                "is nonlinear. Every raw normalized tail is retained, so "
                "the rows form a redundant exact isomorphism cover."
            ),
        },
        "counts": {
            "processed_homogeneous_arrow_orbits": len(orbit_rows),
            "covered_raw_homogeneous_flags": sum(homogeneous_orbit_sizes),
            "homogeneous_stabilizer_size_distribution": {
                str(key): value
                for key, value in sorted(
                    Counter(
                        row["homogeneous_stabilizer_size"] for row in orbit_rows
                    ).items()
                )
            },
            "homogeneous_orbit_size_distribution": {
                str(key): value
                for key, value in sorted(
                    Counter(homogeneous_orbit_sizes).items()
                )
            },
            "tail_slot_count_distribution": {
                str(key): value
                for key, value in sorted(
                    Counter(row["tail_slot_count"] for row in orbit_rows).items()
                )
            },
            "representative_raw_tail_assignments": sum(
                row["raw_tail_assignment_count"] for row in orbit_rows
            ),
            "representative_truncated_dimension_distribution": {
                str(key): value
                for key, value in sorted(aggregate_dimensions.items())
            },
            "representative_pbw_flat_raw_tails": sum(
                row["pbw_flat_raw_tail_count"] for row in orbit_rows
            ),
            "exclusive_flat_raw_tail_categories": dict(
                sorted(aggregate_categories.items())
            ),
            "qpa_residual_raw_tails": len(residual_rows),
        },
        "residual_rows": residual_rows,
        "orbit_rows": orbit_rows,
        "seconds": time.perf_counter() - started,
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "rank-two-dimension20-p22-gf2/census.py "
            + (
                f"--limit-orbits {args.limit_orbits} "
                if args.limit_orbits is not None
                else ""
            )
            + f"--output {args.output}"
        ),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))
    print(f"seconds={output['seconds']:.3f}")


if __name__ == "__main__":
    main()
