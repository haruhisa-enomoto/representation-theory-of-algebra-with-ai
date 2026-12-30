"""Regression checks for the complete-graph signed-exterior family theorem.

The proof is symbolic and appears in the linked thread note.  This verifier
checks the uniform recurrent-state transition table, the degree-one Laurent
intertwiner, its explicit character radical, the complementary determinant,
and the degree-two radical relations through ranks well beyond discovery.

Run from repository root:

    uv run python experiments/op-invariance/complete_graph_signed_exterior_family_checks.py
"""

from __future__ import annotations

from collections import defaultdict
from itertools import combinations


PRIME = 2_147_483_647
Q0 = 987_654_321


def recurrent_states(rank):
    states = [
        ("X", left, right)
        for left in range(rank)
        for right in range(rank)
        if left != right
    ]
    states += [
        ("Y", left, right)
        for left, right in combinations(range(rank), 2)
    ]
    states += [
        ("Z", left, right, last)
        for left, right in combinations(range(rank), 2)
        for last in range(rank)
        if last not in (left, right)
    ]
    return states


def transition(state, letter):
    kind = state[0]
    if kind == "X":
        _, left, right = state
        if letter == right:
            return None
        if letter == left:
            return ("Y", *sorted((left, right)))
        return ("X", right, letter)
    if kind == "Y":
        _, left, right = state
        if letter in (left, right):
            return None
        return ("Z", left, right, letter)
    _, left, right, last = state
    if letter == last:
        return None
    if letter == left:
        return ("Y", *sorted((left, last)))
    if letter == right:
        return ("Y", *sorted((right, last)))
    return ("X", last, letter)


def root_set(state):
    kind = state[0]
    if kind == "X":
        _, left, right = state
        return {
            ("v", right),
            ("e", *sorted((left, right))),
        }
    if kind == "Y":
        _, left, right = state
        return {
            ("v", left),
            ("v", right),
            ("e", left, right),
        }
    _, left, right, last = state
    return {
        ("v", last),
        ("e", *sorted((left, last))),
        ("e", *sorted((right, last))),
    }


def degree_one_form(state_left, state_right):
    intersection = len(root_set(state_left) & root_set(state_right))
    if intersection == 0:
        return {1: -1}
    if intersection == 1:
        return {0: 1}
    if state_left[0] == state_right[0] == "Y":
        return {-2: 1}
    if "Y" in (state_left[0], state_right[0]):
        return {-1: -1}
    return {0: 1}


def add_laurent(*terms):
    result = defaultdict(int)
    for shift, coefficient, polynomial in terms:
        for exponent, value in polynomial.items():
            result[exponent + shift] += coefficient * value
    return {
        exponent: value
        for exponent, value in result.items()
        if value
    }


def verify_degree_one_intertwiner(rank):
    states = recurrent_states(rank)
    for letter in range(rank):
        for left in states:
            up_left = transition(left, letter)
            readable_left = int(up_left is not None)
            for right in states:
                up_right = transition(right, letter)
                readable_right = int(up_right is not None)
                terms = [
                    (
                        0,
                        readable_right - readable_left,
                        degree_one_form(left, right),
                    )
                ]
                if up_right is not None:
                    terms.append(
                        (1, 1, degree_one_form(left, up_right))
                    )
                if up_left is not None:
                    terms.append(
                        (1, -1, degree_one_form(up_left, right))
                    )
                if add_laurent(*terms):
                    raise AssertionError(
                        (rank, letter, left, right, add_laurent(*terms))
                    )


def apply_degree_one(vector, letter):
    result = defaultdict(lambda: defaultdict(int))
    for state, coefficient in vector.items():
        target = transition(state, letter)
        if target is None:
            continue
        result[state][0] += coefficient
        result[target][1] += coefficient
    return {
        state: {
            exponent: value
            for exponent, value in polynomial.items()
            if value
        }
        for state, polynomial in result.items()
        if any(polynomial.values())
    }


def constant_vector(vector):
    return {
        state: {0: coefficient}
        for state, coefficient in vector.items()
        if coefficient
    }


def verify_degree_one_radical(rank):
    for missing in range(rank):
        vertices = [vertex for vertex in range(rank) if vertex != missing]
        edges = list(combinations(vertices, 2))
        reference = edges[-1]
        for edge in edges[:-1]:
            weights = {edge: 1, reference: -1}
            vector = defaultdict(int)
            for (left, right), coefficient in weights.items():
                vector[("Z", left, right, missing)] += coefficient
                vector[("X", left, missing)] -= coefficient
                vector[("X", right, missing)] -= coefficient
            for letter in range(rank):
                observed = apply_degree_one(vector, letter)
                expected = (
                    {}
                    if letter == missing
                    else constant_vector(vector)
                )
                if observed != expected:
                    raise AssertionError(
                        (rank, missing, edge, letter, observed, expected)
                    )


def mod_value(polynomial):
    inverse = pow(Q0, PRIME - 2, PRIME)
    return sum(
        coefficient
        * pow(Q0 if exponent >= 0 else inverse, abs(exponent), PRIME)
        for exponent, coefficient in polynomial.items()
    ) % PRIME


def determinant_mod_prime(matrix):
    matrix = [row[:] for row in matrix]
    determinant = 1
    for column in range(len(matrix)):
        pivot = next(
            row
            for row in range(column, len(matrix))
            if matrix[row][column] % PRIME
        )
        if pivot != column:
            matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
            determinant = -determinant
        value = matrix[column][column] % PRIME
        determinant = determinant * value % PRIME
        inverse = pow(value, PRIME - 2, PRIME)
        for row in range(column + 1, len(matrix)):
            factor = matrix[row][column] * inverse % PRIME
            if factor:
                matrix[row] = [
                    (left - factor * right) % PRIME
                    for left, right in zip(matrix[row], matrix[column])
                ]
    return determinant % PRIME


def verify_complementary_determinant(rank):
    basis = [
        ("X", left, right)
        for left in range(rank)
        for right in range(rank)
        if left != right
    ]
    basis += [
        ("Y", left, right)
        for left, right in combinations(range(rank), 2)
    ]
    for missing in range(rank):
        left, right = next(
            combinations(
                [vertex for vertex in range(rank) if vertex != missing],
                2,
            )
        )
        basis.append(("Z", left, right, missing))
    matrix = [
        [
            mod_value(degree_one_form(left, right))
            for right in basis
        ]
        for left in basis
    ]
    observed = determinant_mod_prime(matrix)
    dimension = rank * (3 * rank - 1) // 2
    cubic = (
        (rank - 1)
        * (rank - 2)
        // 2
        * pow(Q0, 3, PRIME)
        - (rank - 2) * (Q0 * Q0 + Q0)
        + 1
    ) % PRIME
    expected = (
        pow(Q0, PRIME - 1 - rank * (rank - 1), PRIME)
        * pow(Q0 + 1, dimension - 1, PRIME)
        * pow(
            Q0 * Q0 + Q0 + 1,
            rank * (rank - 1) // 2 - 1,
            PRIME,
        )
        * cubic
    ) % PRIME
    if observed != expected:
        raise AssertionError((rank, observed, expected))


def degree_two_form(left, right):
    if left[0] == right[0] == "P":
        _, a, b = left
        _, c, d = right
        if (c, d) == (b, a):
            return 1
        if c == a and d not in (a, b):
            return Q0 * Q0 % PRIME
        return 0
    if left[0] == "P" and right[0] == "Q":
        _, a, b = left
        _, c, d, e = right
        return -Q0 % PRIME if (d, e) == (a, b) else 0
    if left[0] == "Q" and right[0] == "P":
        return degree_two_form(right, left)
    _, a, b, c = left
    _, d, e, f = right
    if (e, f) == (c, b) and d not in (b, c):
        return Q0 * Q0 % PRIME
    return 0


def verify_degree_two_radical(rank):
    basis = [
        ("P", left, right)
        for left in range(rank)
        for right in range(rank)
        if left != right
    ]
    basis += [
        ("Q", first, second, last)
        for first in range(rank)
        for second in range(rank)
        for last in range(rank)
        if len({first, second, last}) == 3
    ]
    for last in range(rank):
        for second in range(rank):
            if second == last:
                continue
            firsts = [
                first
                for first in range(rank)
                if first not in (second, last)
            ]
            reference = firsts[-1]
            for first in firsts[:-1]:
                left = ("Q", first, second, last)
                right = ("Q", reference, second, last)
                if any(
                    (
                        degree_two_form(row, left)
                        - degree_two_form(row, right)
                    )
                    % PRIME
                    for row in basis
                ):
                    raise AssertionError(
                        (rank, last, second, first, reference)
                    )


def main():
    for rank in range(4, 9):
        expected_states = rank * (rank - 1) * (rank + 1) // 2
        if len(recurrent_states(rank)) != expected_states:
            raise AssertionError(rank)
        verify_degree_one_intertwiner(rank)
        verify_degree_one_radical(rank)
        verify_degree_two_radical(rank)
    for rank in range(4, 11):
        verify_complementary_determinant(rank)
    print(
        {
            "verified": True,
            "intertwiner_and_radicals": "K4..K8",
            "determinant_formula": "K4..K10",
        }
    )


if __name__ == "__main__":
    main()
