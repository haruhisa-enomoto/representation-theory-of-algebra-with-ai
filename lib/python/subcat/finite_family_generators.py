"""Finite generators for classified representation-finite test strata.

This module contains only combinatorial presentation generation.  Module
categories and exact sequences remain owned by QPA in the consuming programs.
"""

from __future__ import annotations

import heapq
import itertools
from collections import defaultdict
from collections.abc import Iterator


# ----------------------------------------------------------- Brauer trees


def labeled_trees(vertex_count: int) -> Iterator[list[tuple[int, int]]]:
    """Yield all labeled trees via Prüfer sequences."""
    if vertex_count == 1:
        yield []
        return
    if vertex_count == 2:
        yield [(0, 1)]
        return
    for sequence in itertools.product(
        range(vertex_count), repeat=vertex_count - 2
    ):
        degrees = [1] * vertex_count
        for vertex in sequence:
            degrees[vertex] += 1
        work_degrees = degrees[:]
        leaves = [
            vertex for vertex in range(vertex_count) if degrees[vertex] == 1
        ]
        heapq.heapify(leaves)
        edges = []
        for vertex in sequence:
            leaf = heapq.heappop(leaves)
            edges.append((min(leaf, vertex), max(leaf, vertex)))
            work_degrees[vertex] -= 1
            if work_degrees[vertex] == 1:
                heapq.heappush(leaves, vertex)
        remaining = sorted(leaves)
        edges.append((remaining[0], remaining[1]))
        yield edges


def planar_structures(
    edges: list[tuple[int, int]],
    vertex_count: int,
) -> Iterator[dict[int, tuple[int, ...]]]:
    """Yield cyclic orders of incident edge IDs at every tree vertex."""
    incident = defaultdict(list)
    for edge_index, (left, right) in enumerate(edges):
        incident[left].append(edge_index)
        incident[right].append(edge_index)
    choices = []
    for vertex in range(vertex_count):
        local = incident[vertex]
        if len(local) <= 2:
            choices.append([tuple(local)])
        else:
            first = local[0]
            choices.append(
                [(first,) + rest for rest in itertools.permutations(local[1:])]
            )
    for combination in itertools.product(*choices):
        yield {
            vertex: combination[vertex] for vertex in range(vertex_count)
        }


def tree_automorphisms(
    edges: list[tuple[int, int]],
    vertex_count: int,
) -> list[tuple[int, ...]]:
    """Return all permutations preserving one labeled tree."""
    edge_set = set(edges)
    return [
        permutation
        for permutation in itertools.permutations(range(vertex_count))
        if all(
            (
                min(permutation[left], permutation[right]),
                max(permutation[left], permutation[right]),
            )
            in edge_set
            for left, right in edge_set
        )
    ]


def canonical_brauer_key(
    edges: list[tuple[int, int]],
    cyclic: dict[int, tuple[int, ...]],
    vertex_count: int,
    marked: int | None,
    multiplicity: int,
    automorphisms: list[tuple[int, ...]] | None = None,
):
    """Canonical form under orientation-preserving marked-tree isomorphism."""
    best = None
    permutations = automorphisms or list(
        itertools.permutations(range(vertex_count))
    )
    for permutation in permutations:
        relabeled_edges = sorted(
            (
                min(permutation[left], permutation[right]),
                max(permutation[left], permutation[right]),
            )
            for left, right in edges
        )
        edge_index = {
            edge: index for index, edge in enumerate(relabeled_edges)
        }
        rows = []
        for vertex in range(vertex_count):
            images = [
                edge_index[
                    (
                        min(
                            permutation[edges[edge][0]],
                            permutation[edges[edge][1]],
                        ),
                        max(
                            permutation[edges[edge][0]],
                            permutation[edges[edge][1]],
                        ),
                    )
                ]
                for edge in cyclic[vertex]
            ]
            if images:
                start = images.index(min(images))
                images = images[start:] + images[:start]
            rows.append((permutation[vertex], tuple(images)))
        rows.sort()
        key = (
            tuple(relabeled_edges),
            tuple(row for _, row in rows),
            permutation[marked] if marked is not None else -1,
            multiplicity,
        )
        if best is None or key < best:
            best = key
    return best


def mirror_cyclic(
    cyclic: dict[int, tuple[int, ...]],
) -> dict[int, tuple[int, ...]]:
    return {
        vertex: tuple(reversed(order)) for vertex, order in cyclic.items()
    }


def enumerate_brauer_trees(
    max_edges: int,
    max_multiplicity: int,
) -> Iterator[
    tuple[
        list[tuple[int, int]],
        dict[int, tuple[int, ...]],
        int,
        int | None,
        int,
    ]
]:
    """Yield one representative per planar marked Brauer-tree isomorphism."""
    for edge_count in range(1, max_edges + 1):
        vertex_count = edge_count + 1
        underlying_representatives = {}
        for edges in labeled_trees(vertex_count):
            edges = sorted(edges)
            key = min(
                tuple(
                    sorted(
                        (
                            min(permutation[left], permutation[right]),
                            max(permutation[left], permutation[right]),
                        )
                        for left, right in edges
                    )
                )
                for permutation in itertools.permutations(range(vertex_count))
            )
            underlying_representatives.setdefault(key, edges)
        for edges in underlying_representatives.values():
            automorphisms = tree_automorphisms(edges, vertex_count)
            seen = set()
            for cyclic in planar_structures(edges, vertex_count):
                for multiplicity in range(1, max_multiplicity + 1):
                    marks = (
                        [None]
                        if multiplicity == 1
                        else list(range(vertex_count))
                    )
                    for marked in marks:
                        key = canonical_brauer_key(
                            edges,
                            cyclic,
                            vertex_count,
                            marked,
                            multiplicity,
                            automorphisms,
                        )
                        if key in seen:
                            continue
                        seen.add(key)
                        yield (
                            edges,
                            cyclic,
                            vertex_count,
                            marked,
                            multiplicity,
                        )


# ---------------------------------------------- radical-square-zero quivers


def _connected_components(
    vertex_count: int,
    edges: set[tuple[int, int]],
) -> tuple[list[set[int]], list[set[int]]]:
    adjacency = [set() for _ in range(vertex_count)]
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    unseen = set(range(vertex_count))
    components = []
    while unseen:
        start = min(unseen)
        component = {start}
        stack = [start]
        unseen.remove(start)
        while stack:
            here = stack.pop()
            for there in adjacency[here]:
                if there in unseen:
                    unseen.remove(there)
                    component.add(there)
                    stack.append(there)
        components.append(component)
    return components, adjacency


def _connected_quiver(
    vertex_count: int,
    arrows: tuple[tuple[int, int], ...],
) -> bool:
    edges = {
        (min(source, target), max(source, target))
        for source, target in arrows
        if source != target
    }
    components, _ = _connected_components(vertex_count, edges)
    return len(components) == 1


def _arm_lengths(
    component: set[int],
    adjacency: list[set[int]],
) -> tuple[int, ...]:
    branch = next(
        vertex for vertex in component if len(adjacency[vertex]) == 3
    )
    lengths = []
    for neighbor in adjacency[branch]:
        previous = branch
        current = neighbor
        length = 1
        while len(adjacency[current]) == 2:
            nxt = next(
                vertex
                for vertex in adjacency[current]
                if vertex != previous
            )
            previous, current = current, nxt
            length += 1
        lengths.append(length)
    return tuple(sorted(lengths))


def _dynkin_component_type(
    component: set[int],
    adjacency: list[set[int]],
) -> str | None:
    size = len(component)
    edge_count = sum(len(adjacency[vertex]) for vertex in component) // 2
    if edge_count != size - 1:
        return None
    degrees = [len(adjacency[vertex]) for vertex in component]
    if max(degrees, default=0) <= 2:
        return f"A{size}"
    if degrees.count(3) != 1 or max(degrees) != 3:
        return None
    arms = _arm_lengths(component, adjacency)
    if arms[:2] == (1, 1):
        return f"D{size}"
    return {
        (1, 2, 2): "E6",
        (1, 2, 3): "E7",
        (1, 2, 4): "E8",
    }.get(arms)


def separated_dynkin_type(
    vertex_count: int,
    arrows: tuple[tuple[int, int], ...],
) -> tuple[str, ...] | None:
    """Return the ADE types of the separated quiver, or ``None``."""
    separated_edges = {
        (source, vertex_count + target) for source, target in arrows
    }
    components, adjacency = _connected_components(
        2 * vertex_count, separated_edges
    )
    types = []
    for component in components:
        kind = _dynkin_component_type(component, adjacency)
        if kind is None:
            return None
        types.append(kind)
    return tuple(sorted(types))


def _relabel_arrows(
    arrows: tuple[tuple[int, int], ...],
    permutation: tuple[int, ...],
    opposite: bool,
) -> tuple[tuple[int, int], ...]:
    effective = (
        tuple((target, source) for source, target in arrows)
        if opposite
        else arrows
    )
    return tuple(
        sorted(
            (permutation[source], permutation[target])
            for source, target in effective
        )
    )


def canonical_radical_square_zero_arrows(
    vertex_count: int,
    arrows: tuple[tuple[int, int], ...],
    *,
    identify_opposite: bool,
) -> tuple[tuple[int, int], ...]:
    return min(
        _relabel_arrows(arrows, permutation, opposite)
        for permutation in itertools.permutations(range(vertex_count))
        for opposite in ((False, True) if identify_opposite else (False,))
    )


def enumerate_radical_square_zero_quivers(
    vertex_count: int,
    *,
    identify_opposite: bool = True,
) -> list[tuple[tuple[tuple[int, int], ...], tuple[str, ...]]]:
    """Enumerate connected loop-allowed ADE-separated quivers.

    There is at most one arrow for each ordered pair.  The corresponding
    algebra is the path algebra modulo all paths of length two.
    """
    possible = tuple(itertools.product(range(vertex_count), repeat=2))
    cases = {}
    for mask in range(1, 1 << len(possible)):
        arrows = tuple(
            possible[index]
            for index in range(len(possible))
            if mask >> index & 1
        )
        if not _connected_quiver(vertex_count, arrows):
            continue
        dynkin_type = separated_dynkin_type(vertex_count, arrows)
        if dynkin_type is None:
            continue
        key = canonical_radical_square_zero_arrows(
            vertex_count,
            arrows,
            identify_opposite=identify_opposite,
        )
        cases.setdefault(key, separated_dynkin_type(vertex_count, key))
    return sorted(cases.items())


def positive_root_count(dynkin_type: tuple[str, ...]) -> int:
    exceptional = {"E6": 36, "E7": 63, "E8": 120}
    total = 0
    for component in dynkin_type:
        if component in exceptional:
            total += exceptional[component]
            continue
        rank = int(component[1:])
        if component.startswith("A"):
            total += rank * (rank + 1) // 2
        elif component.startswith("D"):
            total += rank * (rank - 1)
        else:
            raise ValueError(f"unknown Dynkin type {component}")
    return total


def radical_square_zero_config(
    vertex_count: int,
    arrows: tuple[tuple[int, int], ...],
) -> dict:
    """Return the shared QPA-presentation dictionary for ``kQ/J²``."""
    names = {
        (source, target): f"a{source}_{target}"
        for source, target in arrows
    }
    return {
        "vertices": [str(index) for index in range(vertex_count)],
        "arrows": [
            (names[(source, target)], str(source), str(target))
            for source, target in arrows
        ],
        "mono": [
            [names[(source, middle)], names[(middle, target)]]
            for source, middle in arrows
            for next_source, target in arrows
            if next_source == middle
        ],
        "bi": [],
    }
