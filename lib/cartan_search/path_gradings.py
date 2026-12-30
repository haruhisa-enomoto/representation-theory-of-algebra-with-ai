"""Rank-generic positive gradings forced by path-support data."""

from __future__ import annotations

import collections
from dataclasses import dataclass
from typing import Sequence

from .profiles import Matrix, radical_square_corner_budgets
from .weights import equation_rref, positive_integral_weight


Edge = tuple[int, int]
VertexPath = tuple[int, ...]
CountVector = tuple[int, ...]


@dataclass(frozen=True)
class SupportForcedPathGrading:
    """A positive edge-type grading for every support-compatible relation."""

    edge_types: tuple[Edge, ...]
    edge_multiplicities: tuple[int, ...]
    maximum_path_length: int
    positive_integral_weight: tuple[int, ...]
    equation_rank: int
    compatible_path_counts_by_length: tuple[tuple[int, int], ...]
    endpoint_path_counts: tuple[tuple[int, int, int], ...]
    endpoint_weighted_degrees: tuple[tuple[int, int, int], ...]

    def to_dict(self) -> dict[str, object]:
        return {
            "edge_types": [list(edge) for edge in self.edge_types],
            "edge_multiplicities": list(self.edge_multiplicities),
            "maximum_path_length": self.maximum_path_length,
            "positive_integral_weight": list(self.positive_integral_weight),
            "equation_rank": self.equation_rank,
            "compatible_path_counts_by_length": {
                str(length): count
                for length, count in self.compatible_path_counts_by_length
            },
            "endpoint_path_counts": [
                {
                    "source": source,
                    "target": target,
                    "path_count": count,
                }
                for source, target, count in self.endpoint_path_counts
            ],
            "endpoint_weighted_degrees": [
                {
                    "source": source,
                    "target": target,
                    "weighted_degree": degree,
                }
                for source, target, degree in self.endpoint_weighted_degrees
            ],
        }


def _support_paths(arrows: Matrix, length: int) -> tuple[VertexPath, ...]:
    partial: tuple[VertexPath, ...] = tuple((vertex,) for vertex in range(len(arrows)))
    for _step in range(length):
        partial = tuple(
            (*path, target)
            for path in partial
            for target in range(len(arrows))
            if arrows[path[-1]][target]
        )
    return partial


def _support_compatible(
    path: VertexPath,
    higher_corner_budgets: Matrix,
) -> bool:
    return all(
        higher_corner_budgets[path[end]][path[start]] > 0
        for start in range(len(path))
        for end in range(start + 2, len(path))
    )


def _count_vector(path: VertexPath, positions: dict[Edge, int]) -> CountVector:
    vector = [0] * len(positions)
    for edge in zip(path, path[1:]):
        vector[positions[edge]] += 1
    return tuple(vector)


def support_forced_path_grading(
    cartan: Sequence[Sequence[int]],
    arrows: Sequence[Sequence[int]],
    maximum_path_length: int,
) -> SupportForcedPathGrading | None:
    """Find a positive grading forced by Cartan and arrow support.

    A vertex path is retained when every contiguous subpath of length at
    least two has positive residual capacity in its endpoint corner.  The
    resulting certificate assigns one weight to each supported arrow type
    and requires all retained paths with the same endpoints to have equal
    weighted degree. Parallel arrows of one type receive the same weight.

    Returning ``None`` means that this sufficient support-level grading test
    found no positive solution; it is not a nonexistence result for a
    particular presentation.
    """

    if not isinstance(maximum_path_length, int) or isinstance(
        maximum_path_length, bool
    ):
        raise TypeError("maximum_path_length must be an integer")
    if maximum_path_length < 2:
        raise ValueError("maximum_path_length must be at least two")

    higher = radical_square_corner_budgets(cartan, arrows)
    checked_arrows = tuple(tuple(row) for row in arrows)
    size = len(checked_arrows)
    edges = tuple(
        (source, target)
        for source in range(size)
        for target in range(size)
        if checked_arrows[source][target]
    )
    if not edges:
        return None
    positions = {edge: index for index, edge in enumerate(edges)}

    grouped: dict[Edge, list[CountVector]] = collections.defaultdict(list)
    path_counts = []
    for length in range(2, maximum_path_length + 1):
        compatible = tuple(
            path
            for path in _support_paths(checked_arrows, length)
            if _support_compatible(path, higher)
        )
        path_counts.append((length, len(compatible)))
        for path in compatible:
            grouped[(path[0], path[-1])].append(_count_vector(path, positions))

    support_pattern = tuple(
        tuple(sorted(vectors)) for _endpoint, vectors in sorted(grouped.items())
    )
    rref = equation_rref(support_pattern, len(edges))
    weight = positive_integral_weight(rref, len(edges))
    if weight is None:
        return None
    if not all(value > 0 for value in weight):
        raise RuntimeError("path-grading solver returned a nonpositive weight")

    endpoint_degrees = []
    endpoint_counts = []
    for (source, target), vectors in sorted(grouped.items()):
        degrees = {
            sum(count * value for count, value in zip(vector, weight, strict=True))
            for vector in vectors
        }
        if len(degrees) != 1:
            raise RuntimeError(
                "path-grading weight does not equalize an endpoint corner"
            )
        endpoint_counts.append((source, target, len(vectors)))
        endpoint_degrees.append((source, target, next(iter(degrees))))

    return SupportForcedPathGrading(
        edge_types=edges,
        edge_multiplicities=tuple(
            checked_arrows[source][target] for source, target in edges
        ),
        maximum_path_length=maximum_path_length,
        positive_integral_weight=weight,
        equation_rank=len(rref),
        compatible_path_counts_by_length=tuple(path_counts),
        endpoint_path_counts=tuple(endpoint_counts),
        endpoint_weighted_degrees=tuple(endpoint_degrees),
    )
