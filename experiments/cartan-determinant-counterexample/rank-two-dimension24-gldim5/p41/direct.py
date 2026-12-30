#!/usr/bin/env python3
"""Exact truncated filtered-tail census for D24 P41 over GF(2)."""

from __future__ import annotations

import argparse
import collections
import json
import platform
import shlex
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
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
    gf2_minimal_bipartite_relation_layers,
    gf2_quadratic_top_test_dimensions,
    gf2_span,
    gf2_standard_basis,
    positive_integral_weight,
    saorin_guard_sequence,
)


ARROWS = (2, 2)
TARGET_DIMENSION = 24
MAX_DEGREE = 6
EXPECTED_HOMOGENEOUS_ORBITS = 10
EXPECTED_TAIL_COVER = 10_240


def deserialize_signature(serialized):
    return tuple(
        (
            tuple(int(value) for value in layer["h0_basis"]),
            tuple(int(value) for value in layer["h1_basis"]),
        )
        for layer in serialized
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
    parser.add_argument("--homogeneous", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    started = time.monotonic()
    source = json.loads(args.homogeneous.read_text())
    if len(source["profiles"]) != 1:
        raise RuntimeError("the P142 input must contain exactly one profile")
    profile = source["profiles"][0]
    if profile["label"] != "D24-S04-(2,2)-P41":
        raise RuntimeError("the P41 profile label changed")
    source_orbits = profile["orbit_representatives"]
    if (
        profile["arrow_change_orbit_count"]
        != EXPECTED_HOMOGENEOUS_ORBITS
        or len(source_orbits) != EXPECTED_HOMOGENEOUS_ORBITS
    ):
        raise RuntimeError("the P41 homogeneous orbit scope changed")

    aggregate = collections.Counter()
    dimension_counts = collections.Counter()
    residuals = []
    orbit_rows = []
    for orbit_index, source_orbit in enumerate(source_orbits, start=1):
        orbit_started = time.monotonic()
        signature = (
            *deserialize_signature(source_orbit["signature"]),
            ((), ()),
        )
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
            [len(layer[0]) for layer in minimal]
            != [
                dimensions[0]
                for dimensions in source_orbit[
                    "minimal_relation_dimensions"
                ]
            ]
            or [len(layer[1]) for layer in minimal]
            != [
                dimensions[1]
                for dimensions in source_orbit[
                    "minimal_relation_dimensions"
                ]
            ]
            or len(slots) != source_orbit["tail_slot_dimension"]
            or len(gauge)
            != source_orbit["cubic_arrow_gauge_dimension"]
        ):
            raise RuntimeError("a P41 tail capacity reconstruction changed")
        complement = gf2_complement_basis(
            gf2_standard_basis(len(slots)),
            gauge,
        )
        cover = tuple(sorted(gf2_span(complement)))
        translations = tuple(sorted(gf2_span(gauge)))
        if (
            len(cover)
            != source_orbit["tail_gauge_coset_upper_count"]
            or len(cover) * len(translations) != 1 << len(slots)
        ):
            raise RuntimeError("a P41 tail gauge quotient changed")

        local_dimensions = collections.Counter()
        local_categories = collections.Counter()
        flat_rows = []
        for cover_index, canonical_tail in enumerate(cover, start=1):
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
            local_dimensions[dimension] += 1
            dimension_counts[dimension] += 1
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
                weight = positive_integral_weight(
                    rref,
                    sum(ARROWS),
                )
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
            local_categories[category] += 1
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
                "signature": source_orbit["signature"],
                "tail_dimension": len(slots),
                "gauge_basis": list(gauge),
                "gauge_rank": len(gauge),
                "gauge_quotient_dimension": len(complement),
                "cover_cosets": len(cover),
                "truncated_dimension_distribution": {
                    str(key): value
                    for key, value in sorted(local_dimensions.items())
                },
                "flat_cosets": len(flat_rows),
                "category_counts": dict(
                    sorted(local_categories.items())
                ),
                "flat_rows": flat_rows,
                "seconds": time.monotonic() - orbit_started,
            }
        )
        print(
            f"orbit {orbit_index}/{len(source_orbits)}: "
            f"{len(cover)} cover, {len(flat_rows)} flat, "
            f"{local_categories.get('qpa_residual', 0)} residual",
            file=sys.stderr,
            flush=True,
        )

    total_cover = sum(row["cover_cosets"] for row in orbit_rows)
    if total_cover != EXPECTED_TAIL_COVER:
        raise RuntimeError("the ten P41 tail covers do not sum to 10240")
    output = {
        "schema": "rank-two-dimension24-p41-gf2-direct-v1",
        "status": "verified-computationally",
        "scope": (
            "all complete filtered tail-gauge classes over the ten exact "
            "D24 P41 homogeneous GF(2) arrow-change orbits, with exact "
            "two-sided ideals through degree 6"
        ),
        "source": str(args.homogeneous),
        "software": {
            "python": platform.python_version(),
            "ideal_engine": "lib.cartan_rank_two exact GF(2) two-sided ideals",
        },
        "conventions": {
            "field": "GF(2)",
            "arrow_counts": list(ARROWS),
            "profile_layers": [list(layer) for layer in profile["source_layers"]],
            "tail_relation_degrees": [2, 3],
            "dimension_engine": "exact quotient through degree 6",
            "flat_quotient_dimension": TARGET_DIMENSION,
        },
        "counts": {
            "raw_homogeneous_flags": profile["raw_homogeneous_flag_count"],
            "homogeneous_orbits": len(source_orbits),
            "tail_gauge_cover_classes": total_cover,
            "truncated_dimension_distribution": {
                str(key): value
                for key, value in sorted(dimension_counts.items())
            },
            "flat_gauge_classes": sum(
                row["flat_cosets"] for row in orbit_rows
            ),
            "exclusive_categories": dict(sorted(aggregate.items())),
            "qpa_residual_gauge_classes": len(residuals),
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
