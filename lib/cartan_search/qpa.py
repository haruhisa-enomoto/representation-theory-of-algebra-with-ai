"""Thin QPA adapter for fixed-order reduced quiver presentations."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Sequence

from .presentations import (
    Arrow,
    PathWord,
    TailCoordinate,
    composable_words,
)


@dataclass(frozen=True)
class QpaPathContext:
    """A QPA path algebra and its fixed ordered arrow generators."""

    vertex_count: int
    arrows: tuple[Arrow, ...]
    parent: Any = field(repr=False, compare=False)
    generators: tuple[Any, ...] = field(repr=False, compare=False)


def gf2_path_algebra_context(
    *,
    vertex_count: int,
    arrows: Sequence[Arrow],
) -> QpaPathContext:
    """Construct the fixed labeled path algebra over ``GF(2)``."""

    if vertex_count <= 0:
        raise ValueError("vertex_count must be positive")
    checked_arrows = tuple(tuple(arrow) for arrow in arrows)
    if any(len(arrow) != 3 for arrow in checked_arrows):
        raise ValueError("each arrow must have source, target, and parallel index")
    if any(
        source < 0
        or source >= vertex_count
        or target < 0
        or target >= vertex_count
        or parallel < 0
        for source, target, parallel in checked_arrows
    ):
        raise ValueError("arrow data are incompatible with vertex_count")

    import qpa

    specifications = [
        (f"v{source}", f"v{target}", f"a{index}")
        for index, (source, target, _parallel) in enumerate(checked_arrows)
    ]
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(
            [f"v{vertex}" for vertex in range(vertex_count)],
            specifications,
        ),
    )
    generators = tuple(
        parent.generator(f"a{index}")
        for index in range(len(checked_arrows))
    )
    return QpaPathContext(
        vertex_count=vertex_count,
        arrows=checked_arrows,
        parent=parent,
        generators=generators,
    )


def _path_element(context: QpaPathContext, word: PathWord):
    if not word:
        raise ValueError("relations and tails must use nonempty paths")
    if any(index < 0 or index >= len(context.generators) for index in word):
        raise ValueError("path contains an unknown arrow index")
    answer = context.generators[word[0]]
    for arrow in word[1:]:
        answer = answer * context.generators[arrow]
    return answer


def gf2_quotient_from_reduced_basis(
    context: QpaPathContext,
    *,
    tips: Sequence[PathWord],
    coordinates: Sequence[TailCoordinate],
    values: Sequence[int],
    truncate_at_length: int | None = None,
):
    """Construct the QPA quotient for one reduced-basis coefficient vector.

    When ``truncate_at_length`` is supplied, every path of that exact length
    is also imposed as zero.  Use ``L+1`` for a radical-filtered chart whose
    prescribed final nonzero radical layer has degree ``L``.
    """

    checked_tips = tuple(tuple(tip) for tip in tips)
    checked_coordinates = tuple(
        (tuple(tip), tuple(tail)) for tip, tail in coordinates
    )
    checked_values = tuple(values)
    if len(checked_values) != len(checked_coordinates):
        raise ValueError("one coefficient is required for each tail coordinate")
    if any(value not in (0, 1, False, True) for value in checked_values):
        raise ValueError("GF(2) coefficients must be zero or one")
    if truncate_at_length is not None and truncate_at_length < 2:
        raise ValueError("truncate_at_length must be at least two")
    tails = {tip: [] for tip in checked_tips}
    for coefficient, (tip, tail) in zip(
        checked_values,
        checked_coordinates,
        strict=True,
    ):
        if tip not in tails:
            raise ValueError("tail coordinate refers to an unknown tip")
        if coefficient:
            tails[tip].append(tail)

    relations = []
    for tip in checked_tips:
        relation = _path_element(context, tip)
        for tail in tails[tip]:
            relation = relation + _path_element(context, tail)
        relations.append(relation)
    if truncate_at_length is not None:
        relations.extend(
            _path_element(context, word)
            for word in composable_words(
                context.arrows,
                truncate_at_length,
            )
        )
    return context.parent.quotient(relations)
