#!/usr/bin/env python3
"""Exact filtered-tail census for all ten D23 P4 homogeneous GF(2) orbits."""

from __future__ import annotations

import argparse
import collections
import json
import platform
import shlex
import sys
import time
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    equation_rref,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_complement_basis,
    gf2_filtered_bipartite_qpa_quotient,
    gf2_filtered_relation_components,
    gf2_minimal_bipartite_relation_layers,
    gf2_quadratic_top_test_dimensions,
    gf2_span,
    gf2_standard_basis,
    positive_integral_weight,
    saorin_guard_sequence,
)


ARROWS = (3, 2)
TARGET_DIMENSION = 23
TARGET_QPA_CARTAN = ((3, 7), (4, 9))
TARGET_LOEWY_LENGTH = 7
EXPECTED_HOMOGENEOUS_ORBITS = 10
EXPECTED_TAIL_COVER = 832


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
    source_orbits = source["terminal_representatives"]
    if (
        source["terminal_homogeneous_orbit_count"]
        != EXPECTED_HOMOGENEOUS_ORBITS
        or len(source_orbits) != EXPECTED_HOMOGENEOUS_ORBITS
    ):
        raise RuntimeError("the P4 homogeneous orbit scope changed")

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
            relation_degrees=(2, 3, 4),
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
            raise RuntimeError("a P4 tail capacity reconstruction changed")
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
            raise RuntimeError("a P4 tail gauge quotient changed")

        local_dimensions = collections.Counter()
        local_categories = collections.Counter()
        flat_rows = []
        for cover_index, canonical_tail in enumerate(cover, start=1):
            quotient = gf2_filtered_bipartite_qpa_quotient(
                minimal,
                slots,
                canonical_tail,
                ARROWS,
                names_by_start=(("a", "b", "c"), ("d", "e")),
            )
            dimension_value = quotient.dimension()
            if dimension_value is None:
                raise RuntimeError("QPA did not certify finite dimension")
            dimension = int(dimension_value)
            local_dimensions[dimension] += 1
            dimension_counts[dimension] += 1
            if dimension != TARGET_DIMENSION:
                continue
            algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
            qpa_cartan = tuple(
                tuple(int(value) for value in row)
                for row in algebra.cartan_matrix()
            )
            if (
                not quotient.is_admissible
                or int(quotient.loewy_length) != TARGET_LOEWY_LENGTH
                or qpa_cartan != TARGET_QPA_CARTAN
            ):
                raise RuntimeError("a flat P4 quotient has wrong structure")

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
                "homogeneous_orbit_size": source_orbit[
                    "homogeneous_orbit_size"
                ],
                "homogeneous_stabilizer_size": source_orbit[
                    "stabilizer_order"
                ],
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
        raise RuntimeError("the ten P4 tail covers do not sum to 832")
    output = {
        "schema": "rank-two-dimension23-p4-gf2-census-v1",
        "status": "verified-computationally",
        "scope": (
            "all one-jump filtered tail-gauge classes over the ten exact "
            "D23 P4 homogeneous GF(2) arrow-change orbits; relation "
            "degrees 2, 3, and 4 and terminal degree 7 included"
        ),
        "source": str(args.homogeneous),
        "software": {
            "python": platform.python_version(),
            "qpa_python_binding": str(Path(qpa.__file__).resolve()),
            "qpa_engine": "qpa-rust 0.1.0",
        },
        "conventions": {
            "field": "GF(2)",
            "arrow_counts": list(ARROWS),
            "profile_layers": [list(layer) for layer in source["target_layers"]],
            "tail_relation_degrees": [2, 3, 4],
            "dimension_engine": "full QPA quotient dimension",
            "flat_quotient_dimension": TARGET_DIMENSION,
        },
        "counts": {
            "raw_homogeneous_flags": source[
                "terminal_raw_flag_count"
            ],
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
