#!/usr/bin/env python3
"""Verify the orbit-expanded arrow-to-mesh Hall reduction.

Every irreducible-arrow occurrence in one arrow-translation orbit is joined
to two labelled copies of every mesh met by that orbit.  A left-saturating
matching is the exact finite Hall test used here.  The verifier also checks
the local mono/epi curvature identity behind the reduction.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict, deque
import importlib.util
import json
from pathlib import Path
import sys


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


source = load("arrow_orbit_mesh_hall_source", SOURCE)
incidence = source.source.incidence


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


class Dinic:
    def __init__(self, vertex_count):
        self.graph = [[] for _ in range(vertex_count)]

    def add_edge(self, left, right, capacity):
        self.graph[left].append([right, capacity, len(self.graph[right])])
        self.graph[right].append([left, 0, len(self.graph[left]) - 1])

    def max_flow(self, source_vertex, target_vertex):
        total = 0
        while True:
            level = [-1] * len(self.graph)
            level[source_vertex] = 0
            pending = deque([source_vertex])
            while pending:
                vertex = pending.popleft()
                for neighbor, capacity, _reverse in self.graph[vertex]:
                    if capacity > 0 and level[neighbor] < 0:
                        level[neighbor] = level[vertex] + 1
                        pending.append(neighbor)
            if level[target_vertex] < 0:
                return total
            cursor = [0] * len(self.graph)

            def augment(vertex, bound):
                if vertex == target_vertex:
                    return bound
                while cursor[vertex] < len(self.graph[vertex]):
                    edge = self.graph[vertex][cursor[vertex]]
                    neighbor, capacity, reverse = edge
                    if capacity > 0 and level[neighbor] == level[vertex] + 1:
                        sent = augment(neighbor, min(bound, capacity))
                        if sent:
                            edge[1] -= sent
                            self.graph[neighbor][reverse][1] += sent
                            return sent
                    cursor[vertex] += 1
                return 0

            while sent := augment(source_vertex, 10**18):
                total += sent

    def reachable_from(self, source_vertex):
        seen = {source_vertex}
        pending = [source_vertex]
        while pending:
            vertex = pending.pop()
            for neighbor, capacity, _reverse in self.graph[vertex]:
                if capacity > 0 and neighbor not in seen:
                    seen.add(neighbor)
                    pending.append(neighbor)
        return seen


def maximum_orbit_deficiency(orbit_rows, forced_orbits):
    """Maximize sum |O|-2|M(T)| subject to selecting ``forced_orbits``."""

    meshes = sorted(set().union(*(row[2] for row in orbit_rows)))
    source_vertex, target_vertex = 0, 1
    orbit_vertex = {number: 2 + number for number in range(len(orbit_rows))}
    mesh_vertex = {
        mesh: 2 + len(orbit_rows) + number for number, mesh in enumerate(meshes)
    }
    infinity = 1 + sum(len(nodes) for _cyclic, nodes, _meshes in orbit_rows)
    infinity += 2 * len(meshes)
    network = Dinic(2 + len(orbit_rows) + len(meshes))
    for number, (_cyclic, nodes, orbit_meshes) in enumerate(orbit_rows):
        network.add_edge(
            source_vertex,
            orbit_vertex[number],
            infinity if number in forced_orbits else len(nodes),
        )
        for mesh in orbit_meshes:
            network.add_edge(orbit_vertex[number], mesh_vertex[mesh], infinity)
    for mesh in meshes:
        network.add_edge(mesh_vertex[mesh], target_vertex, 2)
    network.max_flow(source_vertex, target_vertex)
    reachable = network.reachable_from(source_vertex)
    selected = {
        number for number, vertex in orbit_vertex.items() if vertex in reachable
    }
    assert forced_orbits <= selected
    selected_meshes = set().union(*(orbit_rows[number][2] for number in selected))
    deficiency = sum(len(orbit_rows[number][1]) for number in selected)
    deficiency -= 2 * len(selected_meshes)
    return deficiency, selected, selected_meshes


def occurrence_nodes(state):
    cursors = Counter()
    nodes = []
    for left, right in state.arrows:
        occurrence = cursors[(left, right)]
        cursors[(left, right)] += 1
        nodes.append((left, right, occurrence))
    return nodes


def orbit_expanded_graph(state):
    """Return the doubled mesh-slot graph and its arrow-orbit rows."""

    nodes = occurrence_nodes(state)
    node_set = set(nodes)
    mesh_targets = {target for target, _tau_target in state.tau}
    inverse_tau = {tau_target: target for target, tau_target in state.tau}
    local_meshes = {
        node: {
            mesh
            for mesh in (
                node[1] if node[1] in mesh_targets else None,
                inverse_tau.get(node[0]),
            )
            if mesh is not None
        }
        for node in nodes
    }

    edges = {}
    orbit_rows = []
    cursors = Counter()
    for cyclic, orbit in incidence.arrow_orbits(state):
        orbit_nodes = []
        meshes = set()
        for left, right in orbit:
            node = (left, right, cursors[(left, right)])
            assert node in node_set
            orbit_nodes.append(node)
            meshes.update(local_meshes[node])
        for pair in orbit:
            cursors[pair] += 1
        resources = {(mesh, copy) for mesh in meshes for copy in (0, 1)}
        edges.update((node, resources) for node in orbit_nodes)
        orbit_rows.append((cyclic, tuple(orbit_nodes), frozenset(meshes)))

    assert set(edges) == node_set
    return edges, orbit_rows, local_meshes


def local_curvatures(state, records):
    """Check delta=2-r-p+q on every nonempty subset of each mesh's arms."""

    active = source.active_records(state, records)
    kinds = {
        node: active[(node[0], node[1])][node[2]]["kind"]
        for node in occurrence_nodes(state)
    }
    profile = Counter()
    full_sum = 0
    for target, tau_target in state.tau:
        incoming = sorted(
            (node for node in kinds if node[1] == target), key=repr
        )
        upper = [(tau_target, node[0], node[2]) for node in incoming]
        assert all(node in kinds for node in upper)
        alpha = len(incoming)
        assert 1 <= alpha <= 3
        for mask in range(1, 1 << alpha):
            selected = [index for index in range(alpha) if mask & (1 << index)]
            r_value = len(selected)
            p_value = sum(kinds[upper[index]] == "mono" for index in selected)
            q_value = sum(kinds[incoming[index]] == "mono" for index in selected)
            delta = 2 - r_value - p_value + q_value
            profile[(alpha, r_value, p_value, q_value, delta)] += 1
            if delta < 0:
                assert (
                    alpha == r_value == 3
                    and p_value == q_value
                    and p_value in {0, 3}
                    and delta == -1
                )
            if r_value == alpha:
                full_sum += delta
    return profile, full_sum


def selected_family_curvatures(state, records, orbit_rows, selected_orbits):
    """Return full and partial local curvature profiles for one orbit family."""

    active = source.active_records(state, records)
    kinds = {
        node: active[(node[0], node[1])][node[2]]["kind"]
        for node in occurrence_nodes(state)
    }
    selected_nodes = {
        node for number in selected_orbits for node in orbit_rows[number][1]
    }
    full_profile = Counter()
    partial_profile = Counter()
    total = 0
    for target, tau_target in state.tau:
        incoming = sorted(
            (node for node in kinds if node[1] == target), key=repr
        )
        upper = [(tau_target, node[0], node[2]) for node in incoming]
        selected = [
            index for index, node in enumerate(incoming) if node in selected_nodes
        ]
        if not selected:
            continue
        assert all(upper[index] in selected_nodes for index in selected)
        alpha = len(incoming)
        r_value = len(selected)
        p_value = sum(kinds[upper[index]] == "mono" for index in selected)
        q_value = sum(kinds[incoming[index]] == "mono" for index in selected)
        delta = 2 - r_value - p_value + q_value
        row = (alpha, r_value, p_value, q_value, delta)
        full_profile[row] += 1
        if r_value < alpha:
            partial_profile[row] += 1
        total += delta
    return full_profile, partial_profile, total


def hook_cut_branching_blocks(state, records, orbit_rows):
    """Collapse every zero-boundary connection except mixed two-mesh hooks."""

    orbit_of = {
        node: number
        for number, (_cyclic, nodes, _meshes) in enumerate(orbit_rows)
        for node in nodes
    }
    active = source.active_records(state, records)
    kinds = {
        node: active[(node[0], node[1])][node[2]]["kind"] for node in orbit_of
    }
    parent = list(range(len(orbit_rows)))

    def find(number):
        while parent[number] != number:
            parent[number] = parent[parent[number]]
            number = parent[number]
        return number

    def union(left, right):
        left, right = find(left), find(right)
        if left != right:
            parent[right] = left

    directed_pairs = []
    three_rows = []
    one_mesh_orbits = []
    retained_mesh_rows = []
    for target, tau_target in state.tau:
        incoming = sorted(
            (node for node in orbit_of if node[1] == target), key=repr
        )
        upper = [(tau_target, node[0], node[2]) for node in incoming]
        arms = [orbit_of[node] for node in incoming]
        alpha = len(arms)
        p_value = sum(kinds[node] == "mono" for node in upper)
        q_value = sum(kinds[node] == "mono" for node in incoming)
        if alpha == 3:
            union(arms[0], arms[1])
            union(arms[0], arms[2])
            retained_mesh_rows.append(
                (tuple(arms), target, alpha, p_value, q_value)
            )
            three_rows.append(
                (arms[0], target, q_value - p_value - 1, (p_value, q_value))
            )
        elif alpha == 2:
            if p_value == q_value == 1:
                high_index = next(
                    index
                    for index in range(2)
                    if kinds[upper[index]] == "mono"
                    and kinds[incoming[index]] == "epi"
                )
                high = arms[high_index]
                low = arms[1 - high_index]
                if high != low:
                    directed_pairs.append((high, low))
            else:
                union(arms[0], arms[1])
                retained_mesh_rows.append(
                    (tuple(arms), target, alpha, p_value, q_value)
                )
        else:
            assert alpha == 1
            one_mesh_orbits.append(arms[0])

    weights = Counter()
    mesh_sets = defaultdict(set)
    type_profiles = defaultdict(Counter)
    for orbit, target, weight, mesh_type in three_rows:
        root = find(orbit)
        weights[root] += weight
        mesh_sets[root].add(target)
        type_profiles[root][mesh_type] += 1
    orbit_sets = defaultdict(set)
    for orbit in range(len(orbit_rows)):
        orbit_sets[find(orbit)].add(orbit)
    retained_mesh_counts = Counter()
    retained_incidence_counts = Counter()
    retained_two_mesh_counts = Counter()
    retained_type_counts = defaultdict(Counter)
    for arms, _target, alpha, p_value, q_value in retained_mesh_rows:
        root = find(arms[0])
        assert all(find(arm) == root for arm in arms)
        retained_mesh_counts[root] += 1
        retained_incidence_counts[root] += len(arms)
        retained_two_mesh_counts[root] += alpha == 2
        retained_type_counts[root][(alpha, p_value, q_value)] += 1
    incidence_betas = {
        root: (
            retained_incidence_counts[root]
            - len(orbit_sets[root])
            - retained_mesh_counts[root]
            + 1
        )
        for root in weights
    }
    assert all(beta >= 0 for beta in incidence_betas.values())
    directed_edges = Counter(
        (find(high), find(low))
        for high, low in directed_pairs
        if find(high) != find(low)
    )
    directed_nodes = {node for edge in directed_edges for node in edge}
    directed_adjacency = defaultdict(set)
    directed_indegree = Counter()
    for high, low in directed_edges:
        directed_adjacency[high].add(low)
        directed_indegree[low] += 1
    pending = [
        node for node in directed_nodes if directed_indegree[node] == 0
    ]
    processed = 0
    while pending:
        high = pending.pop()
        processed += 1
        for low in directed_adjacency[high]:
            directed_indegree[low] -= 1
            if directed_indegree[low] == 0:
                pending.append(low)
    directed_is_acyclic = processed == len(directed_nodes)
    branching_roots = set(weights)
    empty_carrier_roots = directed_nodes - branching_roots
    directed_out_occurrences = Counter()
    directed_in_occurrences = Counter()
    for (high, low), multiplicity in directed_edges.items():
        directed_out_occurrences[high] += multiplicity
        directed_in_occurrences[low] += multiplicity
    one_mesh_counts = Counter(find(orbit) for orbit in one_mesh_orbits)
    finite_orbit_counts = Counter(
        find(orbit)
        for orbit, (cyclic, _nodes, _meshes) in enumerate(orbit_rows)
        if not cyclic
    )
    cyclic_orbit_counts = Counter(
        find(orbit)
        for orbit, (cyclic, _nodes, _meshes) in enumerate(orbit_rows)
        if cyclic
    )
    extrema_boundary_profile = Counter()
    for root in branching_roots:
        extrema_weight = (
            one_mesh_counts[root]
            + directed_out_occurrences[root]
            - finite_orbit_counts[root]
            - len(mesh_sets[root])
            - directed_in_occurrences[root]
        )
        assert extrema_weight == weights[root]
        extrema_boundary_profile[
            (
                one_mesh_counts[root],
                directed_out_occurrences[root],
                finite_orbit_counts[root],
                cyclic_orbit_counts[root],
                len(mesh_sets[root]),
                directed_in_occurrences[root],
                weights[root],
            )
        ] += 1
    empty_carrier_profile = Counter()
    through_carriers = []
    for root in empty_carrier_roots:
        beta = (
            retained_incidence_counts[root]
            - len(orbit_sets[root])
            - retained_mesh_counts[root]
            + 1
        )
        empty_carrier_profile[
            (
                len(orbit_sets[root]),
                retained_two_mesh_counts[root],
                beta,
                retained_type_counts[root][(2, 0, 0)],
                retained_type_counts[root][(2, 2, 2)],
                directed_in_occurrences[root],
                directed_out_occurrences[root],
            )
        ] += 1
        if directed_in_occurrences[root] and directed_out_occurrences[root]:
            predecessors = sorted(
                {high for high, low in directed_edges if low == root}
            )
            successors = sorted(
                {low for high, low in directed_edges if high == root}
            )

            def endpoint_row(endpoint):
                return {
                    "branching": endpoint in branching_roots,
                    "weight": weights[endpoint],
                    "three_mesh_types": serialize_counter(
                        type_profiles[endpoint]
                    ),
                }

            through_carriers.append(
                {
                    "orbit_count": len(orbit_sets[root]),
                    "retained_two_mesh_count": retained_two_mesh_counts[root],
                    "incidence_beta": beta,
                    "type_00_count": retained_type_counts[root][(2, 0, 0)],
                    "type_22_count": retained_type_counts[root][(2, 2, 2)],
                    "incoming_occurrences": directed_in_occurrences[root],
                    "outgoing_occurrences": directed_out_occurrences[root],
                    "predecessors": [endpoint_row(node) for node in predecessors],
                    "successors": [endpoint_row(node) for node in successors],
                }
            )
    reduced_directed_edges = set()
    reduced_self_returns = set()
    for start in branching_roots:
        seen = set()
        pending = list(directed_adjacency[start])
        while pending:
            node = pending.pop()
            if node in seen:
                continue
            seen.add(node)
            if node in branching_roots:
                if node == start:
                    reduced_self_returns.add(start)
                else:
                    reduced_directed_edges.add((start, node))
                continue
            pending.extend(directed_adjacency[node])
    reduced_adjacency = defaultdict(set)
    reduced_indegree = Counter()
    for high, low in reduced_directed_edges:
        reduced_adjacency[high].add(low)
        reduced_indegree[low] += 1
    pending = [
        node for node in branching_roots if reduced_indegree[node] == 0
    ]
    processed = 0
    while pending:
        high = pending.pop()
        processed += 1
        for low in reduced_adjacency[high]:
            reduced_indegree[low] -= 1
            if reduced_indegree[low] == 0:
                pending.append(low)
    reduced_directed_is_acyclic = processed == len(branching_roots)
    return {
        "weights": Counter(weights.values()),
        "lengths": Counter(len(mesh_sets[root]) for root in weights),
        "incidence_betas": Counter(incidence_betas.values()),
        "topology_profile": Counter(
            (
                len(mesh_sets[root]),
                retained_two_mesh_counts[root],
                len(orbit_sets[root]),
                incidence_betas[root],
                weights[root],
            )
            for root in weights
        ),
        "mesh_sets": {frozenset(mesh_sets[root]) for root in weights},
        "directed_edge_pairs": len(directed_edges),
        "directed_edge_occurrences": sum(directed_edges.values()),
        "directed_is_acyclic": directed_is_acyclic,
        "reduced_directed_is_acyclic": reduced_directed_is_acyclic,
        "reduced_directed_edge_count": len(reduced_directed_edges),
        "reduced_self_return_count": len(reduced_self_returns),
        "empty_carrier_profile": empty_carrier_profile,
        "through_carriers": through_carriers,
        "extrema_boundary_profile": extrema_boundary_profile,
        "nonpositive": [
            {
                "weight": weights[root],
                "mesh_targets": sorted(mesh_sets[root]),
                "type_profile": serialize_counter(type_profiles[root]),
            }
            for root in weights
            if weights[root] <= 0
        ],
    }


def tau_three_mesh_blocks(state):
    indegrees = Counter(target for _source, target in state.arrows)
    three_mesh_targets = {
        target for target, _tau_target in state.tau if indegrees[target] == 3
    }
    answer = set()
    for cyclic, vertices in source.tau_orbits(state):
        marked = [vertex for vertex in vertices if vertex in three_mesh_targets]
        if not marked:
            continue
        if cyclic and len(marked) == len(vertices):
            answer.add(frozenset(vertices))
            continue
        ordered = list(vertices)
        if cyclic:
            break_index = next(
                index
                for index, vertex in enumerate(ordered)
                if vertex not in three_mesh_targets
            )
            ordered = ordered[break_index + 1 :] + ordered[: break_index + 1]
        current = []
        for vertex in ordered:
            if vertex in three_mesh_targets:
                current.append(vertex)
            elif current:
                answer.add(frozenset(current))
                current = []
        if current:
            answer.add(frozenset(current))
    return answer


def analyze_state(state, records):
    edges, orbit_rows, local_meshes = orbit_expanded_graph(state)
    matching = maximum_matching(edges)
    local_edges = {
        node: {(mesh, copy) for mesh in meshes for copy in (0, 1)}
        for node, meshes in local_meshes.items()
    }
    local_matching = maximum_matching(local_edges)
    curvature_profile, full_curvature = local_curvatures(state, records)
    branching_blocks = hook_cut_branching_blocks(state, records, orbit_rows)
    arrows = len(edges)
    meshes = len(state.tau)
    assert full_curvature == 2 * meshes - arrows
    three_mesh_closure_rows = []
    indegrees = Counter(target for _source, target in state.arrows)
    for target, _tau_target in state.tau:
        if indegrees[target] != 3:
            continue
        forced = {
            number
            for number, (_cyclic, _nodes, orbit_meshes) in enumerate(orbit_rows)
            if target in orbit_meshes
        }
        deficiency, selected, selected_meshes = maximum_orbit_deficiency(
            orbit_rows, forced
        )
        full_profile, partial_profile, total_curvature = selected_family_curvatures(
            state, records, orbit_rows, selected
        )
        assert total_curvature == -deficiency
        three_mesh_closure_rows.append(
            {
                "target": target,
                "deficiency": deficiency,
                "selected_orbits": len(selected),
                "selected_meshes": len(selected_meshes),
                "omitted_orbits": len(orbit_rows) - len(selected),
                "full_profile": full_profile,
                "partial_profile": partial_profile,
            }
        )
    return {
        "arrows": arrows,
        "meshes": meshes,
        "finite_orbits": sum(not cyclic for cyclic, _nodes, _meshes in orbit_rows),
        "cyclic_orbits": sum(cyclic for cyclic, _nodes, _meshes in orbit_rows),
        "minimum_single_orbit_slack": min(
            (2 * len(mesh_set) - len(nodes) for _cyclic, nodes, mesh_set in orbit_rows),
            default=None,
        ),
        "local_matching": local_matching,
        "orbit_expanded_matching": matching,
        "curvature_profile": curvature_profile,
        "three_mesh_closure_rows": three_mesh_closure_rows,
        "branching_blocks": branching_blocks,
        "tau_block_partition_matches": (
            branching_blocks["mesh_sets"] == tau_three_mesh_blocks(state)
        ),
    }


def serialize_counter(counter):
    return {
        str(key): value
        for key, value in sorted(counter.items(), key=lambda item: str(item[0]))
    }


def verify():
    summary = Counter()
    curvature_profile = Counter()
    minimum_single_orbit_slack = None
    local_failure_states = []
    expanded_failure_states = []
    nonstrict_three_mesh_closures = []
    three_mesh_maximum_deficiency_profile = Counter()
    three_mesh_omitted_orbit_profile = Counter()
    proper_closure_boundary_profile = Counter()
    proper_closure_profile_by_corpus = Counter()
    proper_closure_examples = []
    branching_block_weight_profile = Counter()
    branching_block_length_profile = Counter()
    branching_block_incidence_beta_profile = Counter()
    branching_block_topology_profile = Counter()
    branching_block_directed_edge_pairs = 0
    branching_block_directed_edge_occurrences = 0
    nonpositive_branching_blocks = []
    branch_tau_partition_mismatches = []
    cyclic_branching_block_quotients = []
    cyclic_reduced_branching_block_quotients = []
    branching_block_self_return_states = []
    reduced_branching_block_edges = 0
    reduced_branching_block_self_returns = 0
    empty_carrier_profile = Counter()
    through_carrier_examples = []
    branching_block_extrema_boundary_profile = Counter()

    def analyze_algebra(name, algebra, starting_maps, corpus_name):
        nonlocal minimum_single_orbit_slack
        nonlocal branching_block_directed_edge_pairs
        nonlocal branching_block_directed_edge_occurrences
        nonlocal reduced_branching_block_edges
        nonlocal reduced_branching_block_self_returns
        summary[(corpus_name, "algebras")] += 1
        modules, lengths, _vectors, initial = incidence.terminal.initial_state(
            algebra, starting_maps=starting_maps
        )
        records = incidence.map_records(modules)
        for state_number, state in enumerate(
            incidence.terminal_states(initial, lengths)
        ):
            state_name = f"{name}_terminal_{state_number}"
            summary[(corpus_name, "states")] += 1
            row = analyze_state(state, records)
            for key in ("arrows", "meshes", "finite_orbits", "cyclic_orbits"):
                summary[("total", key)] += row[key]
            curvature_profile.update(row["curvature_profile"])
            branching_block_weight_profile.update(row["branching_blocks"]["weights"])
            branching_block_length_profile.update(row["branching_blocks"]["lengths"])
            branching_block_incidence_beta_profile.update(
                row["branching_blocks"]["incidence_betas"]
            )
            branching_block_topology_profile.update(
                row["branching_blocks"]["topology_profile"]
            )
            empty_carrier_profile.update(
                row["branching_blocks"]["empty_carrier_profile"]
            )
            through_carrier_examples.extend(
                {"name": state_name, **carrier}
                for carrier in row["branching_blocks"]["through_carriers"]
            )
            branching_block_extrema_boundary_profile.update(
                row["branching_blocks"]["extrema_boundary_profile"]
            )
            branching_block_directed_edge_pairs += row["branching_blocks"][
                "directed_edge_pairs"
            ]
            branching_block_directed_edge_occurrences += row["branching_blocks"][
                "directed_edge_occurrences"
            ]
            if row["branching_blocks"]["nonpositive"]:
                nonpositive_branching_blocks.append(
                    {
                        "name": state_name,
                        "blocks": row["branching_blocks"]["nonpositive"],
                    }
                )
            if not row["tau_block_partition_matches"]:
                branch_tau_partition_mismatches.append(state_name)
            if not row["branching_blocks"]["directed_is_acyclic"]:
                cyclic_branching_block_quotients.append(state_name)
            if not row["branching_blocks"]["reduced_directed_is_acyclic"]:
                cyclic_reduced_branching_block_quotients.append(state_name)
            reduced_branching_block_edges += row["branching_blocks"][
                "reduced_directed_edge_count"
            ]
            self_returns = row["branching_blocks"]["reduced_self_return_count"]
            reduced_branching_block_self_returns += self_returns
            if self_returns:
                branching_block_self_return_states.append(
                    {"name": state_name, "count": self_returns}
                )
            orbit_slack = row["minimum_single_orbit_slack"]
            if orbit_slack is not None:
                minimum_single_orbit_slack = (
                    orbit_slack
                    if minimum_single_orbit_slack is None
                    else min(minimum_single_orbit_slack, orbit_slack)
                )
            if row["local_matching"] != row["arrows"]:
                local_failure_states.append(
                    {
                        "name": state_name,
                        "arrows": row["arrows"],
                        "local_matching": row["local_matching"],
                    }
                )
            if row["orbit_expanded_matching"] != row["arrows"]:
                expanded_failure_states.append(
                    {
                        "name": state_name,
                        "arrows": row["arrows"],
                        "orbit_expanded_matching": row["orbit_expanded_matching"],
                    }
                )
            for closure in row["three_mesh_closure_rows"]:
                target = closure["target"]
                deficiency = closure["deficiency"]
                selected_orbits = closure["selected_orbits"]
                selected_meshes = closure["selected_meshes"]
                three_mesh_maximum_deficiency_profile[deficiency] += 1
                three_mesh_omitted_orbit_profile[
                    closure["omitted_orbits"]
                ] += 1
                if closure["omitted_orbits"]:
                    proper_closure_boundary_profile.update(
                        closure["partial_profile"]
                    )
                    proper_closure_profile_by_corpus[
                        (corpus_name, deficiency, closure["omitted_orbits"])
                    ] += 1
                    if len(proper_closure_examples) < 24:
                        proper_closure_examples.append(
                            {
                                "name": state_name,
                                "mesh_target": target,
                                "maximum_deficiency": deficiency,
                                "omitted_orbits": closure["omitted_orbits"],
                                "partial_curvature_profile": serialize_counter(
                                    closure["partial_profile"]
                                ),
                            }
                        )
                if deficiency >= 0:
                    nonstrict_three_mesh_closures.append(
                        {
                            "name": state_name,
                            "mesh_target": target,
                            "maximum_deficiency": deficiency,
                            "selected_orbits": selected_orbits,
                            "selected_meshes": selected_meshes,
                        }
                    )

    for size in (5, 6):
        number = 0
        for relation in incidence.connected_posets(size):
            if not incidence.positive_definite_tits(size, relation):
                continue
            analyze_algebra(
                f"incidence_{size}_{number}",
                incidence.incidence_algebra(size, relation),
                incidence.starting_maps,
                "positive_definite_incidence_5_6",
            )
            number += 1

    corpus = load(
        "arrow_orbit_mesh_hall_corpus",
        ROOT / ".research-scratch/paper-conjecture-resolutions/magnitude-realizable-corpus.py",
    )
    for case in corpus.load_cases():
        analyze_algebra(
            f"corpus_{case.name}",
            corpus.algebra_from_config(case.config),
            corpus.starting_maps,
            "prior_bound_path_corpus",
        )

    layer = load(
        "arrow_orbit_mesh_hall_s5_layer",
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
            incidence.starting_maps,
            "s5_tested_corpus",
        )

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
    for family, edges in dynkin_edges.items():
        for orientation_mask in range(1 << len(edges)):
            analyze_algebra(
                f"dynkin_{family}_{orientation_mask}",
                source.oriented_dynkin_algebra(edges, orientation_mask),
                incidence.starting_maps,
                "all_orientations_D4_D8_E6_E8",
            )

    expected_algebras = {
        "positive_definite_incidence_5_6": 131,
        "prior_bound_path_corpus": 75,
        "s5_tested_corpus": 70,
        "all_orientations_D4_D8_E6_E8": 472,
    }
    assert {
        corpus_name: summary[(corpus_name, "algebras")]
        for corpus_name in expected_algebras
    } == expected_algebras
    assert all(
        summary[(corpus_name, "states")] == count
        for corpus_name, count in expected_algebras.items()
    )
    assert summary[("total", "arrows")] == 60446
    assert summary[("total", "meshes")] == 32708
    assert (
        summary[("total", "finite_orbits")] + summary[("total", "cyclic_orbits")]
        == 4051
    )
    assert minimum_single_orbit_slack == 1
    assert local_failure_states
    assert not expanded_failure_states
    assert not nonstrict_three_mesh_closures
    assert sum(branching_block_weight_profile.values()) == 622
    assert branching_block_weight_profile == Counter(
        {1: 32, 2: 65, 3: 64, 4: 78, 5: 186, 6: 1, 10: 68, 21: 128}
    )
    assert branching_block_length_profile == Counter(
        {2: 30, 3: 53, 4: 80, 5: 128, 6: 135, 7: 2, 8: 66, 14: 128}
    )
    assert branching_block_incidence_beta_profile == Counter(
        {
            2: 24,
            3: 2,
            4: 45,
            5: 6,
            6: 2,
            7: 64,
            8: 43,
            9: 35,
            10: 6,
            11: 64,
            15: 64,
            16: 130,
            17: 3,
            18: 4,
            20: 2,
            29: 128,
        }
    )
    assert branching_block_directed_edge_pairs == 66
    assert not nonpositive_branching_blocks
    assert not branch_tau_partition_mismatches
    assert cyclic_branching_block_quotients == [
        "incidence_6_28_terminal_0",
        "incidence_6_35_terminal_0",
    ]
    assert not cyclic_reduced_branching_block_quotients
    assert reduced_branching_block_edges == 0
    assert branching_block_self_return_states == [
        {"name": "incidence_6_28_terminal_0", "count": 1},
        {"name": "incidence_6_35_terminal_0", "count": 1},
    ]
    assert Counter(row["name"] for row in through_carrier_examples) == Counter(
        {
            "incidence_6_28_terminal_0": 1,
            "incidence_6_35_terminal_0": 1,
            "incidence_6_48_terminal_0": 1,
            "s5_S5_11.12.23.31_rad3+aa_terminal_0": 1,
        }
    )

    return {
        "schema_version": 5,
        "engine": "qpa Python binding 0.1.0 (source-faithful Rust port)",
        "field": "GF(2)",
        "module_side": "right",
        "path_composition": "left-to-right",
        "knitting": "uncapped",
        "algebras_by_corpus": expected_algebras,
        "terminal_states_by_corpus": {
            corpus_name: summary[(corpus_name, "states")]
            for corpus_name in expected_algebras
        },
        "arrows": summary[("total", "arrows")],
        "meshes": summary[("total", "meshes")],
        "finite_arrow_translation_orbits": summary[("total", "finite_orbits")],
        "cyclic_arrow_translation_orbits": summary[("total", "cyclic_orbits")],
        "minimum_single_orbit_slack": minimum_single_orbit_slack,
        "local_two_copy_matching_failure_count": len(local_failure_states),
        "local_two_copy_matching_failures": local_failure_states,
        "orbit_expanded_matching_failures": expanded_failure_states,
        "nonstrict_three_mesh_closures": nonstrict_three_mesh_closures,
        "three_mesh_maximum_deficiency_profile": serialize_counter(
            three_mesh_maximum_deficiency_profile
        ),
        "three_mesh_omitted_orbit_profile": serialize_counter(
            three_mesh_omitted_orbit_profile
        ),
        "proper_closure_boundary_profile": serialize_counter(
            proper_closure_boundary_profile
        ),
        "proper_closure_profile_by_corpus": serialize_counter(
            proper_closure_profile_by_corpus
        ),
        "proper_closure_examples": proper_closure_examples,
        "hook_cut_branching_blocks": {
            "weight_profile": serialize_counter(branching_block_weight_profile),
            "length_profile": serialize_counter(branching_block_length_profile),
            "incidence_beta_profile": serialize_counter(
                branching_block_incidence_beta_profile
            ),
            "topology_profile": serialize_counter(branching_block_topology_profile),
            "directed_mixed_hook_edge_pairs": branching_block_directed_edge_pairs,
            "directed_mixed_hook_occurrences": (
                branching_block_directed_edge_occurrences
            ),
            "nonpositive_blocks": nonpositive_branching_blocks,
            "tau_block_partition_mismatch_count": len(
                branch_tau_partition_mismatches
            ),
            "tau_block_partition_mismatches": branch_tau_partition_mismatches,
            "directed_cycle_state_count": len(cyclic_branching_block_quotients),
            "directed_cycle_states": cyclic_branching_block_quotients,
            "reduced_directed_edge_count": reduced_branching_block_edges,
            "reduced_directed_cycle_state_count": len(
                cyclic_reduced_branching_block_quotients
            ),
            "reduced_directed_cycle_states": (
                cyclic_reduced_branching_block_quotients
            ),
            "reduced_self_return_count": reduced_branching_block_self_returns,
            "reduced_self_return_states": branching_block_self_return_states,
            "empty_carrier_profile": serialize_counter(empty_carrier_profile),
            "through_carrier_examples": through_carrier_examples,
            "extrema_boundary_profile": serialize_counter(
                branching_block_extrema_boundary_profile
            ),
        },
        "local_curvature_profile": serialize_counter(curvature_profile),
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
