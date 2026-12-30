#!/usr/bin/env python3
"""Verify the directed-path counterexample to independence-poset echelonmotion.

The certificate contains only a four-vertex DAG and expected finite data.  This
program reconstructs the tight orthogonal pairs, the flip covers, the natural
vertebral order, the Cartan matrix, its Bruhat permutation from exact rational
lower-left ranks, and rowmotion.  It then checks the recorded mismatch.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from itertools import combinations
from pathlib import Path


DEFAULT_CERTIFICATE = Path(
    "data/paper-conjecture-resolutions/independence-echelon-counterexample.json"
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def transitive_closure(vertices: list[int], arrows: set[tuple[int, int]]) -> dict[int, set[int]]:
    reach = {v: {v} for v in vertices}
    for source, target in arrows:
        reach[source].add(target)
    for middle in vertices:
        for source in vertices:
            if middle in reach[source]:
                reach[source] |= reach[middle]
    return reach


def is_independent(subset: frozenset[int], arrows: set[tuple[int, int]]) -> bool:
    return all(not ({source, target} <= subset) for source, target in arrows)


def complete_up(
    down: frozenset[int], linear_extension: list[int], arrows: set[tuple[int, int]]
) -> frozenset[int]:
    """Thomas--Williams Algorithm 2: construct the unique (down, up)."""
    up: set[int] = set()
    for vertex in linear_extension:
        if vertex in down:
            continue
        if any((d, vertex) in arrows for d in down):
            continue
        if any((vertex, u) in arrows for u in up):
            continue
        up.add(vertex)
    return frozenset(up)


def reconstruct_tops(
    vertices: list[int], linear_extension: list[int], arrows: set[tuple[int, int]]
) -> list[tuple[frozenset[int], frozenset[int]]]:
    tops: list[tuple[frozenset[int], frozenset[int]]] = []
    for size in range(len(vertices) + 1):
        for subset in combinations(vertices, size):
            down = frozenset(subset)
            if is_independent(down, arrows):
                tops.append((down, complete_up(down, linear_extension, arrows)))
    require(len({down for down, _ in tops}) == len(tops), "down sets do not index TOPs")
    require(len({up for _, up in tops}) == len(tops), "up sets do not index TOPs")
    return tops


def upward_flip(
    top: tuple[frozenset[int], frozenset[int]],
    vertex: int,
    vertices: list[int],
    linear_extension: list[int],
    arrows: set[tuple[int, int]],
    reach: dict[int, set[int]],
) -> tuple[frozenset[int], frozenset[int]]:
    """Thomas--Williams flip definition, with the two greedy completions."""
    down, up = top
    require(vertex in up, f"{vertex} is not an upward-flippable label")

    # a <= b in G-order exactly when b reaches a in the DAG.
    new_down = {d for d in down if d not in reach[vertex]}
    new_up = {u for u in up if vertex not in reach[u]}
    new_down.add(vertex)

    for candidate in reversed(linear_extension):
        if vertex in reach[candidate] or candidate in new_up:
            continue
        if any((candidate, u) in arrows for u in new_up):
            continue
        if any((d, candidate) in arrows for d in new_down):
            continue
        new_down.add(candidate)

    for candidate in linear_extension:
        if candidate in reach[vertex] or candidate in new_down:
            continue
        if any((d, candidate) in arrows for d in new_down):
            continue
        if any((candidate, u) in arrows for u in new_up):
            continue
        new_up.add(candidate)

    answer = (frozenset(new_down), frozenset(new_up))
    require(is_independent(answer[0], arrows), "flip produced non-independent down set")
    require(is_independent(answer[1], arrows), "flip produced non-independent up set")
    return answer


def rational_rank(matrix: list[list[int]]) -> int:
    if not matrix or not matrix[0]:
        return 0
    work = [[Fraction(entry) for entry in row] for row in matrix]
    row_count, column_count = len(work), len(work[0])
    rank = 0
    for column in range(column_count):
        pivot = next((row for row in range(rank, row_count) if work[row][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        scale = work[rank][column]
        work[rank] = [entry / scale for entry in work[rank]]
        for row in range(row_count):
            if row != rank and work[row][column]:
                coefficient = work[row][column]
                work[row] = [
                    entry - coefficient * pivot_entry
                    for entry, pivot_entry in zip(work[row], work[rank])
                ]
        rank += 1
        if rank == row_count:
            break
    return rank


def bruhat_pivot_rows(matrix: list[list[int]]) -> list[int]:
    """Return the 0-based pivot row in each column from exact lower-left ranks."""
    size = len(matrix)
    ranks = [[0] * (size + 1) for _ in range(size + 1)]
    for first_row in range(size - 1, -1, -1):
        for column_count in range(1, size + 1):
            ranks[first_row][column_count] = rational_rank(
                [row[:column_count] for row in matrix[first_row:]]
            )

    pivots = [-1] * size
    for row in range(size):
        for column in range(size):
            jump = (
                ranks[row][column + 1]
                - ranks[row + 1][column + 1]
                - ranks[row][column]
                + ranks[row + 1][column]
            )
            require(jump in (0, 1), "invalid lower-left rank jump")
            if jump:
                require(pivots[column] == -1, "two pivots in one column")
                pivots[column] = row
    require(sorted(pivots) == list(range(size)), "rank profile is not a permutation")
    return pivots


def elimination_pivot_rows(matrix: list[list[int]]) -> list[int]:
    """Independently recover pivots by allowed upper-triangular operations."""
    work = [[Fraction(entry) for entry in row] for row in matrix]
    size = len(work)
    pivots = [-1] * size
    used_rows: set[int] = set()
    for column in range(size):
        pivot = next(
            (
                row
                for row in range(size - 1, -1, -1)
                if row not in used_rows and work[row][column]
            ),
            None,
        )
        require(pivot is not None, "upper-Borel elimination found no pivot")
        used_rows.add(pivot)
        pivots[column] = pivot

        scale = work[pivot][column]
        work[pivot] = [entry / scale for entry in work[pivot]]
        # Adding the pivot row to earlier rows is upper-triangular left action.
        for row in range(pivot):
            coefficient = work[row][column]
            if coefficient:
                work[row] = [
                    entry - coefficient * pivot_entry
                    for entry, pivot_entry in zip(work[row], work[pivot])
                ]
        # Adding the pivot column to later columns is upper-triangular right action.
        for later_column in range(column + 1, size):
            coefficient = work[pivot][later_column]
            if coefficient:
                for row in range(size):
                    work[row][later_column] -= coefficient * work[row][column]

    require(sorted(pivots) == list(range(size)), "elimination profile is not a permutation")
    require(
        all(
            work[row][column] == int(row == pivots[column])
            for row in range(size)
            for column in range(size)
        ),
        "allowed elimination did not reduce the matrix to its permutation matrix",
    )
    return pivots


def named_pairs(raw: list[dict[str, object]]) -> dict[str, tuple[frozenset[int], frozenset[int]]]:
    return {
        str(entry["name"]):
        (frozenset(entry["down"]), frozenset(entry["up"]))  # type: ignore[arg-type]
        for entry in raw
    }


def verify(certificate: dict[str, object]) -> dict[str, object]:
    graph = certificate["graph"]
    require(isinstance(graph, dict), "graph must be an object")
    vertices = list(graph["vertices"])  # type: ignore[arg-type]
    linear_extension = list(graph["linear_extension"])  # type: ignore[arg-type]
    arrows = {tuple(arrow) for arrow in graph["arrows"]}  # type: ignore[arg-type]
    require(sorted(vertices) == sorted(linear_extension), "not a vertex ordering")
    require(all(source != target for source, target in arrows), "loop in graph")

    reach = transitive_closure(vertices, arrows)
    require(all(source not in reach[target] for source, target in arrows), "graph is cyclic")
    position = {vertex: index for index, vertex in enumerate(linear_extension)}
    require(
        all(position[target] < position[source] for source, target in arrows),
        "the recorded order is not a linear extension of G-order",
    )

    expected = named_pairs(certificate["tops"])  # type: ignore[arg-type]
    reconstructed = reconstruct_tops(vertices, linear_extension, arrows)
    require(set(expected.values()) == set(reconstructed), "TOP list mismatch")
    name_of = {pair: name for name, pair in expected.items()}

    cover_labels: list[tuple[str, str, int]] = []
    for source_name, pair in expected.items():
        for vertex in sorted(pair[1], key=position.get):
            target_pair = upward_flip(
                pair, vertex, vertices, linear_extension, arrows, reach
            )
            require(target_pair in name_of, "flip target is not a TOP")
            cover_labels.append((source_name, name_of[target_pair], vertex))
    recorded_covers = [tuple(cover) for cover in certificate["covers"]]  # type: ignore[arg-type]
    require(sorted(cover_labels) == sorted(recorded_covers), "labeled covers mismatch")

    names = list(expected)
    covers = {name: set() for name in names}
    for source, target, _ in cover_labels:
        covers[source].add(target)
    leq = {source: {source} for source in names}
    for source in names:
        stack = list(covers[source])
        while stack:
            target = stack.pop()
            if target not in leq[source]:
                leq[source].add(target)
                stack.extend(covers[target])
    require(
        all(not (x != y and y in leq[x] and x in leq[y]) for x in names for y in names),
        "independence relation is not antisymmetric",
    )

    def word(name: str) -> tuple[int, ...]:
        up = expected[name][1]
        return tuple(sorted(position[vertex] + 1 for vertex in up) + [len(vertices) + 1])

    vertebral_order = sorted(names, key=word)
    require(vertebral_order == certificate["vertebral_order"], "vertebral order mismatch")
    require(
        {name: list(word(name)) for name in names} == certificate["vertebral_words"],
        "vertebral words mismatch",
    )
    extension_position = {name: index for index, name in enumerate(vertebral_order)}
    require(
        all(extension_position[x] <= extension_position[y] for x in names for y in leq[x]),
        "vertebral order is not a linear extension",
    )

    cartan = [
        [int(row_name in leq[column_name]) for column_name in vertebral_order]
        for row_name in vertebral_order
    ]
    require(cartan == certificate["cartan_matrix"], "Cartan matrix mismatch")
    pivots = bruhat_pivot_rows(cartan)
    require(
        elimination_pivot_rows(cartan) == pivots,
        "exact rank and exact elimination methods disagree",
    )
    paper_example = [
        [1, 0, 0, 0, 0],
        [1, 1, 0, 0, 0],
        [1, 0, 1, 0, 0],
        [1, 1, 1, 1, 0],
        [1, 1, 1, 1, 1],
    ]
    require(
        [row + 1 for row in bruhat_pivot_rows(paper_example)] == [5, 3, 2, 1, 4],
        "Bruhat convention does not reproduce the paper's displayed example",
    )
    require(
        elimination_pivot_rows(paper_example) == bruhat_pivot_rows(paper_example),
        "the two methods disagree on the paper's displayed example",
    )
    require([row + 1 for row in pivots] == certificate["bruhat_pivot_rows"], "Bruhat pivots mismatch")

    echelonmotion = {
        vertebral_order[column]: vertebral_order[row]
        for column, row in enumerate(pivots)
    }
    require(echelonmotion == certificate["echelonmotion"], "echelonmotion mismatch")

    by_up = {up: name for name, (_, up) in expected.items()}
    rowmotion = {name: by_up[down] for name, (down, _) in expected.items()}
    require(rowmotion == certificate["rowmotion"], "rowmotion mismatch")

    failures = sorted(name for name in names if echelonmotion[name] != rowmotion[name])
    require(failures == sorted(certificate["mismatch_sources"]), "mismatch set differs")  # type: ignore[arg-type]
    require(failures, "the certificate is not a counterexample")

    return {
        "verified": True,
        "vertices": len(vertices),
        "tight_orthogonal_pairs": len(expected),
        "vertebral_order": vertebral_order,
        "bruhat_pivot_rows_1_based": [row + 1 for row in pivots],
        "mismatch_sources": failures,
        "mismatches": {
            name: {"echelonmotion": echelonmotion[name], "rowmotion": rowmotion[name]}
            for name in failures
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("certificate", nargs="?", type=Path, default=DEFAULT_CERTIFICATE)
    args = parser.parse_args()
    with args.certificate.open(encoding="utf-8") as handle:
        certificate = json.load(handle)
    print(json.dumps(verify(certificate), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
