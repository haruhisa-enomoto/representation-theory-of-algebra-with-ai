#!/usr/bin/env python3
"""Measure homogeneous GF(2) flag costs for a numerical profile frontier."""

from __future__ import annotations

import argparse
import collections
import itertools
import json
import math
import shlex
import sys
import time
from functools import lru_cache
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_image_basis,
    gf2_invertible_column_matrices,
    gf2_minimal_bipartite_relation_layers,
    gf2_standard_basis,
    gf2_subspaces_inside,
    gf2_tensor_endomorphism_columns,
    gf2_universal_bipartite_next,
)


def gl_order(dimension: int) -> int:
    return math.prod(
        (1 << dimension) - (1 << index)
        for index in range(dimension)
    )


def gaussian_binomial_two(dimension: int, subspace_dimension: int) -> int:
    if not 0 <= subspace_dimension <= dimension:
        return 0
    numerator = math.prod(
        (1 << dimension) - (1 << index)
        for index in range(subspace_dimension)
    )
    denominator = math.prod(
        (1 << subspace_dimension) - (1 << index)
        for index in range(subspace_dimension)
    )
    return numerator // denominator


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
                    action_columns(g0, g1, 0, degree),
                    layer[0],
                ),
                gf2_image_basis(
                    action_columns(g0, g1, 1, degree),
                    layer[1],
                ),
            )
            for degree, layer in enumerate(signature, start=1)
        )
        for g0, g1 in group
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--overlap", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--dimension", type=int, default=23)
    parser.add_argument("--materialize-limit", type=int, default=100_000)
    parser.add_argument("--orbit-work-limit", type=int, default=5_000_000)
    parser.add_argument(
        "--include-label",
        action="append",
        default=[],
        help="restrict to one or more exact profile labels",
    )
    args = parser.parse_args()

    data = json.loads(args.overlap.read_text())
    rows = []
    for source in data["profiles"]:
        if not source["final_survivor"]:
            continue
        if args.include_label and source["label"] not in args.include_label:
            continue
        if not source["label"].startswith(f"D{args.dimension}-"):
            raise ValueError("profile label and requested dimension disagree")
        started = time.monotonic()
        targets = tuple(tuple(layer) for layer in source["source_layers"])
        arrows = targets[0]
        h1 = (
            gf2_standard_basis(len(bipartite_words(arrows, 0, 1))),
            gf2_standard_basis(len(bipartite_words(arrows, 1, 1))),
        )
        states = [(h1,)]
        stages = [
            {
                "degree": 1,
                "target_dimensions": list(arrows),
                "raw_output_count": 1,
                "materialized": True,
            }
        ]
        completed = True
        for degree in range(1, len(targets)):
            target = targets[degree]
            raw_count = 0
            universal_dimensions = collections.Counter()
            choice_counts = collections.Counter()
            universal_rows = []
            for signature in states:
                universal = gf2_universal_bipartite_next(
                    signature[-1],
                    arrows,
                    degree,
                )
                dimensions = (len(universal[0]), len(universal[1]))
                universal_dimensions[dimensions] += 1
                choice_count = (
                    gaussian_binomial_two(dimensions[0], target[0])
                    * gaussian_binomial_two(dimensions[1], target[1])
                )
                choice_counts[choice_count] += 1
                raw_count += choice_count
                universal_rows.append((signature, universal))
            materialized = raw_count <= args.materialize_limit
            next_states = []
            if materialized:
                cached_choices = {}
                for signature, universal in universal_rows:
                    keys = (
                        (universal[0], target[0]),
                        (universal[1], target[1]),
                    )
                    for key in keys:
                        if key not in cached_choices:
                            cached_choices[key] = gf2_subspaces_inside(*key)
                    choices0 = cached_choices[keys[0]]
                    choices1 = cached_choices[keys[1]]
                    next_states.extend(
                        (*signature, (space0, space1))
                        for space0, space1 in itertools.product(
                            choices0,
                            choices1,
                        )
                    )
            stages.append(
                {
                    "degree": degree + 1,
                    "target_dimensions": list(target),
                    "raw_output_count": raw_count,
                    "universal_dimension_counts": {
                        f"{left},{right}": count
                        for (left, right), count in sorted(
                            universal_dimensions.items()
                        )
                    },
                    "choice_count_distribution": {
                        str(count): multiplicity
                        for count, multiplicity in sorted(
                            choice_counts.items()
                        )
                    },
                    "materialized": materialized,
                }
            )
            if not materialized:
                completed = False
                break
            states = next_states

        group_order = gl_order(arrows[0]) * gl_order(arrows[1])
        raw_flags = len(states) if completed else None
        orbit_count = None
        orbit_representatives = None
        orbit_work = (
            None if raw_flags is None else raw_flags * group_order
        )
        if raw_flags is not None and orbit_work <= args.orbit_work_limit:
            group = tuple(
                (tuple(g0), tuple(g1))
                for g0 in gf2_invertible_column_matrices(arrows[0])
                for g1 in gf2_invertible_column_matrices(arrows[1])
            )
            if len(group) != group_order:
                raise AssertionError("arrow-change group order changed")
            canonical = {
                canonical_signature(signature, group)
                for signature in states
            }
            orbit_count = len(canonical)
            orbit_representatives = []
            for signature in sorted(canonical):
                completed_signature = (*signature, ((), ()))
                minimal = gf2_minimal_bipartite_relation_layers(
                    completed_signature,
                    arrows,
                )
                slots = gf2_bipartite_tail_slots(
                    completed_signature,
                    minimal,
                    arrows,
                )
                gauge = gf2_bipartite_arrow_lift_gauge_basis(
                    completed_signature,
                    arrows,
                    slots,
                )
                orbit_representatives.append(
                    {
                        "signature": [
                            {
                                "h0_basis": list(layer[0]),
                                "h1_basis": list(layer[1]),
                            }
                            for layer in signature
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
        rows.append(
            {
                "label": source["label"],
                "cartan": source["cartan"],
                "arrow_pair": source["arrow_pair"],
                "source_layers": source["source_layers"],
                "completed": completed,
                "raw_homogeneous_flag_count": raw_flags,
                "first_unmaterialized_count": (
                    None if completed else stages[-1]["raw_output_count"]
                ),
                "arrow_change_group_order": group_order,
                "arrow_change_orbit_count": orbit_count,
                "orbit_representatives": orbit_representatives,
                "arrow_change_orbit_work": orbit_work,
                "raw_orbit_lower_bound": (
                    None
                    if raw_flags is None
                    else math.ceil(raw_flags / group_order)
                ),
                "stages": stages,
                "seconds": time.monotonic() - started,
            }
        )

    rows.sort(
        key=lambda row: (
            row["first_unmaterialized_count"]
            if row["first_unmaterialized_count"] is not None
            else row["raw_homogeneous_flag_count"],
            row["label"],
        )
    )
    output = {
        "schema": (
            f"rank-two-dimension{args.dimension}-gldim5-gf2-cost-v1"
        ),
        "status": "verified-computationally",
        "scope": (
            "raw homogeneous quotient-dual flags over GF(2) for requested "
            f"final dimension-{args.dimension} profiles "
            + ", ".join(args.include_label)
            if args.include_label
            else (
                "raw homogeneous quotient-dual flags over GF(2) for every "
                f"final dimension-{args.dimension} arbitrary-field "
                "numerical profile"
            )
        ),
        "dimension": args.dimension,
        "materialize_limit": args.materialize_limit,
        "command": "uv run python " + shlex.join(sys.argv),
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
                    "first_unmaterialized_count": row[
                        "first_unmaterialized_count"
                    ],
                    "stage_counts": [
                        stage["raw_output_count"] for stage in row["stages"]
                    ],
                    "arrow_change_group_order": row[
                        "arrow_change_group_order"
                    ],
                    "arrow_change_orbit_count": row[
                        "arrow_change_orbit_count"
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
