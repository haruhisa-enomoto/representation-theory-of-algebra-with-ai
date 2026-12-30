"""Exact finite-word Coxeter sorting utilities.

The geometric representation is integral for right-angled Coxeter systems:
commuting pairs have coefficient 0 and infinite dihedral pairs coefficient 2.
This is enough to compare all subwords of a finite sorting word exactly.
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence

Matrix = tuple[tuple[int, ...], ...]


def identity_matrix(rank: int) -> Matrix:
    if rank < 1:
        raise ValueError("rank must be positive")
    return tuple(
        tuple(int(row == column) for column in range(rank))
        for row in range(rank)
    )


def multiply_matrices(left: Matrix, right: Matrix) -> Matrix:
    rank = len(left)
    if not rank or len(right) != rank or any(
        len(row) != rank for row in (*left, *right)
    ):
        raise ValueError("matrices must be nonempty square matrices of equal size")
    return tuple(
        tuple(
            sum(left[row][middle] * right[middle][column] for middle in range(rank))
            for column in range(rank)
        )
        for row in range(rank)
    )


def right_angled_generators(
    rank: int, noncommuting_pairs: Iterable[tuple[int, int]]
) -> tuple[Matrix, ...]:
    """Return the faithful integral geometric representation of a RACG.

    A listed pair has Coxeter exponent infinity; every unlisted distinct pair
    has exponent 2.  Generators are indexed from zero.
    """

    pairs = set()
    for left, right in noncommuting_pairs:
        if not (0 <= left < rank and 0 <= right < rank) or left == right:
            raise ValueError("noncommuting pairs must be distinct valid generators")
        pairs.add(frozenset((left, right)))
    generators = []
    for generator in range(rank):
        matrix = [list(row) for row in identity_matrix(rank)]
        matrix[generator][generator] = -1
        for other in range(rank):
            if frozenset((generator, other)) in pairs:
                matrix[generator][other] = 2
        generators.append(tuple(tuple(row) for row in matrix))
    return tuple(generators)


def sorted_supports(
    word: Sequence[int], generators: Sequence[Matrix]
) -> frozenset[int]:
    """Return the lex-first reduced supports among all subwords of ``word``.

    Supports are bitmasks on word positions.  The geometric representation is
    assumed faithful.  A support is retained exactly when it has minimum
    length for its group element and is lexicographically first among supports
    of that length, with earlier word positions preferred.
    """

    if not generators:
        raise ValueError("at least one generator is required")
    rank = len(generators)
    if any(letter < 0 or letter >= rank for letter in word):
        raise ValueError("word contains a generator outside the system")
    identity = identity_matrix(len(generators[0]))
    if any(len(matrix) != len(identity) for matrix in generators):
        raise ValueError("generator matrices must have a common dimension")
    position_count = len(word)
    best: dict[Matrix, tuple[tuple[int, int], int]] = {}
    for support in range(1 << position_count):
        value = identity
        for position, letter in enumerate(word):
            if support >> position & 1:
                value = multiply_matrices(value, generators[letter])
        lex_key = sum(
            ((support >> position) & 1) << (position_count - 1 - position)
            for position in range(position_count)
        )
        key = (support.bit_count(), -lex_key)
        if value not in best or key < best[value][0]:
            best[value] = (key, support)
    return frozenset(support for _, support in best.values())


def transport_supports(
    supports: Iterable[int], position_to_target: Sequence[int]
) -> frozenset[int]:
    if set(position_to_target) != set(range(len(position_to_target))):
        raise ValueError("position_to_target must be a permutation")
    transported = set()
    for support in supports:
        target = 0
        for position, target_position in enumerate(position_to_target):
            if support >> position & 1:
                target |= 1 << target_position
        transported.add(target)
    return frozenset(transported)


def closure_from_feasible(supports: Iterable[int], size: int) -> tuple[int, ...]:
    """Return the dual convex closure table of an antimatroid."""

    feasible = frozenset(supports)
    full = (1 << size) - 1
    closed = {full ^ support for support in feasible}
    closure = [support if support in closed else full for support in range(1 << size)]
    for bit in range(size):
        step = 1 << bit
        for support in range(1 << size):
            if not support & step:
                closure[support] &= closure[support | step]
    return tuple(closure)


def rooted_circuits(
    supports: Iterable[int], size: int
) -> tuple[tuple[int, int], ...]:
    """Return ``(stem_mask, root)`` for all rooted circuits."""

    closure = closure_from_feasible(supports, size)
    circuits = []
    for root in range(size):
        root_bit = 1 << root
        candidates = [
            stem
            for stem in range(1 << size)
            if not stem & root_bit and closure[stem] & root_bit
        ]
        candidates.sort(key=lambda stem: (stem.bit_count(), stem))
        minimal = []
        for stem in candidates:
            if not any(old & ~stem == 0 for old in minimal):
                minimal.append(stem)
                circuits.append((stem, root))
    return tuple(circuits)
