#!/usr/bin/env python3
"""Measure Claim-171 covers by exact stagewise stabilizer reduction."""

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

from sympy.combinatorics import Permutation, PermutationGroup


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_apply_linear_map,
    gf2_image_basis,
    gf2_inverse_columns,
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
LABELS = (
    "D25-S12-(2,2)-P2",
    "D25-S15-(3,2)-P79",
    "D25-S15-(3,2)-P96",
    "D25-S20-(5,1)-P67",
)


GroupElement = tuple[tuple[int, ...], tuple[int, ...]]
Layer = tuple[tuple[int, ...], tuple[int, ...]]
Signature = tuple[Layer, ...]


@dataclass(frozen=True)
class MultiTailSlot:
    degree: int
    start: int
    relation_index: int
    relation: int
    target_degree: int
    target_index: int
    target_representative: int


@dataclass(frozen=True)
class FlagOrbit:
    signature: Signature
    raw_weight: int
    stabilizer_order: int
    stabilizer_generators: tuple[GroupElement, ...]


def gl_order(dimension):
    return math.prod(
        (1 << dimension) - (1 << index)
        for index in range(dimension)
    )


def identity_matrix(dimension):
    return tuple(1 << index for index in range(dimension))


def identity_element(arrows):
    return (identity_matrix(arrows[0]), identity_matrix(arrows[1]))


def gl_generators(dimension):
    if dimension <= 1:
        return ()
    generators = []
    for index in range(dimension - 1):
        swap = list(identity_matrix(dimension))
        swap[index], swap[index + 1] = swap[index + 1], swap[index]
        generators.append(tuple(swap))
    transvection = list(identity_matrix(dimension))
    transvection[0] ^= 1 << 1
    generators.append(tuple(transvection))
    return tuple(generators)


def group_generators(arrows):
    identities = identity_element(arrows)
    rows = [
        (generator, identities[1])
        for generator in gl_generators(arrows[0])
    ]
    rows.extend(
        (identities[0], generator)
        for generator in gl_generators(arrows[1])
    )
    return tuple(rows)


def compose_columns(left, right):
    """Return columns of ``left`` after ``right``."""

    return tuple(
        gf2_apply_linear_map(left, column) for column in right
    )


def compose_elements(left, right):
    return (
        compose_columns(left[0], right[0]),
        compose_columns(left[1], right[1]),
    )


def inverse_element(element):
    return (
        gf2_inverse_columns(element[0]),
        gf2_inverse_columns(element[1]),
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
    for _index in range(degree):
        factors.append(g0 if vertex == 0 else g1)
        vertex = 1 - vertex
    return tensor_columns(*factors)


def transform_layer(layer, element, degree):
    g0, g1 = element
    return (
        gf2_image_basis(action_columns(g0, g1, 0, degree), layer[0]),
        gf2_image_basis(action_columns(g0, g1, 1, degree), layer[1]),
    )


def transform_signature(signature, element):
    return tuple(
        layer
        if degree == 1
        else transform_layer(layer, element, degree)
        for degree, layer in enumerate(signature, start=1)
    )


def element_permutation(element, arrows):
    sizes = tuple((1 << dimension) - 1 for dimension in arrows)
    offsets = (0, sizes[0])
    images = list(range(sum(sizes)))
    for start, matrix in enumerate(element):
        for value in range(1, 1 << arrows[start]):
            image = gf2_apply_linear_map(matrix, value)
            images[offsets[start] + value - 1] = (
                offsets[start] + image - 1
            )
    return Permutation(images, size=sum(sizes))


def permutation_element(permutation, arrows):
    sizes = tuple((1 << dimension) - 1 for dimension in arrows)
    offsets = (0, sizes[0])
    matrices = []
    for start, dimension in enumerate(arrows):
        columns = []
        for index in range(dimension):
            source_point = offsets[start] + (1 << index) - 1
            target_point = permutation(source_point)
            value = target_point - offsets[start] + 1
            if not 1 <= value < 1 << dimension:
                raise RuntimeError("a strong generator changed arrow blocks")
            columns.append(value)
        matrices.append(tuple(columns))
    return tuple(matrices)


def compact_generators(generators, arrows, expected_order):
    identity = identity_element(arrows)
    unique = tuple(
        sorted(set(generators) - {identity})
    )
    if expected_order == 1:
        if unique:
            group = PermutationGroup(
                [element_permutation(row, arrows) for row in unique]
            )
            if int(group.order()) != 1:
                raise RuntimeError("nontrivial generators for trivial group")
        return ()
    if not unique:
        raise RuntimeError("a nontrivial stabilizer has no generators")
    group = PermutationGroup(
        [element_permutation(row, arrows) for row in unique]
    )
    order = int(group.order())
    if order != expected_order:
        raise RuntimeError(
            f"Schreier stabilizer order {order} != {expected_order}"
        )
    group.schreier_sims()
    answer = tuple(
        sorted(
            {
                permutation_element(generator, arrows)
                for generator in group.strong_gens
            }
            - {identity}
        )
    )
    check = PermutationGroup(
        [element_permutation(row, arrows) for row in answer]
    )
    if int(check.order()) != expected_order:
        raise RuntimeError("compressed strong generators changed the group")
    return answer


def extension_orbits(
    choices,
    parent,
    *,
    arrows,
    degree,
    group_order,
):
    choice_set = frozenset(choices)
    unseen = set(choice_set)
    rows = []
    while unseen:
        seed = min(unseen)
        transversal = {seed: identity_element(arrows)}
        pending = [seed]
        orbit = []
        while pending:
            current = pending.pop()
            orbit.append(current)
            current_transversal = transversal[current]
            for generator in parent.stabilizer_generators:
                image = transform_layer(current, generator, degree)
                if image not in choice_set:
                    raise RuntimeError(
                        "a parent stabilizer left its extension universe"
                    )
                if image not in transversal:
                    transversal[image] = compose_elements(
                        generator,
                        current_transversal,
                    )
                    pending.append(image)
        orbit_set = set(orbit)
        unseen.difference_update(orbit_set)
        orbit_size = len(orbit)
        if parent.stabilizer_order % orbit_size:
            raise RuntimeError(
                "extension orbit does not divide parent stabilizer"
            )
        child_stabilizer_order = parent.stabilizer_order // orbit_size
        schreier = []
        for current in orbit:
            current_transversal = transversal[current]
            for generator in parent.stabilizer_generators:
                image = transform_layer(current, generator, degree)
                stabilizer_element = compose_elements(
                    inverse_element(transversal[image]),
                    compose_elements(generator, current_transversal),
                )
                if transform_layer(
                    seed,
                    stabilizer_element,
                    degree,
                ) != seed:
                    raise RuntimeError("Schreier generator moved the seed")
                schreier.append(stabilizer_element)
        child_generators = compact_generators(
            schreier,
            arrows,
            child_stabilizer_order,
        )
        signature = (*parent.signature, seed)
        if any(
            transform_signature(signature, generator) != signature
            for generator in child_generators
        ):
            raise RuntimeError(
                "a compressed generator left the child flag"
            )
        raw_weight = parent.raw_weight * orbit_size
        if group_order % raw_weight:
            raise RuntimeError("child raw weight does not divide group")
        if group_order // raw_weight != child_stabilizer_order:
            raise RuntimeError("global orbit-stabilizer check failed")
        rows.append(
            FlagOrbit(
                signature=signature,
                raw_weight=raw_weight,
                stabilizer_order=child_stabilizer_order,
                stabilizer_generators=child_generators,
            )
        )
    if sum(
        parent.raw_weight
        * (
            parent.stabilizer_order
            // row.stabilizer_order
        )
        for row in rows
    ) != parent.raw_weight * len(choices):
        raise RuntimeError("extension orbit weights do not reconstruct")
    return tuple(sorted(rows, key=lambda row: row.signature))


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


def serialize_element(element):
    return [list(element[0]), list(element[1])]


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


def counter_json(counter):
    return {
        str(key): value
        for key, value in sorted(counter.items(), key=lambda row: str(row[0]))
    }


def profile_cost(profile):
    started = time.perf_counter()
    label = profile["label"]
    arrows = tuple(profile["arrow_pair"])
    targets = tuple(tuple(layer) for layer in profile["source_layers"])
    total_group_order = gl_order(arrows[0]) * gl_order(arrows[1])
    first = (
        gf2_standard_basis(len(bipartite_words(arrows, 0, 1))),
        gf2_standard_basis(len(bipartite_words(arrows, 1, 1))),
    )
    initial_generators = compact_generators(
        group_generators(arrows),
        arrows,
        total_group_order,
    )
    states = (
        FlagOrbit(
            signature=(first,),
            raw_weight=1,
            stabilizer_order=total_group_order,
            stabilizer_generators=initial_generators,
        ),
    )
    stages = [
        {
            "degree": 1,
            "target_dimensions": list(arrows),
            "input_orbit_count": 1,
            "input_raw_flag_count": 1,
            "representative_extension_count": 1,
            "raw_output_flag_count": 1,
            "output_orbit_count": 1,
            "seconds": 0.0,
        }
    ]
    for degree, target in enumerate(targets[1:], start=2):
        stage_started = time.perf_counter()
        children = []
        representative_extensions = 0
        raw_output_count = 0
        choice_distribution = collections.Counter()
        universal_distribution = collections.Counter()
        parent_stabilizer_distribution = collections.Counter()
        for parent in states:
            universal = gf2_universal_bipartite_next(
                parent.signature[-1],
                arrows,
                degree - 1,
            )
            universal_dimensions = (
                len(universal[0]),
                len(universal[1]),
            )
            universal_distribution[universal_dimensions] += 1
            choices_by_start = tuple(
                gf2_subspaces_inside(universal[start], target[start])
                for start in (0, 1)
            )
            choices = tuple(itertools.product(*choices_by_start))
            choice_count = len(choices)
            choice_distribution[choice_count] += 1
            parent_stabilizer_distribution[parent.stabilizer_order] += 1
            representative_extensions += choice_count
            raw_output_count += parent.raw_weight * choice_count
            children.extend(
                extension_orbits(
                    choices,
                    parent,
                    arrows=arrows,
                    degree=degree,
                    group_order=total_group_order,
                )
            )
        signatures = [row.signature for row in children]
        if len(set(signatures)) != len(signatures):
            raise RuntimeError(
                "stagewise representatives duplicated across parent orbits"
            )
        states = tuple(sorted(children, key=lambda row: row.signature))
        if sum(row.raw_weight for row in states) != raw_output_count:
            raise RuntimeError("stage raw flag reconstruction failed")
        stage = {
            "degree": degree,
            "target_dimensions": list(target),
            "input_orbit_count": stages[-1]["output_orbit_count"],
            "input_raw_flag_count": stages[-1]["raw_output_flag_count"],
            "representative_extension_count": representative_extensions,
            "raw_output_flag_count": raw_output_count,
            "output_orbit_count": len(states),
            "universal_dimension_distribution_on_orbit_reps": (
                counter_json(universal_distribution)
            ),
            "choice_count_distribution_on_orbit_reps": (
                counter_json(choice_distribution)
            ),
            "parent_stabilizer_order_distribution": (
                counter_json(parent_stabilizer_distribution)
            ),
            "child_raw_weight_distribution": counter_json(
                collections.Counter(row.raw_weight for row in states)
            ),
            "child_stabilizer_order_distribution": counter_json(
                collections.Counter(
                    row.stabilizer_order for row in states
                )
            ),
            "seconds": time.perf_counter() - stage_started,
        }
        stages.append(stage)
        print(
            f"{label} d{degree}: {raw_output_count} raw -> "
            f"{len(states)} orbits from {representative_extensions} "
            "representative extensions",
            file=sys.stderr,
            flush=True,
        )

    orbit_rows = []
    cover = 0
    for orbit_index, state in enumerate(states, start=1):
        signature = (*state.signature, ((), ()))
        minimal = gf2_minimal_bipartite_relation_layers(
            signature,
            arrows,
        )
        slots = all_same_parity_tail_slots(signature, minimal, arrows)
        assignments = 1 << len(slots)
        cover += assignments
        orbit_rows.append(
            {
                "homogeneous_orbit": orbit_index,
                "raw_flag_weight": state.raw_weight,
                "homogeneous_stabilizer_order": state.stabilizer_order,
                "homogeneous_stabilizer_generator_count": len(
                    state.stabilizer_generators
                ),
                "homogeneous_stabilizer_generators": [
                    serialize_element(element)
                    for element in state.stabilizer_generators
                ],
                "signature": serialize_signature(state.signature),
                "minimal_relation_layers": [
                    [list(layer[0]), list(layer[1])] for layer in minimal
                ],
                "minimal_relation_dimensions": [
                    [len(layer[0]), len(layer[1])] for layer in minimal
                ],
                "full_multi_jump": {
                    "tail_slot_count": len(slots),
                    "raw_tail_assignment_count": assignments,
                    "tail_slot_count_by_target_degree": counter_json(
                        collections.Counter(
                            slot.target_degree for slot in slots
                        )
                    ),
                    "tail_slot_count_by_degree_jump": counter_json(
                        collections.Counter(
                            slot.target_degree - slot.degree
                            for slot in slots
                        )
                    ),
                    "tail_slots": [asdict(slot) for slot in slots],
                },
            }
        )

    return {
        "label": label,
        "cartan": profile["cartan"],
        "arrow_pair": list(arrows),
        "source_layers": [list(layer) for layer in targets],
        "completed": True,
        "arrow_change_group_order": total_group_order,
        "raw_homogeneous_flag_count": sum(
            row.raw_weight for row in states
        ),
        "arrow_change_orbit_count": len(states),
        "complete_same_parity_cover_count": cover,
        "tail_slot_count_distribution": counter_json(
            collections.Counter(
                row["full_multi_jump"]["tail_slot_count"]
                for row in orbit_rows
            )
        ),
        "raw_tail_assignment_distribution": counter_json(
            collections.Counter(
                row["full_multi_jump"]["raw_tail_assignment_count"]
                for row in orbit_rows
            )
        ),
        "stages": stages,
        "orbits": orbit_rows,
        "seconds": time.perf_counter() - started,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--label", action="append", default=[])
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    labels = tuple(args.label) if args.label else LABELS
    started = time.perf_counter()
    rows = []
    for profile in selected_profiles(labels):
        row = profile_cost(profile)
        rows.append(row)
        print(
            json.dumps(
                {
                    "label": row["label"],
                    "raw_flags": row["raw_homogeneous_flag_count"],
                    "orbits": row["arrow_change_orbit_count"],
                    "tail_slot_distribution": row[
                        "tail_slot_count_distribution"
                    ],
                    "complete_cover": row[
                        "complete_same_parity_cover_count"
                    ],
                    "seconds": row["seconds"],
                }
            ),
            flush=True,
        )
    output = {
        "schema": "rank-two-dimension25-claim171-stagewise-cost-v1",
        "status": "verified-computationally",
        "complete": len(rows) == len(labels),
        "scope": (
            "exact stagewise homogeneous arrow-change orbits and every "
            "same-parity multi-jump tail slot over GF(2)"
        ),
        "source": str(SOURCE.relative_to(ROOT)),
        "profiles": rows,
        "conventions": {
            "field": "GF(2)",
            "homogeneous_action": (
                "recursive orbit-stabilizer reduction at every layer"
            ),
            "stabilizer_method": (
                "Schreier generators compressed by a faithful permutation "
                "action on nonzero arrow vectors"
            ),
            "tail_cover": (
                "every later nonzero same-parity quotient component"
            ),
        },
        "software": {
            "python": platform.python_version(),
            "sympy": __import__("sympy").__version__,
        },
        "seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"seconds": output["seconds"]}, indent=2))


if __name__ == "__main__":
    main()
