#!/usr/bin/env python3
"""Compute exact filtered-arrow orbits for one D24 P112 homogeneous orbit."""

from __future__ import annotations

import argparse
import collections
import json
import platform
import shlex
import sys
import time
from functools import lru_cache
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_apply_linear_map,
    gf2_bipartite_qpa_quotient,
    gf2_inverse_columns,
    gf2_invertible_column_matrices,
    gf2_minimal_bipartite_relation_layers,
    gf2_primal_representatives_dual_to,
    gf2_transpose_columns,
)
from lib.cartan_rank_two.d24_multitail import (  # noqa: E402
    ARROWS,
    GROUP_ORDER,
    all_same_parity_tail_slots,
    block_offsets,
    canonical_groebner_signature,
    deserialize_signature,
    embed,
    filtered_relation_components,
    multiplier_words,
    multiply_block,
    transform_signature,
)


LABEL = "D24-S04-(2,2)-P112"
MAX_RELEVANT_DEGREE = 7
LIFT_DEGREES = (3, 5)
TRUNCATED_MAX_PATH_DEGREE = MAX_RELEVANT_DEGREE - 1


def toggle(values, item):
    if item in values:
        values.remove(item)
    else:
        values.add(item)


def identity_arrow_images():
    return tuple(
        tuple(((index,),) for index in range(ARROWS[start]))
        for start in (0, 1)
    )


def linear_arrow_images(g0, g1):
    answer = []
    for dual_matrix in (g0, g1):
        matrix = gf2_transpose_columns(
            gf2_inverse_columns(dual_matrix)
        )
        answer.append(
            tuple(
                tuple(
                    (index,)
                    for index in range(len(matrix))
                    if column >> index & 1
                )
                for column in matrix
            )
        )
    return tuple(answer)


def lift_arrow_images(start, arrow_index, degree, lift):
    images = [
        [((index,),) for index in range(ARROWS[vertex])]
        for vertex in (0, 1)
    ]
    lifted = set(images[start][arrow_index])
    for word_index, word in enumerate(
        bipartite_words(ARROWS, start, degree)
    ):
        if lift >> word_index & 1:
            toggle(lifted, word)
    images[start][arrow_index] = tuple(sorted(lifted))
    return tuple(tuple(row) for row in images)


@lru_cache(maxsize=None)
def transformed_word(start, word, arrow_images):
    partial = {()}
    vertex = start
    for arrow_index in word:
        next_partial = set()
        for prefix in partial:
            for image_word in arrow_images[vertex][arrow_index]:
                combined = prefix + image_word
                if len(combined) <= MAX_RELEVANT_DEGREE:
                    toggle(next_partial, combined)
        partial = next_partial
        vertex = 1 - vertex
    return tuple(sorted(partial))


@lru_cache(maxsize=None)
def word_lookup(start, degree):
    return {
        word: index
        for index, word in enumerate(bipartite_words(ARROWS, start, degree))
    }


def transform_relations(relations, arrow_images):
    transformed = []
    for relation in relations:
        blocks = collections.defaultdict(int)
        relation_start = int(relation[0][0])
        for start, degree, bits in relation:
            if int(start) != relation_start:
                raise RuntimeError("relation components changed source")
            for word_index, word in enumerate(
                bipartite_words(ARROWS, int(start), int(degree))
            ):
                if not int(bits) >> word_index & 1:
                    continue
                for image_word in transformed_word(
                    int(start),
                    word,
                    arrow_images,
                ):
                    target_degree = len(image_word)
                    blocks[target_degree] ^= 1 << word_lookup(
                        relation_start,
                        target_degree,
                    )[image_word]
        components = tuple(
            (relation_start, degree, bits)
            for degree, bits in sorted(blocks.items())
            if bits
        )
        if not components:
            raise RuntimeError("a transformed defining relation vanished")
        transformed.append(components)
    return tuple(transformed)


@lru_cache(maxsize=1)
def radical_seventh_power_relations():
    """An explicit path basis for J^7.

    The source presentations imply J^7=0, but a filtered arrow substitution
    can produce terms above degree seven.  Working modulo this explicit basis
    makes truncating those transformed terms exact in KQ/J^7.
    """

    return tuple(
        ((start, MAX_RELEVANT_DEGREE, 1 << word_index),)
        for start in (0, 1)
        for word_index, _word in enumerate(
            bipartite_words(ARROWS, start, MAX_RELEVANT_DEGREE)
        )
    )


def reduced_binary_span(vectors):
    """Canonical reduced row basis of a binary vector space."""

    basis = {}
    for vector in vectors:
        value = int(vector)
        while value:
            pivot = value.bit_length() - 1
            row = basis.get(pivot)
            if row is None:
                basis[pivot] = value
                break
            value ^= row
    for pivot in sorted(basis):
        row = basis[pivot]
        for old_pivot in tuple(basis):
            if old_pivot > pivot and basis[old_pivot] >> pivot & 1:
                basis[old_pivot] ^= row
    return tuple(
        basis[pivot] for pivot in sorted(basis, reverse=True)
    )


def truncated_ideal_signature(relations):
    """Canonical ideal row space in the exact truncated algebra KQ/J^7."""

    rows = []
    for relation in relations:
        relation_start, leading_degree, _bits = relation[0]
        for left_word, right_word in multiplier_words(
            int(relation_start),
            int(leading_degree),
            TRUNCATED_MAX_PATH_DEGREE,
        ):
            row = 0
            added_degree = len(left_word) + len(right_word)
            for start, degree, bits in relation:
                target_degree = int(degree) + added_degree
                if target_degree > TRUNCATED_MAX_PATH_DEGREE:
                    continue
                new_start, checked_degree, product = multiply_block(
                    int(bits),
                    int(start),
                    int(degree),
                    left_word,
                    right_word,
                )
                if checked_degree != target_degree:
                    raise RuntimeError("ideal product degree changed")
                row ^= embed(
                    TRUNCATED_MAX_PATH_DEGREE,
                    target_degree,
                    new_start,
                    product,
                )
            if row:
                rows.append(row)
    return reduced_binary_span(rows)


def truncated_quotient_dimension(ideal_signature):
    return (
        2
        + sum(ARROWS)
        + block_offsets(TRUNCATED_MAX_PATH_DEGREE)[1]
        - len(ideal_signature)
    )


def compose_columns(left, right):
    return tuple(
        gf2_apply_linear_map(left, column) for column in right
    )


def compose_group_elements(left, right):
    return (
        compose_columns(left[0], right[0]),
        compose_columns(left[1], right[1]),
    )


def generated_subgroup(generators):
    identity = ((1, 2), (1, 2))
    subgroup = {identity}
    changed = True
    while changed:
        changed = False
        for left in tuple(subgroup):
            for right in generators:
                for product in (
                    compose_group_elements(left, right),
                    compose_group_elements(right, left),
                ):
                    if product not in subgroup:
                        subgroup.add(product)
                        changed = True
    return frozenset(subgroup)


def generator_rows(signature, nonzero_signature):
    group = tuple(
        (tuple(g0), tuple(g1))
        for g0 in gf2_invertible_column_matrices(ARROWS[0])
        for g1 in gf2_invertible_column_matrices(ARROWS[1])
    )
    if len(group) != GROUP_ORDER:
        raise RuntimeError("GL(2,2)^2 order changed")
    stabilizer = tuple(
        (g0, g1)
        for g0, g1 in group
        if transform_signature(nonzero_signature, g0, g1)
        == nonzero_signature
    )
    selected = []
    for element in stabilizer:
        if element in generated_subgroup(selected):
            continue
        selected.append(element)
        if len(generated_subgroup(selected)) == len(stabilizer):
            break
    if generated_subgroup(selected) != frozenset(stabilizer):
        raise RuntimeError("failed to generate the homogeneous stabilizer")

    identity = identity_arrow_images()
    rows = []
    for index, (g0, g1) in enumerate(selected, start=1):
        images = linear_arrow_images(g0, g1)
        if images == identity:
            raise RuntimeError("identity entered stabilizer generators")
        rows.append(
            {
                "name": f"homogeneous-{index}",
                "kind": "homogeneous_stabilizer",
                "arrow_images": images,
            }
        )

    for degree in LIFT_DEGREES:
        for start in (0, 1):
            lifts = gf2_primal_representatives_dual_to(
                signature[degree - 1][start],
                len(bipartite_words(ARROWS, start, degree)),
            )
            for arrow_index in range(ARROWS[start]):
                for lift_index, lift in enumerate(lifts):
                    rows.append(
                        {
                            "name": (
                                f"lift-d{degree}-s{start}-a{arrow_index}-"
                                f"q{lift_index}"
                            ),
                            "kind": "filtered_arrow_lift",
                            "degree": degree,
                            "start": start,
                            "arrow_index": arrow_index,
                            "quotient_basis_index": lift_index,
                            "lift_bits": lift,
                            "arrow_images": lift_arrow_images(
                                start,
                                arrow_index,
                                degree,
                                lift,
                            ),
                        }
                    )
    return tuple(rows), len(stabilizer), len(selected)


def connected_components(adjacency):
    seen = set()
    answer = []
    for seed in range(len(adjacency)):
        if seed in seen:
            continue
        stack = [seed]
        seen.add(seed)
        component = []
        while stack:
            current = stack.pop()
            component.append(current)
            for target in adjacency[current]:
                if target not in seen:
                    seen.add(target)
                    stack.append(target)
        answer.append(tuple(sorted(component)))
    return tuple(answer)


def serializable_images(images):
    return [
        [
            [list(word) for word in arrow_image]
            for arrow_image in row
        ]
        for row in images
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--structures", required=True, type=Path)
    parser.add_argument("--orbit", required=True, type=int)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--progress", type=Path)
    parser.add_argument("--generator-limit", type=int)
    parser.add_argument(
        "--action-engine",
        choices=("qpa", "host-truncated"),
        default="qpa",
    )
    parser.add_argument(
        "--allow-partial-slice",
        action="store_true",
        help=(
            "retain every verified in-slice image and skip images outside "
            "the chosen P112 normal-form slice"
        ),
    )
    args = parser.parse_args()

    started = time.perf_counter()
    census = json.loads(args.census.read_text())
    structures = json.loads(args.structures.read_text())
    if (
        census["label"] != LABEL
        or not census["complete"]
        or not structures["complete"]
        or structures["source"] != str(args.census)
    ):
        raise RuntimeError("input artifacts have incompatible P112 scope")
    try:
        source_orbit = next(
            row
            for row in census["orbits"]
            if int(row["homogeneous_orbit"]) == args.orbit
        )
    except StopIteration as error:
        raise ValueError("requested homogeneous orbit is unavailable") from error

    nonzero_signature = deserialize_signature(source_orbit["signature"])
    signature = (*nonzero_signature, ((), ()))
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    slots = all_same_parity_tail_slots(signature, minimal)
    exact_tails = tuple(
        int(tail) for tail in source_orbit["terminal_flat_tails"]
    )
    qpa_rows = {
        int(row["tail"]): row
        for row in structures["rows"]
        if int(row["homogeneous_orbit"]) == args.orbit
    }
    if set(qpa_rows) != set(exact_tails):
        raise RuntimeError("QPA structures do not cover this orbit")

    signature_to_tails = collections.defaultdict(list)
    for tail in exact_tails:
        if args.action_engine == "host-truncated":
            target_signature = truncated_ideal_signature(
                filtered_relation_components(minimal, slots, tail)
            )
        else:
            target_signature = tuple(
                qpa_rows[tail]["canonical_groebner_signature"]
            )
        signature_to_tails[target_signature].append(tail)
    ideal_signatures = tuple(sorted(signature_to_tails))
    signature_index = {
        value: index for index, value in enumerate(ideal_signatures)
    }
    equality_classes = tuple(
        tuple(sorted(signature_to_tails[value]))
        for value in ideal_signatures
    )
    class_representatives = tuple(row[0] for row in equality_classes)

    generators, stabilizer_order, stabilizer_generator_count = generator_rows(
        signature,
        nonzero_signature,
    )
    selected_generators = generators
    if args.generator_limit is not None:
        if args.generator_limit <= 0:
            raise ValueError("--generator-limit must be positive")
        selected_generators = generators[: args.generator_limit]

    adjacency = [set() for _row in equality_classes]
    action_rows = []
    outside_slice_image_count = 0
    fully_slice_preserving_generator_count = 0
    for generator_index, generator in enumerate(
        selected_generators,
        start=1,
    ):
        generator_started = time.perf_counter()
        images = generator["arrow_images"]
        permutation = []
        outside_examples = []
        for class_index, tail in enumerate(class_representatives):
            relations = filtered_relation_components(
                minimal,
                slots,
                tail,
            )
            transformed = transform_relations(relations, images)
            if args.action_engine == "host-truncated":
                target_signature = truncated_ideal_signature(transformed)
                transformed_dimension = truncated_quotient_dimension(
                    target_signature
                )
            else:
                quotient = gf2_bipartite_qpa_quotient(
                    (*transformed, *radical_seventh_power_relations()),
                    ARROWS,
                    names_by_start=(("a", "b"), ("c", "d")),
                )
                target_signature = canonical_groebner_signature(quotient)
                transformed_dimension = quotient.dimension()
            target_index = signature_index.get(target_signature)
            if target_index is None:
                if args.allow_partial_slice:
                    permutation.append(None)
                    outside_slice_image_count += 1
                    if len(outside_examples) < 5:
                        outside_examples.append(
                            {
                                "ideal_class": class_index,
                                "source_tail": tail,
                                "transformed_dimension": (
                                    transformed_dimension
                                ),
                            }
                        )
                    continue
                if args.progress is not None:
                    args.progress.write_text(
                        json.dumps(
                            {
                                "status": "generator_image_outside_cover",
                                "homogeneous_orbit": args.orbit,
                                "failed_generator": generator["name"],
                                "failed_ideal_class": class_index,
                                "source_tail": tail,
                                "transformed_dimension": (
                                    transformed_dimension
                                ),
                            },
                            indent=2,
                        )
                        + "\n"
                    )
                raise RuntimeError(
                    f"{generator['name']} moved class {class_index} "
                    "outside the exact P112 orbit cover"
                )
            permutation.append(target_index)
        in_slice_pairs = tuple(
            (class_index, target_index)
            for class_index, target_index in enumerate(permutation)
            if target_index is not None
        )
        if len({target for _source, target in in_slice_pairs}) != len(
            in_slice_pairs
        ):
            raise RuntimeError(
                f"{generator['name']} is not injective on its in-slice images"
            )
        for class_index, target_index in in_slice_pairs:
            adjacency[class_index].add(target_index)
            adjacency[target_index].add(class_index)
        if not outside_examples:
            fully_slice_preserving_generator_count += 1
        action_rows.append(
            {
                **{
                    key: value
                    for key, value in generator.items()
                    if key != "arrow_images"
                },
                "arrow_images": serializable_images(images),
                "ideal_class_action": permutation,
                "slice_image_count": len(in_slice_pairs),
                "outside_slice_image_count": (
                    len(equality_classes) - len(in_slice_pairs)
                ),
                "outside_slice_examples": outside_examples,
                "seconds": time.perf_counter() - generator_started,
            }
        )
        if args.progress is not None:
            args.progress.write_text(
                json.dumps(
                    {
                        "status": "in_progress",
                        "homogeneous_orbit": args.orbit,
                        "completed_generator_count": len(action_rows),
                        "total_generator_count": len(generators),
                        "last_generator": generator["name"],
                    },
                    indent=2,
                )
                + "\n"
            )
        print(
            f"orbit {args.orbit} generator "
            f"{generator_index}/{len(selected_generators)} "
            f"{generator['name']}",
            file=sys.stderr,
            flush=True,
        )

    components = connected_components(adjacency)
    structural_residuals = {
        int(row["tail"]) for row in source_orbit["residual_rows"]
    }
    orbit_rows = []
    residual_orbits = []
    residual_tail_weight = 0
    for filtered_orbit, component in enumerate(components, start=1):
        tails = tuple(
            sorted(
                tail
                for class_index in component
                for tail in equality_classes[class_index]
            )
        )
        residual_tails = tuple(
            tail for tail in tails if tail in structural_residuals
        )
        closed_tails = tuple(
            tail for tail in tails if tail not in structural_residuals
        )
        row = {
            "homogeneous_orbit": args.orbit,
            "filtered_orbit": filtered_orbit,
            "ideal_class_indices": list(component),
            "raw_tails": list(tails),
            "raw_tail_weight": len(tails),
            "structural_residual_raw_tails": list(residual_tails),
            "structurally_closed_raw_tails": list(closed_tails),
            "representative_tail": tails[0],
            "requires_qpa": bool(residual_tails) and not closed_tails,
        }
        orbit_rows.append(row)
        if row["requires_qpa"]:
            residual_orbits.append(row)
            residual_tail_weight += len(residual_tails)

    complete = len(selected_generators) == len(generators)
    output = {
        "schema": "rank-two-dimension24-p112-gf2-filtered-orbit-shard-v1",
        "status": "verified-computationally" if complete else "pilot",
        "complete": complete,
        "scope": (
            f"exact filtered-arrow action on homogeneous P112 orbit "
            f"{args.orbit}"
        ),
        "sources": {
            "census": str(args.census),
            "structures": str(args.structures),
        },
        "homogeneous_orbit": args.orbit,
        "software": {
            "python": platform.python_version(),
            "qpa_engine": "qpa-rust 0.1.0",
        },
        "conventions": {
            "field": "GF(2)",
            "arrow_counts": list(ARROWS),
            "path_multiplication": "left-to-right",
            "ideal_identity": (
                "QPA canonical completely reduced Gröbner signature"
                if args.action_engine == "qpa"
                else "canonical binary ideal row space in KQ/J^7"
            ),
            "filtered_generators": (
                "a generating set for the homogeneous stabilizer and every "
                "elementary arrow lift into degrees 3 and 5"
            ),
            "higher_lifts": (
                "degree 7 first changes quadratic relations in degree 8, "
                "beyond the zero radical layer J^7"
            ),
            "normal_form_slice": (
                "when --allow-partial-slice is used, only exact generator "
                "images whose canonical ideal returns to the enumerated "
                "normal-form slice are retained as isomorphism edges"
            ),
        },
        "counts": {
            "exact_target_raw_tails": len(exact_tails),
            "equal_ideal_classes": len(equality_classes),
            "homogeneous_stabilizer_order": stabilizer_order,
            "homogeneous_stabilizer_generator_count": (
                stabilizer_generator_count
            ),
            "available_action_generators": len(generators),
            "checked_action_generators": len(selected_generators),
            "fully_slice_preserving_action_generators": (
                fully_slice_preserving_generator_count
            ),
            "outside_slice_generator_images": (
                outside_slice_image_count
            ),
            "filtered_isomorphism_orbits": len(components),
            "input_structural_residual_raw_tails": len(
                structural_residuals
            ),
            "residuals_closed_by_orbit_saturation": (
                len(structural_residuals) - residual_tail_weight
            ),
            "qpa_residual_filtered_orbits": len(residual_orbits),
            "qpa_residual_raw_tail_weight": residual_tail_weight,
        },
        "equality_classes": [
            {
                "ideal_class": index,
                "raw_tails": list(tails),
                "representative_tail": tails[0],
            }
            for index, tails in enumerate(equality_classes)
        ],
        "generator_actions": action_rows,
        "filtered_orbits": orbit_rows,
        "qpa_residual_filtered_orbits": residual_orbits,
        "seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    if args.progress is not None:
        args.progress.write_text(
            json.dumps(
                {
                    "status": "complete" if complete else "pilot",
                    "homogeneous_orbit": args.orbit,
                    "completed_generator_count": len(action_rows),
                    "total_generator_count": len(generators),
                    "filtered_isomorphism_orbits": len(components),
                    "qpa_residual_filtered_orbits": len(residual_orbits),
                },
                indent=2,
            )
            + "\n"
        )
    print(json.dumps(output["counts"], indent=2))
    print(f"seconds={output['seconds']:.3f}")


if __name__ == "__main__":
    main()
