#!/usr/bin/env python3
"""Measure exact binary homogeneous and complete multi-jump cover costs."""

from __future__ import annotations

import argparse
import collections
import itertools
import json
import math
import platform
import shlex
import sys
import time
from dataclasses import asdict, dataclass
from functools import lru_cache
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_image_basis,
    gf2_minimal_bipartite_relation_layers,
    gf2_primal_representatives_dual_to,
    gf2_standard_basis,
    gf2_subspaces_inside,
    gf2_tensor_endomorphism_columns,
    gf2_universal_bipartite_next,
)


SOURCE = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "rank-two-dimension25-gldim5-frontier.json"
)
UNIQUE_ARROW_LABELS = (
    "D25-S14-(3,1)-P5",
    "D25-S14-(3,1)-P18",
    "D25-S20-(5,1)-P67",
)


@dataclass(frozen=True)
class MultiTailSlot:
    degree: int
    start: int
    relation_index: int
    relation: int
    target_degree: int
    target_index: int
    target_representative: int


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


def identity(dimension: int):
    return tuple(1 << index for index in range(dimension))


def gl_generators(dimension: int):
    if dimension <= 1:
        return ()
    generators = []
    for index in range(dimension - 1):
        swap = list(identity(dimension))
        swap[index], swap[index + 1] = swap[index + 1], swap[index]
        generators.append(tuple(swap))
    transvection = list(identity(dimension))
    transvection[0] ^= 1 << 1
    generators.append(tuple(transvection))
    return tuple(generators)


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


def transform_signature(signature, g0, g1):
    return tuple(
        (
            layer[0]
            if degree == 1
            else gf2_image_basis(
                action_columns(g0, g1, 0, degree),
                layer[0],
            ),
            layer[1]
            if degree == 1
            else gf2_image_basis(
                action_columns(g0, g1, 1, degree),
                layer[1],
            ),
        )
        for degree, layer in enumerate(signature, start=1)
    )


def arrow_generator_pairs(arrows):
    identities = (identity(arrows[0]), identity(arrows[1]))
    pairs = [
        (generator, identities[1])
        for generator in gl_generators(arrows[0])
    ]
    pairs.extend(
        (identities[0], generator)
        for generator in gl_generators(arrows[1])
    )
    if not pairs:
        pairs.append(identities)
    return tuple(pairs)


def exact_orbits(states, arrows):
    state_to_id = {state: index for index, state in enumerate(states)}
    if len(state_to_id) != len(states):
        raise RuntimeError("homogeneous flags are not unique")
    generators = arrow_generator_pairs(arrows)
    visited = bytearray(len(states))
    rows = []
    for seed, seed_id in state_to_id.items():
        if visited[seed_id]:
            continue
        visited[seed_id] = 1
        pending = [seed]
        members = []
        while pending:
            current = pending.pop()
            members.append(current)
            for g0, g1 in generators:
                image = transform_signature(current, g0, g1)
                try:
                    image_id = state_to_id[image]
                except KeyError as error:
                    raise RuntimeError(
                        "an arrow generator left the exact flag universe"
                    ) from error
                if not visited[image_id]:
                    visited[image_id] = 1
                    pending.append(image)
        rows.append((min(members), len(members)))
    if not all(visited) or sum(size for _rep, size in rows) != len(states):
        raise RuntimeError("orbit traversal did not exhaust homogeneous flags")
    return tuple(sorted(rows))


def all_same_parity_tail_slots(signature, minimal, arrows):
    slots = []
    for degree in range(2, len(minimal) + 1):
        for target_degree in range(degree + 2, len(signature) + 1, 2):
            for start in (0, 1):
                dual = signature[target_degree - 1][start]
                primal = gf2_primal_representatives_dual_to(
                    dual,
                    len(bipartite_words(arrows, start, target_degree)),
                )
                for relation_index, relation in enumerate(
                    minimal[degree - 1][start]
                ):
                    for target_index, representative in enumerate(primal):
                        slots.append(
                            MultiTailSlot(
                                degree=degree,
                                start=start,
                                relation_index=relation_index,
                                relation=relation,
                                target_degree=target_degree,
                                target_index=target_index,
                                target_representative=representative,
                            )
                        )
    return tuple(slots)


def serialize_signature(signature):
    return [
        {
            "h0_basis": list(layer[0]),
            "h1_basis": list(layer[1]),
        }
        for layer in signature
    ]


def selected_profiles(labels):
    source = json.loads(SOURCE.read_text())
    survivors = {
        row["label"]: {**row["profile"], "label": row["label"]}
        for row in source["sample"]["coupled_rows"]
        if row["status"] == "numerical_survivor"
    }
    missing = set(labels) - set(survivors)
    if missing:
        raise ValueError(f"unknown Claim-171 labels: {sorted(missing)}")
    return [survivors[label] for label in labels]


def profile_cost(profile, materialize_limit, compute_orbits=True):
    started = time.perf_counter()
    label = profile["label"]
    targets = tuple(tuple(layer) for layer in profile["source_layers"])
    arrows = tuple(profile["arrow_pair"])
    first = (
        gf2_standard_basis(len(bipartite_words(arrows, 0, 1))),
        gf2_standard_basis(len(bipartite_words(arrows, 1, 1))),
    )
    states = ((first,),)
    stages = [
        {
            "degree": 1,
            "target_dimensions": list(arrows),
            "input_flag_count": 1,
            "raw_output_count": 1,
            "materialized": True,
        }
    ]
    completed = True
    for degree, target in enumerate(targets[1:], start=2):
        stage_started = time.perf_counter()
        raw_count = 0
        universal_dimensions = collections.Counter()
        choice_counts = collections.Counter()
        universal_rows = []
        for signature in states:
            universal = gf2_universal_bipartite_next(
                signature[-1],
                arrows,
                degree - 1,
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
        materialized = raw_count <= materialize_limit
        next_states = []
        if materialized:
            cache = {}
            for signature, universal in universal_rows:
                choices = []
                for start in (0, 1):
                    key = (universal[start], target[start])
                    if key not in cache:
                        cache[key] = gf2_subspaces_inside(*key)
                    choices.append(cache[key])
                next_states.extend(
                    (*signature, (left, right))
                    for left, right in itertools.product(*choices)
                )
        stages.append(
            {
                "degree": degree,
                "target_dimensions": list(target),
                "input_flag_count": len(states),
                "raw_output_count": raw_count,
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
                "materialized": materialized,
                "seconds": time.perf_counter() - stage_started,
            }
        )
        if not materialized:
            completed = False
            break
        states = tuple(next_states)

    orbit_rows = None
    orbit_seconds = None
    if completed and compute_orbits:
        orbit_started = time.perf_counter()
        group_order = gl_order(arrows[0]) * gl_order(arrows[1])
        orbits = exact_orbits(states, arrows)
        rows = []
        for orbit_index, (nonzero_signature, orbit_size) in enumerate(
            orbits,
            start=1,
        ):
            if group_order % orbit_size:
                raise RuntimeError("homogeneous orbit size does not divide group")
            signature = (*nonzero_signature, ((), ()))
            minimal = gf2_minimal_bipartite_relation_layers(
                signature,
                arrows,
            )
            slots = all_same_parity_tail_slots(
                signature,
                minimal,
                arrows,
            )
            target_counts = collections.Counter(
                slot.target_degree for slot in slots
            )
            jump_counts = collections.Counter(
                slot.target_degree - slot.degree for slot in slots
            )
            rows.append(
                {
                    "homogeneous_orbit": orbit_index,
                    "raw_flag_weight": orbit_size,
                    "homogeneous_stabilizer_order": (
                        group_order // orbit_size
                    ),
                    "signature": serialize_signature(nonzero_signature),
                    "minimal_relation_dimensions": [
                        [len(layer[0]), len(layer[1])] for layer in minimal
                    ],
                    "full_multi_jump": {
                        "tail_slot_count": len(slots),
                        "raw_tail_assignment_count": 1 << len(slots),
                        "tail_slot_count_by_target_degree": {
                            str(degree): count
                            for degree, count in sorted(target_counts.items())
                        },
                        "tail_slot_count_by_degree_jump": {
                            str(jump): count
                            for jump, count in sorted(jump_counts.items())
                        },
                        "tail_slots": [asdict(slot) for slot in slots],
                    },
                }
            )
        orbit_rows = rows
        orbit_seconds = time.perf_counter() - orbit_started

    group_order = gl_order(arrows[0]) * gl_order(arrows[1])
    return {
        "label": label,
        "cartan": profile["cartan"],
        "arrow_pair": list(arrows),
        "source_layers": [list(layer) for layer in targets],
        "completed": completed,
        "raw_homogeneous_flag_count": len(states) if completed else None,
        "first_unmaterialized_count": (
            None if completed else stages[-1]["raw_output_count"]
        ),
        "arrow_change_group_order": group_order,
        "arrow_change_generators": len(arrow_generator_pairs(arrows)),
        "arrow_change_orbit_count": (
            None if orbit_rows is None else len(orbit_rows)
        ),
        "orbits": orbit_rows,
        "complete_same_parity_cover_count": (
            None
            if orbit_rows is None
            else sum(
                row["full_multi_jump"]["raw_tail_assignment_count"]
                for row in orbit_rows
            )
        ),
        "tail_slot_count_distribution": (
            None
            if orbit_rows is None
            else dict(
                sorted(
                    collections.Counter(
                        row["full_multi_jump"]["tail_slot_count"]
                        for row in orbit_rows
                    ).items()
                )
            )
        ),
        "stages": stages,
        "homogeneous_orbit_seconds": orbit_seconds,
        "seconds": time.perf_counter() - started,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--label", action="append", default=[])
    parser.add_argument("--materialize-limit", type=int, default=500_000)
    parser.add_argument("--skip-orbits", action="store_true")
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    if args.materialize_limit <= 0:
        raise ValueError("--materialize-limit must be positive")
    labels = tuple(args.label) if args.label else UNIQUE_ARROW_LABELS
    started = time.perf_counter()
    rows = []
    for profile in selected_profiles(labels):
        row = profile_cost(
            profile,
            args.materialize_limit,
            compute_orbits=not args.skip_orbits,
        )
        rows.append(row)
        print(
            json.dumps(
                {
                    "label": row["label"],
                    "completed": row["completed"],
                    "stage_counts": [
                        stage["raw_output_count"] for stage in row["stages"]
                    ],
                    "raw_flags": row["raw_homogeneous_flag_count"],
                    "orbits": row["arrow_change_orbit_count"],
                    "slot_distribution": row[
                        "tail_slot_count_distribution"
                    ],
                    "cover": row["complete_same_parity_cover_count"],
                    "seconds": row["seconds"],
                }
            ),
            flush=True,
        )
    output = {
        "schema": "rank-two-dimension25-gf2-complete-cover-cost-v1",
        "status": "verified-computationally",
        "scope": (
            "exact homogeneous GF(2) flags and arrow-change orbits when "
            "materialized, with every same-parity multi-jump tail slot"
        ),
        "source": str(SOURCE.relative_to(ROOT)),
        "materialize_limit": args.materialize_limit,
        "profiles": rows,
        "software": {"python": platform.python_version()},
        "seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"seconds": output["seconds"]}, indent=2))


if __name__ == "__main__":
    main()
