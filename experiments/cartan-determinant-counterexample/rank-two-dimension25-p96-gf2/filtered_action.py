#!/usr/bin/env python3
"""Compute the exact dual-annihilator filtered action on one P96 orbit."""

from __future__ import annotations

import argparse
import json
import platform
import shlex
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    FilteredTailSlot,
    filtered_action_components,
    filtered_annihilator_permutation,
    filtered_ideal_class_space,
)
from lib.cartan_rank_two import d25_filtered_cover as cover  # noqa: E402


P96 = cover.D25FilteredProfile(
    label="D25-S15-(3,2)-P96",
    arrows=(3, 2),
    arrow_names=(("x0", "x1", "x2"), ("y0", "y1")),
    layers=((3, 2), (2, 5), (5, 1), (1, 1), (1, 1), (1, 0)),
    radical_zero_degree=7,
    lift_degrees=(3, 5),
    raw_flags=19_047,
    homogeneous_orbits=62,
    stabilizer_order=1,
    tail_bits=0,
    raw_tails=0,
    schema="rank-two-dimension25-p96-gf2-action-v1",
    candidate_schema="rank-two-dimension25-p96-gf2-candidate-v1",
    scope="one selected P96 homogeneous orbit and every exact flat tail",
)


def freeze_minimal(rows):
    return tuple(
        (tuple(layer[0]), tuple(layer[1]))
        for layer in rows
    )


def direct_check(
    space,
    minimal,
    cover_slots,
    tail: int,
    images,
    target_index: int,
) -> None:
    transformed = cover.transform_relations(
        cover.filtered_relation_components(
            minimal,
            cover_slots,
            tail,
        ),
        images,
    )
    signature = cover.truncated_ideal_signature(transformed)
    if signature != space.ideal_signatures[target_index]:
        raise RuntimeError("dual action and direct transformed ideal differ")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cost", required=True, type=Path)
    parser.add_argument("--staged", required=True, type=Path)
    parser.add_argument("--structural", required=True, type=Path)
    parser.add_argument("--orbit", required=True, type=int)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--generator-limit", type=int)
    args = parser.parse_args()
    started = time.perf_counter()
    cover._activate_profile(P96)

    cost = json.loads(args.cost.read_text())
    profile = next(
        row for row in cost["profiles"] if row["label"] == P96.label
    )
    if not 1 <= args.orbit <= len(profile["orbits"]):
        raise ValueError("orbit is out of range")
    source = profile["orbits"][args.orbit - 1]
    staged = json.loads(args.staged.read_text())
    staged_row = next(
        row
        for row in staged["orbits"]
        if int(row["homogeneous_orbit"]) == args.orbit
    )
    structural = json.loads(args.structural.read_text())
    structural_row = next(
        row
        for row in structural["orbits"]
        if int(row["homogeneous_orbit"]) == args.orbit
    )

    nonzero_signature = cover.deserialize_signature(source["signature"])
    signature = (*nonzero_signature, ((), ()))
    minimal = freeze_minimal(source["minimal_relation_layers"])
    cover_slots = tuple(
        cover.MultiTailSlot(**row)
        for row in source["full_multi_jump"]["tail_slots"]
    )
    action_slots = tuple(
        FilteredTailSlot(**row)
        for row in source["full_multi_jump"]["tail_slots"]
    )
    tails = tuple(sorted(map(int, staged_row["terminal_flat_tails"])))
    space = filtered_ideal_class_space(
        P96.arrows,
        minimal,
        action_slots,
        tails,
        max_degree=P96.radical_zero_degree - 1,
        expected_quotient_dimension=25,
    )
    expected_classes = tuple(
        tuple(map(int, row))
        for row in structural_row["equality_classes"]
    )
    if {
        frozenset(row) for row in space.equality_classes
    } != {
        frozenset(row) for row in expected_classes
    }:
        raise RuntimeError("structural and action ideal classes differ")

    cover.EXPECTED_STABILIZER_ORDER = int(
        source["homogeneous_stabilizer_order"]
    )
    generators, stabilizer_order, stabilizer_generator_count = (
        cover.generator_rows(signature, nonzero_signature)
    )
    selected_generators = generators
    if args.generator_limit is not None:
        if args.generator_limit < 1:
            raise ValueError("generator limit must be positive")
        selected_generators = generators[: args.generator_limit]

    permutations = []
    action_rows = []
    for generator_index, generator in enumerate(
        selected_generators,
        start=1,
    ):
        generator_started = time.perf_counter()
        images = generator["arrow_images"]
        permutation = filtered_annihilator_permutation(space, images)
        check_indices = tuple(
            sorted(
                {
                    0,
                    space.class_count // 2,
                    space.class_count - 1,
                }
            )
        )
        direct_checks = []
        for source_index in check_indices:
            tail = space.representatives[source_index]
            target_index = permutation[source_index]
            direct_check(
                space,
                minimal,
                cover_slots,
                tail,
                images,
                target_index,
            )
            direct_checks.append(
                {
                    "source_ideal_class": source_index,
                    "source_tail": tail,
                    "target_ideal_class": target_index,
                }
            )
        permutations.append(permutation)
        action_rows.append(
            {
                **{
                    key: value
                    for key, value in generator.items()
                    if key != "arrow_images"
                },
                "arrow_images": cover.serializable_images(images),
                "ideal_class_action": list(permutation),
                "direct_ideal_checks": direct_checks,
                "seconds": time.perf_counter() - generator_started,
            }
        )
        print(
            json.dumps(
                {
                    "orbit": args.orbit,
                    "generator": generator_index,
                    "total_generators": len(selected_generators),
                    "name": generator["name"],
                    "seconds": action_rows[-1]["seconds"],
                }
            ),
            flush=True,
        )

    components = filtered_action_components(
        space.class_count,
        tuple(permutations),
    )
    category_by_tail = {
        int(row["tail"]): row["category"]
        for row in structural_row["structural_rows"]
    }
    filtered_orbits = []
    residual_orbits = []
    for filtered_orbit, component in enumerate(components, start=1):
        component_tails = tuple(
            sorted(
                tail
                for class_index in component
                for tail in space.equality_classes[class_index]
            )
        )
        closed = tuple(
            tail
            for tail in component_tails
            if category_by_tail[tail] != "qpa_residual"
        )
        row = {
            "filtered_orbit": filtered_orbit,
            "ideal_class_indices": list(component),
            "raw_tails": list(component_tails),
            "raw_tail_weight": len(component_tails),
            "structural_witness_tail": closed[0] if closed else None,
            "requires_qpa": not closed,
            "representative_tail": component_tails[0],
        }
        filtered_orbits.append(row)
        if row["requires_qpa"]:
            residual_orbits.append(row)

    complete = len(selected_generators) == len(generators)
    output = {
        "schema": "rank-two-dimension25-p96-gf2-action-v1",
        "status": "verified-computationally" if complete else "pilot",
        "complete": complete,
        "scope": {
            "label": P96.label,
            "field": "GF(2)",
            "homogeneous_orbit": args.orbit,
        },
        "sources": {
            "cost": str(args.cost),
            "staged": str(args.staged),
            "structural": str(args.structural),
        },
        "counts": {
            "exact_target_raw_tails": len(tails),
            "equal_ideal_classes": space.class_count,
            "annihilator_dimension": len(
                space.annihilator_signatures[0]
            ),
            "path_ambient_dimension": space.ambient_dimension,
            "homogeneous_stabilizer_order": stabilizer_order,
            "homogeneous_stabilizer_generator_count": (
                stabilizer_generator_count
            ),
            "available_action_generators": len(generators),
            "checked_action_generators": len(selected_generators),
            "filtered_isomorphism_orbits": len(components),
            "structurally_closed_filtered_orbits": (
                len(components) - len(residual_orbits)
            ),
            "qpa_residual_filtered_orbits": len(residual_orbits),
            "qpa_residual_raw_tail_weight": sum(
                row["raw_tail_weight"] for row in residual_orbits
            ),
        },
        "equality_classes": [
            {
                "ideal_class": index,
                "raw_tails": list(tails),
                "representative_tail": tails[0],
            }
            for index, tails in enumerate(space.equality_classes)
        ],
        "generator_actions": action_rows,
        "filtered_orbits": filtered_orbits,
        "qpa_residual_filtered_orbits": residual_orbits,
        "software": {
            "python": platform.python_version(),
        },
        "seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2), flush=True)


if __name__ == "__main__":
    main()
