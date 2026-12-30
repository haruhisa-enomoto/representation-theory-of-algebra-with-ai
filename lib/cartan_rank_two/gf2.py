"""Small exact-linear-algebra helpers for tensor searches over ``GF(2)``.

Vectors are nonnegative integers whose binary digits are coordinates in the
declared ordered basis.  A subspace is represented by its canonical reduced
basis, with leading bits in descending order.  Linear maps are represented by
the images of the ordered source basis vectors (that is, by matrix columns).
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations, product
from typing import Callable, Iterable, Mapping, Sequence


GF2Basis = tuple[int, ...]
GF2EnumerationProgressCallback = Callable[[int, int], None]


_ENUMERATION_PROGRESS_INTERVAL = 4096


@dataclass(frozen=True)
class GF2QuotientSyndromeBatch:
    """Bit-packed values of one exact quotient map."""

    dimension: int
    syndromes: Mapping[int, int]


@dataclass(frozen=True)
class GF2PreparedSubspaceQuotient:
    """One exact quotient map with a prescribed subspace as its kernel."""

    ambient_dimension: int
    quotient_dimension: int
    kernel_basis: GF2Basis
    quotient_columns: tuple[int, ...]


def _vectors(values: Iterable[int]) -> tuple[int, ...]:
    vectors = tuple(int(value) for value in values)
    if any(value < 0 for value in vectors):
        raise ValueError("GF(2) bit vectors must be nonnegative")
    return vectors


def _canonical_basis_values(vectors: Iterable[int]) -> GF2Basis:
    """Reduce already-normalized nonnegative vectors without copying them."""

    pivots: dict[int, int] = {}
    for original in vectors:
        value = original
        while value:
            pivot = value.bit_length() - 1
            row = pivots.get(pivot)
            if row is None:
                pivots[pivot] = value
                break
            value ^= row
    ordered_pivots = sorted(pivots)
    for position, pivot in enumerate(ordered_pivots):
        row = pivots[pivot]
        pivot_bit = 1 << pivot
        for higher_pivot in ordered_pivots[position + 1 :]:
            if pivots[higher_pivot] & pivot_bit:
                pivots[higher_pivot] ^= row
    return tuple(
        pivots[pivot] for pivot in reversed(ordered_pivots)
    )


def _apply_linear_map_values(columns: Sequence[int], value: int) -> int:
    """Apply already-validated columns to an in-range vector."""

    answer = 0
    while value:
        pivot = value & -value
        answer ^= columns[pivot.bit_length() - 1]
        value ^= pivot
    return answer


def _check_ambient(vectors: Iterable[int], dimension: int) -> tuple[int, ...]:
    if dimension < 0:
        raise ValueError("the ambient dimension must be nonnegative")
    values = _vectors(vectors)
    if any(value >= 1 << dimension for value in values):
        raise ValueError("a bit vector lies outside the declared ambient space")
    return values


def gf2_canonical_basis(vectors: Iterable[int]) -> GF2Basis:
    """Return the canonical reduced basis of the supplied row vectors."""

    return _canonical_basis_values(_vectors(vectors))


def gf2_rank(vectors: Iterable[int]) -> int:
    """Return the dimension of the span without constructing a reduced basis."""

    pivots: dict[int, int] = {}
    for original in _vectors(vectors):
        value = original
        while value:
            pivot = value.bit_length() - 1
            row = pivots.get(pivot)
            if row is None:
                pivots[pivot] = value
                break
            value ^= row
    return len(pivots)


def gf2_span(basis: Iterable[int]) -> frozenset[int]:
    """Enumerate the vectors in the span of ``basis``."""

    answer = {0}
    for row in _vectors(basis):
        answer |= {value ^ row for value in tuple(answer)}
    return frozenset(answer)


def _validate_subspace_dimensions(
    ambient_dimension: int,
    subspace_dimension: int,
) -> None:
    if ambient_dimension < 0:
        raise ValueError("the ambient dimension must be nonnegative")
    if not 0 <= subspace_dimension <= ambient_dimension:
        raise ValueError("invalid subspace dimension")


def gf2_subspace_count(
    ambient_dimension: int,
    subspace_dimension: int,
) -> int:
    """Return the number of fixed-dimensional subspaces over ``GF(2)``."""

    _validate_subspace_dimensions(ambient_dimension, subspace_dimension)
    numerator = 1
    denominator = 1
    for index in range(subspace_dimension):
        numerator *= (1 << (ambient_dimension - index)) - 1
        denominator *= (1 << (subspace_dimension - index)) - 1
    return numerator // denominator


def gf2_subspaces(
    ambient_dimension: int,
    subspace_dimension: int,
    *,
    progress: GF2EnumerationProgressCallback | None = None,
) -> tuple[GF2Basis, ...]:
    """Enumerate all subspaces by their unique reduced binary bases.

    The optional callback receives coalesced ``(current, total)`` updates.
    """

    _validate_subspace_dimensions(ambient_dimension, subspace_dimension)
    if progress is not None and not callable(progress):
        raise TypeError("progress must be callable")
    total = gf2_subspace_count(
        ambient_dimension,
        subspace_dimension,
    )
    if progress is not None:
        progress(0, total)
    spaces = []
    for pivots in combinations(
        range(ambient_dimension),
        subspace_dimension,
    ):
        pivot_set = set(pivots)
        free_columns = tuple(
            tuple(
                coordinate
                for coordinate in range(pivot)
                if coordinate not in pivot_set
            )
            for pivot in pivots
        )
        widths = tuple(len(columns) for columns in free_columns)
        for mask in range(1 << sum(widths)):
            rows = []
            offset = 0
            for pivot, columns, width in zip(
                pivots,
                free_columns,
                widths,
                strict=True,
            ):
                row = 1 << pivot
                for local_index, coordinate in enumerate(columns):
                    if mask >> (offset + local_index) & 1:
                        row |= 1 << coordinate
                rows.append(row)
                offset += width
            spaces.append(tuple(sorted(rows, reverse=True)))
            if (
                progress is not None
                and len(spaces) % _ENUMERATION_PROGRESS_INTERVAL == 0
            ):
                progress(len(spaces), total)
    answer = tuple(sorted(spaces))
    if len(answer) != total:
        raise RuntimeError("internal GF(2) subspace count changed")
    if (
        progress is not None
        and len(answer) % _ENUMERATION_PROGRESS_INTERVAL
    ):
        progress(len(answer), total)
    return answer


def gf2_nullspace(
    equations: Iterable[int],
    ambient_dimension: int,
) -> GF2Basis:
    """Return a basis for vectors orthogonal to every equation row."""

    rows = _canonical_basis_values(
        _check_ambient(equations, ambient_dimension)
    )
    # In the canonical row basis, the pivot columns form an identity
    # submatrix.  Assigning one free coordinate therefore determines the
    # pivot coordinates of its orthogonal-complement vector directly.
    pivot_rows = {
        row.bit_length() - 1: row
        for row in rows
    }
    pivot_mask = sum(1 << pivot for pivot in pivot_rows)
    answer = _canonical_basis_values(
        (1 << coordinate)
        ^ sum(
            1 << pivot
            for pivot, row in pivot_rows.items()
            if row >> coordinate & 1
        )
        for coordinate in range(ambient_dimension)
        if not pivot_mask >> coordinate & 1
    )
    if len(answer) + len(rows) != ambient_dimension:
        raise RuntimeError("internal GF(2) nullspace verification failed")
    return answer


def gf2_dot_product_syndromes(
    vectors: Iterable[int],
    functionals: Iterable[int],
) -> dict[int, int]:
    """Evaluate many sparse vectors against bit-packed linear functionals."""

    values = tuple(dict.fromkeys(_vectors(vectors)))
    rows = _vectors(functionals)
    support = 0
    for value in values:
        support |= value
    coordinate_columns: dict[int, int] = {}
    for row_index, row in enumerate(rows):
        remaining = row & support
        while remaining:
            bit = remaining & -remaining
            coordinate = bit.bit_length() - 1
            coordinate_columns[coordinate] = (
                coordinate_columns.get(coordinate, 0)
                | (1 << row_index)
            )
            remaining ^= bit
    syndromes = {}
    for value in values:
        syndrome = 0
        remaining = value
        while remaining:
            bit = remaining & -remaining
            syndrome ^= coordinate_columns.get(
                bit.bit_length() - 1,
                0,
            )
            remaining ^= bit
        syndromes[value] = syndrome
    return syndromes


def gf2_apply_linear_map(columns: Sequence[int], value: int) -> int:
    """Apply a column-encoded linear map to one bit vector."""

    source_dimension = len(columns)
    values = _vectors(columns)
    if value < 0 or value >= 1 << source_dimension:
        raise ValueError("the input lies outside the linear map's source")
    return _apply_linear_map_values(values, value)


def gf2_linear_map_kernel(columns: Sequence[int]) -> GF2Basis:
    """Return the canonical kernel basis of a column-encoded linear map."""

    values = _vectors(columns)
    pivots: dict[int, tuple[int, int]] = {}
    dependencies = []
    for column_index, column in enumerate(values):
        value = column
        coefficients = 1 << column_index
        while value:
            pivot = value.bit_length() - 1
            previous = pivots.get(pivot)
            if previous is None:
                pivots[pivot] = (value, coefficients)
                break
            value ^= previous[0]
            coefficients ^= previous[1]
        if not value:
            dependencies.append(coefficients)
    answer = _canonical_basis_values(dependencies)
    if (
        len(answer) != len(values) - len(pivots)
        or any(_apply_linear_map_values(values, row) for row in answer)
    ):
        raise RuntimeError("internal GF(2) linear-map kernel verification failed")
    return answer


def gf2_prepare_subspace_quotient(
    kernel_basis: Iterable[int],
    ambient_dimension: int,
) -> GF2PreparedSubspaceQuotient:
    """Prepare a full-rank quotient map with the declared kernel."""

    if (
        not isinstance(ambient_dimension, int)
        or isinstance(ambient_dimension, bool)
        or ambient_dimension < 0
    ):
        raise ValueError(
            "the quotient ambient dimension must be a nonnegative integer"
        )
    kernel = _canonical_basis_values(
        _check_ambient(kernel_basis, ambient_dimension)
    )
    pivot_rows = {
        row.bit_length() - 1: row
        for row in kernel
    }
    pivot_mask = sum(1 << pivot for pivot in pivot_rows)
    free_coordinates = tuple(
        coordinate
        for coordinate in range(ambient_dimension)
        if not pivot_mask >> coordinate & 1
    )
    free_indices = {
        coordinate: index
        for index, coordinate in enumerate(free_coordinates)
    }
    quotient_columns = [0] * ambient_dimension
    for coordinate, index in free_indices.items():
        quotient_columns[coordinate] = 1 << index
    for pivot, row in pivot_rows.items():
        remaining = row & ~pivot_mask
        image = 0
        while remaining:
            bit = remaining & -remaining
            image |= 1 << free_indices[bit.bit_length() - 1]
            remaining ^= bit
        quotient_columns[pivot] = image
    columns = tuple(quotient_columns)
    if gf2_linear_map_kernel(columns) != kernel:
        raise RuntimeError(
            "the prepared quotient map does not recover its declared kernel"
        )
    return GF2PreparedSubspaceQuotient(
        ambient_dimension=ambient_dimension,
        quotient_dimension=len(free_coordinates),
        kernel_basis=kernel,
        quotient_columns=columns,
    )


def gf2_intersection_basis_with_prepared_subspace(
    left_basis: Iterable[int],
    prepared_right: GF2PreparedSubspaceQuotient,
) -> GF2Basis:
    """Intersect a subspace with the kernel of one prepared quotient map."""

    if not isinstance(prepared_right, GF2PreparedSubspaceQuotient):
        raise TypeError(
            "prepared_right must be a GF2PreparedSubspaceQuotient"
        )
    left = _canonical_basis_values(
        _check_ambient(
            left_basis,
            prepared_right.ambient_dimension,
        )
    )
    if not left:
        return ()
    coefficient_kernel = gf2_linear_map_kernel(
        tuple(
            _apply_linear_map_values(
                prepared_right.quotient_columns,
                vector,
            )
            for vector in left
        )
    )
    return _canonical_basis_values(
        _apply_linear_map_values(left, coefficients)
        for coefficients in coefficient_kernel
    )


class GF2LinearMapKernelCache:
    """Bounded exact memoizer for repeated column-encoded linear maps."""

    def __init__(self, maxsize: int) -> None:
        if (
            not isinstance(maxsize, int)
            or isinstance(maxsize, bool)
            or maxsize <= 0
        ):
            raise ValueError("maxsize must be a positive integer")
        self.maxsize = maxsize
        self._kernel = lru_cache(maxsize=maxsize)(
            gf2_linear_map_kernel
        )

    def __call__(self, columns: Sequence[int]) -> GF2Basis:
        """Return the exact kernel, reusing only identical column tuples."""

        return self._kernel(_vectors(columns))

    def cache_info(self):
        """Return the standard bounded-LRU counters."""

        return self._kernel.cache_info()


def gf2_image_basis(
    columns: Sequence[int],
    basis: Iterable[int],
) -> GF2Basis:
    """Return the canonical image of a subspace under a linear map."""

    column_values = _vectors(columns)
    basis_values = _vectors(basis)
    source_dimension = len(column_values)
    if any(value >= 1 << source_dimension for value in basis_values):
        raise ValueError("the input lies outside the linear map's source")
    return _canonical_basis_values(
        _apply_linear_map_values(column_values, value)
        for value in basis_values
    )


def gf2_tensor(left: int, right: int, right_dimension: int) -> int:
    """Encode ``left tensor right`` in left-major lexicographic order."""

    if left < 0 or right < 0:
        raise ValueError("GF(2) bit vectors must be nonnegative")
    if right_dimension < 0 or right >= 1 << right_dimension:
        raise ValueError("the right tensor factor has the wrong dimension")
    answer = 0
    for left_index in range(left.bit_length()):
        if not left & (1 << left_index):
            continue
        for right_index in range(right_dimension):
            if right & (1 << right_index):
                answer ^= 1 << (right_dimension * left_index + right_index)
    return answer


def gf2_tensor_endomorphism_columns(
    left_columns: Sequence[int],
    right_columns: Sequence[int],
) -> tuple[int, ...]:
    """Return columns of the induced tensor-product endomorphism."""

    left_dimension = len(left_columns)
    right_dimension = len(right_columns)
    left = _check_ambient(left_columns, left_dimension)
    right = _check_ambient(right_columns, right_dimension)
    return tuple(
        gf2_tensor(
            left[left_index],
            right[right_index],
            right_dimension,
        )
        for left_index in range(left_dimension)
        for right_index in range(right_dimension)
    )


def gf2_standard_basis(dimension: int) -> GF2Basis:
    """Return the ordered standard basis of a binary vector space."""

    if dimension < 0:
        raise ValueError("the dimension must be nonnegative")
    return tuple(1 << index for index in range(dimension))


def gf2_invertible_column_matrices(
    dimension: int,
) -> tuple[tuple[int, ...], ...]:
    """Enumerate the invertible square matrices by their columns."""

    if dimension < 0:
        raise ValueError("the dimension must be nonnegative")
    return tuple(
        columns
        for columns in product(
            range(1, 1 << dimension),
            repeat=dimension,
        )
        if len(gf2_canonical_basis(columns)) == dimension
    )


def gf2_tensor_subspace(
    left_basis: Iterable[int],
    right_basis: Iterable[int],
    right_dimension: int,
) -> GF2Basis:
    """Return the tensor-product subspace of two factor subspaces."""

    return gf2_canonical_basis(
        gf2_tensor(left, right, right_dimension)
        for left in _vectors(left_basis)
        for right in _vectors(right_basis)
    )


def gf2_full_left_factor_space(
    space: Iterable[int],
    left_dimension: int,
    right_dimension: int,
) -> GF2Basis:
    """Return left factors whose full right row lies in ``space``.

    ``space`` must enumerate every vector of the subspace, not only a basis.
    """

    values = frozenset(_check_ambient(space, left_dimension * right_dimension))
    return gf2_canonical_basis(
        left
        for left in range(1, 1 << left_dimension)
        if all(
            gf2_tensor(left, 1 << right, right_dimension) in values
            for right in range(right_dimension)
        )
    )


def gf2_full_right_factor_space(
    space: Iterable[int],
    left_dimension: int,
    right_dimension: int,
) -> GF2Basis:
    """Return right factors whose full left column lies in ``space``.

    ``space`` must enumerate every vector of the subspace, not only a basis.
    """

    values = frozenset(_check_ambient(space, left_dimension * right_dimension))
    return gf2_canonical_basis(
        right
        for right in range(1, 1 << right_dimension)
        if all(
            gf2_tensor(1 << left, right, right_dimension) in values
            for left in range(left_dimension)
        )
    )


def gf2_subspaces_intersect(
    left_basis: Iterable[int],
    right_basis: Iterable[int],
) -> bool:
    """Return whether two bit-vector subspaces meet nontrivially."""

    left = gf2_canonical_basis(left_basis)
    right = gf2_canonical_basis(right_basis)
    return len(gf2_canonical_basis((*left, *right))) < len(left) + len(right)


def gf2_intersection_basis(
    left_basis: Iterable[int],
    right_basis: Iterable[int],
) -> GF2Basis:
    """Return the canonical basis of the intersection of two subspaces."""

    left = gf2_canonical_basis(left_basis)
    right = gf2_canonical_basis(right_basis)
    if not left or not right:
        return ()
    left_dimension = len(left)
    coefficient_kernel = gf2_linear_map_kernel(
        (*left, *right),
    )
    left_mask = (1 << left_dimension) - 1
    return _canonical_basis_values(
        _apply_linear_map_values(
            left,
            coefficients & left_mask,
        )
        for coefficients in coefficient_kernel
    )


def gf2_one_dimensional_extensions(
    basis: Iterable[int],
    ambient_dimension: int,
) -> tuple[GF2Basis, ...]:
    """Enumerate subspaces containing ``basis`` with dimension one larger."""

    base = gf2_canonical_basis(_check_ambient(basis, ambient_dimension))
    return tuple(
        sorted(
            {
                gf2_canonical_basis((*base, value))
                for value in range(1, 1 << ambient_dimension)
                if len(gf2_canonical_basis((*base, value))) == len(base) + 1
            }
        )
    )
