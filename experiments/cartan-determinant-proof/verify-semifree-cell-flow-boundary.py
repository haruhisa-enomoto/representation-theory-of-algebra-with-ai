#!/usr/bin/env python3
"""Verify the exact rank-two semifree cell-flow boundary.

For a cell word in an unshifted right semifree resolution, evaluation at a
terminal vertex gives a based finite complex.  Exactness forces a
capacity-perfect matching between even and odd coordinates.  A differential
component can occur only when its source cell reaches its target through a
descending chain of degree-one twisting corners.  This verifier exhausts the
cell words for the displayed formal tables in that maximal potential graph.

Passing is only a rank/support certificate.  It does not construct common
A-infinity products, twisting entries, or an algebra.
"""

from __future__ import annotations

import runpy
from collections import deque
from itertools import combinations
from pathlib import Path
from typing import Iterable

Matrix = tuple[tuple[int, int], tuple[int, int]]
Node = tuple[int, int]  # zero-based (cell position, cohomological degree)


def matrix(rows: Iterable[Iterable[int]]) -> Matrix:
    value = tuple(tuple(int(entry) for entry in row) for row in rows)
    assert len(value) == 2 and all(len(row) == 2 for row in value)
    return value  # type: ignore[return-value]


def transpose(value: Matrix) -> Matrix:
    return matrix(zip(*value))


class Dinic:
    """Exact integral max flow for the small capacity graphs."""

    def __init__(self, vertex_count: int) -> None:
        self.graph: list[list[list[int]]] = [[] for _ in range(vertex_count)]

    def add_edge(self, source: int, target: int, capacity: int) -> None:
        self.graph[source].append([target, capacity, len(self.graph[target])])
        self.graph[target].append([source, 0, len(self.graph[source]) - 1])

    def max_flow(self, source: int, target: int) -> int:
        total = 0
        while True:
            level = [-1] * len(self.graph)
            level[source] = 0
            queue = deque([source])
            while queue:
                vertex = queue.popleft()
                for neighbor, capacity, _ in self.graph[vertex]:
                    if capacity > 0 and level[neighbor] < 0:
                        level[neighbor] = level[vertex] + 1
                        queue.append(neighbor)
            if level[target] < 0:
                return total

            cursor = [0] * len(self.graph)

            def augment(vertex: int, bound: int) -> int:
                if vertex == target:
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

            while sent := augment(source, 10**18):
                total += sent


def potential_reachability(
    word: tuple[int, ...], degree_one: Matrix
) -> tuple[tuple[bool, ...], ...]:
    """Maximal descending cell reachability allowed by nonzero B_1 corners."""

    length = len(word)
    reachable = [[False] * length for _ in range(length)]
    for source in range(length):
        for target in range(source):
            reachable[source][target] = degree_one[word[target]][word[source]] > 0
    for intermediate in range(length):
        for source in range(length):
            for target in range(length):
                reachable[source][target] = reachable[source][target] or (
                    reachable[source][intermediate] and reachable[intermediate][target]
                )
    return tuple(tuple(row) for row in reachable)


def allowed_edge(
    even: Node,
    odd: Node,
    reachable: tuple[tuple[bool, ...], ...],
) -> bool:
    even_position, even_degree = even
    odd_position, odd_degree = odd
    if odd_degree == even_degree + 1:
        return reachable[even_position][odd_position]
    if even_degree == odd_degree + 1:
        return reachable[odd_position][even_position]
    return False


def matching_total(
    word: tuple[int, ...],
    root_type: int,
    terminal_vertex: int,
    betti: tuple[Matrix, ...],
) -> tuple[int, int]:
    """Return required capacity and maximum allowed matching flow."""

    capacity: dict[Node, int] = {}
    for position, cell_type in enumerate(word):
        for degree, term in enumerate(betti):
            value = term[cell_type][terminal_vertex]
            if (
                position == 0
                and degree == 0
                and root_type == terminal_vertex == cell_type
            ):
                value -= 1
            assert value >= 0
            if value:
                capacity[position, degree] = value

    even_nodes = tuple(node for node in capacity if node[1] % 2 == 0)
    odd_nodes = tuple(node for node in capacity if node[1] % 2 == 1)
    even_total = sum(capacity[node] for node in even_nodes)
    odd_total = sum(capacity[node] for node in odd_nodes)
    assert even_total == odd_total

    source = 0
    target = 1
    index = {node: offset + 2 for offset, node in enumerate(capacity)}
    flow_graph = Dinic(len(capacity) + 2)
    reachable = potential_reachability(word, betti[1])
    for node in even_nodes:
        flow_graph.add_edge(source, index[node], capacity[node])
    for node in odd_nodes:
        flow_graph.add_edge(index[node], target, capacity[node])
    for even in even_nodes:
        for odd in odd_nodes:
            if allowed_edge(even, odd, reachable):
                flow_graph.add_edge(index[even], index[odd], 10**18)
    return even_total, flow_graph.max_flow(source, target)


def words(
    multiplicities: tuple[int, int],
    root_type: int,
    zero_top_rows: tuple[int, ...],
) -> Iterable[tuple[int, ...]]:
    length = sum(multiplicities)
    for first_positions in combinations(range(length), multiplicities[0]):
        word = [1] * length
        for position in first_positions:
            word[position] = 0
        candidate = tuple(word)
        if candidate[0] == root_type and candidate[-1] in zero_top_rows:
            yield candidate


def feasible_words(
    cartan: Matrix,
    betti: tuple[Matrix, ...],
    root_type: int,
) -> tuple[int, tuple[tuple[int, ...], ...]]:
    top = betti[-1]
    zero_top_rows = tuple(row for row in range(2) if sum(top[row]) == 0)
    candidates = tuple(words(cartan[root_type], root_type, zero_top_rows))
    feasible = tuple(
        word
        for word in candidates
        if all(
            need == flow
            for terminal_vertex in range(2)
            for need, flow in [matching_total(word, root_type, terminal_vertex, betti)]
        )
    )
    return len(candidates), feasible


def audit_both_sides(
    cartan: Matrix, betti: tuple[Matrix, ...]
) -> tuple[
    tuple[tuple[int, tuple[tuple[int, ...], ...]], ...],
    tuple[tuple[int, tuple[tuple[int, ...], ...]], ...],
]:
    right = tuple(feasible_words(cartan, betti, root) for root in range(2))
    opposite_cartan = transpose(cartan)
    opposite_betti = tuple(transpose(term) for term in betti)
    opposite = tuple(
        feasible_words(opposite_cartan, opposite_betti, root) for root in range(2)
    )
    return right, opposite


def verify_tau_intervals(cartan: Matrix, betti: tuple[Matrix, ...]) -> None:
    verifier = Path(__file__).with_name("verify-tau-general-coefficient-boundary.py")
    namespace = runpy.run_path(str(verifier))
    make_matrix = namespace["matrix"]
    formal_table = namespace["FormalTable"]
    table = formal_table(
        "symmetric reachable-cell independence witness",
        make_matrix(cartan),
        [make_matrix(term) for term in betti],
    )
    namespace["check_old_constraints"](table)
    namespace["check_complete_one_sided_intervals"](table)
    namespace["check_complete_mixed_intervals"](table)


def main() -> None:
    identity = matrix([[1, 0], [0, 1]])

    old_symmetric_cartan = matrix([[2, 3], [3, 4]])
    old_symmetric = (
        identity,
        matrix([[0, 3], [3, 0]]),
        matrix([[4, 3], [3, 6]]),
        matrix([[9, 0], [0, 9]]),
        matrix([[0, 3], [3, 0]]),
    )
    old_symmetric_right, old_symmetric_opposite = audit_both_sides(
        old_symmetric_cartan, old_symmetric
    )
    assert all(candidate_count == 0 for candidate_count, _ in old_symmetric_right)
    assert all(candidate_count == 0 for candidate_count, _ in old_symmetric_opposite)

    old_nonsymmetric_cartan = matrix([[2, 3], [5, 7]])
    old_nonsymmetric = (
        identity,
        matrix([[0, 3], [5, 0]]),
        matrix([[14, 2], [2, 1]]),
        matrix([[14, 0], [0, 4]]),
        matrix([[0, 4], [8, 0]]),
        matrix([[8, 0], [0, 0]]),
    )
    old_nonsymmetric_right, old_nonsymmetric_opposite = audit_both_sides(
        old_nonsymmetric_cartan, old_nonsymmetric
    )
    assert not old_nonsymmetric_right[0][1]
    assert not old_nonsymmetric_opposite[0][1]
    assert not old_nonsymmetric_opposite[1][1]

    survivor_cartan = matrix([[2, 3], [3, 4]])
    survivor = (
        identity,
        matrix([[0, 3], [3, 0]]),
        matrix([[3, 2], [2, 6]]),
        matrix([[1, 5], [5, 9]]),
        matrix([[2, 9], [9, 0]]),
        matrix([[9, 0], [0, 0]]),
    )
    survivor_right, survivor_opposite = audit_both_sides(survivor_cartan, survivor)
    expected_first = (0, 1, 0, 1, 1)  # 12122
    expected_second = (1, 0, 0, 0, 1, 1, 1)  # 2111222
    assert survivor_right[0] == (3, (expected_first,))
    assert len(survivor_right[1][1]) == 5
    assert expected_second in survivor_right[1][1]
    assert survivor_opposite == survivor_right

    assert [
        matching_total(expected_first, 0, vertex, survivor) for vertex in range(2)
    ] == [(44, 44), (43, 43)]
    assert [
        matching_total(expected_second, 1, vertex, survivor) for vertex in range(2)
    ] == [(62, 62), (60, 60)]

    verify_tau_intervals(survivor_cartan, survivor)

    print("prior symmetric and nonsymmetric tau witnesses fail cell flow")
    print("reachable witness has 1/3 and 5/10 feasible right cell words")
    print("designated matching totals are 44/44, 43/43, 62/62, 60/60")
    print("reachable witness passes all controlled tau intervals")
    print("scope: rank/support independence witness, not an algebra realization")


if __name__ == "__main__":
    main()
