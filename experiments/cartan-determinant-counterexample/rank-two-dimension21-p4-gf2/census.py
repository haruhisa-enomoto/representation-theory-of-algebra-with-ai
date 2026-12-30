#!/usr/bin/env python3
"""Exact filtered-presentation census for D21 direct-(2,2)-P4 over GF(2)."""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from functools import lru_cache
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    equation_rref,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_filtered_ideal_basis,
    gf2_filtered_quotient_dimension,
    gf2_filtered_relation_components,
    gf2_image_basis,
    gf2_invertible_column_matrices,
    gf2_minimal_bipartite_relation_layers,
    gf2_quadratic_top_test_dimensions,
    gf2_span,
    gf2_tensor_endomorphism_columns,
    positive_integral_weight,
    saorin_guard_sequence,
)


ARROWS = (2, 2)
ARROW_NAMES = (("a", "b"), ("c", "d"))
TARGET_LABEL = "D21-direct-(2,2)-P4"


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


def path_word(start, word):
    vertex = start
    answer = []
    for arrow_index in word:
        answer.append(ARROW_NAMES[vertex][arrow_index])
        vertex = 1 - vertex
    return "".join(answer)


def bit_terms(start, degree, bits):
    words = bipartite_words(ARROWS, start, degree)
    return [
        path_word(start, word)
        for index, word in enumerate(words)
        if bits >> index & 1
    ]


def count_vector(start, word):
    answer = [0, 0, 0, 0]
    vertex = start
    for arrow_index in word:
        answer[2 * vertex + arrow_index] += 1
        vertex = 1 - vertex
    return tuple(answer)


def support_pattern(minimal, slots, tail):
    supports = []
    for relation in gf2_filtered_relation_components(minimal, slots, tail):
        support = []
        for start, degree, bits in relation:
            words = bipartite_words(ARROWS, start, degree)
            support.extend(
                count_vector(start, word)
                for index, word in enumerate(words)
                if bits >> index & 1
            )
        if len(support) >= 2:
            supports.append(tuple(sorted(support)))
    return tuple(sorted(supports))


def rational_json(value):
    return int(value) if value.q == 1 else f"{value.p}/{value.q}"


def relation_dimension_table(minimal):
    return {
        str(degree): [len(layer[0]), len(layer[1])]
        for degree, layer in enumerate(minimal, start=1)
        if layer[0] or layer[1]
    }


def relation_table(minimal):
    answer = {}
    for degree, layer in enumerate(minimal, start=1):
        rows = []
        for start in (0, 1):
            rows.append(
                [
                    bit_terms(start, degree, relation)
                    for relation in layer[start]
                ]
            )
        if any(rows):
            answer[str(degree)] = rows
    return answer


def slot_table(slots):
    return [
        {
            "relation_degree": slot.degree,
            "start": slot.start,
            "relation_index": slot.relation_index,
            "leading_terms": bit_terms(
                slot.start,
                slot.degree,
                slot.relation,
            ),
            "target_degree": slot.target_degree,
            "target_index": slot.target_index,
            "target_terms": bit_terms(
                slot.start,
                slot.target_degree,
                slot.target_representative,
            ),
        }
        for slot in slots
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    started = time.monotonic()
    source = json.loads(args.source.read_text())
    profile = next(
        row for row in source["profiles"] if row["label"] == TARGET_LABEL
    )
    if (
        profile["raw_homogeneous_flag_count"] != 279
        or profile["arrow_change_orbit_count"] != 13
        or profile["layers"]
        != [[2, 2], [1, 3], [2, 2], [1, 3], [1, 1], [0, 1], [0, 0]]
    ):
        raise RuntimeError("upstream P4 census changed")

    group = tuple(
        (g0, g1)
        for g0 in gf2_invertible_column_matrices(2)
        for g1 in gf2_invertible_column_matrices(2)
    )
    if len(group) != 36:
        raise RuntimeError("GL(2,2)^2 order changed")

    aggregate = Counter()
    sufficient_cover_rows = []
    residual_rows = []
    orbit_rows = []
    homogeneous_orbit_sizes = []
    flat_profile_dimensions = Counter()

    for orbit_index, serialized in enumerate(
        profile["orbit_representatives"],
        start=1,
    ):
        nonzero_signature = deserialize_signature(serialized)
        stabilizer = tuple(
            (g0, g1)
            for g0, g1 in group
            if transform_signature(nonzero_signature, g0, g1)
            == nonzero_signature
        )
        homogeneous_orbit_size = len(group) // len(stabilizer)
        if homogeneous_orbit_size * len(stabilizer) != len(group):
            raise RuntimeError("homogeneous orbit-stabilizer failure")
        homogeneous_orbit_sizes.append(homogeneous_orbit_size)

        # The appended zero seventh layer records J^7=0 and supplies the
        # terminal minimal relations needed by both the exact ideal and QPA.
        signature = (*nonzero_signature, ((), ()))
        minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
        slots = gf2_bipartite_tail_slots(
            signature,
            minimal,
            ARROWS,
            relation_degrees=(2, 3),
        )
        if len(slots) != 6 or any(
            slot.degree != 2 or slot.target_degree != 4 for slot in slots
        ):
            raise RuntimeError(f"orbit {orbit_index}: tail shape changed")
        gauge_basis = gf2_bipartite_arrow_lift_gauge_basis(
            signature,
            ARROWS,
            slots,
        )
        gauge_vectors = tuple(sorted(gf2_span(gauge_basis)))

        flat = []
        dimensions = Counter()
        for tail in range(1 << len(slots)):
            ideal = gf2_filtered_ideal_basis(
                minimal,
                slots,
                tail,
                ARROWS,
                max_degree=7,
            )
            dimension = gf2_filtered_quotient_dimension(
                ideal,
                ARROWS,
                max_degree=7,
            )
            dimensions[dimension] += 1
            flat_profile_dimensions[dimension] += 1
            if dimension == 21:
                flat.append(tail)

        flat_set = set(flat)
        if any(
            (tail ^ gauge) not in flat_set
            for tail in flat
            for gauge in gauge_vectors
        ):
            raise RuntimeError(f"orbit {orbit_index}: gauge did not preserve flatness")

        cosets = {}
        for tail in flat:
            canonical = min(tail ^ gauge for gauge in gauge_vectors)
            cosets.setdefault(canonical, tuple(canonical ^ g for g in gauge_vectors))

        category_counts = Counter()
        nonexclusive = Counter()
        orbit_cover_rows = []
        for cover_index, canonical in enumerate(sorted(cosets), start=1):
            constituents = tuple(sorted(cosets[canonical]))
            if any(tail not in flat_set for tail in constituents):
                raise RuntimeError("a gauge coset contains a nonflat tail")

            side_mask = 0
            weight_witness = None
            guard_witness = None
            for tail in constituents:
                tests = gf2_quadratic_top_test_dimensions(
                    minimal,
                    slots,
                    tail,
                    ARROWS,
                )
                side_mask |= sum(
                    (dimension != 0) << side
                    for side, dimension in enumerate(tests)
                )
                support = support_pattern(minimal, slots, tail)
                rref = equation_rref(support, 4)
                weight = positive_integral_weight(rref, 4)
                if weight is not None and weight_witness is None:
                    weight_witness = {
                        "tail": tail,
                        "weight": list(weight),
                        "equation_rref": [
                            [rational_json(value) for value in row]
                            for row in rref
                        ],
                    }
                if weight is None and guard_witness is None:
                    guard = saorin_guard_sequence(support, 4)
                    if guard is not None:
                        guard_witness = {
                            "tail": tail,
                            "sequence": [step.to_dict() for step in guard],
                        }

            if side_mask:
                nonexclusive["some_quadratic_top_socle"] += 1
            if weight_witness is not None:
                nonexclusive["some_positive_weight"] += 1
            if guard_witness is not None:
                nonexclusive["some_saorin_guard"] += 1

            if 0 in constituents:
                category = "path_length_graded"
            elif side_mask:
                category = "quadratic_top_socle"
            elif weight_witness is not None:
                category = "positive_weight"
            elif guard_witness is not None:
                category = "saorin_guard_only"
            else:
                category = "qpa_residual"
                residual_rows.append(
                    {
                        "homogeneous_orbit": orbit_index,
                        "cover_index": cover_index,
                        "canonical_tail": canonical,
                    }
                )
            category_counts[category] += 1
            aggregate[category] += 1
            cover_row = {
                "homogeneous_orbit": orbit_index,
                "cover_index": cover_index,
                "canonical_tail": canonical,
                "constituent_tails": list(constituents),
                "category": category,
                "top_side_mask": side_mask,
                "positive_weight_witness": weight_witness,
                "saorin_guard_witness": guard_witness,
            }
            orbit_cover_rows.append(cover_row)
            sufficient_cover_rows.append(cover_row)

        if len(flat) != len(cosets) * len(gauge_vectors):
            raise RuntimeError(f"orbit {orbit_index}: gauge cover weight failure")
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
                "minimal_relation_dimensions": relation_dimension_table(minimal),
                "minimal_relations": relation_table(minimal),
                "tail_slots": slot_table(slots),
                "tail_slot_count": len(slots),
                "gauge_basis": list(gauge_basis),
                "gauge_rank": len(gauge_basis),
                "raw_tail_count": 1 << len(slots),
                "truncated_quotient_dimension_distribution": {
                    str(key): value for key, value in sorted(dimensions.items())
                },
                "pbw_flat_tail_count": len(flat),
                "gauge_cover_coset_count": len(cosets),
                "category_cover_counts": dict(sorted(category_counts.items())),
                "nonexclusive_cover_counts": dict(sorted(nonexclusive.items())),
                "cover_rows": orbit_cover_rows,
            }
        )

    if sum(homogeneous_orbit_sizes) != 279:
        raise RuntimeError("the 13 homogeneous orbits do not recover 279 flags")
    if len(sufficient_cover_rows) != sum(
        row["gauge_cover_coset_count"] for row in orbit_rows
    ):
        raise RuntimeError("sufficient cover count mismatch")

    output = {
        "schema": "rank2-d21-p4-gf2-filtered-census-v1",
        "status": "verified-computationally",
        "scope": (
            "all six-bit quadratic-to-quartic tails on all 13 exact "
            "GL(2,2)^2 homogeneous representatives of D21 direct-(2,2)-P4"
        ),
        "source": str(args.source),
        "conventions": {
            "field": "GF(2)",
            "arrows_by_start": [list(row) for row in ARROW_NAMES],
            "path_multiplication": "left-to-right",
            "profile_layers_through_degree_7": [
                [2, 2],
                [1, 3],
                [2, 2],
                [1, 3],
                [1, 1],
                [0, 1],
                [0, 0],
            ],
            "flatness_test": (
                "exact two-sided filtered ideal through degree 7; quotient "
                "dimension 21 after imposing the terminal degree-seven "
                "relations"
            ),
            "cover_meaning": (
                "one representative for every cubic-arrow gauge coset inside "
                "each homogeneous GL-arrow representative; homogeneous "
                "stabilizers are audited but deliberately not quotiented"
            ),
        },
        "counts": {
            "raw_homogeneous_flags": 279,
            "homogeneous_arrow_space_orbits": 13,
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
                for key, value in sorted(Counter(homogeneous_orbit_sizes).items())
            },
            "representative_raw_tail_assignments": 13 * 64,
            "representative_truncated_dimension_distribution": {
                str(key): value
                for key, value in sorted(flat_profile_dimensions.items())
            },
            "representative_pbw_flat_tail_assignments": sum(
                row["pbw_flat_tail_count"] for row in orbit_rows
            ),
            "gauge_cover_cosets": len(sufficient_cover_rows),
            "exclusive_cover_categories": dict(sorted(aggregate.items())),
            "qpa_residual_cover_cosets": len(residual_rows),
        },
        "residual_rows": residual_rows,
        "orbit_rows": orbit_rows,
        "seconds": time.monotonic() - started,
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "rank-two-dimension21-p4-gf2/census.py "
            f"--source {args.source} --output {args.output}"
        ),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))


if __name__ == "__main__":
    main()
