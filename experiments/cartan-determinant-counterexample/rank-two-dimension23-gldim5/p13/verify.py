#!/usr/bin/env python3
"""Audit the exact D23 P13 GF(2) homogeneous, stabilizer, and QPA cover."""

from __future__ import annotations

import argparse
import json
import shlex
import sys
from functools import lru_cache
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_canonical_basis,
    gf2_image_basis,
    gf2_minimal_bipartite_relation_layers,
    gf2_span,
    gf2_tensor_endomorphism_columns,
)


ARROWS = (5, 1)
GROUP_ORDER = 9_999_360


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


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
def action_columns(matrix, start, degree):
    factors = []
    vertex = start
    for _ in range(degree):
        factors.append(matrix if vertex == 0 else (1,))
        vertex = 1 - vertex
    return tensor_columns(*factors)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--homogeneous", required=True, type=Path)
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    homogeneous = json.loads(args.homogeneous.read_text())
    census = json.loads(args.census.read_text())
    stages = homogeneous["stages"]
    require(
        [row["raw_flag_count"] for row in stages]
        == [24_025, 16_275, 16_275]
        and [row["flag_orbit_count"] for row in stages] == [3, 2, 2],
        "P13 stage counts changed",
    )
    quadratic = stages[0]["orbits"]
    require(
        [
            (
                row["intersection_dimension"],
                row["stabilizer_order"],
                row["orbit_size"],
            )
            for row in quadratic
        ]
        == [(0, 1_008, 9_920), (1, 768, 13_020), (2, 9_216, 1_085)],
        "P13 quadratic orbit data changed",
    )
    require(
        [
            (
                row["intersection_dimension"],
                row["local_choice_count"],
                row["child_orbit_count"],
            )
            for row in stages[1]["parent_rows"]
        ]
        == [(0, 0, 0), (1, 1, 1), (2, 3, 1)],
        "P13 cubic extension data changed",
    )

    representatives = homogeneous["terminal_representatives"]
    require(
        len(representatives) == 2
        and [
            (
                row["quadratic_intersection_dimension"],
                row["stabilizer_order"],
                row["homogeneous_orbit_size"],
            )
            for row in representatives
        ]
        == [(1, 768, 13_020), (2, 3_072, 3_255)],
        "P13 terminal orbit data changed",
    )
    require(
        sum(row["homogeneous_orbit_size"] for row in representatives)
        == 16_275,
        "P13 terminal orbit weights do not recover all flags",
    )
    for representative in representatives:
        signature = deserialize_signature(representative["signature"])
        matrices = tuple(
            tuple(int(value) for value in matrix)
            for matrix in representative["stabilizer_matrices"]
        )
        require(
            len(matrices) == len(set(matrices))
            == representative["stabilizer_order"],
            "a P13 stabilizer serialization changed",
        )
        for matrix in matrices:
            require(
                len(gf2_canonical_basis(matrix)) == 5,
                "a stored P13 stabilizer matrix is singular",
            )
            transformed = tuple(
                (
                    gf2_image_basis(
                        action_columns(matrix, 0, degree),
                        layer[0],
                    ),
                    gf2_image_basis(
                        action_columns(matrix, 1, degree),
                        layer[1],
                    ),
                )
                for degree, layer in enumerate(signature, start=1)
            )
            canonical_signature = tuple(
                (
                    gf2_canonical_basis(layer[0]),
                    gf2_canonical_basis(layer[1]),
                )
                for layer in signature
            )
            require(
                transformed == canonical_signature,
                "a stored P13 stabilizer matrix moves its flag",
            )
        require(
            GROUP_ORDER // len(matrices)
            == representative["homogeneous_orbit_size"],
            "a P13 terminal orbit-stabilizer identity failed",
        )

        completed = (*signature, ((), ()))
        minimal = gf2_minimal_bipartite_relation_layers(
            completed,
            ARROWS,
        )
        slots = gf2_bipartite_tail_slots(
            completed,
            minimal,
            ARROWS,
            relation_degrees=(2, 3),
        )
        gauge = gf2_bipartite_arrow_lift_gauge_basis(
            completed,
            ARROWS,
            slots,
        )
        require(
            len(slots) == len(gauge) == 6
            and len(gf2_span(gauge)) == 64,
            "a P13 full tail-gauge orbit changed",
        )

    counts = census["counts"]
    require(
        counts
        == {
            "raw_homogeneous_flags": 16_275,
            "homogeneous_orbits": 2,
            "tail_gauge_cover_classes": 2,
            "path_length_graded_classes": 2,
            "qpa_cycle_status_distribution": {"cycle_certified": 2},
            "bounded_screen_status_distribution": {
                "recurrence_certified": 2
            },
            "remaining_after_structural_and_qpa": 0,
        },
        "P13 closure counts changed",
    )
    for row in census["rows"]:
        structure = row["structure"]
        cycle = row["syzygy_summand_cycle"]
        bounded = row["bounded_simple_syzygy_screen_depth_6"]
        require(
            structure
            == {
                "dimension": 23,
                "is_admissible": True,
                "loewy_length": 5,
                "qpa_row_projective_cartan": [[3, 11], [2, 7]],
                "repository_cartan": [[3, 2], [11, 7]],
            },
            "a P13 QPA structural record changed",
        )
        require(
            row["structural_category"] == "path_length_graded"
            and row["closure"] == "infinite_projective_dimension_cycle"
            and cycle["status"] == "cycle_certified"
            and cycle["cycle_length"] == 2
            and cycle["cycle_edges_reverified_as_direct_summands"] is True
            and cycle[
                "access_and_cycle_edges_reverified_as_direct_summands"
            ]
            is True
            and bounded["status"] == "recurrence_certified"
            and bounded["recurrence"]["qpa_direct_summand_test"] is True,
            "a P13 homological certificate is incomplete",
        )

    output = {
        "schema": "rank-two-dimension23-p13-gf2-cover-audit-v1",
        "status": "verified-computationally",
        "outcome": "exact_complete_gf2_p13_exclusion_for_gldim_at_most_5",
        "homogeneous_partition": {
            "labelled_flags": 16_275,
            "arrow_change_orbits": 2,
            "orbit_weights": [13_020, 3_255],
        },
        "tail_cover_partition": {
            "full_gauge_classes": 2,
            "path_length_graded": 2,
            "qpa_cycle_certified": 2,
            "remaining": 0,
        },
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
