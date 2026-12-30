"""Exact arithmetic frontiers for three-simple global dimension at most three.

The public boundary deliberately consists of two stages: Cartan/arrow pair
enumeration and radical-profile enumeration.  Presentation-specific work and
later structural screens stay outside this module.
"""

from __future__ import annotations

import collections
import itertools
from dataclasses import dataclass
from typing import Sequence

from .profiles import (
    LayerProfile,
    Matrix,
    gldim_three_profile_screen,
    necessary_radical_layer_profiles,
    radical_square_corner_budgets,
    second_syzygy_composition_dimensions,
)


RANK = 3
PERMUTATIONS = tuple(itertools.permutations(range(RANK)))
RankThreePair = tuple[Matrix, Matrix]
RankThreeProfile = tuple[Matrix, Matrix, LayerProfile]


@dataclass(frozen=True)
class RankThreePairFrontier:
    """Complete loopless strongly-connected Cartan/arrow arithmetic stage."""

    dimension: int
    cartan_compositions: int
    det_minus_one_labeled_cartans: int
    strongly_connected_labeled_pairs: int
    nonnegative_syzygy_labeled_pairs: int
    j3_capacity_labeled_pairs: int
    pair_frontier_cartan_orbits: int
    pair_orbit_size_distribution: tuple[tuple[int, int], ...]
    representatives: tuple[RankThreePair, ...]

    @property
    def pair_orbits(self) -> int:
        return len(self.representatives)

    def census_dict(self) -> dict[str, object]:
        return {
            "dimension": self.dimension,
            "cartan_compositions": self.cartan_compositions,
            "det_minus_one_labeled_cartans": (self.det_minus_one_labeled_cartans),
            "strongly_connected_labeled_pairs": (self.strongly_connected_labeled_pairs),
            "nonnegative_syzygy_labeled_pairs": (self.nonnegative_syzygy_labeled_pairs),
            "j3_capacity_labeled_pairs": self.j3_capacity_labeled_pairs,
            "pair_frontier_cartan_orbits": (
                self.pair_frontier_cartan_orbits
            ),
            "pair_orbits": self.pair_orbits,
            "pair_orbit_size_distribution": {
                str(size): count for size, count in self.pair_orbit_size_distribution
            },
        }


@dataclass(frozen=True)
class RankThreeProfileFrontier:
    """Complete radical-profile stage over canonical pair representatives."""

    pair_representatives: int
    fixed_pair_profile_occurrences: int
    fixed_pair_status_counts: tuple[tuple[str, int], ...]
    labeled_profile_checksum: int
    profile_orbits: int
    profile_orbit_size_distribution: tuple[tuple[int, int], ...]
    surviving_profiles: tuple[RankThreeProfile, ...]

    @property
    def survivor_profile_orbits(self) -> int:
        return len(self.surviving_profiles)

    @property
    def survivor_pair_orbits(self) -> int:
        return len(
            {(cartan, arrows) for cartan, arrows, _layers in self.surviving_profiles}
        )

    def census_dict(self) -> dict[str, object]:
        return {
            "pair_representatives": self.pair_representatives,
            "fixed_pair_profile_occurrences": (self.fixed_pair_profile_occurrences),
            "fixed_pair_status_counts": dict(self.fixed_pair_status_counts),
            "labeled_profile_checksum": self.labeled_profile_checksum,
            "profile_orbits": self.profile_orbits,
            "profile_orbit_size_distribution": {
                str(size): count for size, count in self.profile_orbit_size_distribution
            },
            "survivor_profile_orbits": self.survivor_profile_orbits,
            "survivor_pair_orbits": self.survivor_pair_orbits,
        }


def _transpose(matrix: Matrix) -> Matrix:
    return tuple(tuple(row) for row in zip(*matrix, strict=True))


def _weak_compositions(
    total: int,
    length: int,
    prefix: tuple[int, ...] = (),
):
    if length == 1:
        yield (*prefix, total)
        return
    for value in range(total + 1):
        yield from _weak_compositions(
            total - value,
            length - 1,
            (*prefix, value),
        )


def _strongly_connected(arrows: Matrix) -> bool:
    for adjacency in (arrows, _transpose(arrows)):
        seen = {0}
        stack = [0]
        while stack:
            source = stack.pop()
            for target, multiplicity in enumerate(adjacency[source]):
                if multiplicity and target not in seen:
                    seen.add(target)
                    stack.append(target)
        if len(seen) != RANK:
            return False
    return True


def _transform(
    cartan: Matrix,
    arrows: Matrix,
    layers: LayerProfile,
    permutation: tuple[int, ...],
    opposite: bool,
) -> RankThreeProfile:
    transformed_cartan = tuple(
        tuple(cartan[permutation[row]][permutation[column]] for column in range(RANK))
        for row in range(RANK)
    )
    transformed_arrows = tuple(
        tuple(arrows[permutation[row]][permutation[column]] for column in range(RANK))
        for row in range(RANK)
    )
    transformed_layers = tuple(
        tuple(
            tuple(
                layer[permutation[row]][permutation[column]] for column in range(RANK)
            )
            for row in range(RANK)
        )
        for layer in layers
    )
    if opposite:
        transformed_cartan = _transpose(transformed_cartan)
        transformed_arrows = _transpose(transformed_arrows)
        transformed_layers = tuple(_transpose(layer) for layer in transformed_layers)
    return transformed_cartan, transformed_arrows, transformed_layers


def _canonical(
    cartan: Matrix,
    arrows: Matrix,
    layers: LayerProfile = (),
) -> RankThreeProfile:
    return min(
        _transform(cartan, arrows, layers, permutation, opposite)
        for permutation in PERMUTATIONS
        for opposite in (False, True)
    )


def _canonical_cartan(cartan: Matrix) -> Matrix:
    zero = ((0, 0, 0),) * RANK
    return _canonical(cartan, zero)[0]


def _cartan_orbit_size(cartan: Matrix) -> int:
    zero = ((0, 0, 0),) * RANK
    return len(
        {
            _transform(cartan, zero, (), permutation, opposite)[0]
            for permutation in PERMUTATIONS
            for opposite in (False, True)
        }
    )


def _determinant_three(matrix: Matrix) -> int:
    """Return the determinant of a checked three-by-three matrix."""

    (a, b, c), (d, e, f), (g, h, i) = matrix
    return (
        a * (e * i - f * h)
        - b * (d * i - f * g)
        + c * (d * h - e * g)
    )


def _orbit_size(
    cartan: Matrix,
    arrows: Matrix,
    layers: LayerProfile = (),
) -> int:
    return len(
        {
            _transform(cartan, arrows, layers, permutation, opposite)
            for permutation in PERMUTATIONS
            for opposite in (False, True)
        }
    )


def _arrow_matrices(cartan: Matrix):
    positions = tuple(
        (source, target)
        for source in range(RANK)
        for target in range(RANK)
        if source != target
    )
    capacities = tuple(cartan[target][source] for source, target in positions)
    for values in itertools.product(*(range(capacity + 1) for capacity in capacities)):
        matrix = [[0] * RANK for _ in range(RANK)]
        for (source, target), value in zip(
            positions,
            values,
            strict=True,
        ):
            matrix[source][target] = value
        checked = tuple(tuple(row) for row in matrix)
        if _strongly_connected(checked):
            yield checked


def _walks(arrows: Matrix, length: int):
    partial = tuple((vertex,) for vertex in range(RANK))
    for _step in range(length):
        partial = tuple(
            (*walk, target)
            for walk in partial
            for target in range(RANK)
            if arrows[walk[-1]][target]
        )
    return partial


def _has_length_three_capacity(cartan: Matrix, arrows: Matrix) -> bool:
    higher = radical_square_corner_budgets(cartan, arrows)
    return any(
        all(
            higher[walk[end]][walk[start]] > 0
            for start in range(len(walk))
            for end in range(start + 2, len(walk))
        )
        for walk in _walks(arrows, 3)
    )


def rank_three_gldim_three_pair_frontier(
    dimension: int,
) -> RankThreePairFrontier:
    """Enumerate the complete strongly-connected numerical pair frontier."""

    if not isinstance(dimension, int) or isinstance(dimension, bool):
        raise TypeError("dimension must be an integer")
    if dimension < RANK:
        raise ValueError("dimension must be at least three")

    counts: collections.Counter[str] = collections.Counter()
    representatives: set[RankThreePair] = set()
    for values in _weak_compositions(dimension - RANK, RANK * RANK):
        counts["cartan_compositions"] += 1
        cartan_rows = [
            list(values[RANK * row : RANK * row + RANK]) for row in range(RANK)
        ]
        for vertex in range(RANK):
            cartan_rows[vertex][vertex] += 1
        cartan = tuple(tuple(row) for row in cartan_rows)
        if _determinant_three(cartan) != -1:
            continue
        counts["det_minus_one_labeled_cartans"] += 1
        if cartan != _canonical_cartan(cartan):
            continue
        cartan_orbit_size = _cartan_orbit_size(cartan)
        for arrows in _arrow_matrices(cartan):
            counts["strongly_connected_labeled_pairs"] += cartan_orbit_size
            left = second_syzygy_composition_dimensions(
                cartan,
                arrows,
            )
            right = second_syzygy_composition_dimensions(
                _transpose(cartan),
                _transpose(arrows),
            )
            if any(
                value < 0 for matrix in (left, right) for row in matrix for value in row
            ):
                continue
            counts["nonnegative_syzygy_labeled_pairs"] += cartan_orbit_size
            if not _has_length_three_capacity(cartan, arrows):
                continue
            counts["j3_capacity_labeled_pairs"] += cartan_orbit_size
            canonical = _canonical(cartan, arrows)
            representatives.add((canonical[0], canonical[1]))

    ordered = tuple(sorted(representatives))
    orbit_sizes = collections.Counter(
        _orbit_size(cartan, arrows) for cartan, arrows in ordered
    )
    if (
        sum(size * count for size, count in orbit_sizes.items())
        != counts["j3_capacity_labeled_pairs"]
    ):
        raise RuntimeError("pair-orbit checksum does not match labeled pairs")
    return RankThreePairFrontier(
        dimension=dimension,
        cartan_compositions=counts["cartan_compositions"],
        det_minus_one_labeled_cartans=counts["det_minus_one_labeled_cartans"],
        strongly_connected_labeled_pairs=counts["strongly_connected_labeled_pairs"],
        nonnegative_syzygy_labeled_pairs=counts["nonnegative_syzygy_labeled_pairs"],
        j3_capacity_labeled_pairs=counts["j3_capacity_labeled_pairs"],
        pair_frontier_cartan_orbits=len(
            {_canonical_cartan(cartan) for cartan, _arrows in ordered}
        ),
        pair_orbit_size_distribution=tuple(sorted(orbit_sizes.items())),
        representatives=ordered,
    )


def rank_three_gldim_three_profile_frontier(
    pairs: Sequence[RankThreePair],
) -> RankThreeProfileFrontier:
    """Enumerate and screen all necessary profiles over canonical pairs."""

    status_counts: collections.Counter[str] = collections.Counter()
    profile_orbits: set[RankThreeProfile] = set()
    survivor_orbits: set[RankThreeProfile] = set()
    fixed_occurrences = 0
    labeled_checksum = 0
    for cartan, arrows in pairs:
        profiles = necessary_radical_layer_profiles(cartan, arrows)
        fixed_occurrences += len(profiles)
        labeled_checksum += len(profiles) * _orbit_size(cartan, arrows)
        for layers in profiles:
            key = _canonical(cartan, arrows, layers)
            profile_orbits.add(key)
            screen = gldim_three_profile_screen(
                cartan,
                arrows,
                layers,
            )
            status_counts[screen.status] += 1
            if screen.not_excluded:
                survivor_orbits.add(key)

    orbit_sizes = collections.Counter(
        _orbit_size(cartan, arrows, layers) for cartan, arrows, layers in profile_orbits
    )
    if sum(size * count for size, count in orbit_sizes.items()) != labeled_checksum:
        raise RuntimeError("profile-orbit checksum does not match labeled profiles")
    return RankThreeProfileFrontier(
        pair_representatives=len(pairs),
        fixed_pair_profile_occurrences=fixed_occurrences,
        fixed_pair_status_counts=tuple(sorted(status_counts.items())),
        labeled_profile_checksum=labeled_checksum,
        profile_orbits=len(profile_orbits),
        profile_orbit_size_distribution=tuple(sorted(orbit_sizes.items())),
        surviving_profiles=tuple(sorted(survivor_orbits)),
    )
