"""Exact two-ended hereditary-A boundary regression.

This fixed verifier checks the permutation formula on every orientation of
A4 and A5, the minimal same-rank boundary-memory witness, and the symbolic
18-versus-8 rank obstruction for full A3 boundary states.
"""

from __future__ import annotations

import json
from itertools import permutations, product
from pathlib import Path

import sympy as sp

from subcat.ort_linear_a import ort_slots, sink_first_order, sorting_positions


ROOT = Path(__file__).resolve().parents[2]
EXPECTED = ROOT / "data/gentle-op/two_ended_line_boundary_probe.json"
Q_STATES = ((0, 0, 0), (0, 1, 0), (1, 0, 0),
            (1, 0, 1), (1, 1, 0), (1, 1, 1))


def inverse(w: tuple[int, ...]) -> tuple[int, ...]:
    answer = [0] * len(w)
    for position, value in enumerate(w, start=1):
        answer[value - 1] = position
    return tuple(answer)


def reverse_complement(pi: tuple[int, ...]) -> tuple[int, ...]:
    size = len(pi)
    return tuple(size + 1 - value for value in reversed(pi))


def fired(shape: str, pi: tuple[int, ...]) -> tuple[int, int, int]:
    size = len(pi)
    a, b, c = pi[:3]
    if shape == "RR":
        return int(a == size), int(b == max(pi[1:])), int(a >= size - 1)
    if shape == "RL":
        return int(a == size), int(b > c), int(a > min(b, c))
    if shape == "LR":
        return int(a > b), int({a, b} == {size - 1, size}), int(max(a, b) == size)
    if shape == "LL":
        return int(a > b), int(c < min(a, b)), int(c < max(a, b))
    raise ValueError(shape)


def predicted_state(shape: str, pi: tuple[int, ...]) -> tuple[int, int, int]:
    end, inner, module = (1 - bit for bit in fired(shape, pi))
    return (end, inner, module) if shape[0] == "R" else (inner, end, module)


def closed_codes(size: int, orientation: str) -> tuple[frozenset[tuple[int, int]], ...]:
    c_order = sink_first_order(size, orientation)
    slots = ort_slots(size, c_order)
    answer = []
    for w in permutations(range(1, size + 2)):
        selected = sorting_positions(w, c_order)
        answer.append(frozenset(root for position, root in slots.items() if position not in selected))
    return tuple(answer)


def state(code: frozenset[tuple[int, int]], orientation: str, edge: int) -> tuple[int, int, int]:
    left, right = edge + 1, edge + 2
    bits = (int((left, left) in code), int((right, right) in code), int((left, right) in code))
    return bits if orientation[edge] == "R" else (bits[1], bits[0], bits[2])


def formula_audit(size: int) -> int:
    checked = 0
    roots = size * (size + 1) // 2
    for letters in product("RL", repeat=size - 1):
        orientation = "".join(letters)
        left_shape = orientation[:2]
        right_shape = "".join("L" if x == "R" else "R" for x in reversed(orientation[-2:]))
        for w, code in zip(permutations(range(1, size + 2)), closed_codes(size, orientation)):
            pi = inverse(w)
            coinversions = sum(
                pi[i] < pi[j]
                for i in range(size + 1)
                for j in range(i + 1, size + 1)
            )
            assert len(code) == roots - sum(
                pi[i] > pi[j]
                for i in range(size + 1)
                for j in range(i + 1, size + 1)
            ) == coinversions
            assert state(code, orientation, 0) == predicted_state(left_shape, pi)
            assert state(code, orientation, size - 2) == predicted_state(
                right_shape, reverse_complement(pi)
            )
            checked += 1
    return checked


def shift(code: frozenset[tuple[int, int]], amount: int) -> frozenset[tuple[int, int]]:
    return frozenset((left + amount, right + amount) for left, right in code)


def a3_boundary_matrix(orientation: str, q: sp.Symbol) -> sp.Matrix:
    left_codes = closed_codes(3, orientation[:2])
    right_codes = tuple(shift(code, 1) for code in closed_codes(3, orientation[1:]))
    left_index = {code: i for i, code in enumerate(left_codes)}
    right_index = {code: i for i, code in enumerate(right_codes)}
    matrix = sp.zeros(24, 24)
    for code in closed_codes(4, orientation):
        left = frozenset(root for root in code if root[1] <= 3)
        right = frozenset(root for root in code if root[0] >= 2)
        matrix[left_index[left], right_index[right]] += q ** int((1, 4) in code)
    return matrix


def permutation_word(w: tuple[int, ...]) -> str:
    return "".join(map(str, w))


def rank_certificate(orientation: str) -> dict[str, object]:
    q = sp.symbols("q")
    matrix = a3_boundary_matrix(orientation, q)
    words = list(permutations(range(1, 5)))
    groups: list[list[int]] = []
    seen: set[int] = set()
    for row in range(24):
        if row in seen:
            continue
        group = [other for other in range(row, 24) if matrix.row(other) == matrix.row(row)]
        seen.update(group)
        groups.append(group)
    representatives = [group[0] for group in groups]
    _, pivot_columns = matrix[representatives, :].rref()
    minor = matrix.extract(representatives, list(pivot_columns))
    determinant = sp.factor(minor.det())
    return {
        "orientation": orientation,
        "generic_rank": matrix.rank(),
        "rank_at_q_1": matrix.subs(q, 1).rank(),
        "identical_row_classes": [
            [permutation_word(words[index]) for index in group] for group in groups
        ],
        "pivot_column_permutations": [permutation_word(words[index]) for index in pivot_columns],
        "pivot_minor_determinant": str(determinant).replace("**", "^"),
    }


def witness() -> dict[str, object]:
    first = frozenset({
        (1, 1), (1, 2), (1, 3), (1, 4),
        (2, 2), (3, 3), (3, 4), (4, 4),
    })
    second = frozenset({
        (1, 1), (1, 2), (2, 2), (2, 3),
        (2, 4), (3, 3), (3, 4), (4, 4),
    })
    family = set(closed_codes(4, "RRR"))
    assert first in family and second in family
    assert len(first) == len(second) == 8
    assert state(first, "RRR", 0) == state(second, "RRR", 0) == (1, 1, 1)
    assert state(first, "RRR", 2) == state(second, "RRR", 2) == (1, 1, 1)
    assert ((1, 3) in first) != ((1, 3) in second)
    return {
        "orientation": "RRR",
        "common_rank": 8,
        "common_left_state": [1, 1, 1],
        "common_right_state": [1, 1, 1],
        "first_intervals": [list(interval) for interval in sorted(first)],
        "second_intervals": [list(interval) for interval in sorted(second)],
        "left_A3_long_interval": [1, 3],
        "first_contains_long_interval": True,
        "second_contains_long_interval": False,
    }


def report() -> dict[str, object]:
    return {
        "schema": "gentle_op_two_ended_line_boundary_probe_v1",
        "date": "2026-07-12T08:50:00+09:00",
        "field": "arbitrary (hereditary type A; ORT combinatorics)",
        "module_convention": "right modules",
        "closure_convention": "Fac(add C), including direct sums",
        "command": "bash tools/uv-run python experiments/gentle-op/two_ended_line_boundary_probe.py",
        "formula_audit": {
            "A4_orientations": 8,
            "A4_permutation_rows_checked": formula_audit(4),
            "A5_orientations": 16,
            "A5_permutation_rows_checked": formula_audit(5),
            "all_passed": True,
        },
        "same_rank_memory_witness": witness(),
        "full_A3_boundary_rank_certificates": [
            rank_certificate("RRL"),
            rank_certificate("LRR"),
        ],
    }


def main() -> None:
    actual = report()
    expected = json.loads(EXPECTED.read_text(encoding="utf-8"))
    if actual != expected:
        raise AssertionError(json.dumps({"actual": actual, "expected": expected}, indent=2))
    print(json.dumps(actual, indent=2))


if __name__ == "__main__":
    main()
