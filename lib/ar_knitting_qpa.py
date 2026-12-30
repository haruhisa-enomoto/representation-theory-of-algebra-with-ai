"""Enumerate indecomposable modules by Auslander--Reiten knitting in QPA.

This module orchestrates QPA's module operations; it does not implement module
theory independently.  Knitting is the default way to construct ``ind A`` for
a representation-finite algebra.  QPA's bounded-length enumerator constructs
every module through the bound before filtering for indecomposables, so it is
normally much more expensive.

The walk follows every irreducible predecessor and successor.  Consequently,
queue exhaustion constructs a finite AR component.  Auslander's finite-
component theorem then makes that component the whole AR quiver of a connected
Artin algebra; for a disconnected algebra the argument applies blockwise.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import qpa


@dataclass(frozen=True)
class ArKnittingResult:
    """Result of a capped Auslander--Reiten knitting run.

    ``exhausted`` means that every irreducible predecessor and successor of
    every discovered module is already present.  By Auslander's finite-
    component theorem, this is also a completeness certificate for ``ind A``.
    """

    modules: tuple[Any, ...]
    exhausted: bool
    cap: int | None
    expected_count: int | None

    @property
    def module_count(self) -> int:
        return len(self.modules)

    @property
    def expected_count_matches(self) -> bool | None:
        if self.expected_count is None:
            return None
        return self.module_count == self.expected_count

    @property
    def complete(self) -> bool:
        return self.exhausted

    @property
    def completeness_basis(self) -> str | None:
        if not self.complete:
            return None
        return "finite-ar-components"


def isomorphism_class_index(modules: list[Any], candidate: Any) -> int | None:
    """Return the position of a module isomorphic to ``candidate``, if any."""

    for index, module in enumerate(modules):
        if (
            module.dimension_vector == candidate.dimension_vector
            and module.isomorphic_to(candidate)
        ):
            return index
    return None


def _nonzero_indecomposable_summands(module: Any) -> list[Any]:
    if module is None or module.is_zero:
        return []
    return [summand for summand in module.decompose() if not summand.is_zero]


def _irreducible_maps(module: Any, method: str) -> list[Any]:
    """Call one QPA irreducible-map operation, handling its zero-map edge."""

    try:
        return getattr(module, method)()
    except qpa.InvalidInputError as error:
        if "decompose a zero map source" in str(error):
            return []
        raise


def _knitting_neighbors(module: Any) -> list[Any]:
    """Return every endpoint joined to ``module`` by an irreducible map."""

    neighbors: list[Any] = []
    for morphism in _irreducible_maps(
        module, "irreducible_morphisms_ending_in"
    ):
        neighbors.extend(_nonzero_indecomposable_summands(morphism.source))
    for morphism in _irreducible_maps(
        module, "irreducible_morphisms_starting_in"
    ):
        neighbors.extend(_nonzero_indecomposable_summands(morphism.range))
    return neighbors


def knit_indecomposables(
    algebra: Any,
    *,
    cap: int | None = None,
    expected_count: int | None = None,
) -> ArKnittingResult:
    """Walk the AR components seeded by projectives, injectives, and simples.

    The walk follows QPA's irreducible maps in both directions and deduplicates
    their endpoints by QPA module isomorphism.  It visits indecomposables
    rather than enumerating every module up to a length bound.  If the queue
    exhausts, Auslander's finite-component theorem certifies that the catalog
    is all of ``ind A`` (blockwise for a disconnected algebra).

    Args:
        algebra: A QPA path or quotient algebra.
        cap: Optional maximum number of isomorphism classes retained.  If
            another new class would exceed a finite cap, the result has
            ``exhausted=False``.  The default ``None`` performs exact knitting
            until the queue exhausts and is appropriate when representation
            finiteness is known or expected.
        expected_count: Independently known total number of indecomposables.
            A disagreement in either direction raises ``RuntimeError``.

    Returns:
        An :class:`ArKnittingResult`.  Queue exhaustion certifies completeness;
        a cap hit is reported as nonexhaustion.
    """

    if cap is not None and cap <= 0:
        raise ValueError("cap must be positive")
    if expected_count is not None and expected_count < 0:
        raise ValueError("expected_count must be nonnegative")

    modules: list[Any] = []
    queue: list[int] = []

    def add(candidate: Any) -> bool:
        if candidate is None or candidate.is_zero:
            return True
        if isomorphism_class_index(modules, candidate) is not None:
            return True
        if expected_count is not None and len(modules) >= expected_count:
            raise RuntimeError(
                "AR knitting exceeded the independently expected "
                f"indecomposable count {expected_count}"
            )
        if cap is not None and len(modules) >= cap:
            return False
        modules.append(candidate)
        queue.append(len(modules) - 1)
        return True

    seed_families = (
        algebra.indecomposable_projectives(),
        algebra.indecomposable_injectives(),
        algebra.simple_modules(),
    )
    for family in seed_families:
        for seed in family:
            for summand in _nonzero_indecomposable_summands(seed):
                if not add(summand):
                    return ArKnittingResult(
                        tuple(modules),
                        False,
                        cap,
                        expected_count,
                    )

    cursor = 0
    while cursor < len(queue):
        module = modules[queue[cursor]]
        cursor += 1
        for candidate in _knitting_neighbors(module):
            if not add(candidate):
                return ArKnittingResult(
                    tuple(modules),
                    False,
                    cap,
                    expected_count,
                )

    result = ArKnittingResult(
        tuple(modules),
        True,
        cap,
        expected_count,
    )
    if result.expected_count_matches is False:
        raise RuntimeError(
            "completed AR knitting found "
            f"{result.module_count} indecomposables, not the independently "
            f"expected {expected_count}"
        )
    return result


__all__ = [
    "ArKnittingResult",
    "isomorphism_class_index",
    "knit_indecomposables",
]
