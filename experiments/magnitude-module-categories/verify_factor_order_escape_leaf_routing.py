#!/usr/bin/env python3
"""Verify factor-order escape forests and strict leaf-routing diagnostics."""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
import importlib.util
import json
from pathlib import Path
import sys
import tomllib


ROOT = Path(__file__).resolve().parents[2]


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def qpa_package_version():
    package_file = Path(tau.qpa.__file__).resolve()
    pyproject = package_file.parents[2] / "pyproject.toml"
    with pyproject.open("rb") as stream:
        return tomllib.load(stream)["project"]["version"]


extreme = load(
    "factor_gap_extreme",
    ROOT
    / "experiments/magnitude-module-categories/verify_monochromatic_factor_extremality.py",
)
tau = extreme.tau
incidence = extreme.incidence
hall = load(
    "factor_gap_hall",
    ROOT / "experiments/magnitude-module-categories/verify_arrow_orbit_mesh_hall.py",
)


def maximum_demand_deficiency(
    neighbors, allowed_resources, forced_demands, demand_weight=2
):
    """Maximize ``w|T|-|N(T)|`` subject to containing forced demands."""

    demands = tuple(sorted(neighbors, key=repr))
    resources = tuple(
        sorted(
            set().union(
                *(neighbors[demand] & allowed_resources for demand in demands)
            ),
            key=repr,
        )
    )
    source_vertex, target_vertex = 0, 1
    demand_vertex = {
        demand: 2 + number for number, demand in enumerate(demands)
    }
    resource_vertex = {
        resource: 2 + len(demands) + number
        for number, resource in enumerate(resources)
    }
    infinity = 1 + demand_weight * len(demands) + len(resources)
    network = hall.Dinic(2 + len(demands) + len(resources))
    for demand in demands:
        network.add_edge(
            source_vertex,
            demand_vertex[demand],
            infinity if demand in forced_demands else demand_weight,
        )
        for resource in neighbors[demand] & allowed_resources:
            network.add_edge(
                demand_vertex[demand], resource_vertex[resource], infinity
            )
    for resource in resources:
        network.add_edge(resource_vertex[resource], target_vertex, 1)
    network.max_flow(source_vertex, target_vertex)
    reachable = network.reachable_from(source_vertex)
    selected_demands = {
        demand for demand, vertex in demand_vertex.items() if vertex in reachable
    }
    assert forced_demands <= selected_demands
    selected_resources = set().union(
        *(
            neighbors[demand] & allowed_resources
            for demand in selected_demands
        )
    )
    deficiency = demand_weight * len(selected_demands) - len(selected_resources)
    return deficiency, selected_demands, selected_resources


def factors_on_right(target_map, via_map, source, middle, target):
    """Return whether target_map:S->T factors as S->M->T through via_map:M->T."""
    hom_space = source.hom_basis_to(middle) or []
    ambient = source.hom_basis_with_coefficients_to(target)
    assert ambient is not None
    target_coordinates = ambient.coefficients(target_map)
    assert target_coordinates is not None
    composites = []
    for mapping in hom_space:
        coordinates = ambient.coefficients(mapping.compose(via_map))
        assert coordinates is not None
        composites.append(extreme.factor.bits(coordinates))
    return extreme.factor.in_span(extreme.factor.bits(target_coordinates), composites)


def factors_on_left(target_map, via_map, source, middle, target):
    """Return whether target_map:S->T factors as S->M->T through via_map:S->M."""
    hom_space = middle.hom_basis_to(target) or []
    ambient = source.hom_basis_with_coefficients_to(target)
    assert ambient is not None
    target_coordinates = ambient.coefficients(target_map)
    assert target_coordinates is not None
    composites = []
    for mapping in hom_space:
        coordinates = ambient.coefficients(via_map.compose(mapping))
        assert coordinates is not None
        composites.append(extreme.factor.bits(coordinates))
    return extreme.factor.in_span(extreme.factor.bits(target_coordinates), composites)


def image_vectors_on_source(via_map, source, middle, target):
    hom_space = source.hom_basis_to(middle) or []
    ambient = source.hom_basis_with_coefficients_to(target)
    assert ambient is not None
    vectors = []
    for mapping in hom_space:
        coordinates = ambient.coefficients(mapping.compose(via_map))
        assert coordinates is not None
        vectors.append(extreme.factor.bits(coordinates))
    return vectors


def vector_rank(vectors):
    pivots = {}
    for vector in vectors:
        while vector:
            pivot = vector.bit_length() - 1
            if pivot in pivots:
                vector ^= pivots[pivot]
            else:
                pivots[pivot] = vector
                break
    return len(pivots)


def image_sum_length(maps, middles, modules, target):
    """Composition length of the generated image functor over the split GF(2) corpus."""
    return sum(
        vector_rank(
            [
                vector
                for via_map, middle in zip(maps, middles, strict=True)
                for vector in image_vectors_on_source(
                    via_map, source, middle, target
                )
            ]
        )
        for source in modules
    )


def defect_dimension_vector(mapping, source_module, target_module, modules):
    return tuple(
        len(test_module.hom_basis_to(target_module) or [])
        - vector_rank(
            image_vectors_on_source(
                mapping, test_module, source_module, target_module
            )
        )
        for test_module in modules
    )


def mono_bridge_intersection_is_far(bridges, far, modules):
    assert len(bridges) == 2
    (left_map, left_middle), (right_map, right_middle) = bridges
    for source in modules:
        left = image_vectors_on_source(
            left_map, source, left_middle, far["charge"]
        )
        right = image_vectors_on_source(
            right_map, source, right_middle, far["charge"]
        )
        far_vectors = image_vectors_on_source(
            far["charge_map"], source, far["middle"], far["charge"]
        )
        intersection_dimension = (
            vector_rank(left) + vector_rank(right) - vector_rank(left + right)
        )
        if intersection_dimension != vector_rank(far_vectors):
            return False
    return True


def role_summary(rows):
    return tuple(
        sorted(
            (
                role,
                alpha,
                p_value,
                q_value,
            )
            for role, alpha, p_value, q_value, _target, _index in rows
        )
    )


def analyze_state(name, state, records, modules, maps_by_pair, summary):
    occurrences = extreme.state_occurrences(state, records, modules, maps_by_pair)
    active = tau.active_records(state, records)
    roles = defaultdict(list)
    mesh_nodes = {}
    fixed_adjacency = set()
    orbit_rows = hall.orbit_expanded_graph(state)[1]
    orbit_of = {
        node: number
        for number, (_cyclic, nodes, _meshes) in enumerate(orbit_rows)
        for node in nodes
    }
    parent = list(range(len(orbit_rows)))
    terminal_surplus = 0
    one_mesh_count = 0
    three_mesh_count = 0

    if "--length-fraction" in sys.argv:
        for cyclic, orbit_nodes, orbit_meshes in orbit_rows:
            allocation = Fraction(0)
            orbit_node_set = set(orbit_nodes)
            for mesh in orbit_meshes:
                lower_nodes = [
                    node for node in orbit_node_set if node[1] == mesh
                ]
                assert len(lower_nodes) == 1
                middle = lower_nodes[0][0]
                tau_mesh = dict(state.tau)[mesh]
                middle_length = sum(
                    int(x) for x in modules[middle].dimension_vector
                )
                endpoint_length = sum(
                    int(x) for x in modules[mesh].dimension_vector
                ) + sum(int(x) for x in modules[tau_mesh].dimension_vector)
                allocation += Fraction(2 * middle_length, endpoint_length)
            gap = allocation - len(orbit_nodes)
            summary["length_fraction_orbit_gap_sign"][(gap >= 0, cyclic)] += 1
            if gap < 0:
                summary["length_fraction_orbit_failures"].append(
                    (name, cyclic, len(orbit_nodes), len(orbit_meshes), gap)
                )

    def find(number):
        while parent[number] != number:
            parent[number] = parent[parent[number]]
            number = parent[number]
        return number

    def union(left, right):
        left, right = find(left), find(right)
        if left != right:
            parent[right] = left
    cursors = Counter()
    for target, tau_target in state.tau:
        incoming = []
        for source, right in state.arrows:
            if right != target:
                continue
            occurrence = cursors[(source, right)]
            cursors[(source, right)] += 1
            incoming.append((source, right, occurrence))
        incoming.sort(key=repr)
        upper = [(tau_target, node[0], node[2]) for node in incoming]
        alpha = len(incoming)
        p_value = sum(active[(node[0], node[1])][node[2]]["kind"] == "mono" for node in upper)
        q_value = sum(active[(node[0], node[1])][node[2]]["kind"] == "mono" for node in incoming)
        if alpha == 3:
            terminal_surplus += q_value - p_value - 1
            three_mesh_count += 1
        elif alpha == 1:
            one_mesh_count += 1
        for index, node in enumerate(incoming):
            roles[node].append(("L", alpha, p_value, q_value, target, index))
        for index, node in enumerate(upper):
            roles[node].append(("U", alpha, p_value, q_value, target, index))
        mesh_nodes[target] = (incoming, upper)
        if alpha == 2:
            for index in range(2):
                left, right = upper[index], incoming[1 - index]
                if occurrences[left]["kind"] == occurrences[right]["kind"]:
                    fixed_adjacency.add(frozenset((left, right)))
        arms = [orbit_of[node] for node in incoming]
        if alpha == 3 or (alpha == 2 and not (p_value == q_value == 1)):
            for arm in arms[1:]:
                union(arms[0], arm)

    block_of = {node: find(orbit_of[node]) for node in occurrences}
    tau_map = dict(state.tau)

    groups = defaultdict(list)
    for row in occurrences.values():
        groups[(row["kind"], row["charge_index"])].append(row)
    orders = {key: extreme.ordered_group(group) for key, group in groups.items()}
    depth = {}
    for key, order in orders.items():
        for position, row in enumerate(order):
            depth[row["node"]] = (
                len(order) - 1 - position if key[0] == "mono" else position
            )
    defect_length = {}
    if "--all-defects" in sys.argv:
        for row in occurrences.values():
            if row["kind"] == "mono":
                mapping = row["charge_map"]
                source_module = row["middle"]
                target_module = row["charge"]
            else:
                mapping = row["mapping"]
                source_module = modules[row["node"][0]]
                target_module = modules[row["node"][1]]
            defect_length[row["node"]] = sum(
                defect_dimension_vector(
                    mapping, source_module, target_module, modules
                )
            )
        summary["state_actual_defect_balance"][
            (
                terminal_surplus,
                sum(
                    defect_length[row["node"]]
                    for row in occurrences.values()
                    if row["kind"] == "mono"
                )
                - sum(
                    defect_length[row["node"]]
                    for row in occurrences.values()
                    if row["kind"] == "epi"
                ),
                sum(
                    defect_length[row["node"]] - depth[row["node"]] - 1
                    for row in occurrences.values()
                    if row["kind"] == "mono"
                )
                - sum(
                    defect_length[row["node"]] - depth[row["node"]] - 1
                    for row in occurrences.values()
                    if row["kind"] == "epi"
                ),
            )
        ] += 1
    transition_edges = []
    state_local_cover_count = 0
    state_switch_cover_count = 0
    state_boundary_cover_count = 0
    cover_events_by_mesh = defaultdict(set)
    mono_defect_total = sum(
        depth[row["node"]] + 1
        for row in occurrences.values()
        if row["kind"] == "mono"
    )
    epi_defect_total = sum(
        depth[row["node"]] + 1
        for row in occurrences.values()
        if row["kind"] == "epi"
    )
    summary["state_global_defect_balance"][
        (
            terminal_surplus,
            mono_defect_total - epi_defect_total,
            sum(row["kind"] == "mono" for row in occurrences.values())
            - sum(row["kind"] == "epi" for row in occurrences.values()),
        )
    ] += 1
    if "--all-defects" in sys.argv:
        for row in occurrences.values():
            summary["occurrence_defect_length_gap"][
                (
                    row["kind"],
                    defect_length[row["node"]] - depth[row["node"]] - 1,
                )
            ] += 1
    for key, order in orders.items():
        for left, right in zip(order, order[1:]):
            pair = frozenset((left["node"], right["node"]))
            if pair in fixed_adjacency:
                summary["local"] += 1
                state_local_cover_count += 1
                near = right if key[0] == "mono" else left
                far = left if key[0] == "mono" else right
                transition_edges.append((far["node"], near["node"], "local"))
                if "--all-defects" in sys.argv:
                    near_excess = (
                        defect_length[near["node"]] - depth[near["node"]] - 1
                    )
                    far_excess = (
                        defect_length[far["node"]] - depth[far["node"]] - 1
                    )
                    summary["local_defect_excess_change"][
                        (key[0], far_excess - near_excess)
                    ] += 1
                continue
            summary["nonlocal"] += 1
            left_roles = role_summary(roles[left["node"]])
            right_roles = role_summary(roles[right["node"]])
            has_three = any(row[1] == 3 for row in left_roles + right_roles)
            has_one = any(row[1] == 1 for row in left_roles + right_roles)
            summary["nonlocal_has_three"][has_three] += 1
            summary["nonlocal_has_one"][has_one] += 1
            summary["nonlocal_same_block"][
                block_of[left["node"]] == block_of[right["node"]]
            ] += 1
            near = right if key[0] == "mono" else left
            far = left if key[0] == "mono" else right
            switch_depths = []
            actual_switch_depths = []
            actual_switch_rows = []
            actual_mono_bridges = []
            actual_mono_cut_sets = []
            for role, alpha, p_value, q_value, target, index in roles[near["node"]]:
                incoming, upper = mesh_nodes[target]
                if key[0] == "mono" and role == "L" and alpha == 3:
                    for other_index, node in enumerate(upper):
                        if other_index == index or occurrences[node]["kind"] != "epi":
                            continue
                        switch_depths.append(depth[node])
                        bridge_index = next(
                            value
                            for value in range(3)
                            if value not in {index, other_index}
                        )
                        bridge_node = incoming[bridge_index]
                        bridge_map = occurrences[bridge_node]["mapping"].compose(
                            near["charge_map"]
                        )
                        if factors_on_right(
                            far["charge_map"],
                            bridge_map,
                            far["middle"],
                            modules[bridge_node[0]],
                            near["charge"],
                        ):
                            actual_switch_depths.append(depth[node])
                            actual_switch_rows.append((depth[node], target, index, other_index, node))
                            actual_mono_bridges.append(
                                (bridge_map, modules[bridge_node[0]])
                            )
                            summary["actual_each_vs_near"][
                                depth[node] - depth[near["node"]]
                            ] += 1
                            summary["actual_each_vs_far"][
                                depth[node] - depth[far["node"]]
                            ] += 1
                            if "--depth-only" in sys.argv:
                                continue
                            kernel_key = ("epi", occurrences[node]["charge_index"])
                            bridge_left = occurrences[node]["charge_map"].compose(
                                occurrences[upper[bridge_index]]["mapping"]
                            )
                            mono_cut_rows = [
                                row
                                for row in orders[key]
                                if factors_on_right(
                                    bridge_map,
                                    row["charge_map"],
                                    modules[bridge_node[0]],
                                    row["middle"],
                                    near["charge"],
                                )
                            ]
                            epi_cut_rows = [
                                row
                                for row in orders[kernel_key]
                                if factors_on_left(
                                    bridge_left,
                                    row["charge_map"],
                                    occurrences[node]["charge"],
                                    row["middle"],
                                    modules[bridge_node[0]],
                                )
                            ]
                            assert mono_cut_rows and epi_cut_rows
                            mono_cut = [depth[row["node"]] for row in mono_cut_rows]
                            epi_cut = [depth[row["node"]] for row in epi_cut_rows]
                            translated_mono = sorted(
                                tau_map[row["node"][1]]
                                for row in mono_cut_rows
                                if row["node"][1] in tau_map
                            )
                            noninjective_epi = sorted(
                                row["node"][0]
                                for row in epi_cut_rows
                                if not modules[row["node"][0]].is_injective
                            )
                            actual_mono_cut_sets.append(
                                {
                                    "translated": frozenset(translated_mono),
                                    "epi_sources": frozenset(noninjective_epi),
                                    "mono_all": frozenset(
                                        row["node"][1] for row in mono_cut_rows
                                    ),
                                    "epi_all": frozenset(
                                        row["node"][0] for row in epi_cut_rows
                                    ),
                                    "mono_count": len(mono_cut_rows),
                                    "epi_count": len(epi_cut_rows),
                                }
                            )
                            summary["bridge_tau_cut_match"][
                                (
                                    translated_mono == noninjective_epi,
                                    len(mono_cut_rows) - len(translated_mono),
                                    len(epi_cut_rows) - len(noninjective_epi),
                                )
                            ] += 1
                            cut_difference = max(epi_cut) - max(mono_cut)
                            if abs(cut_difference) > 1:
                                summary["bridge_cut_failures"].append(
                                    {
                                        "name": name,
                                        "kind": key[0],
                                        "mesh": target,
                                        "mesh_type": (p_value, q_value),
                                        "near": near["node"],
                                        "far": far["node"],
                                        "switch": node,
                                        "bridge": bridge_node,
                                        "near_depth": depth[near["node"]],
                                        "far_depth": depth[far["node"]],
                                        "switch_depth": depth[node],
                                        "mono_cut_max": max(mono_cut),
                                        "epi_cut_max": max(epi_cut),
                                        "near_vector": tuple(
                                            int(x)
                                            for x in near["middle"].dimension_vector
                                        ),
                                        "switch_vector": tuple(
                                            int(x)
                                            for x in occurrences[node]["middle"].dimension_vector
                                        ),
                                    }
                                )
                            summary["bridge_tau_cut_profile"][
                                (
                                    cut_difference,
                                    len(translated_mono),
                                    len(noninjective_epi),
                                    len(set(translated_mono) & set(noninjective_epi)),
                                )
                            ] += 1
                            summary["bridge_cut_difference"][cut_difference] += 1
                            bridge_module = modules[bridge_node[0]]
                            summary["bridge_cut_profile"][
                                (
                                    cut_difference,
                                    p_value,
                                    q_value,
                                    bridge_module.is_projective,
                                    bridge_module.is_injective,
                                    sum(int(x) for x in near["charge"].dimension_vector) == 1,
                                    sum(
                                        int(x)
                                        for x in occurrences[node]["charge"].dimension_vector
                                    )
                                    == 1,
                                )
                            ] += 1
                if key[0] == "epi" and role == "U" and alpha == 3:
                    for other_index, node in enumerate(incoming):
                        if other_index == index or occurrences[node]["kind"] != "mono":
                            continue
                        switch_depths.append(depth[node])
                        bridge_index = next(
                            value
                            for value in range(3)
                            if value not in {index, other_index}
                        )
                        bridge_node = upper[bridge_index]
                        bridge_map = near["charge_map"].compose(
                            occurrences[bridge_node]["mapping"]
                        )
                        if factors_on_left(
                            far["charge_map"],
                            bridge_map,
                            near["charge"],
                            modules[bridge_node[1]],
                            far["middle"],
                        ):
                            actual_switch_depths.append(depth[node])
                            actual_switch_rows.append((depth[node], target, index, other_index, node))
                            summary["actual_each_vs_near"][
                                depth[node] - depth[near["node"]]
                            ] += 1
                            summary["actual_each_vs_far"][
                                depth[node] - depth[far["node"]]
                            ] += 1
                            if "--depth-only" in sys.argv:
                                continue
                            cokernel_key = ("mono", occurrences[node]["charge_index"])
                            bridge_right = occurrences[incoming[bridge_index]][
                                "mapping"
                            ].compose(occurrences[node]["charge_map"])
                            epi_cut_rows = [
                                row
                                for row in orders[key]
                                if factors_on_left(
                                    bridge_map,
                                    row["charge_map"],
                                    near["charge"],
                                    row["middle"],
                                    modules[bridge_node[1]],
                                )
                            ]
                            mono_cut_rows = [
                                row
                                for row in orders[cokernel_key]
                                if factors_on_right(
                                    bridge_right,
                                    row["charge_map"],
                                    modules[bridge_node[1]],
                                    row["middle"],
                                    occurrences[node]["charge"],
                                )
                            ]
                            assert mono_cut_rows and epi_cut_rows
                            mono_cut = [depth[row["node"]] for row in mono_cut_rows]
                            epi_cut = [depth[row["node"]] for row in epi_cut_rows]
                            translated_mono = sorted(
                                tau_map[row["node"][1]]
                                for row in mono_cut_rows
                                if row["node"][1] in tau_map
                            )
                            noninjective_epi = sorted(
                                row["node"][0]
                                for row in epi_cut_rows
                                if not modules[row["node"][0]].is_injective
                            )
                            summary["bridge_tau_cut_match"][
                                (
                                    translated_mono == noninjective_epi,
                                    len(mono_cut_rows) - len(translated_mono),
                                    len(epi_cut_rows) - len(noninjective_epi),
                                )
                            ] += 1
                            cut_difference = max(mono_cut) - max(epi_cut)
                            if abs(cut_difference) > 1:
                                summary["bridge_cut_failures"].append(
                                    {
                                        "name": name,
                                        "kind": key[0],
                                        "mesh": target,
                                        "mesh_type": (p_value, q_value),
                                        "near": near["node"],
                                        "far": far["node"],
                                        "switch": node,
                                        "bridge": bridge_node,
                                        "near_depth": depth[near["node"]],
                                        "far_depth": depth[far["node"]],
                                        "switch_depth": depth[node],
                                        "mono_cut_max": max(mono_cut),
                                        "epi_cut_max": max(epi_cut),
                                        "near_vector": tuple(
                                            int(x)
                                            for x in near["middle"].dimension_vector
                                        ),
                                        "switch_vector": tuple(
                                            int(x)
                                            for x in occurrences[node]["middle"].dimension_vector
                                        ),
                                    }
                                )
                            summary["bridge_tau_cut_profile"][
                                (
                                    cut_difference,
                                    len(translated_mono),
                                    len(noninjective_epi),
                                    len(set(translated_mono) & set(noninjective_epi)),
                                )
                            ] += 1
                            summary["bridge_cut_difference"][cut_difference] += 1
                            bridge_module = modules[bridge_node[1]]
                            summary["bridge_cut_profile"][
                                (
                                    cut_difference,
                                    p_value,
                                    q_value,
                                    bridge_module.is_projective,
                                    bridge_module.is_injective,
                                    sum(int(x) for x in near["charge"].dimension_vector) == 1,
                                    sum(
                                        int(x)
                                        for x in occurrences[node]["charge"].dimension_vector
                                    )
                                    == 1,
                                )
                            ] += 1
            summary["switch_exists"][bool(switch_depths)] += 1
            if switch_depths:
                summary["switch_min_vs_far"][min(switch_depths) - depth[far["node"]]] += 1
                summary["switch_min_vs_near"][min(switch_depths) - depth[near["node"]]] += 1
            summary["actual_switch_exists"][bool(actual_switch_depths)] += 1
            if actual_switch_depths:
                state_switch_cover_count += 1
                for _switch_depth, switch_mesh, _index, _other_index, _switch_node in actual_switch_rows:
                    cover_events_by_mesh[switch_mesh].add((key[0], far["node"]))
                transition_edges.extend(
                    (far["node"], row[4], "switch")
                    for row in actual_switch_rows
                )
                if "--all-defects" in sys.argv:
                    far_excess = (
                        defect_length[far["node"]] - depth[far["node"]] - 1
                    )
                    for _switch_depth, _target, _index, _other_index, switch_node in actual_switch_rows:
                        switch_excess = (
                            defect_length[switch_node] - depth[switch_node] - 1
                        )
                        summary["switch_defect_excess_drop"][
                            (key[0], far_excess - switch_excess)
                        ] += 1
                if max(actual_switch_depths) > depth[near["node"]] + 1:
                    summary["single_bridge_overshoot_witnesses"].append(
                        {
                            "name": name,
                            "kind": key[0],
                            "near": near["node"],
                            "far": far["node"],
                            "near_depth": depth[near["node"]],
                            "far_depth": depth[far["node"]],
                            "switches": tuple(
                                (row[4], row[0], row[2], row[3])
                                for row in actual_switch_rows
                            ),
                        }
                    )
                summary["actual_tuple_vs_near"][
                    tuple(
                        sorted(
                            value - depth[near["node"]]
                            for value in actual_switch_depths
                        )
                    )
                ] += 1
                summary["actual_min_vs_far"][min(actual_switch_depths) - depth[far["node"]]] += 1
                summary["actual_min_vs_near"][min(actual_switch_depths) - depth[near["node"]]] += 1
                if min(actual_switch_depths) == depth[far["node"]]:
                    for switch_depth, target, _index, _other_index, switch_node in actual_switch_rows:
                        if switch_depth != depth[far["node"]]:
                            continue
                        mesh_role = next(
                            row for row in roles[near["node"]]
                            if row[4] == target and row[1] == 3
                        )
                        summary["rank_equality_profile"][
                            (
                                key[0],
                                mesh_role[2],
                                mesh_role[3],
                                depth[near["node"]],
                                depth[far["node"]],
                                role_summary(roles[switch_node]),
                            )
                        ] += 1
            else:
                state_boundary_cover_count += 1
            if key[0] == "mono" and len(actual_mono_bridges) == 2:
                summary["two_escape_local_role_profile"][
                    (
                        tuple(sorted(actual_switch_depths)),
                        tuple(
                            sorted(
                                (role_summary(roles[row[4]]) for row in actual_switch_rows),
                                key=repr,
                            )
                        ),
                    )
                ] += 1
                (left_map, left_middle), (right_map, right_middle) = (
                    actual_mono_bridges
                )
                left_in_right = factors_on_right(
                    left_map,
                    right_map,
                    left_middle,
                    right_middle,
                    far["charge"],
                )
                right_in_left = factors_on_right(
                    right_map,
                    left_map,
                    right_middle,
                    left_middle,
                    far["charge"],
                )
                summary["mono_bridge_comparison_profile"][
                    (
                        tuple(
                            sorted(
                                value - depth[near["node"]]
                                for value in actual_switch_depths
                            )
                        ),
                        left_in_right,
                        right_in_left,
                    )
                ] += 1
                summary["mono_bridge_intersection_is_far"][
                    mono_bridge_intersection_is_far(
                        actual_mono_bridges, far, modules
                    )
                ] += 1
                bridge_maps = [left_map, right_map]
                bridge_middles = [left_middle, right_middle]
                radical_length = image_sum_length(
                    bridge_maps, bridge_middles, modules, far["charge"]
                )
                far_length = image_sum_length(
                    [far["charge_map"]], [far["middle"]], modules, far["charge"]
                )
                near_length = image_sum_length(
                    [near["charge_map"]], [near["middle"]], modules, far["charge"]
                )
                representable_length = sum(
                    len(source.hom_basis_to(far["charge"]) or [])
                    for source in modules
                )
                arm_quotient_lengths = tuple(
                    sorted(
                        radical_length
                        - image_sum_length(
                            [bridge_map], [bridge_middle], modules, far["charge"]
                        )
                        for bridge_map, bridge_middle in actual_mono_bridges
                    )
                )
                summary["two_branch_functor_length_profile"][
                    (
                        depth[near["node"]],
                        depth[far["node"]],
                        tuple(sorted(actual_switch_depths)),
                        arm_quotient_lengths,
                        radical_length - far_length,
                        near_length - radical_length,
                        representable_length - near_length,
                        near_length - far_length,
                    )
                ] += 1
                q_defect = defect_dimension_vector(
                    near["charge_map"], near["middle"], near["charge"], modules
                )
                arm_defects = [
                    defect_dimension_vector(
                        occurrences[row[4]]["mapping"],
                        modules[row[4][0]],
                        modules[row[4][1]],
                        modules,
                    )
                    for row in actual_switch_rows
                ]
                arm_excess = tuple(
                    sorted(
                        (
                            sum(max(0, arm_value - q_value) for arm_value, q_value in zip(arm, q_defect, strict=True)),
                            sum(max(0, q_value - arm_value) for arm_value, q_value in zip(arm, q_defect, strict=True)),
                        )
                        for arm in arm_defects
                    )
                )
                summary["two_branch_defect_vector_excess_profile"][
                    (
                        depth[near["node"]],
                        tuple(sorted(actual_switch_depths)),
                        arm_excess,
                    )
                ] += 1
                q_support = {
                    index for index, value in enumerate(q_defect) if value
                }
                arm_supports = [
                    {index for index, value in enumerate(arm) if value}
                    for arm in arm_defects
                ]
                translated_q = {tau_map[index] for index in q_support if index in tau_map}
                inverse_tau = {value: key for key, value in tau_map.items()}
                inverse_translated_q = {
                    inverse_tau[index] for index in q_support if index in inverse_tau
                }
                support_relations = tuple(
                    sorted(
                        (
                            len(arm),
                            len(arm & q_support),
                            len(arm & translated_q),
                            len(arm & inverse_translated_q),
                        )
                        for arm in arm_supports
                    )
                )
                summary["two_branch_defect_support_profile"][
                    (
                        len(q_support),
                        max(q_defect, default=0),
                        tuple(sorted(max(arm, default=0) for arm in arm_defects)),
                        support_relations,
                        len(arm_supports[0] & arm_supports[1]),
                    )
                ] += 1
                if len(actual_mono_cut_sets) == 2:
                    left_cut, right_cut = actual_mono_cut_sets
                    translated = left_cut["translated"]
                    assert translated == right_cut["translated"]
                    left_epi = left_cut["epi_sources"]
                    right_epi = right_cut["epi_sources"]
                    summary["two_branch_tau_set_profile"][
                        (
                            len(translated),
                            len(left_epi),
                            len(right_epi),
                            len(left_epi & translated),
                            len(right_epi & translated),
                            len(left_epi & right_epi),
                            len((left_epi | right_epi) - translated),
                            len(translated - (left_epi | right_epi)),
                        )
                    ] += 1
            summary["profile"][(key[0], left_roles, right_roles)] += 1
            if not has_three:
                summary["failures"].append(
                    (name, key, left["node"], right["node"], left_roles, right_roles)
                )

    transition_indegree = Counter(target for _source, target, _kind in transition_edges)
    transition_outdegree = Counter(source for source, _target, _kind in transition_edges)
    switch_indegree = Counter(
        target for _source, target, kind in transition_edges if kind == "switch"
    )
    summary["transition_reuse_profile"][
        (
            max(transition_indegree.values(), default=0),
            max(switch_indegree.values(), default=0),
            sum(value > 1 for value in transition_indegree.values()),
            sum(value > 1 for value in switch_indegree.values()),
            max(transition_outdegree.values(), default=0),
        )
    ] += 1
    if any(value > 1 for value in switch_indegree.values()):
        summary["transition_reuse_witnesses"].append(
            {
                "name": name,
                "targets": tuple(
                    (
                        target,
                        switch_indegree[target],
                        depth[target],
                        role_summary(roles[target]),
                        tuple(
                            (
                                source,
                                depth[source],
                                role_summary(roles[source]),
                            )
                            for source, edge_target, kind in transition_edges
                            if edge_target == target and kind == "switch"
                        ),
                    )
                    for target in sorted(switch_indegree, key=repr)
                    if switch_indegree[target] > 1
                ),
            }
        )

    vertices = set(occurrences)
    undirected_edges = {
        frozenset((source, target))
        for source, target, _kind in transition_edges
        if source != target
    }
    parent_transition = {vertex: vertex for vertex in vertices}

    def transition_find(vertex):
        while parent_transition[vertex] != vertex:
            parent_transition[vertex] = parent_transition[parent_transition[vertex]]
            vertex = parent_transition[vertex]
        return vertex

    for edge in undirected_edges:
        source, target = tuple(edge)
        source_root = transition_find(source)
        target_root = transition_find(target)
        if source_root != target_root:
            parent_transition[target_root] = source_root
    component_count = len({transition_find(vertex) for vertex in vertices})
    cycle_rank = len(undirected_edges) - len(vertices) + component_count
    summary["transition_topology_profile"][
        (
            terminal_surplus,
            one_mesh_count,
            sum(not cyclic for cyclic, _nodes, _meshes in orbit_rows),
            three_mesh_count,
            len(groups),
            state_local_cover_count,
            state_switch_cover_count,
            state_boundary_cover_count,
            len(groups)
            + state_boundary_cover_count
            - state_switch_cover_count
            - 2 * one_mesh_count
            + sum(not cyclic for cyclic, _nodes, _meshes in orbit_rows),
            (
                sum(
                    defect_length[node] - depth[node] - 1
                    for node in occurrences
                )
                if "--all-defects" in sys.argv
                else None
            ),
            len(vertices),
            len(undirected_edges),
            component_count,
            cycle_rank,
            sum(value == 0 for value in (transition_outdegree[v] for v in vertices)),
            sum(value == 2 for value in transition_outdegree.values()),
        )
    ] += 1
    if cycle_rank:
        summary["transition_cycle_witnesses"].append(
            {
                "name": name,
                "cycle_rank": cycle_rank,
                "edges": tuple(transition_edges),
            }
        )

    local_parent = {vertex: vertex for vertex in vertices}

    def local_find(vertex):
        while local_parent[vertex] != vertex:
            local_parent[vertex] = local_parent[local_parent[vertex]]
            vertex = local_parent[vertex]
        return vertex

    for source, target, kind in transition_edges:
        if kind != "local":
            continue
        source_root = local_find(source)
        target_root = local_find(target)
        if source_root != target_root:
            local_parent[target_root] = source_root
    contracted_switches = [
        (local_find(source), local_find(target))
        for source, target, kind in transition_edges
        if kind == "switch"
    ]
    contracted_indegree = Counter(target for _source, target in contracted_switches)
    contracted_outdegree = Counter(source for source, _target in contracted_switches)
    contracted_choices = defaultdict(set)
    for source, target in contracted_switches:
        contracted_choices[source].add(target)
    summary["contracted_transition_profile"][
        (
            max(contracted_indegree.values(), default=0),
            max(contracted_outdegree.values(), default=0),
            min((len(targets) for targets in contracted_choices.values()), default=0),
            max((len(targets) for targets in contracted_choices.values()), default=0),
            sum(value > 2 for value in contracted_indegree.values()),
            sum(len(targets) < 2 for targets in contracted_choices.values()),
        )
    ] += 1
    assert len(contracted_choices) == state_switch_cover_count
    assert all(len(targets) == 2 for targets in contracted_choices.values())

    chosen_target = {}

    def assign_escape(source, seen):
        for target in contracted_choices[source]:
            if target in seen:
                continue
            seen.add(target)
            previous = next(
                (left for left, right in chosen_target.items() if right == target),
                None,
            )
            if previous is None or assign_escape(previous, seen):
                chosen_target[source] = target
                return True
        return False

    for source in contracted_choices:
        assert assign_escape(source, set())
    strip_vertices = {local_find(vertex) for vertex in vertices}

    def endpoint_data(selection):
        selected_predecessor = {
            target: source for source, target in selection.items()
        }

        def selected_source(strip):
            seen = set()
            while strip in selected_predecessor:
                assert strip not in seen
                seen.add(strip)
                strip = selected_predecessor[strip]
            return strip

        source_strips = strip_vertices - set(selected_predecessor)
        endpoint_demand_neighbors = {}
        endpoint_demand_nodes = {}
        endpoint_demand_boundaries = {}
        finite_demand_number = 0
        for cyclic, orbit_nodes, _orbit_meshes in orbit_rows:
            if cyclic:
                continue
            demand = ("finite", finite_demand_number)
            endpoint_demand_nodes[demand] = set(orbit_nodes)
            endpoint_demand_boundaries[demand] = tuple(
                selected_source(local_find(node))
                for node in (orbit_nodes[0], orbit_nodes[-1])
            )
            endpoint_demand_neighbors[demand] = {
                selected_source(local_find(node))
                for node in orbit_nodes
            }
            finite_demand_number += 1
        for mesh, (incoming, upper) in mesh_nodes.items():
            if len(incoming) != 3:
                continue
            demand = ("mesh", mesh)
            endpoint_demand_nodes[demand] = set(incoming + upper)
            endpoint_demand_neighbors[demand] = {
                selected_source(local_find(node))
                for node in incoming + upper
            }

        endpoint_clones = [
            (demand, copy)
            for demand in endpoint_demand_neighbors
            for copy in range(2)
        ]

        def matching_size(allowed_sources, clones=endpoint_clones):
            endpoint_match = {}

            def assign_endpoint(clone, seen):
                demand, _copy = clone
                for source in endpoint_demand_neighbors[demand] & allowed_sources:
                    if source in seen:
                        continue
                    seen.add(source)
                    previous = endpoint_match.get(source)
                    if previous is None or assign_endpoint(previous, seen):
                        endpoint_match[source] = clone
                        return True
                return False

            return sum(assign_endpoint(clone, set()) for clone in clones)

        endpoint_matching_size = matching_size(source_strips)
        leaf_source_paths = {
            selected_source(local_find(node))
            for incoming, upper in mesh_nodes.values()
            if len(incoming) == 1
            for node in incoming + upper
        }
        leaf_matching_size = matching_size(leaf_source_paths)
        reserve_matching_sizes = {}
        for demand in endpoint_demand_neighbors:
            if demand[0] != "mesh":
                continue
            reserve_clones = endpoint_clones + [(demand, 2), (demand, 3)]
            reserve_matching_sizes[demand] = matching_size(
                leaf_source_paths, reserve_clones
            )
        finite_endpoint_source_counts = tuple(
            sorted(
                len(neighbors)
                for demand, neighbors in endpoint_demand_neighbors.items()
                if demand[0] == "finite"
            )
        )
        three_mesh_source_counts = tuple(
            sorted(
                len(neighbors)
                for demand, neighbors in endpoint_demand_neighbors.items()
                if demand[0] == "mesh"
            )
        )
        marked_source_strips = set()
        boundary_overlap = 0
        for demand, neighbors in endpoint_demand_neighbors.items():
            if demand[0] != "finite":
                continue
            boundary_overlap += len(marked_source_strips & neighbors)
            marked_source_strips.update(neighbors)
        endpoint_source_degree = Counter(
            source
            for neighbors in endpoint_demand_neighbors.values()
            for source in neighbors
        )
        remaining_demands = set(endpoint_demand_neighbors)
        peel_order = []
        while remaining_demands:
            remaining_source_degree = Counter(
                source
                for demand in remaining_demands
                for source in endpoint_demand_neighbors[demand]
            )
            peelable = [
                demand
                for demand in remaining_demands
                if sum(
                    remaining_source_degree[source] == 1
                    for source in endpoint_demand_neighbors[demand]
                )
                >= 2
            ]
            if not peelable:
                break
            demand = min(peelable, key=repr)
            peel_order.append(demand)
            remaining_demands.remove(demand)
        return {
            "source_strips": source_strips,
            "finite_counts": finite_endpoint_source_counts,
            "mesh_counts": three_mesh_source_counts,
            "marked_sources": marked_source_strips,
            "boundary_overlap": boundary_overlap,
            "neighbors": endpoint_demand_neighbors,
            "nodes": endpoint_demand_nodes,
            "boundaries": endpoint_demand_boundaries,
            "matching_size": endpoint_matching_size,
            "leaf_matching_size": leaf_matching_size,
            "leaf_path_count": len(leaf_source_paths),
            "reserve_matching_sizes": reserve_matching_sizes,
            "clone_count": len(endpoint_clones),
            "max_source_degree": max(endpoint_source_degree.values(), default=0),
            "peel_count": len(peel_order),
            "demand_count": len(endpoint_demand_neighbors),
            "peel_residue": remaining_demands,
        }

    selected = endpoint_data(chosen_target)
    if selected["leaf_matching_size"] < selected["clone_count"]:
        switch_sources = tuple(sorted(contracted_choices, key=repr))
        trial_selection = {}
        used_targets = set()
        best_selection = dict(chosen_target)
        best = selected

        def search_joint_selection(index):
            nonlocal best, best_selection
            if best["leaf_matching_size"] == best["clone_count"]:
                return
            if index == len(switch_sources):
                trial = endpoint_data(trial_selection)
                if trial["leaf_matching_size"] > best["leaf_matching_size"]:
                    best = trial
                    best_selection = dict(trial_selection)
                return
            source = switch_sources[index]
            for target in contracted_choices[source]:
                if target in used_targets:
                    continue
                trial_selection[source] = target
                used_targets.add(target)
                search_joint_selection(index + 1)
                used_targets.remove(target)
                del trial_selection[source]

        search_joint_selection(0)
        chosen_target = best_selection
        selected = best

    selected_predecessor = {
        target: source for source, target in chosen_target.items()
    }

    def selected_path_source(strip):
        seen = set()
        while strip in selected_predecessor:
            assert strip not in seen
            seen.add(strip)
            strip = selected_predecessor[strip]
        return strip

    selected_path_position = {}
    for source_strip in strip_vertices - set(selected_predecessor):
        current_strip = source_strip
        position = 0
        while True:
            assert current_strip not in selected_path_position
            selected_path_position[current_strip] = position
            if current_strip not in chosen_target:
                break
            current_strip = chosen_target[current_strip]
            position += 1
    assert set(selected_path_position) == strip_vertices

    leaf_resources_by_kind = defaultdict(set)
    for incoming, upper in mesh_nodes.values():
        if len(incoming) != 1:
            continue
        for node in incoming + upper:
            leaf_resources_by_kind[occurrences[node]["kind"]].add(
                selected_path_source(local_find(node))
            )
    assert len(leaf_resources_by_kind["mono"]) == one_mesh_count
    assert len(leaf_resources_by_kind["epi"]) == one_mesh_count
    assert not (
        leaf_resources_by_kind["mono"] & leaf_resources_by_kind["epi"]
    )

    if "--dump-structure" in sys.argv:
        print(f"DUMP state {name}")
        print(
            "DUMP counts",
            {
                "one_meshes": one_mesh_count,
                "three_meshes": three_mesh_count,
                "surplus": terminal_surplus,
                "finite_orbits": sum(
                    not cyclic for cyclic, _n, _m in orbit_rows
                ),
                "cyclic_orbits": sum(cyclic for cyclic, _n, _m in orbit_rows),
                "occurrences": len(occurrences),
                "strips": len(strip_vertices),
            },
        )
        for mesh, (incoming, upper) in sorted(mesh_nodes.items()):
            alpha = len(incoming)
            p_value = sum(
                occurrences[node]["kind"] == "mono" for node in upper
            )
            q_value = sum(
                occurrences[node]["kind"] == "mono" for node in incoming
            )
            print(
                "DUMP mesh",
                mesh,
                f"alpha={alpha}",
                f"(p,q)=({p_value},{q_value})",
                "upper",
                [
                    (node, occurrences[node]["kind"]) for node in upper
                ],
                "lower",
                [
                    (node, occurrences[node]["kind"]) for node in incoming
                ],
            )
        for number, (cyclic, orbit_nodes, orbit_meshes) in enumerate(
            orbit_rows
        ):
            print(
                "DUMP orbit",
                number,
                "cyclic" if cyclic else "finite",
                "nodes",
                list(orbit_nodes),
                "meshes",
                sorted(orbit_meshes),
            )
        strip_members = defaultdict(list)
        for vertex in vertices:
            strip_members[local_find(vertex)].append(vertex)
        for root in sorted(strip_members, key=repr):
            members = sorted(
                strip_members[root], key=lambda node: depth[node]
            )
            row = occurrences[members[0]]
            print(
                "DUMP strip",
                root,
                row["kind"],
                f"charge={row['charge_index']}",
                "members",
                [(node, depth[node]) for node in members],
                "path",
                selected_path_source(root),
                "pos",
                selected_path_position[root],
            )
        for source, choices in sorted(contracted_choices.items(), key=repr):
            print(
                "DUMP switch",
                source,
                "choices",
                sorted(choices, key=repr),
                "chosen",
                chosen_target[source],
            )
        anchor_of_path = {}
        for incoming, upper in mesh_nodes.values():
            if len(incoming) != 1:
                continue
            for node in incoming + upper:
                anchor_of_path[
                    selected_path_source(local_find(node))
                ] = (node, occurrences[node]["kind"])
        for source in sorted(
            strip_vertices - set(selected_predecessor), key=repr
        ):
            chain = [source]
            while chain[-1] in chosen_target:
                chain.append(chosen_target[chain[-1]])
            print(
                "DUMP path",
                source,
                "leaf" if source in anchor_of_path else "nonleaf",
                anchor_of_path.get(source),
                "strips",
                chain,
            )
        for demand, neighbors in sorted(
            selected["neighbors"].items(), key=repr
        ):
            print(
                "DUMP demand",
                demand,
                "degree",
                len(neighbors),
                "paths",
                sorted(neighbors, key=repr),
            )
        for index, module in enumerate(modules):
            print(
                "DUMP module",
                index,
                tuple(int(x) for x in module.dimension_vector),
                "proj" if index in state.projectives else "",
                "inj" if index in state.injectives else "",
            )

    if "--ownership-probe" in sys.argv:
        mesh_alpha = {
            mesh: len(incoming) for mesh, (incoming, _upper) in mesh_nodes.items()
        }
        anchor_half = {}
        for mesh, (incoming, upper) in mesh_nodes.items():
            if len(incoming) != 1:
                continue
            for node in incoming + upper:
                anchor_half[selected_path_source(local_find(node))] = (
                    mesh,
                    occurrences[node]["kind"],
                )
        owned_one_meshes = {}
        finite_demand_number = 0
        one_mesh_owner = {}
        for number, (cyclic, orbit_nodes, orbit_meshes) in enumerate(orbit_rows):
            ones = {mesh for mesh in orbit_meshes if mesh_alpha[mesh] == 1}
            for mesh in ones:
                assert mesh not in one_mesh_owner
                one_mesh_owner[mesh] = number
            if not cyclic:
                owned_one_meshes[("finite", finite_demand_number)] = ones
                summary["ownership_finite_profile"][len(ones)] += 1
                if not ones:
                    summary["ownership_zero_orbits"].append(
                        {
                            "name": name,
                            "orbit": finite_demand_number,
                            "nodes": tuple(orbit_nodes),
                            "meshes": tuple(
                                sorted(
                                    (mesh, mesh_alpha[mesh])
                                    for mesh in orbit_meshes
                                )
                            ),
                        }
                    )
                finite_demand_number += 1
            else:
                summary["ownership_cyclic_profile"][len(ones)] += 1
        assert len(one_mesh_owner) == one_mesh_count
        for demand, neighbors in selected["neighbors"].items():
            if demand[0] != "finite":
                continue
            own_paths = {
                path
                for path, (mesh, _kind) in anchor_half.items()
                if mesh in owned_one_meshes[demand]
            }
            assert own_paths <= neighbors
            foreign = {
                anchor_half[path]
                for path in neighbors
                if path in anchor_half
                and anchor_half[path][0] not in owned_one_meshes[demand]
            }
            summary["ownership_orbit_reach_profile"][
                (
                    len(owned_one_meshes[demand]),
                    len(foreign),
                    sum(1 for path in neighbors if path not in anchor_half),
                )
            ] += 1
        for demand, neighbors in selected["neighbors"].items():
            if demand[0] != "mesh":
                continue
            reached = defaultdict(set)
            for path in neighbors:
                if path in anchor_half:
                    mesh, kind = anchor_half[path]
                    reached[mesh].add(kind)
            full_pairs = sum(
                1 for kinds in reached.values() if len(kinds) == 2
            )
            half_only = sum(
                1 for kinds in reached.values() if len(kinds) == 1
            )
            nonleaf_count = sum(
                1 for path in neighbors if path not in anchor_half
            )
            summary["ownership_mesh_reach_profile"][
                (full_pairs, half_only, nonleaf_count)
            ] += 1
            if 2 * full_pairs + half_only < 4:
                summary["ownership_mesh_reach_failures"].append(
                    {
                        "name": name,
                        "mesh": demand[1],
                        "reached": {
                            mesh: tuple(sorted(kinds))
                            for mesh, kinds in reached.items()
                        },
                        "nonleaf": nonleaf_count,
                    }
                )

    if "--joint-slack-probe" in sys.argv:
        mesh_alpha = {
            mesh: len(incoming) for mesh, (incoming, _upper) in mesh_nodes.items()
        }
        leaf_resources = set().union(*leaf_resources_by_kind.values())
        anchor_half = {}
        for mesh, (incoming, upper) in mesh_nodes.items():
            if len(incoming) != 1:
                continue
            for node in incoming + upper:
                anchor_half[selected_path_source(local_find(node))] = (
                    mesh,
                    occurrences[node]["kind"],
                )
        ownership = {}
        finite_demand_number = 0
        for cyclic, _orbit_nodes, orbit_meshes in orbit_rows:
            if cyclic:
                continue
            ownership[("finite", finite_demand_number)] = sum(
                1 for mesh in orbit_meshes if mesh_alpha[mesh] == 1
            )
            finite_demand_number += 1
        leaf_neighbors = {
            demand: neighbors & leaf_resources
            for demand, neighbors in selected["neighbors"].items()
        }
        flat_neighbors = {
            demand: neighbors
            for demand, neighbors in leaf_neighbors.items()
            if demand[0] == "finite"
        }

        def witness_row(closure_demands, closure_resources):
            return {
                "orbits_m": tuple(
                    sorted(
                        ownership[demand]
                        for demand in closure_demands
                        if demand[0] == "finite"
                    )
                ),
                "meshes": tuple(
                    sorted(
                        demand[1]
                        for demand in closure_demands
                        if demand[0] == "mesh"
                    )
                ),
                "demand_count": len(closure_demands),
                "resource_count": len(closure_resources),
            }

        state_flat_slack = None
        flat_witness = None
        for demand in flat_neighbors:
            deficiency, closure_demands, closure_resources = (
                maximum_demand_deficiency(
                    flat_neighbors, leaf_resources, {demand}, demand_weight=2
                )
            )
            slack = -deficiency
            if state_flat_slack is None or slack < state_flat_slack:
                state_flat_slack = slack
                flat_witness = witness_row(closure_demands, closure_resources)
        if state_flat_slack is not None:
            summary["joint_flat_slack_profile"][state_flat_slack] += 1
            if state_flat_slack <= 0:
                summary["joint_flat_tight_witnesses"].append(
                    {"name": name, "slack": state_flat_slack, **flat_witness}
                )
        state_mesh_slack = None
        mesh_witness = None
        for demand in leaf_neighbors:
            if demand[0] != "mesh":
                continue
            deficiency, closure_demands, closure_resources = (
                maximum_demand_deficiency(
                    leaf_neighbors, leaf_resources, {demand}, demand_weight=2
                )
            )
            slack = -deficiency
            if state_mesh_slack is None or slack < state_mesh_slack:
                state_mesh_slack = slack
                mesh_witness = witness_row(closure_demands, closure_resources)
        if state_mesh_slack is not None:
            summary["joint_mesh_slack_profile"][state_mesh_slack] += 1
            if state_mesh_slack <= 2:
                summary["joint_mesh_tight_witnesses"].append(
                    {"name": name, "slack": state_mesh_slack, **mesh_witness}
                )

    if "--column-defect-probe" in sys.argv and "--all-defects" in sys.argv:
        for mesh, (incoming, upper) in mesh_nodes.items():
            alpha = len(incoming)
            p_value = sum(
                occurrences[node]["kind"] == "mono" for node in upper
            )
            q_value = sum(
                occurrences[node]["kind"] == "mono" for node in incoming
            )
            for lower_node, upper_node in zip(incoming, upper):
                assert lower_node[0] == upper_node[1]
                summary["column_defect_profile"][
                    (
                        alpha,
                        (p_value, q_value),
                        occurrences[lower_node]["kind"],
                        occurrences[upper_node]["kind"],
                        defect_length[upper_node] - defect_length[lower_node],
                        (
                            defect_length[upper_node]
                            - depth[upper_node]
                            - 1
                        )
                        - (
                            defect_length[lower_node]
                            - depth[lower_node]
                            - 1
                        ),
                    )
                ] += 1

    if "--leak-probe" in sys.argv:
        leaf_resources_all = set().union(*leaf_resources_by_kind.values())
        mesh_alpha_leak = {
            mesh: len(incoming)
            for mesh, (incoming, upper) in mesh_nodes.items()
        }
        module_length_leak = {
            index: sum(int(x) for x in module.dimension_vector)
            for index, module in enumerate(modules)
        }
        tau_of_leak = dict(state.tau)
        mesh_of_tau_leak = {value: key for key, value in tau_of_leak.items()}
        for source_strip in strip_vertices - set(selected_predecessor):
            sink = source_strip
            while sink in chosen_target:
                sink = chosen_target[sink]
            row = occurrences[sink]
            kind = row["kind"]
            charge = row["charge_index"]
            if kind == "mono":
                mesh = charge if charge in tau_of_leak else None
            else:
                mesh = mesh_of_tau_leak.get(charge)
            alpha = mesh_alpha_leak.get(mesh) if mesh is not None else None
            if mesh is not None:
                incoming, upper = mesh_nodes[mesh]
                mono_upper = sum(
                    occurrences[node]["kind"] == "mono" for node in upper
                )
                mono_lower = sum(
                    occurrences[node]["kind"] == "mono" for node in incoming
                )
                mesh_type = (mono_upper, mono_lower)
            else:
                mesh_type = None
            is_leaf = source_strip in leaf_resources_all
            summary["leak_profile"][
                (
                    is_leaf,
                    kind,
                    module_length_leak[charge] == 1,
                    alpha,
                    mesh_type,
                )
            ] += 1
            expected = (
                module_length_leak[charge] == 1
                and mesh is not None
                and alpha in (2, 3)
                and (
                    mesh_type == (0, 0)
                    if kind == "mono"
                    else mesh_type == (alpha, alpha)
                )
            )
            if not is_leaf and not expected:
                summary["leak_failures"].append(
                    {
                        "name": name,
                        "sink": sink,
                        "kind": kind,
                        "charge": charge,
                        "length": module_length_leak[charge],
                        "alpha": alpha,
                        "mesh_type": mesh_type,
                    }
                )

    if "--leak-load-probe" in sys.argv:
        leaf_resources_all = set().union(*leaf_resources_by_kind.values())
        load_ports_by_component = defaultdict(list)
        for mesh, (incoming, upper) in mesh_nodes.items():
            if len(incoming) != 3:
                continue
            for node in list(incoming) + list(upper):
                load_ports_by_component[
                    selected_path_source(local_find(node))
                ].append((mesh, node))
        for source_strip in strip_vertices - set(selected_predecessor):
            if source_strip in leaf_resources_all:
                continue
            length = 1
            walk = source_strip
            while walk in chosen_target:
                walk = chosen_target[walk]
                length += 1
            summary["leak_load_length_profile"][length] += 1
            ports = load_ports_by_component.get(source_strip, [])
            meshes = {mesh for mesh, _node in ports}
            summary["leak_load_profile"][(len(ports), len(meshes))] += 1
            if len(ports) > 1:
                summary["leak_load_witnesses"].append(
                    {
                        "name": name,
                        "component": source_strip,
                        "ports": [
                            (mesh, occurrences[node]["kind"])
                            for mesh, node in ports
                        ],
                    }
                )

    if "--leak-local-probe" in sys.argv:
        leaf_resources_all = set().union(*leaf_resources_by_kind.values())
        local_module_length = {
            index: sum(int(x) for x in module.dimension_vector)
            for index, module in enumerate(modules)
        }
        local_tau_of = dict(state.tau)
        local_mesh_of_tau = {value: key for key, value in local_tau_of.items()}
        local_alpha = {
            mesh: len(incoming) for mesh, (incoming, upper) in mesh_nodes.items()
        }
        near_extremum_strip = {}
        for key, order in orders.items():
            extremum = order[-1] if key[0] == "mono" else order[0]
            near_extremum_strip[key] = local_find(extremum["node"])
        for mesh, (incoming, upper) in mesh_nodes.items():
            if len(incoming) != 3:
                continue
            criterion_ports = 0
            criterion_rows = []
            for node in list(incoming) + list(upper):
                row = occurrences[node]
                kind = row["kind"]
                charge = row["charge_index"]
                strip = local_find(node)
                on_nonleaf = (
                    selected_path_source(strip) not in leaf_resources_all
                )
                near_extremal = near_extremum_strip[(kind, charge)] == strip
                if kind == "mono":
                    charge_mesh = charge if charge in local_tau_of else None
                else:
                    charge_mesh = local_mesh_of_tau.get(charge)
                mono_simple = (
                    local_module_length[charge] == 1
                    and charge_mesh is not None
                    and local_alpha[charge_mesh] >= 2
                )
                criterion = near_extremal and mono_simple
                if criterion:
                    criterion_ports += 1
                    incoming_here, upper_here = mesh_nodes[mesh]
                    arrow_set_local = {(x, y) for x, y in state.arrows}
                    if kind == "mono":
                        port_irr = (node[1], charge) in arrow_set_local
                    else:
                        port_irr = (charge, node[0]) in arrow_set_local
                    summary["leak_local_qirr"][(kind, port_irr)] += 1
                    summary["leak_order_sizes"][
                        len(orders[(kind, charge)])
                    ] += 1
                    criterion_rows.append(
                        (
                            kind,
                            "U" if node in upper_here else "L",
                            (
                                list(upper_here).index(node)
                                if node in upper_here
                                else list(incoming_here).index(node)
                            ),
                        )
                    )
                    port_type = (
                        sum(
                            occurrences[x]["kind"] == "mono"
                            for x in upper_here
                        ),
                        sum(
                            occurrences[x]["kind"] == "mono"
                            for x in incoming_here
                        ),
                    )
                    charge_incoming, charge_upper = mesh_nodes[charge_mesh]
                    charge_mesh_type = (
                        sum(
                            occurrences[x]["kind"] == "mono"
                            for x in charge_upper
                        ),
                        sum(
                            occurrences[x]["kind"] == "mono"
                            for x in charge_incoming
                        ),
                    )
                    extremum_row = (
                        orders[(kind, charge)][-1]
                        if kind == "mono"
                        else orders[(kind, charge)][0]
                    )
                    extremum_node = extremum_row["node"]
                    extremum_source = extremum_row["middle"]
                    summary["leak_local_witness_profile"][
                        (
                            kind,
                            "U" if node in upper_here else "L",
                            port_type,
                            local_alpha[charge_mesh],
                            charge_mesh_type,
                            node == extremum_node,
                            extremum_source.is_injective,
                            extremum_source.is_projective,
                        )
                    ] += 1
                summary["leak_local_profile"][
                    (on_nonleaf, criterion, near_extremal, mono_simple, kind)
                ] += 1
                if on_nonleaf != criterion:
                    summary["leak_local_failures"].append(
                        {
                            "name": name,
                            "mesh": mesh,
                            "node": node,
                            "kind": kind,
                            "on_nonleaf": on_nonleaf,
                            "near_extremal": near_extremal,
                            "mono_simple": mono_simple,
                        }
                    )
            summary["leak_local_mesh_profile"][criterion_ports] += 1
            mesh_type_here = (
                sum(occurrences[n]["kind"] == "mono" for n in upper),
                sum(occurrences[n]["kind"] == "mono" for n in incoming),
            )
            if mesh_type_here in ((3, 3), (0, 0)):
                side_nodes = upper if mesh_type_here == (3, 3) else incoming
                column_rows = []
                for n in side_nodes:
                    row_n = occurrences[n]
                    ch = row_n["charge_index"]
                    if row_n["kind"] == "mono":
                        ch_mesh = ch if ch in local_tau_of else None
                    else:
                        ch_mesh = local_mesh_of_tau.get(ch)
                    mono_chromatic = None
                    ch_alpha = None
                    if ch_mesh is not None:
                        inc_c, up_c = mesh_nodes[ch_mesh]
                        ch_alpha = len(inc_c)
                        kinds = {
                            occurrences[x]["kind"]
                            for x in list(inc_c) + list(up_c)
                        }
                        mono_chromatic = len(kinds) == 1
                    ord_key = (row_n["kind"], ch)
                    extremum = (
                        orders[ord_key][-1]
                        if row_n["kind"] == "mono"
                        else orders[ord_key][0]
                    )
                    column_rows.append(
                        (
                            local_module_length[ch],
                            ch_alpha,
                            mono_chromatic,
                            extremum["node"] == n,
                            len(orders[ord_key]),
                        )
                    )
                unanchored = sum(
                    1
                    for r in column_rows
                    if r[0] == 1 and r[2] is True
                )
                summary["negative_surplus_profile"][
                    (mesh_type_here, unanchored, criterion_ports)
                ] += 1
                anatomy_rows = []
                for pos, n in enumerate(side_nodes):
                    row_n = occurrences[n]
                    mid = row_n["middle"]
                    simple_charge = (
                        local_module_length[row_n["charge_index"]] == 1
                    )
                    radeq = (
                        (mid.is_projective if mesh_type_here == (3, 3)
                         else mid.is_injective)
                        and simple_charge
                    )
                    anatomy_rows.append(
                        (
                            bool(mid.is_projective),
                            bool(mid.is_injective),
                            simple_charge,
                            radeq,
                            column_rows[pos][1],
                            column_rows[pos][4],
                            column_rows[pos][3],
                        )
                    )
                n_radeq = sum(1 for r in anatomy_rows if r[3])
                for pos, n in enumerate(side_nodes):
                    if not anatomy_rows[pos][3]:
                        continue
                    row_n = occurrences[n]
                    ch = row_n["charge_index"]
                    mid_idx = (
                        row_n["pair"][1]
                        if row_n["kind"] == "mono"
                        else row_n["pair"][0]
                    )
                    cur = ch
                    dist = None
                    for step in range(1, 60):
                        if cur not in local_tau_of:
                            break
                        cur = local_tau_of[cur]
                        if cur == mid_idx:
                            dist = step
                            break
                    summary["radeq_top_orbit_profile"][
                        (
                            mesh_type_here,
                            "multi" if n_radeq >= 2 else "single",
                            bool(modules[ch].is_injective)
                            if row_n["kind"] == "mono"
                            else bool(modules[ch].is_projective),
                            dist,
                        )
                    ] += 1
                summary["radeq_leak_mesh_profile"][
                    (mesh_type_here, n_radeq, unanchored)
                ] += 1
                if n_radeq >= 2:
                    for pos, n in enumerate(side_nodes):
                        if not anatomy_rows[pos][3]:
                            continue
                        row_n = occurrences[n]
                        ch = row_n["charge_index"]
                        if row_n["kind"] == "mono":
                            ch_mesh3 = ch if ch in local_tau_of else None
                        else:
                            ch_mesh3 = local_mesh_of_tau.get(ch)
                        if ch_mesh3 is None or local_alpha[ch_mesh3] != 1:
                            summary["anchor_middle_profile"][
                                ("NO_ONE_MESH",)
                            ] += 1
                            continue
                        inc_c, up_c = mesh_nodes[ch_mesh3]
                        mid_row = occurrences[inc_c[0]]
                        mid_idx = (
                            mid_row["pair"][0]
                            if mid_row["kind"] == "epi"
                            or row_n["kind"] == "mono"
                            else mid_row["pair"][1]
                        )
                        mid_mod = mid_row["middle"]
                        up_row = occurrences[up_c[0]]
                        tau_shift = None
                        if row_n["kind"] == "mono":
                            tau_g = local_tau_of.get(ch)
                            if tau_g is not None:
                                lower_node = None
                                for cand in mesh_nodes[mesh][0]:
                                    if (
                                        occurrences[cand]["pair"][0]
                                        == row_n["pair"][1]
                                    ):
                                        lower_node = cand
                                        break
                                if lower_node is not None:
                                    quot = occurrences[lower_node][
                                        "mapping"
                                    ].cokernel_projection().range
                                    tau_shift = (
                                        quot.isomorphism_to(
                                            modules[tau_g]
                                        )
                                        is not None
                                    )
                                else:
                                    tau_shift = "NO_LOWER"
                            else:
                                tau_shift = "NO_TAU"
                        summary["tau_shift_profile"][
                            (mesh_type_here, tau_shift)
                        ] += 1
                        summary["anchor_middle_profile"][
                            (
                                mesh_type_here,
                                bool(mid_mod.is_projective),
                                bool(mid_mod.is_injective),
                                mid_idx == mesh,
                                mid_idx in {
                                    occurrences[x]["pair"][0]
                                    if mesh_type_here == (0, 0)
                                    else occurrences[x]["pair"][1]
                                    for x in side_nodes
                                },
                                up_row["kind"],
                                up_row["charge_index"] == ch,
                                local_module_length[mid_idx],
                            )
                        ] += 1
                if n_radeq >= 2 or unanchored >= 1:
                    summary["radeq_column_witnesses"].append(
                        {
                            "name": name,
                            "mesh": mesh,
                            "type": mesh_type_here,
                            "n_radeq": n_radeq,
                            "unanchored": unanchored,
                            "columns": anatomy_rows,
                        }
                    )
                if criterion_ports >= 1:
                    for n in side_nodes:
                        row_n = occurrences[n]
                        ch = row_n["charge_index"]
                        if row_n["kind"] == "mono":
                            ch_mesh2 = ch if ch in local_tau_of else None
                        else:
                            ch_mesh2 = local_mesh_of_tau.get(ch)
                        if (
                            local_module_length[ch] == 1
                            and ch_mesh2 is not None
                            and local_alpha[ch_mesh2] >= 2
                        ):
                            orbit_no = orbit_of[n]
                            cyc, orb_nodes, orb_meshes = orbit_rows[orbit_no]
                            owned_one = sum(
                                1
                                for msh in orb_meshes
                                if local_alpha.get(msh) == 1
                            )
                            sibling_anchor = []
                            for n2 in side_nodes:
                                if n2 == n:
                                    continue
                                row2 = occurrences[n2]
                                ch2 = row2["charge_index"]
                                if row2["kind"] == "mono":
                                    chm2 = (
                                        ch2 if ch2 in local_tau_of else None
                                    )
                                else:
                                    chm2 = local_mesh_of_tau.get(ch2)
                                if chm2 is None:
                                    sibling_anchor.append("NO_MESH")
                                elif local_alpha[chm2] != 1:
                                    sibling_anchor.append("NOT_ONE")
                                else:
                                    sibling_anchor.append(
                                        chm2 in orb_meshes
                                    )
                            node_pos = {
                                nd: k for k, nd in enumerate(orb_nodes)
                            }
                            owned_detail = []
                            for msh in orb_meshes:
                                if local_alpha.get(msh) != 1:
                                    continue
                                inc_m, up_m = mesh_nodes[msh]
                                low_row = occurrences[inc_m[0]]
                                up_row2 = occurrences[up_m[0]]
                                owned_detail.append(
                                    (
                                        node_pos.get(inc_m[0], -1),
                                        node_pos.get(up_m[0], -1),
                                        up_row2["kind"],
                                        low_row["kind"],
                                        local_module_length[
                                            up_row2["charge_index"]
                                        ],
                                        local_module_length[
                                            low_row["charge_index"]
                                        ],
                                        local_module_length[msh],
                                    )
                                )
                            summary["boundary_leak_orbits"].append(
                                {
                                    "name": name,
                                    "mesh": mesh,
                                    "type": mesh_type_here,
                                    "cyclic": cyc,
                                    "orbit_len": len(orb_nodes),
                                    "owned_one_meshes": owned_one,
                                    "sibling_anchor_in_orbit": sibling_anchor,
                                    "owned_detail": sorted(owned_detail),
                                    "radical_hits": (lambda jfam: [
                                        (pi, ji)
                                        for pi, m_p in enumerate(modules)
                                        if pi not in local_tau_of
                                        for summand in (
                                            []
                                            if m_p.radical().is_zero
                                            else m_p.radical().decompose()
                                        )
                                        for ji in jfam
                                        if summand.isomorphism_to(
                                            modules[ji]
                                        )
                                        is not None
                                    ])(
                                        {
                                            nd[0] if k % 2 == 0 else nd[1]
                                            for k, nd in enumerate(orb_nodes)
                                        }
                                        - {orb_nodes[0][0]}
                                    ),
                                    "orbit_walk": [
                                        (
                                            local_module_length[nd[0]],
                                            local_module_length[nd[1]],
                                            "P" if modules[nd[0]].is_projective
                                            else (
                                                "I" if modules[nd[0]].is_injective
                                                else "-"
                                            ),
                                            "P" if modules[nd[1]].is_projective
                                            else (
                                                "I" if modules[nd[1]].is_injective
                                                else "-"
                                            ),
                                            occurrences[nd]["kind"],
                                        )
                                        for nd in orb_nodes
                                    ],
                                }
                            )
                if unanchored >= 1:
                    summary["negative_surplus_witnesses"].append(
                        {
                            "name": name,
                            "mesh": mesh,
                            "type": mesh_type_here,
                            "leaks": criterion_ports,
                            "columns": column_rows,
                        }
                    )
            lower_monic_charges = Counter(
                occurrences[n]["charge_index"]
                for n in incoming
                if occurrences[n]["kind"] == "mono"
            )
            upper_epic_charges = Counter(
                occurrences[n]["charge_index"]
                for n in upper
                if occurrences[n]["kind"] == "epi"
            )
            lower_pairs = sum(
                c * (c - 1) // 2 for c in lower_monic_charges.values()
            )
            upper_pairs = sum(
                c * (c - 1) // 2 for c in upper_epic_charges.values()
            )
            mesh_type_sib = (
                sum(occurrences[n]["kind"] == "mono" for n in upper),
                sum(occurrences[n]["kind"] == "mono" for n in incoming),
            )
            summary["sibling_mesh_profile"][
                (lower_pairs, upper_pairs, mesh_type_sib)
            ] += 1
            if lower_pairs or upper_pairs:
                pair_relations = []
                for side, kind_want in ((incoming, "mono"), (upper, "epi")):
                    grouped = defaultdict(list)
                    for n in side:
                        if occurrences[n]["kind"] == kind_want:
                            grouped[
                                occurrences[n]["charge_index"]
                            ].append(n)
                    for ch, group in grouped.items():
                        for ia in range(len(group)):
                            for ib in range(ia + 1, len(group)):
                                oa = occurrences[group[ia]]
                                ob = occurrences[group[ib]]
                                if kind_want == "mono":
                                    ab = factors_on_right(
                                        oa["charge_map"],
                                        ob["charge_map"],
                                        oa["middle"],
                                        ob["middle"],
                                        oa["charge"],
                                    )
                                    ba = factors_on_right(
                                        ob["charge_map"],
                                        oa["charge_map"],
                                        ob["middle"],
                                        oa["middle"],
                                        ob["charge"],
                                    )
                                else:
                                    ab = factors_on_left(
                                        ob["charge_map"],
                                        oa["charge_map"],
                                        ob["charge"],
                                        oa["middle"],
                                        ob["middle"],
                                    )
                                    ba = factors_on_left(
                                        oa["charge_map"],
                                        ob["charge_map"],
                                        oa["charge"],
                                        ob["middle"],
                                        oa["middle"],
                                    )
                                pair_relations.append(
                                    (kind_want, bool(ab), bool(ba))
                                )
                summary["sibling_witnesses"].append(
                    {
                        "name": name,
                        "mesh": mesh,
                        "type": mesh_type_sib,
                        "lower_pairs": lower_pairs,
                        "upper_pairs": upper_pairs,
                        "leaks": criterion_ports,
                        "pair_relations": pair_relations,
                    }
                )
            if criterion_ports >= 2:
                arrow_set = {(a, b) for a, b in state.arrows}
                q_irred = []
                for lk_kind, lk_role, lk_col in criterion_rows:
                    lk_node = (
                        upper[lk_col] if lk_role == "U" else incoming[lk_col]
                    )
                    lk_charge = occurrences[lk_node]["charge_index"]
                    lk_middle = (
                        lk_node[1] if lk_role == "U" else lk_node[0]
                    )
                    if lk_kind == "mono":
                        q_irred.append(
                            (lk_col, (lk_middle, lk_charge) in arrow_set)
                        )
                    else:
                        q_irred.append(
                            (lk_col, (lk_charge, lk_middle) in arrow_set)
                        )
                summary["leak_local_two_leak"].append(
                    {
                        "name": name,
                        "mesh": mesh,
                        "leaks": criterion_rows,
                        "q_irred": q_irred,
                        "columns": [
                            (
                                occurrences[upper[k]]["kind"],
                                occurrences[incoming[k]]["kind"],
                            )
                            for k in range(3)
                        ],
                    }
                )

    if "--collision-probe" in sys.argv:
        leaf_resources_all = set().union(*leaf_resources_by_kind.values())
        for mesh, (incoming, upper) in mesh_nodes.items():
            if len(incoming) != 3:
                continue
            port_rows = []
            for role, node in [("L", n) for n in incoming] + [
                ("U", n) for n in upper
            ]:
                port_rows.append(
                    (
                        role,
                        node,
                        occurrences[node]["kind"],
                        occurrences[node]["charge_index"],
                        local_find(node),
                        selected_path_source(local_find(node)),
                    )
                )
            path_groups = defaultdict(list)
            for row in port_rows:
                path_groups[row[5]].append(row)
            for path, rows in path_groups.items():
                if len(rows) < 2:
                    continue
                for first in range(len(rows)):
                    for second in range(first + 1, len(rows)):
                        r1, r2 = rows[first], rows[second]
                        summary["collision_profile"][
                            (
                                r1[0] + r2[0],
                                r1[2],
                                r2[2],
                                r1[3] == r2[3],
                                r1[4] == r2[4],
                                path in leaf_resources_all,
                                abs(
                                    selected_path_position[r1[4]]
                                    - selected_path_position[r2[4]]
                                ),
                            )
                        ] += 1
                        summary["collision_witnesses"].append(
                            {
                                "name": name,
                                "mesh": mesh,
                                "ports": (r1, r2),
                                "path": path,
                            }
                        )
            summary["collision_count_profile"][
                (
                    len(port_rows) - len(path_groups),
                    sum(
                        1
                        for path in path_groups
                        if path not in leaf_resources_all
                    ),
                )
            ] += 1

    if "--far-probe" in sys.argv:
        for key, order in orders.items():
            kind = key[0]
            boundary_positions = []
            for position, row in enumerate(order):
                node = row["node"]
                if kind == "mono":
                    boundary = node[1] in state.projectives
                else:
                    boundary = node[0] in state.injectives
                if boundary:
                    boundary_positions.append(depth[node])
            if not boundary_positions:
                continue
            far_depth = len(order) - 1
            summary["far_probe_profile"][
                (
                    kind,
                    len(order),
                    len(boundary_positions),
                    boundary_positions[0] == far_depth
                    if len(boundary_positions) == 1
                    else None,
                )
            ] += 1
            if len(boundary_positions) > 1 or boundary_positions[0] != far_depth:
                summary["far_probe_failures"].append(
                    {
                        "name": name,
                        "kind": kind,
                        "charge": key[1],
                        "order_length": len(order),
                        "boundary_depths": boundary_positions,
                    }
                )

    if "--spawn-probe" in sys.argv:
        tau_of = dict(state.tau)
        mesh_of_tau = {value: key for key, value in tau_of.items()}
        mesh_alpha = {
            mesh: len(incoming) for mesh, (incoming, _upper) in mesh_nodes.items()
        }
        module_length = {
            index: sum(int(x) for x in module.dimension_vector)
            for index, module in enumerate(modules)
        }
        spawn_epi_charges = []
        spawn_mono_charges = []
        for mesh, (incoming, upper) in mesh_nodes.items():
            if len(incoming) != 3:
                continue
            kinds_upper = [occurrences[node]["kind"] for node in upper]
            kinds_lower = [occurrences[node]["kind"] for node in incoming]
            if all(kind == "epi" for kind in kinds_upper + kinds_lower):
                mesh_block = block_of[incoming[0]]
                for node in upper:
                    charge = occurrences[node]["charge_index"]
                    nonsimple = module_length[charge] >= 2
                    noninjective = charge not in state.injectives
                    target = mesh_of_tau.get(charge)
                    spawned_one = (
                        target is not None and mesh_alpha.get(target) == 1
                    )
                    spawn_epi_charges.append((charge, mesh, node))
                    if spawned_one:
                        one_nodes = mesh_nodes[target][0] + mesh_nodes[target][1]
                        same_block = block_of[one_nodes[0]] == mesh_block
                    else:
                        same_block = None
                    summary["spawn_profile"][
                        (
                            "00",
                            nonsimple,
                            noninjective,
                            spawned_one,
                            same_block,
                        )
                    ] += 1
                    if not (nonsimple and noninjective and spawned_one):
                        summary["spawn_failures"].append(
                            {
                                "name": name,
                                "type": "00",
                                "mesh": mesh,
                                "port": node,
                                "charge": charge,
                                "length": module_length[charge],
                                "noninjective": noninjective,
                                "target": target,
                                "target_alpha": mesh_alpha.get(target),
                            }
                        )
            if all(kind == "mono" for kind in kinds_upper + kinds_lower):
                mesh_block = block_of[incoming[0]]
                for node in incoming:
                    charge = occurrences[node]["charge_index"]
                    nonsimple = module_length[charge] >= 2
                    nonprojective = charge not in state.projectives
                    spawned_one = (
                        charge in tau_of and mesh_alpha.get(charge) == 1
                    )
                    spawn_mono_charges.append((charge, mesh, node))
                    if spawned_one:
                        one_nodes = (
                            mesh_nodes[charge][0] + mesh_nodes[charge][1]
                        )
                        same_block = block_of[one_nodes[0]] == mesh_block
                    else:
                        same_block = None
                    summary["spawn_profile"][
                        (
                            "33",
                            nonsimple,
                            nonprojective,
                            spawned_one,
                            same_block,
                        )
                    ] += 1
                    if not (nonsimple and nonprojective and spawned_one):
                        summary["spawn_failures"].append(
                            {
                                "name": name,
                                "type": "33",
                                "mesh": mesh,
                                "port": node,
                                "charge": charge,
                                "length": module_length[charge],
                                "nonprojective": nonprojective,
                                "target_alpha": mesh_alpha.get(charge),
                            }
                        )
        for kind_label, rows in (
            ("00", spawn_epi_charges),
            ("33", spawn_mono_charges),
        ):
            for charge, mesh, node in rows:
                if kind_label == "00":
                    target = mesh_of_tau.get(charge)
                    one_nodes = (
                        mesh_nodes[target][0] + mesh_nodes[target][1]
                        if target is not None
                        else ()
                    )
                else:
                    one_nodes = (
                        mesh_nodes[charge][0] + mesh_nodes[charge][1]
                        if charge in tau_of
                        else ()
                    )
                if one_nodes and block_of[one_nodes[0]] != block_of[node]:
                    summary["spawn_block_exceptions"].append(
                        {
                            "name": name,
                            "type": kind_label,
                            "mesh": mesh,
                            "port": node,
                            "charge": charge,
                        }
                    )
        finite_number = 0
        end_mono_charges = []
        end_epi_charges = []
        for cyclic, orbit_nodes, _orbit_meshes in orbit_rows:
            if cyclic:
                continue
            start_node = orbit_nodes[0]
            end_node = orbit_nodes[-1]
            assert occurrences[start_node]["kind"] == "epi"
            assert occurrences[end_node]["kind"] == "mono"
            start_charge = occurrences[start_node]["charge_index"]
            end_charge = occurrences[end_node]["charge_index"]
            start_simple = module_length[start_charge] == 1
            end_simple = module_length[end_charge] == 1
            start_spawn = (
                not start_simple
                and mesh_of_tau.get(start_charge) is not None
                and mesh_alpha.get(mesh_of_tau[start_charge]) == 1
            )
            end_spawn = (
                not end_simple
                and end_charge in tau_of
                and mesh_alpha.get(end_charge) == 1
            )
            if not start_simple:
                end_epi_charges.append(start_charge)
            if not end_simple:
                end_mono_charges.append(end_charge)
            start_block = None
            end_block = None
            if start_spawn:
                target = mesh_of_tau[start_charge]
                one_nodes = mesh_nodes[target][0] + mesh_nodes[target][1]
                start_block = (
                    block_of[one_nodes[0]] == block_of[start_node]
                )
            if end_spawn:
                one_nodes = mesh_nodes[end_charge][0] + mesh_nodes[end_charge][1]
                end_block = block_of[one_nodes[0]] == block_of[end_node]
            own_count = sum(
                1
                for mesh in _orbit_meshes
                if mesh_alpha[mesh] == 1
            )
            summary["orbit_end_profile"][
                (
                    start_simple,
                    end_simple,
                    start_spawn,
                    end_spawn,
                    start_block,
                    end_block,
                    min(own_count, 2),
                )
            ] += 1
            if (not start_simple and not start_spawn) or (
                not end_simple and not end_spawn
            ):
                summary["orbit_end_failures"].append(
                    {
                        "name": name,
                        "orbit": finite_number,
                        "start_charge": start_charge,
                        "end_charge": end_charge,
                        "start_simple": start_simple,
                        "end_simple": end_simple,
                    }
                )
            finite_number += 1
        end_epi_counter = Counter(end_epi_charges)
        end_mono_counter = Counter(end_mono_charges)
        if any(value > 1 for value in end_epi_counter.values()) or any(
            value > 1 for value in end_mono_counter.values()
        ):
            summary["orbit_end_privacy_failures"].append(name)
        cross_epi = {
            charge for charge, _mesh, _node in spawn_epi_charges
        } & set(end_epi_counter)
        cross_mono = {
            charge for charge, _mesh, _node in spawn_mono_charges
        } & set(end_mono_counter)
        summary["spawn_cross_collision_profile"][
            (len(cross_epi), len(cross_mono))
        ] += 1
        epi_counter = Counter(charge for charge, _mesh, _node in spawn_epi_charges)
        mono_counter = Counter(
            charge for charge, _mesh, _node in spawn_mono_charges
        )
        summary["spawn_privacy_profile"][
            (
                max(epi_counter.values(), default=0),
                max(mono_counter.values(), default=0),
            )
        ] += 1
        if any(value > 1 for value in epi_counter.values()) or any(
            value > 1 for value in mono_counter.values()
        ):
            summary["spawn_privacy_failures"].append(
                {
                    "name": name,
                    "epi": {
                        charge: value
                        for charge, value in epi_counter.items()
                        if value > 1
                    },
                    "mono": {
                        charge: value
                        for charge, value in mono_counter.items()
                        if value > 1
                    },
                }
            )
        t00 = sum(
            1
            for mesh, (incoming, upper) in mesh_nodes.items()
            if len(incoming) == 3
            and all(
                occurrences[node]["kind"] == "epi"
                for node in incoming + upper
            )
        )
        t33 = sum(
            1
            for mesh, (incoming, upper) in mesh_nodes.items()
            if len(incoming) == 3
            and all(
                occurrences[node]["kind"] == "mono"
                for node in incoming + upper
            )
        )
        summary["spawn_count_profile"][
            (
                t00,
                t33,
                one_mesh_count,
                one_mesh_count >= 3 * max(t00, t33),
            )
        ] += 1

    if "--finite-flat-probe" in sys.argv:
        demand_neighbors = selected["neighbors"]
        finite_demands = tuple(
            demand for demand in demand_neighbors if demand[0] == "finite"
        )
        mesh_demands = tuple(
            demand for demand in demand_neighbors if demand[0] == "mesh"
        )
        if len(finite_demands) <= 12:
            tight_flat_count = 0
            for mask in range(1 << len(finite_demands)):
                flat = {
                    finite_demands[number]
                    for number in range(len(finite_demands))
                    if mask & (1 << number)
                }
                flat_resources = (
                    set().union(*(demand_neighbors[item] for item in flat))
                    if flat
                    else set()
                )
                slack = len(flat_resources) - 2 * len(flat)
                assert slack >= 0
                if len(mesh_demands) <= 12:
                    for mesh_mask in range(1, 1 << len(mesh_demands)):
                        mesh_family = {
                            mesh_demands[number]
                            for number in range(len(mesh_demands))
                            if mesh_mask & (1 << number)
                        }
                        total_resources = flat_resources | set().union(
                            *(
                                demand_neighbors[item]
                                for item in mesh_family
                            )
                        )
                        mesh_resources = set().union(
                            *(
                                demand_neighbors[item]
                                for item in mesh_family
                            )
                        )
                        overlap_excess = len(
                            flat_resources & mesh_resources
                        ) - slack
                        summary["finite_mesh_overlap_excess"][
                            overlap_excess
                        ] += 1
                        if overlap_excess > 0:
                            summary["finite_mesh_overlap_failures"].append(
                                {
                                    "name": name,
                                    "finite": tuple(sorted(flat, key=repr)),
                                    "meshes": tuple(
                                        sorted(mesh_family, key=repr)
                                    ),
                                    "finite_slack": slack,
                                    "overlap": len(
                                        flat_resources & mesh_resources
                                    ),
                                }
                            )
                        total_slack = len(total_resources) - 2 * (
                            len(flat) + len(mesh_family)
                        )
                        summary["finite_mesh_total_slack"][total_slack] += 1
                        if total_slack == 2:
                            summary["finite_mesh_equality_profile"][
                                (slack, len(flat), len(mesh_family))
                            ] += 1
                        if total_slack < 2:
                            summary["finite_mesh_total_failures"].append(
                                {
                                    "name": name,
                                    "finite": tuple(sorted(flat, key=repr)),
                                    "meshes": tuple(
                                        sorted(mesh_family, key=repr)
                                    ),
                                    "finite_slack": slack,
                                    "total_slack": total_slack,
                                }
                            )
                if slack != 0:
                    continue
                tight_flat_count += 1
                for mesh_demand in mesh_demands:
                    marginal = len(
                        demand_neighbors[mesh_demand] - flat_resources
                    )
                    summary["finite_flat_mesh_marginal"][marginal] += 1
                    if marginal < 4:
                        summary["finite_flat_mesh_marginal_failures"].append(
                            {
                                "name": name,
                                "flat": tuple(sorted(flat, key=repr)),
                                "mesh": mesh_demand,
                                "marginal": marginal,
                            }
                        )
                if len(mesh_demands) <= 12:
                    for mesh_mask in range(1, 1 << len(mesh_demands)):
                        mesh_family = {
                            mesh_demands[number]
                            for number in range(len(mesh_demands))
                            if mesh_mask & (1 << number)
                        }
                        family_resources = flat_resources | set().union(
                            *(
                                demand_neighbors[item]
                                for item in mesh_family
                            )
                        )
                        residual_slack = (
                            len(family_resources)
                            - len(flat_resources)
                            - 2 * len(mesh_family)
                        )
                        summary["finite_flat_mesh_family_slack"][
                            residual_slack
                        ] += 1
                        if residual_slack < 2:
                            summary[
                                "finite_flat_mesh_family_failures"
                            ].append(
                                {
                                    "name": name,
                                    "flat": tuple(sorted(flat, key=repr)),
                                    "meshes": tuple(
                                        sorted(mesh_family, key=repr)
                                    ),
                                    "residual_slack": residual_slack,
                                }
                            )
            summary["finite_flat_count_profile"][
                (len(finite_demands), tight_flat_count)
            ] += 1
        else:
            summary["finite_flat_skipped"].append(
                {"name": name, "finite_demands": len(finite_demands)}
            )

    if "--terminal-incidence-probe" in sys.argv:
        demand_neighbors = selected["neighbors"]
        leaf_resources = set().union(*leaf_resources_by_kind.values())
        incidence_positions = {}
        terminal_position = {}
        for demand, nodes in selected["nodes"].items():
            for node in nodes:
                resource = selected_path_source(local_find(node))
                if resource not in leaf_resources:
                    continue
                key = (demand, resource)
                incidence_positions[key] = max(
                    incidence_positions.get(key, -1),
                    selected_path_position[local_find(node)],
                )
                terminal_position[resource] = max(
                    terminal_position.get(resource, -1),
                    selected_path_position[local_find(node)],
                )
        terminal_neighbors = {
            demand: {
                resource
                for resource in neighbors & leaf_resources
                if incidence_positions[(demand, resource)]
                == terminal_position[resource]
            }
            for demand, neighbors in demand_neighbors.items()
        }
        for demand, neighbors in terminal_neighbors.items():
            summary["terminal_incidence_demand_degree"][
                (demand[0], len(neighbors))
            ] += 1
        terminal_resource_degree = Counter(
            resource
            for neighbors in terminal_neighbors.values()
            for resource in neighbors
        )
        summary["terminal_incidence_resource_degree"].update(
            terminal_resource_degree.values()
        )
        remaining_terminal_demands = set(terminal_neighbors)
        terminal_peel_private_profile = []
        while remaining_terminal_demands:
            remaining_resource_degree = Counter(
                resource
                for demand in remaining_terminal_demands
                for resource in terminal_neighbors[demand]
            )
            peelable = [
                demand
                for demand in remaining_terminal_demands
                if sum(
                    remaining_resource_degree[resource] == 1
                    for resource in terminal_neighbors[demand]
                )
                >= 2
            ]
            if not peelable:
                break
            demand = min(peelable, key=repr)
            private_count = sum(
                remaining_resource_degree[resource] == 1
                for resource in terminal_neighbors[demand]
            )
            terminal_peel_private_profile.append((demand[0], private_count))
            remaining_terminal_demands.remove(demand)
        summary["terminal_incidence_peel_profile"][
            (len(terminal_neighbors) - len(remaining_terminal_demands), len(terminal_neighbors))
        ] += 1
        if remaining_terminal_demands:
            summary["terminal_incidence_peel_failures"].append(
                {
                    "name": name,
                    "residue": tuple(sorted(remaining_terminal_demands, key=repr)),
                    "private_profile": tuple(terminal_peel_private_profile),
                }
            )
        elif any(demand[0] == "mesh" for demand in terminal_neighbors) and not any(
            kind == "mesh" and private_count >= 4
            for kind, private_count in terminal_peel_private_profile
        ):
            summary["terminal_incidence_peel_reserve_failures"].append(
                {"name": name, "private_profile": tuple(terminal_peel_private_profile)}
            )
        terminal_clones = {
            (demand, copy): neighbors
            for demand, neighbors in terminal_neighbors.items()
            for copy in range(2)
        }
        terminal_matching_size = hall.maximum_matching(terminal_clones)
        if terminal_matching_size < len(terminal_clones):
            occurrence_rows = {}
            for demand, nodes in selected["nodes"].items():
                rows = []
                for node in sorted(nodes, key=repr):
                    resource = selected_path_source(local_find(node))
                    if resource not in leaf_resources:
                        continue
                    position = selected_path_position[local_find(node)]
                    rows.append(
                        (
                            resource,
                            position,
                            terminal_position[resource],
                            terminal_position[resource] - position,
                            occurrences[node]["kind"],
                            node,
                            (
                                defect_length[node] - depth[node] - 1
                                if "--all-defects" in sys.argv
                                else None
                            ),
                        )
                    )
                occurrence_rows[demand] = tuple(rows)
            summary["terminal_incidence_failures"].append(
                {
                    "name": name,
                    "matching_size": terminal_matching_size,
                    "clone_count": len(terminal_clones),
                    "degree_profile": tuple(
                        sorted(len(neighbors) for neighbors in terminal_neighbors.values())
                    ),
                    "demand_degrees": tuple(
                        sorted(
                            (
                                demand,
                                len(terminal_neighbors[demand]),
                                len(demand_neighbors[demand] & leaf_resources),
                            )
                            for demand in terminal_neighbors
                        )
                    ),
                    "occurrences": occurrence_rows,
                }
            )

        maximum_terminal_lag = max(
            (
                terminal_position[resource] - position
                for (_demand, resource), position in incidence_positions.items()
            ),
            default=0,
        )
        minimum_base_lag = None
        minimum_reserve_lag = None
        lag_rows = []
        for lag in range(maximum_terminal_lag + 1):
            lag_neighbors = {
                demand: {
                    resource
                    for resource in neighbors & leaf_resources
                    if terminal_position[resource]
                    - incidence_positions[(demand, resource)]
                    <= lag
                }
                for demand, neighbors in demand_neighbors.items()
            }
            lag_clones = {
                (demand, copy): neighbors
                for demand, neighbors in lag_neighbors.items()
                for copy in range(2)
            }
            lag_matching_size = hall.maximum_matching(lag_clones)
            base_ok = lag_matching_size == len(lag_clones)
            if base_ok and minimum_base_lag is None:
                minimum_base_lag = lag
            reserve_meshes = []
            for demand in lag_neighbors:
                if demand[0] != "mesh":
                    continue
                reserve_edges = dict(lag_clones)
                reserve_edges[(demand, 2)] = lag_neighbors[demand]
                reserve_edges[(demand, 3)] = lag_neighbors[demand]
                if hall.maximum_matching(reserve_edges) == len(lag_clones) + 2:
                    reserve_meshes.append(demand)
            reserve_ok = bool(reserve_meshes) or not any(
                demand[0] == "mesh" for demand in lag_neighbors
            )
            if reserve_ok and minimum_reserve_lag is None:
                minimum_reserve_lag = lag
            lag_rows.append(
                (
                    lag,
                    lag_matching_size,
                    tuple(reserve_meshes),
                    tuple(
                        sorted(
                            (demand, len(neighbors))
                            for demand, neighbors in lag_neighbors.items()
                        )
                    ),
                )
            )
        assert minimum_base_lag is not None
        assert minimum_reserve_lag is not None
        summary["terminal_lag_base_profile"][minimum_base_lag] += 1
        summary["terminal_lag_reserve_profile"][minimum_reserve_lag] += 1
        if minimum_base_lag or minimum_reserve_lag:
            summary["terminal_lag_examples"].append(
                {
                    "name": name,
                    "minimum_base_lag": minimum_base_lag,
                    "minimum_reserve_lag": minimum_reserve_lag,
                    "rows": tuple(lag_rows),
                }
            )
        if "--terminal-closure-probe" in sys.argv:
            terminal_resources = set().union(
                *terminal_neighbors.values()
            ) if terminal_neighbors else set()
            for forced_demand in terminal_neighbors:
                deficiency, closure_demands, closure_resources = (
                    maximum_demand_deficiency(
                        terminal_neighbors,
                        terminal_resources,
                        {forced_demand},
                        demand_weight=2,
                    )
                )
                assert deficiency <= 0
                summary["terminal_closure_profile"][
                    (
                        forced_demand[0],
                        -deficiency,
                        sum(item[0] == "finite" for item in closure_demands),
                        sum(item[0] == "mesh" for item in closure_demands),
                        len(closure_resources),
                    )
                ] += 1
                if deficiency == 0 and len(
                    summary["terminal_tight_closure_examples"]
                ) < 60:
                    resource_degrees = Counter(
                        resource
                        for item in closure_demands
                        for resource in terminal_neighbors[item]
                    )
                    summary["terminal_tight_closure_examples"].append(
                        {
                            "name": name,
                            "forced": forced_demand,
                            "demands": tuple(
                                sorted(closure_demands, key=repr)
                            ),
                            "resource_degrees": tuple(
                                sorted(Counter(resource_degrees.values()).items())
                            ),
                        }
                    )
        canonical_boundary_resources = set()
        canonical_boundary_valid = True
        for demand, resources in selected["boundaries"].items():
            if (
                len(set(resources)) != 2
                or not set(resources) <= terminal_neighbors[demand]
                or canonical_boundary_resources & set(resources)
            ):
                canonical_boundary_valid = False
            canonical_boundary_resources.update(resources)
        if not canonical_boundary_valid:
            summary["terminal_boundary_failures"].append(
                {"name": name, "boundaries": selected["boundaries"]}
            )
        mesh_terminal_neighbors = {
            demand: neighbors - canonical_boundary_resources
            for demand, neighbors in terminal_neighbors.items()
            if demand[0] == "mesh"
        }
        mesh_terminal_clones = {
            (demand, copy): neighbors
            for demand, neighbors in mesh_terminal_neighbors.items()
            for copy in range(2)
        }
        mesh_terminal_matching_size = hall.maximum_matching(
            mesh_terminal_clones
        )
        if mesh_terminal_matching_size < len(mesh_terminal_clones):
            summary["terminal_mesh_after_boundary_failures"].append(
                {
                    "name": name,
                    "matching_size": mesh_terminal_matching_size,
                    "clone_count": len(mesh_terminal_clones),
                    "degree_profile": tuple(
                        sorted(
                            len(neighbors)
                            for neighbors in mesh_terminal_neighbors.values()
                        )
                    ),
                }
            )
        mesh_after_boundary_reserve_successes = 0
        for demand, neighbors in mesh_terminal_neighbors.items():
            reserve_edges = dict(mesh_terminal_clones)
            reserve_edges[(demand, 2)] = neighbors
            reserve_edges[(demand, 3)] = neighbors
            if hall.maximum_matching(reserve_edges) == len(
                mesh_terminal_clones
            ) + 2:
                mesh_after_boundary_reserve_successes += 1
        if mesh_terminal_neighbors and not mesh_after_boundary_reserve_successes:
            summary[
                "terminal_mesh_after_boundary_state_reserve_failures"
            ].append(name)
        terminal_reserve_target = len(terminal_clones) + 2
        terminal_reserve_successes = 0
        for demand in demand_neighbors:
            if demand[0] != "mesh":
                continue
            reserve_edges = dict(terminal_clones)
            reserve_edges[(demand, 2)] = terminal_neighbors[demand]
            reserve_edges[(demand, 3)] = terminal_neighbors[demand]
            reserve_size = hall.maximum_matching(reserve_edges)
            if reserve_size == terminal_reserve_target:
                terminal_reserve_successes += 1
            else:
                summary["terminal_incidence_reserve_failures"].append(
                    {
                        "name": name,
                        "mesh": demand,
                        "matching_size": reserve_size,
                        "target": terminal_reserve_target,
                        "degree": len(terminal_neighbors[demand]),
                    }
                )
        if any(demand[0] == "mesh" for demand in demand_neighbors) and not (
            terminal_reserve_successes
        ):
            summary["terminal_incidence_state_reserve_failures"].append(name)

    if "--polarity-probe" in sys.argv:
        demand_neighbors = selected["neighbors"]
        polarity_rows = []
        reserve_success = {}
        for kind in ("mono", "epi"):
            allowed = leaf_resources_by_kind[kind]
            clone_edges = {
                (demand, 0): neighbors & allowed
                for demand, neighbors in demand_neighbors.items()
            }
            matching_size = hall.maximum_matching(clone_edges)
            reserve_sizes = {}
            for demand in demand_neighbors:
                if demand[0] != "mesh":
                    continue
                reserve_edges = dict(clone_edges)
                reserve_edges[(demand, 1)] = demand_neighbors[demand] & allowed
                reserve_sizes[demand] = hall.maximum_matching(reserve_edges)
            reserve_target = len(clone_edges) + (1 if reserve_sizes else 0)
            for demand, size in reserve_sizes.items():
                reserve_success[(kind, demand)] = size == reserve_target
            row = (
                kind,
                matching_size,
                len(clone_edges),
                len(allowed),
                min(reserve_sizes.values(), default=0),
                reserve_target,
                min(
                    (len(neighbors & allowed) for neighbors in demand_neighbors.values()),
                    default=0,
                ),
            )
            polarity_rows.append(row)
            if matching_size < len(clone_edges):
                summary["polarity_base_failures"].append(
                    {"name": name, "profile": row}
                )
        summary["polarity_matching_profile"][tuple(polarity_rows)] += 1
        reserve_profile = Counter()
        for demand in demand_neighbors:
            if demand[0] != "mesh":
                continue
            mono_success = reserve_success[("mono", demand)]
            epi_success = reserve_success[("epi", demand)]
            incoming, upper = mesh_nodes[demand[1]]
            mesh_type = (
                sum(occurrences[node]["kind"] == "mono" for node in upper),
                sum(occurrences[node]["kind"] == "mono" for node in incoming),
            )
            reserve_profile[(mesh_type, mono_success, epi_success)] += 1
            if mono_success != epi_success:
                summary["polarity_one_sided_reserve_failures"].append(
                    {
                        "name": name,
                        "mesh": demand[1],
                        "mesh_type": mesh_type,
                        "failed_kind": "epi" if mono_success else "mono",
                    }
                )
            if not (mono_success or epi_success):
                summary["polarity_reserve_failures"].append(
                    {"name": name, "mesh": demand[1], "mesh_type": mesh_type}
                )
        summary["polarity_reserve_profile"][
            tuple(sorted(reserve_profile.items()))
        ] += 1
        if "--polarity-closure-probe" in sys.argv:
            mesh_closures = {}
            for demand in demand_neighbors:
                if demand[0] != "mesh":
                    continue
                incoming, upper = mesh_nodes[demand[1]]
                mesh_type = (
                    sum(occurrences[node]["kind"] == "mono" for node in upper),
                    sum(
                        occurrences[node]["kind"] == "mono"
                        for node in incoming
                    ),
                )
                for kind in ("mono", "epi"):
                    deficiency, closure_demands, closure_resources = (
                        maximum_demand_deficiency(
                            demand_neighbors,
                            leaf_resources_by_kind[kind],
                            {demand},
                            demand_weight=1,
                        )
                    )
                    mesh_closures[(kind, demand)] = deficiency
                    profile = (
                        kind,
                        mesh_type,
                        -deficiency,
                        sum(
                            item[0] == "finite" for item in closure_demands
                        ),
                        sum(item[0] == "mesh" for item in closure_demands),
                        len(closure_resources),
                        len(demand_neighbors) - len(closure_demands),
                    )
                    summary["polarity_closure_profile"][profile] += 1
                    if (
                        deficiency == 0
                        and len(summary["polarity_tight_closure_examples"]) < 40
                    ):
                        minimal_demands = set(closure_demands)
                        changed = True
                        while changed:
                            changed = False
                            for item in sorted(minimal_demands - {demand}, key=repr):
                                candidate = minimal_demands - {item}
                                candidate_resources = set().union(
                                    *(
                                        demand_neighbors[other]
                                        & leaf_resources_by_kind[kind]
                                        for other in candidate
                                    )
                                )
                                if len(candidate_resources) == len(candidate):
                                    minimal_demands = candidate
                                    changed = True
                                    break
                        closure_demands = minimal_demands
                        closure_resources = set().union(
                            *(
                                demand_neighbors[item]
                                & leaf_resources_by_kind[kind]
                                for item in closure_demands
                            )
                        )
                        ordered_resources = tuple(
                            sorted(closure_resources, key=repr)
                        )
                        resource_index = {
                            resource: number
                            for number, resource in enumerate(ordered_resources)
                        }
                        closure_incidence = tuple(
                            (
                                item,
                                tuple(
                                    sorted(
                                        resource_index[resource]
                                        for resource in demand_neighbors[item]
                                        & closure_resources
                                    )
                                ),
                            )
                            for item in sorted(closure_demands, key=repr)
                        )
                        closure_resource_degrees = Counter(
                            resource
                            for item in closure_demands
                            for resource in demand_neighbors[item]
                            & closure_resources
                        )
                        witness_rows = tuple(
                            (
                                item,
                                tuple(
                                    (
                                        resource_index[
                                            selected_path_source(local_find(node))
                                        ],
                                        selected_path_position[local_find(node)],
                                        occurrences[node]["kind"],
                                        node,
                                        depth[node],
                                        (
                                            defect_length[node] - depth[node] - 1
                                            if "--all-defects" in sys.argv
                                            else None
                                        ),
                                    )
                                    for node in sorted(
                                        selected["nodes"][item], key=repr
                                    )
                                    if selected_path_source(local_find(node))
                                    in closure_resources
                                ),
                            )
                            for item in sorted(closure_demands, key=repr)
                        )
                        opposite_kind = "epi" if kind == "mono" else "mono"
                        opposite_resources = set().union(
                            *(
                                demand_neighbors[item]
                                & leaf_resources_by_kind[opposite_kind]
                                for item in closure_demands
                            )
                        )
                        summary["polarity_tight_closure_examples"].append(
                            {
                                "name": name,
                                "kind": kind,
                                "mesh": demand[1],
                                "mesh_type": mesh_type,
                                "demands": tuple(
                                    sorted(closure_demands, key=repr)
                                ),
                                "incidence": closure_incidence,
                                "resource_degrees": tuple(
                                    sorted(
                                        Counter(
                                            closure_resource_degrees.values()
                                        ).items()
                                    )
                                ),
                                "cycle_rank": sum(
                                    closure_resource_degrees.values()
                                )
                                - len(closure_demands)
                                - len(closure_resources)
                                + 1,
                                "opposite_slack": len(opposite_resources)
                                - len(closure_demands),
                                "witnesses": witness_rows,
                            }
                        )
                if all(
                    mesh_closures[(kind, demand)] == 0
                    for kind in ("mono", "epi")
                ):
                    summary["polarity_simultaneous_tight_failures"].append(
                        {"name": name, "mesh": demand[1], "mesh_type": mesh_type}
                    )

    if "--two-color-probe" in sys.argv:
        ordered_choices = {
            source: tuple(sorted(targets, key=repr))
            for source, targets in contracted_choices.items()
        }
        target_incidence = defaultdict(list)
        for source, targets in ordered_choices.items():
            for index, target in enumerate(targets):
                target_incidence[target].append((source, index))
        variable = {}
        variable_components = []
        for initial_source in ordered_choices:
            if initial_source in variable:
                continue
            variable[initial_source] = 0
            pending = [initial_source]
            component_sources = {initial_source}
            while pending:
                source = pending.pop()
                for index, target in enumerate(ordered_choices[source]):
                    for other_source, other_index in target_incidence[target]:
                        if other_source == source:
                            continue
                        required = variable[source] ^ index ^ other_index ^ 1
                        if other_source in variable:
                            assert variable[other_source] == required
                        else:
                            variable[other_source] = required
                            component_sources.add(other_source)
                            pending.append(other_source)
            variable_components.append(component_sources)
        colour_selections = ({}, {})
        for source, targets in ordered_choices.items():
            for index, target in enumerate(targets):
                colour = index ^ variable[source]
                colour_selections[colour][source] = target
        assert all(len(selection) == len(ordered_choices) for selection in colour_selections)
        assert all(
            len(set(selection.values())) == len(selection)
            for selection in colour_selections
        )
        colour_endpoint_rows = []
        for colour, selection in enumerate(colour_selections):
            colour_data = endpoint_data(selection)
            reserve_target = colour_data["clone_count"] + (
                2 if colour_data["reserve_matching_sizes"] else 0
            )
            row = (
                colour_data["leaf_matching_size"],
                colour_data["clone_count"],
                colour_data["leaf_path_count"],
                min(colour_data["reserve_matching_sizes"].values(), default=0),
                reserve_target,
            )
            colour_endpoint_rows.append(row)
            if (
                colour_data["leaf_matching_size"] < colour_data["clone_count"]
                or (
                    colour_data["reserve_matching_sizes"]
                    and min(colour_data["reserve_matching_sizes"].values())
                    < reserve_target
                )
            ):
                summary["two_colour_leaf_failures"].append(
                    {"name": name, "colour": colour, "profile": row}
                )
        summary["two_colour_leaf_profile"][tuple(colour_endpoint_rows)] += 1

        def source_map(selection):
            predecessor = {target: source for source, target in selection.items()}
            answer = {}
            for strip in strip_vertices:
                current = strip
                seen = set()
                while current in predecessor:
                    assert current not in seen
                    seen.add(current)
                    current = predecessor[current]
                answer[strip] = current
            return answer

        colour_source_maps = tuple(
            source_map(selection) for selection in colour_selections
        )
        state_signature_repetition = False
        for orbit_number, (cyclic, orbit_nodes, _orbit_meshes) in enumerate(orbit_rows):
            if cyclic:
                continue
            signatures = [
                tuple(
                    source_map_for_colour[local_find(node)]
                    for source_map_for_colour in colour_source_maps
                )
                for node in orbit_nodes
            ]
            signature_counts = Counter(signatures)
            if max(signature_counts.values()) > 1:
                state_signature_repetition = True
                repeated_signature = max(signature_counts, key=signature_counts.get)
                summary["two_colour_signature_failures"].append(
                    {
                        "name": name,
                        "orbit": orbit_number,
                        "orbit_length": len(orbit_nodes),
                        "signature_multiplicity": signature_counts[repeated_signature],
                        "repeated_nodes": tuple(
                            node
                            for node, signature in zip(
                                orbit_nodes, signatures, strict=True
                            )
                            if signature == repeated_signature
                        ),
                        "repeated_g_values": (
                            tuple(
                                defect_length[node] - depth[node] - 1
                                for node, signature in zip(
                                    orbit_nodes, signatures, strict=True
                                )
                                if signature == repeated_signature
                            )
                            if "--all-defects" in sys.argv
                            else None
                        ),
                    }
                )
        if state_signature_repetition:
            recolouring_found = False
            if len(variable_components) <= 20:
                component_of = {
                    source: number
                    for number, component_sources in enumerate(variable_components)
                    for source in component_sources
                }
                for flip_mask in range(1 << len(variable_components)):
                    trial_selections = ({}, {})
                    for source, targets in ordered_choices.items():
                        flipped_variable = variable[source] ^ (
                            (flip_mask >> component_of[source]) & 1
                        )
                        for index, target in enumerate(targets):
                            colour = index ^ flipped_variable
                            trial_selections[colour][source] = target
                    trial_source_maps = tuple(
                        source_map(selection) for selection in trial_selections
                    )
                    if all(
                        len(
                            {
                                tuple(
                                    trial_source_map[local_find(node)]
                                    for trial_source_map in trial_source_maps
                                )
                                for node in orbit_nodes
                            }
                        )
                        == len(orbit_nodes)
                        for cyclic, orbit_nodes, _orbit_meshes in orbit_rows
                        if not cyclic
                    ):
                        recolouring_found = True
                        break
            summary["two_colour_recolouring_profile"][
                (len(variable_components), recolouring_found)
            ] += 1
            if not recolouring_found:
                summary["two_colour_recolouring_failures"].append(
                    {
                        "name": name,
                        "escape_components": len(variable_components),
                    }
                )

    if "--closure-probe" in sys.argv:
        demand_neighbors = selected["neighbors"]
        leaf_resources = set().union(*leaf_resources_by_kind.values())
        for forced_demand in demand_neighbors:
            deficiency, closure_demands, closure_resources = (
                maximum_demand_deficiency(
                    demand_neighbors, leaf_resources, {forced_demand}
                )
            )
            expected_bound = -2 if forced_demand[0] == "mesh" else 0
            assert deficiency <= expected_bound
            resource_degrees = Counter(
                resource
                for demand in closure_demands
                for resource in demand_neighbors[demand] & leaf_resources
            )
            demand_degrees = tuple(
                sorted(
                    len(demand_neighbors[demand] & leaf_resources)
                    for demand in closure_demands
                )
            )
            edge_count = sum(resource_degrees.values())
            vertex_count = len(closure_demands) + len(closure_resources)
            unseen_demands = set(closure_demands)
            unseen_resources = set(closure_resources)
            component_count = 0
            while unseen_demands or unseen_resources:
                component_count += 1
                if unseen_demands:
                    pending = [("demand", unseen_demands.pop())]
                else:
                    pending = [("resource", unseen_resources.pop())]
                while pending:
                    kind, vertex = pending.pop()
                    if kind == "demand":
                        for resource in demand_neighbors[vertex] & leaf_resources:
                            if resource in unseen_resources:
                                unseen_resources.remove(resource)
                                pending.append(("resource", resource))
                    else:
                        for demand in tuple(unseen_demands):
                            if vertex in demand_neighbors[demand]:
                                unseen_demands.remove(demand)
                                pending.append(("demand", demand))
            profile = (
                forced_demand[0],
                -deficiency,
                sum(demand[0] == "finite" for demand in closure_demands),
                sum(demand[0] == "mesh" for demand in closure_demands),
                len(closure_resources),
                len(demand_neighbors) - len(closure_demands),
                sum(degree == 1 for degree in resource_degrees.values()),
                min(demand_degrees),
                max(demand_degrees),
                edge_count - vertex_count + component_count,
                component_count,
            )
            summary["demand_closure_profile"][profile] += 1
            if (
                len(summary["demand_closure_examples"]) < 60
                and (len(closure_demands) > 1 or forced_demand[0] == "mesh")
            ):
                summary["demand_closure_examples"].append(
                    {
                        "name": name,
                        "forced": forced_demand,
                        "deficiency": deficiency,
                        "demands": tuple(sorted(closure_demands, key=repr)),
                        "resource_degree_profile": tuple(
                            sorted(Counter(resource_degrees.values()).items())
                        ),
                        "demand_degrees": demand_degrees,
                    }
                )

    source_strips = selected["source_strips"]
    finite_endpoint_source_counts = selected["finite_counts"]
    three_mesh_source_counts = selected["mesh_counts"]
    marked_source_strips = selected["marked_sources"]
    boundary_overlap = selected["boundary_overlap"]
    endpoint_matching_size = selected["matching_size"]
    leaf_matching_size = selected["leaf_matching_size"]
    leaf_path_count = selected["leaf_path_count"]
    reserve_matching_sizes = selected["reserve_matching_sizes"]
    endpoint_clones = range(selected["clone_count"])
    endpoint_source_degree_max = selected["max_source_degree"]
    summary["endpoint_peeling_profile"][
        (selected["peel_count"], selected["demand_count"])
    ] += 1
    if selected["peel_count"] < selected["demand_count"]:
        summary["endpoint_peeling_failures"].append(
            {
                "name": name,
                "residue": selected["peel_residue"],
                "neighbors": selected["neighbors"],
            }
        )
    summary["selected_source_profile"][
        (
            len(source_strips),
            finite_endpoint_source_counts,
            three_mesh_source_counts,
            len(marked_source_strips),
            boundary_overlap,
            len(source_strips) - 2 * (
                sum(not cyclic for cyclic, _nodes, _meshes in orbit_rows)
                + three_mesh_count
            ),
            endpoint_matching_size,
            len(endpoint_clones),
            endpoint_source_degree_max,
        )
    ] += 1
    summary["leaf_endpoint_profile"][
        (
            leaf_matching_size,
            len(endpoint_clones),
            leaf_path_count,
            leaf_path_count - len(endpoint_clones),
            2 * one_mesh_count,
        )
    ] += 1
    summary["reserve_endpoint_profile"][
        (
            min(reserve_matching_sizes.values(), default=0),
            max(reserve_matching_sizes.values(), default=0),
            len(endpoint_clones) + (2 if reserve_matching_sizes else 0),
            sum(
                size == len(endpoint_clones) + 2
                for size in reserve_matching_sizes.values()
            ),
            len(reserve_matching_sizes),
        )
    ] += 1
    if endpoint_matching_size < len(endpoint_clones):
        summary["joint_endpoint_failures"].append(
            {
                "name": name,
                "switch_choices": contracted_choices,
                "selection": chosen_target,
                "neighbors": selected["neighbors"],
                "matching_size": endpoint_matching_size,
                "clone_count": len(endpoint_clones),
            }
        )
    if leaf_matching_size < len(endpoint_clones):
        summary["leaf_endpoint_failures"].append(
            {
                "name": name,
                "selection": chosen_target,
                "neighbors": selected["neighbors"],
                "leaf_matching_size": leaf_matching_size,
                "clone_count": len(endpoint_clones),
                "leaf_path_count": leaf_path_count,
            }
        )
    if reserve_matching_sizes and not any(
        size == len(endpoint_clones) + 2
        for size in reserve_matching_sizes.values()
    ):
        summary["reserve_endpoint_failures"].append(
            {
                "name": name,
                "sizes": reserve_matching_sizes,
                "clone_count": len(endpoint_clones),
                "leaf_path_count": leaf_path_count,
            }
        )
    for mesh, events in cover_events_by_mesh.items():
        incoming, _upper = mesh_nodes[mesh]
        mesh_roles = [role for node in incoming for role in roles[node] if role[4] == mesh]
        _role, _alpha, p_value, q_value, _target, _index = mesh_roles[0]
        summary["mesh_nonlocal_cover_profile"][
            (
                p_value,
                q_value,
                sum(kind == "mono" for kind, _node in events),
                sum(kind == "epi" for kind, _node in events),
            )
        ] += 1


def analyze_algebra(name, algebra, summary):
    if "--algebra-filter" in sys.argv:
        filter_index = sys.argv.index("--algebra-filter")
        selected_names = set(sys.argv[filter_index + 1].split(","))
        if name not in selected_names:
            return
    modules, lengths, _vectors, initial = incidence.terminal.initial_state(
        algebra, starting_maps=incidence.starting_maps
    )
    records = incidence.map_records(modules)
    maps_by_pair = extreme.occurrence_maps(modules)
    for state_number, state in enumerate(incidence.terminal_states(initial, lengths)):
        analyze_state(
            f"{name}_terminal_{state_number}",
            state,
            records,
            modules,
            maps_by_pair,
            summary,
        )


def main():
    quick = "--quick" in sys.argv
    medium = "--medium" in sys.argv
    incidence_quick = "--incidence-quick" in sys.argv
    s5_only = "--s5-only" in sys.argv
    algebra_filter = "--algebra-filter" in sys.argv
    poset7 = "--poset7" in sys.argv
    dynkin_extra = "--dynkin-extra" in sys.argv
    summary = {
        "local": 0,
        "nonlocal": 0,
        "nonlocal_has_three": Counter(),
        "nonlocal_has_one": Counter(),
        "nonlocal_same_block": Counter(),
        "switch_exists": Counter(),
        "switch_min_vs_far": Counter(),
        "switch_min_vs_near": Counter(),
        "actual_switch_exists": Counter(),
        "actual_min_vs_far": Counter(),
        "actual_min_vs_near": Counter(),
        "actual_each_vs_near": Counter(),
        "actual_each_vs_far": Counter(),
        "actual_tuple_vs_near": Counter(),
        "mono_bridge_intersection_is_far": Counter(),
        "mono_bridge_comparison_profile": Counter(),
        "two_branch_tau_set_profile": Counter(),
        "two_branch_functor_length_profile": Counter(),
        "two_branch_defect_vector_excess_profile": Counter(),
        "two_branch_defect_support_profile": Counter(),
        "two_escape_local_role_profile": Counter(),
        "bridge_cut_difference": Counter(),
        "bridge_cut_profile": Counter(),
        "bridge_tau_cut_match": Counter(),
        "bridge_tau_cut_profile": Counter(),
        "bridge_cut_failures": [],
        "single_bridge_overshoot_witnesses": [],
        "rank_equality_profile": Counter(),
        "length_fraction_orbit_gap_sign": Counter(),
        "length_fraction_orbit_failures": [],
        "state_global_defect_balance": Counter(),
        "state_actual_defect_balance": Counter(),
        "occurrence_defect_length_gap": Counter(),
        "local_defect_excess_change": Counter(),
        "switch_defect_excess_drop": Counter(),
        "transition_reuse_profile": Counter(),
        "transition_topology_profile": Counter(),
        "transition_reuse_witnesses": [],
        "transition_cycle_witnesses": [],
        "contracted_transition_profile": Counter(),
        "selected_source_profile": Counter(),
        "joint_endpoint_failures": [],
        "endpoint_peeling_profile": Counter(),
        "endpoint_peeling_failures": [],
        "leaf_endpoint_profile": Counter(),
        "leaf_endpoint_failures": [],
        "reserve_endpoint_profile": Counter(),
        "reserve_endpoint_failures": [],
        "two_colour_leaf_profile": Counter(),
        "two_colour_leaf_failures": [],
        "two_colour_signature_failures": [],
        "two_colour_recolouring_profile": Counter(),
        "two_colour_recolouring_failures": [],
        "polarity_matching_profile": Counter(),
        "polarity_base_failures": [],
        "polarity_reserve_profile": Counter(),
        "polarity_one_sided_reserve_failures": [],
        "polarity_reserve_failures": [],
        "polarity_closure_profile": Counter(),
        "polarity_tight_closure_examples": [],
        "polarity_simultaneous_tight_failures": [],
        "demand_closure_profile": Counter(),
        "demand_closure_examples": [],
        "leak_profile": Counter(),
        "leak_failures": [],
        "leak_load_profile": Counter(),
        "leak_load_witnesses": [],
        "leak_load_length_profile": Counter(),
        "leak_local_profile": Counter(),
        "leak_local_failures": [],
        "leak_local_mesh_profile": Counter(),
        "leak_local_two_leak": [],
        "leak_local_qirr": Counter(),
        "sibling_mesh_profile": Counter(),
        "sibling_witnesses": [],
        "negative_surplus_witnesses": [],
        "leak_order_sizes": Counter(),
        "negative_surplus_profile": Counter(),
        "radeq_leak_mesh_profile": Counter(),
        "anchor_middle_profile": Counter(),
        "radeq_top_orbit_profile": Counter(),
        "tau_shift_profile": Counter(),
        "radeq_column_witnesses": [],
        "boundary_leak_orbits": [],
        "leak_local_witness_profile": Counter(),
        "collision_profile": Counter(),
        "collision_witnesses": [],
        "collision_count_profile": Counter(),
        "far_probe_profile": Counter(),
        "far_probe_failures": [],
        "spawn_block_exceptions": [],
        "orbit_end_profile": Counter(),
        "orbit_end_failures": [],
        "orbit_end_privacy_failures": [],
        "spawn_cross_collision_profile": Counter(),
        "column_defect_profile": Counter(),
        "spawn_profile": Counter(),
        "spawn_failures": [],
        "spawn_privacy_profile": Counter(),
        "spawn_privacy_failures": [],
        "spawn_count_profile": Counter(),
        "joint_flat_slack_profile": Counter(),
        "joint_flat_tight_witnesses": [],
        "joint_mesh_slack_profile": Counter(),
        "joint_mesh_tight_witnesses": [],
        "ownership_finite_profile": Counter(),
        "ownership_cyclic_profile": Counter(),
        "ownership_zero_orbits": [],
        "ownership_orbit_reach_profile": Counter(),
        "ownership_mesh_reach_profile": Counter(),
        "ownership_mesh_reach_failures": [],
        "finite_flat_count_profile": Counter(),
        "finite_flat_mesh_marginal": Counter(),
        "finite_flat_mesh_marginal_failures": [],
        "finite_flat_mesh_family_slack": Counter(),
        "finite_flat_mesh_family_failures": [],
        "finite_flat_skipped": [],
        "finite_mesh_total_slack": Counter(),
        "finite_mesh_equality_profile": Counter(),
        "finite_mesh_total_failures": [],
        "finite_mesh_overlap_excess": Counter(),
        "finite_mesh_overlap_failures": [],
        "terminal_incidence_failures": [],
        "terminal_incidence_reserve_failures": [],
        "terminal_incidence_state_reserve_failures": [],
        "terminal_incidence_demand_degree": Counter(),
        "terminal_incidence_resource_degree": Counter(),
        "terminal_lag_base_profile": Counter(),
        "terminal_lag_reserve_profile": Counter(),
        "terminal_lag_examples": [],
        "terminal_incidence_peel_profile": Counter(),
        "terminal_incidence_peel_failures": [],
        "terminal_incidence_peel_reserve_failures": [],
        "terminal_boundary_failures": [],
        "terminal_mesh_after_boundary_failures": [],
        "terminal_mesh_after_boundary_state_reserve_failures": [],
        "terminal_closure_profile": Counter(),
        "terminal_tight_closure_examples": [],
        "mesh_nonlocal_cover_profile": Counter(),
        "profile": Counter(),
        "failures": [],
    }
    if incidence_quick:
        number = 0
        for relation in incidence.connected_posets(5):
            if not incidence.positive_definite_tits(5, relation):
                continue
            analyze_algebra(
                f"incidence_5_{number}",
                incidence.incidence_algebra(5, relation),
                summary,
            )
            number += 1
    if "--incidence-six" in sys.argv:
        number = 0
        for relation in incidence.connected_posets(6):
            if not incidence.positive_definite_tits(6, relation):
                continue
            analyze_algebra(
                f"incidence_6_{number}",
                incidence.incidence_algebra(6, relation),
                summary,
            )
            number += 1
    if "--poset7" in sys.argv:
        argument_index = sys.argv.index("--poset7")
        class_path = Path(sys.argv[argument_index + 1])
        for number, line in enumerate(class_path.read_text().splitlines()):
            if not line.strip() or line.startswith("#"):
                continue
            relation = {tuple(pair) for pair in json.loads(line)}
            analyze_algebra(
                f"incidence_7_{number}",
                incidence.incidence_algebra(7, relation),
                summary,
            )
    if "--corpus-only" in sys.argv:
        corpus = load(
            "factor_gap_corpus_only",
            ROOT / ".research-scratch/paper-conjecture-resolutions/magnitude-realizable-corpus.py",
        )
        for case in corpus.load_cases():
            modules, lengths, _vectors, initial = incidence.terminal.initial_state(
                corpus.algebra_from_config(case.config),
                starting_maps=incidence.starting_maps,
            )
            records = incidence.map_records(modules)
            maps_by_pair = extreme.occurrence_maps(modules)
            for state_number, state in enumerate(
                incidence.terminal_states(initial, lengths)
            ):
                analyze_state(
                    f"corpus_{case.name}_terminal_{state_number}",
                    state,
                    records,
                    modules,
                    maps_by_pair,
                    summary,
                )
    if not (quick or medium or incidence_quick or s5_only or poset7 or dynkin_extra or "--dynkin-only" in sys.argv or "--corpus-only" in sys.argv or "--incidence-six" in sys.argv):
        for size in (5, 6):
            number = 0
            for relation in incidence.connected_posets(size):
                if not incidence.positive_definite_tits(size, relation):
                    continue
                analyze_algebra(
                    f"incidence_{size}_{number}",
                    incidence.incidence_algebra(size, relation),
                    summary,
                )
                number += 1
        corpus = load(
            "factor_gap_corpus",
            ROOT / ".research-scratch/paper-conjecture-resolutions/magnitude-realizable-corpus.py",
        )
        for case in (() if algebra_filter else corpus.load_cases()):
            modules, lengths, _vectors, initial = incidence.terminal.initial_state(
                corpus.algebra_from_config(case.config),
                starting_maps=incidence.starting_maps,
            )
            records = incidence.map_records(modules)
            maps_by_pair = extreme.occurrence_maps(modules)
            for state_number, state in enumerate(incidence.terminal_states(initial, lengths)):
                analyze_state(
                    f"corpus_{case.name}_terminal_{state_number}",
                    state,
                    records,
                    modules,
                    maps_by_pair,
                    summary,
                )
        layer = load(
            "factor_gap_s5_layer",
            ROOT / ".research-scratch/magnitude-module-categories/claude-layer-hammock/layer_hammock.py",
        )
        payload = json.loads(
            (
                ROOT
                / ".research-scratch/magnitude-module-categories/claude-layer-hammock/s5_census.json"
            ).read_text()
        )
        for item in (() if algebra_filter else payload["algebras"]):
            if item["status_class"] != "tested":
                continue
            analyze_algebra(
                f"s5_{item['name']}",
                layer.algebra_from_spec(
                    {
                        "name": item["name"],
                        "vertices": ["1", "2", "3"],
                        "arrows": item["arrows"],
                        "mono": item["mono"],
                        "bi": [],
                    }
                ),
                summary,
            )
    if s5_only:
        layer = load(
            "factor_gap_s5_only_layer",
            ROOT / ".research-scratch/magnitude-module-categories/claude-layer-hammock/layer_hammock.py",
        )
        payload = json.loads(
            (
                ROOT
                / ".research-scratch/magnitude-module-categories/claude-layer-hammock/s5_census.json"
            ).read_text()
        )
        for item in payload["algebras"]:
            if item["status_class"] != "tested":
                continue
            analyze_algebra(
                f"s5_{item['name']}",
                layer.algebra_from_spec(
                    {
                        "name": item["name"],
                        "vertices": ["1", "2", "3"],
                        "arrows": item["arrows"],
                        "mono": item["mono"],
                        "bi": [],
                    }
                ),
                summary,
            )
    dynkin_edges = {} if incidence_quick or s5_only or algebra_filter or poset7 or dynkin_extra or "--corpus-only" in sys.argv else {
        **{
            f"D{size}": [(0, 2), (1, 2)]
            + [(vertex, vertex + 1) for vertex in range(2, size - 1)]
            for size in range(4, 7 if medium else (6 if quick else 9))
        },
        **({} if quick else ({
        "E6": [(0, 1), (1, 2), (2, 3), (3, 4), (2, 5)],
        } if medium else {
        "E6": [(0, 1), (1, 2), (2, 3), (3, 4), (2, 5)],
        "E7": [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (2, 6)],
        "E8": [
            (0, 1),
            (1, 2),
            (2, 3),
            (3, 4),
            (4, 5),
            (5, 6),
            (2, 7),
        ],
        })),
    }
    if dynkin_extra:
        dynkin_edges = {
            f"D{size}": [(0, 2), (1, 2)]
            + [(vertex, vertex + 1) for vertex in range(2, size - 1)]
            for size in (9, 10)
        }
    if "--dynkin-only" in sys.argv:
        only_index = sys.argv.index("--dynkin-only")
        only_names = set(sys.argv[only_index + 1].split(","))
        full_edges = {
            **{
                f"D{size}": [(0, 2), (1, 2)]
                + [(vertex, vertex + 1) for vertex in range(2, size - 1)]
                for size in range(4, 11)
            },
            "E6": [(0, 1), (1, 2), (2, 3), (3, 4), (2, 5)],
            "E7": [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (2, 6)],
            "E8": [
                (0, 1),
                (1, 2),
                (2, 3),
                (3, 4),
                (4, 5),
                (5, 6),
                (2, 7),
            ],
        }
        dynkin_edges = {
            key: value for key, value in full_edges.items() if key in only_names
        }
    for dynkin_name, edges in dynkin_edges.items():
        for orientation_mask in range(1 << len(edges)):
            analyze_algebra(
                f"dynkin_{dynkin_name}_{orientation_mask}",
                tau.oriented_dynkin_algebra(edges, orientation_mask),
                summary,
            )
    print("local", summary["local"])
    print("nonlocal", summary["nonlocal"])
    print("nonlocal_has_three", dict(sorted(summary["nonlocal_has_three"].items())))
    print("nonlocal_has_one", dict(sorted(summary["nonlocal_has_one"].items())))
    print("nonlocal_same_block", dict(sorted(summary["nonlocal_same_block"].items())))
    print("switch_exists", dict(sorted(summary["switch_exists"].items())))
    print("switch_min_vs_far", dict(sorted(summary["switch_min_vs_far"].items())))
    print("switch_min_vs_near", dict(sorted(summary["switch_min_vs_near"].items())))
    print("actual_switch_exists", dict(sorted(summary["actual_switch_exists"].items())))
    print("actual_min_vs_far", dict(sorted(summary["actual_min_vs_far"].items())))
    print("actual_min_vs_near", dict(sorted(summary["actual_min_vs_near"].items())))
    print("actual_each_vs_near", dict(sorted(summary["actual_each_vs_near"].items())))
    print("actual_each_vs_far", dict(sorted(summary["actual_each_vs_far"].items())))
    print("actual_tuple_vs_near")
    for profile, count in summary["actual_tuple_vs_near"].most_common():
        print(count, profile)
    print(
        "single_bridge_overshoot_witnesses",
        len(summary["single_bridge_overshoot_witnesses"]),
    )
    for witness in summary["single_bridge_overshoot_witnesses"][:10]:
        print("SINGLE_BRIDGE_OVERSHOOT", witness)
    print(
        "mono_bridge_intersection_is_far",
        dict(sorted(summary["mono_bridge_intersection_is_far"].items())),
    )
    print("mono_bridge_comparison_profile")
    for profile, count in summary["mono_bridge_comparison_profile"].most_common():
        print(count, profile)
    print("two_branch_tau_set_profile")
    for profile, count in summary["two_branch_tau_set_profile"].most_common():
        print(count, profile)
    print("two_branch_functor_length_profile")
    for profile, count in summary["two_branch_functor_length_profile"].most_common():
        print(count, profile)
    print("two_branch_defect_vector_excess_profile")
    for profile, count in summary["two_branch_defect_vector_excess_profile"].most_common():
        print(count, profile)
    print("two_branch_defect_support_profile")
    for profile, count in summary["two_branch_defect_support_profile"].most_common():
        print(count, profile)
    print("two_escape_local_role_profile")
    for profile, count in summary["two_escape_local_role_profile"].most_common():
        print(count, profile)
    print("bridge_cut_difference", dict(sorted(summary["bridge_cut_difference"].items())))
    print("bridge_cut_failures", len(summary["bridge_cut_failures"]))
    for failure in summary["bridge_cut_failures"][:10]:
        print("BRIDGE_CUT_FAIL", failure)
    print("bridge_cut_profile")
    for profile, count in summary["bridge_cut_profile"].most_common():
        print(count, profile)
    print("bridge_tau_cut_match", dict(sorted(summary["bridge_tau_cut_match"].items())))
    print("bridge_tau_cut_profile")
    for profile, count in summary["bridge_tau_cut_profile"].most_common():
        print(count, profile)
    print("rank_equality_profile")
    for profile, count in summary["rank_equality_profile"].most_common():
        print(count, profile)
    print(
        "length_fraction_orbit_gap_sign",
        dict(sorted(summary["length_fraction_orbit_gap_sign"].items())),
    )
    print("length_fraction_orbit_failures", len(summary["length_fraction_orbit_failures"]))
    for failure in summary["length_fraction_orbit_failures"][:10]:
        print("LENGTH_FRACTION_FAIL", failure)
    print("state_global_defect_balance")
    for profile, count in summary["state_global_defect_balance"].most_common():
        print(count, profile)
    print("state_actual_defect_balance")
    for profile, count in summary["state_actual_defect_balance"].most_common():
        print(count, profile)
    print("occurrence_defect_length_gap", dict(sorted(summary["occurrence_defect_length_gap"].items())))
    print("local_defect_excess_change", dict(sorted(summary["local_defect_excess_change"].items())))
    print("switch_defect_excess_drop", dict(sorted(summary["switch_defect_excess_drop"].items())))
    print("transition_reuse_profile")
    for profile, count in summary["transition_reuse_profile"].most_common():
        print(count, profile)
    print("transition_topology_profile")
    for profile, count in summary["transition_topology_profile"].most_common():
        print(count, profile)
    print("transition_reuse_witnesses")
    for witness in summary["transition_reuse_witnesses"][:8]:
        print(witness)
    print("transition_cycle_witnesses")
    for witness in summary["transition_cycle_witnesses"][:4]:
        print(witness)
    print("contracted_transition_profile")
    for profile, count in summary["contracted_transition_profile"].most_common():
        print(count, profile)
    print("selected_source_profile")
    for profile, count in summary["selected_source_profile"].most_common():
        print(count, profile)
    print("joint_endpoint_failures", len(summary["joint_endpoint_failures"]))
    for failure in summary["joint_endpoint_failures"][:8]:
        print("JOINT_ENDPOINT_FAIL", failure)
    print("endpoint_peeling_profile", dict(sorted(summary["endpoint_peeling_profile"].items())))
    print("endpoint_peeling_failures", len(summary["endpoint_peeling_failures"]))
    for failure in summary["endpoint_peeling_failures"][:4]:
        print("ENDPOINT_PEEL_FAIL", failure)
    print("leaf_endpoint_profile")
    for profile, count in summary["leaf_endpoint_profile"].most_common():
        print(count, profile)
    print("leaf_endpoint_failures", len(summary["leaf_endpoint_failures"]))
    for failure in summary["leaf_endpoint_failures"][:8]:
        print("LEAF_ENDPOINT_FAIL", failure)
    print("reserve_endpoint_profile")
    for profile, count in summary["reserve_endpoint_profile"].most_common():
        print(count, profile)
    print("reserve_endpoint_failures", len(summary["reserve_endpoint_failures"]))
    for failure in summary["reserve_endpoint_failures"][:8]:
        print("RESERVE_ENDPOINT_FAIL", failure)
    print("two_colour_leaf_profile")
    for profile, count in summary["two_colour_leaf_profile"].most_common():
        print(count, profile)
    print("two_colour_leaf_failures", len(summary["two_colour_leaf_failures"]))
    for failure in summary["two_colour_leaf_failures"][:8]:
        print("TWO_COLOUR_LEAF_FAIL", failure)
    print("two_colour_signature_failures", len(summary["two_colour_signature_failures"]))
    for failure in summary["two_colour_signature_failures"][:20]:
        print("TWO_COLOUR_SIGNATURE_FAIL", failure)
    print("two_colour_recolouring_profile", dict(sorted(summary["two_colour_recolouring_profile"].items())))
    for failure in summary["two_colour_recolouring_failures"][:20]:
        print("TWO_COLOUR_RECOLOUR_FAIL", failure)
    print("polarity_matching_profile")
    for profile, count in summary["polarity_matching_profile"].most_common():
        print(count, profile)
    print("polarity_base_failures", len(summary["polarity_base_failures"]))
    for failure in summary["polarity_base_failures"][:20]:
        print("POLARITY_BASE_FAIL", failure)
    print("polarity_reserve_profile")
    for profile, count in summary["polarity_reserve_profile"].most_common():
        print(count, profile)
    print("polarity_reserve_failures", len(summary["polarity_reserve_failures"]))
    for failure in summary["polarity_reserve_failures"][:20]:
        print("POLARITY_RESERVE_FAIL", failure)
    print(
        "polarity_one_sided_reserve_failures",
        len(summary["polarity_one_sided_reserve_failures"]),
    )
    for failure in summary["polarity_one_sided_reserve_failures"][:20]:
        print("POLARITY_ONE_SIDED_RESERVE", failure)
    print("polarity_closure_profile")
    for profile, count in summary["polarity_closure_profile"].most_common():
        print(count, profile)
    for example in summary["polarity_tight_closure_examples"]:
        print("POLARITY_TIGHT_CLOSURE", example)
    print(
        "polarity_simultaneous_tight_failures",
        len(summary["polarity_simultaneous_tight_failures"]),
    )
    for failure in summary["polarity_simultaneous_tight_failures"][:20]:
        print("POLARITY_SIMULTANEOUS_TIGHT", failure)
    print("demand_closure_profile")
    for profile, count in summary["demand_closure_profile"].most_common():
        print(count, profile)
    for example in summary["demand_closure_examples"]:
        print("DEMAND_CLOSURE", example)
    print("leak_profile")
    for profile, count in summary["leak_profile"].most_common():
        print(count, profile)
    print("leak_failures", len(summary["leak_failures"]))
    print("leak_load_profile")
    for profile, count in summary["leak_load_profile"].most_common():
        print(count, profile)
    print("leak_load_length_profile", dict(sorted(summary["leak_load_length_profile"].items())))
    print("leak_load_witnesses", len(summary["leak_load_witnesses"]))
    for row in summary["leak_load_witnesses"][:40]:
        print(row)
    print("leak_local_profile")
    for profile, count in summary["leak_local_profile"].most_common():
        print(count, profile)
    print("leak_local_failures", len(summary["leak_local_failures"]))
    for row in summary["leak_local_failures"][:40]:
        print("LEAK_LOCAL_FAIL", row)
    print("leak_local_mesh_profile", dict(sorted(summary["leak_local_mesh_profile"].items())))
    for row in summary["leak_local_two_leak"]:
        print("leak_local_two_leak", row)
    print("leak_local_qirr", dict(sorted(summary["leak_local_qirr"].items())))
    print("sibling_mesh_profile", dict(sorted(summary["sibling_mesh_profile"].items())))
    for row in summary["sibling_witnesses"]:
        print("sibling_witness", row)
    for row in summary["negative_surplus_witnesses"]:
        print("negative_surplus_witness", row)
    print("leak_order_sizes", dict(sorted(summary["leak_order_sizes"].items())))
    print("negative_surplus_profile", dict(sorted(summary["negative_surplus_profile"].items())))
    print("radeq_leak_mesh_profile", dict(sorted(summary["radeq_leak_mesh_profile"].items())))
    print("anchor_middle_profile", dict(sorted(summary["anchor_middle_profile"].items(), key=str)))
    print("radeq_top_orbit_profile", dict(sorted(summary["radeq_top_orbit_profile"].items(), key=str)))
    print("tau_shift_profile", dict(sorted(summary["tau_shift_profile"].items(), key=str)))
    for row in summary["radeq_column_witnesses"]:
        print("radeq_column_witness", row)
    for row in summary["boundary_leak_orbits"]:
        print("boundary_leak_orbit", row)
    print("leak_local_witness_profile")
    for profile, count in summary["leak_local_witness_profile"].most_common():
        print(count, profile)
    for row in summary["leak_failures"][:40]:
        print("LEAK_FAIL", row)
    print("collision_witnesses", len(summary["collision_witnesses"]))
    for row in summary["collision_witnesses"][:40]:
        print("COLLISION_WITNESS", row)
    print("collision_profile")
    for profile, count in summary["collision_profile"].most_common():
        print(count, profile)
    print(
        "collision_count_profile",
        dict(sorted(summary["collision_count_profile"].items())),
    )
    print("far_probe_profile")
    for profile, count in summary["far_probe_profile"].most_common():
        print(count, profile)
    print("far_probe_failures", len(summary["far_probe_failures"]))
    for row in summary["far_probe_failures"][:40]:
        print("FAR_PROBE_FAIL", row)
    print("spawn_block_exceptions", len(summary["spawn_block_exceptions"]))
    for row in summary["spawn_block_exceptions"][:40]:
        print("SPAWN_BLOCK_EXCEPTION", row)
    print("orbit_end_profile")
    for profile, count in summary["orbit_end_profile"].most_common():
        print(count, profile)
    print("orbit_end_failures", len(summary["orbit_end_failures"]))
    for row in summary["orbit_end_failures"][:40]:
        print("ORBIT_END_FAIL", row)
    print(
        "orbit_end_privacy_failures",
        summary["orbit_end_privacy_failures"][:20],
    )
    print(
        "spawn_cross_collision_profile",
        dict(sorted(summary["spawn_cross_collision_profile"].items())),
    )
    print("column_defect_profile")
    for profile, count in summary["column_defect_profile"].most_common():
        print(count, profile)
    print("spawn_profile")
    for profile, count in summary["spawn_profile"].most_common():
        print(count, profile)
    print("spawn_failures", len(summary["spawn_failures"]))
    for failure in summary["spawn_failures"][:40]:
        print("SPAWN_FAIL", failure)
    print(
        "spawn_privacy_profile",
        dict(sorted(summary["spawn_privacy_profile"].items())),
    )
    print(
        "spawn_privacy_failures",
        len(summary["spawn_privacy_failures"]),
    )
    for failure in summary["spawn_privacy_failures"][:40]:
        print("SPAWN_PRIVACY_FAIL", failure)
    print("spawn_count_profile")
    for profile, count in summary["spawn_count_profile"].most_common():
        print(count, profile)
    print(
        "joint_flat_slack_profile",
        dict(sorted(summary["joint_flat_slack_profile"].items())),
    )
    print(
        "joint_flat_tight_witnesses",
        len(summary["joint_flat_tight_witnesses"]),
    )
    for witness in summary["joint_flat_tight_witnesses"][:60]:
        print("JOINT_FLAT_TIGHT", witness)
    print(
        "joint_mesh_slack_profile",
        dict(sorted(summary["joint_mesh_slack_profile"].items())),
    )
    print(
        "joint_mesh_tight_witnesses",
        len(summary["joint_mesh_tight_witnesses"]),
    )
    for witness in summary["joint_mesh_tight_witnesses"][:60]:
        print("JOINT_MESH_TIGHT", witness)
    print(
        "ownership_finite_profile",
        dict(sorted(summary["ownership_finite_profile"].items())),
    )
    print(
        "ownership_cyclic_profile",
        dict(sorted(summary["ownership_cyclic_profile"].items())),
    )
    print("ownership_zero_orbits", len(summary["ownership_zero_orbits"]))
    for failure in summary["ownership_zero_orbits"][:40]:
        print("OWNERSHIP_ZERO_ORBIT", failure)
    print("ownership_orbit_reach_profile")
    for profile, count in summary["ownership_orbit_reach_profile"].most_common():
        print(count, profile)
    print("ownership_mesh_reach_profile")
    for profile, count in summary["ownership_mesh_reach_profile"].most_common():
        print(count, profile)
    print(
        "ownership_mesh_reach_failures",
        len(summary["ownership_mesh_reach_failures"]),
    )
    for failure in summary["ownership_mesh_reach_failures"][:40]:
        print("OWNERSHIP_MESH_REACH_FAIL", failure)
    print(
        "finite_flat_count_profile",
        dict(sorted(summary["finite_flat_count_profile"].items())),
    )
    print(
        "finite_flat_mesh_marginal",
        dict(sorted(summary["finite_flat_mesh_marginal"].items())),
    )
    print(
        "finite_flat_mesh_marginal_failures",
        len(summary["finite_flat_mesh_marginal_failures"]),
    )
    for failure in summary["finite_flat_mesh_marginal_failures"][:40]:
        print("FINITE_FLAT_MESH_MARGINAL_FAIL", failure)
    print(
        "finite_flat_mesh_family_slack",
        dict(sorted(summary["finite_flat_mesh_family_slack"].items())),
    )
    print(
        "finite_flat_mesh_family_failures",
        len(summary["finite_flat_mesh_family_failures"]),
    )
    for failure in summary["finite_flat_mesh_family_failures"][:40]:
        print("FINITE_FLAT_MESH_FAMILY_FAIL", failure)
    print("finite_flat_skipped", len(summary["finite_flat_skipped"]))
    print(
        "finite_mesh_total_slack",
        dict(sorted(summary["finite_mesh_total_slack"].items())),
    )
    print("finite_mesh_equality_profile")
    for profile, count in summary["finite_mesh_equality_profile"].most_common():
        print(count, profile)
    print(
        "finite_mesh_total_failures",
        len(summary["finite_mesh_total_failures"]),
    )
    for failure in summary["finite_mesh_total_failures"][:40]:
        print("FINITE_MESH_TOTAL_FAIL", failure)
    print(
        "finite_mesh_overlap_excess",
        dict(sorted(summary["finite_mesh_overlap_excess"].items())),
    )
    print(
        "finite_mesh_overlap_failures",
        len(summary["finite_mesh_overlap_failures"]),
    )
    for failure in summary["finite_mesh_overlap_failures"][:40]:
        print("FINITE_MESH_OVERLAP_FAIL", failure)
    print("terminal_incidence_failures", len(summary["terminal_incidence_failures"]))
    for failure in summary["terminal_incidence_failures"][:40]:
        print("TERMINAL_INCIDENCE_FAIL", failure)
    print(
        "terminal_incidence_reserve_failures",
        len(summary["terminal_incidence_reserve_failures"]),
    )
    for failure in summary["terminal_incidence_reserve_failures"][:40]:
        print("TERMINAL_INCIDENCE_RESERVE_FAIL", failure)
    print(
        "terminal_incidence_state_reserve_failures",
        len(summary["terminal_incidence_state_reserve_failures"]),
    )
    for name in summary["terminal_incidence_state_reserve_failures"][:40]:
        print("TERMINAL_INCIDENCE_STATE_RESERVE_FAIL", name)
    print(
        "terminal_incidence_demand_degree",
        dict(sorted(summary["terminal_incidence_demand_degree"].items())),
    )
    print(
        "terminal_incidence_resource_degree",
        dict(sorted(summary["terminal_incidence_resource_degree"].items())),
    )
    print(
        "terminal_lag_base_profile",
        dict(sorted(summary["terminal_lag_base_profile"].items())),
    )
    print(
        "terminal_lag_reserve_profile",
        dict(sorted(summary["terminal_lag_reserve_profile"].items())),
    )
    for example in summary["terminal_lag_examples"][:40]:
        print("TERMINAL_LAG_EXAMPLE", example)
    print(
        "terminal_incidence_peel_profile",
        dict(sorted(summary["terminal_incidence_peel_profile"].items())),
    )
    print(
        "terminal_incidence_peel_failures",
        len(summary["terminal_incidence_peel_failures"]),
    )
    for failure in summary["terminal_incidence_peel_failures"][:20]:
        print("TERMINAL_INCIDENCE_PEEL_FAIL", failure)
    print(
        "terminal_incidence_peel_reserve_failures",
        len(summary["terminal_incidence_peel_reserve_failures"]),
    )
    for failure in summary["terminal_incidence_peel_reserve_failures"][:20]:
        print("TERMINAL_INCIDENCE_PEEL_RESERVE_FAIL", failure)
    print("terminal_boundary_failures", len(summary["terminal_boundary_failures"]))
    for failure in summary["terminal_boundary_failures"][:20]:
        print("TERMINAL_BOUNDARY_FAIL", failure)
    print(
        "terminal_mesh_after_boundary_failures",
        len(summary["terminal_mesh_after_boundary_failures"]),
    )
    for failure in summary["terminal_mesh_after_boundary_failures"][:20]:
        print("TERMINAL_MESH_AFTER_BOUNDARY_FAIL", failure)
    print(
        "terminal_mesh_after_boundary_state_reserve_failures",
        len(summary["terminal_mesh_after_boundary_state_reserve_failures"]),
    )
    for name in summary["terminal_mesh_after_boundary_state_reserve_failures"][:20]:
        print("TERMINAL_MESH_AFTER_BOUNDARY_STATE_RESERVE_FAIL", name)
    print("terminal_closure_profile")
    for profile, count in summary["terminal_closure_profile"].most_common():
        print(count, profile)
    for example in summary["terminal_tight_closure_examples"]:
        print("TERMINAL_TIGHT_CLOSURE", example)
    print("mesh_nonlocal_cover_profile", dict(sorted(summary["mesh_nonlocal_cover_profile"].items())))
    print("failures", len(summary["failures"]))
    for failure in summary["failures"][:20]:
        print("FAIL", failure)
    print("top_profiles")
    for profile, count in summary["profile"].most_common(40):
        print(count, profile)

    if "--output" in sys.argv:
        output_index = sys.argv.index("--output")
        output_path = Path(sys.argv[output_index + 1])

        def profile_rows(counter):
            return [
                {
                    "count": count,
                    "profile": (
                        list(profile)
                        if isinstance(profile, (tuple, list))
                        else profile
                    ),
                }
                for profile, count in sorted(counter.items(), key=lambda item: repr(item[0]))
            ]

        payload = {
            "schema": 1,
            "description": (
                "Factor-order escape-path matching into one-mesh leaves, "
                "including the two-copy strict reserve at every three-mesh."
            ),
            "conventions": {
                "field": "GF(2)",
                "module_side": "right",
                "path_composition": "left-to-right",
                "knitting": "uncapped",
                "qpa_python_package": qpa_package_version(),
            },
            "terminal_state_count": sum(summary["leaf_endpoint_profile"].values()),
            "joint_endpoint_failures": [
                failure["name"] for failure in summary["joint_endpoint_failures"]
            ],
            "leaf_endpoint_failures": [
                failure["name"] for failure in summary["leaf_endpoint_failures"]
            ],
            "reserve_endpoint_failures": [
                failure["name"] for failure in summary["reserve_endpoint_failures"]
            ],
            "leaf_endpoint_profile": profile_rows(summary["leaf_endpoint_profile"]),
            "reserve_endpoint_profile": profile_rows(summary["reserve_endpoint_profile"]),
            "two_colour_probe": {
                "leaf_failures": summary["two_colour_leaf_failures"],
                "leaf_profile": profile_rows(summary["two_colour_leaf_profile"]),
                "signature_failure_count": len(
                    summary["two_colour_signature_failures"]
                ),
                "signature_failures": summary["two_colour_signature_failures"],
                "recolouring_profile": profile_rows(
                    summary["two_colour_recolouring_profile"]
                ),
                "recolouring_failures": summary[
                    "two_colour_recolouring_failures"
                ],
            },
            "polarity_probe": {
                "base_failures": summary["polarity_base_failures"],
                "matching_profile": profile_rows(
                    summary["polarity_matching_profile"]
                ),
                "reserve_profile": profile_rows(
                    summary["polarity_reserve_profile"]
                ),
                "one_sided_reserve_failures": summary[
                    "polarity_one_sided_reserve_failures"
                ],
                "simultaneous_reserve_failures": summary[
                    "polarity_reserve_failures"
                ],
            },
        }
        if "--spawn-probe" in sys.argv:
            payload["spawn_probe"] = {
                "profile": profile_rows(summary["spawn_profile"]),
                "failure_count": len(summary["spawn_failures"]),
                "failures": summary["spawn_failures"],
                "privacy_profile": profile_rows(
                    summary["spawn_privacy_profile"]
                ),
                "privacy_failure_count": len(
                    summary["spawn_privacy_failures"]
                ),
                "count_profile": profile_rows(summary["spawn_count_profile"]),
                "block_exception_count": len(
                    summary["spawn_block_exceptions"]
                ),
                "block_exceptions": summary["spawn_block_exceptions"],
                "orbit_end_profile": profile_rows(
                    summary["orbit_end_profile"]
                ),
                "orbit_end_failure_count": len(summary["orbit_end_failures"]),
                "orbit_end_privacy_failures": summary[
                    "orbit_end_privacy_failures"
                ],
                "cross_collision_profile": profile_rows(
                    summary["spawn_cross_collision_profile"]
                ),
            }
        if "--joint-slack-probe" in sys.argv:
            payload["joint_slack_probe"] = {
                "flat_slack_profile": profile_rows(
                    summary["joint_flat_slack_profile"]
                ),
                "flat_tight_witnesses": summary["joint_flat_tight_witnesses"],
                "mesh_slack_profile": profile_rows(
                    summary["joint_mesh_slack_profile"]
                ),
                "mesh_tight_witnesses": summary["joint_mesh_tight_witnesses"],
            }
        if "--column-defect-probe" in sys.argv:
            payload["column_defect_profile"] = profile_rows(
                summary["column_defect_profile"]
            )
        if "--ownership-probe" in sys.argv:
            payload["ownership_probe"] = {
                "finite_profile": profile_rows(
                    summary["ownership_finite_profile"]
                ),
                "cyclic_profile": profile_rows(
                    summary["ownership_cyclic_profile"]
                ),
                "zero_orbit_count": len(summary["ownership_zero_orbits"]),
                "orbit_reach_profile": profile_rows(
                    summary["ownership_orbit_reach_profile"]
                ),
                "mesh_reach_profile": profile_rows(
                    summary["ownership_mesh_reach_profile"]
                ),
            }
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
