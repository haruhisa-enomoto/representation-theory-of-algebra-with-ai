#!/usr/bin/env python3
"""Exact filtered-arrow orbit quotient of the D24 P4 target cover.

The input already contains QPA's canonical completely reduced Gröbner
signature for every exact target raw tail.  We apply generators of the
homogeneous stabilizer and elementary filtered arrow changes directly to the
defining relations, recompute the QPA signature, and use it to identify the
target raw-tail ideal.  Connected components of these permutations are
filtered-isomorphism orbits.
"""

from __future__ import annotations

import argparse
import collections
import json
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
    canonical_groebner_signature,
    deserialize_signature,
    filtered_relation_components,
    transform_signature,
)


MAX_RELEVANT_DEGREE = 9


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
        row = []
        for column in matrix:
            row.append(
                tuple(
                    (index,)
                    for index in range(len(matrix))
                    if column >> index & 1
                )
            )
        answer.append(tuple(row))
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
    selected_stabilizer_generators = []
    for element in stabilizer:
        if element in generated_subgroup(selected_stabilizer_generators):
            continue
        selected_stabilizer_generators.append(element)
        if len(generated_subgroup(selected_stabilizer_generators)) == len(
            stabilizer
        ):
            break
    if generated_subgroup(selected_stabilizer_generators) != frozenset(
        stabilizer
    ):
        raise RuntimeError("failed to generate the homogeneous stabilizer")

    identity = identity_arrow_images()
    rows = []
    for index, (g0, g1) in enumerate(
        selected_stabilizer_generators,
        start=1,
    ):
        images = linear_arrow_images(g0, g1)
        if images == identity:
            raise RuntimeError("identity entered stabilizer generator list")
        rows.append(
            {
                "name": f"homogeneous-{index}",
                "kind": "homogeneous_stabilizer",
                "arrow_images": images,
            }
        )

    for degree in (3, 5, 7):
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
    return (
        tuple(rows),
        len(stabilizer),
        len(selected_stabilizer_generators),
    )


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


def serialize_minimal(minimal):
    return [
        {
            "h0_basis": list(layer[0]),
            "h1_basis": list(layer[1]),
        }
        for layer in minimal
    ]


def deserialize_minimal(serialized):
    return tuple(
        (
            tuple(int(value) for value in layer["h0_basis"]),
            tuple(int(value) for value in layer["h1_basis"]),
        )
        for layer in serialized
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--minimal-cache", type=Path)
    parser.add_argument("--progress", type=Path)
    args = parser.parse_args()

    started = time.perf_counter()
    source = json.loads(args.census.read_text())
    if (
        source["profile"] != "P4"
        or not source["complete"]
        or not source["full_tail_cover"]["qpa_terminal_check_run"]
    ):
        raise RuntimeError("input is not the complete P4 QPA target cover")
    signature = deserialize_signature(source["signature"])
    nonzero_signature = signature[:-1]
    if args.minimal_cache is not None and args.minimal_cache.exists():
        cache = json.loads(args.minimal_cache.read_text())
        if cache["signature"] != source["signature"]:
            raise RuntimeError("minimal-relation cache signature changed")
        minimal = deserialize_minimal(cache["minimal_relations"])
    else:
        minimal = gf2_minimal_bipartite_relation_layers(
            nonzero_signature,
            ARROWS,
        )
        if args.minimal_cache is not None:
            args.minimal_cache.write_text(
                json.dumps(
                    {
                        "schema": "rank-two-dimension24-p4-minimal-cache-v1",
                        "signature": source["signature"],
                        "minimal_relations": serialize_minimal(minimal),
                    },
                    indent=2,
                )
                + "\n"
            )
    slots = all_same_parity_tail_slots(nonzero_signature, minimal)
    if len(slots) != source["full_tail_cover"]["tail_slot_count"]:
        raise RuntimeError("P4 tail reconstruction changed")

    exact_tails = tuple(int(tail) for tail in source["exact_target_tails"])
    qpa_rows = {
        int(row["tail"]): row
        for row in source["qpa_rows"]
        if row["is_exact_target"]
    }
    if set(qpa_rows) != set(exact_tails):
        raise RuntimeError("QPA rows do not cover exact target tails")
    signature_to_tails = collections.defaultdict(list)
    for tail in exact_tails:
        signature_to_tails[
            tuple(qpa_rows[tail]["canonical_groebner_signature"])
        ].append(tail)
    ideal_signatures = tuple(sorted(signature_to_tails))
    signature_index = {
        signature_value: index
        for index, signature_value in enumerate(ideal_signatures)
    }
    equality_classes = tuple(
        tuple(sorted(signature_to_tails[signature_value]))
        for signature_value in ideal_signatures
    )
    class_representatives = tuple(row[0] for row in equality_classes)

    (
        generators,
        stabilizer_order,
        stabilizer_generator_count,
    ) = generator_rows(
        nonzero_signature,
        nonzero_signature,
    )
    adjacency = [set() for _row in equality_classes]
    action_rows = []
    for generator_index, generator in enumerate(generators, start=1):
        generator_started = time.perf_counter()
        images = generator["arrow_images"]
        permutation = []
        for class_index, tail in enumerate(class_representatives):
            relations = filtered_relation_components(
                minimal,
                slots,
                tail,
            )
            transformed = transform_relations(relations, images)
            quotient = build_qpa_quotient_from_relations(transformed)
            target_signature = canonical_groebner_signature(quotient)
            target_index = signature_index.get(target_signature)
            if target_index is None:
                if args.progress is not None:
                    args.progress.write_text(
                        json.dumps(
                            {
                                "status": "generator_image_outside_cover",
                                "completed_generator_count": len(action_rows),
                                "failed_generator_index": generator_index,
                                "failed_generator_name": generator["name"],
                                "failed_ideal_class": class_index,
                                "source_tail": tail,
                                "transformed_dimension": quotient.dimension(),
                                "transformed_signature": list(
                                    target_signature
                                ),
                            },
                            indent=2,
                        )
                        + "\n"
                    )
                raise RuntimeError(
                    f"{generator['name']} moved class {class_index} "
                    "outside the exact P4 cover"
                )
            permutation.append(target_index)
            adjacency[class_index].add(target_index)
            adjacency[target_index].add(class_index)
        if len(set(permutation)) != len(equality_classes):
            raise RuntimeError(
                f"{generator['name']} is not a permutation of ideal classes"
            )
        action_rows.append(
            {
                **{
                    key: value
                    for key, value in generator.items()
                    if key != "arrow_images"
                },
                "arrow_images": serializable_images(images),
                "ideal_class_permutation": permutation,
                "seconds": time.perf_counter() - generator_started,
            }
        )
        if args.progress is not None:
            args.progress.write_text(
                json.dumps(
                    {
                        "status": "in_progress",
                        "completed_generator_count": len(action_rows),
                        "last_generator_index": generator_index,
                        "last_generator_name": generator["name"],
                    },
                    indent=2,
                )
                + "\n"
            )
        print(
            f"generator {generator_index}/{len(generators)} "
            f"{generator['name']}",
            file=sys.stderr,
            flush=True,
        )

    components = connected_components(adjacency)
    structural_residuals = {
        int(row["tail"]) for row in source["residual_rows"]
    }
    orbit_rows = []
    residual_orbits = []
    residual_tail_weight = 0
    for orbit_index, component in enumerate(components, start=1):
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
        structurally_closed_tails = tuple(
            tail for tail in tails if tail not in structural_residuals
        )
        row = {
            "filtered_orbit": orbit_index,
            "ideal_class_indices": list(component),
            "raw_tails": list(tails),
            "raw_tail_weight": len(tails),
            "structural_residual_raw_tails": list(residual_tails),
            "structurally_closed_raw_tails": list(
                structurally_closed_tails
            ),
            "representative_tail": tails[0],
            "requires_qpa": not structurally_closed_tails,
        }
        orbit_rows.append(row)
        if row["requires_qpa"]:
            residual_orbits.append(row)
            residual_tail_weight += len(residual_tails)

    output = {
        "schema": "rank-two-dimension24-p4-gf2-filtered-orbits-v1",
        "status": "verified-computationally",
        "scope": (
            "exact equality and filtered-arrow orbit quotient of every "
            "QPA-validated P4 raw target tail"
        ),
        "source": str(args.census),
        "conventions": {
            "field": "GF(2)",
            "arrow_counts": list(ARROWS),
            "path_multiplication": "left-to-right",
            "ideal_identity": (
                "QPA canonical completely reduced Gröbner signature in the "
                "fixed arrow coordinates"
            ),
            "filtered_generators": (
                "all nonidentity homogeneous stabilizer elements and every "
                "elementary arrow lift into the recorded degree-3, 5, and 7 "
                "quotient bases"
            ),
            "degree_9_lifts": (
                "omitted because they first alter quadratic relations in "
                "degree 10, where the target has zero radical layer"
            ),
        },
        "counts": {
            "exact_target_raw_tails": len(exact_tails),
            "equal_ideal_classes": len(equality_classes),
            "equal_ideal_class_size_distribution": {
                str(key): value
                for key, value in sorted(
                    collections.Counter(
                        len(row) for row in equality_classes
                    ).items()
                )
            },
            "homogeneous_stabilizer_order": stabilizer_order,
            "homogeneous_stabilizer_generator_count": (
                stabilizer_generator_count
            ),
            "action_generator_count": len(generators),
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
                    "status": "complete",
                    "completed_generator_count": len(action_rows),
                    "filtered_isomorphism_orbits": len(components),
                    "qpa_residual_filtered_orbits": len(residual_orbits),
                },
                indent=2,
            )
            + "\n"
        )
    print(json.dumps(output["counts"], indent=2))
    print(f"seconds={output['seconds']:.3f}")


def build_qpa_quotient_from_relations(relations):
    from lib.cartan_rank_two import gf2_bipartite_qpa_quotient

    return gf2_bipartite_qpa_quotient(
        relations,
        ARROWS,
        names_by_start=(("a", "b"), ("c", "d")),
    )


if __name__ == "__main__":
    main()
