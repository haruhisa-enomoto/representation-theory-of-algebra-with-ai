"""Compact binary subspace signatures and exact linear-action orbits."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping, Sequence

from lib.cartan_rank_two.gf2 import (
    gf2_apply_linear_map,
    gf2_canonical_basis,
)

from .presentations import PathWord


GF2Columns = tuple[int, ...]
GF2DualChunkTables = tuple[tuple[int, ...], ...]
GF2BasisSignature = bytes


@dataclass(frozen=True)
class GF2BasisSignatureCodec:
    """Pack canonical subspace bases in a fixed binary ambient space."""

    ambient_dimension: int

    def __post_init__(self) -> None:
        if self.ambient_dimension <= 0:
            raise ValueError("ambient_dimension must be positive")

    @property
    def row_bytes(self) -> int:
        return (self.ambient_dimension + 7) // 8

    def encode(
        self,
        rows: Sequence[int],
        *,
        canonicalize: bool = False,
    ) -> GF2BasisSignature:
        checked = tuple(int(row) for row in rows)
        if any(
            row < 0 or row >= 1 << self.ambient_dimension
            for row in checked
        ):
            raise ValueError("basis row lies outside the ambient space")
        if canonicalize:
            checked = gf2_canonical_basis(checked)
        elif checked != gf2_canonical_basis(checked):
            raise ValueError("basis rows are not in canonical form")
        return b"".join(
            row.to_bytes(self.row_bytes, "little") for row in checked
        )

    def decode(self, signature: GF2BasisSignature) -> tuple[int, ...]:
        if len(signature) % self.row_bytes:
            raise ValueError("malformed basis signature")
        rows = tuple(
            int.from_bytes(
                signature[start : start + self.row_bytes],
                "little",
            )
            for start in range(0, len(signature), self.row_bytes)
        )
        if any(row >= 1 << self.ambient_dimension for row in rows):
            raise ValueError("signature row lies outside the ambient space")
        if rows != gf2_canonical_basis(rows):
            raise ValueError("signature basis is not canonical")
        return rows


def gf2_compose_columns(
    left: Sequence[int],
    right: Sequence[int],
) -> GF2Columns:
    """Return the column-encoded linear map ``left`` after ``right``."""

    checked_left = tuple(left)
    checked_right = tuple(right)
    if len(checked_left) != len(checked_right):
        raise ValueError("linear endomorphisms must have the same dimension")
    return tuple(
        gf2_apply_linear_map(checked_left, column)
        for column in checked_right
    )


def gf2_generated_matrix_group(
    generators: Sequence[Sequence[int]],
) -> frozenset[GF2Columns]:
    """Generate a finite binary matrix group from invertible columns."""

    checked = tuple(tuple(generator) for generator in generators)
    if not checked:
        raise ValueError("at least one generator is required")
    dimension = len(checked[0])
    if dimension <= 0 or any(len(generator) != dimension for generator in checked):
        raise ValueError("group generators must have one positive dimension")
    full_rank = tuple(1 << index for index in range(dimension))
    if any(
        len(gf2_canonical_basis(generator)) != dimension
        for generator in checked
    ):
        raise ValueError("group generators must be invertible")

    group = {full_rank}
    pending = [full_rank]
    while pending:
        current = pending.pop()
        for generator in checked:
            image = gf2_compose_columns(generator, current)
            if image not in group:
                group.add(image)
                pending.append(image)
    return frozenset(group)


def gf2_induced_path_action_columns(
    *,
    inverse_arrow_columns: Sequence[int],
    ambient_paths: Sequence[PathWord],
) -> GF2Columns:
    """Induce an inverse arrow change on an ordered fixed-length path space."""

    arrow_columns = tuple(inverse_arrow_columns)
    if not arrow_columns:
        raise ValueError("the arrow space must be nonempty")
    if any(
        column < 0 or column >= 1 << len(arrow_columns)
        for column in arrow_columns
    ):
        raise ValueError("arrow column lies outside the arrow space")
    paths = tuple(tuple(word) for word in ambient_paths)
    if len(set(paths)) != len(paths):
        raise ValueError("ambient paths must be distinct")
    ambient_index = {word: index for index, word in enumerate(paths)}

    columns = []
    for word in paths:
        if any(arrow < 0 or arrow >= len(arrow_columns) for arrow in word):
            raise ValueError("ambient path uses an unknown arrow")
        expansion: set[PathWord] = {()}
        for arrow in word:
            choices = tuple(
                index
                for index in range(len(arrow_columns))
                if arrow_columns[arrow] >> index & 1
            )
            updated: set[PathWord] = set()
            for prefix in expansion:
                for choice in choices:
                    candidate = (*prefix, choice)
                    if candidate in updated:
                        updated.remove(candidate)
                    else:
                        updated.add(candidate)
            expansion = updated
        encoded = 0
        for image in expansion:
            try:
                image_index = ambient_index[image]
            except KeyError as error:
                raise ValueError(
                    "arrow change does not preserve the ambient path space"
                ) from error
            encoded ^= 1 << image_index
        columns.append(encoded)
    return tuple(columns)


def gf2_dual_chunk_tables(
    columns: Sequence[int],
) -> GF2DualChunkTables:
    """Build byte lookup tables for the dual of a column-encoded endomorphism."""

    checked = tuple(columns)
    dimension = len(checked)
    if dimension <= 0:
        raise ValueError("the endomorphism dimension must be positive")
    if any(column < 0 or column >= 1 << dimension for column in checked):
        raise ValueError("endomorphism column lies outside its ambient space")

    dual_images = []
    for coordinate in range(dimension):
        image = 0
        bit = 1 << coordinate
        for column, value in enumerate(checked):
            if value & bit:
                image |= 1 << column
        dual_images.append(image)

    tables = []
    for start in range(0, dimension, 8):
        local = dual_images[start : start + 8]
        table = []
        for value in range(256):
            image = 0
            for bit, vector in enumerate(local):
                if value >> bit & 1:
                    image ^= vector
            table.append(image)
        tables.append(tuple(table))
    return tuple(tables)


def gf2_apply_dual_chunk_tables(
    tables: GF2DualChunkTables,
    value: int,
) -> int:
    """Apply lookup tables returned by :func:`gf2_dual_chunk_tables`."""

    if value < 0:
        raise ValueError("binary vector must be nonnegative")
    answer = 0
    remaining = value
    for table in tables:
        answer ^= table[remaining & 0xFF]
        remaining >>= 8
    if remaining:
        raise ValueError("binary vector exceeds the table source dimension")
    return answer


def gf2_transform_basis_signature(
    signature: GF2BasisSignature,
    *,
    tables: GF2DualChunkTables,
    codec: GF2BasisSignatureCodec,
) -> GF2BasisSignature:
    """Transform and recanonicalize one packed subspace signature."""

    transformed = tuple(
        gf2_apply_dual_chunk_tables(tables, row)
        for row in codec.decode(signature)
    )
    return codec.encode(transformed, canonicalize=True)


@dataclass(frozen=True)
class GF2BasisOrbit:
    """One orbit in a finite exact universe of packed binary subspaces."""

    representative_id: int
    orbit_size: int


def gf2_basis_signature_orbits(
    signature_to_id: Mapping[GF2BasisSignature, int],
    *,
    generator_tables: Sequence[GF2DualChunkTables],
    codec: GF2BasisSignatureCodec,
) -> tuple[GF2BasisOrbit, ...]:
    """Partition an exact signature universe under supplied generators."""

    signatures = dict(signature_to_id)
    if set(signatures.values()) != set(range(len(signatures))):
        raise ValueError("signature identifiers must be consecutive")
    tables = tuple(generator_tables)
    if not tables:
        raise ValueError("at least one action generator is required")

    visited = bytearray(len(signatures))
    orbits = []
    for seed, seed_id in signatures.items():
        if visited[seed_id]:
            continue
        visited[seed_id] = 1
        pending = [seed]
        orbit_size = 0
        while pending:
            current = pending.pop()
            orbit_size += 1
            for action in tables:
                image = gf2_transform_basis_signature(
                    current,
                    tables=action,
                    codec=codec,
                )
                image_id = signatures.get(image)
                if image_id is None:
                    raise ValueError(
                        "an action generator leaves the exact universe"
                    )
                if not visited[image_id]:
                    visited[image_id] = 1
                    pending.append(image)
        orbits.append(
            GF2BasisOrbit(
                representative_id=seed_id,
                orbit_size=orbit_size,
            )
        )
    if not all(visited):
        raise RuntimeError("orbit traversal missed a signature")
    if sum(orbit.orbit_size for orbit in orbits) != len(signatures):
        raise RuntimeError("orbit sizes do not exhaust the universe")
    return tuple(orbits)
