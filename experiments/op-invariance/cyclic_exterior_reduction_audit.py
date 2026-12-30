"""Verify the exterior-power mismatch in the cyclic covering reduction.

The signed recurrence transfer uses the label-separated degree-k operators

    Lambda^k(E_s) + q Lambda^k(U_s),

whereas the degree-one kernel-chain package controls ordinary exterior powers
of products of

    B_s = E_s + q U_s.

This verifier reconstructs the 16-state canonical affine-A2 reduced-word
automaton from its small-root states and checks the first explicit mismatch:
for the word 012 in degree 2, the two traces are -q^6 and -q^3.

Run from repository root:

    uv run python experiments/op-invariance/cyclic_exterior_reduction_audit.py
"""

from __future__ import annotations

from itertools import product
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CERTIFICATE = ROOT / "data/op-invariance/cyclic_exterior_reduction_audit.json"

Poly = dict[int, int]
Matrix = list[list[Poly]]


def clean(poly: Poly) -> Poly:
    return {degree: value for degree, value in poly.items() if value}


def add(left: Poly, right: Poly) -> Poly:
    out = dict(left)
    for degree, value in right.items():
        out[degree] = out.get(degree, 0) + value
    return clean(out)


def scale(poly: Poly, scalar: int) -> Poly:
    return clean({degree: scalar * value for degree, value in poly.items()})


def multiply(left: Poly, right: Poly) -> Poly:
    out: Poly = {}
    for degree_left, value_left in left.items():
        for degree_right, value_right in right.items():
            degree = degree_left + degree_right
            out[degree] = out.get(degree, 0) + value_left * value_right
    return clean(out)


def matrix_multiply(left: Matrix, right: Matrix) -> Matrix:
    rows = len(left)
    middle = len(right)
    columns = len(right[0])
    out = [[{} for _ in range(columns)] for _ in range(rows)]
    for i in range(rows):
        for k in range(middle):
            if not left[i][k]:
                continue
            for j in range(columns):
                if right[k][j]:
                    out[i][j] = add(
                        out[i][j], multiply(left[i][k], right[k][j])
                    )
    return out


def matrix_trace(matrix: Matrix) -> Poly:
    out: Poly = {}
    for i in range(len(matrix)):
        out = add(out, matrix[i][i])
    return out


def identity(size: int) -> Matrix:
    return [
        [{0: 1} if i == j else {} for j in range(size)]
        for i in range(size)
    ]


def letter_matrix(table: list[list[int | None]], letter: int) -> Matrix:
    size = len(table)
    out = [[{} for _ in range(size)] for _ in range(size)]
    for source in range(size):
        target = table[source][letter]
        if target is not None:
            out[source][source] = add(out[source][source], {0: 1})
            out[target][source] = add(out[target][source], {1: 1})
    return out


def base_product(table: list[list[int | None]], word: tuple[int, ...]) -> Matrix:
    out = identity(len(table))
    for letter in word:
        out = matrix_multiply(letter_matrix(table, letter), out)
    return out


def ordinary_lambda2_trace(matrix: Matrix) -> Poly:
    """tr Lambda^2(M) = ((tr M)^2 - tr(M^2))/2."""

    numerator = add(
        multiply(matrix_trace(matrix), matrix_trace(matrix)),
        scale(matrix_trace(matrix_multiply(matrix, matrix)), -1),
    )
    assert all(value % 2 == 0 for value in numerator.values())
    return clean({degree: value // 2 for degree, value in numerator.items()})


def compose_mask(
    table: list[list[int | None]],
    word: tuple[int, ...],
    bits: tuple[int, ...],
) -> tuple[int, ...]:
    current = list(range(len(table)))
    for letter, bit in zip(word, bits):
        next_values: list[int] = []
        for value in current:
            if value < 0:
                next_values.append(-1)
                continue
            target = table[value][letter]
            if target is None:
                next_values.append(-1)
            elif bit:
                next_values.append(target)
            else:
                next_values.append(value)
        current = next_values
    return tuple(current)


def cycle_lengths(partial: tuple[int, ...]) -> tuple[int, ...]:
    lengths: list[int] = []
    done: set[int] = set()
    for start in range(len(partial)):
        if start in done:
            continue
        path: list[int] = []
        position: dict[int, int] = {}
        node = start
        while node >= 0 and node not in done and node not in position:
            position[node] = len(path)
            path.append(node)
            node = partial[node]
        if node >= 0 and node in position:
            lengths.append(len(path) - position[node])
        done.update(path)
    return tuple(sorted(lengths))


def partial_lambda2_trace(partial: tuple[int, ...]) -> int:
    """Coefficient of x^2 in product_cycles (1-(-x)^cycle_length)."""

    polynomial = [1, 0, 0]
    for length in cycle_lengths(partial):
        updated = polynomial[:]
        if length <= 2:
            for degree in range(3 - length):
                updated[degree + length] -= (-1) ** length * polynomial[degree]
        polynomial = updated
    return polynomial[2]


def separated_lambda2_trace(
    table: list[list[int | None]], word: tuple[int, ...]
) -> Poly:
    out: Poly = {}
    for bits in product((0, 1), repeat=len(word)):
        value = partial_lambda2_trace(compose_mask(table, word, bits))
        if value:
            out = add(out, {sum(bits): value})
    return out


def reflect(
    root: tuple[int, int, int], letter: int
) -> tuple[int, int, int]:
    pairing = 2 * root[letter] - sum(
        root[index] for index in range(3) if index != letter
    )
    return tuple(
        coordinate - (pairing if index == letter else 0)
        for index, coordinate in enumerate(root)
    )


def verify_canonical_table(payload: dict) -> None:
    """Check the certified table from the affine-A2 small-root recursion."""

    roots = [tuple(root) for root in payload["small_roots"]]
    root_index = {root: index for index, root in enumerate(roots)}
    states = [frozenset(state) for state in payload["states"]]
    state_index = {state: index for index, state in enumerate(states)}
    table = payload["transition_table"]
    assert len(states) == 16
    assert len(state_index) == len(states)
    for source, state in enumerate(states):
        for letter in range(3):
            simple = tuple(1 if index == letter else 0 for index in range(3))
            simple_index = root_index[simple]
            if simple_index in state:
                target = None
            else:
                image = {simple_index}
                for index in state:
                    reflected = reflect(roots[index], letter)
                    if reflected in root_index:
                        image.add(root_index[reflected])
                target = state_index[frozenset(image)]
            assert table[source][letter] == target


def json_poly(poly: Poly) -> dict[str, int]:
    return {str(degree): value for degree, value in sorted(poly.items())}


def main() -> None:
    payload = json.loads(CERTIFICATE.read_text())
    verify_canonical_table(payload)
    table = payload["transition_table"]
    word = tuple(payload["word"])
    reverse = tuple(reversed(word))

    forward_base = base_product(table, word)
    reverse_base = base_product(table, reverse)
    observed = {
        "base_trace_forward": json_poly(matrix_trace(forward_base)),
        "base_trace_reverse": json_poly(matrix_trace(reverse_base)),
        "ordinary_lambda2_trace_forward": json_poly(
            ordinary_lambda2_trace(forward_base)
        ),
        "label_separated_lambda2_trace_forward": json_poly(
            separated_lambda2_trace(table, word)
        ),
        "label_separated_lambda2_trace_reverse": json_poly(
            separated_lambda2_trace(table, reverse)
        ),
    }
    assert observed == payload["expected"], (observed, payload["expected"])
    assert (
        observed["ordinary_lambda2_trace_forward"]
        != observed["label_separated_lambda2_trace_forward"]
    )
    print(json.dumps({"verified": True, **observed}, sort_keys=True))


if __name__ == "__main__":
    main()
