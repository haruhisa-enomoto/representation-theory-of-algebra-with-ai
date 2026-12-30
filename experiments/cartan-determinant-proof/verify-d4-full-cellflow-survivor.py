#!/usr/bin/env python3
"""Standalone exact certificate for the n=m=14 strict D=4 shell.

This file deliberately imports only the Python standard library.  It verifies
dimension/support conditions; it does not construct an algebra, A-infinity
operations, or the filtered quotient flow required for categorical
realizability.
"""

from __future__ import annotations

from collections import deque


Matrix = tuple[tuple[int, int], tuple[int, int]]
Node = tuple[int, int]


def matrix(a: int, b: int, c: int, d: int) -> Matrix:
    return ((a, b), (c, d))


ZERO = matrix(0, 0, 0, 0)
IDENTITY = matrix(1, 0, 0, 1)


def transpose(value: Matrix) -> Matrix:
    return matrix(value[0][0], value[1][0], value[0][1], value[1][1])


def add(*values: Matrix) -> Matrix:
    return matrix(
        *(sum(value[i][j] for value in values) for i in range(2) for j in range(2))
    )


def scale(coefficient: int, value: Matrix) -> Matrix:
    return matrix(*(coefficient * value[i][j] for i in range(2) for j in range(2)))


def subtract(left: Matrix, right: Matrix) -> Matrix:
    return add(left, scale(-1, right))


def multiply(left: Matrix, right: Matrix) -> Matrix:
    return matrix(
        *(
            sum(left[i][k] * right[k][j] for k in range(2))
            for i in range(2)
            for j in range(2)
        )
    )


def determinant(value: Matrix) -> int:
    return value[0][0] * value[1][1] - value[0][1] * value[1][0]


def inverse_unimodular(value: Matrix) -> Matrix:
    det = determinant(value)
    assert abs(det) == 1
    return matrix(
        value[1][1] // det,
        -value[0][1] // det,
        -value[1][0] // det,
        value[0][0] // det,
    )


def nonnegative(value: Matrix) -> bool:
    return all(entry >= 0 for row in value for entry in row)


def positive(value: Matrix) -> bool:
    return all(entry > 0 for row in value for entry in row)


def entrywise_leq(left: Matrix, right: Matrix) -> bool:
    return all(left[i][j] <= right[i][j] for i in range(2) for j in range(2))


def alternating_sum(values: tuple[Matrix, ...]) -> Matrix:
    return add(*(scale((-1) ** degree, value) for degree, value in enumerate(values)))


C = matrix(15, 14, 14, 13)
B = (
    IDENTITY,
    matrix(0, 3, 3, 0),
    matrix(4, 3, 17, 5),
    matrix(18, 0, 0, 21),
    matrix(0, 14, 0, 0),
)
Q0 = matrix(0, 0, 2, 0)


WORD_STRINGS = (
    "01000101011000001001011011111",
    "100100010101010001110011011",
    "01101010101101001010111000100",
    "101010101010101010101010100",
)
WORDS = tuple(tuple(int(letter) for letter in word) for word in WORD_STRINGS)


def derive_syzygies() -> tuple[list[Matrix], list[Matrix]]:
    """Compute both simple-syzygy recurrences, including B_0 and termination."""

    left = [IDENTITY]
    right = [IDENTITY]
    for term in B:
        left.append(subtract(multiply(C, term), left[-1]))
        right.append(subtract(multiply(term, C), right[-1]))
    return left, right


def verify_scalar_gates() -> tuple[list[Matrix], list[Matrix]]:
    a, b = C[0]
    c, d = C[1]
    p, q = B[1][0][1], B[1][1][0]

    assert determinant(C) == -1
    assert B[0] == IDENTITY
    assert all(nonnegative(term) for term in B)
    assert B[1][0][0] == B[1][1][1] == 0

    euler = alternating_sum(B)
    assert euler == matrix(-13, 14, 14, -15)
    assert euler == inverse_unimodular(C)
    # Direct hardening of the Cartan/Ext Euler convention and orientation.
    assert multiply(C, euler) == IDENTITY
    assert multiply(euler, C) == IDENTITY

    # Strict off-diagonal radical layers and terminal Cartan/Loewy gates.
    assert p < b and q < c
    assert b >= max(3, p + 1)
    assert p <= q * (a - 1) and p <= q * (d - 1)

    radical_square = subtract(subtract(C, IDENTITY), B[1])
    assert nonnegative(radical_square)
    cartan_minus_identity = subtract(C, IDENTITY)
    assert entrywise_leq(cartan_minus_identity, multiply(C, B[1]))
    assert entrywise_leq(cartan_minus_identity, multiply(B[1], C))

    # Both full root relation-capacity matrices.
    root_relation_source = add(cartan_minus_identity, B[2])
    assert entrywise_leq(root_relation_source, multiply(C, B[1]))
    assert entrywise_leq(root_relation_source, multiply(B[1], C))

    left, right = derive_syzygies()
    expected_left = [
        IDENTITY,
        matrix(14, 14, 14, 12),
        matrix(28, 31, 25, 30),
        matrix(270, 84, 252, 77),
        matrix(0, 210, 0, 196),
        ZERO,
    ]
    expected_right = [
        IDENTITY,
        matrix(14, 14, 14, 12),
        matrix(28, 25, 31, 30),
        matrix(74, 70, 294, 273),
        matrix(196, 182, 0, 0),
        ZERO,
    ]
    assert left == expected_left
    assert right == expected_right
    assert all(nonnegative(term) for term in left + right)
    assert left[-1] == right[-1] == ZERO
    for degree in range(1, len(B)):
        assert entrywise_leq(B[degree], left[degree])
        assert entrywise_leq(B[degree], right[degree])

    # Claim 10: all four entries of each computed second syzygy are strict.
    # These are the eight strict X_2/Z_2 inequalities.
    assert positive(left[2])
    assert positive(right[2])

    # Necklace and quadratic relation-capacity gates.
    assert B[2][0][0] + B[2][1][1] >= p * q
    assert entrywise_leq(subtract(multiply(B[1], B[1]), B[2]), radical_square)

    # Terminal products and the dimension-only delayed quotient sandwich.
    assert entrywise_leq(B[4], multiply(B[1], B[3]))
    assert entrywise_leq(B[4], multiply(B[3], B[1]))
    assert entrywise_leq(B[4], multiply(multiply(B[1], B[2]), B[1]))
    assert Q0[1][0] == 2 == (B[4][0][1] + 8) // 9
    assert entrywise_leq(Q0, B[2])
    assert entrywise_leq(B[4], multiply(multiply(B[1], Q0), B[1]))

    # Root-plus-unit and first-opposite-cell Hall inequalities, both sides.
    for i, j in ((0, 1), (1, 0)):
        h1 = C[i][j] + B[2][i][j]
        assert h1 <= C[i][i] * B[1][i][j]
        assert h1 <= C[j][j] * B[1][i][j]
        edge = B[1][i][j] + B[3][i][j]
        assert C[i][j] + B[2][i][j] + B[2][j][j] <= C[i][i] * edge
        assert C[i][j] + B[2][i][j] + B[2][i][i] <= C[j][j] * edge

    # Top Hall inequalities in the right and opposite orientations.
    top = B[4][0][1]
    for i in (0, 1):
        assert C[i][0] * top <= (
            C[i][0] * B[3][0][1]
            + C[i][1] * B[3][1][1]
            - B[3][i][1]
        )
    for j in (0, 1):
        assert C[1][j] * top <= (
            C[0][j] * B[3][0][0]
            + C[1][j] * B[3][0][1]
            - B[3][0][j]
        )

    return left, right


def q_left(left: list[Matrix], syzygy_degree: int) -> list[Matrix]:
    d = len(B) - 1
    q_values = [left[syzygy_degree]]
    for degree in range(1, d + 1):
        correction_degree = syzygy_degree + degree - 1
        correction = B[correction_degree] if correction_degree <= d else ZERO
        q_values.append(
            add(
                subtract(multiply(B[degree], left[syzygy_degree]), q_values[-1]),
                correction,
            )
        )
    return q_values


def q_right(right: list[Matrix], cosyzygy_degree: int) -> list[Matrix]:
    d = len(B) - 1
    q_values = [right[cosyzygy_degree]]
    for degree in range(1, d + 1):
        correction_degree = cosyzygy_degree + degree - 1
        correction = B[correction_degree] if correction_degree <= d else ZERO
        q_values.append(
            add(
                subtract(multiply(right[cosyzygy_degree], B[degree]), q_values[-1]),
                correction,
            )
        )
    return q_values


def mixed_hom_and_q(
    left: list[Matrix],
    right: list[Matrix],
    syzygy_degree: int,
    cosyzygy_degree: int,
) -> tuple[Matrix, list[Matrix], list[Matrix]]:
    d = len(B) - 1
    terms = [
        multiply(
            multiply(right[cosyzygy_degree], B[degree]),
            left[syzygy_degree],
        )
        for degree in range(d + 1)
    ]
    q_values = [ZERO for _ in range(d + 1)]
    q_values[0] = terms[0]
    q_values[d] = ZERO
    for degree in range(d, 1, -1):
        correction_degree = syzygy_degree + cosyzygy_degree + degree - 1
        correction = B[correction_degree] if correction_degree <= d else ZERO
        q_values[degree - 1] = subtract(
            add(terms[degree], correction), q_values[degree]
        )
    hom = add(subtract(q_values[1], terms[1]), terms[0])

    # Independently audit the forward recurrence, now including H_0=Hom.
    forward = [terms[0]]
    for degree in range(1, d + 1):
        if degree == 1:
            correction = hom
        else:
            correction_degree = syzygy_degree + cosyzygy_degree + degree - 1
            correction = B[correction_degree] if correction_degree <= d else ZERO
        forward.append(add(subtract(terms[degree], forward[-1]), correction))
    assert forward == q_values
    return hom, q_values, terms


def mixed_hom_from_euler(
    left: list[Matrix],
    right: list[Matrix],
    syzygy_degree: int,
    cosyzygy_degree: int,
) -> Matrix:
    d = len(B) - 1
    hom = multiply(
        multiply(right[cosyzygy_degree], inverse_unimodular(C)),
        left[syzygy_degree],
    )
    for positive_degree in range(1, d + 1):
        correction_degree = syzygy_degree + cosyzygy_degree + positive_degree
        if correction_degree <= d:
            hom = add(hom, scale((-1) ** (positive_degree + 1), B[correction_degree]))
    return hom


def verify_tau_intervals(
    left: list[Matrix], right: list[Matrix]
) -> tuple[int, int]:
    """Check every canonical one-sided and mixed tau-Hochschild interval."""

    d = len(B) - 1
    one_sided_matrices = 0
    for shift in range(1, d + 1):
        left_q = q_left(left, shift)
        right_q = q_right(right, shift)
        assert all(nonnegative(value) for value in left_q + right_q)
        assert left_q[d] == right_q[d] == ZERO
        for degree in range(d + 1):
            correction_degree = shift + degree
            ordinary = B[correction_degree] if correction_degree <= d else ZERO
            left_upper = multiply(B[degree], left[shift])
            right_upper = multiply(right[shift], B[degree])
            assert entrywise_leq(ordinary, left_q[degree])
            assert entrywise_leq(left_q[degree], left_upper)
            assert entrywise_leq(ordinary, right_q[degree])
            assert entrywise_leq(right_q[degree], right_upper)
            one_sided_matrices += 2

    mixed_matrices = 0
    for syzygy_degree in range(1, d + 1):
        for cosyzygy_degree in range(1, d + 1):
            hom, q_values, terms = mixed_hom_and_q(
                left, right, syzygy_degree, cosyzygy_degree
            )
            assert hom == mixed_hom_from_euler(
                left, right, syzygy_degree, cosyzygy_degree
            )
            assert nonnegative(hom)
            assert entrywise_leq(hom, terms[0])
            assert q_values[d] == ZERO
            mixed_matrices += 1
            for degree in range(1, d + 1):
                correction_degree = syzygy_degree + cosyzygy_degree + degree
                ordinary = B[correction_degree] if correction_degree <= d else ZERO
                assert nonnegative(q_values[degree])
                assert entrywise_leq(ordinary, q_values[degree])
                assert entrywise_leq(q_values[degree], terms[degree])
                mixed_matrices += 1

    assert one_sided_matrices == 40
    assert mixed_matrices == 80
    return one_sided_matrices, mixed_matrices


class Dinic:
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


def potential_reachability(word: tuple[int, ...], degree_one: Matrix) -> list[list[bool]]:
    length = len(word)
    reachable = [[False] * length for _ in range(length)]
    for source in range(length):
        for target in range(source):
            reachable[source][target] = degree_one[word[target]][word[source]] > 0
    for intermediate in range(length):
        for source in range(length):
            if not reachable[source][intermediate]:
                continue
            for target in range(length):
                if reachable[intermediate][target]:
                    reachable[source][target] = True
    return reachable


def matching_total(
    word: tuple[int, ...],
    root_type: int,
    terminal_vertex: int,
    betti: tuple[Matrix, ...],
    reachable: list[list[bool]],
) -> tuple[int, int]:
    capacity: dict[Node, int] = {}
    for position, cell_type in enumerate(word):
        for degree, term in enumerate(betti):
            value = term[cell_type][terminal_vertex]
            if position == 0 and degree == 0 and root_type == terminal_vertex:
                value -= 1
            assert value >= 0
            if value:
                capacity[position, degree] = value

    even_nodes = tuple(node for node in capacity if node[1] % 2 == 0)
    odd_nodes = tuple(node for node in capacity if node[1] % 2 == 1)
    even_total = sum(capacity[node] for node in even_nodes)
    odd_total = sum(capacity[node] for node in odd_nodes)
    assert even_total == odd_total

    source, target = 0, 1
    indices = {node: offset + 2 for offset, node in enumerate(capacity)}
    network = Dinic(len(capacity) + 2)
    for node in even_nodes:
        network.add_edge(source, indices[node], capacity[node])
    for node in odd_nodes:
        network.add_edge(indices[node], target, capacity[node])
    for even in even_nodes:
        even_position, even_degree = even
        for odd in odd_nodes:
            odd_position, odd_degree = odd
            allowed = False
            if odd_degree == even_degree + 1:
                allowed = reachable[even_position][odd_position]
            elif even_degree == odd_degree + 1:
                allowed = reachable[odd_position][even_position]
            if allowed:
                network.add_edge(indices[even], indices[odd], 10**18)
    return even_total, network.max_flow(source, target)


def verify_words_and_flows() -> list[tuple[str, int, int, int]]:
    configurations: list[
        tuple[str, int, tuple[int, int], int, tuple[Matrix, ...], tuple[int, ...]]
    ] = []
    for root in range(2):
        configurations.append(("right", root, C[root], 1, B, WORDS[root]))
    opposite_betti = tuple(transpose(term) for term in B)
    opposite_cartan = transpose(C)
    for root in range(2):
        configurations.append(
            ("opposite", root, opposite_cartan[root], 0, opposite_betti, WORDS[2 + root])
        )

    expected = {
        ("right", 0): (312, 339),
        ("right", 1): (291, 315),
        ("opposite", 0): (312, 339),
        ("opposite", 1): (291, 315),
    }
    records: list[tuple[str, int, int, int]] = []
    for side, root, multiplicities, final, betti, word in configurations:
        assert word[0] == root and word[-1] == final
        assert (word.count(0), word.count(1)) == multiplicities
        reachable = potential_reachability(word, betti[1])
        totals: list[int] = []
        for terminal in range(2):
            need, flow = matching_total(word, root, terminal, betti, reachable)
            assert flow == need
            totals.append(need)
            records.append((side, root, terminal, flow))
        assert tuple(totals) == expected[side, root]
    assert len(records) == 8
    return records


def runs_of_type(word: tuple[int, ...], cell_type: int):
    position = 0
    while position < len(word):
        if word[position] != cell_type:
            position += 1
            continue
        start = position
        while position < len(word) and word[position] == cell_type:
            position += 1
        yield start, position - start


def verify_weighted_ballots() -> int:
    z = B[2][1][0]
    u = B[2][0][0]
    v = B[2][1][1]
    a, c, d = C[0][0], C[1][0], C[1][1]
    assert z == c + B[1][1][0]

    checked = 0
    for word in WORDS[:2]:
        endpoint = z * word.count(1) - (d + 1) * word.count(0)
        for start, length in runs_of_type(word, 0):
            if start == 0:
                continue
            before = word[:start]
            assert (
                z * before.count(1) + u * length - (d + 1) * before.count(0)
                <= endpoint
            )
            checked += 1
    for word in WORDS[2:]:
        endpoint = z * word.count(0) - (a + 1) * word.count(1)
        for start, length in runs_of_type(word, 1):
            if start == 0:
                continue
            before = word[:start]
            assert (
                z * before.count(0) + v * length - (a + 1) * before.count(1)
                <= endpoint
            )
            checked += 1
    assert checked == 37
    return checked


def main() -> None:
    left, right = verify_scalar_gates()
    one_sided, mixed = verify_tau_intervals(left, right)
    flow_records = verify_words_and_flows()
    ballot_count = verify_weighted_ballots()

    print("standalone n=m=14 D4 shell certificate: PASS")
    print("C * (I-B1+B2-B3+B4) = I: PASS")
    print("left and right syzygy recurrences: PASS")
    print(f"tau intervals: PASS ({one_sided} one-sided, {mixed} mixed matrices)")
    for side, root, terminal, flow in flow_records:
        print(f"{side} root {root}, terminal {terminal}: max flow {flow} PASS")
    print(f"weighted ballot runs: PASS ({ballot_count} nonroot runs)")


if __name__ == "__main__":
    main()
