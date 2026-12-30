#!/usr/bin/env python3
"""Summarize and validate the exact direct-(4,2) P3 GF(2) enumeration."""

from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from collections import Counter
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_apply_linear_map,
    gf2_bipartite_tail_slots,
    gf2_canonical_basis,
    gf2_filtered_ideal_basis,
    gf2_filtered_quotient_dimension,
    gf2_filtered_relation_components,
    gf2_minimal_bipartite_relation_layers,
    gf2_standard_basis,
)


ARROWS = (4, 2)
NAMES_BY_START = (("a", "b", "c", "d"), ("x", "y"))
H1 = (gf2_standard_basis(4), gf2_standard_basis(2))
MAX_DEGREE = 5
EXPECTED_CARTAN = ((4, 3), (7, 5))
EXPECTED_DIMENSION = 19
RESIDUAL_CATEGORY = "residual_after_top_and_positive_weight"
EXPECTED_AGGREGATE = {
    "selected_homogeneous_orbit_count": 6,
    "filtered_tail_orbit_count": 1_552,
    "gauge_coset_count": 28_672,
    "raw_tail_assignment_count_on_representatives": 1_572_864,
    "full_raw_flag_tail_count": 2_890_137_600,
    "category_filtered_orbit_counts": {
        "path_length_graded": 6,
        "positive_weight_beyond_path_length": 1_459,
        "quadratic_top_socle": 65,
        RESIDUAL_CATEGORY: 22,
    },
    "category_gauge_coset_counts": {
        "path_length_graded": 6,
        "positive_weight_beyond_path_length": 25_606,
        "quadratic_top_socle": 2_460,
        RESIDUAL_CATEGORY: 600,
    },
    "category_raw_tail_assignment_counts": {
        "path_length_graded": 448,
        "positive_weight_beyond_path_length": 1_450_688,
        "quadratic_top_socle": 92_544,
        RESIDUAL_CATEGORY: 29_184,
    },
    "category_full_raw_flag_tail_counts": {
        "path_length_graded": 957_600,
        "positive_weight_beyond_path_length": 2_713_908_960,
        "quadratic_top_socle": 111_404_160,
        RESIDUAL_CATEGORY: 63_866_880,
    },
}


def deserialize_signature(value: object) -> tuple:
    return tuple(
        (
            tuple(int(entry) for entry in layer[0]),
            tuple(int(entry) for entry in layer[1]),
        )
        for layer in value
    )


def block_offsets() -> tuple[dict[tuple[int, int], tuple[int, int]], int]:
    offsets = {}
    cursor = 0
    for degree in range(2, MAX_DEGREE + 1):
        for start in (0, 1):
            width = len(bipartite_words(ARROWS, start, degree))
            offsets[(degree, start)] = (cursor, width)
            cursor += width
    return offsets, cursor


def filtered_layer_dimensions(
    ideal_basis: tuple[int, ...],
) -> tuple[tuple[int, int], ...]:
    offsets, _ambient_dimension = block_offsets()
    ideal_rank = len(gf2_canonical_basis(ideal_basis))

    def image_dimension(minimum_degree: int, start: int) -> int:
        standard = []
        for degree in range(max(2, minimum_degree), MAX_DEGREE + 1):
            offset, width = offsets[(degree, start)]
            standard.extend(1 << (offset + index) for index in range(width))
        return len(gf2_canonical_basis((*ideal_basis, *standard))) - ideal_rank

    return tuple(
        tuple(
            image_dimension(degree, start)
            - image_dimension(degree + 1, start)
            for start in (0, 1)
        )
        for degree in range(2, MAX_DEGREE + 1)
    )


def relation_string(
    relation: tuple[tuple[int, int, int], ...],
) -> str:
    terms = []
    for start, degree, bits in relation:
        for word_index, word in enumerate(
            bipartite_words(ARROWS, start, degree)
        ):
            if bits >> word_index & 1:
                vertex = start
                names = []
                for arrow_index in word:
                    names.append(NAMES_BY_START[vertex][arrow_index])
                    vertex = 1 - vertex
                terms.append("".join(names))
    if not terms:
        raise RuntimeError("zero defining relation")
    return " + ".join(terms)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--homogeneous",
        type=Path,
        required=True,
    )
    parser.add_argument("--tails", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()

    homogeneous = json.loads(args.homogeneous.read_text(encoding="utf-8"))
    tails = json.loads(args.tails.read_text(encoding="utf-8"))
    if homogeneous["coverage_checks"] != {
        "canonical_q_orbit_count": 21,
        "q_orbit_size_sum": 65_535,
        "capacity_rejected_q_orbit_count": 18,
        "capacity_pass_q_orbit_count": 3,
        "realized_q_orbit_count": 1,
        "fixed_q_flag_count": 245,
        "weighted_fixed_q_flag_count": 11_025,
        "fixed_q_orbit_coverage": 245,
        "full_group_orbit_coverage": 11_025,
        "expected_raw_homogeneous_flag_count": 11_025,
    }:
        raise RuntimeError("homogeneous coverage summary changed")
    if tails["selected_homogeneous_orbit_indices"] != [1, 2, 3, 4, 5, 6]:
        raise RuntimeError("tail artifact omits a homogeneous orbit")
    if tails["aggregate"] != EXPECTED_AGGREGATE:
        raise RuntimeError("tail aggregate changed")

    homogeneous_by_index = {
        int(row["homogeneous_orbit_index"]): row
        for row in homogeneous["homogeneous_orbits"]
    }
    if set(homogeneous_by_index) != set(range(1, 7)):
        raise RuntimeError("homogeneous representatives are incomplete")

    category_orbits = Counter()
    category_cosets = Counter()
    category_raw = Counter()
    category_full = Counter()
    for family in tails["homogeneous_orbits"]:
        quotient_dimension = int(family["tail_quotient_dimension"])
        stabilizer_order = int(family["homogeneous_stabilizer_order"])
        gauge_size = 1 << int(family["arrow_gauge_rank"])
        homogeneous_weight = int(
            family["full_group_homogeneous_orbit_size"]
        )
        covered = set()
        for row in family["tail_orbits"]:
            constituents = {
                int(value)
                for value in row["constituent_quotient_coordinates"]
            }
            seed = int(row["canonical_quotient_coordinates"])
            orbit_size = int(row["quotient_orbit_size"])
            if (
                not constituents
                or seed != min(constituents)
                or seed not in constituents
                or orbit_size != len(constituents)
            ):
                raise RuntimeError("malformed tail orbit")
            if covered.intersection(constituents):
                raise RuntimeError("tail quotient orbits overlap")
            covered.update(constituents)
            if orbit_size * int(row["tail_coset_stabilizer_order"]) != (
                stabilizer_order
            ):
                raise RuntimeError("tail orbit-stabilizer identity failed")
            raw_weight = orbit_size * gauge_size
            full_weight = raw_weight * homogeneous_weight
            if int(row["semidirect_raw_tail_weight"]) != raw_weight:
                raise RuntimeError("raw tail weight changed")
            if int(row["full_raw_flag_tail_weight"]) != full_weight:
                raise RuntimeError("full tail weight changed")
            category = row["category"]
            category_orbits[category] += 1
            category_cosets[category] += orbit_size
            category_raw[category] += raw_weight
            category_full[category] += full_weight
        if covered != set(range(1 << quotient_dimension)):
            raise RuntimeError("tail quotient orbit coverage failed")

    for observed, key in (
        (category_orbits, "category_filtered_orbit_counts"),
        (category_cosets, "category_gauge_coset_counts"),
        (category_raw, "category_raw_tail_assignment_counts"),
        (category_full, "category_full_raw_flag_tail_counts"),
    ):
        if dict(observed) != EXPECTED_AGGREGATE[key]:
            raise RuntimeError(f"recomputed {key} changed")

    records = []
    for family in tails["homogeneous_orbits"]:
        homogeneous_index = int(family["homogeneous_orbit_index"])
        homogeneous_row = homogeneous_by_index[homogeneous_index]
        signature = deserialize_signature(homogeneous_row["signature"])
        full_signature = (H1, *signature, ((), ()))
        minimal = gf2_minimal_bipartite_relation_layers(
            full_signature,
            ARROWS,
        )
        slots = gf2_bipartite_tail_slots(
            full_signature,
            minimal,
            ARROWS,
            relation_degrees=(2, 3),
        )
        quotient_basis = tuple(
            int(value) for value in homogeneous_row["tail_quotient_basis"]
        )
        expected_layers = tuple(
            (len(layer[0]), len(layer[1]))
            for layer in (*signature, ((), ()))
        )
        if expected_layers != ((2, 2), (3, 1), (1, 2), (0, 0)):
            raise RuntimeError(
                f"unexpected P3 layer dimensions: {expected_layers}"
            )

        for tail_row in family["tail_orbits"]:
            if tail_row["category"] != RESIDUAL_CATEGORY:
                continue
            quotient_coordinates = int(
                tail_row["canonical_quotient_coordinates"]
            )
            tail_bits = gf2_apply_linear_map(
                quotient_basis,
                quotient_coordinates,
            )
            ideal = gf2_filtered_ideal_basis(
                minimal,
                slots,
                tail_bits,
                ARROWS,
                max_degree=MAX_DEGREE,
            )
            quotient_dimension = gf2_filtered_quotient_dimension(
                ideal,
                ARROWS,
                max_degree=MAX_DEGREE,
            )
            layers = filtered_layer_dimensions(ideal)
            j5_zero = layers[-1] == (0, 0)
            relation_components = gf2_filtered_relation_components(
                minimal,
                slots,
                tail_bits,
            )
            valid = (
                quotient_dimension == EXPECTED_DIMENSION
                and layers == expected_layers
                and j5_zero
            )
            records.append(
                {
                    "residual_index": len(records) + 1,
                    "homogeneous_orbit_index": homogeneous_index,
                    "tail_quotient_dimension": int(
                        family["tail_quotient_dimension"]
                    ),
                    "tail_orbit_index": int(
                        tail_row["tail_orbit_index"]
                    ),
                    "canonical_quotient_coordinates": quotient_coordinates,
                    "raw_tail_bits": tail_bits,
                    "tail_orbit_size": int(
                        tail_row["quotient_orbit_size"]
                    ),
                    "tail_coset_stabilizer_order": int(
                        tail_row["tail_coset_stabilizer_order"]
                    ),
                    "semidirect_raw_tail_weight": int(
                        tail_row["semidirect_raw_tail_weight"]
                    ),
                    "full_raw_flag_tail_weight": int(
                        tail_row["full_raw_flag_tail_weight"]
                    ),
                    "ideal_rank_through_degree_5": len(ideal),
                    "filtered_radical_layer_dimensions_by_start": [
                        list(layer) for layer in layers
                    ],
                    "quotient_dimension": quotient_dimension,
                    "j5_zero": j5_zero,
                    "valid_p3_presentation": valid,
                    "presentation": {
                        "vertices": ["v0", "v1"],
                        "arrows_by_start": [
                            list(names) for names in NAMES_BY_START
                        ],
                        "relation_components": [
                            [list(component) for component in relation]
                            for relation in relation_components
                        ],
                        "relations_left_to_right": [
                            relation_string(relation)
                            for relation in relation_components
                        ],
                    },
                }
            )

    if len(records) != 22:
        raise RuntimeError(f"expected 22 residuals, found {len(records)}")
    counts = Counter(
        (
            row["homogeneous_orbit_index"],
            row["tail_quotient_dimension"],
        )
        for row in records
    )
    valid_count = sum(row["valid_p3_presentation"] for row in records)
    result = {
        "artifact": "dimension-19 direct-(4,2) P3 GF(2) enumeration summary",
        "status": "verified-computationally",
        "run": {
            "date": datetime.now().astimezone().isoformat(),
            "python": platform.python_version(),
            "program": str(Path(__file__).relative_to(ROOT)),
        },
        "scope": {
            "field": "GF(2)",
            "module_side_for_later_qpa_checks": "right",
            "path_multiplication": "left-to-right",
            "path_basis_order": (
                "lexicographic alternating arrow-index words, "
                "left-major tensor order"
            ),
            "direct_arrows": list(ARROWS),
            "repository_cartan_target": [
                list(row) for row in EXPECTED_CARTAN
            ],
            "source_residual_category": RESIDUAL_CATEGORY,
            "source_residual_filtered_orbit_count": len(records),
            "truncation_degree": MAX_DEGREE,
        },
        "enumeration": {
            "nonzero_cubic_tensor_count": 65_535,
            "cubic_tensor_orbit_count": 21,
            "realized_cubic_tensor_orbit_count": 1,
            "fixed_q_flag_count": 245,
            "homogeneous_raw_flag_count": 11_025,
            "homogeneous_orbit_count": 6,
            "tail_aggregate": EXPECTED_AGGREGATE,
        },
        "method": {
            "tail_reconstruction": (
                "apply the recorded quotient-basis column map to each "
                "canonical quotient-coordinate vector"
            ),
            "ideal": (
                "exact GF(2) two-sided ideal generated by every filtered "
                "minimal relation and all multipliers through degree 5"
            ),
            "radical_layers": (
                "dim((I+paths of degree >=d from v)/I) minus the same "
                "dimension for d+1"
            ),
            "validity_conditions": [
                "quotient dimension through degree 5 equals 19",
                "filtered radical layers H2..H5 equal "
                "(2,2),(3,1),(1,2),(0,0)",
                "the image of every degree-5 path is zero",
            ],
        },
        "stratum_counts": [
            {
                "homogeneous_orbit_index": key[0],
                "tail_quotient_dimension": key[1],
                "residual_filtered_orbit_count": count,
            }
            for key, count in sorted(counts.items())
        ],
        "valid_residual_count": valid_count,
        "invalid_residual_count": len(records) - valid_count,
        "all_residuals_valid": valid_count == len(records),
        "records": records,
        "elapsed_seconds": time.monotonic() - started,
    }
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                "output": str(args.output),
                "residual_count": len(records),
                "valid_count": valid_count,
                "filtered_tail_orbit_count": EXPECTED_AGGREGATE[
                    "filtered_tail_orbit_count"
                ],
                "stratum_counts": result["stratum_counts"],
                "elapsed_seconds": result["elapsed_seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
