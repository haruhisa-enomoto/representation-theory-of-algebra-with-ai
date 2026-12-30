#!/usr/bin/env python3
"""Verify the negative Hochschild obstruction in the 22-cell Green model."""

from __future__ import annotations

import json
from dataclasses import dataclass
from itertools import permutations, product


SIZE = 6


@dataclass(frozen=True)
class Arrow:
    row: int
    column: int
    degree: int
    name: str


def paired(kind: str, source: int, target: int, prefix: str) -> list[Arrow]:
    if kind == "parallel":
        endpoints = ((source, target), (source + 3, target + 3))
    elif kind == "crossed":
        endpoints = ((source, target + 3), (source + 3, target))
    else:
        raise ValueError(kind)
    return [
        Arrow(row, column, 0, f"{prefix}.{number}")
        for number, (row, column) in enumerate(endpoints)
    ]


def signed_swap(left: int, right: int, prefix: str) -> list[Arrow]:
    return [
        Arrow(left, right, 0, f"{prefix}.a"),
        Arrow(right, left, -1, f"{prefix}.b"),
        Arrow(left, right, 0, f"{prefix}.c"),
    ]


def canonical_word() -> list[Arrow]:
    factors = []
    factors += paired("crossed", 0, 2, "U.cross02")
    factors += paired("parallel", 1, 0, "U.parallel10")
    factors += signed_swap(0, 2, "W02")
    factors += signed_swap(3, 5, "W35")
    factors += signed_swap(0, 3, "W03.1")
    factors += signed_swap(0, 3, "W03.2")
    factors += paired("parallel", 0, 1, "Vt.parallel01")
    factors += paired("parallel", 1, 2, "Vt.parallel12")
    factors += paired("crossed", 2, 0, "Vt.cross20")
    assert len(factors) == 22
    return factors


def matrix_word(factors: list[Arrow]) -> tuple[tuple[int, ...], ...]:
    matrix = [[int(row == column) for column in range(SIZE)] for row in range(SIZE)]
    for arrow in factors:
        factor = [[int(row == column) for column in range(SIZE)] for row in range(SIZE)]
        factor[arrow.row][arrow.column] += -1 if arrow.degree % 2 else 1
        matrix = [
            [
                sum(
                    matrix[row][middle] * factor[middle][column]
                    for middle in range(SIZE)
                )
                for column in range(SIZE)
            ]
            for row in range(SIZE)
        ]
    return tuple(tuple(row) for row in matrix)


def increasing_paths(factors: list[Arrow]) -> list[tuple[int, ...]]:
    paths: list[tuple[int, ...]] = [(index,) for index in range(len(factors))]
    for last in range(len(factors)):
        extensions = []
        for path in paths:
            if path[-1] >= last:
                continue
            if factors[path[-1]].column == factors[last].row:
                extensions.append((*path, last))
        paths.extend(extensions)
    return paths


def negative_socle_cycles(factors: list[Arrow]) -> list[tuple[int, ...]]:
    candidates = []
    for path in increasing_paths(factors):
        first = factors[path[0]]
        last = factors[path[-1]]
        degree = sum(factors[index].degree for index in path)
        if first.row != last.column or degree >= 0:
            continue
        vertex = first.row
        has_left_extension = any(
            index < path[0] and arrow.column == vertex
            for index, arrow in enumerate(factors)
        )
        has_right_extension = any(
            index > path[-1] and arrow.row == vertex
            for index, arrow in enumerate(factors)
        )
        if not has_left_extension and not has_right_extension:
            candidates.append(path)
    return candidates


def natural_word_variants() -> list[list[Arrow]]:
    target_permutation = (
        (0, 0, 1, 0, 0, 0),
        (0, 1, 0, 0, 0, 0),
        (1, 0, 0, 0, 0, 0),
        (0, 0, 0, 0, 0, 1),
        (0, 0, 0, 0, 1, 0),
        (0, 0, 0, 1, 0, 0),
    )
    block_types = ((0, 2, "A"), (3, 5, "B"), (0, 3, "C"), (0, 3, "D"))
    cores = {}
    for order in set(permutations(block_types)):
        for reversals in product((False, True), repeat=4):
            core = []
            signature = []
            for (left, right, name), reverse in zip(order, reversals, strict=True):
                if reverse:
                    left, right = right, left
                core.extend(signed_swap(left, right, f"W{name}.{left}{right}"))
                signature.append((name, left, right))
            if matrix_word(core) == target_permutation:
                cores[tuple(signature)] = core

    paired_groups = (
        paired("crossed", 0, 2, "U.cross02"),
        paired("parallel", 1, 0, "U.parallel10"),
        paired("parallel", 0, 1, "Vt.parallel01"),
        paired("parallel", 1, 2, "Vt.parallel12"),
        paired("crossed", 2, 0, "Vt.cross20"),
    )
    words = []
    for core in cores.values():
        for pair_orders in product((False, True), repeat=5):
            groups = [
                list(reversed(group)) if reverse else group
                for group, reverse in zip(paired_groups, pair_orders, strict=True)
            ]
            words.append(
                groups[0] + groups[1] + core + groups[2] + groups[3] + groups[4]
            )
    assert len(cores) == 24
    assert len(words) == 768
    return words


def verify() -> dict[str, object]:
    factors = canonical_word()
    expected_cartan = (
        (1, 0, 1, 2, 1, 1),
        (0, 1, 2, 2, 0, 0),
        (1, 1, 1, 1, 0, 0),
        (2, 1, 1, 1, 0, 1),
        (2, 0, 0, 0, 1, 2),
        (1, 0, 0, 1, 1, 1),
    )
    assert matrix_word(factors) == expected_cartan

    witness = (0, 8, 9, 21)
    witness_arrows = [factors[index] for index in witness]
    assert all(
        left.column == right.row
        for left, right in zip(witness_arrows, witness_arrows[1:])
    )
    assert witness_arrows[0].row == witness_arrows[-1].column == 0
    assert sum(arrow.degree for arrow in witness_arrows) == -1
    assert witness[0] == 0 and witness[-1] == len(factors) - 1
    assert witness in negative_socle_cycles(factors)

    variants = natural_word_variants()
    counts = [len(negative_socle_cycles(word)) for word in variants]
    assert min(counts) == 4
    assert all(count > 0 for count in counts)
    return {
        "canonical_word_nonstationary_paths": len(increasing_paths(factors)),
        "canonical_word_negative_socle_cycles": len(negative_socle_cycles(factors)),
        "degree_minus_one_central_witness": {
            "vertex": 0,
            "factor_indices_one_based": [index + 1 for index in witness],
            "factor_names": [arrow.name for arrow in witness_arrows],
        },
        "natural_core_variants": 24,
        "natural_full_word_variants": len(variants),
        "minimum_negative_socle_cycles": min(counts),
        "center_free_natural_variants": sum(count == 0 for count in counts),
    }


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
