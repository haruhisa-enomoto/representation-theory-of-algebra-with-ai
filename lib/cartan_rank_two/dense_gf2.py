"""Dense exact arrays for complete and closed small ``GF(2)`` universes."""

from __future__ import annotations

from itertools import combinations
from typing import Callable, Sequence

import numpy as np
from numpy.typing import NDArray

from .gf2 import gf2_subspace_count


DenseGF2ProgressCallback = Callable[[int, int], None]
DenseGF2Keys = NDArray[np.uint64]
DenseGF2Neighbors = NDArray[np.uint32]


def _validate_dense_shape(
    ambient_dimension: int,
    subspace_dimension: int,
) -> int:
    total = gf2_subspace_count(
        ambient_dimension,
        subspace_dimension,
    )
    if ambient_dimension > 16:
        raise ValueError(
            "dense GF(2) rows require at most sixteen coordinates"
        )
    if subspace_dimension < 1:
        raise ValueError("dense GF(2) subspaces must have positive dimension")
    if ambient_dimension * subspace_dimension > 64:
        raise ValueError("a dense GF(2) basis key must fit in 64 bits")
    return total


def dense_gf2_subspace_keys(
    ambient_dimension: int,
    subspace_dimension: int,
    *,
    progress: DenseGF2ProgressCallback | None = None,
) -> DenseGF2Keys:
    """Return every canonical basis as a lexicographically sorted packed key."""

    total = _validate_dense_shape(
        ambient_dimension,
        subspace_dimension,
    )
    if progress is not None and not callable(progress):
        raise TypeError("progress must be callable")
    progress and progress(0, total)
    keys = np.empty(total, dtype=np.uint64)
    cursor = 0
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
        widths = tuple(map(len, free_columns))
        cell_size = 1 << sum(widths)
        masks = np.arange(cell_size, dtype=np.uint32)
        packed = np.zeros(cell_size, dtype=np.uint64)
        offset = 0
        rows = []
        for pivot, columns, width in zip(
            pivots,
            free_columns,
            widths,
            strict=True,
        ):
            row = np.full(cell_size, 1 << pivot, dtype=np.uint16)
            for local_index, coordinate in enumerate(columns):
                coefficient = (
                    (masks >> np.uint32(offset + local_index))
                    & np.uint32(1)
                ).astype(np.uint16)
                row |= coefficient << np.uint16(coordinate)
            rows.append(row)
            offset += width
        for row in reversed(rows):
            packed <<= np.uint64(ambient_dimension)
            packed |= row.astype(np.uint64)
        keys[cursor : cursor + cell_size] = packed
        cursor += cell_size
        progress and progress(cursor, total)
    if cursor != total:
        raise RuntimeError("dense GF(2) cells did not reconstruct the census")
    keys.sort()
    if len(keys) > 1 and np.any(keys[1:] <= keys[:-1]):
        raise RuntimeError("dense GF(2) basis keys are not unique")
    return keys


def dense_gf2_closed_subspace_keys(
    bases: Sequence[Sequence[int]],
    ambient_dimension: int,
    subspace_dimension: int,
) -> DenseGF2Keys:
    """Pack and sort a nonempty exact closed-subspace candidate universe."""

    total = _validate_dense_shape(
        ambient_dimension,
        subspace_dimension,
    )
    if not bases or len(bases) > total or len(bases) >= 1 << 32:
        raise ValueError("dense closed GF(2) choices have invalid cardinality")
    if any(
        len(basis) != subspace_dimension
        or any(
            not isinstance(value, int)
            or isinstance(value, bool)
            or value < 0
            or value >= 1 << ambient_dimension
            for value in basis
        )
        for basis in bases
    ):
        raise ValueError("dense closed GF(2) bases have the wrong shape")
    rows = np.asarray(bases, dtype=np.uint16)
    try:
        canonical = _canonical_independent_rows(
            rows,
            ambient_dimension,
        )
    except RuntimeError as error:
        raise ValueError(
            "dense closed GF(2) bases must be canonical"
        ) from error
    if not np.array_equal(canonical, rows):
        raise ValueError("dense closed GF(2) bases must be canonical")
    keys = _pack_basis_rows(rows, ambient_dimension)
    keys.sort()
    if len(keys) > 1 and np.any(keys[1:] <= keys[:-1]):
        raise ValueError("dense closed GF(2) bases must be duplicate-free")
    return keys


def dense_gf2_unpack_basis(
    key: int,
    ambient_dimension: int,
    subspace_dimension: int,
) -> tuple[int, ...]:
    """Unpack one fixed-rank basis key into its canonical row tuple."""

    _validate_dense_shape(ambient_dimension, subspace_dimension)
    if key < 0 or key >= 1 << (
        ambient_dimension * subspace_dimension
    ):
        raise ValueError("dense GF(2) basis key is out of range")
    mask = (1 << ambient_dimension) - 1
    return tuple(
        (key >> (ambient_dimension * index)) & mask
        for index in range(subspace_dimension - 1, -1, -1)
    )


def _unpack_basis_rows(
    keys: DenseGF2Keys,
    ambient_dimension: int,
    subspace_dimension: int,
) -> NDArray[np.uint16]:
    mask = np.uint64((1 << ambient_dimension) - 1)
    rows = np.empty(
        (len(keys), subspace_dimension),
        dtype=np.uint16,
    )
    for index in range(subspace_dimension):
        shift = ambient_dimension * (
            subspace_dimension - 1 - index
        )
        rows[:, index] = (
            (keys >> np.uint64(shift)) & mask
        ).astype(np.uint16)
    return rows


def _pack_basis_rows(
    rows: NDArray[np.uint16],
    ambient_dimension: int,
) -> DenseGF2Keys:
    keys = np.zeros(len(rows), dtype=np.uint64)
    for index in range(rows.shape[1]):
        keys <<= np.uint64(ambient_dimension)
        keys |= rows[:, index].astype(np.uint64)
    return keys


def _canonical_independent_rows(
    rows: NDArray[np.uint16],
    ambient_dimension: int,
) -> NDArray[np.uint16]:
    """Vectorize exact Gauss-Jordan reduction of independent row families."""

    answer = np.array(rows, dtype=np.uint16, copy=True)
    count, subspace_dimension = answer.shape
    ranks = np.zeros(count, dtype=np.uint8)
    row_indices = np.arange(count)
    column_indices = np.arange(subspace_dimension)
    for pivot in range(ambient_dimension - 1, -1, -1):
        eligible = (
            (
                (answer >> np.uint16(pivot))
                & np.uint16(1)
            ).astype(bool)
            & (column_indices[None, :] >= ranks[:, None])
        )
        active = eligible.any(axis=1)
        if not active.any():
            continue
        selected_rows = row_indices[active]
        sources = eligible[active].argmax(axis=1)
        destinations = ranks[active].astype(np.intp)
        displaced = answer[selected_rows, destinations].copy()
        answer[selected_rows, destinations] = answer[
            selected_rows,
            sources,
        ]
        answer[selected_rows, sources] = displaced
        pivot_rows = answer[selected_rows, destinations].copy()
        reduce_mask = (
            (
                answer[selected_rows] >> np.uint16(pivot)
            )
            & np.uint16(1)
        ).astype(bool)
        reduce_mask[
            np.arange(len(selected_rows)),
            destinations,
        ] = False
        answer[selected_rows] ^= (
            reduce_mask.astype(np.uint16)
            * pivot_rows[:, None]
        )
        ranks[active] += 1
    if np.any(ranks != subspace_dimension):
        raise RuntimeError("a dense GF(2) action lowered subspace rank")
    return answer


def dense_gf2_action_neighbors(
    keys: DenseGF2Keys,
    ambient_dimension: int,
    subspace_dimension: int,
    action_tables: Sequence[Sequence[int]],
    *,
    progress: DenseGF2ProgressCallback | None = None,
    chunk_size: int = 262_144,
) -> DenseGF2Neighbors:
    """Materialize exact generator neighbors in a complete packed universe."""

    return _dense_gf2_action_neighbors(
        keys,
        ambient_dimension,
        subspace_dimension,
        action_tables,
        progress=progress,
        chunk_size=chunk_size,
        require_complete=True,
    )


def dense_gf2_closed_action_neighbors(
    keys: DenseGF2Keys,
    ambient_dimension: int,
    subspace_dimension: int,
    action_tables: Sequence[Sequence[int]],
    *,
    progress: DenseGF2ProgressCallback | None = None,
    chunk_size: int = 262_144,
) -> DenseGF2Neighbors:
    """Materialize exact generator neighbors in a packed closed subset."""

    return _dense_gf2_action_neighbors(
        keys,
        ambient_dimension,
        subspace_dimension,
        action_tables,
        progress=progress,
        chunk_size=chunk_size,
        require_complete=False,
    )


def _dense_gf2_action_neighbors(
    keys: DenseGF2Keys,
    ambient_dimension: int,
    subspace_dimension: int,
    action_tables: Sequence[Sequence[int]],
    *,
    progress: DenseGF2ProgressCallback | None,
    chunk_size: int,
    require_complete: bool,
) -> DenseGF2Neighbors:
    """Implement complete- and closed-universe exact neighbor tables."""

    total = _validate_dense_shape(
        ambient_dimension,
        subspace_dimension,
    )
    if (
        keys.dtype != np.uint64
        or keys.ndim != 1
        or not keys.size
        or len(keys) > total
        or (require_complete and len(keys) != total)
        or (len(keys) > 1 and np.any(keys[1:] <= keys[:-1]))
    ):
        scope = "complete" if require_complete else "closed"
        raise ValueError(
            f"dense GF(2) keys must be a sorted {scope} universe"
        )
    packed_bits = ambient_dimension * subspace_dimension
    if (
        packed_bits < 64
        and keys[-1] >= np.uint64(1 << packed_bits)
    ):
        raise ValueError("a dense GF(2) basis key is out of range")
    if progress is not None and not callable(progress):
        raise TypeError("progress must be callable")
    if chunk_size < 1:
        raise ValueError("chunk_size must be positive")
    if len(keys) >= 1 << 32:
        raise ValueError("dense GF(2) neighbor indices require more than 32 bits")
    normalized_tables = tuple(
        tuple(int(value) for value in table)
        for table in action_tables
    )
    if (
        any(
            len(table) != 1 << ambient_dimension
            for table in normalized_tables
        )
        or any(
            value < 0 or value >= 1 << ambient_dimension
            for table in normalized_tables
            for value in table
        )
    ):
        raise ValueError("dense GF(2) action tables have the wrong shape")
    tables = np.asarray(normalized_tables, dtype=np.uint16)
    edge_total = len(keys) * len(tables)
    progress and progress(0, edge_total)
    neighbors = np.empty(
        (len(keys), len(tables)),
        dtype=np.uint32,
    )
    seen_images = np.empty(len(keys), dtype=bool)
    completed = 0
    for generator_index, table in enumerate(tables):
        for start in range(0, len(keys), chunk_size):
            stop = min(start + chunk_size, len(keys))
            rows = _unpack_basis_rows(
                keys[start:stop],
                ambient_dimension,
                subspace_dimension,
            )
            images = _canonical_independent_rows(
                table[rows],
                ambient_dimension,
            )
            image_keys = _pack_basis_rows(
                images,
                ambient_dimension,
            )
            indices = np.searchsorted(keys, image_keys)
            if np.any(indices >= len(keys)):
                raise RuntimeError("a dense GF(2) action left its universe")
            if np.any(keys[indices] != image_keys):
                raise RuntimeError("a dense GF(2) action left its universe")
            neighbors[start:stop, generator_index] = (
                indices.astype(np.uint32)
            )
            completed += stop - start
            progress and progress(completed, edge_total)
        seen_images.fill(False)
        seen_images[neighbors[:, generator_index]] = True
        if not seen_images.all():
            raise RuntimeError(
                "a dense GF(2) generator is not a permutation"
            )
    return neighbors
