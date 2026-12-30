#!/usr/bin/env python3
"""Compute exact homogeneous orbits and filtered-tail capacities for P112."""

from __future__ import annotations

import argparse
import collections
import itertools
import json
import platform
import shlex
import sys
import time
from dataclasses import asdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_complement_basis,
    gf2_invertible_column_matrices,
    gf2_minimal_bipartite_relation_layers,
    gf2_span,
    gf2_standard_basis,
    gf2_subspaces_inside,
    gf2_universal_bipartite_next,
)
from lib.cartan_rank_two.d24_multitail import (  # noqa: E402
    ARROWS,
    GROUP_ORDER,
    all_same_parity_tail_slots,
    row_templates,
    serialize_signature,
    transform_signature,
)


LABEL = "D24-S04-(2,2)-P112"
LAYERS = (
    (2, 2),
    (3, 2),
    (2, 3),
    (1, 2),
    (2, 1),
    (0, 2),
)
EXPECTED_RAW_FLAGS = 63


def homogeneous_flags():
    first = (
        gf2_standard_basis(len(bipartite_words(ARROWS, 0, 1))),
        gf2_standard_basis(len(bipartite_words(ARROWS, 1, 1))),
    )
    states = ((first,),)
    stages = [{"degree": 1, "raw_output_count": 1}]
    for degree, target in enumerate(LAYERS[1:], start=2):
        next_states = []
        universal_dimensions = collections.Counter()
        choice_counts = collections.Counter()
        cache = {}
        for signature in states:
            universal = gf2_universal_bipartite_next(
                signature[-1],
                ARROWS,
                degree - 1,
            )
            universal_dimensions[
                (len(universal[0]), len(universal[1]))
            ] += 1
            choices = []
            for start in (0, 1):
                key = (universal[start], target[start])
                if key not in cache:
                    cache[key] = gf2_subspaces_inside(*key)
                choices.append(cache[key])
            choice_counts[len(choices[0]) * len(choices[1])] += 1
            next_states.extend(
                (*signature, (left, right))
                for left, right in itertools.product(*choices)
            )
        states = tuple(next_states)
        stages.append(
            {
                "degree": degree,
                "target_dimensions": list(target),
                "raw_output_count": len(states),
                "universal_dimension_counts": {
                    f"{left},{right}": count
                    for (left, right), count in sorted(
                        universal_dimensions.items()
                    )
                },
                "choice_count_distribution": {
                    str(choice): count
                    for choice, count in sorted(choice_counts.items())
                },
            }
        )
    if len(states) != EXPECTED_RAW_FLAGS:
        raise RuntimeError(
            f"expected {EXPECTED_RAW_FLAGS} raw flags, got {len(states)}"
        )
    return states, stages


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    started = time.perf_counter()
    flags, homogeneous_stages = homogeneous_flags()
    group = tuple(
        (tuple(g0), tuple(g1))
        for g0 in gf2_invertible_column_matrices(ARROWS[0])
        for g1 in gf2_invertible_column_matrices(ARROWS[1])
    )
    if len(group) != GROUP_ORDER:
        raise RuntimeError("GL(2,2)^2 order changed")

    orbits = collections.defaultdict(list)
    for signature in flags:
        canonical = min(
            transform_signature(signature, g0, g1) for g0, g1 in group
        )
        orbits[canonical].append(signature)

    orbit_rows = []
    for orbit_index, (nonzero_signature, members) in enumerate(
        sorted(orbits.items()),
        start=1,
    ):
        orbit_size = len(members)
        stabilizer = tuple(
            (g0, g1)
            for g0, g1 in group
            if transform_signature(nonzero_signature, g0, g1)
            == nonzero_signature
        )
        if orbit_size * len(stabilizer) != GROUP_ORDER:
            raise RuntimeError("homogeneous orbit-stabilizer failed")

        signature = (*nonzero_signature, ((), ()))
        minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
        relation_degrees = tuple(range(2, len(minimal) + 1))
        one_jump_slots = gf2_bipartite_tail_slots(
            signature,
            minimal,
            ARROWS,
            relation_degrees=relation_degrees,
        )
        one_jump_gauge = gf2_bipartite_arrow_lift_gauge_basis(
            signature,
            ARROWS,
            one_jump_slots,
        )
        one_jump_complement = gf2_complement_basis(
            gf2_standard_basis(len(one_jump_slots)),
            one_jump_gauge,
        )
        one_jump_gauge_cover = len(gf2_span(one_jump_complement))

        full_slots = all_same_parity_tail_slots(signature, minimal)
        target_counts = collections.Counter(
            slot.target_degree for slot in full_slots
        )
        template_counts = {
            str(target_degree): len(
                row_templates(minimal, full_slots, target_degree)
            )
            for target_degree in sorted(target_counts)
        }
        orbit_rows.append(
            {
                "homogeneous_orbit": orbit_index,
                "raw_flag_weight": orbit_size,
                "homogeneous_stabilizer_order": len(stabilizer),
                "signature": serialize_signature(nonzero_signature),
                "minimal_relation_dimensions": [
                    [len(layer[0]), len(layer[1])] for layer in minimal
                ],
                "one_jump": {
                    "tail_slot_count": len(one_jump_slots),
                    "raw_tail_assignment_count": 1 << len(one_jump_slots),
                    "cubic_arrow_gauge_rank": len(one_jump_gauge),
                    "gauge_quotient_dimension": (
                        len(one_jump_slots) - len(one_jump_gauge)
                    ),
                    "gauge_cover_count": one_jump_gauge_cover,
                    "warning": (
                        "first d-to-d+2 jumps only; not the complete "
                        "filtered cover"
                    ),
                },
                "full_multi_jump": {
                    "tail_slot_count": len(full_slots),
                    "raw_tail_assignment_count": 1 << len(full_slots),
                    "tail_slot_count_by_target_degree": {
                        str(degree): count
                        for degree, count in sorted(target_counts.items())
                    },
                    "row_template_count_by_target_degree": template_counts,
                    "tail_slots": [asdict(slot) for slot in full_slots],
                },
            }
        )

    if sum(row["raw_flag_weight"] for row in orbit_rows) != len(flags):
        raise RuntimeError("homogeneous orbits do not exhaust raw flags")

    output = {
        "schema": "rank-two-dimension24-p112-gf2-capacity-v1",
        "status": "verified-computationally",
        "scope": (
            "all homogeneous flags and exact arrow-change orbits, with "
            "one-jump and complete same-parity multi-jump tail capacities"
        ),
        "label": LABEL,
        "field": "GF(2)",
        "layers": [list(layer) for layer in LAYERS],
        "homogeneous_stages": homogeneous_stages,
        "homogeneous": {
            "raw_flag_count": len(flags),
            "arrow_change_group_order": len(group),
            "orbit_count": len(orbit_rows),
            "orbit_size_distribution": dict(
                sorted(
                    collections.Counter(
                        row["raw_flag_weight"] for row in orbit_rows
                    ).items()
                )
            ),
        },
        "orbits": orbit_rows,
        "software": {
            "python": platform.python_version(),
        },
        "seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "homogeneous": output["homogeneous"],
                "orbit_costs": [
                    {
                        "homogeneous_orbit": row["homogeneous_orbit"],
                        "raw_flag_weight": row["raw_flag_weight"],
                        "stabilizer": row[
                            "homogeneous_stabilizer_order"
                        ],
                        "one_jump": row["one_jump"],
                        "full_multi_jump": {
                            key: value
                            for key, value in row[
                                "full_multi_jump"
                            ].items()
                            if key != "tail_slots"
                        },
                    }
                    for row in orbit_rows
                ],
                "seconds": output["seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
