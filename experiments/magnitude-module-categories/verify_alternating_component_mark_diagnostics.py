#!/usr/bin/env python3
"""Verify the alternating mono/epi path-component Hall graph.

The verifier constructs the exact opposed-port path decomposition, pairs its
mono and epi paths at their sources and ordinary termini, tests its Hall
matching, and retains the refuted two-mark shortcut as a regression.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import importlib.util
from itertools import permutations
import json
from pathlib import Path
import sys

import qpa


ROOT = Path(__file__).resolve().parents[2]
SOURCE = (
    ROOT
    / "experiments/magnitude-module-categories/verify_tau_orbit_branch_balance_diagnostics.py"
)


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


source = load("alternating_path_source", SOURCE)


def occurrence_nodes(state):
    cursors = Counter()
    nodes = []
    for left, right in state.arrows:
        occurrence = cursors[(left, right)]
        cursors[(left, right)] += 1
        nodes.append(("arrow", left, right, occurrence))
    return nodes


def opposed_matchings(left, right, left_port_position, right_port_position):
    """Yield matchings saturating ``left`` using distinct-index ports."""
    for targets in permutations(right, len(left)):
        if all(
            source[left_port_position] != target[right_port_position]
            for source, target in zip(left, targets, strict=True)
        ):
            yield tuple(zip(left, targets, strict=True))


def three_mesh_matchings(upper, incoming, selected_kinds):
    upper_mono = [node for node in upper if selected_kinds[node] == "mono"]
    lower_mono = [node for node in incoming if selected_kinds[node] == "mono"]
    lower_epi = [node for node in incoming if selected_kinds[node] == "epi"]
    upper_epi = [node for node in upper if selected_kinds[node] == "epi"]
    for mono_matching in opposed_matchings(upper_mono, lower_mono, 2, 1):
        matched_lower = {right for _left, right in mono_matching}
        unmatched_mono = [node for node in lower_mono if node not in matched_lower]
        for epi_matching in opposed_matchings(lower_epi, upper_epi, 1, 2):
            matched_upper = {right for _left, right in epi_matching}
            unmatched_epi = [node for node in upper_epi if node not in matched_upper]
            assert len(unmatched_mono) == len(unmatched_epi)
            if (
                len(unmatched_mono) != 1
                or unmatched_mono[0][1] != unmatched_epi[0][2]
            ):
                return mono_matching, epi_matching
    raise AssertionError((upper, incoming))


def path_decomposition(state, records, kind):
    assert kind in {"mono", "epi"}
    active = source.active_records(state, records)
    nodes = occurrence_nodes(state)
    node_set = set(nodes)
    kinds = {}
    for node in nodes:
        _tag, left, right, occurrence = node
        kinds[node] = active[(left, right)][occurrence]["kind"]
    selected = {node for node in nodes if kinds[node] == kind}
    edges = []
    unmatched = defaultdict(list)
    monochromatic_passages = defaultdict(list)
    three_mesh_passages = defaultdict(list)
    source_nodes = {}

    for target, tau_target in state.tau:
        incoming = sorted((node for node in nodes if node[2] == target), key=repr)
        upper = [("arrow", tau_target, node[1], node[3]) for node in incoming]
        assert all(node in node_set for node in upper)
        alpha = len(incoming)
        if alpha == 1:
            if kind == "mono":
                assert upper[0] in selected
                source_nodes[target] = upper[0]
            else:
                assert incoming[0] in selected
                source_nodes[target] = incoming[0]
        elif alpha == 2:
            for index in range(2):
                pair = (upper[index], incoming[1 - index])
                if pair[0] in selected and pair[1] in selected:
                    edges.append(pair)
        elif alpha == 3:
            upper_selected = [node for node in upper if node in selected]
            lower_selected = [node for node in incoming if node in selected]
            mono_matching, epi_matching = three_mesh_matchings(upper, incoming, kinds)
            if kind == "mono":
                matching = mono_matching
                matched_lower = {right for _left, right in matching}
                unmatched[target].extend(
                    node for node in lower_selected if node not in matched_lower
                )
                if len(upper_selected) == len(lower_selected) == 3:
                    monochromatic_passages[target].extend(matching)
            else:
                matching = epi_matching
                matched_upper = {right for _left, right in matching}
                unmatched[target].extend(
                    node for node in upper_selected if node not in matched_upper
                )
                if len(upper_selected) == len(lower_selected) == 3:
                    monochromatic_passages[target].extend(matching)
            edges.extend(matching)
            three_mesh_passages[target].extend(matching)

    adjacency = defaultdict(set)
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    assert all(len(neighbors) <= 2 for neighbors in adjacency.values())
    component_of = {}
    components = []
    unseen = set(selected)
    while unseen:
        seed = unseen.pop()
        component = {seed}
        pending = [seed]
        while pending:
            node = pending.pop()
            for other in adjacency[node]:
                if other not in component:
                    component.add(other)
                    unseen.discard(other)
                    pending.append(other)
        number = len(components)
        component_of.update((node, (kind, number)) for node in component)
        components.append(component)

    return {
        "component_of": component_of,
        "components": components,
        "edges": edges,
        "unmatched": unmatched,
        "monochromatic_passages": monochromatic_passages,
        "three_mesh_passages": three_mesh_passages,
        "source_nodes": source_nodes,
    }


def fixed_charge_anchor_profile(state, records, types):
    """Profile two-mesh components carrying one fixed kernel/cokernel charge."""
    active = source.active_records(state, records)
    nodes = occurrence_nodes(state)
    node_set = set(nodes)
    tau = dict(state.tau)
    inverse_tau = {source_index: target for target, source_index in state.tau}
    data = {}
    anchors = {"mono": {}, "epi": {}}

    for kind in ("mono", "epi"):
        charge = {
            node: active[(node[1], node[2])][node[3]]["charge"]
            for node in nodes
            if active[(node[1], node[2])][node[3]]["kind"] == kind
        }
        adjacency = defaultdict(set)
        for target, tau_target in state.tau:
            incoming = sorted(
                (node for node in nodes if node[2] == target), key=repr
            )
            if len(incoming) != 2:
                continue
            upper = [
                ("arrow", tau_target, node[1], node[3]) for node in incoming
            ]
            assert all(node in node_set for node in upper)
            for index in range(2):
                left, right = upper[index], incoming[1 - index]
                if left in charge and right in charge:
                    assert charge[left] == charge[right]
                    adjacency[left].add(right)
                    adjacency[right].add(left)

        component_of = {}
        components = []
        unseen = set(charge)
        while unseen:
            seed = unseen.pop()
            component = {seed}
            pending = [seed]
            while pending:
                node = pending.pop()
                for other in adjacency[node]:
                    if other not in component:
                        component.add(other)
                        unseen.discard(other)
                        pending.append(other)
            number = len(components)
            components.append(component)
            component_of.update((node, number) for node in component)

        components_by_charge = defaultdict(set)
        for node, number in component_of.items():
            components_by_charge[charge[node]].add(number)
        data[kind] = {
            "charge": charge,
            "component_of": component_of,
            "components": components,
            "component_count_profile": Counter(
                len(component_numbers)
                for component_numbers in components_by_charge.values()
            ),
        }

    for target, tau_target in state.tau:
        incoming = sorted((node for node in nodes if node[2] == target), key=repr)
        if len(incoming) != 1:
            continue
        upper = ("arrow", tau_target, incoming[0][1], incoming[0][3])
        for kind, node in (("mono", upper), ("epi", incoming[0])):
            label = data[kind]["charge"][node]
            assert label not in anchors[kind]
            anchors[kind][label] = node

    relations = {"mono_33_lower": Counter(), "epi_00_upper": Counter()}
    for target, tau_target in state.tau:
        incoming = sorted((node for node in nodes if node[2] == target), key=repr)
        if types[target] == (3, 3, 3):
            for node in incoming:
                label = data["mono"]["charge"][node]
                anchor = anchors["mono"].get(label)
                relation = "missing" if anchor is None else (
                    "same_component"
                    if data["mono"]["component_of"][node]
                    == data["mono"]["component_of"][anchor]
                    else "different_component"
                )
                relations["mono_33_lower"][relation] += 1
        if types[target] == (3, 0, 0):
            upper = [
                ("arrow", tau_target, node[1], node[3]) for node in incoming
            ]
            for node in upper:
                label = data["epi"]["charge"][node]
                anchor = anchors["epi"].get(label)
                relation = "missing" if anchor is None else (
                    "same_component"
                    if data["epi"]["component_of"][node]
                    == data["epi"]["component_of"][anchor]
                    else "different_component"
                )
                relations["epi_00_upper"][relation] += 1

    endpoint_pairs = {"mono": Counter(), "epi": Counter()}
    critical_endpoints = {"mono_33_upper": Counter(), "epi_00_lower": Counter()}
    nonanchor_finite_sink_polarity = {"mono": Counter(), "epi": Counter()}
    for kind in ("mono", "epi"):
        for component in data[kind]["components"]:
            sources = []
            sinks = []
            for node in component:
                upper_mesh = inverse_tau.get(node[1])
                lower_mesh = node[2] if node[2] in types else None
                if kind == "mono":
                    if upper_mesh is None:
                        sources.append("injective_boundary")
                    elif types[upper_mesh][0] == 1:
                        sources.append("anchor")
                    elif types[upper_mesh][0] == 3:
                        _alpha, p_value, q_value = types[upper_mesh]
                        sources.append(f"upper_{p_value}{q_value}")

                    if lower_mesh is None:
                        assert node[2] not in tau
                        sinks.append("projective_boundary")
                    elif types[lower_mesh][0] == 3:
                        _alpha, p_value, q_value = types[lower_mesh]
                        sinks.append(f"lower_{p_value}{q_value}")
                else:
                    if lower_mesh is None:
                        sources.append("projective_boundary")
                    elif types[lower_mesh][0] == 1:
                        sources.append("anchor")
                    elif types[lower_mesh][0] == 3:
                        _alpha, p_value, q_value = types[lower_mesh]
                        sources.append(f"lower_{p_value}{q_value}")

                    if upper_mesh is None:
                        sinks.append("injective_boundary")
                    elif types[upper_mesh][0] == 3:
                        _alpha, p_value, q_value = types[upper_mesh]
                        sinks.append(f"upper_{p_value}{q_value}")
            assert len(sources) == len(sinks) == 1, (
                kind,
                sources,
                sinks,
                component,
            )
            source_endpoint, sink_endpoint = sources[0], sinks[0]
            endpoint_pairs[kind][f"{source_endpoint}->{sink_endpoint}"] += 1
            if kind == "mono" and source_endpoint == "upper_33":
                critical_endpoints["mono_33_upper"][sink_endpoint] += 1
            if kind == "epi" and source_endpoint == "lower_00":
                critical_endpoints["epi_00_lower"][sink_endpoint] += 1
            if kind == "mono" and source_endpoint.startswith("upper_"):
                if sink_endpoint.startswith("lower_"):
                    nonanchor_finite_sink_polarity[kind][sink_endpoint[-2]] += 1
            if kind == "epi" and source_endpoint.startswith("lower_"):
                if sink_endpoint.startswith("upper_"):
                    nonanchor_finite_sink_polarity[kind][sink_endpoint[-1]] += 1

    return {
        "mono_charge_component_count_profile": data["mono"][
            "component_count_profile"
        ],
        "epi_charge_component_count_profile": data["epi"][
            "component_count_profile"
        ],
        "mono_33_lower_anchor_relation_profile": relations["mono_33_lower"],
        "epi_00_upper_anchor_relation_profile": relations["epi_00_upper"],
        "mono_fixed_charge_endpoint_pair_profile": endpoint_pairs["mono"],
        "epi_fixed_charge_endpoint_pair_profile": endpoint_pairs["epi"],
        "mono_33_upper_fixed_charge_endpoint_profile": critical_endpoints[
            "mono_33_upper"
        ],
        "epi_00_lower_fixed_charge_endpoint_profile": critical_endpoints[
            "epi_00_lower"
        ],
        "mono_nonanchor_finite_sink_p_profile": nonanchor_finite_sink_polarity[
            "mono"
        ],
        "epi_nonanchor_finite_sink_q_profile": nonanchor_finite_sink_polarity[
            "epi"
        ],
    }


def monochromatic_path_extremality(decomposition, types):
    """Profile the three-mesh word and endpoint of each marked colour path."""
    three_mesh_count = Counter(
        decomposition["component_of"][left]
        for passages in decomposition["three_mesh_passages"].values()
        for left, _right in passages
    )
    unmatched_endpoint = {}
    for target, nodes in decomposition["unmatched"].items():
        _alpha, p_value, q_value = types[target]
        for node in nodes:
            component = decomposition["component_of"][node]
            assert component not in unmatched_endpoint
            unmatched_endpoint[component] = f"unmatched_{p_value}{q_value}"

    passage_counts = Counter()
    endpoint_counts = Counter()
    for passages in decomposition["monochromatic_passages"].values():
        for left, _right in passages:
            component = decomposition["component_of"][left]
            passage_counts[three_mesh_count[component]] += 1
            endpoint_counts[unmatched_endpoint.get(component, "boundary")] += 1
    return passage_counts, endpoint_counts


def graph_components(vertices, edges):
    adjacency = defaultdict(list)
    for left, right in edges:
        adjacency[left].append(right)
        adjacency[right].append(left)
    component_of = {}
    components = []
    unseen = set(vertices)
    while unseen:
        seed = unseen.pop()
        component = {seed}
        pending = [seed]
        while pending:
            vertex = pending.pop()
            for other in adjacency[vertex]:
                if other not in component:
                    component.add(other)
                    unseen.discard(other)
                    pending.append(other)
        number = len(components)
        component_of.update((vertex, number) for vertex in component)
        components.append(component)
    return adjacency, component_of, components


def maximum_matching(edges):
    right_to_left = {}

    def augment(left, seen):
        for right in sorted(edges[left]):
            if right in seen:
                continue
            seen.add(right)
            incumbent = right_to_left.get(right)
            if incumbent is None or augment(incumbent, seen):
                right_to_left[right] = left
                return True
        return False

    return sum(augment(left, set()) for left in edges)


def alternating_profile(state, records):
    assert not [pair for pair, count in Counter(state.arrows).items() if count != 1]
    mono = path_decomposition(state, records, "mono")
    epi = path_decomposition(state, records, "epi")
    vertices = {
        (kind, number)
        for kind, graph in (("mono", mono), ("epi", epi))
        for number in range(len(graph["components"]))
    }
    edges = []

    one_meshes = set(mono["source_nodes"]) | set(epi["source_nodes"])
    assert set(mono["source_nodes"]) == set(epi["source_nodes"])
    assert len(mono["components"]) == len(one_meshes), (
        "mono components",
        len(mono["components"]),
        len(one_meshes),
    )
    assert len(epi["components"]) == len(one_meshes), (
        "epi components",
        len(epi["components"]),
        len(one_meshes),
    )
    for target in one_meshes:
        edges.append(
            (
                mono["component_of"][mono["source_nodes"][target]],
                epi["component_of"][epi["source_nodes"][target]],
            )
        )

    for cyclic, orbit in source.source.incidence.arrow_orbits(state):
        if cyclic:
            continue
        first = ("arrow", orbit[0][0], orbit[0][1], 0)
        last = ("arrow", orbit[-1][0], orbit[-1][1], 0)
        edges.append((epi["component_of"][first], mono["component_of"][last]))

    types = source.mesh_types(state, records)
    fixed_charge_profile = fixed_charge_anchor_profile(state, records, types)
    reserve = 0
    for target, (alpha, p_value, q_value) in types.items():
        if alpha != 3 or p_value == q_value:
            continue
        d_value = q_value - p_value
        assert d_value >= 1
        mono_nodes = mono["unmatched"][target]
        epi_nodes = epi["unmatched"][target]
        assert len(mono_nodes) == len(epi_nodes) == d_value
        ordinary_pair = next(
            (mono_node, epi_node)
            for mono_node in mono_nodes
            for epi_node in epi_nodes
            if mono_node[1] != epi_node[2]
        )
        edges.append(
            (
                mono["component_of"][ordinary_pair[0]],
                epi["component_of"][ordinary_pair[1]],
            )
        )
        reserve += d_value - 1

    adjacency, alternating_component_of, alternating_components = graph_components(
        vertices, edges
    )
    assert all(len(neighbors) <= 2 for neighbors in adjacency.values())
    open_components = {
        number
        for number, component in enumerate(alternating_components)
        if sum(len(adjacency[vertex]) == 1 for vertex in component) == 2
    }
    cycle_components = {
        number
        for number, component in enumerate(alternating_components)
        if all(len(adjacency[vertex]) == 2 for vertex in component)
    }
    assert len(open_components) == reserve, (
        len(open_components),
        reserve,
        Counter(len(adjacency[vertex]) for vertex in vertices),
        [(number, len(component)) for number, component in enumerate(alternating_components)],
    )
    assert len(open_components) + len(cycle_components) == len(alternating_components)

    demand_edges = {}
    demand_passages = {}
    for target, passages in mono["monochromatic_passages"].items():
        demand = ("33", target)
        demand_passages[demand] = [
            alternating_component_of[mono["component_of"][left]]
            for left, _right in passages
            if alternating_component_of[mono["component_of"][left]]
            in open_components
        ]
        demand_edges[demand] = set(demand_passages[demand])
    for target, passages in epi["monochromatic_passages"].items():
        demand = ("00", target)
        demand_passages[demand] = [
            alternating_component_of[epi["component_of"][left]]
            for left, _right in passages
            if alternating_component_of[epi["component_of"][left]]
            in open_components
        ]
        demand_edges[demand] = set(demand_passages[demand])
    matching = maximum_matching(demand_edges)
    mono_extremality = monochromatic_path_extremality(mono, types)
    epi_extremality = monochromatic_path_extremality(epi, types)
    resource_loads = Counter(
        resource for neighbors in demand_edges.values() for resource in neighbors
    )
    demands_by_resource = defaultdict(set)
    for demand, resources in demand_edges.items():
        for resource in resources:
            demands_by_resource[resource].add(demand)
    same_colour_collisions = {
        resource: sorted(demands, key=repr)
        for resource, demands in demands_by_resource.items()
        if any(
            sum(candidate[0] == colour for candidate in demands) > 1
            for colour in {candidate[0] for candidate in demands}
        )
    }
    nonprivate_degree_one_demands = {
        demand: {
            "resource": next(iter(resources)),
            "neighbors": sorted(
                demands_by_resource[next(iter(resources))], key=repr
            ),
        }
        for demand, resources in demand_edges.items()
        if len(resources) == 1
        and len(demands_by_resource[next(iter(resources))]) != 1
    }
    passage_loads = Counter(
        resource for passages in demand_passages.values() for resource in passages
    )
    incidence_adjacency = defaultdict(set)
    for demand, resources in demand_edges.items():
        left = ("demand", demand)
        for resource in resources:
            right = ("resource", resource)
            incidence_adjacency[left].add(right)
            incidence_adjacency[right].add(left)
    unseen = set(incidence_adjacency)
    incidence_components = []
    while unseen:
        seed = unseen.pop()
        component = {seed}
        pending = [seed]
        while pending:
            node = pending.pop()
            for other in incidence_adjacency[node]:
                if other not in component:
                    component.add(other)
                    unseen.discard(other)
                    pending.append(other)
        left_size = sum(node[0] == "demand" for node in component)
        right_size = len(component) - left_size
        edge_count = sum(
            len(incidence_adjacency[node])
            for node in component
            if node[0] == "demand"
        )
        incidence_components.append(
            {
                "left": left_size,
                "right": right_size,
                "edges": edge_count,
                "cycle_rank": edge_count - len(component) + 1,
                "slack": right_size - left_size,
            }
        )
    return {
        "reserve": reserve,
        "demands": len(demand_edges),
        "matching": matching,
        "minimum_degree": min(map(len, demand_edges.values()), default=None),
        "minimum_open_passages": min(
            map(len, demand_passages.values()), default=None
        ),
        "maximum_open_passage_load": max(passage_loads.values(), default=None),
        "maximum_resource_degree": max(resource_loads.values(), default=None),
        "marked_resource_degree_counts": Counter(resource_loads.values()),
        "demand_degree_counts": Counter(map(len, demand_edges.values())),
        "degree_one_neighbor_resource_degree_counts": Counter(
            len(demands_by_resource[next(iter(resources))])
            for resources in demand_edges.values()
            if len(resources) == 1
        ),
        "same_colour_collisions": same_colour_collisions,
        "nonprivate_degree_one_demands": nonprivate_degree_one_demands,
        "maximum_cycle_rank": max(
            (component["cycle_rank"] for component in incidence_components),
            default=None,
        ),
        "minimum_component_slack": min(
            (component["slack"] for component in incidence_components),
            default=None,
        ),
        "mono_monochromatic_path_three_mesh_counts": mono_extremality[0],
        "mono_monochromatic_path_endpoint_counts": mono_extremality[1],
        "epi_monochromatic_path_three_mesh_counts": epi_extremality[0],
        "epi_monochromatic_path_endpoint_counts": epi_extremality[1],
        **fixed_charge_profile,
        "demand_edges": demand_edges,
        "demand_passages": demand_passages,
        "open_components": open_components,
        "alternating_components": alternating_components,
        "alternating_edges": edges,
        "alternating_component_of": alternating_component_of,
        "mono": mono,
        "epi": epi,
    }


def oriented_dynkin_algebra(edges, orientation_mask):
    arrows = [
        (str(left), str(right), f"a{number}")
        if (orientation_mask >> number) & 1 == 0
        else (str(right), str(left), f"a{number}")
        for number, (left, right) in enumerate(edges)
    ]
    vertices = sorted({vertex for edge in edges for vertex in edge})
    quiver = qpa.Quiver([str(index) for index in vertices], arrows)
    return qpa.PathAlgebra(qpa.Field.prime(2), quiver)


def analyze_algebra(name, algebra, starting_maps, corpus_name, totals, failures):
    modules, lengths, _vectors, initial = source.source.incidence.terminal.initial_state(
        algebra, starting_maps=starting_maps
    )
    records = source.source.incidence.map_records(modules)
    totals[("algebras", corpus_name)] += 1
    for terminal_number, state in enumerate(
        source.source.incidence.terminal_states(initial, lengths)
    ):
        profile = alternating_profile(state, records)
        totals[("states", corpus_name)] += 1
        totals["states"] += 1
        totals["reserve"] += profile["reserve"]
        totals["demands"] += profile["demands"]
        totals[("minimum_degree", profile["minimum_degree"])] += 1
        totals[("minimum_open_passages", profile["minimum_open_passages"])] += 1
        totals[("maximum_open_passage_load", profile["maximum_open_passage_load"])] += 1
        totals[("maximum_resource_degree", profile["maximum_resource_degree"])] += 1
        for degree, count in profile["marked_resource_degree_counts"].items():
            totals[("marked_resource_degree", degree)] += count
        for degree, count in profile["demand_degree_counts"].items():
            totals[("demand_degree", degree)] += count
        for degree, count in profile[
            "degree_one_neighbor_resource_degree_counts"
        ].items():
            totals[("degree_one_neighbor_resource_degree", degree)] += count
        for kind in ("mono", "epi"):
            for count, multiplicity in profile[
                f"{kind}_monochromatic_path_three_mesh_counts"
            ].items():
                totals[(f"{kind}_monochromatic_path_three_mesh_count", count)] += (
                    multiplicity
                )
            for endpoint, multiplicity in profile[
                f"{kind}_monochromatic_path_endpoint_counts"
            ].items():
                totals[(f"{kind}_monochromatic_path_endpoint", endpoint)] += (
                    multiplicity
                )
            for count, multiplicity in profile[
                f"{kind}_charge_component_count_profile"
            ].items():
                totals[(f"{kind}_charge_component_count", count)] += multiplicity
        for key in ("mono_33_lower", "epi_00_upper"):
            for relation, multiplicity in profile[
                f"{key}_anchor_relation_profile"
            ].items():
                totals[(f"{key}_anchor_relation", relation)] += multiplicity
                if relation != "same_component":
                    failures.append(
                        {
                            "name": name,
                            "terminal_state": terminal_number,
                            "kind": "anchor_component",
                            "colour_endpoint": key,
                            "relation": relation,
                        }
                    )
        for key in (
            "mono_fixed_charge_endpoint_pair",
            "epi_fixed_charge_endpoint_pair",
            "mono_33_upper_fixed_charge_endpoint",
            "epi_00_lower_fixed_charge_endpoint",
            "mono_nonanchor_finite_sink_p",
            "epi_nonanchor_finite_sink_q",
        ):
            for endpoint, multiplicity in profile[f"{key}_profile"].items():
                totals[(key, endpoint)] += multiplicity
        for p_value, multiplicity in profile[
            "mono_nonanchor_finite_sink_p_profile"
        ].items():
            if str(p_value) != "0":
                failures.append(
                    {
                        "name": name,
                        "terminal_state": terminal_number,
                        "kind": "no_second_fork",
                        "colour": "mono",
                        "terminal_p": p_value,
                        "multiplicity": multiplicity,
                    }
                )
        for q_value, multiplicity in profile[
            "epi_nonanchor_finite_sink_q_profile"
        ].items():
            if str(q_value) != "3":
                failures.append(
                    {
                        "name": name,
                        "terminal_state": terminal_number,
                        "kind": "no_second_fork",
                        "colour": "epi",
                        "terminal_q": q_value,
                        "multiplicity": multiplicity,
                    }
                )
        totals[("maximum_cycle_rank", profile["maximum_cycle_rank"])] += 1
        totals[("minimum_component_slack", profile["minimum_component_slack"])] += 1
        if profile["demands"] and profile["minimum_open_passages"] < 2:
            failure = {
                "name": name,
                "terminal_state": terminal_number,
                "kind": "too_few_open_passages",
                "value": profile["minimum_open_passages"],
            }
            failures.append(failure)
        if (profile["maximum_open_passage_load"] or 0) > 2:
            failure = {
                "name": name,
                "terminal_state": terminal_number,
                "kind": "too_many_marks",
                "value": profile["maximum_open_passage_load"],
            }
            failures.append(failure)
        if profile["matching"] != profile["demands"]:
            failure = {
                "name": name,
                "terminal_state": terminal_number,
                "kind": "hall",
                "matching": profile["matching"],
                "demands": profile["demands"],
            }
            failures.append(failure)
        if profile["same_colour_collisions"]:
            failures.append(
                {
                    "name": name,
                    "terminal_state": terminal_number,
                    "kind": "same_colour_collision",
                    "collisions": profile["same_colour_collisions"],
                }
            )
        if profile["nonprivate_degree_one_demands"]:
            failures.append(
                {
                    "name": name,
                    "terminal_state": terminal_number,
                    "kind": "nonprivate_degree_one_demand",
                    "demands": profile["nonprivate_degree_one_demands"],
                }
            )


def serialize_profile(totals, label):
    return {
        str(item[1]): count
        for item, count in totals.items()
        if isinstance(item, tuple) and len(item) == 2 and item[0] == label
    }


def verify():
    dynkin_edges = {
        **{
            f"D{size}": [(0, 2), (1, 2)]
            + [(vertex, vertex + 1) for vertex in range(2, size - 1)]
            for size in range(4, 9)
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
    totals = Counter()
    failures = []

    obstruction = load(
        "alternating_path_obstruction",
        ROOT
        / "experiments/magnitude-module-categories/verify_rsz_phase_obstruction.py",
    )
    analyze_algebra(
        "bidirected_three_star",
        obstruction.make_algebra(),
        source.source.incidence.starting_maps,
        "bidirected_three_star",
        totals,
        failures,
    )

    for size in (5, 6):
        number = 0
        for relation in source.source.incidence.connected_posets(size):
            if not source.source.incidence.positive_definite_tits(size, relation):
                continue
            analyze_algebra(
                f"incidence_{size}_{number}",
                source.source.incidence.incidence_algebra(size, relation),
                source.source.incidence.starting_maps,
                "positive_definite_incidence_5_6",
                totals,
                failures,
            )
            number += 1

    corpus = load(
        "alternating_path_corpus",
        ROOT
        / ".research-scratch/paper-conjecture-resolutions/magnitude-realizable-corpus.py",
    )
    for case in corpus.load_cases():
        analyze_algebra(
            f"corpus_{case.name}",
            corpus.algebra_from_config(case.config),
            corpus.starting_maps,
            "prior_bound_path_corpus",
            totals,
            failures,
        )

    layer = load(
        "alternating_path_s5_layer",
        ROOT
        / ".research-scratch/magnitude-module-categories/claude-layer-hammock/layer_hammock.py",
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
            source.source.incidence.starting_maps,
            "s5_tested_corpus",
            totals,
            failures,
        )

    for name, edges in dynkin_edges.items():
        for orientation_mask in range(1 << len(edges)):
            analyze_algebra(
                f"dynkin_{name}_{orientation_mask}",
                oriented_dynkin_algebra(edges, orientation_mask),
                source.source.incidence.starting_maps,
                "all_orientations_D4_D8_E6_E8",
                totals,
                failures,
            )
    expected = {
        "algebras_by_corpus": {
            "all_orientations_D4_D8_E6_E8": 472,
            "bidirected_three_star": 1,
            "positive_definite_incidence_5_6": 131,
            "prior_bound_path_corpus": 75,
            "s5_tested_corpus": 70,
        },
        "terminal_states_by_corpus": {
            "all_orientations_D4_D8_E6_E8": 472,
            "bidirected_three_star": 1,
            "positive_definite_incidence_5_6": 131,
            "prior_bound_path_corpus": 75,
            "s5_tested_corpus": 70,
        },
        "terminal_states": 749,
        "open_alternating_components": 5327,
        "monochromatic_demands": 355,
        "minimum_degree_profile": {"None": 398, "1": 26, "2": 152, "3": 173},
        "minimum_open_passages_profile": {
            "None": 398,
            "1": 16,
            "2": 120,
            "3": 215,
        },
        "maximum_open_passage_load_profile": {
            "None": 398,
            "1": 299,
            "2": 50,
            "3": 2,
        },
        "maximum_resource_degree_profile": {"None": 398, "1": 350, "2": 1},
        "marked_resource_degree_profile": {"1": 852, "2": 3},
        "demand_degree_profile": {"1": 26, "2": 155, "3": 174},
        "degree_one_neighbor_resource_degree_profile": {"1": 26},
        "mono_monochromatic_path_three_mesh_profile": {"1": 519},
        "mono_monochromatic_path_endpoint_profile": {
            "boundary": 513,
            "unmatched_02": 6,
        },
        "epi_monochromatic_path_three_mesh_profile": {"1": 546},
        "epi_monochromatic_path_endpoint_profile": {
            "boundary": 540,
            "unmatched_13": 6,
        },
        "mono_charge_component_count_profile": {
            "1": 11573,
            "2": 1778,
            "3": 10,
        },
        "epi_charge_component_count_profile": {
            "1": 11543,
            "2": 1808,
            "3": 10,
        },
        "mono_33_lower_anchor_relation_profile": {"same_component": 519},
        "epi_00_upper_anchor_relation_profile": {"same_component": 546},
        "mono_fixed_charge_endpoint_pair_profile": {
            "anchor->lower_01": 309,
            "anchor->lower_02": 1330,
            "anchor->lower_03": 5988,
            "anchor->lower_12": 44,
            "anchor->lower_13": 1995,
            "anchor->lower_23": 930,
            "anchor->lower_33": 519,
            "anchor->projective_boundary": 2218,
            "upper_12->projective_boundary": 22,
            "upper_13->lower_01": 1,
            "upper_13->lower_03": 1,
            "upper_13->projective_boundary": 663,
            "upper_23->lower_03": 2,
            "upper_23->projective_boundary": 618,
            "upper_33->lower_02": 6,
            "upper_33->projective_boundary": 513,
        },
        "epi_fixed_charge_endpoint_pair_profile": {
            "anchor->injective_boundary": 2188,
            "anchor->upper_00": 546,
            "anchor->upper_01": 930,
            "anchor->upper_02": 2004,
            "anchor->upper_03": 5988,
            "anchor->upper_12": 44,
            "anchor->upper_13": 1324,
            "anchor->upper_23": 309,
            "lower_00->injective_boundary": 540,
            "lower_00->upper_13": 6,
            "lower_01->injective_boundary": 618,
            "lower_01->upper_03": 2,
            "lower_02->injective_boundary": 666,
            "lower_02->upper_03": 1,
            "lower_02->upper_23": 1,
            "lower_12->injective_boundary": 22,
        },
        "mono_33_upper_fixed_charge_endpoint_profile": {
            "lower_02": 6,
            "projective_boundary": 513,
        },
        "epi_00_lower_fixed_charge_endpoint_profile": {
            "injective_boundary": 540,
            "upper_13": 6,
        },
        "mono_nonanchor_finite_sink_p_profile": {"0": 10},
        "epi_nonanchor_finite_sink_q_profile": {"3": 10},
        "maximum_cycle_rank_profile": {"None": 398, "0": 350, "2": 1},
        "minimum_component_slack_profile": {
            "None": 398,
            "0": 26,
            "1": 153,
            "2": 172,
        },
    }
    result = {
        "schema_version": 3,
        "engine": "qpa Python binding (source-faithful Rust port)",
        "field": "GF(2)",
        "module_side": "right",
        "path_composition": "left-to-right",
        "knitting": "uncapped",
        "opposed_matching": "lexicographically first coordinated distinct-index matchings",
        "ordinary_termination_pairing": "first distinct-index unmatched mono and epi path at each nonmonochromatic three-mesh",
        "algebras_by_corpus": serialize_profile(totals, "algebras"),
        "terminal_states_by_corpus": serialize_profile(totals, "states"),
        "terminal_states": totals["states"],
        "open_alternating_components": totals["reserve"],
        "monochromatic_demands": totals["demands"],
        "minimum_degree_profile": serialize_profile(totals, "minimum_degree"),
        "minimum_open_passages_profile": serialize_profile(
            totals, "minimum_open_passages"
        ),
        "maximum_open_passage_load_profile": serialize_profile(
            totals, "maximum_open_passage_load"
        ),
        "maximum_resource_degree_profile": serialize_profile(
            totals, "maximum_resource_degree"
        ),
        "marked_resource_degree_profile": serialize_profile(
            totals, "marked_resource_degree"
        ),
        "demand_degree_profile": serialize_profile(totals, "demand_degree"),
        "degree_one_neighbor_resource_degree_profile": serialize_profile(
            totals, "degree_one_neighbor_resource_degree"
        ),
        "mono_monochromatic_path_three_mesh_profile": serialize_profile(
            totals, "mono_monochromatic_path_three_mesh_count"
        ),
        "mono_monochromatic_path_endpoint_profile": serialize_profile(
            totals, "mono_monochromatic_path_endpoint"
        ),
        "epi_monochromatic_path_three_mesh_profile": serialize_profile(
            totals, "epi_monochromatic_path_three_mesh_count"
        ),
        "epi_monochromatic_path_endpoint_profile": serialize_profile(
            totals, "epi_monochromatic_path_endpoint"
        ),
        "mono_charge_component_count_profile": serialize_profile(
            totals, "mono_charge_component_count"
        ),
        "epi_charge_component_count_profile": serialize_profile(
            totals, "epi_charge_component_count"
        ),
        "mono_33_lower_anchor_relation_profile": serialize_profile(
            totals, "mono_33_lower_anchor_relation"
        ),
        "epi_00_upper_anchor_relation_profile": serialize_profile(
            totals, "epi_00_upper_anchor_relation"
        ),
        "mono_fixed_charge_endpoint_pair_profile": serialize_profile(
            totals, "mono_fixed_charge_endpoint_pair"
        ),
        "epi_fixed_charge_endpoint_pair_profile": serialize_profile(
            totals, "epi_fixed_charge_endpoint_pair"
        ),
        "mono_33_upper_fixed_charge_endpoint_profile": serialize_profile(
            totals, "mono_33_upper_fixed_charge_endpoint"
        ),
        "epi_00_lower_fixed_charge_endpoint_profile": serialize_profile(
            totals, "epi_00_lower_fixed_charge_endpoint"
        ),
        "mono_nonanchor_finite_sink_p_profile": serialize_profile(
            totals, "mono_nonanchor_finite_sink_p"
        ),
        "epi_nonanchor_finite_sink_q_profile": serialize_profile(
            totals, "epi_nonanchor_finite_sink_q"
        ),
        "maximum_cycle_rank_profile": serialize_profile(
            totals, "maximum_cycle_rank"
        ),
        "minimum_component_slack_profile": serialize_profile(
            totals, "minimum_component_slack"
        ),
        "mark_bound_failures": [
            failure
            for failure in failures
            if failure["kind"] in {"too_few_open_passages", "too_many_marks"}
        ],
        "colour_separation_failures": [
            failure
            for failure in failures
            if failure["kind"]
            in {"same_colour_collision", "nonprivate_degree_one_demand"}
        ],
        "anchor_component_failures": [
            failure for failure in failures if failure["kind"] == "anchor_component"
        ],
        "no_second_fork_failures": [
            failure for failure in failures if failure["kind"] == "no_second_fork"
        ],
        "hall_failures": [
            failure for failure in failures if failure["kind"] == "hall"
        ],
    }
    assert not result["hall_failures"]
    assert not result["colour_separation_failures"]
    assert not result["anchor_component_failures"]
    assert not result["no_second_fork_failures"]
    assert len(result["mark_bound_failures"]) == 18
    assert {failure["name"] for failure in result["mark_bound_failures"]} == {
        "incidence_6_15",
        "incidence_6_16",
        "incidence_6_32",
        "incidence_6_35",
        "incidence_6_69",
        "incidence_6_78",
        "corpus_E6_quot_10",
        "dynkin_D8_24",
        "dynkin_D8_40",
        "dynkin_D8_48",
        "dynkin_D8_56",
        "dynkin_D8_72",
        "dynkin_D8_80",
        "dynkin_D8_88",
        "dynkin_D8_96",
        "dynkin_D8_104",
        "dynkin_D8_112",
        "dynkin_D8_120",
    }
    for key, value in expected.items():
        assert result[key] == value, (key, result[key], value)
    return result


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
