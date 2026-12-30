"""Exact profile-level exclusions for the rank-two Cartan campaign."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Sequence

from .commutators import rank_two_cubic_overlap_dimension_certificate
from .frontier import Matrix2, canonical_rank_two_profile


_P3109_CARTAN: Matrix2 = ((7, 8), (8, 9))
_P3109_ARROWS = (3, 3)
_P3109_LAYERS = (
    (3, 3),
    (4, 4),
    (3, 3),
    (2, 2),
    (2, 2),
    (0, 2),
)
_P3208_CARTAN: Matrix2 = ((7, 8), (8, 9))
_P3208_ARROWS = (3, 3)
_P3208_LAYERS = (
    (3, 3),
    (4, 5),
    (3, 3),
    (1, 1),
    (1, 1),
    (1, 1),
    (1, 1),
    (0, 1),
)


@dataclass(frozen=True)
class RankTwoP3109GlobalDimensionFiveCertificate:
    """The terminal-filtration and transverse-overlap exclusion of P3109."""

    canonical_cartan: Matrix2
    canonical_radical_layer_dimensions: tuple[tuple[int, int], ...]
    excluded_global_dimensions: tuple[int, int]
    minimum_finite_global_dimension: int
    canonical_shorter_projective_vertex: int
    global_dimension_four_impossible_betti_coordinate: int
    global_dimension_five_same_vertex_second_betti_lower_bound: int
    global_dimension_five_off_diagonal_second_betti_lower_bound: int
    transverse_cubic_overlap_upper_bounds: tuple[int, int]
    cubic_odd_relation_upper_bound: int
    quintic_odd_relation_upper_bound: int
    later_odd_relation_upper_bound: int
    total_off_diagonal_second_betti_upper_bound: int

    @property
    def closes_global_dimension_at_most_five(self) -> bool:
        """Whether the recorded lower and upper bounds contradict."""

        return (
            self.global_dimension_four_impossible_betti_coordinate < 0
            and self.global_dimension_five_off_diagonal_second_betti_lower_bound
            > self.total_off_diagonal_second_betti_upper_bound
        )

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate."""

        row = asdict(self)
        row["canonical_cartan"] = [
            list(values) for values in self.canonical_cartan
        ]
        row["canonical_radical_layer_dimensions"] = [
            list(values)
            for values in self.canonical_radical_layer_dimensions
        ]
        row["excluded_global_dimensions"] = list(
            self.excluded_global_dimensions
        )
        row["transverse_cubic_overlap_upper_bounds"] = list(
            self.transverse_cubic_overlap_upper_bounds
        )
        row["closes_global_dimension_at_most_five"] = (
            self.closes_global_dimension_at_most_five
        )
        return row


@dataclass(frozen=True)
class RankTwoP3208GlobalDimensionFiveCertificate:
    """The terminal-filtration and relation-valuation exclusion of P3208."""

    canonical_cartan: Matrix2
    canonical_radical_layer_dimensions: tuple[tuple[int, int], ...]
    excluded_global_dimensions: tuple[int, int]
    minimum_finite_global_dimension: int
    canonical_shorter_projective_vertex: int
    global_dimension_four_impossible_betti_coordinate: int
    global_dimension_five_same_vertex_second_betti_lower_bound: int
    global_dimension_five_off_diagonal_second_betti_lower_bound: int
    cubic_overlap_upper_bounds: tuple[int, int]
    cubic_odd_relation_upper_bound: int
    quintic_odd_relation_upper_bound: int
    septic_odd_relation_upper_bound: int
    later_odd_relation_upper_bound: int
    total_off_diagonal_second_betti_upper_bound: int

    @property
    def closes_global_dimension_at_most_five(self) -> bool:
        """Whether the recorded lower and upper bounds contradict."""

        return (
            self.global_dimension_four_impossible_betti_coordinate < 0
            and self.global_dimension_five_off_diagonal_second_betti_lower_bound
            > self.total_off_diagonal_second_betti_upper_bound
        )

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate."""

        row = asdict(self)
        row["canonical_cartan"] = [
            list(values) for values in self.canonical_cartan
        ]
        row["canonical_radical_layer_dimensions"] = [
            list(values)
            for values in self.canonical_radical_layer_dimensions
        ]
        row["excluded_global_dimensions"] = list(
            self.excluded_global_dimensions
        )
        row["cubic_overlap_upper_bounds"] = list(
            self.cubic_overlap_upper_bounds
        )
        row["closes_global_dimension_at_most_five"] = (
            self.closes_global_dimension_at_most_five
        )
        return row


def rank_two_p3109_global_dimension_five_certificate(
    cartan: Sequence[Sequence[int]],
    arrows: Sequence[int],
    layers: Sequence[Sequence[int]],
) -> RankTwoP3109GlobalDimensionFiveCertificate | None:
    """Return the field-independent ``gldim <= 5`` exclusion of P3109.

    Opposition and simultaneous vertex relabeling are normalized before
    matching the profile.  The certificate packages the solver-free
    terminal calculation and the relation-valuation cap; its proof is the
    durable P3109 note cited by the campaign.
    """

    checked_layers = tuple(tuple(map(int, layer)) for layer in layers)
    if not checked_layers:
        raise ValueError("the radical profile must include its arrow layer")
    canonical = canonical_rank_two_profile(
        cartan,
        arrows,
        checked_layers,
    )
    if canonical != (
        _P3109_CARTAN,
        _P3109_ARROWS,
        _P3109_LAYERS,
    ):
        return None

    cubic = rank_two_cubic_overlap_dimension_certificate(
        _P3109_LAYERS
    )
    cubic_caps = tuple(
        bound.combined_upper_bound for bound in cubic.source_bounds
    )
    if cubic_caps != (7, 7):
        raise RuntimeError(
            "the transverse four-plane cubic cap changed unexpectedly"
        )

    quadratic_path_dimension = (
        _P3109_ARROWS[0] * _P3109_ARROWS[1]
    )
    same_vertex_lower = (
        quadratic_path_dimension - _P3109_LAYERS[1][1]
    )
    cubic_relation_upper = cubic_caps[1] - _P3109_LAYERS[2][1]
    quintic_relation_upper = 0
    later_relation_upper = 0
    total_upper = (
        cubic_relation_upper
        + quintic_relation_upper
        + later_relation_upper
    )

    return RankTwoP3109GlobalDimensionFiveCertificate(
        canonical_cartan=_P3109_CARTAN,
        canonical_radical_layer_dimensions=_P3109_LAYERS,
        excluded_global_dimensions=(4, 5),
        minimum_finite_global_dimension=6,
        canonical_shorter_projective_vertex=0,
        global_dimension_four_impossible_betti_coordinate=-8,
        global_dimension_five_same_vertex_second_betti_lower_bound=(
            same_vertex_lower
        ),
        global_dimension_five_off_diagonal_second_betti_lower_bound=5,
        transverse_cubic_overlap_upper_bounds=cubic_caps,
        cubic_odd_relation_upper_bound=cubic_relation_upper,
        quintic_odd_relation_upper_bound=quintic_relation_upper,
        later_odd_relation_upper_bound=later_relation_upper,
        total_off_diagonal_second_betti_upper_bound=total_upper,
    )


def rank_two_p3208_global_dimension_five_certificate(
    cartan: Sequence[Sequence[int]],
    arrows: Sequence[int],
    layers: Sequence[Sequence[int]],
) -> RankTwoP3208GlobalDimensionFiveCertificate | None:
    """Return the field-independent ``gldim <= 5`` exclusion of P3208."""

    checked_layers = tuple(tuple(map(int, layer)) for layer in layers)
    if not checked_layers:
        raise ValueError("the radical profile must include its arrow layer")
    canonical = canonical_rank_two_profile(
        cartan,
        arrows,
        checked_layers,
    )
    if canonical != (
        _P3208_CARTAN,
        _P3208_ARROWS,
        _P3208_LAYERS,
    ):
        return None

    cubic = rank_two_cubic_overlap_dimension_certificate(
        _P3208_LAYERS
    )
    cubic_caps = tuple(
        bound.combined_upper_bound for bound in cubic.source_bounds
    )
    if cubic_caps != (9, 9):
        raise RuntimeError(
            "the outer-wedge cubic cap changed unexpectedly"
        )

    quadratic_path_dimension = (
        _P3208_ARROWS[0] * _P3208_ARROWS[1]
    )
    same_vertex_lower = (
        quadratic_path_dimension - _P3208_LAYERS[1][1]
    )
    cubic_relation_upper = cubic_caps[1] - _P3208_LAYERS[2][1]
    quintic_relation_upper = 0
    septic_relation_upper = 0
    later_relation_upper = 0
    total_upper = (
        cubic_relation_upper
        + quintic_relation_upper
        + septic_relation_upper
        + later_relation_upper
    )

    return RankTwoP3208GlobalDimensionFiveCertificate(
        canonical_cartan=_P3208_CARTAN,
        canonical_radical_layer_dimensions=_P3208_LAYERS,
        excluded_global_dimensions=(4, 5),
        minimum_finite_global_dimension=6,
        canonical_shorter_projective_vertex=0,
        global_dimension_four_impossible_betti_coordinate=-8,
        global_dimension_five_same_vertex_second_betti_lower_bound=(
            same_vertex_lower
        ),
        global_dimension_five_off_diagonal_second_betti_lower_bound=8,
        cubic_overlap_upper_bounds=cubic_caps,
        cubic_odd_relation_upper_bound=cubic_relation_upper,
        quintic_odd_relation_upper_bound=quintic_relation_upper,
        septic_odd_relation_upper_bound=septic_relation_upper,
        later_odd_relation_upper_bound=later_relation_upper,
        total_off_diagonal_second_betti_upper_bound=total_upper,
    )
