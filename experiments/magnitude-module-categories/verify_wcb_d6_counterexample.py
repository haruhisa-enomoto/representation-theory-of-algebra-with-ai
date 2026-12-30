#!/usr/bin/env python3
"""Verify the hereditary D6 counterexample to one-bridge waist-cut balance.

This is a focused verifier, not the discovery search.  It reconstructs the
complete AR category of

    0 -> 2 <- 1,  2 -> 3 -> 4 -> 5

over GF(2), orders the fixed-kernel and fixed-cokernel occurrences by exact
factorization, and checks one mixed bridge whose cut depths are 0 and 2.
"""

from __future__ import annotations

from collections import Counter, defaultdict
import importlib.util
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


tau = load(
    "wcb_d6_tau",
    ROOT
    / "experiments/magnitude-module-categories/verify_tau_orbit_branch_balance_diagnostics.py",
)
factor = load(
    "wcb_d6_factor",
    ROOT
    / "experiments/magnitude-module-categories/verify_charge_factor_order_boundary_exception.py",
)
incidence = tau.source.incidence


def occurrence_maps(modules):
    answer = defaultdict(list)
    for source, module in enumerate(modules):
        for mapping in incidence.starting_maps(module):
            target = incidence.isomorphism_class_index(modules, mapping.range)
            assert target is not None
            answer[(source, target)].append(mapping)
    return answer


def state_occurrences(state, records, modules, maps_by_pair):
    active = tau.active_records(state, records)

    def canonical_map(mapping, source, target):
        source_iso = modules[source].isomorphism_to(mapping.source)
        target_iso = mapping.range.isomorphism_to(modules[target])
        assert source_iso is not None and target_iso is not None
        return source_iso.compose(mapping).compose(target_iso)

    answer = {}
    cursors = Counter()
    for source, target in state.arrows:
        occurrence = cursors[(source, target)]
        cursors[(source, target)] += 1
        node = (source, target, occurrence)
        mapping = canonical_map(
            maps_by_pair[(source, target)][occurrence], source, target
        )
        record = active[(source, target)][occurrence]
        charge_index = record["charge"]
        if record["kind"] == "mono":
            projection = mapping.cokernel_projection()
            identification = projection.range.isomorphism_to(modules[charge_index])
            assert identification is not None
            charge_map = projection.compose(identification)
            middle = modules[target]
        else:
            inclusion = mapping.kernel_inclusion()
            identification = modules[charge_index].isomorphism_to(inclusion.source)
            assert identification is not None
            charge_map = identification.compose(inclusion)
            middle = modules[source]
        answer[node] = {
            "node": node,
            "kind": record["kind"],
            "charge_index": charge_index,
            "charge": modules[charge_index],
            "charge_map": charge_map,
            "middle": middle,
            "mapping": mapping,
        }
    return answer


def ordered_group(group):
    relation = factor.mono_factors if group[0]["kind"] == "mono" else factor.epi_factors
    predecessor_count = Counter()
    for left_index, left in enumerate(group):
        for right_index in range(left_index + 1, len(group)):
            right = group[right_index]
            left_right = relation(left, right)
            right_left = relation(right, left)
            assert left_right != right_left
            predecessor_count[right_index if left_right else left_index] += 1
    return tuple(
        row
        for _index, row in sorted(
            enumerate(group), key=lambda item: predecessor_count[item[0]]
        )
    )


def factors_on_right(target_map, via_map, source, middle, target):
    hom_space = source.hom_basis_to(middle) or []
    ambient = source.hom_basis_with_coefficients_to(target)
    assert ambient is not None
    target_coordinates = ambient.coefficients(target_map)
    assert target_coordinates is not None
    composites = []
    for mapping in hom_space:
        coordinates = ambient.coefficients(mapping.compose(via_map))
        assert coordinates is not None
        composites.append(factor.bits(coordinates))
    return factor.in_span(factor.bits(target_coordinates), composites)


def factors_on_left(target_map, via_map, source, middle, target):
    hom_space = middle.hom_basis_to(target) or []
    ambient = source.hom_basis_with_coefficients_to(target)
    assert ambient is not None
    target_coordinates = ambient.coefficients(target_map)
    assert target_coordinates is not None
    composites = []
    for mapping in hom_space:
        coordinates = ambient.coefficients(via_map.compose(mapping))
        assert coordinates is not None
        composites.append(factor.bits(coordinates))
    return factor.in_span(factor.bits(target_coordinates), composites)


def vector(module):
    return tuple(int(entry) for entry in module.dimension_vector)


def main() -> None:
    edges = [(0, 2), (1, 2), (2, 3), (3, 4), (4, 5)]
    algebra = tau.oriented_dynkin_algebra(edges, 0)
    modules, lengths, _vectors, initial = incidence.terminal.initial_state(
        algebra, starting_maps=incidence.starting_maps
    )
    states = list(incidence.terminal_states(initial, lengths))
    assert len(states) == 1
    state = states[0]
    assert len(modules) == 30
    assert len(state.arrows) == 45
    assert len(state.tau) == 24

    records = incidence.map_records(modules)
    occurrences = state_occurrences(
        state, records, modules, occurrence_maps(modules)
    )
    groups = defaultdict(list)
    for row in occurrences.values():
        groups[(row["kind"], row["charge_index"])].append(row)
    orders = {key: ordered_group(group) for key, group in groups.items()}
    depth = {}
    for key, order in orders.items():
        for position, row in enumerate(order):
            depth[row["node"]] = (
                len(order) - 1 - position if key[0] == "mono" else position
            )

    mesh = 8
    near_node = (19, 8, 0)
    far_node = (2, 0, 0)
    switch_node = (20, 9, 0)
    bridge_node = (18, 8, 0)
    near = occurrences[near_node]
    far = occurrences[far_node]
    switch = occurrences[switch_node]
    assert near["kind"] == far["kind"] == "mono"
    assert switch["kind"] == "epi"
    assert near["charge_index"] == far["charge_index"]
    assert (depth[near_node], depth[far_node], depth[switch_node]) == (0, 1, 2)
    assert vector(near["middle"]) == (1, 1, 1, 0, 0, 0)
    assert vector(switch["middle"]) == (1, 1, 2, 1, 0, 0)

    tau_mesh = dict(state.tau)[mesh]
    incoming = sorted(node for node in occurrences if node[1] == mesh)
    upper = [(tau_mesh, node[0], node[2]) for node in incoming]
    assert near_node in incoming and switch_node in upper
    near_index = incoming.index(near_node)
    switch_index = upper.index(switch_node)
    assert near_index != switch_index
    remaining_index = next(
        index for index in range(3) if index not in {near_index, switch_index}
    )
    assert incoming[remaining_index] == bridge_node

    bridge_right = occurrences[bridge_node]["mapping"].compose(near["charge_map"])
    assert factors_on_right(
        far["charge_map"],
        bridge_right,
        far["middle"],
        modules[bridge_node[0]],
        near["charge"],
    )
    bridge_left = switch["charge_map"].compose(
        occurrences[upper[remaining_index]]["mapping"]
    )

    mono_cut_rows = [
        row
        for row in orders[("mono", near["charge_index"])]
        if factors_on_right(
            bridge_right,
            row["charge_map"],
            modules[bridge_node[0]],
            row["middle"],
            near["charge"],
        )
    ]
    epi_cut_rows = [
        row
        for row in orders[("epi", switch["charge_index"])]
        if factors_on_left(
            bridge_left,
            row["charge_map"],
            switch["charge"],
            row["middle"],
            modules[bridge_node[0]],
        )
    ]
    mono_cut_depth = max(depth[row["node"]] for row in mono_cut_rows)
    epi_cut_depth = max(depth[row["node"]] for row in epi_cut_rows)
    assert (mono_cut_depth, epi_cut_depth) == (0, 2)

    other_switch_depths = [
        depth[node]
        for index, node in enumerate(upper)
        if index != near_index and occurrences[node]["kind"] == "epi"
    ]
    assert sorted(other_switch_depths) == [0, 2]

    certificate = {
        "algebra": {
            "field": "GF(2)",
            "quiver": ["0->2", "1->2", "2->3", "3->4", "4->5"],
            "relations": [],
            "module_side": "right",
            "path_composition": "left-to-right",
        },
        "ar_category": {
            "indecomposables": len(modules),
            "arrows": len(state.arrows),
            "meshes": len(state.tau),
        },
        "witness": {
            "mesh": mesh,
            "mesh_type": [0, 2],
            "near_node": list(near_node),
            "far_node": list(far_node),
            "overshooting_switch_node": list(switch_node),
            "bridge_node": list(bridge_node),
            "near_depth": depth[near_node],
            "far_depth": depth[far_node],
            "escape_depths": sorted(other_switch_depths),
            "mono_cut_depth": mono_cut_depth,
            "epi_cut_depth": epi_cut_depth,
            "near_middle_dimension_vector": list(vector(near["middle"])),
            "switch_middle_dimension_vector": list(vector(switch["middle"])),
        },
    }
    output = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else ROOT / "data/magnitude-module-categories/wcb-d6-counterexample.json"
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(certificate, indent=2, sort_keys=True) + "\n")
    print(json.dumps(certificate, indent=2, sort_keys=True))
    print(f"verified certificate: {output}")


if __name__ == "__main__":
    main()
