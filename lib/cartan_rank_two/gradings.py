"""Positive-weight and recursive-guard tests for relation supports.

The tests depend only on the arrow-count vectors of the paths occurring in
each relation.  They are therefore suitable for cheaply screening a reduced
QPA presentation before attempting homological calculations.
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass
from functools import lru_cache
from typing import Any, Iterable, Sequence

from sympy import Matrix

from lib.cartan_search.weights import (
    CountVector,
    Rref,
    SupportPattern,
    equation_rref,
    positive_integral_weight,
)


def arrow_count_vector(path: object, names: Sequence[str]) -> CountVector:
    """Count occurrences of each arrow name in a nontrivial path."""

    word = str(path).split("*")
    if not word or any(arrow not in names for arrow in word):
        raise ValueError(f"path {path!s} contains an unknown arrow")
    return tuple(word.count(name) for name in names)


def relation_support_pattern(
    relations: Iterable[Any],
    names: Sequence[str],
) -> SupportPattern:
    """Return the sorted arrow-count supports of nonmonomial relations."""

    supports = []
    for relation in relations:
        vectors = tuple(
            sorted(
                arrow_count_vector(path, names) for path, _coefficient in relation.terms
            )
        )
        if len(vectors) >= 2:
            supports.append(vectors)
    return tuple(sorted(supports))


@lru_cache(maxsize=8192)
def _projected_rref(rref: Rref, columns: tuple[int, ...]) -> Rref:
    if not rref:
        return ()
    rows = [tuple(row[index] for index in columns) for row in rref]
    if not any(any(row) for row in rows):
        return ()
    reduced, _pivots = Matrix(rows).rref()
    return tuple(
        tuple(value for value in reduced.row(index))
        for index in range(reduced.rows)
        if any(reduced.row(index))
    )


@dataclass(frozen=True)
class GuardStep:
    """One stage of the recursive nonnegative-weight guard."""

    active_generators: tuple[int, ...]
    internal_relation_pair_count: int
    removed_positive_weight_generators: tuple[int, ...]
    nonnegative_integral_weight: tuple[int, ...]

    def to_dict(self) -> dict[str, object]:
        return {
            "active_generators": list(self.active_generators),
            "internal_relation_pair_count": self.internal_relation_pair_count,
            "removed_positive_weight_generators": list(
                self.removed_positive_weight_generators
            ),
            "nonnegative_integral_weight": list(self.nonnegative_integral_weight),
        }


def saorin_guard_sequence(
    support_pattern: SupportPattern,
    arrow_count: int,
) -> tuple[GuardStep, ...] | None:
    """Find a recursive guard sequence, or return ``None`` if none exists."""

    if arrow_count <= 0:
        raise ValueError("arrow_count must be positive")
    all_generators = tuple(range(arrow_count))
    relation_pairs = tuple(
        pair
        for relation_support in support_pattern
        for pair in itertools.combinations(relation_support, 2)
    )

    @lru_cache(maxsize=None)
    def search(active: tuple[int, ...]) -> tuple[GuardStep, ...] | None:
        if not active:
            return ()
        active_set = set(active)
        internal_pairs = tuple(
            pair
            for pair in relation_pairs
            if all(
                all(
                    count == 0
                    for index, count in enumerate(vector)
                    if index not in active_set
                )
                for vector in pair
            )
        )
        internal_rref = equation_rref(internal_pairs, arrow_count)
        for size in range(len(active), 0, -1):
            for removed in itertools.combinations(active, size):
                restricted = _projected_rref(internal_rref, removed)
                local_weight = positive_integral_weight(restricted, len(removed))
                if local_weight is None:
                    continue
                remaining = tuple(index for index in active if index not in removed)
                tail = search(remaining)
                if tail is None:
                    continue
                weight = [0] * arrow_count
                for index, value in zip(removed, local_weight, strict=True):
                    weight[index] = value
                if not all(
                    sum(coefficient * value for coefficient, value in zip(row, weight))
                    == 0
                    for row in internal_rref
                ):
                    raise RuntimeError("guard weight failed its internal equations")
                return (
                    GuardStep(
                        active_generators=active,
                        internal_relation_pair_count=len(internal_pairs),
                        removed_positive_weight_generators=removed,
                        nonnegative_integral_weight=tuple(weight),
                    ),
                    *tail,
                )
        return None

    return search(all_generators)


@dataclass(frozen=True)
class RelationGradingCertificate:
    """Complete support-level grading classification for a relation basis."""

    support_pattern: SupportPattern
    equation_rref: Rref
    positive_weight: tuple[int, ...] | None
    guard_sequence: tuple[GuardStep, ...] | None

    @property
    def category(self) -> str:
        if self.positive_weight is not None:
            return "positive_weight"
        if self.guard_sequence is not None:
            return "saorin_guard_only"
        return "neither"

    def to_dict(self) -> dict[str, object]:
        def rational(value: Any) -> int | str:
            return int(value) if value.q == 1 else f"{value.p}/{value.q}"

        return {
            "support_pattern": [
                [list(vector) for vector in support] for support in self.support_pattern
            ],
            "equation_rref": [
                [rational(value) for value in row] for row in self.equation_rref
            ],
            "positive_integral_weight": (
                list(self.positive_weight) if self.positive_weight is not None else None
            ),
            "saorin_guard_sequence": (
                [step.to_dict() for step in self.guard_sequence]
                if self.guard_sequence is not None
                else None
            ),
            "category": self.category,
        }


def grading_certificate(
    relations: Iterable[Any],
    names: Sequence[str],
) -> RelationGradingCertificate:
    """Classify a reduced relation basis by weights and the recursive guard."""

    support_pattern = relation_support_pattern(relations, names)
    rref = equation_rref(support_pattern, len(names))
    weight = positive_integral_weight(rref, len(names))
    guard = (
        None
        if weight is not None
        else saorin_guard_sequence(support_pattern, len(names))
    )
    return RelationGradingCertificate(
        support_pattern=support_pattern,
        equation_rref=rref,
        positive_weight=weight,
        guard_sequence=guard,
    )


def gf2_component_relation_support_pattern(
    relations: Iterable[Iterable[Sequence[int]]],
    arrow_counts: Sequence[int],
) -> SupportPattern:
    """Return arrow-count supports from the runner's GF(2) block encoding."""

    counts = tuple(arrow_counts)
    if len(counts) != 2 or any(
        not isinstance(count, int) or isinstance(count, bool) or count <= 0
        for count in counts
    ):
        raise ValueError("arrow_counts must contain two positive integers")

    # Imported lazily to keep symbolic grading utilities independent of the
    # heavier flag machinery until this exact encoding is requested.
    from .flags import bipartite_words

    offsets = (0, counts[0])
    supports = []
    for relation in relations:
        support = []
        endpoint = None
        for component in relation:
            if len(component) != 3:
                raise ValueError("relation components must be [start, degree, bits]")
            start, degree, bits = component
            if (
                not isinstance(start, int)
                or isinstance(start, bool)
                or start not in (0, 1)
                or not isinstance(degree, int)
                or isinstance(degree, bool)
                or degree <= 0
                or not isinstance(bits, int)
                or isinstance(bits, bool)
                or bits < 0
            ):
                raise ValueError("a relation component is invalid")
            component_endpoint = (start, (start + degree) % 2)
            if endpoint is None:
                endpoint = component_endpoint
            elif endpoint != component_endpoint:
                raise ValueError("relation components have different endpoints")
            words = bipartite_words(counts, start, degree)
            if bits >= 1 << len(words):
                raise ValueError("relation component lies outside its path block")
            for word_index, word in enumerate(words):
                if not bits >> word_index & 1:
                    continue
                vector = [0] * sum(counts)
                vertex = start
                for arrow_index in word:
                    vector[offsets[vertex] + arrow_index] += 1
                    vertex = 1 - vertex
                support.append(tuple(vector))
        if not support:
            raise ValueError("a defining relation cannot be zero")
        if len(support) >= 2:
            supports.append(tuple(sorted(support)))
    return tuple(sorted(supports))


def gf2_component_grading_certificate(
    relations: Iterable[Iterable[Sequence[int]]],
    arrow_counts: Sequence[int],
) -> RelationGradingCertificate:
    """Classify a runner-encoded GF(2) relation basis by positive weights."""

    support_pattern, rref, weight = _gf2_component_grading_data(
        relations,
        arrow_counts,
    )
    arrow_count = sum(arrow_counts)
    guard = (
        None
        if weight is not None
        else saorin_guard_sequence(
            support_pattern,
            arrow_count,
        )
    )
    return RelationGradingCertificate(
        support_pattern=support_pattern,
        equation_rref=rref,
        positive_weight=weight,
        guard_sequence=guard,
    )


def gf2_component_positive_grading_certificate(
    relations: Iterable[Iterable[Sequence[int]]],
    arrow_counts: Sequence[int],
) -> RelationGradingCertificate | None:
    """Return an exact positive-grading certificate, if one exists.

    A miss is deliberately represented by ``None``: unlike
    :func:`gf2_component_grading_certificate`, this screen does not compute
    the recursive Saorín guard and therefore makes no claim about that guard.
    """

    support_pattern, rref, weight = _gf2_component_grading_data(
        relations,
        arrow_counts,
    )
    if weight is None:
        return None
    return RelationGradingCertificate(
        support_pattern=support_pattern,
        equation_rref=rref,
        positive_weight=weight,
        guard_sequence=None,
    )


def _gf2_component_grading_data(
    relations: Iterable[Iterable[Sequence[int]]],
    arrow_counts: Sequence[int],
) -> tuple[SupportPattern, Rref, tuple[int, ...] | None]:
    """Compute the shared exact data for the two GF(2) grading boundaries."""

    support_pattern = gf2_component_relation_support_pattern(
        relations,
        arrow_counts,
    )
    arrow_count = sum(arrow_counts)
    rref = equation_rref(support_pattern, arrow_count)
    weight = positive_integral_weight(rref, arrow_count)
    return support_pattern, rref, weight
