"""Exact commutator quotients for truncated bipartite path algebras."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from functools import lru_cache
from typing import Iterable, Sequence

from .flags import bipartite_words, gf2_universal_bipartite_next
from .filtered_tail_rank import gf2_prepare_filtered_rank
from .gf2 import (
    GF2Basis,
    GF2PreparedSubspaceQuotient,
    gf2_apply_linear_map,
    gf2_canonical_basis,
    gf2_intersection_basis,
    gf2_intersection_basis_with_prepared_subspace,
    gf2_nullspace,
    gf2_prepare_subspace_quotient,
)


@dataclass(frozen=True)
class RankTwoQuadraticHH0ProfileCertificate:
    """The field-independent quadratic HH0 dimension obstruction."""

    arrows: tuple[int, int]
    quadratic_path_dimension: int
    degree_two_quotient_dimensions: tuple[int, int]
    minimum_rotated_intersection_dimension: int
    zeroth_hochschild_homology_dimension_lower_bound: int
    finite_global_dimension_compatible: bool

    @property
    def closes_profile(self) -> bool:
        """Whether every realization has too large a quadratic ``HH_0``."""

        return not self.finite_global_dimension_compatible

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate."""

        row = asdict(self)
        row["arrows"] = list(self.arrows)
        row["degree_two_quotient_dimensions"] = list(
            self.degree_two_quotient_dimensions
        )
        return row


@dataclass(frozen=True)
class RankTwoQuadraticCubicTransversalityBound:
    """One oriented quadratic-to-cubic dimension bound."""

    source: int
    outgoing_arrow_dimension: int
    reverse_arrow_dimension: int
    source_quadratic_dimension: int
    opposite_quadratic_dimension: int
    prescribed_cubic_dimension: int
    opposite_prescribed_cubic_dimension: int
    uses_opposite_cubic_nonzero_refinement: bool
    direct_contraction_upper_bound: int
    reversed_contraction_upper_bound: int | None
    bound_method: str
    universal_cubic_dimension_upper_bound: int
    finite_global_dimension_compatible: bool

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate block."""

        return asdict(self)


@dataclass(frozen=True)
class RankTwoQuadraticCubicTransversalityCertificate:
    """Field-independent cubic bounds forced by quadratic transversality."""

    bound_scope: str
    arrows: tuple[int, int]
    degree_two_quotient_dimensions: tuple[int, int]
    degree_three_quotient_dimensions: tuple[int, int]
    source_bounds: tuple[
        RankTwoQuadraticCubicTransversalityBound,
        ...,
    ]
    violating_sources: tuple[int, ...]
    finite_global_dimension_compatible: bool

    @property
    def closes_profile(self) -> bool:
        """Whether a prescribed cubic layer exceeds a forced upper bound."""

        return not self.finite_global_dimension_compatible

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate."""

        return {
            "bound_scope": self.bound_scope,
            "arrows": list(self.arrows),
            "degree_two_quotient_dimensions": list(
                self.degree_two_quotient_dimensions
            ),
            "degree_three_quotient_dimensions": list(
                self.degree_three_quotient_dimensions
            ),
            "source_bounds": [
                bound.to_dict() for bound in self.source_bounds
            ],
            "violating_sources": list(self.violating_sources),
            "finite_global_dimension_compatible": (
                self.finite_global_dimension_compatible
            ),
        }


@dataclass(frozen=True)
class RankTwoCubicOverlapDimensionBound:
    """One source's independent cubic-overlap dimension caps."""

    source: int
    outgoing_arrow_dimension: int
    reverse_arrow_dimension: int
    source_quadratic_dimension: int
    opposite_quadratic_dimension: int
    prescribed_cubic_dimension: int
    opposite_prescribed_cubic_dimension: int
    direct_quantitative_contraction_upper_bound: int | None
    reversed_quantitative_contraction_upper_bound: int | None
    quantitative_contraction_upper_bound: int | None
    outer_wedge_upper_bound: int
    transverse_four_plane_upper_bound: int | None
    special_two_by_three_upper_bound: int | None
    combined_upper_bound: int
    finite_global_dimension_compatible: bool

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate block."""

        return asdict(self)


@dataclass(frozen=True)
class RankTwoCubicOverlapDimensionCertificate:
    """Combined arbitrary-field bounds on both universal cubic overlaps."""

    arrows: tuple[int, int]
    degree_two_quotient_dimensions: tuple[int, int]
    degree_three_quotient_dimensions: tuple[int, int]
    source_bounds: tuple[RankTwoCubicOverlapDimensionBound, ...]
    violating_sources: tuple[int, ...]
    finite_global_dimension_compatible: bool

    @property
    def closes_profile(self) -> bool:
        """Whether a prescribed cubic layer exceeds a combined bound."""

        return not self.finite_global_dimension_compatible

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate."""

        return {
            "arrows": list(self.arrows),
            "degree_two_quotient_dimensions": list(
                self.degree_two_quotient_dimensions
            ),
            "degree_three_quotient_dimensions": list(
                self.degree_three_quotient_dimensions
            ),
            "source_bounds": [
                bound.to_dict() for bound in self.source_bounds
            ],
            "violating_sources": list(self.violating_sources),
            "finite_global_dimension_compatible": (
                self.finite_global_dimension_compatible
            ),
        }


@dataclass(frozen=True)
class RankTwoCubicQuarticContractionBound:
    """One injective cubic child's quartic capacity."""

    source: int
    outgoing_arrow_dimension: int
    source_cubic_dimension: int
    opposite_cubic_dimension: int
    bound_method: str
    universal_quartic_component_upper_bound: int

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate block."""

        return asdict(self)


@dataclass(frozen=True)
class RankTwoCubicQuarticContractionCertificate:
    """Component caps and the universal coupled quartic-total bound."""

    arrows: tuple[int, int]
    degree_three_quotient_dimensions: tuple[int, int]
    degree_four_quotient_dimensions: tuple[int, int]
    source_bounds: tuple[
        RankTwoCubicQuarticContractionBound,
        ...,
    ]
    combined_quartic_component_upper_bound: int | None
    combined_quartic_total_upper_bound: int
    violating_quartic_sources: tuple[int, ...]
    total_bound_violated: bool
    finite_global_dimension_compatible: bool

    @property
    def closes_profile(self) -> bool:
        """Whether a prescribed quartic layer exceeds the forced cap."""

        return not self.finite_global_dimension_compatible

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate."""

        return {
            "arrows": list(self.arrows),
            "degree_three_quotient_dimensions": list(
                self.degree_three_quotient_dimensions
            ),
            "degree_four_quotient_dimensions": list(
                self.degree_four_quotient_dimensions
            ),
            "source_bounds": [
                bound.to_dict() for bound in self.source_bounds
            ],
            "combined_quartic_component_upper_bound": (
                self.combined_quartic_component_upper_bound
            ),
            "combined_quartic_total_upper_bound": (
                self.combined_quartic_total_upper_bound
            ),
            "violating_quartic_sources": list(
                self.violating_quartic_sources
            ),
            "total_bound_violated": self.total_bound_violated,
            "finite_global_dimension_compatible": (
                self.finite_global_dimension_compatible
            ),
        }


@dataclass(frozen=True)
class RankTwoOppositeCubicLineSaturationBound:
    """One source's quartic bounds when its opposite cubic child is a line."""

    source: int
    source_arrow_dimension: int
    source_cubic_dimension: int
    opposite_cubic_dimension: int
    quartic_component_upper_bound: int
    quartic_total_upper_bound: int
    saturation_forces_other_component_zero: bool

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate block."""

        return asdict(self)


@dataclass(frozen=True)
class RankTwoOppositeCubicLineSaturationCertificate:
    """Component, total, and saturation bounds opposite a cubic line."""

    arrows: tuple[int, int]
    degree_three_quotient_dimensions: tuple[int, int]
    degree_four_quotient_dimensions: tuple[int, int]
    source_bounds: tuple[
        RankTwoOppositeCubicLineSaturationBound,
        ...,
    ]
    combined_quartic_component_upper_bound: int | None
    combined_quartic_total_upper_bound: int | None
    violating_quartic_sources: tuple[int, ...]
    total_bound_violated: bool
    saturation_violations: tuple[tuple[int, int], ...]
    finite_global_dimension_compatible: bool

    @property
    def closes_profile(self) -> bool:
        """Whether the prescribed quartic layer violates a forced bound."""

        return not self.finite_global_dimension_compatible

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate."""

        return {
            "arrows": list(self.arrows),
            "degree_three_quotient_dimensions": list(
                self.degree_three_quotient_dimensions
            ),
            "degree_four_quotient_dimensions": list(
                self.degree_four_quotient_dimensions
            ),
            "source_bounds": [
                bound.to_dict() for bound in self.source_bounds
            ],
            "combined_quartic_component_upper_bound": (
                self.combined_quartic_component_upper_bound
            ),
            "combined_quartic_total_upper_bound": (
                self.combined_quartic_total_upper_bound
            ),
            "violating_quartic_sources": list(
                self.violating_quartic_sources
            ),
            "total_bound_violated": self.total_bound_violated,
            "saturation_violations": [
                list(violation)
                for violation in self.saturation_violations
            ],
            "finite_global_dimension_compatible": (
                self.finite_global_dimension_compatible
            ),
        }


@dataclass(frozen=True)
class RankTwoAllDegreeLineChildBound:
    """One oriented line-child constraint between consecutive layers."""

    source_degree: int
    source: int
    source_layer_dimension: int
    opposite_layer_dimension: int
    next_degree: int
    prescribed_next_layer_dimensions: tuple[int, int]
    next_layer_component_upper_bound: int
    next_layer_total_upper_bound: int
    violating_next_layer_sources: tuple[int, ...]
    total_bound_violated: bool
    transverse_collapse_applied: bool = False

    @property
    def violates_profile(self) -> bool:
        """Whether this orientation excludes the prescribed next layer."""

        return bool(
            self.violating_next_layer_sources
            or self.total_bound_violated
        )

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate block."""

        row = asdict(self)
        row["prescribed_next_layer_dimensions"] = list(
            self.prescribed_next_layer_dimensions
        )
        row["violating_next_layer_sources"] = list(
            self.violating_next_layer_sources
        )
        return row


@dataclass(frozen=True)
class RankTwoLineParentTwoStepBound:
    """Two-step capacity forced by a line in one parent component."""

    parent_degree: int
    parent_layer_dimensions: tuple[int, int]
    line_parent_source: int
    nonline_parent_dimension: int
    child_degree: int
    prescribed_child_layer_dimensions: tuple[int, int]
    child_dimensions_positive: bool
    line_parent_equality_case: bool
    following_degree: int
    prescribed_following_layer_dimensions: tuple[int, int]
    universal_following_component_upper_bounds: tuple[int, int]
    full_universal_following_source: int | None
    exact_full_universal_following_dimension: int
    exact_line_universal_following_dimension: int | None
    following_capacity_violating_sources: tuple[int, ...]

    @property
    def violates_profile(self) -> bool:
        """Whether the actual following layer exceeds its universal space."""

        return bool(self.following_capacity_violating_sources)

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate block."""

        return {
            "parent_degree": self.parent_degree,
            "parent_layer_dimensions": list(
                self.parent_layer_dimensions
            ),
            "line_parent_source": self.line_parent_source,
            "nonline_parent_dimension": self.nonline_parent_dimension,
            "child_degree": self.child_degree,
            "prescribed_child_layer_dimensions": list(
                self.prescribed_child_layer_dimensions
            ),
            "child_dimensions_positive": self.child_dimensions_positive,
            "line_parent_equality_case": self.line_parent_equality_case,
            "following_degree": self.following_degree,
            "prescribed_following_layer_dimensions": list(
                self.prescribed_following_layer_dimensions
            ),
            "universal_following_component_upper_bounds": list(
                self.universal_following_component_upper_bounds
            ),
            "full_universal_following_source": (
                self.full_universal_following_source
            ),
            "exact_full_universal_following_dimension": (
                self.exact_full_universal_following_dimension
            ),
            "exact_line_universal_following_dimension": (
                self.exact_line_universal_following_dimension
            ),
            "following_capacity_violating_sources": list(
                self.following_capacity_violating_sources
            ),
        }


@dataclass(frozen=True)
class RankTwoOddLineCyclicDefectBound:
    """Cyclic-defect sharpening after an odd layer containing a line."""

    even_parent_degree: int
    even_parent_layer_dimensions: tuple[int, int]
    cyclic_trace_budget_index: int
    cumulative_cyclic_trace_defect_budget: int
    odd_child_degree: int
    prescribed_odd_child_layer_dimensions: tuple[int, int]
    line_child_source: int
    nonline_child_dimension: int
    next_even_degree: int
    prescribed_next_even_layer_dimensions: tuple[int, int]
    cyclic_defect_allowance: int | None
    next_even_total_upper_bound: int | None
    prefix_cyclic_trace_budget_violated: bool
    next_even_total_bound_violated: bool

    @property
    def violates_profile(self) -> bool:
        """Whether the prefix budget or sharpened total excludes the profile."""

        return (
            self.prefix_cyclic_trace_budget_violated
            or self.next_even_total_bound_violated
        )

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate block."""

        row = asdict(self)
        row["even_parent_layer_dimensions"] = list(
            self.even_parent_layer_dimensions
        )
        row["prescribed_odd_child_layer_dimensions"] = list(
            self.prescribed_odd_child_layer_dimensions
        )
        row["prescribed_next_even_layer_dimensions"] = list(
            self.prescribed_next_even_layer_dimensions
        )
        return row


@dataclass(frozen=True)
class RankTwoEvenLineCyclicDefectBound:
    """Cyclic-defect sharpening after an even layer containing a line."""

    even_parent_degree: int
    prescribed_even_parent_layer_dimensions: tuple[int, int]
    cyclic_trace_budget_index: int
    cumulative_cyclic_trace_defect_budget: int
    line_parent_source: int
    nonline_parent_dimension: int
    odd_child_degree: int
    prescribed_odd_child_layer_dimensions: tuple[int, int]
    cyclic_defect_allowance: int | None
    odd_child_total_upper_bound: int | None
    prefix_cyclic_trace_budget_violated: bool
    odd_child_total_bound_violated: bool

    @property
    def violates_profile(self) -> bool:
        """Whether the prefix budget or sharpened total excludes the profile."""

        return (
            self.prefix_cyclic_trace_budget_violated
            or self.odd_child_total_bound_violated
        )

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate block."""

        row = asdict(self)
        row["prescribed_even_parent_layer_dimensions"] = list(
            self.prescribed_even_parent_layer_dimensions
        )
        row["prescribed_odd_child_layer_dimensions"] = list(
            self.prescribed_odd_child_layer_dimensions
        )
        return row


@dataclass(frozen=True)
class RankTwoAllDegreeLineChildCertificate:
    """One-step line bounds and their exact two-step tensor consequences."""

    radical_layer_dimensions: tuple[tuple[int, int], ...]
    source_bounds: tuple[RankTwoAllDegreeLineChildBound, ...]
    two_step_bounds: tuple[RankTwoLineParentTwoStepBound, ...]
    odd_line_cyclic_defect_bounds: tuple[
        RankTwoOddLineCyclicDefectBound,
        ...,
    ]
    even_line_cyclic_defect_bounds: tuple[
        RankTwoEvenLineCyclicDefectBound,
        ...,
    ]
    two_step_violating_parent_coordinates: tuple[tuple[int, int], ...]
    odd_line_cyclic_defect_violating_coordinates: tuple[
        tuple[int, int],
        ...,
    ]
    even_line_cyclic_defect_violating_coordinates: tuple[
        tuple[int, int],
        ...,
    ]
    violating_bound_coordinates: tuple[tuple[int, int], ...]
    line_child_compatible: bool

    @property
    def closes_profile(self) -> bool:
        """Whether some consecutive layers violate the line-child theorem."""

        return not self.line_child_compatible

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate."""

        return {
            "radical_layer_dimensions": [
                list(layer) for layer in self.radical_layer_dimensions
            ],
            "source_bounds": [
                bound.to_dict() for bound in self.source_bounds
            ],
            "two_step_bounds": [
                bound.to_dict() for bound in self.two_step_bounds
            ],
            "odd_line_cyclic_defect_bounds": [
                bound.to_dict()
                for bound in self.odd_line_cyclic_defect_bounds
            ],
            "even_line_cyclic_defect_bounds": [
                bound.to_dict()
                for bound in self.even_line_cyclic_defect_bounds
            ],
            "two_step_violating_parent_coordinates": [
                list(coordinate)
                for coordinate in self.two_step_violating_parent_coordinates
            ],
            "odd_line_cyclic_defect_violating_coordinates": [
                list(coordinate)
                for coordinate in (
                    self.odd_line_cyclic_defect_violating_coordinates
                )
            ],
            "even_line_cyclic_defect_violating_coordinates": [
                list(coordinate)
                for coordinate in (
                    self.even_line_cyclic_defect_violating_coordinates
                )
            ],
            "violating_bound_coordinates": [
                list(coordinate)
                for coordinate in self.violating_bound_coordinates
            ],
            "line_child_compatible": self.line_child_compatible,
        }


@dataclass(frozen=True)
class RankTwoAllDegreeTensorSaturationGapBound:
    """One saturation-gap constraint between consecutive positive layers."""

    parent_degree: int
    parent_layer_dimensions: tuple[int, int]
    next_degree: int
    prescribed_next_layer_dimensions: tuple[int, int]
    tensor_product_upper_bound: int
    nonsaturated_component_upper_bound: int
    next_layer_total_upper_bound: int
    product_bound_violating_sources: tuple[int, ...]
    saturation_gap_violating_sources: tuple[int, ...]
    total_bound_violated: bool

    @property
    def violates_profile(self) -> bool:
        """Whether this parent layer excludes the prescribed next layer."""

        return bool(
            self.product_bound_violating_sources
            or self.saturation_gap_violating_sources
            or self.total_bound_violated
        )

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate block."""

        return {
            "parent_degree": self.parent_degree,
            "parent_layer_dimensions": list(
                self.parent_layer_dimensions
            ),
            "next_degree": self.next_degree,
            "prescribed_next_layer_dimensions": list(
                self.prescribed_next_layer_dimensions
            ),
            "tensor_product_upper_bound": (
                self.tensor_product_upper_bound
            ),
            "nonsaturated_component_upper_bound": (
                self.nonsaturated_component_upper_bound
            ),
            "next_layer_total_upper_bound": (
                self.next_layer_total_upper_bound
            ),
            "product_bound_violating_sources": list(
                self.product_bound_violating_sources
            ),
            "saturation_gap_violating_sources": list(
                self.saturation_gap_violating_sources
            ),
            "total_bound_violated": self.total_bound_violated,
        }


@dataclass(frozen=True)
class RankTwoTensorSaturationRelayBound:
    """Two-step capacity forced by a saturated tensor-overlap child."""

    parent_degree: int
    parent_layer_dimensions: tuple[int, int]
    child_degree: int
    prescribed_child_layer_dimensions: tuple[int, int]
    saturated_child_sources: tuple[int, ...]
    opposite_child_dimension: int
    following_degree: int
    prescribed_following_layer_dimensions: tuple[int, int]
    universal_following_dimensions: tuple[int, int]
    following_capacity_violating_sources: tuple[int, ...]

    @property
    def violates_profile(self) -> bool:
        """Whether the actual following layer exceeds its universal space."""

        return bool(self.following_capacity_violating_sources)

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate block."""

        return {
            "parent_degree": self.parent_degree,
            "parent_layer_dimensions": list(
                self.parent_layer_dimensions
            ),
            "child_degree": self.child_degree,
            "prescribed_child_layer_dimensions": list(
                self.prescribed_child_layer_dimensions
            ),
            "saturated_child_sources": list(
                self.saturated_child_sources
            ),
            "opposite_child_dimension": (
                self.opposite_child_dimension
            ),
            "following_degree": self.following_degree,
            "prescribed_following_layer_dimensions": list(
                self.prescribed_following_layer_dimensions
            ),
            "universal_following_dimensions": list(
                self.universal_following_dimensions
            ),
            "following_capacity_violating_sources": list(
                self.following_capacity_violating_sources
            ),
        }


@dataclass(frozen=True)
class RankTwoBackwardSaturationBound:
    """One parent bound forced by a universally saturated following overlap."""

    parent_degree: int
    parent_layer_dimensions: tuple[int, int]
    child_degree: int
    prescribed_child_layer_dimensions: tuple[int, int]
    following_degree: int
    prescribed_following_layer_dimensions: tuple[int, int]
    tensor_product_dimension: int
    nonsaturated_following_component_upper_bound: int
    universally_saturated_following_sources: tuple[int, ...]
    parent_lower_bounds: tuple[int | None, int | None]
    transverse_child_component_upper_bounds: tuple[
        tuple[int, int] | None,
        tuple[int, int] | None,
    ]
    parent_bound_violating_sources: tuple[int, ...]
    transverse_support_violating_sources: tuple[int, ...]

    @property
    def violates_profile(self) -> bool:
        """Whether backward packing excludes the prescribed layers."""

        return bool(
            self.parent_bound_violating_sources
            or self.transverse_support_violating_sources
        )

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate block."""

        return {
            "parent_degree": self.parent_degree,
            "parent_layer_dimensions": list(
                self.parent_layer_dimensions
            ),
            "child_degree": self.child_degree,
            "prescribed_child_layer_dimensions": list(
                self.prescribed_child_layer_dimensions
            ),
            "following_degree": self.following_degree,
            "prescribed_following_layer_dimensions": list(
                self.prescribed_following_layer_dimensions
            ),
            "tensor_product_dimension": self.tensor_product_dimension,
            "nonsaturated_following_component_upper_bound": (
                self.nonsaturated_following_component_upper_bound
            ),
            "universally_saturated_following_sources": list(
                self.universally_saturated_following_sources
            ),
            "parent_lower_bounds": list(self.parent_lower_bounds),
            "transverse_child_component_upper_bounds": [
                list(bound) if bound is not None else None
                for bound in self.transverse_child_component_upper_bounds
            ],
            "parent_bound_violating_sources": list(
                self.parent_bound_violating_sources
            ),
            "transverse_support_violating_sources": list(
                self.transverse_support_violating_sources
            ),
        }


@dataclass(frozen=True)
class RankTwoBackwardSaturationCertificate:
    """Backward product-saturation bounds in all available degrees."""

    radical_layer_dimensions: tuple[tuple[int, int], ...]
    bounds: tuple[RankTwoBackwardSaturationBound, ...]
    violating_parent_source_coordinates: tuple[tuple[int, int], ...]
    backward_saturation_compatible: bool

    @property
    def closes_profile(self) -> bool:
        """Whether forced universal saturation violates backward packing."""

        return not self.backward_saturation_compatible

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate."""

        return {
            "radical_layer_dimensions": [
                list(layer) for layer in self.radical_layer_dimensions
            ],
            "bounds": [bound.to_dict() for bound in self.bounds],
            "violating_parent_source_coordinates": [
                list(coordinate)
                for coordinate in self.violating_parent_source_coordinates
            ],
            "backward_saturation_compatible": self.backward_saturation_compatible,
        }


@dataclass(frozen=True)
class RankTwoAllDegreeTensorSaturationGapCertificate:
    """One-step saturation gaps and their exact two-step relay capacities."""

    radical_layer_dimensions: tuple[tuple[int, int], ...]
    degree_bounds: tuple[
        RankTwoAllDegreeTensorSaturationGapBound,
        ...,
    ]
    relay_bounds: tuple[RankTwoTensorSaturationRelayBound, ...]
    relay_violating_parent_degrees: tuple[int, ...]
    violating_parent_degrees: tuple[int, ...]
    tensor_saturation_gap_compatible: bool

    @property
    def closes_profile(self) -> bool:
        """Whether some next layer violates the saturation-gap theorem."""

        return not self.tensor_saturation_gap_compatible

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate."""

        return {
            "radical_layer_dimensions": [
                list(layer) for layer in self.radical_layer_dimensions
            ],
            "degree_bounds": [
                bound.to_dict() for bound in self.degree_bounds
            ],
            "relay_bounds": [
                bound.to_dict() for bound in self.relay_bounds
            ],
            "relay_violating_parent_degrees": list(
                self.relay_violating_parent_degrees
            ),
            "violating_parent_degrees": list(
                self.violating_parent_degrees
            ),
            "tensor_saturation_gap_compatible": (
                self.tensor_saturation_gap_compatible
            ),
        }


@dataclass(frozen=True)
class RankTwoThreeByTwoQuarticCapacityBound:
    """One oriented three-by-two cubic hyperplane capacity."""

    source: int
    source_arrow_dimension: int
    opposite_arrow_dimension: int
    source_quadratic_dimension: int
    opposite_quadratic_dimension: int
    source_cubic_dimension: int
    opposite_cubic_dimension: int
    quartic_component_upper_bounds: tuple[int | None, int | None]

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate block."""

        return {
            **asdict(self),
            "quartic_component_upper_bounds": list(
                self.quartic_component_upper_bounds
            ),
        }


@dataclass(frozen=True)
class RankTwoThreeByTwoQuarticCapacityCertificate:
    """Profile caps from the three-by-two hyperplane lower bound."""

    arrows: tuple[int, int]
    degree_two_quotient_dimensions: tuple[int, int]
    degree_three_quotient_dimensions: tuple[int, int]
    degree_four_quotient_dimensions: tuple[int, int]
    source_bounds: tuple[
        RankTwoThreeByTwoQuarticCapacityBound,
        ...,
    ]
    combined_quartic_component_upper_bounds: tuple[
        int | None,
        int | None,
    ]
    violating_quartic_sources: tuple[int, ...]
    finite_global_dimension_compatible: bool

    @property
    def closes_profile(self) -> bool:
        """Whether a prescribed quartic component exceeds its forced cap."""

        return not self.finite_global_dimension_compatible

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate."""

        return {
            "arrows": list(self.arrows),
            "degree_two_quotient_dimensions": list(
                self.degree_two_quotient_dimensions
            ),
            "degree_three_quotient_dimensions": list(
                self.degree_three_quotient_dimensions
            ),
            "degree_four_quotient_dimensions": list(
                self.degree_four_quotient_dimensions
            ),
            "source_bounds": [
                bound.to_dict() for bound in self.source_bounds
            ],
            "combined_quartic_component_upper_bounds": list(
                self.combined_quartic_component_upper_bounds
            ),
            "violating_quartic_sources": list(
                self.violating_quartic_sources
            ),
            "finite_global_dimension_compatible": (
                self.finite_global_dimension_compatible
            ),
        }


@dataclass(frozen=True)
class RankTwoSaturatedQuarticHH0Certificate:
    """Profile consequences of the saturated ``2 by 2`` overlap flag."""

    arrows: tuple[int, int]
    degree_two_quotient_dimensions: tuple[int, int]
    degree_three_quotient_dimensions: tuple[int, int]
    degree_four_quotient_dimensions: tuple[int, int]
    degree_five_quotient_dimensions: tuple[int, int]
    degree_six_quotient_dimensions: tuple[int, int]
    saturated_two_by_two_prefix: bool
    universal_quartic_dimensions: tuple[int, int] | None
    quartic_capacity_violating_sources: tuple[int, ...]
    quadratic_trace_kernel_dimension: int | None
    forced_common_quartic_trace_dimension: int
    zeroth_hochschild_homology_lower_bound: int
    propagation_enabled: bool
    proper_quartic_child: bool
    quintic_dimension_upper_bounds: tuple[int, int] | None
    quintic_two_sided_nonzero_compatible: bool | None
    sextic_dimension_upper_bounds: tuple[int, int] | None
    forced_zero_from_degree: int | None
    nonzero_layers_at_or_after_forced_zero: tuple[
        tuple[int, int, int], ...
    ]
    propagation_violations: tuple[str, ...]
    finite_global_dimension_compatible: bool

    @property
    def closes_profile(self) -> bool:
        """Whether quartic capacity or cyclic trace excludes the profile."""

        return not self.finite_global_dimension_compatible

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate."""

        return {
            "arrows": list(self.arrows),
            "degree_two_quotient_dimensions": list(
                self.degree_two_quotient_dimensions
            ),
            "degree_three_quotient_dimensions": list(
                self.degree_three_quotient_dimensions
            ),
            "degree_four_quotient_dimensions": list(
                self.degree_four_quotient_dimensions
            ),
            "degree_five_quotient_dimensions": list(
                self.degree_five_quotient_dimensions
            ),
            "degree_six_quotient_dimensions": list(
                self.degree_six_quotient_dimensions
            ),
            "saturated_two_by_two_prefix": (
                self.saturated_two_by_two_prefix
            ),
            "universal_quartic_dimensions": (
                list(self.universal_quartic_dimensions)
                if self.universal_quartic_dimensions is not None
                else None
            ),
            "quartic_capacity_violating_sources": list(
                self.quartic_capacity_violating_sources
            ),
            "quadratic_trace_kernel_dimension": (
                self.quadratic_trace_kernel_dimension
            ),
            "forced_common_quartic_trace_dimension": (
                self.forced_common_quartic_trace_dimension
            ),
            "zeroth_hochschild_homology_lower_bound": (
                self.zeroth_hochschild_homology_lower_bound
            ),
            "propagation_enabled": self.propagation_enabled,
            "proper_quartic_child": self.proper_quartic_child,
            "quintic_dimension_upper_bounds": (
                list(self.quintic_dimension_upper_bounds)
                if self.quintic_dimension_upper_bounds is not None
                else None
            ),
            "quintic_two_sided_nonzero_compatible": (
                self.quintic_two_sided_nonzero_compatible
            ),
            "sextic_dimension_upper_bounds": (
                list(self.sextic_dimension_upper_bounds)
                if self.sextic_dimension_upper_bounds is not None
                else None
            ),
            "forced_zero_from_degree": self.forced_zero_from_degree,
            "nonzero_layers_at_or_after_forced_zero": [
                {
                    "degree": degree,
                    "source": source,
                    "dimension": dimension,
                }
                for degree, source, dimension in (
                    self.nonzero_layers_at_or_after_forced_zero
                )
            ],
            "propagation_violations": list(
                self.propagation_violations
            ),
            "finite_global_dimension_compatible": (
                self.finite_global_dimension_compatible
            ),
        }


@dataclass(frozen=True)
class RankTwoTensorCeilingCyclicCoreOrientation:
    """One orientation of the tensor-ceiling cyclic-core transition."""

    two_dimensional_arrow_source: int
    oriented_radical_layer_dimensions: tuple[tuple[int, int], ...]
    core_start_degree: int
    last_full_core_degree: int
    first_proper_child_degree: int | None
    first_proper_child_dimensions: tuple[int, int] | None
    next_layer_component_upper_bounds: tuple[int, int] | None
    next_layer_total_dimension_upper_bound: int | None
    following_layer_component_upper_bounds: tuple[int, int] | None
    forced_zero_from_degree: int | None
    transition_violations: tuple[str, ...]

    @property
    def closes_profile(self) -> bool:
        """Whether this oriented cyclic core excludes the profile."""

        return bool(self.transition_violations)

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate block."""

        return {
            "two_dimensional_arrow_source": (
                self.two_dimensional_arrow_source
            ),
            "oriented_radical_layer_dimensions": [
                list(layer)
                for layer in self.oriented_radical_layer_dimensions
            ],
            "core_start_degree": self.core_start_degree,
            "last_full_core_degree": self.last_full_core_degree,
            "first_proper_child_degree": (
                self.first_proper_child_degree
            ),
            "first_proper_child_dimensions": (
                list(self.first_proper_child_dimensions)
                if self.first_proper_child_dimensions is not None
                else None
            ),
            "next_layer_component_upper_bounds": (
                list(self.next_layer_component_upper_bounds)
                if self.next_layer_component_upper_bounds is not None
                else None
            ),
            "next_layer_total_dimension_upper_bound": (
                self.next_layer_total_dimension_upper_bound
            ),
            "following_layer_component_upper_bounds": (
                list(self.following_layer_component_upper_bounds)
                if self.following_layer_component_upper_bounds is not None
                else None
            ),
            "forced_zero_from_degree": self.forced_zero_from_degree,
            "transition_violations": list(self.transition_violations),
        }


@dataclass(frozen=True)
class RankTwoTensorCeilingCyclicCoreCertificate:
    """Profile consequences of simultaneous cubic/quartic ceiling equality."""

    radical_layer_dimensions: tuple[tuple[int, int], ...]
    applicable_orientations: tuple[
        RankTwoTensorCeilingCyclicCoreOrientation,
        ...,
    ]
    violating_two_dimensional_arrow_sources: tuple[int, ...]
    finite_global_dimension_compatible: bool

    @property
    def closes_profile(self) -> bool:
        """Whether every realization violates a cyclic-core transition."""

        return not self.finite_global_dimension_compatible

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate."""

        return {
            "radical_layer_dimensions": [
                list(layer) for layer in self.radical_layer_dimensions
            ],
            "applicable_orientations": [
                orientation.to_dict()
                for orientation in self.applicable_orientations
            ],
            "violating_two_dimensional_arrow_sources": list(
                self.violating_two_dimensional_arrow_sources
            ),
            "finite_global_dimension_compatible": (
                self.finite_global_dimension_compatible
            ),
        }


@dataclass(frozen=True)
class RankTwoNonsaturatedQuarticTransitionCertificate:
    """Quartic caps for proper cubic children of a transverse ``2 by 2`` pair."""

    arrows: tuple[int, int]
    degree_two_quotient_dimensions: tuple[int, int]
    degree_three_quotient_dimensions: tuple[int, int]
    degree_four_quotient_dimensions: tuple[int, int]
    transverse_two_by_two_quadratic_prefix: bool
    transition_case: str | None
    quartic_component_upper_bounds: tuple[int, int] | None
    quartic_total_dimension_upper_bound: int | None
    quartic_capacity_violating_sources: tuple[int, ...]
    quartic_total_dimension_violation: bool
    finite_global_dimension_compatible: bool

    @property
    def closes_profile(self) -> bool:
        """Whether the prescribed quartic layer exceeds a forced cap."""

        return not self.finite_global_dimension_compatible

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate."""

        return {
            "arrows": list(self.arrows),
            "degree_two_quotient_dimensions": list(
                self.degree_two_quotient_dimensions
            ),
            "degree_three_quotient_dimensions": list(
                self.degree_three_quotient_dimensions
            ),
            "degree_four_quotient_dimensions": list(
                self.degree_four_quotient_dimensions
            ),
            "transverse_two_by_two_quadratic_prefix": (
                self.transverse_two_by_two_quadratic_prefix
            ),
            "transition_case": self.transition_case,
            "quartic_component_upper_bounds": (
                list(self.quartic_component_upper_bounds)
                if self.quartic_component_upper_bounds is not None
                else None
            ),
            "quartic_total_dimension_upper_bound": (
                self.quartic_total_dimension_upper_bound
            ),
            "quartic_capacity_violating_sources": list(
                self.quartic_capacity_violating_sources
            ),
            "quartic_total_dimension_violation": (
                self.quartic_total_dimension_violation
            ),
            "finite_global_dimension_compatible": (
                self.finite_global_dimension_compatible
            ),
        }


@dataclass(frozen=True)
class RankTwoUniqueArrowHH0PropagationCertificate:
    """Profile-level unique-arrow consequence of quadratic transversality."""

    arrows: tuple[int, int]
    degree_two_quotient_dimensions: tuple[int, int]
    unique_arrow_sources: tuple[int, ...]
    forced_zero_cubic_sources: tuple[int, ...]
    forced_zero_all_sources_from_degree: int | None
    violating_source_layers: tuple[tuple[int, int, int], ...]
    forced_vanishing_compatible: bool

    @property
    def closes_profile(self) -> bool:
        """Whether a forced-zero source layer is positive."""

        return not self.forced_vanishing_compatible

    @property
    def closes_determinant_minus_one_profile(self) -> bool:
        """Whether Claim 10's nonzero fourth radical power is contradicted."""

        return bool(self.unique_arrow_sources)

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate."""

        return {
            "arrows": list(self.arrows),
            "degree_two_quotient_dimensions": list(
                self.degree_two_quotient_dimensions
            ),
            "unique_arrow_sources": list(self.unique_arrow_sources),
            "forced_zero_cubic_sources": list(
                self.forced_zero_cubic_sources
            ),
            "forced_zero_all_sources_from_degree": (
                self.forced_zero_all_sources_from_degree
            ),
            "violating_source_layers": [
                {
                    "source": source,
                    "degree": degree,
                    "dimension": dimension,
                }
                for source, degree, dimension in (
                    self.violating_source_layers
                )
            ],
            "forced_vanishing_compatible": self.forced_vanishing_compatible,
        }


@dataclass(frozen=True)
class GF2BipartiteQuadraticHH0Certificate:
    """Exact quadratic HH0 from the two quotient-dual path subspaces."""

    arrows: tuple[int, int]
    quadratic_path_dimension: int
    degree_two_quotient_dimensions: tuple[int, int]
    rotation_convention: str
    rotated_second_component_basis: GF2Basis
    rotated_intersection_basis: GF2Basis
    rotated_intersection_dimension: int
    semisimple_quotient_dimension: int
    zeroth_hochschild_homology_dimension: int
    finite_global_dimension_compatible: bool

    @property
    def closes_all_completions(self) -> bool:
        """Whether the degree-two prefix already contradicts finite gldim."""

        return not self.finite_global_dimension_compatible

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate."""

        row = asdict(self)
        row["arrows"] = list(self.arrows)
        row["degree_two_quotient_dimensions"] = list(
            self.degree_two_quotient_dimensions
        )
        row["rotated_second_component_basis"] = list(
            self.rotated_second_component_basis
        )
        row["rotated_intersection_basis"] = list(
            self.rotated_intersection_basis
        )
        return row


@dataclass(frozen=True)
class GF2BipartiteQuarticHH0PrefixCertificate:
    """Tail-aware quartic cyclic-trace obstruction from a degree-three flag."""

    arrows: tuple[int, int]
    rotation_convention: str
    quadratic_path_dimension: int
    degree_two_quotient_dimensions: tuple[int, int]
    quadratic_relation_dimensions: tuple[int, int]
    quadratic_cyclic_trace_dimension: int
    quadratic_trace_rank: int
    quadratic_trace_kernel_dimension: int
    quadratic_trace_surjective: bool
    degree_three_quotient_dimensions: tuple[int, int]
    quartic_target_dimensions: tuple[int, int]
    universal_quartic_dimensions: tuple[int, int]
    two_step_fixed_quartic_dimension: int
    fixed_universal_quartic_dimensions: tuple[int, int]
    fixed_universal_quartic_sum_dimension: int
    minimum_fixed_child_dimensions: tuple[int, int]
    minimum_common_quartic_trace_dimension: int
    quadratic_tail_kill_capacity: int
    filtered_quartic_trace_dimension_lower_bound: int
    semisimple_quotient_dimension: int
    zeroth_hochschild_homology_dimension_lower_bound: int
    universally_finite_global_dimension_incompatible: bool

    @property
    def closes_all_filtered_completions(self) -> bool:
        """Whether every quartic child and filtered lift has excess ``HH_0``."""

        return self.universally_finite_global_dimension_incompatible

    def to_dict(self) -> dict[str, object]:
        """Return a compact JSON-friendly exact certificate."""

        row = asdict(self)
        for key in (
            "arrows",
            "degree_two_quotient_dimensions",
            "quadratic_relation_dimensions",
            "degree_three_quotient_dimensions",
            "quartic_target_dimensions",
            "universal_quartic_dimensions",
            "fixed_universal_quartic_dimensions",
            "minimum_fixed_child_dimensions",
        ):
            row[key] = list(row[key])
        return row


@dataclass(frozen=True)
class GF2BipartiteTruncatedHH0Certificate:
    """The exact zeroth Hochschild-homology dimension of one quotient.

    The ambient path coordinates are the degree-``2`` through
    degree-``max_degree`` blocks, ordered first by degree and then by starting
    vertex.  Degree-one arrows are already commutators, while the two vertex
    idempotents survive.
    """

    arrows: tuple[int, int]
    max_degree: int
    ambient_path_dimension: int
    ideal_dimension: int
    commutator_dimension: int
    ideal_plus_commutator_dimension: int
    quotient_dimension: int
    expected_quotient_dimension: int | None
    matches_expected_quotient_dimension: bool
    semisimple_quotient_dimension: int
    zeroth_hochschild_homology_dimension: int
    finite_global_dimension_compatible: bool

    @property
    def closes_prescribed_profile(self) -> bool:
        """Whether dimension or the finite-global-dimension test fails."""

        return (
            not self.matches_expected_quotient_dimension
            or not self.finite_global_dimension_compatible
        )

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate."""

        row = asdict(self)
        row["arrows"] = list(self.arrows)
        return row


@dataclass(frozen=True)
class GF2BipartiteAffineIdealHH0Screen:
    """Exact HH0 dimensions for a finite set of filtered tail assignments."""

    arrows: tuple[int, int]
    max_degree: int
    tail_coordinate_count: int
    input_tail_count: int
    cyclic_trace_dimension: int
    projected_affine_row_count: int
    compatible_tails: tuple[int, ...]
    closed_tail_count: int
    zeroth_hochschild_homology_dimension_distribution: tuple[
        tuple[int, int],
        ...,
    ]

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact aggregate certificate."""

        return {
            "arrows": list(self.arrows),
            "max_degree": self.max_degree,
            "tail_coordinate_count": self.tail_coordinate_count,
            "input_tail_count": self.input_tail_count,
            "cyclic_trace_dimension": self.cyclic_trace_dimension,
            "projected_affine_row_count": self.projected_affine_row_count,
            "compatible_tails": list(self.compatible_tails),
            "compatible_tail_count": len(self.compatible_tails),
            "closed_tail_count": self.closed_tail_count,
            "zeroth_hochschild_homology_dimension_distribution": {
                str(dimension): count
                for dimension, count in (
                    self.zeroth_hochschild_homology_dimension_distribution
                )
            },
        }


@dataclass(frozen=True)
class GF2BipartiteAffineIdealHH0UniversalCertificate:
    """A tail-independent lower bound for every affine ideal specialization."""

    arrows: tuple[int, int]
    max_degree: int
    tail_coordinate_count: int
    tail_assignment_count: int
    cyclic_trace_dimension: int
    projected_affine_row_count: int
    projected_affine_coefficient_count: int
    coefficient_span_rank: int
    fixed_projected_ideal_rank: int
    residual_cyclic_trace_dimension: int
    residual_affine_row_count: int
    evaluated_projected_ideal_rank_upper_bound: int
    semisimple_quotient_dimension: int
    zeroth_hochschild_homology_dimension_lower_bound: int
    universally_finite_global_dimension_incompatible: bool

    @property
    def closes_prescribed_profile(self) -> bool:
        """Whether every specialization has too large an ``HH_0``."""

        return self.universally_finite_global_dimension_incompatible

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate."""

        row = asdict(self)
        row["arrows"] = list(self.arrows)
        return row


def _validate_arrows(arrows: tuple[int, int]) -> None:
    if (
        len(arrows) != 2
        or any(
            not isinstance(value, int)
            or isinstance(value, bool)
            or value < 1
            for value in arrows
        )
    ):
        raise ValueError("arrows must be two positive integers")


def _checked_rank_two_radical_layers(
    layers: Sequence[Sequence[int]],
) -> tuple[tuple[int, int], ...]:
    """Validate source-indexed radical-layer dimensions."""

    checked = []
    for row in layers:
        if (
            len(row) != 2
            or any(
                not isinstance(value, int)
                or isinstance(value, bool)
                or value < 0
                for value in row
            )
        ):
            raise ValueError(
                "radical layers must be pairs of nonnegative integers"
            )
        checked.append(tuple(row))
    if not checked:
        raise ValueError("at least the arrow layer is required")
    _validate_arrows(checked[0])
    return tuple(checked)  # type: ignore[return-value]


@lru_cache(maxsize=None)
def _necklace_orbit_count(alphabet_dimension: int, length: int) -> int:
    """Return the number of cyclic orbits of words of the given length."""

    if alphabet_dimension < 1 or length < 1:
        raise ValueError("necklace parameters must be positive")

    def euler_totient(value: int) -> int:
        result = value
        remaining = value
        prime = 2
        while prime * prime <= remaining:
            if remaining % prime == 0:
                while remaining % prime == 0:
                    remaining //= prime
                result -= result // prime
            prime += 1
        if remaining > 1:
            result -= result // remaining
        return result

    numerator = sum(
        euler_totient(divisor)
        * alphabet_dimension ** (length // divisor)
        for divisor in range(1, length + 1)
        if length % divisor == 0
    )
    quotient, remainder = divmod(numerator, length)
    if remainder:
        raise ArithmeticError("necklace orbit count is not integral")
    return quotient


def _cumulative_cyclic_trace_defect_budget(
    layers: tuple[tuple[int, int], ...],
    *,
    even_parent_half_degree: int,
) -> int:
    """Return Claim 45's ``B_(m-1)`` for an even degree ``2m``."""

    path_pair_dimension = layers[0][0] * layers[0][1]
    return sum(
        2 * path_pair_dimension**degree
        - sum(layers[2 * degree - 1])
        - _necklace_orbit_count(path_pair_dimension, degree)
        for degree in range(1, even_parent_half_degree)
    )


def rank_two_quadratic_hh0_profile_certificate(
    layers: Sequence[Sequence[int]],
) -> RankTwoQuadraticHH0ProfileCertificate:
    """Return the quadratic finite-global-dimension dimension obstruction.

    The first row is the pair of arrow counts and the second row, when
    present, is the pair of degree-two quotient dimensions.
    """

    checked = _checked_rank_two_radical_layers(layers)
    arrows = checked[0]
    quadratic_dimensions = (
        checked[1] if len(checked) > 1 else (0, 0)
    )
    path_dimension = arrows[0] * arrows[1]
    if any(value > path_dimension for value in quadratic_dimensions):
        raise ValueError(
            "a degree-two quotient dimension exceeds its path space"
        )
    forced_intersection = max(
        0,
        sum(quadratic_dimensions) - path_dimension,
    )
    semisimple_dimension = 2
    return RankTwoQuadraticHH0ProfileCertificate(
        arrows=arrows,
        quadratic_path_dimension=path_dimension,
        degree_two_quotient_dimensions=quadratic_dimensions,
        minimum_rotated_intersection_dimension=forced_intersection,
        zeroth_hochschild_homology_dimension_lower_bound=(
            semisimple_dimension + forced_intersection
        ),
        finite_global_dimension_compatible=(forced_intersection == 0),
    )


def rank_two_quadratic_cubic_transversality_certificate(
    layers: Sequence[Sequence[int]],
    *,
    generalized: bool = True,
) -> RankTwoQuadraticCubicTransversalityCertificate:
    """Bound cubic quotient layers after quadratic ``HH_0`` transversality.

    The general bound applies whenever both quadratic quotient-dual layers
    are positive.  It uses the nonzero opposite cubic layer when available;
    determinant-minus-one finite-global-dimension profiles always supply
    that nonvanishing.  ``generalized=False`` retains Claim 46's former
    dimension-two special case solely as a benchmark control.
    """

    if not isinstance(generalized, bool):
        raise TypeError("generalized must be a boolean")
    checked = _checked_rank_two_radical_layers(layers)
    arrows = checked[0]
    quadratic = checked[1] if len(checked) > 1 else (0, 0)
    cubic = checked[2] if len(checked) > 2 else (0, 0)
    path_dimension = arrows[0] * arrows[1]
    if any(value > path_dimension for value in quadratic):
        raise ValueError(
            "a degree-two quotient dimension exceeds its path space"
        )
    bounds = []
    for source in (0, 1):
        outgoing = arrows[source]
        reverse = arrows[1 - source]
        source_quadratic = quadratic[source]
        opposite_quadratic = quadratic[1 - source]
        prescribed = cubic[source]
        opposite_prescribed = cubic[1 - source]
        if generalized:
            if (
                outgoing < 2
                or source_quadratic == 0
                or opposite_quadratic == 0
            ):
                continue
            use_nonzero_refinement = opposite_prescribed > 0
            direct = _oriented_quadratic_cubic_contraction_bound(
                outer_dimension=outgoing,
                first_quadratic_dimension=source_quadratic,
                second_quadratic_dimension=opposite_quadratic,
                opposite_cubic_nonzero=use_nonzero_refinement,
            )
            reversed_bound = _oriented_quadratic_cubic_contraction_bound(
                outer_dimension=outgoing,
                first_quadratic_dimension=opposite_quadratic,
                second_quadratic_dimension=source_quadratic,
                opposite_cubic_nonzero=use_nonzero_refinement,
            )
            upper = min(direct, reversed_bound)
            method = (
                "two-sided-contraction-with-opposite-cubic-nonzero"
                if use_nonzero_refinement
                else "two-sided-contraction"
            )
        else:
            if (
                outgoing < 2
                or reverse != 2
                or source_quadratic != 2
            ):
                continue
            use_nonzero_refinement = False
            direct = max(
                opposite_quadratic,
                2 * min(opposite_quadratic, outgoing - 2),
            )
            reversed_bound = None
            upper = direct
            method = "former-dimension-two-special-case"
        bounds.append(
            RankTwoQuadraticCubicTransversalityBound(
                source=source,
                outgoing_arrow_dimension=outgoing,
                reverse_arrow_dimension=reverse,
                source_quadratic_dimension=source_quadratic,
                opposite_quadratic_dimension=opposite_quadratic,
                prescribed_cubic_dimension=prescribed,
                opposite_prescribed_cubic_dimension=opposite_prescribed,
                uses_opposite_cubic_nonzero_refinement=(
                    use_nonzero_refinement
                ),
                direct_contraction_upper_bound=direct,
                reversed_contraction_upper_bound=reversed_bound,
                bound_method=method,
                universal_cubic_dimension_upper_bound=upper,
                finite_global_dimension_compatible=(
                    prescribed <= upper
                ),
            )
        )
    violations = tuple(
        bound.source
        for bound in bounds
        if not bound.finite_global_dimension_compatible
    )
    return RankTwoQuadraticCubicTransversalityCertificate(
        bound_scope=(
            "all-positive-quadratic-dimensions"
            if generalized
            else "former-dimension-two-special-case"
        ),
        arrows=arrows,
        degree_two_quotient_dimensions=quadratic,
        degree_three_quotient_dimensions=cubic,
        source_bounds=tuple(bounds),
        violating_sources=violations,
        finite_global_dimension_compatible=not violations,
    )


def _oriented_quadratic_cubic_contraction_bound(
    *,
    outer_dimension: int,
    first_quadratic_dimension: int,
    second_quadratic_dimension: int,
    opposite_cubic_nonzero: bool,
) -> int:
    """Return one orientation of the arbitrary-field contraction bound."""

    p = outer_dimension
    n = first_quadratic_dimension
    m = second_quadratic_dimension
    if p < 2 or n <= 0 or m <= 0:
        raise ValueError(
            "the contraction bound needs p>=2 and positive dimensions"
        )
    if n == 1:
        return min(
            p - 1,
            m - int(opposite_cubic_nonzero),
        )
    jointly_injective_family = min(p, n - 1) * m
    common_image_line = n * min(
        m - int(opposite_cubic_nonzero),
        max(p - n, 0),
    )
    return min(
        n * p,
        max(jointly_injective_family, common_image_line),
    )


def rank_two_cubic_overlap_dimension_certificate(
    layers: Sequence[Sequence[int]],
) -> RankTwoCubicOverlapDimensionCertificate:
    """Combine exact arbitrary-field cubic-overlap dimension bounds.

    At source ``s``, the quantitative contraction bound uses the full
    prescribed opposite cubic dimension, the outer-wedge map bounds the
    overlap by ``binom(p, 2) q``, transverse four-planes in a ``3 by 3``
    quadratic path space contribute the cap seven, and the ``p=2, q=3``
    Kronecker argument contributes the cap two when either quadratic
    dimension is two.
    """

    checked = _checked_rank_two_radical_layers(layers)
    arrows = checked[0]
    quadratic = checked[1] if len(checked) > 1 else (0, 0)
    cubic = checked[2] if len(checked) > 2 else (0, 0)
    path_dimension = arrows[0] * arrows[1]
    if any(value > path_dimension for value in quadratic):
        raise ValueError(
            "a degree-two quotient dimension exceeds its path space"
        )

    bounds = []
    for source in (0, 1):
        outgoing = arrows[source]
        reverse = arrows[1 - source]
        source_quadratic = quadratic[source]
        opposite_quadratic = quadratic[1 - source]
        prescribed = cubic[source]
        opposite_prescribed = cubic[1 - source]

        direct: int | None = None
        reversed_bound: int | None = None
        quantitative: int | None = None
        if source_quadratic == 0 or opposite_quadratic == 0:
            direct = reversed_bound = quantitative = 0
        elif outgoing >= 2:
            direct = _oriented_quantitative_cubic_overlap_bound(
                outer_dimension=outgoing,
                first_quadratic_dimension=source_quadratic,
                second_quadratic_dimension=opposite_quadratic,
                opposite_cubic_dimension=opposite_prescribed,
            )
            reversed_bound = _oriented_quantitative_cubic_overlap_bound(
                outer_dimension=outgoing,
                first_quadratic_dimension=opposite_quadratic,
                second_quadratic_dimension=source_quadratic,
                opposite_cubic_dimension=opposite_prescribed,
            )
            quantitative = min(direct, reversed_bound)

        outer_wedge = (
            outgoing * (outgoing - 1) // 2 * reverse
        )
        transverse_four_plane = (
            7
            if (
                outgoing == 3
                and reverse == 3
                and source_quadratic == 4
                and opposite_quadratic == 4
            )
            else None
        )
        special = (
            2
            if (
                outgoing == 2
                and reverse == 3
                and (
                    source_quadratic == 2
                    or opposite_quadratic == 2
                )
            )
            else None
        )
        component_bounds = [outer_wedge]
        if quantitative is not None:
            component_bounds.append(quantitative)
        if transverse_four_plane is not None:
            component_bounds.append(transverse_four_plane)
        if special is not None:
            component_bounds.append(special)
        combined = min(component_bounds)
        bounds.append(
            RankTwoCubicOverlapDimensionBound(
                source=source,
                outgoing_arrow_dimension=outgoing,
                reverse_arrow_dimension=reverse,
                source_quadratic_dimension=source_quadratic,
                opposite_quadratic_dimension=opposite_quadratic,
                prescribed_cubic_dimension=prescribed,
                opposite_prescribed_cubic_dimension=opposite_prescribed,
                direct_quantitative_contraction_upper_bound=direct,
                reversed_quantitative_contraction_upper_bound=(
                    reversed_bound
                ),
                quantitative_contraction_upper_bound=quantitative,
                outer_wedge_upper_bound=outer_wedge,
                transverse_four_plane_upper_bound=(
                    transverse_four_plane
                ),
                special_two_by_three_upper_bound=special,
                combined_upper_bound=combined,
                finite_global_dimension_compatible=(
                    prescribed <= combined
                ),
            )
        )

    violations = tuple(
        bound.source
        for bound in bounds
        if not bound.finite_global_dimension_compatible
    )
    return RankTwoCubicOverlapDimensionCertificate(
        arrows=arrows,
        degree_two_quotient_dimensions=quadratic,
        degree_three_quotient_dimensions=cubic,
        source_bounds=tuple(bounds),
        violating_sources=violations,
        finite_global_dimension_compatible=not violations,
    )


def rank_two_cubic_quartic_contraction_certificate(
    layers: Sequence[Sequence[int]],
) -> RankTwoCubicQuarticContractionCertificate:
    """Bound quartics by component contractions and their coupled total.

    A zero child forces both next components to vanish, while a line has an
    injective nonzero contraction. If an arrow space and its actual cubic
    child both have dimension two, quadratic transversality again forces
    some contraction to be injective. In the latter two cases both universal
    quartic components have dimension at most the opposite cubic dimension.
    Universally, the sum of the two quartic components is at most the product
    of the two cubic dimensions.
    """

    checked = _checked_rank_two_radical_layers(layers)
    arrows = checked[0]
    cubic = checked[2] if len(checked) > 2 else (0, 0)
    quartic = checked[3] if len(checked) > 3 else (0, 0)
    bounds = []
    for source in (0, 1):
        source_cubic = cubic[source]
        if source_cubic == 0:
            method = "zero-cubic-child"
            upper = 0
        elif source_cubic == 1:
            method = "one-dimensional-cubic-contraction"
            upper = cubic[1 - source]
        elif arrows[source] == 2 and source_cubic == 2:
            method = "transverse-two-dimensional-cubic-contraction"
            upper = cubic[1 - source]
        else:
            continue
        bounds.append(
            RankTwoCubicQuarticContractionBound(
                source=source,
                outgoing_arrow_dimension=arrows[source],
                source_cubic_dimension=source_cubic,
                opposite_cubic_dimension=cubic[1 - source],
                bound_method=method,
                universal_quartic_component_upper_bound=upper,
            )
        )
    frozen_bounds = tuple(bounds)
    combined = (
        min(
            bound.universal_quartic_component_upper_bound
            for bound in frozen_bounds
        )
        if frozen_bounds
        else None
    )
    violations = (
        tuple(
            source
            for source, prescribed in enumerate(quartic)
            if prescribed > combined
        )
        if combined is not None
        else ()
    )
    total_upper_bound = cubic[0] * cubic[1]
    total_bound_violated = sum(quartic) > total_upper_bound
    return RankTwoCubicQuarticContractionCertificate(
        arrows=arrows,
        degree_three_quotient_dimensions=cubic,
        degree_four_quotient_dimensions=quartic,
        source_bounds=frozen_bounds,
        combined_quartic_component_upper_bound=combined,
        combined_quartic_total_upper_bound=total_upper_bound,
        violating_quartic_sources=violations,
        total_bound_violated=total_bound_violated,
        finite_global_dimension_compatible=not (
            violations or total_bound_violated
        ),
    )


def rank_two_opposite_cubic_line_quartic_certificate(
    layers: Sequence[Sequence[int]],
) -> RankTwoCubicQuarticContractionCertificate:
    """Bound quartics when a positive-dimensional source faces a cubic line.

    If the source arrow space has dimension ``p`` and the opposite actual
    cubic child is a line, either universal quartic overlap has dimension at
    most ``p-1``. This is the complementary Claim-52 case in which the
    source cubic child may have arbitrary dimension.
    """

    checked = _checked_rank_two_radical_layers(layers)
    arrows = checked[0]
    cubic = checked[2] if len(checked) > 2 else (0, 0)
    quartic = checked[3] if len(checked) > 3 else (0, 0)
    bounds = tuple(
        RankTwoCubicQuarticContractionBound(
            source=source,
            outgoing_arrow_dimension=arrows[source],
            source_cubic_dimension=cubic[source],
            opposite_cubic_dimension=cubic[1 - source],
            bound_method="opposite-one-dimensional-cubic-capacity",
            universal_quartic_component_upper_bound=arrows[source] - 1,
        )
        for source in (0, 1)
        if arrows[source] >= 1 and cubic[1 - source] == 1
    )
    combined = (
        min(
            bound.universal_quartic_component_upper_bound
            for bound in bounds
        )
        if bounds
        else None
    )
    violations = (
        tuple(
            source
            for source, prescribed in enumerate(quartic)
            if prescribed > combined
        )
        if combined is not None
        else ()
    )
    total_upper_bound = cubic[0] * cubic[1]
    total_bound_violated = sum(quartic) > total_upper_bound
    return RankTwoCubicQuarticContractionCertificate(
        arrows=arrows,
        degree_three_quotient_dimensions=cubic,
        degree_four_quotient_dimensions=quartic,
        source_bounds=bounds,
        combined_quartic_component_upper_bound=combined,
        combined_quartic_total_upper_bound=total_upper_bound,
        violating_quartic_sources=violations,
        total_bound_violated=total_bound_violated,
        finite_global_dimension_compatible=not (
            violations or total_bound_violated
        ),
    )


def rank_two_opposite_cubic_line_saturation_certificate(
    layers: Sequence[Sequence[int]],
) -> RankTwoOppositeCubicLineSaturationCertificate:
    """Sharpen quartic capacity when the opposite cubic child is a line.

    For an oriented cubic pair of dimensions ``(r,1)`` and source arrow
    dimension ``p``, both quartic components are at most
    ``min(p-1,r)``. Their total is at most ``min(2p-2,r)``.
    Consequently, equality of either component with ``r`` forces the
    other component to vanish.
    """

    checked = _checked_rank_two_radical_layers(layers)
    arrows = checked[0]
    cubic = checked[2] if len(checked) > 2 else (0, 0)
    quartic = checked[3] if len(checked) > 3 else (0, 0)
    bounds = []
    for source in (0, 1):
        p = arrows[source]
        r = cubic[source]
        if p < 1 or r < 1 or cubic[1 - source] != 1:
            continue
        bounds.append(
            RankTwoOppositeCubicLineSaturationBound(
                source=source,
                source_arrow_dimension=p,
                source_cubic_dimension=r,
                opposite_cubic_dimension=1,
                quartic_component_upper_bound=min(p - 1, r),
                quartic_total_upper_bound=min(
                    2 * p - 2,
                    r,
                ),
                saturation_forces_other_component_zero=True,
            )
        )
    frozen_bounds = tuple(bounds)
    component_cap = (
        min(
            bound.quartic_component_upper_bound
            for bound in frozen_bounds
        )
        if frozen_bounds
        else None
    )
    total_cap = (
        min(
            bound.quartic_total_upper_bound
            for bound in frozen_bounds
        )
        if frozen_bounds
        else None
    )
    component_violations = (
        tuple(
            component
            for component, prescribed in enumerate(quartic)
            if prescribed > component_cap
        )
        if component_cap is not None
        else ()
    )
    total_violation = (
        total_cap is not None and sum(quartic) > total_cap
    )
    saturation_violations = tuple(
        (bound.source, component)
        for bound in frozen_bounds
        for component in (0, 1)
        if (
            bound.quartic_component_upper_bound
            == bound.source_cubic_dimension
            and quartic[component] == bound.source_cubic_dimension
            and quartic[1 - component] > 0
        )
    )
    compatible = not (
        component_violations
        or total_violation
        or saturation_violations
    )
    return RankTwoOppositeCubicLineSaturationCertificate(
        arrows=arrows,
        degree_three_quotient_dimensions=cubic,
        degree_four_quotient_dimensions=quartic,
        source_bounds=frozen_bounds,
        combined_quartic_component_upper_bound=component_cap,
        combined_quartic_total_upper_bound=total_cap,
        violating_quartic_sources=component_violations,
        total_bound_violated=total_violation,
        saturation_violations=saturation_violations,
        finite_global_dimension_compatible=compatible,
    )


def rank_two_all_degree_line_child_certificate(
    layers: Sequence[Sequence[int]],
    *,
    include_two_step: bool = True,
    include_cyclic_defect: bool = True,
    include_transverse_collapse: bool = True,
) -> RankTwoAllDegreeLineChildCertificate:
    """Apply one- and two-step consequences of a parent line in every degree.

    For any degree ``n >= 2``, if the two source-indexed degree-``n``
    quotient-dual layers have oriented dimensions ``(r, 1)``, then both
    degree-``n+1`` components are at most ``r`` and their total is at most
    ``r+1``.

    The all-degree transverse line collapse strengthens the total to ``r``
    for every ``n >= 3``: finite global dimension forces the degree-two
    quotient-dual pair to be transverse (Claims 45 and 53 give
    ``c_1 <= B_0 = 0``), and under that transversality the ``+1`` equality
    case would require a fully periodic line parent whose adjacent slices
    contradict transversality.  Degree ``n = 2`` keeps the ``r+1`` tensor
    bound here and is sharpened to ``r`` by the ``B_0 = 0`` cyclic-defect
    rows below.  Disable with ``include_transverse_collapse=False`` to
    recover the transversality-free bound.

    If the chosen degree-``n+1`` children have dimensions ``u,v``, their
    following universal component at the nonline-parent source is the full
    ``uv``-plane, while the line-parent source has capacity at most one.
    A zero child kills both following components. If ``u+v=r+1``, the latter
    universal component has dimension exactly one. The same statements hold
    with the sources exchanged.

    There are further cyclic-defect sharpenings around every even degree
    ``2m``.  Claim 45 bounds its rotated defect by ``B_(m-1)``.  If the line
    occurs in degree ``2m``, the total in degree ``2m+1`` is at most
    ``r + min(1, B_(m-1))``.  If the line instead occurs in degree ``2m+1``,
    the total in degree ``2m+2`` has the same bound.  A negative prefix
    budget already contradicts finite global dimension.
    """

    if not isinstance(include_two_step, bool):
        raise TypeError("include_two_step must be a boolean")
    if not isinstance(include_cyclic_defect, bool):
        raise TypeError("include_cyclic_defect must be a boolean")
    if not isinstance(include_transverse_collapse, bool):
        raise TypeError("include_transverse_collapse must be a boolean")
    checked = _checked_rank_two_radical_layers(layers)
    bounds = []
    for source_degree in range(2, len(checked)):
        source_layer = checked[source_degree - 1]
        next_layer = checked[source_degree]
        for source in (0, 1):
            source_dimension = source_layer[source]
            if (
                source_dimension < 1
                or source_layer[1 - source] != 1
            ):
                continue
            collapse_applies = (
                include_transverse_collapse and source_degree >= 3
            )
            total_upper_bound = source_dimension + (
                0 if collapse_applies else 1
            )
            component_violations = tuple(
                next_source
                for next_source, prescribed in enumerate(next_layer)
                if prescribed > source_dimension
            )
            total_violation = (
                sum(next_layer) > total_upper_bound
            )
            bounds.append(
                RankTwoAllDegreeLineChildBound(
                    source_degree=source_degree,
                    source=source,
                    source_layer_dimension=source_dimension,
                    opposite_layer_dimension=1,
                    next_degree=source_degree + 1,
                    prescribed_next_layer_dimensions=next_layer,
                    next_layer_component_upper_bound=source_dimension,
                    next_layer_total_upper_bound=total_upper_bound,
                    violating_next_layer_sources=component_violations,
                    total_bound_violated=total_violation,
                    transverse_collapse_applied=collapse_applies,
                )
            )
    frozen_bounds = tuple(bounds)
    one_step_violating_coordinates = tuple(
        (bound.source_degree, bound.source)
        for bound in frozen_bounds
        if bound.violates_profile
    )

    two_step_bounds = []
    parent_degrees = (
        range(2, len(checked) - 1) if include_two_step else ()
    )
    for parent_degree in parent_degrees:
        parent_layer = checked[parent_degree - 1]
        child_layer = checked[parent_degree]
        following_layer = checked[parent_degree + 1]
        for line_source in (0, 1):
            nonline_source = 1 - line_source
            nonline_dimension = parent_layer[nonline_source]
            if (
                parent_layer[line_source] != 1
                or nonline_dimension < 1
            ):
                continue
            positive_children = all(value > 0 for value in child_layer)
            product = child_layer[0] * child_layer[1]
            if positive_children:
                capacities = [product, product]
                capacities[line_source] = 1
                full_universal_source: int | None = nonline_source
                equality_case = (
                    sum(child_layer) == nonline_dimension + 1
                )
                exact_line_dimension = 1 if equality_case else None
            else:
                capacities = [0, 0]
                full_universal_source = None
                equality_case = False
                exact_line_dimension = 0
            violations = tuple(
                source
                for source, prescribed in enumerate(following_layer)
                if prescribed > capacities[source]
            )
            two_step_bounds.append(
                RankTwoLineParentTwoStepBound(
                    parent_degree=parent_degree,
                    parent_layer_dimensions=parent_layer,
                    line_parent_source=line_source,
                    nonline_parent_dimension=nonline_dimension,
                    child_degree=parent_degree + 1,
                    prescribed_child_layer_dimensions=child_layer,
                    child_dimensions_positive=positive_children,
                    line_parent_equality_case=equality_case,
                    following_degree=parent_degree + 2,
                    prescribed_following_layer_dimensions=following_layer,
                    universal_following_component_upper_bounds=tuple(
                        capacities
                    ),
                    full_universal_following_source=(
                        full_universal_source
                    ),
                    exact_full_universal_following_dimension=product,
                    exact_line_universal_following_dimension=(
                        exact_line_dimension
                    ),
                    following_capacity_violating_sources=violations,
                )
            )
    frozen_two_step_bounds = tuple(two_step_bounds)
    two_step_violating_coordinates = tuple(
        (bound.parent_degree, bound.line_parent_source)
        for bound in frozen_two_step_bounds
        if bound.violates_profile
    )

    odd_line_cyclic_defect_bounds = []
    odd_cyclic_parent_degrees = (
        range(2, len(checked) - 1, 2)
        if include_cyclic_defect
        else ()
    )
    for even_parent_degree in odd_cyclic_parent_degrees:
        odd_child_degree = even_parent_degree + 1
        next_even_degree = even_parent_degree + 2
        even_parent_layer = checked[even_parent_degree - 1]
        odd_child_layer = checked[odd_child_degree - 1]
        next_even_layer = checked[next_even_degree - 1]
        half_degree = even_parent_degree // 2
        cyclic_defect_budget = _cumulative_cyclic_trace_defect_budget(
            checked,
            even_parent_half_degree=half_degree,
        )
        prefix_budget_violated = cyclic_defect_budget < 0
        cyclic_defect_allowance = (
            None
            if prefix_budget_violated
            else min(1, cyclic_defect_budget)
        )
        line_sources = (
            (0,) if odd_child_layer == (1, 1) else (0, 1)
        )
        for line_source in line_sources:
            nonline_source = 1 - line_source
            nonline_dimension = odd_child_layer[nonline_source]
            if (
                odd_child_layer[line_source] != 1
                or nonline_dimension < 1
            ):
                continue
            total_upper_bound = (
                None
                if cyclic_defect_allowance is None
                else nonline_dimension + cyclic_defect_allowance
            )
            total_violation = (
                total_upper_bound is not None
                and sum(next_even_layer) > total_upper_bound
            )
            odd_line_cyclic_defect_bounds.append(
                RankTwoOddLineCyclicDefectBound(
                    even_parent_degree=even_parent_degree,
                    even_parent_layer_dimensions=even_parent_layer,
                    cyclic_trace_budget_index=half_degree - 1,
                    cumulative_cyclic_trace_defect_budget=(
                        cyclic_defect_budget
                    ),
                    odd_child_degree=odd_child_degree,
                    prescribed_odd_child_layer_dimensions=(
                        odd_child_layer
                    ),
                    line_child_source=line_source,
                    nonline_child_dimension=nonline_dimension,
                    next_even_degree=next_even_degree,
                    prescribed_next_even_layer_dimensions=(
                        next_even_layer
                    ),
                    cyclic_defect_allowance=cyclic_defect_allowance,
                    next_even_total_upper_bound=total_upper_bound,
                    prefix_cyclic_trace_budget_violated=(
                        prefix_budget_violated
                    ),
                    next_even_total_bound_violated=total_violation,
                )
            )
    frozen_odd_line_cyclic_defect_bounds = tuple(
        odd_line_cyclic_defect_bounds
    )
    odd_line_cyclic_defect_violating_coordinates = tuple(
        (bound.even_parent_degree, bound.line_child_source)
        for bound in frozen_odd_line_cyclic_defect_bounds
        if bound.violates_profile
    )

    even_line_cyclic_defect_bounds = []
    even_cyclic_parent_degrees = (
        range(2, len(checked), 2)
        if include_cyclic_defect
        else ()
    )
    for even_parent_degree in even_cyclic_parent_degrees:
        odd_child_degree = even_parent_degree + 1
        even_parent_layer = checked[even_parent_degree - 1]
        odd_child_layer = checked[odd_child_degree - 1]
        half_degree = even_parent_degree // 2
        cyclic_defect_budget = _cumulative_cyclic_trace_defect_budget(
            checked,
            even_parent_half_degree=half_degree,
        )
        prefix_budget_violated = cyclic_defect_budget < 0
        cyclic_defect_allowance = (
            None
            if prefix_budget_violated
            else min(1, cyclic_defect_budget)
        )
        line_sources = (
            (0,) if even_parent_layer == (1, 1) else (0, 1)
        )
        for line_source in line_sources:
            nonline_source = 1 - line_source
            nonline_dimension = even_parent_layer[nonline_source]
            if (
                even_parent_layer[line_source] != 1
                or nonline_dimension < 1
            ):
                continue
            total_upper_bound = (
                None
                if cyclic_defect_allowance is None
                else nonline_dimension + cyclic_defect_allowance
            )
            total_violation = (
                total_upper_bound is not None
                and sum(odd_child_layer) > total_upper_bound
            )
            even_line_cyclic_defect_bounds.append(
                RankTwoEvenLineCyclicDefectBound(
                    even_parent_degree=even_parent_degree,
                    prescribed_even_parent_layer_dimensions=(
                        even_parent_layer
                    ),
                    cyclic_trace_budget_index=half_degree - 1,
                    cumulative_cyclic_trace_defect_budget=(
                        cyclic_defect_budget
                    ),
                    line_parent_source=line_source,
                    nonline_parent_dimension=nonline_dimension,
                    odd_child_degree=odd_child_degree,
                    prescribed_odd_child_layer_dimensions=(
                        odd_child_layer
                    ),
                    cyclic_defect_allowance=cyclic_defect_allowance,
                    odd_child_total_upper_bound=total_upper_bound,
                    prefix_cyclic_trace_budget_violated=(
                        prefix_budget_violated
                    ),
                    odd_child_total_bound_violated=total_violation,
                )
            )
    frozen_even_line_cyclic_defect_bounds = tuple(
        even_line_cyclic_defect_bounds
    )
    even_line_cyclic_defect_violating_coordinates = tuple(
        (bound.even_parent_degree, bound.line_parent_source)
        for bound in frozen_even_line_cyclic_defect_bounds
        if bound.violates_profile
    )
    return RankTwoAllDegreeLineChildCertificate(
        radical_layer_dimensions=checked,
        source_bounds=frozen_bounds,
        two_step_bounds=frozen_two_step_bounds,
        odd_line_cyclic_defect_bounds=(
            frozen_odd_line_cyclic_defect_bounds
        ),
        even_line_cyclic_defect_bounds=(
            frozen_even_line_cyclic_defect_bounds
        ),
        two_step_violating_parent_coordinates=(
            two_step_violating_coordinates
        ),
        odd_line_cyclic_defect_violating_coordinates=(
            odd_line_cyclic_defect_violating_coordinates
        ),
        even_line_cyclic_defect_violating_coordinates=(
            even_line_cyclic_defect_violating_coordinates
        ),
        violating_bound_coordinates=one_step_violating_coordinates,
        line_child_compatible=not (
            one_step_violating_coordinates
            or two_step_violating_coordinates
            or odd_line_cyclic_defect_violating_coordinates
            or even_line_cyclic_defect_violating_coordinates
        ),
    )


def rank_two_all_degree_tensor_saturation_gap_certificate(
    layers: Sequence[Sequence[int]],
    *,
    include_relay: bool = True,
) -> RankTwoAllDegreeTensorSaturationGapCertificate:
    """Apply tensor saturation gaps and relays in all available degrees.

    If a positive parent layer has source dimensions ``r,t``, each child is
    at most ``rt``. A child above ``rt-min(r,t)`` is saturated, so the
    opposite child is at most one. Consequently the two child dimensions
    have sum at most ``max(2*(rt-min(r,t)), rt+1)`` for parent degree at
    least three.

    More generally, from parent degree two onward, if either actual child
    has the saturated dimension ``rt`` and the opposite child has dimension
    ``d``, then the two universal spaces containing the following layer have
    dimensions exactly ``rd`` and ``td``.
    """

    checked = _checked_rank_two_radical_layers(layers)
    bounds = []
    for parent_degree in range(3, len(checked)):
        parent_layer = checked[parent_degree - 1]
        next_layer = checked[parent_degree]
        r, t = parent_layer
        if r < 1 or t < 1:
            continue
        product_bound = r * t
        nonsaturated_bound = product_bound - min(r, t)
        total_bound = max(
            2 * nonsaturated_bound,
            product_bound + 1,
        )
        product_violations = tuple(
            source
            for source, prescribed in enumerate(next_layer)
            if prescribed > product_bound
        )
        saturation_gap_violations = tuple(
            source
            for source, prescribed in enumerate(next_layer)
            if (
                prescribed > nonsaturated_bound
                and next_layer[1 - source] > 1
            )
        )
        bounds.append(
            RankTwoAllDegreeTensorSaturationGapBound(
                parent_degree=parent_degree,
                parent_layer_dimensions=parent_layer,
                next_degree=parent_degree + 1,
                prescribed_next_layer_dimensions=next_layer,
                tensor_product_upper_bound=product_bound,
                nonsaturated_component_upper_bound=nonsaturated_bound,
                next_layer_total_upper_bound=total_bound,
                product_bound_violating_sources=product_violations,
                saturation_gap_violating_sources=(
                    saturation_gap_violations
                ),
                total_bound_violated=(sum(next_layer) > total_bound),
            )
        )
    frozen_bounds = tuple(bounds)
    one_step_violating_degrees = tuple(
        bound.parent_degree
        for bound in frozen_bounds
        if bound.violates_profile
    )

    relay_bounds = []
    relay_parent_degrees = (
        range(2, len(checked) - 1) if include_relay else ()
    )
    for parent_degree in relay_parent_degrees:
        parent_layer = checked[parent_degree - 1]
        child_layer = checked[parent_degree]
        following_layer = checked[parent_degree + 1]
        r, t = parent_layer
        if r < 1 or t < 1:
            continue
        product = r * t
        saturated_sources = tuple(
            source
            for source, prescribed in enumerate(child_layer)
            if prescribed == product
        )
        if not saturated_sources:
            continue
        opposite_dimension = child_layer[1 - saturated_sources[0]]
        universal_following = (
            r * opposite_dimension,
            t * opposite_dimension,
        )
        violations = tuple(
            source
            for source, prescribed in enumerate(following_layer)
            if prescribed > universal_following[source]
        )
        relay_bounds.append(
            RankTwoTensorSaturationRelayBound(
                parent_degree=parent_degree,
                parent_layer_dimensions=parent_layer,
                child_degree=parent_degree + 1,
                prescribed_child_layer_dimensions=child_layer,
                saturated_child_sources=saturated_sources,
                opposite_child_dimension=opposite_dimension,
                following_degree=parent_degree + 2,
                prescribed_following_layer_dimensions=following_layer,
                universal_following_dimensions=universal_following,
                following_capacity_violating_sources=violations,
            )
        )
    frozen_relay_bounds = tuple(relay_bounds)
    relay_violating_degrees = tuple(
        bound.parent_degree
        for bound in frozen_relay_bounds
        if bound.violates_profile
    )
    violating_degrees = tuple(
        sorted(
            {
                *one_step_violating_degrees,
                *relay_violating_degrees,
            }
        )
    )
    return RankTwoAllDegreeTensorSaturationGapCertificate(
        radical_layer_dimensions=checked,
        degree_bounds=frozen_bounds,
        relay_bounds=frozen_relay_bounds,
        relay_violating_parent_degrees=relay_violating_degrees,
        violating_parent_degrees=violating_degrees,
        tensor_saturation_gap_compatible=not violating_degrees,
    )


def rank_two_backward_saturation_certificate(
    layers: Sequence[Sequence[int]],
) -> RankTwoBackwardSaturationCertificate:
    """Run product saturation backward through two consecutive children.

    Let a positive degree-``n+1`` child pair have dimensions ``u,v``. If
    an actual degree-``n+2`` component at source ``s`` lies above the
    nonsaturated ceiling ``uv-min(u,v)``, then its universal overlap is
    saturated at ``uv`` and the degree-``n`` parent at source ``s`` has
    dimension at least ``u+v-1``.

    At parent degree three, finite-global-dimension quadratic
    transversality makes the lower bound strict and also forces both child
    dimensions to be at most one less than the saturated source's arrow
    dimension. Components above ``uv`` are already impossible by the
    preceding tensor-capacity screen and are not labeled as saturation
    certificates here.
    """

    checked = _checked_rank_two_radical_layers(layers)
    bounds = []
    for parent_degree in range(2, len(checked) - 1):
        parent_layer = checked[parent_degree - 1]
        child_layer = checked[parent_degree]
        following_layer = checked[parent_degree + 1]
        u, v = child_layer
        if u < 1 or v < 1:
            continue
        product = u * v
        nonsaturated_ceiling = product - min(u, v)
        saturated_sources = tuple(
            source
            for source, prescribed in enumerate(following_layer)
            if nonsaturated_ceiling < prescribed <= product
        )
        if not saturated_sources:
            continue

        parent_lower_bounds: list[int | None] = [None, None]
        cubic_support_bounds: list[tuple[int, int] | None] = [None, None]
        parent_violations = []
        support_violations = []
        for source in saturated_sources:
            lower = u + v if parent_degree == 3 else u + v - 1
            parent_lower_bounds[source] = lower
            if parent_layer[source] < lower:
                parent_violations.append(source)
            if parent_degree == 3:
                component_upper = checked[0][source] - 1
                cubic_support_bounds[source] = (
                    component_upper,
                    component_upper,
                )
                if u > component_upper or v > component_upper:
                    support_violations.append(source)

        bounds.append(
            RankTwoBackwardSaturationBound(
                parent_degree=parent_degree,
                parent_layer_dimensions=parent_layer,
                child_degree=parent_degree + 1,
                prescribed_child_layer_dimensions=child_layer,
                following_degree=parent_degree + 2,
                prescribed_following_layer_dimensions=following_layer,
                tensor_product_dimension=product,
                nonsaturated_following_component_upper_bound=(
                    nonsaturated_ceiling
                ),
                universally_saturated_following_sources=saturated_sources,
                parent_lower_bounds=tuple(parent_lower_bounds),
                transverse_child_component_upper_bounds=tuple(
                    cubic_support_bounds
                ),
                parent_bound_violating_sources=tuple(parent_violations),
                transverse_support_violating_sources=tuple(support_violations),
            )
        )

    frozen_bounds = tuple(bounds)
    violating_coordinates = tuple(
        sorted(
            {
                (bound.parent_degree, source)
                for bound in frozen_bounds
                for source in (
                    *bound.parent_bound_violating_sources,
                    *bound.transverse_support_violating_sources,
                )
            }
        )
    )
    return RankTwoBackwardSaturationCertificate(
        radical_layer_dimensions=checked,
        bounds=frozen_bounds,
        violating_parent_source_coordinates=violating_coordinates,
        backward_saturation_compatible=not violating_coordinates,
    )


def rank_two_three_by_two_quartic_capacity_certificate(
    layers: Sequence[Sequence[int]],
) -> RankTwoThreeByTwoQuarticCapacityCertificate:
    """Bound quartics after an oriented three-by-two cubic layer.

    For a two-dimensional source arrow space with cubic dimensions
    ``(3,2)``, either quartic component has universal dimension at most
    three. A component of dimension three forces the opposite arrow space
    to have dimension at least five and the corresponding quadratic child
    to have dimension at least eight. Hence either smaller numerical value
    sharpens that component's cap to two.
    """

    checked = _checked_rank_two_radical_layers(layers)
    arrows = checked[0]
    quadratic = checked[1] if len(checked) > 1 else (0, 0)
    cubic = checked[2] if len(checked) > 2 else (0, 0)
    quartic = checked[3] if len(checked) > 3 else (0, 0)
    bounds = []
    for source in (0, 1):
        opposite = 1 - source
        if not (
            arrows[source] == 2
            and cubic[source] == 3
            and cubic[opposite] == 2
        ):
            continue
        low_opposite_arrow = arrows[opposite] <= 4
        component_caps = [None, None]
        component_caps[source] = (
            2
            if low_opposite_arrow or quadratic[source] <= 7
            else 3
        )
        component_caps[opposite] = (
            2
            if low_opposite_arrow or quadratic[opposite] <= 7
            else 3
        )
        bounds.append(
            RankTwoThreeByTwoQuarticCapacityBound(
                source=source,
                source_arrow_dimension=arrows[source],
                opposite_arrow_dimension=arrows[opposite],
                source_quadratic_dimension=quadratic[source],
                opposite_quadratic_dimension=quadratic[opposite],
                source_cubic_dimension=cubic[source],
                opposite_cubic_dimension=cubic[opposite],
                quartic_component_upper_bounds=(
                    component_caps[0],
                    component_caps[1],
                ),
            )
        )
    frozen_bounds = tuple(bounds)
    combined_caps = []
    for component in (0, 1):
        component_bounds = []
        for bound in frozen_bounds:
            value = bound.quartic_component_upper_bounds[component]
            if value is not None:
                component_bounds.append(value)
        combined_caps.append(
            min(component_bounds) if component_bounds else None
        )
    combined = (combined_caps[0], combined_caps[1])
    violations = tuple(
        source
        for source, prescribed in enumerate(quartic)
        if (
            combined[source] is not None
            and prescribed > combined[source]
        )
    )
    return RankTwoThreeByTwoQuarticCapacityCertificate(
        arrows=arrows,
        degree_two_quotient_dimensions=quadratic,
        degree_three_quotient_dimensions=cubic,
        degree_four_quotient_dimensions=quartic,
        source_bounds=frozen_bounds,
        combined_quartic_component_upper_bounds=combined,
        violating_quartic_sources=violations,
        finite_global_dimension_compatible=not violations,
    )


def rank_two_saturated_quartic_hh0_certificate(
    layers: Sequence[Sequence[int]],
    *,
    include_propagation: bool = True,
) -> RankTwoSaturatedQuarticHH0Certificate:
    """Test the saturated ``2 by 2`` quartic and propagation obstructions.

    Quadratic transversality and cubic saturation classify the prefix as a
    quadratic-etale grading. Its two universal quartic spaces both have
    dimension two and share one rotation-fixed cyclic-trace line. The
    quadratic trace kernel is zero. Every proper pair of quartic children
    also terminates by degree seven, with sharper quintic and sextic caps.
    """

    if not isinstance(include_propagation, bool):
        raise TypeError("include_propagation must be a boolean")
    checked = _checked_rank_two_radical_layers(layers)
    arrows = checked[0]
    quadratic = checked[1] if len(checked) > 1 else (0, 0)
    cubic = checked[2] if len(checked) > 2 else (0, 0)
    quartic = checked[3] if len(checked) > 3 else (0, 0)
    quintic = checked[4] if len(checked) > 4 else (0, 0)
    sextic = checked[5] if len(checked) > 5 else (0, 0)
    saturated = (
        arrows == (2, 2)
        and quadratic == (2, 2)
        and cubic == (2, 2)
    )
    if not saturated:
        return RankTwoSaturatedQuarticHH0Certificate(
            arrows=arrows,
            degree_two_quotient_dimensions=quadratic,
            degree_three_quotient_dimensions=cubic,
            degree_four_quotient_dimensions=quartic,
            degree_five_quotient_dimensions=quintic,
            degree_six_quotient_dimensions=sextic,
            saturated_two_by_two_prefix=False,
            universal_quartic_dimensions=None,
            quartic_capacity_violating_sources=(),
            quadratic_trace_kernel_dimension=None,
            forced_common_quartic_trace_dimension=0,
            zeroth_hochschild_homology_lower_bound=2,
            propagation_enabled=include_propagation,
            proper_quartic_child=False,
            quintic_dimension_upper_bounds=None,
            quintic_two_sided_nonzero_compatible=None,
            sextic_dimension_upper_bounds=None,
            forced_zero_from_degree=None,
            nonzero_layers_at_or_after_forced_zero=(),
            propagation_violations=(),
            finite_global_dimension_compatible=True,
        )

    capacity_violations = tuple(
        source for source in (0, 1) if quartic[source] > 2
    )
    forced_trace = (
        1
        if not capacity_violations and quartic == (2, 2)
        else 0
    )
    proper_quartic_child = (
        not capacity_violations
        and quartic != (2, 2)
    )
    quintic_bounds = None
    quintic_two_sided_compatible = None
    sextic_bounds = None
    forced_zero_from_degree = None
    nonzero_forced_zero_layers: tuple[tuple[int, int, int], ...] = ()
    propagation_violations: list[str] = []
    if include_propagation and proper_quartic_child:
        if 0 in quartic:
            quintic_bounds = (0, 0)
            quintic_two_sided_compatible = False
            sextic_bounds = (0, 0)
            forced_zero_from_degree = 5
        elif quartic == (1, 1):
            quintic_bounds = (1, 1)
            quintic_two_sided_compatible = False
            sextic_bounds = (0, 0)
            forced_zero_from_degree = 6
        else:
            # The only remaining possibilities are (2,1) and (1,2).
            quintic_bounds = (1, 1)
            quintic_two_sided_compatible = True
            forced_zero_from_degree = 7
            if all(value <= 1 for value in quintic):
                if quintic == (1, 1):
                    sextic_bounds = (
                        (1, 0) if quartic == (2, 1) else (0, 1)
                    )
                else:
                    sextic_bounds = (0, 0)

        if quintic_bounds is not None and any(
            value > bound
            for value, bound in zip(
                quintic,
                quintic_bounds,
                strict=True,
            )
        ):
            propagation_violations.append(
                "quintic-component-capacity"
            )
        if (
            quintic_two_sided_compatible is False
            and all(quintic)
        ):
            propagation_violations.append(
                "quintic-two-sided-nonzero"
            )
        if sextic_bounds is not None and any(
            value > bound
            for value, bound in zip(
                sextic,
                sextic_bounds,
                strict=True,
            )
        ):
            propagation_violations.append(
                "sextic-component-capacity"
            )
        if forced_zero_from_degree is not None:
            nonzero_forced_zero_layers = tuple(
                (degree, source, dimension)
                for degree, layer in enumerate(checked, start=1)
                if degree >= forced_zero_from_degree
                for source, dimension in enumerate(layer)
                if dimension
            )
            if nonzero_forced_zero_layers:
                propagation_violations.append(
                    "eventual-radical-layer-vanishing"
                )

    return RankTwoSaturatedQuarticHH0Certificate(
        arrows=arrows,
        degree_two_quotient_dimensions=quadratic,
        degree_three_quotient_dimensions=cubic,
        degree_four_quotient_dimensions=quartic,
        degree_five_quotient_dimensions=quintic,
        degree_six_quotient_dimensions=sextic,
        saturated_two_by_two_prefix=True,
        universal_quartic_dimensions=(2, 2),
        quartic_capacity_violating_sources=capacity_violations,
        quadratic_trace_kernel_dimension=0,
        forced_common_quartic_trace_dimension=forced_trace,
        zeroth_hochschild_homology_lower_bound=2 + forced_trace,
        propagation_enabled=include_propagation,
        proper_quartic_child=proper_quartic_child,
        quintic_dimension_upper_bounds=quintic_bounds,
        quintic_two_sided_nonzero_compatible=(
            quintic_two_sided_compatible
        ),
        sextic_dimension_upper_bounds=sextic_bounds,
        forced_zero_from_degree=forced_zero_from_degree,
        nonzero_layers_at_or_after_forced_zero=(
            nonzero_forced_zero_layers
        ),
        propagation_violations=tuple(propagation_violations),
        finite_global_dimension_compatible=(
            not capacity_violations
            and forced_trace == 0
            and not propagation_violations
        ),
    )


def rank_two_tensor_ceiling_cyclic_core_certificate(
    layers: Sequence[Sequence[int]],
) -> RankTwoTensorCeilingCyclicCoreCertificate:
    """Propagate a simultaneous cubic/quartic ``(2,2)`` ceiling.

    Orient the profile so that the second arrow space has dimension two.
    If the first quadratic boundary has dimension at most three and the
    actual cubic and quartic layers are both ``(2,2)``, coupled product
    saturation identifies the universal quartic spaces with a two-state
    cyclic core.  Every later full ``(2,2)`` child reproduces that core.
    The complete two-state transition table applies at the first proper
    child.
    """

    checked = _checked_rank_two_radical_layers(layers)
    orientations = []
    for two_dimensional_arrow_source in (0, 1):
        if checked[0][two_dimensional_arrow_source] != 2:
            continue
        oriented = (
            checked
            if two_dimensional_arrow_source == 1
            else tuple(
                (layer[1], layer[0])
                for layer in checked
            )
        )
        if not (
            len(oriented) >= 4
            and oriented[1][0] <= 3
            and oriented[2] == (2, 2)
            and oriented[3] == (2, 2)
        ):
            continue

        first_proper_index = next(
            (
                index
                for index in range(4, len(oriented))
                if oriented[index] != (2, 2)
            ),
            None,
        )
        first_proper_degree = (
            None
            if first_proper_index is None
            else first_proper_index + 1
        )
        first_proper = (
            None
            if first_proper_index is None
            else oriented[first_proper_index]
        )
        last_full_core_degree = (
            len(oriented)
            if first_proper_degree is None
            else first_proper_degree - 1
        )

        next_bounds = None
        next_total_bound = None
        following_bounds = None
        forced_zero_from_degree = None
        violations = []
        if first_proper is not None:
            if any(value > 2 for value in first_proper):
                violations.append("proper-child-component-capacity")
            elif 0 in first_proper:
                next_bounds = (0, 0)
                forced_zero_from_degree = first_proper_degree + 1
            elif first_proper == (1, 1):
                next_bounds = (1, 1)
                next_total_bound = 1
                following_bounds = (0, 0)
                forced_zero_from_degree = first_proper_degree + 2
            elif first_proper in {(2, 1), (1, 2)}:
                next_bounds = (1, 1)
                forced_zero_from_degree = first_proper_degree + 3

            next_index = first_proper_index + 1
            next_layer = (
                oriented[next_index]
                if next_index < len(oriented)
                else None
            )
            if next_bounds is not None and next_layer is not None:
                if any(
                    value > bound
                    for value, bound in zip(
                        next_layer,
                        next_bounds,
                        strict=True,
                    )
                ):
                    violations.append("next-layer-component-capacity")
                if (
                    next_total_bound is not None
                    and sum(next_layer) > next_total_bound
                ):
                    violations.append("next-layer-total-capacity")

            following_index = first_proper_index + 2
            following_layer = (
                oriented[following_index]
                if following_index < len(oriented)
                else None
            )
            if (
                first_proper in {(2, 1), (1, 2)}
                and next_layer is not None
            ):
                if next_layer == (1, 1):
                    following_bounds = (
                        (1, 0)
                        if first_proper == (2, 1)
                        else (0, 1)
                    )
                elif 0 in next_layer and all(value <= 1 for value in next_layer):
                    following_bounds = (0, 0)
                    forced_zero_from_degree = first_proper_degree + 2
            if following_bounds is not None and following_layer is not None:
                if any(
                    value > bound
                    for value, bound in zip(
                        following_layer,
                        following_bounds,
                        strict=True,
                    )
                ):
                    violations.append(
                        "following-layer-component-capacity"
                    )

            if forced_zero_from_degree is not None and any(
                dimension
                for degree, layer in enumerate(oriented, start=1)
                if degree >= forced_zero_from_degree
                for dimension in layer
            ):
                violations.append("eventual-radical-layer-vanishing")

        orientations.append(
            RankTwoTensorCeilingCyclicCoreOrientation(
                two_dimensional_arrow_source=(
                    two_dimensional_arrow_source
                ),
                oriented_radical_layer_dimensions=oriented,
                core_start_degree=4,
                last_full_core_degree=last_full_core_degree,
                first_proper_child_degree=first_proper_degree,
                first_proper_child_dimensions=first_proper,
                next_layer_component_upper_bounds=next_bounds,
                next_layer_total_dimension_upper_bound=next_total_bound,
                following_layer_component_upper_bounds=following_bounds,
                forced_zero_from_degree=forced_zero_from_degree,
                transition_violations=tuple(violations),
            )
        )

    frozen_orientations = tuple(orientations)
    violating_sources = tuple(
        orientation.two_dimensional_arrow_source
        for orientation in frozen_orientations
        if orientation.closes_profile
    )
    return RankTwoTensorCeilingCyclicCoreCertificate(
        radical_layer_dimensions=checked,
        applicable_orientations=frozen_orientations,
        violating_two_dimensional_arrow_sources=violating_sources,
        finite_global_dimension_compatible=not violating_sources,
    )


def rank_two_nonsaturated_quartic_transition_certificate(
    layers: Sequence[Sequence[int]],
) -> RankTwoNonsaturatedQuarticTransitionCertificate:
    """Bound quartics after a nonsaturated cubic ``2 by 2`` child.

    Quadratic ``HH_0`` transversality is part of the finite-global-dimension
    context in which this certificate is used. For cubic dimensions
    ``(1,1)``, at most one quartic side is nonzero. For cubic dimensions
    ``(1,2)`` or ``(2,1)``, both quartic components have dimension at most
    one.
    """

    checked = _checked_rank_two_radical_layers(layers)
    arrows = checked[0]
    quadratic = checked[1] if len(checked) > 1 else (0, 0)
    cubic = checked[2] if len(checked) > 2 else (0, 0)
    quartic = checked[3] if len(checked) > 3 else (0, 0)
    transverse_prefix = (
        arrows == (2, 2)
        and quadratic == (2, 2)
    )
    transition_case = None
    component_bounds = None
    total_bound = None
    if transverse_prefix and cubic == (1, 1):
        transition_case = "one-by-one-cubic-child"
        component_bounds = (1, 1)
        total_bound = 1
    elif transverse_prefix and cubic in {(1, 2), (2, 1)}:
        transition_case = "mixed-one-two-cubic-child"
        component_bounds = (1, 1)

    capacity_violations = (
        tuple(
            source
            for source in (0, 1)
            if quartic[source] > component_bounds[source]
        )
        if component_bounds is not None
        else ()
    )
    total_violation = (
        total_bound is not None
        and sum(quartic) > total_bound
    )
    return RankTwoNonsaturatedQuarticTransitionCertificate(
        arrows=arrows,
        degree_two_quotient_dimensions=quadratic,
        degree_three_quotient_dimensions=cubic,
        degree_four_quotient_dimensions=quartic,
        transverse_two_by_two_quadratic_prefix=transverse_prefix,
        transition_case=transition_case,
        quartic_component_upper_bounds=component_bounds,
        quartic_total_dimension_upper_bound=total_bound,
        quartic_capacity_violating_sources=capacity_violations,
        quartic_total_dimension_violation=total_violation,
        finite_global_dimension_compatible=(
            not capacity_violations and not total_violation
        ),
    )


def _oriented_quantitative_cubic_overlap_bound(
    *,
    outer_dimension: int,
    first_quadratic_dimension: int,
    second_quadratic_dimension: int,
    opposite_cubic_dimension: int,
) -> int:
    """Return ``F_p^v(n,m)`` from quantitative contraction."""

    p = outer_dimension
    n = first_quadratic_dimension
    m = second_quadratic_dimension
    v = opposite_cubic_dimension
    if p < 2 or n <= 0 or m <= 0 or v < 0:
        raise ValueError(
            "the quantitative bound needs p>=2, positive quadratic "
            "dimensions, and a nonnegative opposite cubic dimension"
        )
    remaining_common_image_dimension = max(m - v, 0)
    if n == 1:
        return min(
            p - 1,
            remaining_common_image_dimension,
        )
    jointly_injective_family = min(p, n - 1) * m
    common_image_line = n * min(
        remaining_common_image_dimension,
        max(p - n, 0),
    )
    return min(
        n * p,
        max(jointly_injective_family, common_image_line),
    )


def rank_two_unique_arrow_hh0_propagation_certificate(
    layers: Sequence[Sequence[int]],
) -> RankTwoUniqueArrowHH0PropagationCertificate:
    """Return the finite-gldim radical vanishing after a unique arrow.

    If exactly one arrow starts at ``s``, quadratic HH0 transversality makes
    the source-``s`` cubic quotient-dual layer zero.  Overlapping quotient-
    dual windows then kill both fourth layers, so finite-dimensional
    nilpotence gives ``J^4=0``.
    """

    checked = _checked_rank_two_radical_layers(layers)
    arrows = checked[0]
    quadratic_dimensions = (
        checked[1] if len(checked) > 1 else (0, 0)
    )
    path_dimension = arrows[0] * arrows[1]
    if any(value > path_dimension for value in quadratic_dimensions):
        raise ValueError(
            "a degree-two quotient dimension exceeds its path space"
        )
    sources = tuple(
        source for source in (0, 1) if arrows[source] == 1
    )
    cubic_violations = tuple(
        (source, 3, checked[2][source])
        for source in sources
        if len(checked) >= 3 and checked[2][source] > 0
    )
    later_violations = tuple(
        (source, degree, checked[degree - 1][source])
        for degree in range(4, len(checked) + 1)
        for source in (0, 1)
        if sources and checked[degree - 1][source] > 0
    )
    violations = cubic_violations + later_violations
    return RankTwoUniqueArrowHH0PropagationCertificate(
        arrows=arrows,
        degree_two_quotient_dimensions=quadratic_dimensions,
        unique_arrow_sources=sources,
        forced_zero_cubic_sources=sources,
        forced_zero_all_sources_from_degree=(4 if sources else None),
        violating_source_layers=violations,
        forced_vanishing_compatible=not violations,
    )


@lru_cache(maxsize=None)
def _gf2_bipartite_rotation_columns(
    arrows: tuple[int, int],
    start: int,
    degree: int,
    shift: int,
) -> tuple[int, ...]:
    """Return cyclic rotation on one bipartite path-coordinate block."""

    _validate_arrows(arrows)
    if start not in (0, 1):
        raise ValueError("the rotation source must be zero or one")
    if (
        not isinstance(degree, int)
        or isinstance(degree, bool)
        or degree < 1
    ):
        raise ValueError("the rotation degree must be positive")
    if (
        not isinstance(shift, int)
        or isinstance(shift, bool)
        or not 0 <= shift < degree
    ):
        raise ValueError("the rotation shift is out of range")
    target_start = (start + shift) % 2
    target_words = bipartite_words(arrows, target_start, degree)
    target_index = {
        word: index for index, word in enumerate(target_words)
    }
    return tuple(
        1 << target_index[word[shift:] + word[:shift]]
        for word in bipartite_words(arrows, start, degree)
    )


def _gf2_fixed_space_basis(columns: Sequence[int]) -> GF2Basis:
    """Return the fixed space of a square column-encoded linear map."""

    dimension = len(columns)
    if any(
        not isinstance(column, int)
        or isinstance(column, bool)
        or column < 0
        or column >= 1 << dimension
        for column in columns
    ):
        raise ValueError("fixed-space columns must encode a square map")
    equations = []
    for output in range(dimension):
        equation = 1 << output
        for source, column in enumerate(columns):
            if column >> output & 1:
                equation ^= 1 << source
        equations.append(equation)
    return gf2_nullspace(equations, dimension)


@lru_cache(maxsize=None)
def _cached_gf2_fixed_space_quotient(
    columns: tuple[int, ...],
) -> GF2PreparedSubspaceQuotient:
    """Reuse a fixed space and its quotient map for one exact rotation."""

    fixed = _gf2_fixed_space_basis(columns)
    return gf2_prepare_subspace_quotient(fixed, len(columns))


@dataclass(frozen=True)
class _GF2QuadraticQuarticPrefixData:
    """Quadratic data shared by all cubic children of one prefix."""

    universal_cubic: tuple[GF2Basis, GF2Basis]
    quadratic_widths: tuple[int, int]
    quadratic_relations: tuple[GF2Basis, GF2Basis]
    trace_dimension: int
    trace_rank: int
    trace_kernel_dimension: int
    trace_surjective: bool


@lru_cache(maxsize=32_768)
def _cached_gf2_quadratic_quartic_prefix_data(
    arrows: tuple[int, int],
    quadratic: tuple[GF2Basis, GF2Basis],
) -> _GF2QuadraticQuarticPrefixData:
    """Reuse exact quadratic trace data across compatible cubic children."""

    universal_cubic = gf2_universal_bipartite_next(
        quadratic,
        arrows,
        2,
    )
    quadratic_widths = tuple(
        len(bipartite_words(arrows, start, 2))
        for start in (0, 1)
    )
    quadratic_relations = tuple(
        gf2_nullspace(quadratic[start], quadratic_widths[start])
        for start in (0, 1)
    )
    trace_columns, trace_dimension = (
        gf2_bipartite_truncated_cyclic_trace_columns(arrows, 2)
    )
    trace_images = []
    offset = 0
    for start in (0, 1):
        trace_images.extend(
            gf2_apply_linear_map(trace_columns, relation << offset)
            for relation in quadratic_relations[start]
        )
        offset += quadratic_widths[start]
    trace_rank = len(gf2_canonical_basis(trace_images))
    trace_kernel_dimension = (
        sum(len(component) for component in quadratic_relations)
        - trace_rank
    )
    return _GF2QuadraticQuarticPrefixData(
        universal_cubic=universal_cubic,
        quadratic_widths=quadratic_widths,  # type: ignore[arg-type]
        quadratic_relations=quadratic_relations,  # type: ignore[arg-type]
        trace_dimension=trace_dimension,
        trace_rank=trace_rank,
        trace_kernel_dimension=trace_kernel_dimension,
        trace_surjective=trace_rank == trace_dimension,
    )


def gf2_bipartite_quadratic_hh0_certificate(
    arrows: tuple[int, int],
    degree_two_quotient_dual_layer: Sequence[Sequence[int]],
) -> GF2BipartiteQuadraticHH0Certificate:
    """Compute ``HH_0`` of the radical-cube-zero quotient from its dual."""

    _validate_arrows(arrows)
    if len(degree_two_quotient_dual_layer) != 2:
        raise ValueError("a quadratic quotient-dual layer needs two components")
    ambient = arrows[0] * arrows[1]
    components = tuple(
        gf2_canonical_basis(component)
        for component in degree_two_quotient_dual_layer
    )
    if any(
        vector >= 1 << ambient
        for component in components
        for vector in component
    ):
        raise ValueError(
            "a quadratic quotient-dual vector lies outside its path space"
        )
    rotation_columns = _gf2_bipartite_rotation_columns(
        arrows,
        1,
        2,
        1,
    )
    rotated_second = gf2_canonical_basis(
        gf2_apply_linear_map(rotation_columns, vector)
        for vector in components[1]
    )
    intersection = gf2_intersection_basis(
        components[0],
        rotated_second,
    )
    semisimple_dimension = 2
    hh0_dimension = semisimple_dimension + len(intersection)
    return GF2BipartiteQuadraticHH0Certificate(
        arrows=arrows,
        quadratic_path_dimension=ambient,
        degree_two_quotient_dimensions=(
            len(components[0]),
            len(components[1]),
        ),
        rotation_convention=(
            "dual pullback H2(start=1)->H2(start=0): "
            "(second_arrow,first_arrow)->(first_arrow,second_arrow)"
        ),
        rotated_second_component_basis=rotated_second,
        rotated_intersection_basis=intersection,
        rotated_intersection_dimension=len(intersection),
        semisimple_quotient_dimension=semisimple_dimension,
        zeroth_hochschild_homology_dimension=hh0_dimension,
        finite_global_dimension_compatible=(
            hh0_dimension == semisimple_dimension
        ),
    )


def gf2_bipartite_quartic_hh0_prefix_certificate(
    arrows: tuple[int, int],
    degree_two_quotient_dual_layer: Sequence[Sequence[int]],
    degree_three_quotient_dual_layer: Sequence[Sequence[int]],
    quartic_target_dimensions: Sequence[int],
) -> GF2BipartiteQuarticHH0PrefixCertificate:
    """Bound filtered quartic cyclic traces before choosing a quartic child.

    The quadratic HH0 gate is expected to run first.  When its cyclic trace
    map is onto, the kernel dimension is exactly the number of independent
    quadratic-relation tails that can kill quartic trace classes.  The
    remaining terms minimize the common quartic trace space over every pair
    of prescribed-dimensional child subspaces.
    """

    _validate_arrows(arrows)
    if len(degree_two_quotient_dual_layer) != 2:
        raise ValueError("a quadratic quotient-dual layer needs two components")
    if len(degree_three_quotient_dual_layer) != 2:
        raise ValueError("a cubic quotient-dual layer needs two components")
    if (
        len(quartic_target_dimensions) != 2
        or any(
            not isinstance(value, int)
            or isinstance(value, bool)
            or value < 0
            for value in quartic_target_dimensions
        )
    ):
        raise ValueError(
            "quartic target dimensions must be two nonnegative integers"
        )
    targets = tuple(quartic_target_dimensions)

    def checked_layer(
        layer: Sequence[Sequence[int]],
        degree: int,
        label: str,
    ) -> tuple[GF2Basis, GF2Basis]:
        components = []
        for start, component in enumerate(layer):
            width = len(bipartite_words(arrows, start, degree))
            vectors = tuple(component)
            if any(
                not isinstance(vector, int)
                or isinstance(vector, bool)
                or vector < 0
                for vector in vectors
            ):
                raise ValueError(
                    f"a {label} quotient-dual layer must contain "
                    "nonnegative integer bit vectors"
                )
            basis = gf2_canonical_basis(vectors)
            if any(vector >= 1 << width for vector in basis):
                raise ValueError(
                    f"a {label} quotient-dual vector lies outside its "
                    "path space"
                )
            components.append(basis)
        return tuple(components)  # type: ignore[return-value]

    quadratic = checked_layer(
        degree_two_quotient_dual_layer,
        2,
        "quadratic",
    )
    cubic = checked_layer(
        degree_three_quotient_dual_layer,
        3,
        "cubic",
    )
    quadratic_data = _cached_gf2_quadratic_quartic_prefix_data(
        arrows,
        quadratic,
    )
    if any(
        len(
            gf2_canonical_basis(
                (*quadratic_data.universal_cubic[start], *cubic[start])
            )
        )
        != len(quadratic_data.universal_cubic[start])
        for start in (0, 1)
    ):
        raise ValueError(
            "the cubic quotient-dual layer is incompatible with the "
            "quadratic layer"
        )

    quadratic_widths = quadratic_data.quadratic_widths
    quadratic_relations = quadratic_data.quadratic_relations
    quadratic_trace_dimension = quadratic_data.trace_dimension
    quadratic_trace_rank = quadratic_data.trace_rank
    quadratic_trace_kernel_dimension = (
        quadratic_data.trace_kernel_dimension
    )
    quadratic_trace_surjective = quadratic_data.trace_surjective

    universal_quartic = gf2_universal_bipartite_next(
        cubic,
        arrows,
        3,
    )
    universal_dimensions = tuple(
        len(component) for component in universal_quartic
    )
    if any(
        targets[start] > universal_dimensions[start]
        for start in (0, 1)
    ):
        raise ValueError(
            "a quartic target dimension exceeds its universal next space"
        )

    quartic_width = len(bipartite_words(arrows, 0, 4))
    one_step_rotation = _gf2_bipartite_rotation_columns(
        arrows,
        1,
        4,
        1,
    )
    two_step_rotation = _gf2_bipartite_rotation_columns(
        arrows,
        0,
        4,
        2,
    )
    prepared_fixed = _cached_gf2_fixed_space_quotient(
        two_step_rotation
    )
    fixed = prepared_fixed.kernel_basis
    if any(vector >= 1 << quartic_width for vector in fixed):
        raise RuntimeError("internal quartic fixed-space dimension changed")
    rotated_second = gf2_canonical_basis(
        gf2_apply_linear_map(one_step_rotation, vector)
        for vector in universal_quartic[1]
    )
    fixed_universal = (
        gf2_intersection_basis_with_prepared_subspace(
            universal_quartic[0],
            prepared_fixed,
        ),
        gf2_intersection_basis_with_prepared_subspace(
            rotated_second,
            prepared_fixed,
        ),
    )
    fixed_sum_dimension = len(
        gf2_canonical_basis((*fixed_universal[0], *fixed_universal[1]))
    )
    minimum_fixed_children = tuple(
        max(
            0,
            targets[start]
            - universal_dimensions[start]
            + len(fixed_universal[start]),
        )
        for start in (0, 1)
    )
    minimum_common_trace = max(
        0,
        sum(minimum_fixed_children) - fixed_sum_dimension,
    )
    filtered_trace_lower_bound = max(
        0,
        minimum_common_trace - quadratic_trace_kernel_dimension,
    )
    closes = (
        quadratic_trace_surjective
        and filtered_trace_lower_bound > 0
    )
    semisimple_dimension = 2
    return GF2BipartiteQuarticHH0PrefixCertificate(
        arrows=arrows,
        rotation_convention=(
            "identify start-1 quartics with start-0 quartics by one-step "
            "cyclic rotation; take fixed vectors under two-step rotation"
        ),
        quadratic_path_dimension=quadratic_widths[0],
        degree_two_quotient_dimensions=tuple(
            len(component) for component in quadratic
        ),
        quadratic_relation_dimensions=tuple(
            len(component) for component in quadratic_relations
        ),
        quadratic_cyclic_trace_dimension=quadratic_trace_dimension,
        quadratic_trace_rank=quadratic_trace_rank,
        quadratic_trace_kernel_dimension=(
            quadratic_trace_kernel_dimension
        ),
        quadratic_trace_surjective=quadratic_trace_surjective,
        degree_three_quotient_dimensions=tuple(
            len(component) for component in cubic
        ),
        quartic_target_dimensions=targets,  # type: ignore[arg-type]
        universal_quartic_dimensions=universal_dimensions,  # type: ignore[arg-type]
        two_step_fixed_quartic_dimension=len(fixed),
        fixed_universal_quartic_dimensions=tuple(
            len(component) for component in fixed_universal
        ),
        fixed_universal_quartic_sum_dimension=fixed_sum_dimension,
        minimum_fixed_child_dimensions=minimum_fixed_children,  # type: ignore[arg-type]
        minimum_common_quartic_trace_dimension=minimum_common_trace,
        quadratic_tail_kill_capacity=quadratic_trace_kernel_dimension,
        filtered_quartic_trace_dimension_lower_bound=(
            filtered_trace_lower_bound
        ),
        semisimple_quotient_dimension=semisimple_dimension,
        zeroth_hochschild_homology_dimension_lower_bound=(
            semisimple_dimension + filtered_trace_lower_bound
        ),
        universally_finite_global_dimension_incompatible=closes,
    )


@lru_cache(maxsize=None)
def _truncated_path_offsets(
    arrows: tuple[int, int],
    max_degree: int,
) -> tuple[dict[tuple[int, int], tuple[int, int]], int]:
    _validate_arrows(arrows)
    if (
        not isinstance(max_degree, int)
        or isinstance(max_degree, bool)
        or max_degree < 1
    ):
        raise ValueError("max_degree must be a positive integer")
    offsets: dict[tuple[int, int], tuple[int, int]] = {}
    cursor = 0
    for degree in range(2, max_degree + 1):
        for start in (0, 1):
            width = len(bipartite_words(arrows, start, degree))
            offsets[(degree, start)] = (cursor, width)
            cursor += width
    return offsets, cursor


@lru_cache(maxsize=None)
def gf2_bipartite_truncated_cyclic_trace_columns(
    arrows: tuple[int, int],
    max_degree: int,
) -> tuple[tuple[int, ...], int]:
    """Return the quotient map from paths to cyclic-word coordinates."""

    offsets, ambient = _truncated_path_offsets(arrows, max_degree)
    coordinate_keys: dict[int, tuple[int, int, tuple[int, ...]]] = {}
    keys = set()
    for degree in range(2, max_degree + 1, 2):
        for start in (0, 1):
            offset, _width = offsets[(degree, start)]
            for index, word in enumerate(
                bipartite_words(arrows, start, degree)
            ):
                key = min(
                    (
                        degree,
                        (start + shift) % 2,
                        word[shift:] + word[:shift],
                    )
                    for shift in range(degree)
                )
                keys.add(key)
                coordinate_keys[offset + index] = key
    key_index = {
        key: index for index, key in enumerate(sorted(keys))
    }
    columns = [0] * ambient
    for coordinate, key in coordinate_keys.items():
        columns[coordinate] = 1 << key_index[key]
    return tuple(columns), len(key_index)


def _apply_columns(columns: Sequence[int], value: int) -> int:
    answer = 0
    remaining = value
    while remaining:
        low_bit = remaining & -remaining
        answer ^= columns[low_bit.bit_length() - 1]
        remaining ^= low_bit
    return answer


def _binary_rank(values: Iterable[int], *, stop_at: int | None = None) -> int:
    pivots: dict[int, int] = {}
    for original in values:
        value = original
        while value:
            pivot = value.bit_length() - 1
            old = pivots.get(pivot)
            if old is None:
                pivots[pivot] = value
                break
            value ^= old
        if stop_at is not None and len(pivots) == stop_at:
            break
    return len(pivots)


def _evaluate_affine_row(
    base: int,
    effects: Sequence[tuple[int, int]],
    tail: int,
) -> int:
    value = base
    for slot_index, effect in effects:
        if tail >> slot_index & 1:
            value ^= effect
    return value


def _project_affine_ideal_rows_to_cyclic_traces(
    arrows: tuple[int, int],
    row_templates: Iterable[
        tuple[int, Iterable[tuple[int, int]]]
    ],
    *,
    max_degree: int,
    tail_coordinate_count: int,
) -> tuple[tuple[tuple[int, tuple[tuple[int, int], ...]], ...], int]:
    """Validate and project affine ideal rows to cyclic-word coordinates."""

    if (
        not isinstance(tail_coordinate_count, int)
        or isinstance(tail_coordinate_count, bool)
        or tail_coordinate_count < 0
    ):
        raise ValueError("tail_coordinate_count must be nonnegative")
    columns, cyclic_dimension = (
        gf2_bipartite_truncated_cyclic_trace_columns(
            arrows,
            max_degree,
        )
    )
    projected = set()
    for base, effects in row_templates:
        if (
            not isinstance(base, int)
            or isinstance(base, bool)
            or base < 0
            or base >= 1 << len(columns)
        ):
            raise ValueError("an affine ideal row lies outside the path space")
        by_slot: dict[int, int] = {}
        for slot_index, effect in effects:
            if (
                not isinstance(slot_index, int)
                or isinstance(slot_index, bool)
                or not 0 <= slot_index < tail_coordinate_count
                or not isinstance(effect, int)
                or isinstance(effect, bool)
                or effect < 0
                or effect >= 1 << len(columns)
            ):
                raise ValueError("an affine ideal-row effect is invalid")
            image = _apply_columns(columns, effect)
            if image:
                by_slot[slot_index] = by_slot.get(slot_index, 0) ^ image
        projected_base = _apply_columns(columns, base)
        projected_effects = tuple(
            (slot_index, effect)
            for slot_index, effect in sorted(by_slot.items())
            if effect
        )
        if projected_base or projected_effects:
            projected.add((projected_base, projected_effects))
    return tuple(sorted(projected)), cyclic_dimension


def gf2_bipartite_affine_ideal_hh0_universal_certificate(
    arrows: tuple[int, int],
    row_templates: Iterable[
        tuple[int, Iterable[tuple[int, int]]]
    ],
    *,
    max_degree: int,
    tail_coordinate_count: int,
) -> GF2BipartiteAffineIdealHH0UniversalCertificate:
    """Bound ``HH_0`` uniformly over the full affine tail cube.

    Every evaluated projected ideal row lies in the span of the projected
    constant and tail coefficients.  If that coefficient span does not fill
    the cyclic trace space, no tail specialization can have the semisimple
    ``HH_0`` required by finite global dimension.  After quotienting the
    fixed projected row span, each remaining affine row contributes at most
    one vector at any specialization.  This row-count bound can be strict
    even when the aggregate coefficient span fills the cyclic trace space.
    """

    projected_rows, cyclic_dimension = (
        _project_affine_ideal_rows_to_cyclic_traces(
            arrows,
            row_templates,
            max_degree=max_degree,
            tail_coordinate_count=tail_coordinate_count,
        )
    )
    coefficients = {
        coefficient
        for base, effects in projected_rows
        for coefficient in (base, *(effect for _slot, effect in effects))
        if coefficient
    }
    coefficient_rank = _binary_rank(coefficients)
    prepared = gf2_prepare_filtered_rank(projected_rows)
    fixed_rank = prepared.fixed_rank
    residual_dimension = cyclic_dimension - fixed_rank
    if residual_dimension < 0:
        raise RuntimeError(
            "the fixed projected ideal rank exceeds the cyclic trace space"
        )
    residual_row_count = len(prepared.variable_templates)
    evaluated_rank_upper_bound = min(
        coefficient_rank,
        fixed_rank + residual_row_count,
    )
    semisimple_dimension = 2
    lower_bound = (
        semisimple_dimension
        + cyclic_dimension
        - evaluated_rank_upper_bound
    )
    return GF2BipartiteAffineIdealHH0UniversalCertificate(
        arrows=arrows,
        max_degree=max_degree,
        tail_coordinate_count=tail_coordinate_count,
        tail_assignment_count=1 << tail_coordinate_count,
        cyclic_trace_dimension=cyclic_dimension,
        projected_affine_row_count=len(projected_rows),
        projected_affine_coefficient_count=len(coefficients),
        coefficient_span_rank=coefficient_rank,
        fixed_projected_ideal_rank=fixed_rank,
        residual_cyclic_trace_dimension=residual_dimension,
        residual_affine_row_count=residual_row_count,
        evaluated_projected_ideal_rank_upper_bound=(
            evaluated_rank_upper_bound
        ),
        semisimple_quotient_dimension=semisimple_dimension,
        zeroth_hochschild_homology_dimension_lower_bound=lower_bound,
        universally_finite_global_dimension_incompatible=(
            lower_bound > semisimple_dimension
        ),
    )


def gf2_bipartite_affine_ideal_hh0_screen(
    arrows: tuple[int, int],
    row_templates: Iterable[
        tuple[int, Iterable[tuple[int, int]]]
    ],
    tails: Iterable[int],
    *,
    max_degree: int,
    tail_coordinate_count: int,
) -> GF2BipartiteAffineIdealHH0Screen:
    """Project exact affine ideal generators to cyclic words and screen tails."""

    projected_rows, cyclic_dimension = (
        _project_affine_ideal_rows_to_cyclic_traces(
            arrows,
            row_templates,
            max_degree=max_degree,
            tail_coordinate_count=tail_coordinate_count,
        )
    )

    checked_tails = tuple(tails)
    if (
        len(checked_tails) != len(set(checked_tails))
        or any(
            not isinstance(tail, int)
            or isinstance(tail, bool)
            or not 0 <= tail < 1 << tail_coordinate_count
            for tail in checked_tails
        )
    ):
        raise ValueError("tails must be unique in-range binary assignments")
    prepared = gf2_prepare_filtered_rank(projected_rows)
    residual_dimension = cyclic_dimension - prepared.fixed_rank
    if residual_dimension < 0:
        raise RuntimeError(
            "the fixed projected ideal rank exceeds the cyclic trace space"
        )
    compatible = []
    distribution: dict[int, int] = {}
    if checked_tails and not residual_dimension:
        compatible.extend(checked_tails)
        distribution[2] = len(checked_tails)
    else:
        for tail in checked_tails:
            residual_rank = _binary_rank(
                (
                    _evaluate_affine_row(base, effects, tail)
                    for base, effects in prepared.variable_templates
                ),
                stop_at=residual_dimension,
            )
            hh0_dimension = (
                2 + residual_dimension - residual_rank
            )
            distribution[hh0_dimension] = (
                distribution.get(hh0_dimension, 0) + 1
            )
            if hh0_dimension == 2:
                compatible.append(tail)
    return GF2BipartiteAffineIdealHH0Screen(
        arrows=arrows,
        max_degree=max_degree,
        tail_coordinate_count=tail_coordinate_count,
        input_tail_count=len(checked_tails),
        cyclic_trace_dimension=cyclic_dimension,
        projected_affine_row_count=len(projected_rows),
        compatible_tails=tuple(compatible),
        closed_tail_count=len(checked_tails) - len(compatible),
        zeroth_hochschild_homology_dimension_distribution=tuple(
            sorted(distribution.items())
        ),
    )


@lru_cache(maxsize=None)
def _gf2_bipartite_truncated_commutator_generators(
    arrows: tuple[int, int],
    max_degree: int,
) -> tuple[int, ...]:
    offsets, _ambient = _truncated_path_offsets(arrows, max_degree)
    rows: list[int] = []
    for degree in range(2, max_degree + 1):
        for start in (0, 1):
            words = bipartite_words(arrows, start, degree)
            offset, _width = offsets[(degree, start)]
            if degree % 2:
                rows.extend(1 << (offset + index) for index in range(len(words)))
                continue
            rotated_start = 1 - start
            rotated_words = bipartite_words(
                arrows,
                rotated_start,
                degree,
            )
            rotated_index = {
                word: index for index, word in enumerate(rotated_words)
            }
            rotated_offset, _rotated_width = offsets[
                (degree, rotated_start)
            ]
            for index, word in enumerate(words):
                rotation = word[1:] + word[:1]
                rows.append(
                    (1 << (offset + index))
                    ^ (1 << (rotated_offset + rotated_index[rotation]))
                )
    return tuple(rows)


@lru_cache(maxsize=None)
def gf2_bipartite_truncated_commutator_basis(
    arrows: tuple[int, int],
    max_degree: int,
) -> GF2Basis:
    """Return the commutator subspace in the truncated path coordinates.

    Every odd path is a commutator with a vertex idempotent.  For even paths,
    commutators identify a cycle with every cyclic rotation; the one-step
    rotation differences generated here span all such identifications.
    """

    return gf2_canonical_basis(
        _gf2_bipartite_truncated_commutator_generators(
            arrows,
            max_degree,
        )
    )


def _rank_of_restricted_commutators(
    annihilator: GF2Basis,
    *,
    arrows: tuple[int, int],
    max_degree: int,
    ambient: int,
) -> int:
    """Return the rank of commutator equations on an ideal annihilator."""

    columns = [0] * ambient
    for basis_index, vector in enumerate(annihilator):
        remaining = vector
        while remaining:
            low_bit = remaining & -remaining
            columns[low_bit.bit_length() - 1] |= 1 << basis_index
            remaining ^= low_bit

    pivots: dict[int, int] = {}
    target_rank = len(annihilator)
    for commutator in _gf2_bipartite_truncated_commutator_generators(
        arrows,
        max_degree,
    ):
        equation = 0
        remaining = commutator
        while remaining:
            low_bit = remaining & -remaining
            equation ^= columns[low_bit.bit_length() - 1]
            remaining ^= low_bit
        while equation:
            pivot = equation.bit_length() - 1
            old = pivots.get(pivot)
            if old is None:
                pivots[pivot] = equation
                break
            equation ^= old
        if len(pivots) == target_rank:
            break
    return len(pivots)


def gf2_bipartite_truncated_hh0_certificate_from_annihilator(
    arrows: tuple[int, int],
    ideal_annihilator_basis: Iterable[int],
    *,
    max_degree: int,
    expected_quotient_dimension: int | None = None,
) -> GF2BipartiteTruncatedHH0Certificate:
    """Compute ``HH_0`` from the usually small orthogonal ideal complement."""

    _offsets, ambient = _truncated_path_offsets(arrows, max_degree)
    annihilator = gf2_canonical_basis(ideal_annihilator_basis)
    if any(row >= 1 << ambient for row in annihilator):
        raise ValueError(
            "an ideal-annihilator vector lies outside the truncated path space"
        )
    if (
        expected_quotient_dimension is not None
        and (
            not isinstance(expected_quotient_dimension, int)
            or isinstance(expected_quotient_dimension, bool)
            or expected_quotient_dimension < 0
        )
    ):
        raise ValueError(
            "expected_quotient_dimension must be a nonnegative integer"
        )

    restricted_rank = _rank_of_restricted_commutators(
        annihilator,
        arrows=arrows,
        max_degree=max_degree,
        ambient=ambient,
    )
    commutator_orthogonal_intersection_dimension = (
        len(annihilator) - restricted_rank
    )
    combined_dimension = (
        ambient - commutator_orthogonal_intersection_dimension
    )
    ideal_dimension = ambient - len(annihilator)
    quotient_dimension = 2 + sum(arrows) + len(annihilator)
    matches_expected = (
        expected_quotient_dimension is None
        or quotient_dimension == expected_quotient_dimension
    )
    semisimple_dimension = 2
    hh0_dimension = (
        semisimple_dimension
        + commutator_orthogonal_intersection_dimension
    )
    return GF2BipartiteTruncatedHH0Certificate(
        arrows=arrows,
        max_degree=max_degree,
        ambient_path_dimension=ambient,
        ideal_dimension=ideal_dimension,
        commutator_dimension=len(
            gf2_bipartite_truncated_commutator_basis(arrows, max_degree)
        ),
        ideal_plus_commutator_dimension=combined_dimension,
        quotient_dimension=quotient_dimension,
        expected_quotient_dimension=expected_quotient_dimension,
        matches_expected_quotient_dimension=matches_expected,
        semisimple_quotient_dimension=semisimple_dimension,
        zeroth_hochschild_homology_dimension=hh0_dimension,
        finite_global_dimension_compatible=(
            hh0_dimension == semisimple_dimension
        ),
    )


def gf2_bipartite_truncated_hh0_certificate(
    arrows: tuple[int, int],
    ideal_basis: Iterable[int],
    *,
    max_degree: int,
    expected_quotient_dimension: int | None = None,
) -> GF2BipartiteTruncatedHH0Certificate:
    """Compute ``dim A/[A,A]`` from an exact truncated ideal basis.

    The quotient is understood to have radical zero in degree
    ``max_degree + 1``.  The ideal basis therefore needs only its coordinates
    in degrees ``2`` through ``max_degree``.
    """

    _offsets, ambient = _truncated_path_offsets(arrows, max_degree)
    ideal = gf2_canonical_basis(ideal_basis)
    if any(row >= 1 << ambient for row in ideal):
        raise ValueError("an ideal vector lies outside the truncated path space")
    if (
        expected_quotient_dimension is not None
        and (
            not isinstance(expected_quotient_dimension, int)
            or isinstance(expected_quotient_dimension, bool)
            or expected_quotient_dimension < 0
        )
    ):
        raise ValueError(
            "expected_quotient_dimension must be a nonnegative integer"
        )

    return gf2_bipartite_truncated_hh0_certificate_from_annihilator(
        arrows,
        gf2_nullspace(ideal, ambient),
        max_degree=max_degree,
        expected_quotient_dimension=expected_quotient_dimension,
    )
