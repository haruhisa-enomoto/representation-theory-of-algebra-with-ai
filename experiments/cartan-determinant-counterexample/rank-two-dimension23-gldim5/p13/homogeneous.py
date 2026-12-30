#!/usr/bin/env python3
"""Exact GL(5,2) homogeneous-orbit census for D23 P13 over GF(2)."""

from __future__ import annotations

import argparse
import collections
import itertools
import json
import shlex
import sys
import time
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
    gf2_standard_basis,
    gf2_subspaces_inside,
    gf2_tensor_endomorphism_columns,
    gf2_universal_bipartite_next,
)


ARROWS = (5, 1)
TARGETS = ((5, 1), (2, 3), (6, 1), (0, 3))
GROUP_ORDER = 9_999_360
EXPECTED_RAW_COUNTS = (1, 24_025, 16_275, 16_275)
EXPECTED_QUADRATIC_STABILIZERS = {0: 1_008, 1: 768, 2: 9_216}


def span_vectors(basis):
    answer = {0}
    for vector in basis:
        answer |= {value ^ vector for value in tuple(answer)}
    return frozenset(answer)


def canonical_space(*vectors):
    return gf2_canonical_basis(vectors)


def quadratic_representatives():
    return {
        0: (
            canonical_space(1 << 0, 1 << 1),
            canonical_space(1 << 2, 1 << 3, 1 << 4),
        ),
        1: (
            canonical_space(1 << 0, 1 << 1),
            canonical_space(1 << 0, 1 << 2, 1 << 3),
        ),
        2: (
            canonical_space(1 << 0, 1 << 1),
            canonical_space(1 << 0, 1 << 1, 1 << 2),
        ),
    }


def stabilizer_candidates(intersection_dimension):
    if intersection_dimension == 0:
        allowed = (
            tuple(range(1, 4)),
            tuple(range(1, 4)),
            tuple(range(4, 32, 4)),
            tuple(range(4, 32, 4)),
            tuple(range(4, 32, 4)),
        )
    elif intersection_dimension == 1:
        allowed = (
            (1,),
            (2, 3),
            tuple(value for value in range(1, 16) if value & 0b1100),
            tuple(value for value in range(1, 16) if value & 0b1100),
            tuple(range(16, 32)),
        )
    elif intersection_dimension == 2:
        allowed = (
            tuple(range(1, 4)),
            tuple(range(1, 4)),
            tuple(range(4, 8)),
            tuple(range(1, 32)),
            tuple(range(1, 32)),
        )
    else:
        raise ValueError("intersection dimension must be 0, 1, or 2")
    return itertools.product(*allowed)


def build_quadratic_stabilizer(intersection_dimension, h2):
    answer = []
    for columns in stabilizer_candidates(intersection_dimension):
        if len(gf2_canonical_basis(columns)) != 5:
            continue
        matrix = tuple(columns)
        if (
            gf2_image_basis(matrix, h2[0]) == h2[0]
            and gf2_image_basis(matrix, h2[1]) == h2[1]
        ):
            answer.append(matrix)
    unique = tuple(sorted(set(answer)))
    expected = EXPECTED_QUADRATIC_STABILIZERS[
        intersection_dimension
    ]
    if len(unique) != expected:
        raise RuntimeError(
            f"quadratic stabilizer r={intersection_dimension} "
            f"has order {len(unique)}, expected {expected}"
        )
    return unique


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


@lru_cache(maxsize=None)
def transformed_space(columns, basis):
    return gf2_image_basis(columns, basis)


def transform_layer(layer, degree, matrix):
    return (
        transformed_space(action_columns(matrix, 0, degree), layer[0]),
        transformed_space(action_columns(matrix, 1, degree), layer[1]),
    )


def classify_layer(choices, degree, subgroup):
    universe = frozenset(choices)
    remaining = set(universe)
    rows = []
    transformations = 0
    while remaining:
        seed = min(remaining)
        images = {
            transform_layer(seed, degree, matrix)
            for matrix in subgroup
        }
        transformations += len(subgroup)
        if not images <= universe:
            raise RuntimeError("a P13 layer universe is not stable")
        stabilizer = tuple(
            matrix
            for matrix in subgroup
            if transform_layer(seed, degree, matrix) == seed
        )
        if len(images) * len(stabilizer) != len(subgroup):
            raise RuntimeError("a P13 layer orbit-stabilizer identity failed")
        rows.append((seed, stabilizer))
        remaining -= images
    return tuple(rows), transformations


def serialize_signature(signature):
    return [
        {
            "h0_basis": list(layer[0]),
            "h1_basis": list(layer[1]),
        }
        for layer in signature
    ]


def subspaces_or_empty(space, dimension):
    return (
        ()
        if dimension > len(space)
        else gf2_subspaces_inside(space, dimension)
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    started = time.monotonic()
    arrow_layer = (
        tuple(gf2_standard_basis(ARROWS[0])),
        tuple(gf2_standard_basis(ARROWS[1])),
    )
    quadratic_rows = []
    quadratic_stage_rows = []
    quadratic_weight = 0
    for intersection_dimension, h2 in quadratic_representatives().items():
        local_started = time.monotonic()
        stabilizer = build_quadratic_stabilizer(
            intersection_dimension,
            h2,
        )
        orbit_size = GROUP_ORDER // len(stabilizer)
        quadratic_weight += orbit_size
        quadratic_rows.append(
            {
                "intersection_dimension": intersection_dimension,
                "signature": (arrow_layer, h2),
                "stabilizer": stabilizer,
            }
        )
        quadratic_stage_rows.append(
            {
                "intersection_dimension": intersection_dimension,
                "stabilizer_order": len(stabilizer),
                "orbit_size": orbit_size,
                "seconds": time.monotonic() - local_started,
            }
        )
    if quadratic_weight != EXPECTED_RAW_COUNTS[1]:
        raise RuntimeError("quadratic orbit weights do not recover 24025")

    cubic_rows = []
    cubic_raw_weight = 0
    cubic_transformations = 0
    cubic_parent_rows = []
    for parent in quadratic_rows:
        local_started = time.monotonic()
        universal = gf2_universal_bipartite_next(
            parent["signature"][-1],
            ARROWS,
            2,
        )
        choices0 = subspaces_or_empty(universal[0], TARGETS[2][0])
        choices1 = subspaces_or_empty(universal[1], TARGETS[2][1])
        choices = tuple(
            (h0, h1) for h0 in choices0 for h1 in choices1
        )
        parent_orbit_size = GROUP_ORDER // len(parent["stabilizer"])
        cubic_raw_weight += parent_orbit_size * len(choices)
        classified, transformations = classify_layer(
            choices,
            3,
            parent["stabilizer"],
        )
        cubic_transformations += transformations
        for h3, stabilizer in classified:
            cubic_rows.append(
                {
                    "intersection_dimension": parent[
                        "intersection_dimension"
                    ],
                    "signature": (*parent["signature"], h3),
                    "stabilizer": stabilizer,
                }
            )
        cubic_parent_rows.append(
            {
                "intersection_dimension": parent[
                    "intersection_dimension"
                ],
                "universal_dimensions": [
                    len(universal[0]),
                    len(universal[1]),
                ],
                "local_choice_count": len(choices),
                "child_orbit_count": len(classified),
                "seconds": time.monotonic() - local_started,
            }
        )
    if cubic_raw_weight != EXPECTED_RAW_COUNTS[2]:
        raise RuntimeError("cubic raw flags do not recover 16275")
    if (
        sum(GROUP_ORDER // len(row["stabilizer"]) for row in cubic_rows)
        != cubic_raw_weight
    ):
        raise RuntimeError("cubic orbit weights do not recover raw flags")

    terminal_rows = []
    quartic_raw_weight = 0
    quartic_transformations = 0
    quartic_choice_distribution = collections.Counter()
    for parent in cubic_rows:
        universal = gf2_universal_bipartite_next(
            parent["signature"][-1],
            ARROWS,
            3,
        )
        choices0 = subspaces_or_empty(universal[0], TARGETS[3][0])
        choices1 = subspaces_or_empty(universal[1], TARGETS[3][1])
        choices = tuple(
            (h0, h1) for h0 in choices0 for h1 in choices1
        )
        quartic_choice_distribution[len(choices)] += 1
        parent_orbit_size = GROUP_ORDER // len(parent["stabilizer"])
        quartic_raw_weight += parent_orbit_size * len(choices)
        classified, transformations = classify_layer(
            choices,
            4,
            parent["stabilizer"],
        )
        quartic_transformations += transformations
        for h4, stabilizer in classified:
            terminal_rows.append(
                {
                    "intersection_dimension": parent[
                        "intersection_dimension"
                    ],
                    "signature": (*parent["signature"], h4),
                    "stabilizer": stabilizer,
                }
            )
    if quartic_raw_weight != EXPECTED_RAW_COUNTS[3]:
        raise RuntimeError("quartic raw flags do not recover 16275")
    if (
        sum(GROUP_ORDER // len(row["stabilizer"]) for row in terminal_rows)
        != quartic_raw_weight
    ):
        raise RuntimeError("terminal orbit weights do not recover raw flags")

    representatives = []
    for row in terminal_rows:
        completed = (*row["signature"], ((), ()))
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
        representatives.append(
            {
                "quadratic_intersection_dimension": row[
                    "intersection_dimension"
                ],
                "signature": serialize_signature(row["signature"]),
                "stabilizer_order": len(row["stabilizer"]),
                "homogeneous_orbit_size": (
                    GROUP_ORDER // len(row["stabilizer"])
                ),
                "stabilizer_matrices": [
                    list(matrix) for matrix in row["stabilizer"]
                ],
                "minimal_relation_dimensions": [
                    [len(layer[0]), len(layer[1])]
                    for layer in minimal
                ],
                "tail_slot_dimension": len(slots),
                "cubic_arrow_gauge_dimension": len(gauge),
                "tail_gauge_quotient_dimension": (
                    len(slots) - len(gauge)
                ),
                "tail_gauge_coset_upper_count": 1
                << (len(slots) - len(gauge)),
            }
        )

    total_tail_cover = sum(
        row["tail_gauge_coset_upper_count"] for row in representatives
    )
    output = {
        "schema": "rank-two-dimension23-p13-gf2-homogeneous-v1",
        "status": "verified-computationally",
        "scope": (
            "all 16275 P13 homogeneous quotient-dual GF(2) flags modulo "
            "the full GL(5,2) arrow-change action"
        ),
        "field": "GF(2)",
        "arrow_counts": list(ARROWS),
        "target_layers": [list(layer) for layer in TARGETS],
        "group": {
            "name": "GL(5,2)",
            "order": GROUP_ORDER,
        },
        "stages": [
            {
                "degree": 2,
                "raw_flag_count": quadratic_weight,
                "flag_orbit_count": len(quadratic_rows),
                "orbits": quadratic_stage_rows,
            },
            {
                "degree": 3,
                "raw_flag_count": cubic_raw_weight,
                "flag_orbit_count": len(cubic_rows),
                "group_transformations": cubic_transformations,
                "parent_rows": cubic_parent_rows,
            },
            {
                "degree": 4,
                "raw_flag_count": quartic_raw_weight,
                "flag_orbit_count": len(terminal_rows),
                "group_transformations": quartic_transformations,
                "local_choice_count_distribution": {
                    str(key): value
                    for key, value in sorted(
                        quartic_choice_distribution.items()
                    )
                },
            },
        ],
        "terminal_raw_flag_count": quartic_raw_weight,
        "terminal_homogeneous_orbit_count": len(terminal_rows),
        "terminal_representatives": representatives,
        "capacity": {
            "total_tail_gauge_cover_upper_count": total_tail_cover,
            "tail_slot_dimension_distribution": {
                str(key): value
                for key, value in sorted(
                    collections.Counter(
                        row["tail_slot_dimension"]
                        for row in representatives
                    ).items()
                )
            },
            "gauge_rank_distribution": {
                str(key): value
                for key, value in sorted(
                    collections.Counter(
                        row["cubic_arrow_gauge_dimension"]
                        for row in representatives
                    ).items()
                )
            },
            "tail_gauge_quotient_dimension_distribution": {
                str(key): value
                for key, value in sorted(
                    collections.Counter(
                        row["tail_gauge_quotient_dimension"]
                        for row in representatives
                    ).items()
                )
            },
        },
        "seconds": time.monotonic() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "stage_counts": [
                    {
                        "degree": row["degree"],
                        "raw": row["raw_flag_count"],
                        "orbits": row["flag_orbit_count"],
                    }
                    for row in output["stages"]
                ],
                "capacity": output["capacity"],
                "seconds": output["seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
