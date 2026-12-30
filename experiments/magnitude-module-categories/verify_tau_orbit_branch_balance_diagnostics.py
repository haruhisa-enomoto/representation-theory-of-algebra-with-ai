#!/usr/bin/env python3
"""Verify tau-orbit and maximal three-arm-block balance diagnostics.

For a terminal AR mesh ending at X, let p_X and q_X count its monic left and
right arms.  This verifier tests two one-colour balances on each tau orbit and
the stronger prefix/suffix balances on each maximal consecutive block of
three-arm meshes.  It also tests that every nonempty three-arm block has
strictly positive total surplus sum(q_X-p_X-1).  Finally, it constructs the
two colour-incidence multigraphs and tests their Euler identities, forest
profiles, and the two-fold component--orbit Hall graph.

The exact scope is GF(2), right modules, uncapped QPA knitting, and the four
corpus families assembled in ``verify()`` below.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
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


PHASE_ONE_STATES = frozenset(
    {
        ((0, 0), (0, 3), (0, 1)),
        ((0, 1), (0, 3), (0, 2)),
        ((0, 1), (0, 3), (0, 3)),
        ((0, 1), (0, 3), (1, 3)),
        ((0, 1), (1, 3), (0, 2)),
        ((0, 2), (0, 2), (0, 2)),
        ((0, 2), (0, 2), (0, 3)),
        ((0, 2), (0, 3), (0, 3)),
        ((0, 2), (0, 3), (1, 3)),
        ((0, 2), (1, 3), (0, 3)),
        ((0, 2), (1, 3), (1, 3)),
        ((0, 2), (2, 3), (0, 3)),
        ((0, 3), (0, 3), (0, 3)),
        ((0, 3), (0, 3), (1, 3)),
        ((0, 3), (0, 3), (2, 3)),
        ((0, 3), (1, 2), (0, 2)),
        ((0, 3), (1, 2), (0, 3)),
        ((0, 3), (1, 3), (0, 3)),
        ((0, 3), (1, 3), (1, 3)),
        ((0, 3), (1, 3), (2, 3)),
        ((1, 2), (0, 2), (0, 3)),
        ((1, 2), (0, 3), (1, 3)),
        ((1, 3), (1, 2), (0, 3)),
        ((1, 3), (1, 3), (1, 3)),
        ((1, 3), (1, 3), (2, 3)),
    }
)

EXPECTED_MULTI_ZERO_GAP_PROFILE = Counter(
    {
        (
            ((0, 0), (0, 3), (0, 1), (1, 3)),
            (0, 3, 0),
        ): 1,
        (
            ((0, 1), (1, 3), (0, 2), (2, 3)),
            (0, 3, 0),
        ): 1,
        (
            ((0, 2), (2, 3), (0, 3), (3, 3)),
            (0, 3, 0),
        ): 1,
        (
            ((0, 0), (0, 3), (1, 2), (0, 2), (2, 3)),
            (0, 2, 2, 0),
        ): 1,
        (
            ((0, 0), (0, 3), (1, 2), (0, 3), (3, 3)),
            (0, 2, 2, 0),
        ): 1,
        (
            ((0, 1), (1, 3), (1, 2), (0, 3), (3, 3)),
            (0, 2, 2, 0),
        ): 1,
    }
)

EXPECTED_MONIC_INCIDENCE_COMPONENT_PROFILE = Counter(
    {
        (1, 0, 0): 1007,
        (2, 1, 0): 818,
        (3, 2, 0): 777,
        (4, 3, 0): 467,
        (5, 4, 0): 161,
        (6, 5, 0): 241,
        (7, 6, 0): 442,
        (8, 7, 0): 1488,
        (9, 8, 0): 175,
        (10, 9, 0): 250,
        (11, 10, 0): 224,
        (12, 11, 0): 177,
        (13, 12, 0): 97,
        (14, 13, 0): 16,
        (15, 14, 0): 3,
        (16, 15, 0): 2,
        (18, 17, 0): 1,
        (19, 18, 0): 1,
    }
)

EXPECTED_EPIC_INCIDENCE_COMPONENT_PROFILE = Counter(
    {
        (1, 0, 0): 978,
        (2, 1, 0): 823,
        (3, 2, 0): 771,
        (4, 3, 0): 466,
        (5, 4, 0): 161,
        (6, 5, 0): 240,
        (7, 6, 0): 449,
        (8, 7, 0): 1493,
        (9, 8, 0): 174,
        (10, 9, 0): 250,
        (11, 10, 0): 224,
        (12, 11, 0): 177,
        (13, 12, 0): 97,
        (14, 13, 0): 16,
        (15, 14, 0): 3,
        (16, 15, 0): 2,
        (18, 17, 0): 1,
        (19, 18, 0): 1,
    }
)


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


source = load("tau_orbit_balance_source", SOURCE)


def active_records(state, records):
    cursors = Counter()
    result = defaultdict(list)
    for source_index, target_index in state.arrows:
        pair = (source_index, target_index)
        occurrence = cursors[pair]
        cursors[pair] += 1
        result[pair].append(records[pair][occurrence])
    return result


def mesh_types(state, records):
    active = active_records(state, records)
    answer = {}
    for target, tau_target in state.tau:
        incoming = sorted(pair for pair in state.arrows if pair[1] == target)
        outgoing = [(tau_target, source_index) for source_index, _ in incoming]
        p_value = sum(active[pair][0]["kind"] == "mono" for pair in outgoing)
        q_value = sum(active[pair][0]["kind"] == "mono" for pair in incoming)
        answer[target] = (len(incoming), p_value, q_value)
    return answer


def incidence_graph(state, records, kind):
    """Return the component profile and assignment for one map kind.

    Arrow occurrences are joined across opposite arms of two-middle meshes.
    At a three-middle mesh, every incident arm of the selected kind is joined
    to a new incidence vertex.  Summand and arrow multiplicities are retained.
    """

    assert kind in {"mono", "epi"}

    active = active_records(state, records)
    cursors = Counter()
    occurrence_nodes = []
    kinds = {}
    for source_index, target_index in state.arrows:
        pair = (source_index, target_index)
        occurrence = cursors[pair]
        cursors[pair] += 1
        node = ("arrow", source_index, target_index, occurrence)
        occurrence_nodes.append(node)
        kinds[node] = active[pair][occurrence]["kind"]
    all_arrow_nodes = set(occurrence_nodes)
    selected_arrow_nodes = {node for node in occurrence_nodes if kinds[node] == kind}
    vertices = set(selected_arrow_nodes)
    edges = []

    def join(left, right):
        vertices.update((left, right))
        edges.append((left, right))

    for target, tau_target in state.tau:
        incoming = sorted(
            (node for node in occurrence_nodes if node[2] == target),
            key=repr,
        )
        upper = [("arrow", tau_target, node[1], node[3]) for node in incoming]
        assert all(node in all_arrow_nodes for node in upper)
        alpha = len(incoming)
        if alpha == 2:
            for index in range(2):
                left = upper[index]
                right = incoming[1 - index]
                if left in selected_arrow_nodes and right in selected_arrow_nodes:
                    join(left, right)
        elif alpha == 3:
            incident = {
                node for node in incoming + upper if node in selected_arrow_nodes
            }
            if incident:
                mesh = ("mesh", target)
                for arrow in incident:
                    join(mesh, arrow)

    adjacency = defaultdict(set)
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    unseen = set(vertices)
    profile = []
    component_of = {}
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
        edge_count = sum(
            left in component and right in component for left, right in edges
        )
        component_label = (kind, len(profile))
        component_of.update((vertex, component_label) for vertex in component)
        profile.append((len(component), edge_count, edge_count - len(component) + 1))
    return {
        "profile": tuple(sorted(profile)),
        "component_of": component_of,
    }


def incidence_forest_profile(state, records, kind):
    """Return component (vertices, edges, cycle rank) rows for one map kind."""

    return incidence_graph(state, records, kind)["profile"]


def monic_incidence_forest_profile(state, records):
    """Return component profiles for the monic incidence graph."""

    return incidence_forest_profile(state, records, "mono")


def epic_incidence_forest_profile(state, records):
    """Return component profiles for the epic incidence graph."""

    return incidence_forest_profile(state, records, "epi")


def maximum_matching(edges):
    right_to_left = {}

    def augment(left, seen):
        for right in sorted(edges[left], key=repr):
            if right in seen:
                continue
            seen.add(right)
            incumbent = right_to_left.get(right)
            if incumbent is None or augment(incumbent, seen):
                right_to_left[right] = left
                return True
        return False

    return sum(augment(left, set()) for left in edges)


def bipartite_component_profile(edges):
    """Return (left, right, edges, cycle rank) for every graph component."""

    adjacency = defaultdict(set)
    vertices = set()
    for left, neighbors in edges.items():
        left_vertex = ("left", left)
        vertices.add(left_vertex)
        for right in neighbors:
            right_vertex = ("right", right)
            vertices.add(right_vertex)
            adjacency[left_vertex].add(right_vertex)
            adjacency[right_vertex].add(left_vertex)
    unseen = set(vertices)
    profile = []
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
        left_count = sum(vertex[0] == "left" for vertex in component)
        right_count = len(component) - left_count
        edge_count = sum(
            len(adjacency[vertex])
            for vertex in component
            if vertex[0] == "left"
        )
        profile.append(
            (
                left_count,
                right_count,
                edge_count,
                edge_count - left_count - right_count + 1,
            )
        )
    return tuple(sorted(profile))


def component_orbit_hall_profile(state, records, component_maps, types):
    """Match two boundary demands per finite arrow orbit into graph resources."""

    correction = {
        target: ("correction", target)
        for target, mesh_type in types.items()
        if mesh_type in {(3, 0, 0), (3, 3, 3)}
    }
    active = active_records(state, records)
    inverse_tau = {source: target for target, source in state.tau}
    occurrence_cursors = Counter()
    edges = {}
    orbit_number = 0
    for cyclic, orbit in source.incidence.arrow_orbits(state):
        if cyclic:
            continue
        candidates = set()
        for pair in orbit:
            occurrence = occurrence_cursors[pair]
            kind = active[pair][occurrence]["kind"]
            arrow = ("arrow", pair[0], pair[1], occurrence)
            candidates.add(component_maps[kind][arrow])
            if pair[1] in correction:
                candidates.add(correction[pair[1]])
            upper_mesh = inverse_tau.get(pair[0])
            if upper_mesh in correction:
                candidates.add(correction[upper_mesh])
        for pair in orbit:
            occurrence_cursors[pair] += 1
        edges[(orbit_number, 0)] = candidates
        edges[(orbit_number, 1)] = candidates
        orbit_number += 1
    resources = set().union(*edges.values()) if edges else set()
    return {
        "demands": len(edges),
        "resources": len(resources),
        "minimum_degree": min(map(len, edges.values()), default=None),
        "matching": maximum_matching(edges),
        "component_profile": bipartite_component_profile(edges),
    }


def mono_weight(mesh_type):
    alpha, p_value, q_value = mesh_type
    if alpha != 3:
        return 0
    if p_value == 0 and q_value > 0:
        return 1
    if p_value >= 2:
        return -1
    return 0


def epi_weight(mesh_type):
    alpha, p_value, q_value = mesh_type
    if alpha != 3:
        return 0
    if q_value == 3 and p_value < 3:
        return 1
    if p_value == 0 and q_value <= 1:
        return -1
    return 0


def surplus(mesh_type):
    alpha, p_value, q_value = mesh_type
    return q_value - p_value - 1 if alpha == 3 else 0


def linear_blocks(ordered_types):
    blocks = []
    current = []
    for mesh_type in ordered_types:
        if mesh_type is not None and mesh_type[0] == 3:
            current.append(mesh_type)
        elif current:
            blocks.append(tuple(current))
            current = []
    if current:
        blocks.append(tuple(current))
    return blocks


def tau_orbits(state):
    tau = dict(state.tau)
    inverse_tau = {tau_target: target for target, tau_target in state.tau}
    unseen = set(state.projectives) | set(state.injectives)
    unseen.update(vertex for pair in state.arrows for vertex in pair)
    unseen.update(vertex for pair in state.tau for vertex in pair)
    answer = []
    while unseen:
        seed = unseen.pop()
        orbit = {seed}
        pending = [seed]
        while pending:
            vertex = pending.pop()
            for other in (tau.get(vertex), inverse_tau.get(vertex)):
                if other is not None and other not in orbit:
                    orbit.add(other)
                    unseen.discard(other)
                    pending.append(other)
        starts = [vertex for vertex in orbit if vertex not in inverse_tau]
        if starts:
            cursor = starts[0]
            ordered = []
            while cursor is not None:
                ordered.append(cursor)
                cursor = tau.get(cursor)
            answer.append((False, tuple(ordered)))
        else:
            cursor = min(orbit)
            ordered = []
            while not ordered or cursor != ordered[0]:
                ordered.append(cursor)
                cursor = tau[cursor]
            answer.append((True, tuple(ordered)))
    return answer


def cyclic_blocks(ordered_types):
    if all(mesh_type is not None and mesh_type[0] == 3 for mesh_type in ordered_types):
        return [tuple(ordered_types)]
    break_index = next(
        index
        for index, mesh_type in enumerate(ordered_types)
        if mesh_type is None or mesh_type[0] != 3
    )
    rotated = ordered_types[break_index + 1 :] + ordered_types[: break_index + 1]
    return linear_blocks(rotated)


def simple_type(mesh_type):
    return (mesh_type[1], mesh_type[2])


def transport_gap(left_type, right_type):
    return left_type[1] - right_type[0]


def phase_certificate(triple_profile, quadruple_profile):
    """Check the fixed binary three-mesh potential suggested by exact data."""

    states = set(triple_profile)
    edges = set()
    for quadruple in quadruple_profile:
        source_state = quadruple[:3]
        target_state = quadruple[1:]
        states.update((source_state, target_state))
        edges.add(
            (
                source_state,
                target_state,
                transport_gap(quadruple[2], quadruple[3]) - 1,
            )
        )

    internal_weight = {
        state: transport_gap(state[0], state[1]) + transport_gap(state[1], state[2]) - 2
        for state in states
    }
    phase = {state: int(state in PHASE_ONE_STATES) for state in states}
    initial_failures = [
        (state, internal_weight[state], phase[state])
        for state in states
        if internal_weight[state] < phase[state] - 1
    ]
    shift_failures = [
        (source_state, target_state, weight, phase[source_state], phase[target_state])
        for source_state, target_state, weight in edges
        if weight < phase[target_state] - phase[source_state]
    ]
    return {
        "state_count": len(states),
        "shift_count": len(edges),
        "phase_one_states": sorted(PHASE_ONE_STATES, key=repr),
        "unobserved_phase_one_states": sorted(PHASE_ONE_STATES - states, key=repr),
        "internal_weight_profile": serialize_counter(Counter(internal_weight.values())),
        "initial_failures": initial_failures,
        "shift_failures": shift_failures,
    }


def record_block(name, cyclic, block, summary):
    mono_values = [mono_weight(mesh_type) for mesh_type in block]
    epi_values = [epi_weight(mesh_type) for mesh_type in block]
    total_surplus = sum(surplus(mesh_type) for mesh_type in block)
    summary["blocks"] += 1
    summary["block_length_profile"][len(block)] += 1
    summary["block_slack_profile"][(sum(mono_values), sum(epi_values))] += 1
    transport_gaps = tuple(
        block[index][2] - block[index + 1][1] for index in range(len(block) - 1)
    )
    if cyclic and len(block) > 1:
        transport_gaps += (block[-1][2] - block[0][1],)
    if any(gap < 0 for gap in transport_gaps):
        summary["negative_transport_gap_failures"].append(
            (name, cyclic, block, transport_gaps)
        )
    if not cyclic:
        simple_block = tuple(simple_type(mesh_type) for mesh_type in block)
        for index in range(len(simple_block) - 2):
            summary["typed_triple_profile"][simple_block[index : index + 3]] += 1
        for index in range(len(simple_block) - 3):
            summary["typed_quadruple_profile"][simple_block[index : index + 4]] += 1
        summary["transport_gap_profile"][
            (
                block[0][1],
                block[-1][2],
                len(block),
                sum(transport_gaps),
                min(transport_gaps, default=None),
            )
        ] += 1
        if transport_gaps.count(0) >= 2:
            summary["multi_zero_gap_profile"][(simple_block, transport_gaps)] += 1
        if any(
            sum(transport_gaps[:stop]) < stop - 1
            for stop in range(1, len(transport_gaps) + 1)
        ):
            summary["transport_parenthesis_failures"].append(
                (name, block, transport_gaps)
            )
        if any(
            sum(transport_gaps[start:stop]) < stop - start - 1
            for start in range(len(transport_gaps))
            for stop in range(start + 1, len(transport_gaps) + 1)
        ):
            summary["transport_interval_failures"].append((name, block, transport_gaps))
        endpoint_difference = block[-1][2] - block[0][1]
        if block[0][1] > 1 or block[-1][2] < 2 or endpoint_difference < 2:
            summary["block_endpoint_failures"].append((name, block, transport_gaps))
        if endpoint_difference == 2 and sum(transport_gaps) < len(block) - 1:
            summary["endpoint_strictness_failures"].append(
                (name, block, transport_gaps)
            )
    if cyclic and len(block) > 0:
        mono_prefix_ok = sum(mono_values) >= 0
        epi_suffix_ok = sum(epi_values) >= 0
    else:
        mono_prefix_ok = all(
            sum(mono_values[: stop + 1]) >= 0 for stop in range(len(block))
        )
        epi_suffix_ok = all(sum(epi_values[start:]) >= 0 for start in range(len(block)))
    if not mono_prefix_ok:
        summary["block_mono_prefix_failures"].append((name, cyclic, block))
    if not epi_suffix_ok:
        summary["block_epi_suffix_failures"].append((name, cyclic, block))
    if total_surplus <= 0:
        summary["nonpositive_block_failures"].append(
            (name, cyclic, total_surplus, block)
        )


def analyze_algebra(name, algebra, starting_maps, corpus_name, summary):
    modules, lengths, _vectors, initial = source.incidence.terminal.initial_state(
        algebra, starting_maps=starting_maps
    )
    records = source.incidence.map_records(modules)
    summary["algebras"][corpus_name] += 1
    for terminal_number, state in enumerate(
        source.incidence.terminal_states(initial, lengths)
    ):
        state_name = f"{name}_terminal_{terminal_number}"
        summary["states"][corpus_name] += 1
        monic_graph = incidence_graph(state, records, "mono")
        incidence_profile = monic_graph["profile"]
        summary["monic_incidence_components"] += len(incidence_profile)
        summary["monic_incidence_component_profile"].update(incidence_profile)
        if any(row[2] != 0 for row in incidence_profile):
            summary["monic_incidence_cycle_failures"].append(
                (state_name, incidence_profile)
            )
        epic_graph = incidence_graph(state, records, "epi")
        epic_incidence_profile = epic_graph["profile"]
        summary["epic_incidence_components"] += len(epic_incidence_profile)
        summary["epic_incidence_component_profile"].update(epic_incidence_profile)
        if any(row[2] != 0 for row in epic_incidence_profile):
            summary["epic_incidence_cycle_failures"].append(
                (state_name, epic_incidence_profile)
            )
        types = mesh_types(state, records)
        hall_profile = component_orbit_hall_profile(
            state,
            records,
            {
                "mono": monic_graph["component_of"],
                "epi": epic_graph["component_of"],
            },
            types,
        )
        summary["component_orbit_hall_demands"] += hall_profile["demands"]
        summary["component_orbit_hall_resources"] += hall_profile["resources"]
        summary["component_orbit_hall_minimum_degree_profile"][
            hall_profile["minimum_degree"]
        ] += 1
        if hall_profile["matching"] != hall_profile["demands"]:
            summary["component_orbit_hall_failures"].append((state_name, hall_profile))
        three_types = [mesh_type for mesh_type in types.values() if mesh_type[0] == 3]
        boundary_arrows = sum(
            target in state.projectives for _source, target in state.arrows
        )
        monic_euler_value = (
            len(incidence_profile)
            - sum(row[2] for row in incidence_profile)
            - boundary_arrows
            + three_types.count((3, 3, 3))
        )
        epic_euler_value = (
            len(epic_incidence_profile)
            - sum(row[2] for row in epic_incidence_profile)
            - boundary_arrows
            + three_types.count((3, 0, 0))
        )
        expected_monic_balance = sum(
            mono_weight(mesh_type) for mesh_type in three_types
        )
        expected_epic_balance = sum(epi_weight(mesh_type) for mesh_type in three_types)
        if (monic_euler_value, epic_euler_value) != (
            expected_monic_balance,
            expected_epic_balance,
        ):
            summary["incidence_euler_failures"].append(
                (
                    state_name,
                    monic_euler_value,
                    expected_monic_balance,
                    epic_euler_value,
                    expected_epic_balance,
                )
            )
        for cyclic, ordered_vertices in tau_orbits(state):
            ordered_types = [types.get(vertex) for vertex in ordered_vertices]
            three_types = [
                mesh_type
                for mesh_type in ordered_types
                if mesh_type is not None and mesh_type[0] == 3
            ]
            summary["orbits"] += 1
            if cyclic:
                summary["cyclic_orbits"] += 1
            mono_total = sum(mono_weight(mesh_type) for mesh_type in three_types)
            epi_total = sum(epi_weight(mesh_type) for mesh_type in three_types)
            summary["orbit_slack_profile"][(mono_total, epi_total)] += 1
            if mono_total < 0 or epi_total < 0:
                summary["orbit_balance_failures"].append(
                    (state_name, cyclic, mono_total, epi_total, three_types)
                )
            if three_types and mono_total + epi_total <= 0:
                summary["nonpositive_orbit_failures"].append(
                    (state_name, cyclic, mono_total, epi_total, three_types)
                )
            if not cyclic:
                running = 0
                for mesh_type in ordered_types:
                    if mesh_type is not None:
                        running += mono_weight(mesh_type)
                    if running < 0:
                        summary["finite_orbit_mono_prefix_failures"].append(
                            (state_name, ordered_types)
                        )
                        break
                running = 0
                for mesh_type in reversed(ordered_types):
                    if mesh_type is not None:
                        running += epi_weight(mesh_type)
                    if running < 0:
                        summary["finite_orbit_epi_suffix_failures"].append(
                            (state_name, ordered_types)
                        )
                        break
                blocks = linear_blocks(ordered_types)
            else:
                blocks = cyclic_blocks(ordered_types)
            if len(blocks) > 1:
                summary["multiple_block_orbit_failures"].append(
                    (state_name, cyclic, ordered_types)
                )
            for block in blocks:
                record_block(
                    state_name,
                    cyclic and len(block) == len(ordered_types),
                    block,
                    summary,
                )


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


def serialize_counter(counter):
    return {
        str(key): value
        for key, value in sorted(counter.items(), key=lambda item: str(item[0]))
    }


def verify():
    summary = {
        "algebras": Counter(),
        "states": Counter(),
        "orbits": 0,
        "cyclic_orbits": 0,
        "blocks": 0,
        "orbit_slack_profile": Counter(),
        "block_slack_profile": Counter(),
        "block_length_profile": Counter(),
        "transport_gap_profile": Counter(),
        "multi_zero_gap_profile": Counter(),
        "monic_incidence_components": 0,
        "monic_incidence_component_profile": Counter(),
        "monic_incidence_cycle_failures": [],
        "epic_incidence_components": 0,
        "epic_incidence_component_profile": Counter(),
        "epic_incidence_cycle_failures": [],
        "incidence_euler_failures": [],
        "component_orbit_hall_demands": 0,
        "component_orbit_hall_resources": 0,
        "component_orbit_hall_minimum_degree_profile": Counter(),
        "component_orbit_hall_failures": [],
        "typed_triple_profile": Counter(),
        "typed_quadruple_profile": Counter(),
        "orbit_balance_failures": [],
        "nonpositive_orbit_failures": [],
        "finite_orbit_mono_prefix_failures": [],
        "finite_orbit_epi_suffix_failures": [],
        "block_mono_prefix_failures": [],
        "block_epi_suffix_failures": [],
        "nonpositive_block_failures": [],
        "multiple_block_orbit_failures": [],
        "negative_transport_gap_failures": [],
        "transport_parenthesis_failures": [],
        "transport_interval_failures": [],
        "block_endpoint_failures": [],
        "endpoint_strictness_failures": [],
    }

    for size in (5, 6):
        number = 0
        for relation in source.incidence.connected_posets(size):
            if not source.incidence.positive_definite_tits(size, relation):
                continue
            analyze_algebra(
                f"incidence_{size}_{number}",
                source.incidence.incidence_algebra(size, relation),
                source.incidence.starting_maps,
                "positive_definite_incidence_5_6",
                summary,
            )
            number += 1

    corpus = load(
        "tau_orbit_balance_corpus",
        ROOT
        / ".research-scratch/paper-conjecture-resolutions/magnitude-realizable-corpus.py",
    )
    for case in corpus.load_cases():
        analyze_algebra(
            f"corpus_{case.name}",
            corpus.algebra_from_config(case.config),
            corpus.starting_maps,
            "prior_bound_path_corpus",
            summary,
        )

    layer = load(
        "tau_orbit_balance_s5_layer",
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
            source.incidence.starting_maps,
            "s5_tested_corpus",
            summary,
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
    for name, edges in dynkin_edges.items():
        for orientation_mask in range(1 << len(edges)):
            analyze_algebra(
                f"dynkin_{name}_{orientation_mask}",
                oriented_dynkin_algebra(edges, orientation_mask),
                source.incidence.starting_maps,
                "all_orientations_D4_D8_E6_E8",
                summary,
            )

    phase = phase_certificate(
        summary["typed_triple_profile"], summary["typed_quadruple_profile"]
    )
    assert summary["multi_zero_gap_profile"] == EXPECTED_MULTI_ZERO_GAP_PROFILE
    assert (
        summary["monic_incidence_component_profile"]
        == EXPECTED_MONIC_INCIDENCE_COMPONENT_PROFILE
    )
    assert (
        summary["epic_incidence_component_profile"]
        == EXPECTED_EPIC_INCIDENCE_COMPONENT_PROFILE
    )
    assert not summary["monic_incidence_cycle_failures"]
    assert not summary["epic_incidence_cycle_failures"]
    assert not summary["incidence_euler_failures"]
    assert summary["component_orbit_hall_demands"] == 8056
    assert summary["component_orbit_hall_resources"] == 13024
    assert not summary["component_orbit_hall_failures"]
    return {
        "schema_version": 2,
        "engine": "qpa Python binding (source-faithful Rust port)",
        "field": "GF(2)",
        "module_side": "right",
        "path_composition": "left-to-right",
        "knitting": "uncapped",
        "algebras_by_corpus": dict(summary["algebras"]),
        "terminal_states_by_corpus": dict(summary["states"]),
        "tau_orbits": summary["orbits"],
        "cyclic_tau_orbits": summary["cyclic_orbits"],
        "maximal_three_arm_blocks": summary["blocks"],
        "orbit_slack_profile": serialize_counter(summary["orbit_slack_profile"]),
        "block_slack_profile": serialize_counter(summary["block_slack_profile"]),
        "block_length_profile": serialize_counter(summary["block_length_profile"]),
        "transport_gap_profile": serialize_counter(summary["transport_gap_profile"]),
        "multi_zero_gap_profile": serialize_counter(summary["multi_zero_gap_profile"]),
        "monic_incidence_components": summary["monic_incidence_components"],
        "monic_incidence_component_profile": serialize_counter(
            summary["monic_incidence_component_profile"]
        ),
        "epic_incidence_components": summary["epic_incidence_components"],
        "epic_incidence_component_profile": serialize_counter(
            summary["epic_incidence_component_profile"]
        ),
        "component_orbit_hall": {
            "demands": summary["component_orbit_hall_demands"],
            "resources": summary["component_orbit_hall_resources"],
            "minimum_degree_profile": serialize_counter(
                summary["component_orbit_hall_minimum_degree_profile"]
            ),
        },
        "three_mesh_phase_certificate": phase,
        "failures": {
            key: summary[key]
            for key in (
                "orbit_balance_failures",
                "nonpositive_orbit_failures",
                "finite_orbit_mono_prefix_failures",
                "finite_orbit_epi_suffix_failures",
                "block_mono_prefix_failures",
                "block_epi_suffix_failures",
                "nonpositive_block_failures",
                "multiple_block_orbit_failures",
                "negative_transport_gap_failures",
                "transport_parenthesis_failures",
                "transport_interval_failures",
                "block_endpoint_failures",
                "endpoint_strictness_failures",
                "monic_incidence_cycle_failures",
                "epic_incidence_cycle_failures",
                "incidence_euler_failures",
                "component_orbit_hall_failures",
            )
        }
        | {
            "phase_initial_failures": phase["initial_failures"],
            "phase_shift_failures": phase["shift_failures"],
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
