#!/usr/bin/env python3
"""Exact filtered PBW and structural census for D21 P9 over GF(2)."""

from __future__ import annotations

import json
import sys
import time
from collections import Counter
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
    gf2_minimal_bipartite_relation_layers,
    gf2_quadratic_top_test_dimensions,
    gf2_span,
    positive_integral_weight,
    saorin_guard_sequence,
)


ARROWS = (2, 2)
ARROW_NAMES = (("a", "b"), ("c", "d"))
HERE = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data/cartan-determinant-counterexample"
SOURCE = (
    DATA_DIR
    / "rank-two-dimension21-gldim5-gf2-homogeneous-flags.json"
)
CAPACITY = DATA_DIR / "rank-two-dimension21-p9-gf2-capacity.json"
OUTPUT = DATA_DIR / "rank-two-dimension21-p9-gf2-census.json"
TARGET_LABEL = "D21-direct-(2,2)-P9"


def deserialize_signature(serialized):
    return tuple(
        (
            tuple(int(value) for value in layer["h0_basis"]),
            tuple(int(value) for value in layer["h1_basis"]),
        )
        for layer in serialized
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


def relation_table(minimal):
    return {
        str(degree): [
            [
                bit_terms(start, degree, relation)
                for relation in layer[start]
            ]
            for start in (0, 1)
        ]
        for degree, layer in enumerate(minimal, start=1)
        if layer[0] or layer[1]
    }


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
    started = time.monotonic()
    source = json.loads(SOURCE.read_text())
    capacity = json.loads(CAPACITY.read_text())
    profile = next(
        row for row in source["profiles"] if row["label"] == TARGET_LABEL
    )
    if capacity["counts"]["gauge_cover_cosets_upper_bound"] != 274:
        raise RuntimeError("P9 capacity source changed")
    capacity_rows = {
        row["homogeneous_orbit"]: row for row in capacity["rows"]
    }

    aggregate = Counter()
    aggregate_raw = Counter()
    aggregate_full = Counter()
    all_dimensions = Counter()
    residuals = []
    orbit_rows = []
    for orbit_index, serialized in enumerate(
        profile["orbit_representatives"],
        start=1,
    ):
        capacity_row = capacity_rows[orbit_index]
        signature = (*deserialize_signature(serialized), ((), ()))
        minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
        slots = gf2_bipartite_tail_slots(
            signature,
            minimal,
            ARROWS,
            relation_degrees=(2, 3),
        )
        gauge_basis = gf2_bipartite_arrow_lift_gauge_basis(
            signature,
            ARROWS,
            slots,
        )
        if (
            not len(slots) == capacity_row["tail_dimension"] == 4
            or len(gauge_basis) != capacity_row["gauge_rank"]
        ):
            raise RuntimeError("tail/gauge reconstruction changed")
        if any(
            slot.degree != 2 or slot.target_degree != 4 for slot in slots
        ):
            raise RuntimeError("P9 tail shape changed")
        translations = tuple(sorted(gf2_span(gauge_basis)))

        dimensions = Counter()
        flat = []
        for tail in range(1 << len(slots)):
            ideal = gf2_filtered_ideal_basis(
                minimal,
                slots,
                tail,
                ARROWS,
                max_degree=5,
            )
            dimension = gf2_filtered_quotient_dimension(
                ideal,
                ARROWS,
                max_degree=5,
            )
            dimensions[dimension] += 1
            all_dimensions[dimension] += 1
            if dimension == 21:
                flat.append(tail)
        flat_set = set(flat)
        if any(
            (tail ^ gauge) not in flat_set
            for tail in flat
            for gauge in translations
        ):
            raise RuntimeError("exact flatness changed under cubic arrow gauge")

        cosets = {}
        for tail in flat:
            canonical = min(tail ^ gauge for gauge in translations)
            cosets.setdefault(
                canonical,
                tuple(sorted(canonical ^ gauge for gauge in translations)),
            )
        if len(flat) != len(cosets) * len(translations):
            raise RuntimeError("flat tails do not split into full gauge cosets")

        categories = Counter()
        cover_rows = []
        for cover_index, canonical in enumerate(sorted(cosets), start=1):
            constituents = cosets[canonical]
            top_side_mask = 0
            top_witness = None
            weight_witness = None
            guard_witness = None
            for tail in constituents:
                tests = gf2_quadratic_top_test_dimensions(
                    minimal,
                    slots,
                    tail,
                    ARROWS,
                )
                side_mask = sum(
                    (dimension != 0) << side
                    for side, dimension in enumerate(tests)
                )
                top_side_mask |= side_mask
                if side_mask and top_witness is None:
                    top_witness = {
                        "tail": tail,
                        "test_dimensions": list(tests),
                        "side_mask": side_mask,
                    }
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

            if canonical == 0:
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
                        "canonical_tail": canonical,
                    }
                )
            categories[category] += 1
            aggregate[category] += 1
            aggregate_raw[category] += len(translations)
            aggregate_full[category] += (
                len(translations) * capacity_row["homogeneous_orbit_size"]
            )
            cover_rows.append(
                {
                    "homogeneous_orbit": orbit_index,
                    "cover_index": cover_index,
                    "canonical_tail": canonical,
                    "constituent_tails": list(constituents),
                    "category": category,
                    "top_side_mask": top_side_mask,
                    "top_witness": top_witness,
                    "positive_weight_witness": weight_witness,
                    "saorin_guard_witness": guard_witness,
                }
            )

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
                "homogeneous_stabilizer_size": capacity_row[
                    "homogeneous_stabilizer_size"
                ],
                "homogeneous_orbit_size": capacity_row[
                    "homogeneous_orbit_size"
                ],
                "minimal_relation_dimensions": [
                    [len(layer[0]), len(layer[1])] for layer in minimal
                ],
                "minimal_relations": relation_table(minimal),
                "tail_slots": slot_table(slots),
                "tail_dimension": len(slots),
                "gauge_basis": list(gauge_basis),
                "gauge_rank": len(gauge_basis),
                "raw_tail_assignments": 1 << len(slots),
                "truncated_quotient_dimension_distribution": {
                    str(key): value for key, value in sorted(dimensions.items())
                },
                "flat_raw_tails": len(flat),
                "flat_gauge_cosets": len(cosets),
                "exclusive_category_counts": dict(sorted(categories.items())),
                "cover_rows": cover_rows,
            }
        )

    if sum(aggregate.values()) > 274:
        raise RuntimeError("flat gauge census exceeds the capacity bound")
    output = {
        "schema": "rank-two-dimension21-p9-gf2-census-v1",
        "status": "verified-computationally",
        "scope": (
            "every four-bit filtered tail on all 123 exact homogeneous P9 "
            "representatives, using exact two-sided filtered ideals"
        ),
        "sources": [
            str(SOURCE.relative_to(ROOT)),
            str(CAPACITY.relative_to(ROOT)),
        ],
        "conventions": {
            "field": "GF(2)",
            "arrows_by_start": [list(row) for row in ARROW_NAMES],
            "path_multiplication": "left-to-right",
            "profile_layers_through_degree_5": [
                [2, 2],
                [2, 3],
                [3, 3],
                [0, 4],
                [0, 0],
            ],
            "flatness_test": (
                "maintained exact two-sided filtered ideal through degree 5; "
                "quotient dimension 21 is PBW-flat"
            ),
            "cover_meaning": (
                "one representative for every cubic-arrow gauge coset inside "
                "each homogeneous GL-arrow representative; homogeneous "
                "stabilizers are audited but deliberately not quotiented"
            ),
            "exclusive_precedence": [
                "path_length_graded",
                "quadratic_top_socle",
                "positive_weight",
                "saorin_guard_only",
                "qpa_residual",
            ],
        },
        "counts": {
            "raw_homogeneous_flags": 3_321,
            "homogeneous_orbits": 123,
            "representative_raw_tail_assignments": 1_968,
            "representative_truncated_dimension_distribution": {
                str(key): value
                for key, value in sorted(all_dimensions.items())
            },
            "flat_representative_raw_tails": sum(
                row["flat_raw_tails"] for row in orbit_rows
            ),
            "flat_full_raw_flag_tails": sum(
                row["flat_raw_tails"] * row["homogeneous_orbit_size"]
                for row in orbit_rows
            ),
            "flat_gauge_cosets": sum(aggregate.values()),
            "exclusive_gauge_coset_categories": dict(sorted(aggregate.items())),
            "exclusive_representative_raw_tail_categories": dict(
                sorted(aggregate_raw.items())
            ),
            "exclusive_full_raw_flag_tail_categories": dict(
                sorted(aggregate_full.items())
            ),
            "qpa_residual_gauge_cosets": len(residuals),
        },
        "residual_rows": residuals,
        "orbit_rows": orbit_rows,
        "seconds": time.monotonic() - started,
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "rank-two-dimension21-p9-gf2/census.py"
        ),
    }
    OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))
    print(f"wrote {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
