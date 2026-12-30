"""Verify all DK-rejection terminals of Iyama IV, Example XDE(3)."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.ar_knitting_qpa import isomorphism_class_index, knit_indecomposables  # noqa: E402


def path(parent, labels):
    value = parent.generator(labels[0])
    for label in labels[1:]:
        value = value * parent.generator(label)
    return value


@dataclass(frozen=True)
class State:
    active: frozenset[int]
    arrows: tuple[tuple[int, int], ...]
    tau: tuple[tuple[int, int], ...]
    projectives: frozenset[int]
    injectives: frozenset[int]


def iyama_algebra():
    import qpa

    quiver = qpa.Quiver(
        ["1", "2"],
        [("1", "1", "b"), ("1", "2", "a"), ("2", "1", "c")],
    )
    parent = qpa.PathAlgebra(qpa.Field.prime(2), quiver)
    return parent.quotient(
        [
            path(parent, ["a", "c"]) - path(parent, ["b", "b"]),
            path(parent, ["b", "b", "b", "b"]),
            path(parent, ["c", "a"]) - path(parent, ["c", "b", "a"]),
        ]
    )


def initial_state(algebra, starting_maps=None):
    knitting = knit_indecomposables(algebra)
    if not knitting.exhausted:
        raise RuntimeError("knitting cap")
    modules = list(knitting.modules)
    arrows = []
    tau = {}
    if starting_maps is None:
        starting_maps = lambda module: module.irreducible_morphisms_starting_in()
    for source, module in enumerate(modules):
        for mapping in starting_maps(module):
            target = isomorphism_class_index(modules, mapping.range)
            if target is None:
                raise RuntimeError("missing AR endpoint")
            arrows.append((source, target))
    for target, module in enumerate(modules):
        if module.is_projective:
            continue
        sequence = module.almost_split_sequence()
        source = isomorphism_class_index(modules, sequence[0].source)
        if source is None:
            raise RuntimeError("missing tau endpoint")
        tau[target] = source
    state = State(
        active=frozenset(range(len(modules))),
        arrows=tuple(sorted(arrows)),
        tau=tuple(sorted(tau.items())),
        projectives=frozenset(i for i, module in enumerate(modules) if module.is_projective),
        injectives=frozenset(i for i, module in enumerate(modules) if module.is_injective),
    )
    lengths = tuple(sum(int(x) for x in module.dimension_vector) for module in modules)
    vectors = tuple(tuple(int(x) for x in module.dimension_vector) for module in modules)
    return modules, lengths, vectors, state


def reject(state: State, vertex: int) -> State:
    incoming = [left for left, right in state.arrows if right == vertex]
    outgoing = [right for left, right in state.arrows if left == vertex]
    if len(incoming) != 1 or len(outgoing) != 1:
        raise RuntimeError(("bad PI valency", vertex, incoming, outgoing))
    radical = incoming[0]
    quotient = outgoing[0]
    tau = dict(state.tau)
    if tau.get(quotient) != radical:
        raise RuntimeError(("missing rejected mesh", vertex, radical, quotient, tau.get(quotient)))
    del tau[quotient]
    return State(
        active=state.active - {vertex},
        arrows=tuple((left, right) for left, right in state.arrows if vertex not in (left, right)),
        tau=tuple(sorted(tau.items())),
        projectives=(state.projectives - {vertex}) | {quotient},
        injectives=(state.injectives - {vertex}) | {radical},
    )


def has_oriented_cycle(state: State) -> bool:
    outgoing = {vertex: [] for vertex in state.active}
    for left, right in state.arrows:
        outgoing[left].append(right)
    color = {vertex: 0 for vertex in state.active}

    def visit(vertex: int) -> bool:
        color[vertex] = 1
        for target in outgoing[vertex]:
            if color[target] == 1 or (color[target] == 0 and visit(target)):
                return True
        color[vertex] = 2
        return False

    return any(color[vertex] == 0 and visit(vertex) for vertex in state.active)


def slot_matching_size(state: State) -> int:
    choices = []
    for source, target in state.arrows:
        available = []
        if source not in state.injectives:
            available.append(("source", source))
        if target not in state.projectives:
            available.append(("target", target))
        choices.append(available)
    token_to_arrow = {}

    def augment(arrow: int, seen: set[tuple[str, int]]) -> bool:
        for token in choices[arrow]:
            if token in seen:
                continue
            seen.add(token)
            incumbent = token_to_arrow.get(token)
            if incumbent is None or augment(incumbent, seen):
                token_to_arrow[token] = arrow
                return True
        return False

    return sum(augment(arrow, set()) for arrow in range(len(choices)))


def profile(state: State, rank: int):
    mesh_indegrees = Counter()
    beta = 0
    for target, _source in state.tau:
        incoming = [left for left, right in state.arrows if right == target]
        mesh_indegrees[len(incoming)] += 1
        beta = max(beta, sum(left not in state.projectives for left in incoming))
    tau = dict(state.tau)
    seen = set()
    stable_vertices = set()
    for vertex in state.active:
        if vertex in seen:
            continue
        path = {}
        current = vertex
        while current in tau and current not in seen and current not in path:
            path[current] = len(path)
            current = tau[current]
        if current in path:
            cycle_start = path[current]
            stable_vertices.update(
                item for item, position in path.items() if position >= cycle_start
            )
        seen.update(path)

    stable_neighbors = {vertex: set() for vertex in stable_vertices}
    cross_arrows = []
    for left, right in state.arrows:
        if left in stable_vertices and right in stable_vertices:
            stable_neighbors[left].add(right)
            stable_neighbors[right].add(left)
        elif (left in stable_vertices) != (right in stable_vertices):
            cross_arrows.append((left, right))
    stable_components = []
    stable_seen = set()
    for vertex in sorted(stable_vertices):
        if vertex in stable_seen:
            continue
        component = set()
        pending = [vertex]
        while pending:
            current = pending.pop()
            if current in component:
                continue
            component.add(current)
            pending.extend(stable_neighbors[current] - component)
        stable_seen.update(component)
        internal_arrows = sum(
            left in component and right in component for left, right in state.arrows
        )
        incident_cross = sum(
            (left in component) != (right in component) for left, right in cross_arrows
        )
        stable_components.append(
            {
                "N": len(component),
                "A": internal_arrows,
                "chi": 2 * len(component) - internal_arrows,
                "cross": incident_cross,
            }
        )

    tau_orbits = []
    orbit_of = {}
    for vertex in sorted(stable_vertices):
        if vertex in orbit_of:
            continue
        orbit = []
        current = vertex
        while current not in orbit_of and current not in orbit:
            orbit.append(current)
            current = tau[current]
        orbit_index = len(tau_orbits)
        tau_orbits.append(tuple(sorted(orbit)))
        for item in orbit:
            orbit_of[item] = orbit_index
    orbit_edges = Counter(
        tuple(sorted((orbit_of[left], orbit_of[right])))
        for left, right in state.arrows
        if left in stable_vertices and right in stable_vertices
    )
    orbit_degrees = Counter()
    for left, right in orbit_edges:
        if left == right:
            orbit_degrees[left] += 2
        else:
            orbit_degrees[left] += 1
            orbit_degrees[right] += 1

    transient_vertices = state.active - stable_vertices
    transient_arrows = sum(
        left in transient_vertices and right in transient_vertices
        for left, right in state.arrows
    )
    transient_meshes = sum(target in transient_vertices for target in tau)
    return {
        "N": len(state.active),
        "A": len(state.arrows),
        "slot_matching": slot_matching_size(state),
        "E": len(state.tau),
        "S": 2 * len(state.tau) - len(state.arrows),
        "rank_check": len(state.active) - len(state.tau),
        "P": len(state.projectives),
        "I": len(state.injectives),
        "PI": len(state.projectives & state.injectives),
        "mesh_indegrees": dict(sorted(mesh_indegrees.items())),
        "beta": beta,
        "oriented_cycle": has_oriented_cycle(state),
        "stable_N": len(stable_vertices),
        "stable_components": stable_components,
        "stable_tau_orbit_sizes": sorted(map(len, tau_orbits)),
        "stable_orbit_edge_multiplicities": sorted(orbit_edges.values()),
        "stable_orbit_degrees": sorted(orbit_degrees.values()),
        "cross_arrows": len(cross_arrows),
        "transient": {
            "N": len(transient_vertices),
            "A": transient_arrows,
            "E": transient_meshes,
            "raw_surplus": 2 * transient_meshes - transient_arrows,
        },
        "rank": rank,
    }


def main() -> None:
    modules, lengths, vectors, initial = initial_state(iyama_algebra())
    rank = len(initial.projectives)
    first_choices = sorted(
        vertex
        for vertex in initial.projectives & initial.injectives
        if lengths[vertex] > 1
    )
    assert sorted(vectors[vertex] for vertex in first_choices) == [(2, 2), (4, 2)]
    direct_terminals = []
    for first in first_choices:
        intermediate = reject(initial, first)
        second_choices = sorted(
            vertex
            for vertex in intermediate.projectives & intermediate.injectives
            if lengths[vertex] > 1
        )
        assert len(second_choices) == 1
        direct_terminals.append(reject(intermediate, second_choices[0]))
    assert direct_terminals[0] == direct_terminals[1]

    stack = [(initial, ())]
    seen = set()
    terminals = []
    while stack:
        state, order = stack.pop()
        if state in seen:
            continue
        seen.add(state)
        choices = sorted(
            vertex
            for vertex in state.projectives & state.injectives
            if lengths[vertex] > 1
        )
        if not choices:
            terminals.append((order, state))
            continue
        for choice in choices:
            stack.append((reject(state, choice), order + (choice,)))
    initial_profile = profile(initial, rank)
    assert {
        key: initial_profile[key]
        for key in ("N", "A", "E", "S", "PI", "beta", "oriented_cycle")
    } == {
        "N": 20,
        "A": 34,
        "E": 18,
        "S": 2,
        "PI": 2,
        "beta": 3,
        "oriented_cycle": True,
    }
    print("initial", initial_profile)
    print("states", len(seen), "terminals", len(terminals))
    assert len(seen) == 4
    assert len(terminals) == 1
    for order, state in terminals:
        terminal_profile = profile(state, rank)
        assert [vectors[i] for i in order] == [(2, 2), (4, 2)]
        assert {
            key: terminal_profile[key]
            for key in (
                "N",
                "A",
                "E",
                "S",
                "PI",
                "beta",
                "oriented_cycle",
                "stable_N",
                "cross_arrows",
                "stable_tau_orbit_sizes",
                "stable_orbit_edge_multiplicities",
                "stable_orbit_degrees",
            )
        } == {
            "N": 18,
            "A": 30,
            "E": 16,
            "S": 2,
            "PI": 0,
            "beta": 3,
            "oriented_cycle": True,
            "stable_N": 12,
            "cross_arrows": 12,
            "stable_tau_orbit_sizes": [3, 3, 3, 3],
            "stable_orbit_edge_multiplicities": [6, 6, 6],
            "stable_orbit_degrees": [1, 1, 2, 2],
        }
        assert terminal_profile["transient"] == {
            "N": 6,
            "A": 0,
            "E": 4,
            "raw_surplus": 8,
        }
        print(
            "terminal",
            "order", order,
            "vectors", [vectors[i] for i in order],
            "profile", terminal_profile,
            "P", sorted((i, vectors[i], lengths[i]) for i in state.projectives),
            "I", sorted((i, vectors[i], lengths[i]) for i in state.injectives),
        )


if __name__ == "__main__":
    main()
