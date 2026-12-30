#!/usr/bin/env python3
"""Measure raw homogeneous GF(2) flags for selected rank-two profiles."""

from __future__ import annotations

import argparse
import itertools
import json
import sys
import time
from collections import Counter
from functools import lru_cache
from pathlib import Path


ROOT = next(
    candidate
    for candidate in Path(__file__).resolve().parents
    if (candidate / "pyproject.toml").is_file()
)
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


def canonical_signature(signature, group):
    return min(
        tuple(
            (
                gf2_image_basis(
                    action_columns(g0, g1, 0, degree), layer[0]
                ),
                gf2_image_basis(
                    action_columns(g0, g1, 1, degree), layer[1]
                ),
            )
            for degree, layer in enumerate(signature, start=1)
        )
        for g0, g1 in group
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--materialize-limit", type=int, default=100_000)
    args = parser.parse_args()

    data = json.loads(args.input.read_text())
    rows = []
    for source in data["profiles"]:
        if not source["two_sided_survivor"]:
            continue
        started = time.monotonic()
        targets = tuple(tuple(layer) for layer in source["source_layers"])
        last_nonzero = max(
            degree
            for degree, target in enumerate(targets, start=1)
            if any(target)
        )
        targets = targets[:last_nonzero]
        arrows = targets[0]
        h1 = (
            gf2_standard_basis(len(bipartite_words(arrows, 0, 1))),
            gf2_standard_basis(len(bipartite_words(arrows, 1, 1))),
        )
        states = [(h1,)]
        stage_rows = [
            {
                "degree": 1,
                "materialized_input_states": 1,
                "raw_output_count": 1,
                "materialized": True,
            }
        ]
        completed = True
        for degree in range(1, len(targets)):
            target = targets[degree]
            count = 0
            universal_dimensions = Counter()
            choice_counts = Counter()
            cached_choices = {}
            next_states = []
            for signature in states:
                universal = gf2_universal_bipartite_next(
                    signature[-1], arrows, degree
                )
                dims = (len(universal[0]), len(universal[1]))
                universal_dimensions[dims] += 1
                key0 = (universal[0], target[0])
                key1 = (universal[1], target[1])
                if key0 not in cached_choices:
                    cached_choices[key0] = gf2_subspaces_inside(
                        universal[0], target[0]
                    )
                if key1 not in cached_choices:
                    cached_choices[key1] = gf2_subspaces_inside(
                        universal[1], target[1]
                    )
                choices0 = cached_choices[key0]
                choices1 = cached_choices[key1]
                choices = len(choices0) * len(choices1)
                choice_counts[choices] += 1
                count += choices
                if count <= args.materialize_limit:
                    next_states.extend(
                        (*signature, (h0, h1_space))
                        for h0, h1_space in itertools.product(
                            choices0, choices1
                        )
                    )
            materialized = count <= args.materialize_limit
            stage_rows.append(
                {
                    "degree": degree + 1,
                    "target_dimensions": list(target),
                    "materialized_input_states": len(states),
                    "raw_output_count": count,
                    "universal_dimension_counts": {
                        f"{left},{right}": value
                        for (left, right), value in sorted(
                            universal_dimensions.items()
                        )
                    },
                    "choice_count_distribution": {
                        str(key): value
                        for key, value in sorted(choice_counts.items())
                    },
                    "materialized": materialized,
                }
            )
            if not materialized:
                completed = False
                break
            states = next_states

        if completed:
            group = tuple(
                (g0, g1)
                for g0 in gf2_invertible_column_matrices(arrows[0])
                for g1 in gf2_invertible_column_matrices(arrows[1])
            )
            canonical = {
                canonical_signature(signature, group) for signature in states
            }
            orbit_count = len(canonical)
            orbit_representatives = [
                [
                    {
                        "h0_basis": list(layer[0]),
                        "h1_basis": list(layer[1]),
                    }
                    for layer in signature
                ]
                for signature in sorted(canonical)
            ]
        else:
            orbit_count = None
            orbit_representatives = None
        rows.append(
            {
                "label": source["label"],
                "layers": source["source_layers"],
                "last_nonzero_degree": last_nonzero,
                "completed": completed,
                "raw_homogeneous_flag_count": len(states) if completed else None,
                "arrow_change_orbit_count": orbit_count,
                "orbit_representatives": orbit_representatives,
                "first_unmaterialized_count": (
                    None if completed else stage_rows[-1]["raw_output_count"]
                ),
                "stages": stage_rows,
                "seconds": time.monotonic() - started,
            }
        )

    output = {
        "schema": "rank-two-gf2-homogeneous-flag-cost-v1",
        "status": "verified-computationally",
        "scope": (
            "every input profile marked as a two-sided survivor, over GF(2)"
        ),
        "input": args.input.name,
        "materialize_limit": args.materialize_limit,
        "profiles": rows,
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            [
                {
                    "label": row["label"],
                    "completed": row["completed"],
                    "raw_homogeneous_flag_count": row[
                        "raw_homogeneous_flag_count"
                    ],
                    "arrow_change_orbit_count": row[
                        "arrow_change_orbit_count"
                    ],
                    "first_unmaterialized_count": row[
                        "first_unmaterialized_count"
                    ],
                    "stage_counts": [
                        stage["raw_output_count"] for stage in row["stages"]
                    ],
                    "seconds": row["seconds"],
                }
                for row in rows
            ],
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
