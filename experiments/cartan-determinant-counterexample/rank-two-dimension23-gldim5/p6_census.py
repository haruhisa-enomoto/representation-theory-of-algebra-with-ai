#!/usr/bin/env python3
"""Exact filtered-tail census for the five D23 P6 homogeneous orbits."""

from __future__ import annotations

import argparse
import collections
import json
import shlex
import sys
import time
from functools import lru_cache
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    equation_rref,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_complement_basis,
    gf2_filtered_ideal_basis,
    gf2_filtered_quotient_dimension,
    gf2_filtered_relation_components,
    gf2_image_basis,
    gf2_invertible_column_matrices,
    gf2_minimal_bipartite_relation_layers,
    gf2_quadratic_top_test_dimensions,
    gf2_span,
    gf2_standard_basis,
    gf2_tensor_endomorphism_columns,
    positive_integral_weight,
    saorin_guard_sequence,
)


ARROWS = (3, 2)
ARROW_NAMES = (("a", "b", "c"), ("d", "e"))
GROUP_ORDER = 1008
TARGET_DIMENSION = 23
MAX_DEGREE = 6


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


def count_vector(start, word):
    answer = [0] * sum(ARROWS)
    vertex = start
    offsets = (0, ARROWS[0])
    for arrow_index in word:
        answer[offsets[vertex] + arrow_index] += 1
        vertex = 1 - vertex
    return tuple(answer)


def support_pattern(minimal, slots, tail):
    supports = []
    for relation in gf2_filtered_relation_components(
        minimal,
        slots,
        tail,
    ):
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


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cost", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    started = time.monotonic()
    source = json.loads(args.cost.read_text())
    profile = source["profiles"][0]
    if (
        profile["label"] != "D23-S08-(3,2)-P6"
        or profile["raw_homogeneous_flag_count"] != 483
        or profile["arrow_change_orbit_count"] != 5
    ):
        raise AssertionError("upstream P6 homogeneous census changed")
    group = tuple(
        (tuple(g0), tuple(g1))
        for g0 in gf2_invertible_column_matrices(ARROWS[0])
        for g1 in gf2_invertible_column_matrices(ARROWS[1])
    )
    if len(group) != GROUP_ORDER:
        raise AssertionError("arrow-change group order changed")

    aggregate = collections.Counter()
    all_dimensions = collections.Counter()
    residuals = []
    orbit_rows = []
    raw_orbit_total = 0
    for orbit_index, source_orbit in enumerate(
        profile["orbit_representatives"],
        start=1,
    ):
        nonzero_signature = deserialize_signature(
            source_orbit["signature"]
        )
        stabilizer = tuple(
            (g0, g1)
            for g0, g1 in group
            if transform_signature(nonzero_signature, g0, g1)
            == nonzero_signature
        )
        orbit_size = GROUP_ORDER // len(stabilizer)
        if orbit_size * len(stabilizer) != GROUP_ORDER:
            raise AssertionError("homogeneous orbit-stabilizer failed")
        raw_orbit_total += orbit_size

        signature = (*nonzero_signature, ((), ()))
        minimal = gf2_minimal_bipartite_relation_layers(
            signature,
            ARROWS,
        )
        slots = gf2_bipartite_tail_slots(
            signature,
            minimal,
            ARROWS,
            relation_degrees=(2, 3),
        )
        gauge = gf2_bipartite_arrow_lift_gauge_basis(
            signature,
            ARROWS,
            slots,
        )
        if (
            len(slots) != source_orbit["tail_slot_dimension"]
            or len(gauge)
            != source_orbit["cubic_arrow_gauge_dimension"]
        ):
            raise AssertionError("tail/gauge capacity reconstruction changed")
        complement = gf2_complement_basis(
            gf2_standard_basis(len(slots)),
            gauge,
        )
        cover_tails = tuple(sorted(gf2_span(complement)))
        translations = tuple(sorted(gf2_span(gauge)))
        if (
            len(cover_tails)
            != source_orbit["tail_gauge_coset_upper_count"]
        ):
            raise AssertionError("gauge quotient size changed")

        dimensions = collections.Counter()
        categories = collections.Counter()
        flat_rows = []
        for cover_index, canonical_tail in enumerate(
            cover_tails,
            start=1,
        ):
            ideal = gf2_filtered_ideal_basis(
                minimal,
                slots,
                canonical_tail,
                ARROWS,
                max_degree=MAX_DEGREE,
            )
            dimension = gf2_filtered_quotient_dimension(
                ideal,
                ARROWS,
                max_degree=MAX_DEGREE,
            )
            dimensions[dimension] += 1
            all_dimensions[dimension] += 1
            if dimension != TARGET_DIMENSION:
                continue

            top_witness = None
            weight_witness = None
            guard_witness = None
            for tail in (
                canonical_tail ^ translation
                for translation in translations
            ):
                tests = gf2_quadratic_top_test_dimensions(
                    minimal,
                    slots,
                    tail,
                    ARROWS,
                )
                if any(tests) and top_witness is None:
                    top_witness = {
                        "tail": tail,
                        "test_dimensions": list(tests),
                    }
                support = support_pattern(minimal, slots, tail)
                rref = equation_rref(support, sum(ARROWS))
                weight = positive_integral_weight(rref, sum(ARROWS))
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
                    guard = saorin_guard_sequence(
                        support,
                        sum(ARROWS),
                    )
                    if guard is not None:
                        guard_witness = {
                            "tail": tail,
                            "sequence": [
                                step.to_dict() for step in guard
                            ],
                        }

            if canonical_tail == 0:
                category = "path_length_graded"
            elif top_witness is not None:
                category = "quadratic_top_socle"
            elif weight_witness is not None:
                category = "positive_weight"
            elif guard_witness is not None:
                category = "saorin_guard_only"
            else:
                category = "qpa_residual"
                residuals.append(
                    {
                        "homogeneous_orbit": orbit_index,
                        "cover_index": cover_index,
                        "canonical_tail": canonical_tail,
                    }
                )
            categories[category] += 1
            aggregate[category] += 1
            flat_rows.append(
                {
                    "cover_index": cover_index,
                    "canonical_tail": canonical_tail,
                    "category": category,
                    "top_witness": top_witness,
                    "positive_weight_witness": weight_witness,
                    "saorin_guard_witness": guard_witness,
                }
            )

        orbit_rows.append(
            {
                "homogeneous_orbit": orbit_index,
                "homogeneous_stabilizer_size": len(stabilizer),
                "homogeneous_orbit_size": orbit_size,
                "tail_dimension": len(slots),
                "gauge_rank": len(gauge),
                "gauge_quotient_dimension": len(complement),
                "cover_cosets": len(cover_tails),
                "truncated_dimension_distribution": {
                    str(key): value
                    for key, value in sorted(dimensions.items())
                },
                "flat_cosets": len(flat_rows),
                "category_counts": dict(sorted(categories.items())),
                "flat_rows": flat_rows,
            }
        )

    if raw_orbit_total != 483:
        raise AssertionError("five homogeneous orbits do not recover 483")
    output = {
        "schema": "rank-two-dimension23-p6-gf2-census-v1",
        "status": "verified-computationally",
        "scope": (
            "all one-jump quartic/quintic tail-gauge cosets over the five "
            "exact D23 P6 homogeneous GF(2) arrow-change orbits"
        ),
        "conventions": {
            "field": "GF(2)",
            "arrow_counts": list(ARROWS),
            "profile_layers": profile["source_layers"],
            "max_degree": MAX_DEGREE,
            "flat_quotient_dimension": TARGET_DIMENSION,
        },
        "counts": {
            "raw_homogeneous_flags": 483,
            "homogeneous_orbits": 5,
            "tail_gauge_coset_upper_bound": sum(
                row["cover_cosets"] for row in orbit_rows
            ),
            "truncated_dimension_distribution": {
                str(key): value
                for key, value in sorted(all_dimensions.items())
            },
            "flat_gauge_cosets": sum(
                row["flat_cosets"] for row in orbit_rows
            ),
            "exclusive_categories": dict(sorted(aggregate.items())),
            "qpa_residual_gauge_cosets": len(residuals),
        },
        "residual_rows": residuals,
        "orbit_rows": orbit_rows,
        "seconds": time.monotonic() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))


if __name__ == "__main__":
    main()
