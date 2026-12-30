"""Reusable all-degree orthogonality checks for boundedness searches."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

import qpa


ClosureStatus = Literal["certified", "rejected", "unresolved"]


@dataclass(frozen=True)
class SyzygyClosureCheck:
    status: ClosureStatus
    types: tuple[qpa.MatrixModule, ...] = ()
    obstruction_dimension: int | None = None


def indecomposable_summands(module: qpa.MatrixModule) -> list[qpa.MatrixModule]:
    """Decompose a nonzero module, treating the zero module as an empty sum."""
    return [] if module.is_zero else module.decompose()


def isomorphism_type_index(
    modules: list[qpa.MatrixModule] | tuple[qpa.MatrixModule, ...],
    candidate: qpa.MatrixModule,
) -> int | None:
    """Return the index of an isomorphic module, if one is already present."""
    for index, existing in enumerate(modules):
        if (
            candidate.dimension_vector == existing.dimension_vector
            and candidate.isomorphic_to(existing)
        ):
            return index
    return None


def append_isomorphism_type(
    modules: list[qpa.MatrixModule],
    candidate: qpa.MatrixModule,
    type_bound: int,
) -> bool:
    """Append a new isomorphism type, returning false if the bound blocks it."""
    if isomorphism_type_index(modules, candidate) is not None:
        return True
    if len(modules) >= type_bound:
        return False
    modules.append(candidate)
    return True


def self_orthogonal_closure(
    module: qpa.MatrixModule,
    type_bound: int,
    dimension_bound: int | None = None,
) -> SyzygyClosureCheck:
    """Certify all positive self-Ext by finite indecomposable syzygy closure."""
    if module.ext1(module).dimension != 0:
        return SyzygyClosureCheck("rejected")

    first = module.first_syzygy()
    if dimension_bound is not None and first.dimension > dimension_bound:
        return SyzygyClosureCheck(
            "unresolved", obstruction_dimension=first.dimension
        )

    types: list[qpa.MatrixModule] = []
    for summand in indecomposable_summands(first):
        if not append_isomorphism_type(types, summand, type_bound):
            return SyzygyClosureCheck("unresolved", tuple(types))

    position = 0
    while position < len(types):
        current = types[position]
        if current.ext1(module).dimension != 0:
            return SyzygyClosureCheck("rejected")
        next_syzygy = current.first_syzygy()
        if dimension_bound is not None and next_syzygy.dimension > dimension_bound:
            return SyzygyClosureCheck(
                "unresolved",
                tuple(types),
                obstruction_dimension=next_syzygy.dimension,
            )
        for summand in indecomposable_summands(next_syzygy):
            if not append_isomorphism_type(types, summand, type_bound):
                return SyzygyClosureCheck("unresolved", tuple(types))
        position += 1
    return SyzygyClosureCheck("certified", tuple(types))


def orthogonal_using_closure(
    source: qpa.MatrixModule,
    source_closure: SyzygyClosureCheck,
    target: qpa.MatrixModule,
) -> bool:
    """Test all positive Ext from source to target using a certified closure."""
    if source_closure.status != "certified":
        raise ValueError("orthogonality requires a certified source closure")
    return source.ext1(target).dimension == 0 and all(
        syzygy_type.ext1(target).dimension == 0
        for syzygy_type in source_closure.types
    )


def mutually_orthogonal(
    left: qpa.MatrixModule,
    left_closure: SyzygyClosureCheck,
    right: qpa.MatrixModule,
    right_closure: SyzygyClosureCheck,
) -> bool:
    """Test all positive cross-Ext groups in both directions."""
    return orthogonal_using_closure(left, left_closure, right) and orthogonal_using_closure(
        right, right_closure, left
    )
