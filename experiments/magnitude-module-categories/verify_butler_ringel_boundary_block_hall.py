#!/usr/bin/env python3
"""Verify the Butler--Ringel boundary-block Hall diagnostic.

For every indecomposable summand M of rad(P), a basis of top(M) gives a
nonempty block of Butler--Ringel one-arm modules P/Aa.  The blocks are tested
as candidate sets for the boundary demands, while a three-arm mesh retains
the normalized one-arm labels on its six arms.

The exact scope is GF(2), QPA right modules, the positive-definite incidence
algebras of connected unlabelled posets on five and six points, and the two
named boundary examples from Claims 37 and 39.
"""

from __future__ import annotations

import argparse
from collections import Counter
import importlib.util
import json
from pathlib import Path
import sys

import qpa


ROOT = Path(__file__).resolve().parents[2]
SOURCE = (
    ROOT
    / "experiments/magnitude-module-categories/verify_boundary_successor_hall_diagnostics.py"
)


def load_source():
    spec = importlib.util.spec_from_file_location("br_block_successor_source", SOURCE)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


source = load_source()


def isomorphism_class_index(modules, module):
    for index, representative in enumerate(modules):
        if representative.dimension_vector != module.dimension_vector:
            continue
        if representative.isomorphic_to(module):
            return index
    return None


def map_objects(modules, starting_maps):
    objects = {}
    for source_index, module in enumerate(modules):
        for mapping in starting_maps(module):
            target_index = isomorphism_class_index(modules, mapping.range)
            assert target_index is not None
            objects.setdefault((source_index, target_index), []).append(mapping)
    return objects


def boundary_blocks(modules, state, starting_maps):
    """Return the BR block belonging to every active arrow M -> P."""

    objects = map_objects(modules, starting_maps)
    cursors = Counter()
    blocks = {}
    rows = []
    boundary_number = 0
    for source_index, target_index in state.arrows:
        occurrence = cursors[(source_index, target_index)]
        cursors[(source_index, target_index)] += 1
        if target_index not in state.projectives:
            continue
        mapping = objects[(source_index, target_index)][occurrence]
        identification = modules[source_index].isomorphism_to(mapping.source)
        assert identification is not None
        top_projection = modules[source_index].top_projection()
        labels = set()
        for top_element in top_projection.range.basis_elements():
            source_element = top_projection.preimage_representative(top_element)
            assert source_element is not None
            image_element = mapping.image(identification.image(source_element))
            cyclic_inclusion = mapping.range.subrepresentation_inclusion([image_element])
            label_module = cyclic_inclusion.cokernel()
            label = isomorphism_class_index(modules, label_module)
            assert label is not None
            labels.add(label)
        left = ("boundary", boundary_number)
        blocks[left] = labels
        rows.append(
            {
                "source": source_index,
                "target": target_index,
                "size": len(labels),
                "labels": sorted(labels),
            }
        )
        boundary_number += 1
    return blocks, rows


def analyze_state(name, modules, state, records, starting_maps):
    successor_graph = source.successor_graph(state, records)
    indegrees = Counter(target for _source, target in state.arrows)
    alpha_one = {
        target
        for target, _tau_target in state.tau
        if indegrees[target] == 1
    }
    mesh_edges = {
        left: rights
        for left, rights in successor_graph["edges"].items()
        if left[0] == "mesh"
    }
    blocks, block_rows = boundary_blocks(modules, state, starting_maps)
    block_labels = [label for labels in blocks.values() for label in labels]
    q1 = sum(
        sum(int(entry) for entry in modules[source_index].top().dimension_vector)
        for source_index, target_index in state.arrows
        if target_index in state.projectives
    )
    mixed_edges = dict(blocks)
    mixed_edges.update(mesh_edges)
    residual_edges = {
        left: rights - set(block_labels) for left, rights in mesh_edges.items()
    }
    mixed_minimum, mixed_mesh_minimum = source.hall_minimums(mixed_edges)
    residual_minimum, _ = source.hall_minimums(residual_edges)
    e1 = len(alpha_one)
    e3 = len(mesh_edges)
    ell = len(blocks)
    return {
        "name": name,
        "e1": e1,
        "e3": e3,
        "ell": ell,
        "q1": q1,
        "strong_residual": e1 - q1 - e3,
        "block_sizes": sorted(map(len, blocks.values())),
        "block_rows": block_rows,
        "block_labels_distinct": len(block_labels) == len(set(block_labels)),
        "block_labels_are_one_arm": set(block_labels) <= alpha_one,
        "block_label_count_is_q1": len(block_labels) == q1,
        "mixed_demands": len(mixed_edges),
        "mixed_matching": source.maximum_matching(mixed_edges),
        "mixed_hall_minimum": mixed_minimum,
        "mixed_mesh_hall_minimum": mixed_mesh_minimum,
        "residual_demands": len(residual_edges),
        "residual_matching": source.maximum_matching(residual_edges),
        "residual_hall_minimum": residual_minimum,
        "residual_edges": {
            str(left): sorted(rights) for left, rights in residual_edges.items()
        },
    }


def analyze_algebra(name, algebra, starting_maps, check_directing=False):
    modules, lengths, _vectors, initial = source.incidence.terminal.initial_state(
        algebra, starting_maps=starting_maps
    )
    records = source.incidence.map_records(modules)
    rows = []
    for terminal_number, state in enumerate(
        source.incidence.terminal_states(initial, lengths)
    ):
        row = analyze_state(
                f"{name}_{terminal_number}",
                modules,
                state,
                records,
                starting_maps,
            )
        if check_directing:
            nonzero_hom = {
                (left, right)
                for left, module in enumerate(modules)
                for right, other in enumerate(modules)
                if module.hom_basis_to(other)
            }
            leq = source.obstruction.reachability(nonzero_hom, len(modules))
            directing_failures = [
                (index, target)
                for index in range(len(modules))
                for target, tau_target in state.tau
                if (index, tau_target) in leq and (target, index) in leq
            ]
            row["directing_failures"] = directing_failures
        rows.append(row)
    return rows


def verify():
    rows = []
    incidence_counts = []
    for size in (5, 6):
        presentations = source.incidence.connected_posets(size)
        positive = [
            relation
            for relation in presentations
            if source.incidence.positive_definite_tits(size, relation)
        ]
        incidence_counts.append(
            {
                "vertices": size,
                "connected_unlabelled_posets": len(presentations),
                "positive_definite_tits": len(positive),
            }
        )
        for number, relation in enumerate(positive):
            rows.extend(
                analyze_algebra(
                    f"incidence_{size}_{number}",
                    source.incidence.incidence_algebra(size, relation),
                    source.incidence.starting_maps,
                    check_directing=size == 6 and number in {60, 75},
                )
            )

    field = qpa.Field.prime(2)
    rows.extend(
        analyze_algebra(
            "claim37",
            source.normalization.diamond_with_extra_predecessor(field),
            source.normalization.starting_maps,
        )
    )
    rows.extend(
        analyze_algebra(
            "claim39",
            source.obstruction.algebra_over(field),
            source.obstruction.starting_maps,
        )
    )

    label_violations = [
        row["name"]
        for row in rows
        if not (
            row["block_labels_distinct"]
            and row["block_labels_are_one_arm"]
            and row["block_label_count_is_q1"]
        )
    ]
    mixed_failures = [
        row["name"]
        for row in rows
        if row["mixed_matching"] != row["mixed_demands"]
    ]
    strict_failures = [
        row["name"]
        for row in rows
        if row["e3"] and (row["mixed_mesh_hall_minimum"] or 0) < 1
    ]
    numerical_failures = [
        row["name"] for row in rows if row["strong_residual"] < 0
    ]
    residual_failures = [
        row
        for row in rows
        if row["residual_matching"] != row["residual_demands"]
    ]

    assert incidence_counts == [
        {
            "vertices": 5,
            "connected_unlabelled_posets": 44,
            "positive_definite_tits": 29,
        },
        {
            "vertices": 6,
            "connected_unlabelled_posets": 238,
            "positive_definite_tits": 102,
        },
    ]
    assert len(rows) == 133
    assert not label_violations
    assert not mixed_failures
    assert not strict_failures
    assert not numerical_failures
    assert [row["name"] for row in residual_failures] == [
        "incidence_6_60_0",
        "incidence_6_75_0",
    ]
    assert all(not row["directing_failures"] for row in residual_failures)

    return {
        "field": "GF(2)",
        "module_side": "right",
        "path_composition": "left-to-right",
        "uncapped_knitting": True,
        "incidence_scope": incidence_counts,
        "checked_terminal_states": len(rows),
        "butler_ringel_block_label_violations": label_violations,
        "boundary_block_hall_failures": mixed_failures,
        "strict_mixed_hall_failures": strict_failures,
        "strong_numerical_residual_failures": numerical_failures,
        "strong_numerical_residual_minimum": min(
            row["strong_residual"] for row in rows
        ),
        "residual_only_hall_failures": [
            {
                "name": row["name"],
                "e1": row["e1"],
                "q1": row["q1"],
                "e3": row["e3"],
                "matching": row["residual_matching"],
                "edges": row["residual_edges"],
                "directing_failures": row["directing_failures"],
            }
            for row in residual_failures
        ],
        "mixed_mesh_hall_minimum_profiles": {
            str(key): value
            for key, value in sorted(
                Counter(row["mixed_mesh_hall_minimum"] for row in rows).items(),
                key=lambda item: str(item[0]),
            )
        },
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rendered = json.dumps(verify(), indent=2, sort_keys=True) + "\n"
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()
