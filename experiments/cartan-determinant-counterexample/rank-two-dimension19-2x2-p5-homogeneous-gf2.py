#!/usr/bin/env python3
"""Exact homogeneous quotient-dual flags for dimension-19 direct (2,2)."""

from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from datetime import datetime
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_image_basis,
    gf2_invertible_column_matrices,
    gf2_standard_basis,
    gf2_subspaces_inside,
    gf2_tensor_endomorphism_columns,
    gf2_universal_bipartite_next,
)


ARROWS = (2, 2)
PROFILES = {
    "P1": ((2, 2), (2, 2), (3, 1), (1, 2), (2, 0), (0, 0), (0, 0), (0, 0)),
    "P2": ((2, 2), (2, 2), (4, 1), (1, 2), (1, 0), (0, 0), (0, 0), (0, 0)),
    "P3": ((2, 2), (2, 3), (3, 1), (1, 1), (2, 0), (0, 0), (0, 0), (0, 0)),
    "P4": ((2, 2), (2, 3), (4, 1), (1, 1), (1, 0), (0, 0), (0, 0), (0, 0)),
    "P5": ((2, 2), (3, 3), (5, 1), (0, 1), (0, 0), (0, 0), (0, 0), (0, 0)),
}


def tensor_columns(*factors: tuple[int, ...]) -> tuple[int, ...]:
    answer = tuple(factors[0])
    for factor in factors[1:]:
        answer = gf2_tensor_endomorphism_columns(answer, factor)
    return answer


@lru_cache(maxsize=None)
def action_columns(
    gx: tuple[int, ...],
    gy: tuple[int, ...],
    start: int,
    degree: int,
) -> tuple[int, ...]:
    factors = []
    vertex = start
    for _ in range(degree):
        factors.append(gx if vertex == 0 else gy)
        vertex = 1 - vertex
    return tensor_columns(*factors)


def canonical_signature(signature, group):
    transformed = []
    for gx, gy in group:
        rows = []
        for degree, (h0, h1) in enumerate(signature, start=1):
            rows.append(
                (
                    gf2_image_basis(action_columns(gx, gy, 0, degree), h0),
                    gf2_image_basis(action_columns(gx, gy, 1, degree), h1),
                )
            )
        transformed.append(tuple(rows))
    return min(transformed)


def enumerate_profile(label: str) -> dict:
    started = time.monotonic()
    full_targets = PROFILES[label]
    last_nonzero_degree = max(
        degree
        for degree, dimensions in enumerate(full_targets, start=1)
        if any(dimensions)
    )
    targets = full_targets[:last_nonzero_degree]
    h1 = (
        gf2_standard_basis(len(bipartite_words(ARROWS, 0, 1))),
        gf2_standard_basis(len(bipartite_words(ARROWS, 1, 1))),
    )
    states = [(h1,)]
    stage_counts = {"1": 1}
    universal_dimension_counts = {}
    for degree in range(1, len(targets)):
        target = targets[degree]
        next_states = []
        dimension_counts: dict[str, int] = {}
        for signature in states:
            universal = gf2_universal_bipartite_next(
                signature[-1],
                ARROWS,
                degree,
            )
            key = f"{len(universal[0])},{len(universal[1])}"
            dimension_counts[key] = dimension_counts.get(key, 0) + 1
            choices0 = gf2_subspaces_inside(universal[0], target[0])
            choices1 = gf2_subspaces_inside(universal[1], target[1])
            for h0 in choices0:
                for h1_space in choices1:
                    next_states.append((*signature, (h0, h1_space)))
        states = next_states
        stage_counts[str(degree + 1)] = len(states)
        universal_dimension_counts[str(degree + 1)] = dimension_counts
        if not states:
            break

    group = tuple(
        (gx, gy)
        for gx in gf2_invertible_column_matrices(2)
        for gy in gf2_invertible_column_matrices(2)
    )
    canonical = {canonical_signature(signature, group) for signature in states}
    return {
        "profile": label,
        "layers": [list(layer) for layer in full_targets],
        "enumerated_through_degree": last_nonzero_degree,
        "raw_homogeneous_flag_count": len(states),
        "arrow_change_orbit_count": len(canonical),
        "stage_raw_flag_counts": stage_counts,
        "universal_dimension_counts_by_stage": universal_dimension_counts,
        "orbit_representatives": [
            [
                {"h0_basis": list(h0), "h1_basis": list(h1_space)}
                for h0, h1_space in signature
            ]
            for signature in sorted(canonical)
        ],
        "elapsed_seconds": time.monotonic() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--profiles",
        default="P5",
        help="comma-separated subset; the canonical run uses P5",
    )
    args = parser.parse_args()
    labels = tuple(args.profiles.split(","))
    if any(label not in PROFILES for label in labels):
        raise ValueError("unknown profile label")
    started = time.monotonic()
    rows = [enumerate_profile(label) for label in labels]
    print(
        json.dumps(
            {
                "run": {
                    "date": datetime.now().astimezone().isoformat(),
                    "command": (
                        "uv run python experiments/"
                        "cartan-determinant-counterexample/"
                        "rank-two-dimension19-2x2-p5-homogeneous-gf2.py "
                        "> data/cartan-determinant-counterexample/"
                        "rank-two-dimension19-2x2-p5-homogeneous-gf2.json"
                    ),
                    "python": platform.python_version(),
                },
                "field": "GF(2)",
                "direct_arrows": list(ARROWS),
                "profiles": rows,
                "elapsed_seconds": time.monotonic() - started,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
