#!/usr/bin/env python3
"""Exact GF(2) homogeneous flags for the dimension-19 direct-(3,1) cell."""

from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from collections import Counter
from datetime import datetime
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
AUDIT = (
    ROOT
    / "data"
    / "cartan-determinant-counterexample"
    / "rank-two-dimension19-profile-audit.json"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_image_basis,
    gf2_invertible_column_matrices,
    gf2_minimal_bipartite_relation_layers,
    gf2_subspaces_inside,
    gf2_tensor_endomorphism_columns,
    gf2_universal_bipartite_next,
)


ARROWS = (3, 1)


def tensor_columns(*factors: tuple[int, ...]) -> tuple[int, ...]:
    answer = tuple(factors[0])
    for factor in factors[1:]:
        answer = gf2_tensor_endomorphism_columns(answer, factor)
    return answer


@lru_cache(maxsize=None)
def action_columns(
    forward_change: tuple[int, ...],
    start: int,
    degree: int,
) -> tuple[int, ...]:
    factors = []
    vertex = start
    for _ in range(degree):
        factors.append(forward_change if vertex == 0 else (1,))
        vertex = 1 - vertex
    return tensor_columns(*factors)


def transform_signature(signature, forward_change):
    return tuple(
        (
            gf2_image_basis(
                action_columns(forward_change, 0, degree),
                h0,
            ),
            gf2_image_basis(
                action_columns(forward_change, 1, degree),
                h1,
            ),
        )
        for degree, (h0, h1) in enumerate(signature, start=1)
    )


def arrow_change_orbits(states):
    group = gf2_invertible_column_matrices(3)
    universe = frozenset(states)
    remaining = set(states)
    representatives = []
    orbit_size_counts = Counter()
    while remaining:
        seed = min(remaining)
        orbit = frozenset(
            transform_signature(seed, forward_change)
            for forward_change in group
        )
        if not orbit <= universe:
            raise RuntimeError("the enumerated flag set is not GL(3,2)-stable")
        representatives.append(min(orbit))
        orbit_size_counts[len(orbit)] += 1
        remaining.difference_update(orbit)
    return tuple(sorted(representatives)), dict(sorted(orbit_size_counts.items()))


def tail_box(signature):
    truncated = (*signature, ((), ()))
    minimal = gf2_minimal_bipartite_relation_layers(truncated, ARROWS)
    slots = []
    for degree in range(2, len(truncated) + 1):
        for start in (0, 1):
            relation_count = len(minimal[degree - 1][start])
            if not relation_count:
                continue
            for target_degree in range(degree + 2, len(truncated) + 1, 2):
                target_dimension = len(truncated[target_degree - 1][start])
                if target_dimension:
                    slots.append(
                        {
                            "leading_degree": degree,
                            "start": start,
                            "minimal_relation_count": relation_count,
                            "target_degree": target_degree,
                            "target_dimension": target_dimension,
                            "coordinate_count": relation_count * target_dimension,
                        }
                    )
    coordinate_count = sum(slot["coordinate_count"] for slot in slots)
    return {
        "minimal_relation_dimensions": [
            [len(layer[0]), len(layer[1])] for layer in minimal
        ],
        "tail_blocks": slots,
        "tail_coordinate_count": coordinate_count,
        "projected_tail_assignment_count": 1 << coordinate_count,
    }


def enumerate_profile(record):
    started = time.monotonic()
    full_targets = tuple(tuple(layer) for layer in record["layers"])
    last_nonzero_degree = max(
        degree
        for degree, dimensions in enumerate(full_targets, start=1)
        if any(dimensions)
    )
    targets = full_targets[:last_nonzero_degree]
    h1 = (
        tuple(1 << index for index in reversed(range(ARROWS[0]))),
        (1,),
    )
    assert (len(h1[0]), len(h1[1])) == targets[0]
    states = [(h1,)]
    stage_counts = {"1": 1}
    stage_elapsed_seconds = {"1": 0.0}
    universal_dimension_counts = {}
    for degree in range(1, len(targets)):
        stage_started = time.monotonic()
        target = targets[degree]
        next_states = []
        dimensions = Counter()
        for signature in states:
            universal = gf2_universal_bipartite_next(
                signature[-1],
                ARROWS,
                degree,
            )
            dimensions[f"{len(universal[0])},{len(universal[1])}"] += 1
            choices0 = gf2_subspaces_inside(universal[0], target[0])
            choices1 = gf2_subspaces_inside(universal[1], target[1])
            for h0 in choices0:
                for h1_space in choices1:
                    next_states.append((*signature, (h0, h1_space)))
        states = next_states
        stage = str(degree + 1)
        stage_counts[stage] = len(states)
        stage_elapsed_seconds[stage] = time.monotonic() - stage_started
        universal_dimension_counts[stage] = dict(sorted(dimensions.items()))
        if not states:
            break

    orbit_started = time.monotonic()
    representatives, orbit_size_counts = (
        arrow_change_orbits(states) if states else ((), {})
    )
    orbit_elapsed_seconds = time.monotonic() - orbit_started
    orbit_rows = []
    tail_coordinate_counts = Counter()
    projected_assignment_count = 0
    for orbit_index, signature in enumerate(representatives, start=1):
        box = tail_box(signature)
        tail_coordinate_counts[box["tail_coordinate_count"]] += 1
        projected_assignment_count += box["projected_tail_assignment_count"]
        orbit_rows.append(
            {
                "graded_orbit_index": orbit_index,
                "signature": [
                    {
                        "h0_basis": list(h0),
                        "h1_basis": list(h1_space),
                    }
                    for h0, h1_space in signature
                ],
                **box,
            }
        )
    return {
        "profile_index": record["profile_index"],
        "audit_category": record["first_structural_category"],
        "layers": record["layers"],
        "enumerated_through_degree": last_nonzero_degree,
        "stage_raw_flag_counts": stage_counts,
        "stage_elapsed_seconds": stage_elapsed_seconds,
        "universal_dimension_counts_by_stage": universal_dimension_counts,
        "realized_over_gf2": bool(states),
        "raw_homogeneous_flag_count": len(states),
        "arrow_change_orbit_count": len(representatives),
        "orbit_size_distribution": {
            str(size): count for size, count in orbit_size_counts.items()
        },
        "tail_coordinate_count_distribution": {
            str(coordinates): count
            for coordinates, count in sorted(tail_coordinate_counts.items())
        },
        "projected_tail_assignment_count_before_filtered_gauge": (
            projected_assignment_count
        ),
        "orbit_enumeration_elapsed_seconds": orbit_elapsed_seconds,
        "orbit_representatives": orbit_rows,
        "elapsed_seconds": time.monotonic() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--profiles",
        help="comma-separated canonical profile indices; default is all residuals",
    )
    args = parser.parse_args()
    audit = json.loads(AUDIT.read_text(encoding="utf-8"))
    all_direct = audit["profiles"]["3,1"]
    assert len(all_direct) == 23
    residual = tuple(
        row
        for row in all_direct
        if row["first_structural_category"] == "structural_residual"
    )
    assert len(residual) == 20
    assert {
        row["profile_index"]
        for row in all_direct
        if row["first_structural_category"] == "tensor_capacity_impossible"
    } == {4, 5}
    assert {
        row["profile_index"]
        for row in all_direct
        if row["first_structural_category"] == "positive_grading"
    } == {23}
    selected = (
        None
        if args.profiles is None
        else {int(value) for value in args.profiles.split(",")}
    )
    records = tuple(
        row
        for row in residual
        if selected is None or row["profile_index"] in selected
    )
    if selected is not None and {row["profile_index"] for row in records} != selected:
        raise ValueError("selection includes a nonresidual or unknown profile")

    started = time.monotonic()
    rows = [enumerate_profile(record) for record in records]
    print(
        json.dumps(
            {
                "run": {
                    "date": datetime.now().astimezone().isoformat(),
                    "command": (
                        "uv run python experiments/"
                        "cartan-determinant-counterexample/"
                        "rank-two-dimension19-3x1-homogeneous-gf2.py "
                        "> data/cartan-determinant-counterexample/"
                        "rank-two-dimension19-3x1-homogeneous-gf2.json"
                    ),
                    "python": platform.python_version(),
                },
                "field": "GF(2)",
                "direct_arrows": list(ARROWS),
                "source_profile_audit": str(AUDIT.relative_to(ROOT)),
                "canonical_direct_profile_count": len(all_direct),
                "excluded_profile_indices": {
                    "tensor_capacity_impossible": [4, 5],
                    "positive_grading": [23],
                },
                "residual_profile_indices": [
                    row["profile_index"] for row in residual
                ],
                "selected_profile_indices": [
                    row["profile_index"] for row in records
                ],
                "profiles": rows,
                "elapsed_seconds": time.monotonic() - started,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
