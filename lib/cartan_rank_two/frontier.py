"""Exact Cartan and arrow frontiers for the rank-two campaign."""

from __future__ import annotations

from collections.abc import Sequence

from .gldim_four import opposite_bipartite_layers


Matrix2 = tuple[tuple[int, int], tuple[int, int]]
ArrowPair = tuple[int, int]
BipartiteLayers = tuple[ArrowPair, ...]
RankTwoState = tuple[Matrix2, ArrowPair]
RankTwoProfile = tuple[Matrix2, ArrowPair, BipartiteLayers]


def _positive_matrix(matrix: Sequence[Sequence[int]]) -> Matrix2:
    if len(matrix) != 2 or any(len(row) != 2 for row in matrix):
        raise ValueError("matrix must be 2-by-2")
    checked = tuple(tuple(row) for row in matrix)
    if any(
        not isinstance(value, int) or isinstance(value, bool)
        for row in checked
        for value in row
    ):
        raise TypeError("matrix entries must be integers")
    if any(value <= 0 for row in checked for value in row):
        raise ValueError("matrix entries must be positive")
    return checked  # type: ignore[return-value]


def rank_two_cartan_determinant(matrix: Sequence[Sequence[int]]) -> int:
    """Return the determinant of a positive 2-by-2 Cartan matrix."""

    (a, b), (c, d) = _positive_matrix(matrix)
    return a * d - b * c


def transpose_cartan(matrix: Sequence[Sequence[int]]) -> Matrix2:
    """Return the Cartan matrix of the opposite algebra."""

    (a, b), (c, d) = _positive_matrix(matrix)
    return ((a, c), (b, d))


def swap_cartan_vertices(matrix: Sequence[Sequence[int]]) -> Matrix2:
    """Simultaneously interchange the two primitive idempotents."""

    (a, b), (c, d) = _positive_matrix(matrix)
    return ((d, c), (b, a))


def cartan_orbit(matrix: Sequence[Sequence[int]]) -> tuple[Matrix2, ...]:
    """Return the orbit under opposition and simultaneous vertex interchange."""

    checked = _positive_matrix(matrix)
    swapped = swap_cartan_vertices(checked)
    return tuple(
        sorted(
            {
                checked,
                transpose_cartan(checked),
                swapped,
                transpose_cartan(swapped),
            }
        )
    )


def canonical_cartan(matrix: Sequence[Sequence[int]]) -> Matrix2:
    """Return the least matrix in its opposition/relabeling orbit."""

    return cartan_orbit(matrix)[0]


def _arrow_pair(values: Sequence[int]) -> ArrowPair:
    if len(values) != 2:
        raise ValueError("arrow pair must have exactly two entries")
    pair = tuple(values)
    if any(not isinstance(value, int) or isinstance(value, bool) for value in pair):
        raise TypeError("arrow-pair entries must be integers")
    if any(value < 0 for value in pair):
        raise ValueError("arrow-pair entries must be nonnegative")
    return pair  # type: ignore[return-value]


def rank_two_state_orbit(
    matrix: Sequence[Sequence[int]],
    arrows: Sequence[int],
) -> tuple[RankTwoState, ...]:
    """Return a Cartan/arrow orbit under opposition and vertex interchange."""

    checked = _positive_matrix(matrix)
    arrow_pair = _arrow_pair(arrows)
    swapped = swap_cartan_vertices(checked)
    return tuple(
        sorted(
            {
                (checked, arrow_pair),
                (
                    transpose_cartan(checked),
                    (arrow_pair[1], arrow_pair[0]),
                ),
                (swapped, (arrow_pair[1], arrow_pair[0])),
                (transpose_cartan(swapped), arrow_pair),
            }
        )
    )


def canonical_rank_two_state(
    matrix: Sequence[Sequence[int]],
    arrows: Sequence[int],
) -> RankTwoState:
    """Return the least Cartan/arrow state in its full rank-two orbit."""

    return rank_two_state_orbit(matrix, arrows)[0]


def rank_two_profile_orbit(
    matrix: Sequence[Sequence[int]],
    arrows: Sequence[int],
    layers: Sequence[Sequence[int]],
) -> tuple[RankTwoProfile, ...]:
    """Return a radical profile orbit under opposition and vertex interchange."""

    checked = _positive_matrix(matrix)
    arrow_pair = _arrow_pair(arrows)
    checked_layers = tuple(_arrow_pair(layer) for layer in layers)
    if not checked_layers:
        raise ValueError("rank-two profile must contain its first radical layer")
    if checked_layers[0] != arrow_pair:
        raise ValueError("arrow pair must agree with the first radical layer")
    opposite_layers = opposite_bipartite_layers(checked_layers)
    swapped_layers = tuple((layer[1], layer[0]) for layer in checked_layers)
    composite_layers = tuple((layer[1], layer[0]) for layer in opposite_layers)
    swapped = swap_cartan_vertices(checked)
    return tuple(
        sorted(
            {
                (checked, arrow_pair, checked_layers),
                (
                    transpose_cartan(checked),
                    (arrow_pair[1], arrow_pair[0]),
                    opposite_layers,
                ),
                (
                    swapped,
                    (arrow_pair[1], arrow_pair[0]),
                    swapped_layers,
                ),
                (
                    transpose_cartan(swapped),
                    arrow_pair,
                    composite_layers,
                ),
            }
        )
    )


def canonical_rank_two_profile(
    matrix: Sequence[Sequence[int]],
    arrows: Sequence[int],
    layers: Sequence[Sequence[int]],
) -> RankTwoProfile:
    """Return the least radical profile in its full rank-two orbit."""

    return rank_two_profile_orbit(matrix, arrows, layers)[0]


def rank_two_cartans(
    *,
    total_dimension: int,
    determinant: int = -1,
) -> tuple[Matrix2, ...]:
    """Enumerate positive 2-by-2 matrices with fixed sum and determinant."""

    if not isinstance(total_dimension, int) or isinstance(total_dimension, bool):
        raise TypeError("total_dimension must be an integer")
    if total_dimension < 4:
        return ()
    if not isinstance(determinant, int) or isinstance(determinant, bool):
        raise TypeError("determinant must be an integer")

    matrices = []
    for a in range(1, total_dimension - 2):
        for b in range(1, total_dimension - a - 1):
            for c in range(1, total_dimension - a - b):
                d = total_dimension - a - b - c
                matrix = ((a, b), (c, d))
                if rank_two_cartan_determinant(matrix) == determinant:
                    matrices.append(matrix)
    return tuple(matrices)


def claim14_arrow_pairs(
    matrix: Sequence[Sequence[int]],
) -> tuple[ArrowPair, ...]:
    """Return arrow pairs surviving all constraints of campaign claim 14.

    For ``C=[[a,b],[c,d]]``, the pair ``(p,q)`` records arrows from source
    zero to one and from source one to zero.  The strict bounds ``p<c`` and
    ``q<b`` encode the degree-four radical-layer room forced by ``J^4 != 0``.
    """

    checked = _positive_matrix(matrix)
    if rank_two_cartan_determinant(checked) != -1:
        raise ValueError("claim 14 requires determinant -1")
    (a, b), (c, d) = checked
    return tuple(
        (p, q)
        for p in range(1, c)
        for q in range(1, b)
        if (
            p * b >= a
            and p * d >= c + 1
            and q * a >= b + 1
            and q * c >= d
            and q * c >= a
            and q * d >= b + 1
            and p * a >= c + 1
            and p * b >= d
        )
    )
