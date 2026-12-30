#!/usr/bin/env python3
"""Verify a finite Coxeter-word obstruction to abstract boundary thinness.

This is deliberately a Coxeter-combinatorial verifier, not a module-category
calculation.  It checks one fixed witness showing that the AR-word recurrence,
reducedness, two-sided canonicality of the selected subword, and exact support
of a positive mixed-coordinate row do not by themselves force that row to be
one on the relative projective/injective boundary.
"""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path


N_VERTICES = 5
EDGES = ((0, 1), (1, 2), (2, 3), (3, 0), (1, 4), (2, 4))
WORD = (0, 1, 2, 1, 4, 2, 3, 1, 4, 2, 3, 1, 2)
SELECTED = (0, 1, 2, 4, 6, 7, 9, 10, 11)
SOURCE_POSITION = 0
EXPECTED_ROW = (1, 1, 1, 0, 1, 0, 1, 1, 0, 2, 1, 1, 0)


def identity() -> tuple[tuple[int, ...], ...]:
    return tuple(
        tuple(int(i == j) for j in range(N_VERTICES))
        for i in range(N_VERTICES)
    )


def adjacency() -> tuple[tuple[bool, ...], ...]:
    table = [[False] * N_VERTICES for _ in range(N_VERTICES)]
    for i, j in EDGES:
        table[i][j] = table[j][i] = True
    return tuple(tuple(row) for row in table)


ADJACENT = adjacency()


def reflection_matrix(i: int) -> tuple[tuple[int, ...], ...]:
    """Matrix of s_i in the simply-laced geometric representation."""
    matrix = [list(row) for row in identity()]
    for j in range(N_VERTICES):
        matrix[i][j] = -1 if i == j else int(ADJACENT[i][j])
    return tuple(tuple(row) for row in matrix)


REFLECTIONS = tuple(reflection_matrix(i) for i in range(N_VERTICES))


def multiply(
    left: tuple[tuple[int, ...], ...],
    right: tuple[tuple[int, ...], ...],
) -> tuple[tuple[int, ...], ...]:
    return tuple(
        tuple(
            sum(left[i][k] * right[k][j] for k in range(N_VERTICES))
            for j in range(N_VERTICES)
        )
        for i in range(N_VERTICES)
    )


def element(positions: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    matrix = identity()
    for position in positions:
        matrix = multiply(matrix, REFLECTIONS[WORD[position]])
    return matrix


def inversion_roots(positions: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    matrix = identity()
    roots: list[tuple[int, ...]] = []
    for position in positions:
        label = WORD[position]
        roots.append(tuple(matrix[i][label] for i in range(N_VERTICES)))
        matrix = multiply(matrix, REFLECTIONS[label])
    return tuple(roots)


def is_positive(root: tuple[int, ...]) -> bool:
    return any(coefficient > 0 for coefficient in root) and all(
        coefficient >= 0 for coefficient in root
    )


def is_reduced(positions: tuple[int, ...]) -> bool:
    return all(is_positive(root) for root in inversion_roots(positions))


def previous_same_label(position: int) -> int | None:
    for earlier in range(position - 1, -1, -1):
        if WORD[earlier] == WORD[position]:
            return earlier
    return None


def next_same_label(position: int) -> int | None:
    for later in range(position + 1, len(WORD)):
        if WORD[later] == WORD[position]:
            return later
    return None


def middle_positions(position: int) -> tuple[int, ...]:
    label = WORD[position]
    previous = previous_same_label(position)
    lower = -1 if previous is None else previous
    last_by_label: dict[int, int] = {}
    for candidate in range(lower + 1, position):
        last_by_label[WORD[candidate]] = candidate
    return tuple(
        sorted(
            candidate
            for neighbour, candidate in last_by_label.items()
            if ADJACENT[label][neighbour]
        )
    )


def mixed_row(selected: tuple[int, ...], source: int) -> tuple[int, ...]:
    selected_set = set(selected)
    values: list[int] = []
    for position in range(len(WORD)):
        if position not in selected_set:
            values.append(int(position == source))
            continue
        value = int(position == source)
        value += sum(values[middle] for middle in middle_positions(position))
        previous = previous_same_label(position)
        if previous is not None:
            value -= values[previous]
        values.append(value)
    return tuple(values)


def selected_representatives() -> tuple[tuple[int, ...], ...]:
    target = element(SELECTED)
    return tuple(
        positions
        for positions in itertools.combinations(range(len(WORD)), len(SELECTED))
        if element(positions) == target
    )


def verify() -> dict[str, object]:
    full_positions = tuple(range(len(WORD)))
    representatives = selected_representatives()
    row = mixed_row(SELECTED, SOURCE_POSITION)
    support = tuple(i for i, value in enumerate(row) if value > 0)
    selected_set = set(SELECTED)
    relative_projectives = tuple(
        position
        for position in SELECTED
        if previous_same_label(position) not in selected_set
    )
    relative_injectives = tuple(
        position
        for position in SELECTED
        if next_same_label(position) not in selected_set
    )

    checks = {
        "full_word_reduced": is_reduced(full_positions),
        "selected_subword_reduced": is_reduced(SELECTED),
        "selected_subword_unique_for_its_element_and_length": representatives
        == (SELECTED,),
        "mixed_row_matches_certificate": row == EXPECTED_ROW,
        "mixed_row_nonnegative": all(value >= 0 for value in row),
        "positive_support_is_selected_set": support == SELECTED,
        "position_10_is_relative_projective": 9 in relative_projectives,
        "position_10_is_relative_injective": 9 in relative_injectives,
        "position_10_has_boundary_value_2": row[9] == 2,
    }
    if not all(checks.values()):
        failed = [name for name, passed in checks.items() if not passed]
        raise AssertionError(f"failed checks: {', '.join(failed)}")

    return {
        "scope": "one fixed simply-laced Coxeter-word witness",
        "indexing": "vertices and positions are one-indexed below",
        "graph_edges": [[i + 1, j + 1] for i, j in EDGES],
        "word": [label + 1 for label in WORD],
        "selected_positions": [position + 1 for position in SELECTED],
        "source_position": SOURCE_POSITION + 1,
        "mixed_coordinate_row": list(row),
        "relative_projectives": [position + 1 for position in relative_projectives],
        "relative_injectives": [position + 1 for position in relative_injectives],
        "same_length_subwords_for_selected_element": len(representatives),
        "checks": checks,
        "interpretation": (
            "The selected set is the unique reduced subword of its length for "
            "its Coxeter element, hence is both canonical extremal supports; "
            "nevertheless its supported nonnegative mixed row has value 2 at "
            "a relative projective-injective boundary position."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = verify()
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()
