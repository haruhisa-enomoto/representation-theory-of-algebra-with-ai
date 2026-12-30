"""Exact finite-poset utilities for incidence-algebra campaigns.

The module deliberately stops at the combinatorial boundary: it generates
posets, computes their zeta/Moebius/Coxeter data, and evaluates order-complex
homology.  Algebra and module computations remain in the QPA-backed modules.
"""

from __future__ import annotations

import itertools
from functools import lru_cache


Relation = tuple[tuple[bool, ...], ...]
UpMasks = tuple[int, ...]


def _popcount(value: int) -> int:
    return value.bit_count()


def _down_masks(up: UpMasks) -> UpMasks:
    size = len(up)
    answer = [0] * size
    for lower in range(size):
        for upper in range(size):
            if up[upper] >> lower & 1:
                answer[lower] |= 1 << upper
    return tuple(answer)


def _canonical_key(up: UpMasks) -> tuple[tuple[int, ...], ...]:
    """Canonical relation matrix under all vertex permutations.

    Iterated order invariants split the permutation search into invariant
    blocks.  Exhaustion inside those blocks keeps the result exact.
    """

    size = len(up)
    if size == 0:
        return ()
    down = _down_masks(up)
    invariants: list[object] = [
        (_popcount(up[vertex]), _popcount(down[vertex]))
        for vertex in range(size)
    ]
    for _ in range(3):
        invariants = [
            (
                invariants[vertex],
                tuple(
                    sorted(
                        invariants[target]
                        for target in range(size)
                        if up[vertex] >> target & 1
                    )
                ),
                tuple(
                    sorted(
                        invariants[source]
                        for source in range(size)
                        if down[vertex] >> source & 1
                    )
                ),
            )
            for vertex in range(size)
        ]
    order = sorted(range(size), key=lambda vertex: (invariants[vertex], vertex))
    groups: list[list[int]] = []
    for vertex in order:
        if groups and invariants[groups[-1][-1]] == invariants[vertex]:
            groups[-1].append(vertex)
        else:
            groups.append([vertex])
    best = None
    for blocks in itertools.product(*(itertools.permutations(group) for group in groups)):
        permutation = [vertex for block in blocks for vertex in block]
        encoding = tuple(
            tuple(
                int(bool(up[permutation[row]] >> permutation[column] & 1))
                for column in range(size)
            )
            for row in range(size)
        )
        if best is None or encoding < best:
            best = encoding
    assert best is not None
    return best


@lru_cache(maxsize=None)
def unlabeled_posets(size: int) -> tuple[UpMasks, ...]:
    """Return one exact representative of each ``size``-point poset."""

    if size < 0:
        raise ValueError("size must be nonnegative")
    level: tuple[UpMasks, ...] = ((),)
    for new_size in range(1, size + 1):
        seen: dict[tuple[tuple[int, ...], ...], UpMasks] = {}
        for up in level:
            old_size = len(up)
            downsets = []
            for subset in range(1 << old_size):
                if all(
                    not (subset >> upper & 1)
                    or all(
                        not (up[lower] >> upper & 1) or (subset >> lower & 1)
                        for lower in range(old_size)
                    )
                    for upper in range(old_size)
                ):
                    downsets.append(subset)
            for downset in downsets:
                extended = tuple(
                    up[vertex]
                    | (1 << old_size if downset >> vertex & 1 else 0)
                    for vertex in range(old_size)
                ) + (1 << old_size,)
                seen.setdefault(_canonical_key(extended), extended)
        level = tuple(seen.values())
        assert all(len(up) == new_size for up in level)
    return level


def bounded_relations(size: int) -> tuple[Relation, ...]:
    """All bounded ``size``-point posets, with bottom first and top last."""

    if size < 1:
        raise ValueError("size must be positive")
    if size == 1:
        return (((True,),),)
    answer = []
    for interior in unlabeled_posets(size - 2):
        relation = [[False] * size for _ in range(size)]
        for vertex in range(size):
            relation[vertex][vertex] = True
            relation[0][vertex] = True
            relation[vertex][size - 1] = True
        for source in range(size - 2):
            for target in range(size - 2):
                if interior[source] >> target & 1:
                    relation[source + 1][target + 1] = True
        answer.append(tuple(tuple(row) for row in relation))
    return tuple(answer)


def relation_pairs(relation: Relation, *, one_based: bool = True) -> tuple[tuple[int, int], ...]:
    shift = 1 if one_based else 0
    return tuple(
        (lower + shift, upper + shift)
        for lower in range(len(relation))
        for upper in range(lower + 1, len(relation))
        if relation[lower][upper]
    )


def mobius_matrix(relation: Relation) -> tuple[tuple[int, ...], ...]:
    size = len(relation)
    answer = [[0] * size for _ in range(size)]
    for lower in range(size - 1, -1, -1):
        answer[lower][lower] = 1
        for upper in range(lower + 1, size):
            if relation[lower][upper]:
                answer[lower][upper] = -sum(
                    answer[lower][middle]
                    for middle in range(lower, upper)
                    if relation[lower][middle] and relation[middle][upper]
                )
    return tuple(tuple(row) for row in answer)


def coxeter_matrix(relation: Relation) -> tuple[tuple[int, ...], ...]:
    """Return ``-W W^{-T}``, equivalently ``-omega^T omega^-1`` for ``omega=W^T``."""

    size = len(relation)
    mobius = mobius_matrix(relation)
    return tuple(
        tuple(
            -sum(
                mobius[column][upper]
                for upper in range(size)
                if relation[row][upper] and relation[column][upper]
            )
            for column in range(size)
        )
        for row in range(size)
    )


def row_pivots(matrix: tuple[tuple[int, ...], ...]) -> tuple[int, ...]:
    return tuple(
        next(column for column, value in enumerate(row) if value)
        for row in matrix
    )


def _chains(elements: tuple[int, ...], relation: Relation) -> list[list[tuple[int, ...]]]:
    grouped: list[list[tuple[int, ...]]] = []

    def extend(chain: tuple[int, ...]) -> None:
        dimension = len(chain) - 1
        while len(grouped) <= dimension:
            grouped.append([])
        grouped[dimension].append(chain)
        last = chain[-1]
        for vertex in elements:
            if vertex > last and relation[last][vertex]:
                extend((*chain, vertex))

    for vertex in elements:
        extend((vertex,))
    return grouped


def _gf2_rank(columns: list[int]) -> int:
    basis: dict[int, int] = {}
    for value in columns:
        while value:
            pivot = value.bit_length() - 1
            if pivot in basis:
                value ^= basis[pivot]
            else:
                basis[pivot] = value
                break
    return len(basis)


def reduced_betti_gf2(elements: tuple[int, ...], relation: Relation) -> dict[int, int]:
    """Reduced order-complex Betti numbers, including degree ``-1``."""

    if not elements:
        return {-1: 1}
    grouped = _chains(elements, relation)
    boundary_ranks = [0] * len(grouped)
    for dimension in range(1, len(grouped)):
        lower_index = {
            simplex: index for index, simplex in enumerate(grouped[dimension - 1])
        }
        columns = []
        for simplex in grouped[dimension]:
            column = 0
            for deleted in range(len(simplex)):
                face = simplex[:deleted] + simplex[deleted + 1 :]
                column ^= 1 << lower_index[face]
            columns.append(column)
        boundary_ranks[dimension] = _gf2_rank(columns)
    answer = {}
    for dimension, simplices in enumerate(grouped):
        betti = len(simplices) - boundary_ranks[dimension]
        if dimension + 1 < len(grouped):
            betti -= boundary_ranks[dimension + 1]
        if dimension == 0:
            betti -= 1
        if betti:
            answer[dimension] = betti
    return answer


def projective_terminal_support_gf2(
    relation: Relation, projective: int
) -> tuple[int, frozenset[int]]:
    """Injective dimension and terminal labels of ``P(projective)``.

    This evaluates the upper-link Bass formula over ``GF(2)``.  The minimum
    projective is the unique projective-injective module in a nontrivial
    bounded poset.
    """

    size = len(relation)
    if projective == 0:
        return 0, frozenset({size - 1})
    complement = tuple(
        vertex for vertex in range(size) if not relation[projective][vertex]
    )
    profiles = {}
    top_degree = -1
    for label in complement:
        upper_link = tuple(
            vertex
            for vertex in complement
            if vertex != label and relation[label][vertex]
        )
        betti = reduced_betti_gf2(upper_link, relation)
        profiles[label] = betti
        if betti:
            top_degree = max(top_degree, max(betti))
    terminal = frozenset(
        label
        for label, betti in profiles.items()
        if betti and max(betti) == top_degree
    )
    return top_degree + 2, terminal
