#!/usr/bin/env python3
"""Verify a boundary-orbit pair with zero Hom in both directions."""

from __future__ import annotations

import argparse
from collections import defaultdict, deque
import importlib.util
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
SOURCE = (
    ROOT
    / "experiments/magnitude-module-categories/verify_alternating_component_mark_diagnostics.py"
)


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


source = load("boundary_pair_hom_source", SOURCE)


def vector(module):
    return tuple(int(entry) for entry in module.dimension_vector)


def hom_profile(left, right):
    hom = left.hom_basis_to(right) or []
    projective = left.hom_factoring_through_projectives_to(right) or []
    return {
        "hom_dimension": len(hom),
        "projective_factor_dimension": len(projective),
        "stable_hom_dimension": len(hom) - len(projective),
    }


def is_directed(vertices, arrows):
    outgoing = defaultdict(list)
    indegree = {vertex: 0 for vertex in vertices}
    for left, right in arrows:
        outgoing[left].append(right)
        indegree[right] += 1
    pending = deque(vertex for vertex in vertices if indegree[vertex] == 0)
    seen = 0
    while pending:
        left = pending.popleft()
        seen += 1
        for right in outgoing[left]:
            indegree[right] -= 1
            if indegree[right] == 0:
                pending.append(right)
    return seen == len(vertices)


def verify():
    relation = {
        (0, 1),
        (0, 2),
        (0, 4),
        (0, 5),
        (1, 4),
        (2, 4),
        (3, 4),
    }
    algebra = source.source.source.incidence.incidence_algebra(6, relation)
    modules, lengths, vectors, initial = (
        source.source.source.incidence.terminal.initial_state(
            algebra,
            starting_maps=source.source.source.incidence.starting_maps,
        )
    )
    records = source.source.source.incidence.map_records(modules)
    states = list(
        source.source.source.incidence.terminal_states(initial, lengths)
    )
    assert len(states) == 1
    state = states[0]
    active_vertices = (
        set(state.projectives)
        | set(state.injectives)
        | {vertex for arrow in state.arrows for vertex in arrow}
    )
    assert active_vertices == set(range(len(modules)))
    assert is_directed(active_vertices, state.arrows)
    active = source.source.active_records(state, records)
    inverse_tau = {left: right for right, left in state.tau}

    rows = []
    for number, (cyclic, orbit) in enumerate(
        source.source.source.incidence.arrow_orbits(state)
    ):
        if cyclic:
            continue
        first = orbit[0]
        last = orbit[-1]
        assert active[first][0]["kind"] == "epi"
        assert active[last][0]["kind"] == "mono"
        kernel = active[first][0]["charge"]
        injective_label = inverse_tau[kernel]
        projective_label = active[last][0]["charge"]
        rows.append(
            {
                "orbit_number": number,
                "orbit_length": len(orbit),
                "injective_label_index": injective_label,
                "projective_label_index": projective_label,
                "injective_label_vector": vector(modules[injective_label]),
                "projective_label_vector": vector(modules[projective_label]),
                "forward_hom": hom_profile(
                    modules[injective_label], modules[projective_label]
                ),
                "reverse_hom": hom_profile(
                    modules[projective_label], modules[injective_label]
                ),
            }
        )

    simple = (0, 0, 0, 1, 0, 0)
    complementary = (1, 1, 1, 0, 1, 0)
    forward = next(
        row
        for row in rows
        if row["injective_label_vector"] == simple
        and row["projective_label_vector"] == complementary
    )
    reverse = next(
        row
        for row in rows
        if row["injective_label_vector"] == complementary
        and row["projective_label_vector"] == simple
    )
    zero_profile = {
        "hom_dimension": 0,
        "projective_factor_dimension": 0,
        "stable_hom_dimension": 0,
    }
    assert forward["forward_hom"] == forward["reverse_hom"] == zero_profile
    assert reverse["forward_hom"] == reverse["reverse_hom"] == zero_profile
    assert set(index for pair in relation for index in pair) == set(range(6))

    hereditary_relation = {
        (0, 1),
        (0, 4),
        (1, 4),
        (2, 4),
        (3, 4),
    }
    hereditary = source.source.source.incidence.incidence_algebra(
        5, hereditary_relation
    )
    h_modules, h_lengths, _h_vectors, h_initial = (
        source.source.source.incidence.terminal.initial_state(
            hereditary,
            starting_maps=source.source.source.incidence.starting_maps,
        )
    )
    h_records = source.source.source.incidence.map_records(h_modules)
    h_states = list(
        source.source.source.incidence.terminal_states(h_initial, h_lengths)
    )
    assert len(h_states) == 1
    h_state = h_states[0]
    h_active = source.source.active_records(h_state, h_records)
    h_inverse_tau = {left: right for right, left in h_state.tau}
    h_vertices = {vertex for arrow in h_state.arrows for vertex in arrow}
    h_vertices |= set(h_state.projectives) | set(h_state.injectives)
    assert h_vertices == set(range(len(h_modules)))
    assert is_directed(h_vertices, h_state.arrows)
    assert all(
        simple_module.projective_dimension(2) in {0, 1}
        for simple_module in hereditary.simple_modules()
    )

    h_rows = []
    for number, (cyclic, orbit) in enumerate(
        source.source.source.incidence.arrow_orbits(h_state)
    ):
        if cyclic:
            continue
        kernel = h_active[orbit[0]][0]["charge"]
        left = h_inverse_tau[kernel]
        right = h_active[orbit[-1]][0]["charge"]
        h_rows.append(
            {
                "orbit_number": number,
                "orbit_length": len(orbit),
                "injective_label_vector": vector(h_modules[left]),
                "projective_label_vector": vector(h_modules[right]),
                "forward_hom": hom_profile(h_modules[left], h_modules[right]),
                "reverse_hom": hom_profile(h_modules[right], h_modules[left]),
                "forward_ext1_dimension": h_modules[left].ext1(
                    h_modules[right]
                ).dimension,
                "reverse_ext1_dimension": h_modules[right].ext1(
                    h_modules[left]
                ).dimension,
            }
        )
    simple_2 = (0, 0, 1, 0, 0)
    simple_3 = (0, 0, 0, 1, 0)
    h_forward = next(
        row
        for row in h_rows
        if row["injective_label_vector"] == simple_2
        and row["projective_label_vector"] == simple_3
    )
    h_reverse = next(
        row
        for row in h_rows
        if row["injective_label_vector"] == simple_3
        and row["projective_label_vector"] == simple_2
    )
    for row in (h_forward, h_reverse):
        assert row["forward_hom"] == row["reverse_hom"] == zero_profile
        assert row["forward_ext1_dimension"] == 0
        assert row["reverse_ext1_dimension"] == 0

    return {
        "schema_version": 1,
        "engine": "qpa Python binding 0.1.0 (source-faithful Rust port)",
        "field": "GF(2)",
        "module_side": "right",
        "path_composition": "left-to-right",
        "presentation": {
            "kind": "incidence algebra",
            "vertices": list(range(6)),
            "hasse_arrows": [
                [0, 1],
                [0, 2],
                [0, 5],
                [1, 4],
                [2, 4],
                [3, 4],
            ],
        },
        "knitted_modules": len(modules),
        "terminal_state_count": len(states),
        "terminal_vertices": len(active_vertices),
        "terminal_arrows": len(state.arrows),
        "terminal_meshes": len(state.tau),
        "representation_directed": True,
        "finite_boundary_orbits": rows,
        "opposite_zero_hom_pairs": [forward, reverse],
        "hereditary_ext_orthogonal_case": {
            "presentation": {
                "kind": "hereditary Dynkin D5 path algebra",
                "hasse_arrows": [[0, 1], [1, 4], [2, 4], [3, 4]],
            },
            "knitted_modules": len(h_modules),
            "terminal_state_count": len(h_states),
            "representation_directed": True,
            "global_dimension_at_most_one": True,
            "opposite_boundary_pairs": [h_forward, h_reverse],
        },
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = verify()
    rendered = json.dumps(result, indent=2, sort_keys=True)
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n")
    print(rendered)


if __name__ == "__main__":
    main()
