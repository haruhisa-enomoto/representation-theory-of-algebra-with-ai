"""Reusable exact ``GF(2)`` helpers for bipartite radical-layer flags.

A quotient-dual flag records, for each path length and starting vertex, the
subspace dual to the corresponding homogeneous quotient.  The helpers here
extend those spaces by one arrow, enumerate subspaces inside a universal
next layer, and recover minimal homogeneous relation generators.
"""

from __future__ import annotations

import itertools
from functools import lru_cache, reduce
from operator import xor
from typing import Sequence

from .gf2 import (
    GF2Basis,
    gf2_canonical_basis,
    gf2_image_basis,
    gf2_intersection_basis,
    gf2_nullspace,
    gf2_rank,
    gf2_subspaces,
)


BipartiteArrowCounts = tuple[int, int]
BipartiteDualLayer = tuple[GF2Basis, GF2Basis]


def serialize_bipartite_signature(
    signature: Sequence[BipartiteDualLayer],
) -> list[dict[str, list[int]]]:
    """Serialize a quotient-dual signature without changing its bases."""

    return [
        {
            "h0_basis": list(layer[0]),
            "h1_basis": list(layer[1]),
        }
        for layer in signature
    ]


def deserialize_bipartite_signature(
    rows: object,
) -> tuple[BipartiteDualLayer, ...]:
    """Parse the JSON representation of a quotient-dual signature."""

    if not isinstance(rows, list):
        raise TypeError("a serialized bipartite signature must be a list")
    signature = []
    for degree, row in enumerate(rows, start=1):
        if not isinstance(row, dict):
            raise TypeError(f"degree-{degree} signature row must be an object")
        components = []
        for key in ("h0_basis", "h1_basis"):
            basis = row.get(key)
            if not isinstance(basis, list):
                raise TypeError(
                    f"degree-{degree} signature {key} must be a list"
                )
            if any(
                not isinstance(value, int)
                or isinstance(value, bool)
                or value < 0
                for value in basis
            ):
                raise ValueError(
                    "signature basis vectors must be nonnegative integers"
                )
            components.append(tuple(basis))
        signature.append(tuple(components))
    return tuple(signature)  # type: ignore[return-value]


@lru_cache(maxsize=None)
def bipartite_words(
    arrow_counts: BipartiteArrowCounts,
    start: int,
    degree: int,
) -> tuple[tuple[int, ...], ...]:
    """Return lexicographically ordered arrow-index words of fixed degree."""

    if len(arrow_counts) != 2 or any(count < 1 for count in arrow_counts):
        raise ValueError("both bipartite arrow counts must be positive")
    if start not in (0, 1):
        raise ValueError("the starting vertex must be zero or one")
    if degree < 0:
        raise ValueError("the path degree must be nonnegative")
    choices = []
    vertex = start
    for _ in range(degree):
        choices.append(range(arrow_counts[vertex]))
        vertex = 1 - vertex
    return tuple(itertools.product(*choices))


def gf2_extend_bipartite_right(
    basis: Sequence[int],
    arrow_counts: BipartiteArrowCounts,
    start: int,
    degree: int,
) -> GF2Basis:
    """Extend every vector in a degree-``degree`` path space on the right."""

    old_dimension = len(bipartite_words(arrow_counts, start, degree))
    final_vertex = (start + degree) % 2
    arrow_count = arrow_counts[final_vertex]
    values = tuple(basis)
    for vector in values:
        if vector < 0 or vector >= 1 << old_dimension:
            raise ValueError("a vector lies outside the declared path space")
    canonical = gf2_canonical_basis(values)
    dilated = []
    for vector in canonical:
        image = 0
        remaining = vector
        while remaining:
            bit = remaining & -remaining
            image |= 1 << ((bit.bit_length() - 1) * arrow_count)
            remaining ^= bit
        dilated.append(image)
    return tuple(
        image << arrow
        for image in dilated
        for arrow in reversed(range(arrow_count))
    )


def gf2_extend_bipartite_left(
    basis: Sequence[int],
    arrow_counts: BipartiteArrowCounts,
    start: int,
    degree: int,
) -> GF2Basis:
    """Extend every compatible degree-``degree`` vector on the left."""

    old_dimension = len(
        bipartite_words(arrow_counts, 1 - start, degree)
    )
    values = tuple(basis)
    for vector in values:
        if vector < 0 or vector >= 1 << old_dimension:
            raise ValueError("a vector lies outside the declared path space")
    canonical = gf2_canonical_basis(values)
    return tuple(
        vector << (arrow * old_dimension)
        for arrow in reversed(range(arrow_counts[start]))
        for vector in canonical
    )


def _canonical_bipartite_layer(
    layer: BipartiteDualLayer,
    arrow_counts: BipartiteArrowCounts,
    degree: int,
) -> BipartiteDualLayer:
    """Validate and canonicalize one declared homogeneous path layer."""

    if len(layer) != 2:
        raise ValueError("a bipartite layer must have two components")
    components = []
    for start, component in enumerate(layer):
        width = len(bipartite_words(arrow_counts, start, degree))
        values = tuple(component)
        if any(
            value < 0 or value >= 1 << width
            for value in values
        ):
            raise ValueError("a vector lies outside the declared path space")
        components.append(gf2_canonical_basis(values))
    return tuple(components)  # type: ignore[return-value]


def gf2_universal_bipartite_next(
    layer: BipartiteDualLayer,
    arrow_counts: BipartiteArrowCounts,
    degree: int,
) -> BipartiteDualLayer:
    """Return the largest quotient-dual layer compatible with ``layer``."""

    h0, h1 = _canonical_bipartite_layer(
        layer,
        arrow_counts,
        degree,
    )
    if not h0 or not h1:
        return (), ()
    return (
        gf2_intersection_basis(
            gf2_extend_bipartite_right(h0, arrow_counts, 0, degree),
            gf2_extend_bipartite_left(h1, arrow_counts, 0, degree),
        ),
        gf2_intersection_basis(
            gf2_extend_bipartite_right(h1, arrow_counts, 1, degree),
            gf2_extend_bipartite_left(h0, arrow_counts, 1, degree),
        ),
    )


def gf2_universal_bipartite_next_dimensions(
    layer: BipartiteDualLayer,
    arrow_counts: BipartiteArrowCounts,
    degree: int,
) -> tuple[int, int]:
    """Return only the dimensions of the next universal layer.

    This uses ``dim(R intersect L)=dim R+dim L-dim(R+L)`` and avoids
    constructing its canonical basis.
    """

    h0, h1 = _canonical_bipartite_layer(
        layer,
        arrow_counts,
        degree,
    )
    if not h0 or not h1:
        return 0, 0
    canonical_layer = (h0, h1)
    dimensions = []
    for start in (0, 1):
        right = gf2_extend_bipartite_right(
            canonical_layer[start],
            arrow_counts,
            start,
            degree,
        )
        left = gf2_extend_bipartite_left(
            canonical_layer[1 - start],
            arrow_counts,
            start,
            degree,
        )
        dimensions.append(
            len(right)
            + len(left)
            - gf2_rank((*right, *left))
        )
    return tuple(dimensions)  # type: ignore[return-value]


@lru_cache(maxsize=None)
def _abstract_subspaces(dimension: int, target_dimension: int):
    return gf2_subspaces(dimension, target_dimension)


def gf2_subspaces_inside(
    ambient_basis: Sequence[int],
    target_dimension: int,
) -> tuple[GF2Basis, ...]:
    """Enumerate fixed-dimensional subspaces of a represented ambient space."""

    canonical = gf2_canonical_basis(ambient_basis)
    if not 0 <= target_dimension <= len(canonical):
        return ()
    return tuple(
        gf2_image_basis(canonical, abstract)
        for abstract in _abstract_subspaces(len(canonical), target_dimension)
    )


def gf2_complement_basis(
    full_space: Sequence[int],
    contained_space: Sequence[int],
) -> GF2Basis:
    """Choose a deterministic vector-space complement inside ``full_space``."""

    full = gf2_canonical_basis(full_space)
    current = gf2_canonical_basis(contained_space)
    if gf2_canonical_basis((*full, *current)) != full:
        raise ValueError("the proposed contained space is not contained")
    complement = []
    for vector in full:
        enlarged = gf2_canonical_basis((*current, vector))
        if len(enlarged) == len(current):
            continue
        complement.append(vector)
        current = enlarged
    if current != full:
        raise RuntimeError("internal complement construction failed")
    return tuple(complement)


def gf2_one_dimensional_extensions_inside(
    ambient_basis: Sequence[int],
    contained_basis: Sequence[int],
) -> tuple[GF2Basis, ...]:
    """Enumerate one-dimensional extensions inside a represented ambient."""

    ambient = gf2_canonical_basis(ambient_basis)
    contained = gf2_canonical_basis(contained_basis)
    complement = gf2_complement_basis(ambient, contained)
    return tuple(
        sorted(
            gf2_canonical_basis(
                (
                    *contained,
                    reduce(
                        xor,
                        (
                            vector
                            for index, vector in enumerate(complement)
                            if mask >> index & 1
                        ),
                        0,
                    ),
                )
            )
            for mask in range(1, 1 << len(complement))
        )
    )


def _gf2_validated_dual_basis(
    values: Sequence[int],
    ambient_dimension: int,
) -> GF2Basis:
    """Canonicalize a dual basis inside its declared path space."""

    raw = tuple(int(value) for value in values)
    basis = gf2_canonical_basis(raw)
    if any(value >= 1 << ambient_dimension for value in raw):
        raise ValueError("a vector lies outside the declared path space")
    return basis


def _gf2_minimal_relation_complement(
    current_dual: Sequence[int],
    universal_dual: Sequence[int],
    ambient_dimension: int,
) -> GF2Basis:
    """Lift ``ann(current_dual)`` inside the small universal dual space.

    If ``H`` is the current quotient-dual space and ``U`` is its universal
    predecessor, then the new minimal relations form a complement of
    ``U^perp`` inside ``H^perp``.  Pairing with primal representatives dual
    to a basis of ``U`` identifies that quotient directly with
    ``ann(H) <= U^*``.  Working in ``U^*`` avoids constructing the often huge
    ambient nullspace ``H^perp``.
    """

    current = _gf2_validated_dual_basis(
        current_dual,
        ambient_dimension,
    )
    universal = _gf2_validated_dual_basis(
        universal_dual,
        ambient_dimension,
    )
    primal_dual = gf2_primal_representatives_dual_to(
        universal,
        ambient_dimension,
    )
    current_coordinates = tuple(
        sum(
            ((covector & primal).bit_count() % 2) << index
            for index, primal in enumerate(primal_dual)
        )
        for covector in current
    )
    quotient_annihilator = gf2_nullspace(
        current_coordinates,
        len(universal),
    )
    return gf2_canonical_basis(
        reduce(
            xor,
            (
                primal
                for index, primal in enumerate(primal_dual)
                if functional >> index & 1
            ),
            0,
        )
        for functional in quotient_annihilator
    )


def gf2_minimal_bipartite_relation_layers(
    signature: Sequence[BipartiteDualLayer],
    arrow_counts: BipartiteArrowCounts,
) -> tuple[BipartiteDualLayer, ...]:
    """Recover minimal homogeneous relation spaces from a quotient-dual flag.

    The reconstruction works in each small universal quotient-dual layer,
    rather than materializing an ambient path-space nullspace.
    """

    minimal: list[BipartiteDualLayer] = []
    for degree, (h0, h1) in enumerate(signature, start=1):
        ambient0 = len(bipartite_words(arrow_counts, 0, degree))
        ambient1 = len(bipartite_words(arrow_counts, 1, degree))
        h0 = _gf2_validated_dual_basis(h0, ambient0)
        h1 = _gf2_validated_dual_basis(h1, ambient1)
        if degree == 1:
            minimal.append(((), ()))
            continue
        universal0, universal1 = gf2_universal_bipartite_next(
            signature[degree - 2],
            arrow_counts,
            degree - 1,
        )
        minimal.append(
            (
                _gf2_minimal_relation_complement(
                    h0,
                    universal0,
                    ambient0,
                ),
                _gf2_minimal_relation_complement(
                    h1,
                    universal1,
                    ambient1,
                ),
            )
        )
    return tuple(minimal)


def gf2_minimal_bipartite_relation_dimensions(
    signature: Sequence[BipartiteDualLayer],
    arrow_counts: BipartiteArrowCounts,
) -> tuple[tuple[int, int], ...]:
    """Recover only the dimensions of the minimal homogeneous relations."""

    if not signature:
        return ()
    canonical_signature = []
    for degree, layer in enumerate(signature, start=1):
        if len(layer) != 2:
            raise ValueError(
                f"degree-{degree} bipartite layer needs two components"
            )
        components = tuple(
            gf2_canonical_basis(component) for component in layer
        )
        for start, component in enumerate(components):
            ambient_dimension = len(
                bipartite_words(arrow_counts, start, degree)
            )
            if any(vector >= 1 << ambient_dimension for vector in component):
                raise ValueError(
                    "a vector lies outside the declared path space"
                )
        canonical_signature.append(components)

    minimal = [(0, 0)]
    for degree in range(2, len(canonical_signature) + 1):
        universal_dimensions = (
            gf2_universal_bipartite_next_dimensions(
                canonical_signature[degree - 2],  # type: ignore[arg-type]
                arrow_counts,
                degree - 1,
            )
        )
        current_dimensions = tuple(
            len(component)
            for component in canonical_signature[degree - 1]
        )
        relation_dimensions = tuple(
            universal_dimensions[start] - current_dimensions[start]
            for start in (0, 1)
        )
        if any(value < 0 for value in relation_dimensions):
            raise ValueError(
                "a quotient-dual layer exceeds its universal predecessor"
            )
        minimal.append(relation_dimensions)
    return tuple(minimal)  # type: ignore[return-value]


def gf2_primal_representatives_dual_to(
    dual_basis: Sequence[int],
    ambient_dimension: int,
) -> GF2Basis:
    """Choose primal vectors paired Kronecker-dually with ``dual_basis``."""

    raw_dual = tuple(int(value) for value in dual_basis)
    dual = gf2_canonical_basis(raw_dual)
    if ambient_dimension < 0:
        raise ValueError("the ambient dimension must be nonnegative")
    if any(value >= 1 << ambient_dimension for value in raw_dual):
        raise ValueError("a covector lies outside the declared ambient space")
    coordinate_columns = []
    primal_positions = []
    for position in range(ambient_dimension):
        column = sum(
            ((covector >> position) & 1) << index for index, covector in enumerate(dual)
        )
        if len(gf2_canonical_basis((*coordinate_columns, column))) == len(
            coordinate_columns
        ):
            continue
        coordinate_columns.append(column)
        primal_positions.append(position)
        if len(coordinate_columns) == len(dual):
            break
    pivots: dict[int, tuple[int, int]] = {}
    for source_index, column in enumerate(coordinate_columns):
        value = column
        coefficients = 1 << source_index
        while value:
            pivot = value.bit_length() - 1
            previous = pivots.get(pivot)
            if previous is None:
                pivots[pivot] = (value, coefficients)
                break
            value ^= previous[0]
            coefficients ^= previous[1]
        if not value:
            raise RuntimeError("selected pairing columns became dependent")
    if len(pivots) != len(dual):
        raise RuntimeError("the dual pairing matrix lost rank")

    representatives = []
    for target_index in range(len(dual)):
        target = 1 << target_index
        source = 0
        while target:
            pivot = target.bit_length() - 1
            row = pivots.get(pivot)
            if row is None:
                raise RuntimeError("the dual pairing matrix is not onto")
            target ^= row[0]
            source ^= row[1]
        representative = 0
        for source_index, position in enumerate(primal_positions):
            if source >> source_index & 1:
                representative |= 1 << position
        representatives.append(representative)
    if any(
        tuple(
            (covector & representative).bit_count() % 2
            for representative in representatives
        )
        != tuple(
            int(row_index == column_index)
            for column_index in range(len(dual))
        )
        for row_index, covector in enumerate(dual)
    ):
        raise RuntimeError("primal representatives are not pairing-dual")
    return tuple(representatives)
