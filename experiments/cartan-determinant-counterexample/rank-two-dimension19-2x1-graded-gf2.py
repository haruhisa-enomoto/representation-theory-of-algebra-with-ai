#!/usr/bin/env python3
"""Complete GF(2) homogeneous ideal flags for direct-(2,1) at dimension 19."""

from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from datetime import datetime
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


ARROWS = (2, 1)
PROFILES = {
    "A": ((2, 1), (1, 2), (2, 1), (1, 1), (2, 1), (1, 1), (1, 0), (0, 0)),
    "B": ((2, 1), (2, 2), (3, 1), (1, 1), (2, 1), (0, 1), (0, 0), (0, 0)),
    "C": ((2, 1), (2, 2), (3, 1), (1, 2), (2, 1), (0, 0), (0, 0), (0, 0)),
    "D": ((2, 1), (2, 2), (4, 1), (1, 1), (1, 1), (0, 1), (0, 0), (0, 0)),
    "E": ((2, 1), (2, 2), (4, 1), (1, 2), (1, 1), (0, 0), (0, 0), (0, 0)),
    "F": ((2, 1), (2, 2), (3, 2), (1, 2), (2, 0), (0, 0), (0, 0), (0, 0)),
    "G": ((2, 1), (2, 2), (4, 2), (1, 2), (1, 0), (0, 0), (0, 0), (0, 0)),
}


def tensor_columns(*factors: tuple[int, ...]) -> tuple[int, ...]:
    answer = tuple(factors[0])
    for factor in factors[1:]:
        answer = gf2_tensor_endomorphism_columns(answer, factor)
    return answer


def action_columns(
    gx: tuple[int, ...],
    start: int,
    degree: int,
) -> tuple[int, ...]:
    factors = []
    vertex = start
    for _ in range(degree):
        factors.append(gx if vertex == 0 else (1,))
        vertex = 1 - vertex
    return tensor_columns(*factors)


def canonical_signature(
    signature: tuple[tuple[tuple[int, ...], tuple[int, ...]], ...],
    group: tuple[tuple[int, ...], ...],
) -> tuple:
    transformed = []
    for gx in group:
        rows = []
        for degree, (h0, h1) in enumerate(signature, start=1):
            rows.append(
                (
                    gf2_image_basis(action_columns(gx, 0, degree), h0),
                    gf2_image_basis(action_columns(gx, 1, degree), h1),
                )
            )
        transformed.append(tuple(rows))
    return min(transformed)


def enumerate_profile(label: str) -> dict:
    started = time.monotonic()
    targets = PROFILES[label]
    h1 = (
        gf2_standard_basis(len(bipartite_words(ARROWS, 0, 1))),
        gf2_standard_basis(len(bipartite_words(ARROWS, 1, 1))),
    )
    states = [(h1,)]
    stage_counts = {"1": 1}
    for degree in range(1, len(targets)):
        target = targets[degree]
        next_states = []
        for signature in states:
            universal = gf2_universal_bipartite_next(
                signature[-1],
                ARROWS,
                degree,
            )
            choices0 = gf2_subspaces_inside(universal[0], target[0])
            choices1 = gf2_subspaces_inside(universal[1], target[1])
            for h0 in choices0:
                for h1_space in choices1:
                    next_states.append((*signature, (h0, h1_space)))
        states = next_states
        stage_counts[str(degree + 1)] = len(states)
        if not states:
            break

    group = gf2_invertible_column_matrices(2)
    canonical = {canonical_signature(signature, group) for signature in states}
    return {
        "profile": label,
        "layers": [list(pair) for pair in targets],
        "raw_homogeneous_flag_count": len(states),
        "arrow_change_orbit_count": len(canonical),
        "stage_raw_flag_counts": stage_counts,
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
        default="ABCDEFG",
        help="subset of profile labels, e.g. CDEF",
    )
    args = parser.parse_args()
    selected = tuple(args.profiles)
    if any(label not in PROFILES for label in selected):
        raise ValueError("unknown profile label")
    started = time.monotonic()
    rows = [enumerate_profile(label) for label in selected]
    print(
        json.dumps(
            {
                "run": {
                    "date": datetime.now().astimezone().isoformat(),
                    "command": (
                        "uv run python "
                        "experiments/cartan-determinant-counterexample/"
                        "rank-two-dimension19-2x1-graded-gf2.py "
                        "> data/cartan-determinant-counterexample/"
                        "rank-two-dimension19-2x1-graded-gf2.json"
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
