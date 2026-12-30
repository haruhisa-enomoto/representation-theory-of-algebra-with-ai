"""Typed owner-facing scope and internal resource policy for a Cartan hunt."""

from __future__ import annotations

import math
from dataclasses import asdict, dataclass


LEGACY_PRESENTATION_SCHEMA = "cartan-campaign-presentation-qpa-v1"
PREVIOUS_PRESENTATION_SCHEMA = "cartan-campaign-presentation-qpa-v2"
PRIOR_PRESENTATION_SCHEMA = "cartan-campaign-presentation-qpa-v3"
PRETAIL_PRESENTATION_SCHEMA = "cartan-campaign-presentation-qpa-v4"
PREFIX_PRESENTATION_SCHEMA = "cartan-campaign-presentation-qpa-v5"
HH0_PRESENTATION_SCHEMA = "cartan-campaign-presentation-qpa-v6"
QUADRATIC_HH0_PRESENTATION_SCHEMA = "cartan-campaign-presentation-qpa-v7"
QUARTIC_HH0_PRESENTATION_SCHEMA = "cartan-campaign-presentation-qpa-v8"
TRANSVERSE_QUADRATIC_PRESENTATION_SCHEMA = "cartan-campaign-presentation-qpa-v9"
GAUGE_TRANSITIVITY_PRESENTATION_SCHEMA = "cartan-campaign-presentation-qpa-v10"
PRESENTATION_SCHEMA = "cartan-campaign-presentation-qpa-v19"
PRESENTATION_SCHEMAS = frozenset(
    {
        LEGACY_PRESENTATION_SCHEMA,
        PREVIOUS_PRESENTATION_SCHEMA,
        PRIOR_PRESENTATION_SCHEMA,
        PRETAIL_PRESENTATION_SCHEMA,
        PREFIX_PRESENTATION_SCHEMA,
        HH0_PRESENTATION_SCHEMA,
        QUADRATIC_HH0_PRESENTATION_SCHEMA,
        QUARTIC_HH0_PRESENTATION_SCHEMA,
        TRANSVERSE_QUADRATIC_PRESENTATION_SCHEMA,
        GAUGE_TRANSITIVITY_PRESENTATION_SCHEMA,
        PRESENTATION_SCHEMA,
    }
)


@dataclass(frozen=True)
class CampaignRequest:
    """One exact finite mathematical search envelope."""

    min_dimension: int
    max_dimension: int
    global_dimension_bound: int
    field: str = "GF(2)"
    simple_count: int = 2
    split_basic: bool = True
    determinant: int = -1

    def __post_init__(self) -> None:
        if self.field != "GF(2)":
            raise ValueError("the current autonomous campaign supports GF(2) only")
        if self.simple_count != 2:
            raise ValueError("the current autonomous campaign supports two simples")
        if self.split_basic is not True:
            raise ValueError(
                "the current autonomous campaign supports split-basic algebras"
            )
        if self.determinant != -1:
            raise ValueError("the Cartan counterexample search requires determinant -1")
        if self.min_dimension < 2:
            raise ValueError("a two-simple basic algebra has dimension at least two")
        if self.max_dimension < self.min_dimension:
            raise ValueError("max_dimension must be at least min_dimension")
        if self.global_dimension_bound < 0:
            raise ValueError("global_dimension_bound must be nonnegative")

    @classmethod
    def exact_dimension(
        cls,
        dimension: int,
        global_dimension_bound: int,
    ) -> CampaignRequest:
        return cls(
            min_dimension=dimension,
            max_dimension=dimension,
            global_dimension_bound=global_dimension_bound,
        )

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


@dataclass(frozen=True)
class CampaignLimits:
    """Optional coverage guards and one completion-safe optimization budget."""

    profiles_per_state: int | None = None
    seconds_per_state: float | None = None
    homogeneous_extensions_per_stage: int | None = None
    homogeneous_orbits_per_profile: int | None = None
    target_aware_graph_rank_tests_per_stage: int | None = None
    tail_assignments_per_orbit: int | None = None
    census_tail_evaluations_per_orbit: int | None = None
    flat_ideal_classes_per_profile: int | None = None
    filtered_action_steps_per_profile: int = 2_000_000
    qpa_representatives_per_profile: int | None = None

    def __post_init__(self) -> None:
        optional_integer_fields = (
            self.profiles_per_state,
            self.homogeneous_extensions_per_stage,
            self.homogeneous_orbits_per_profile,
            self.target_aware_graph_rank_tests_per_stage,
            self.tail_assignments_per_orbit,
            self.census_tail_evaluations_per_orbit,
            self.flat_ideal_classes_per_profile,
            self.qpa_representatives_per_profile,
        )
        if any(
            value is not None
            and (not isinstance(value, int) or isinstance(value, bool) or value <= 0)
            for value in optional_integer_fields
        ):
            raise ValueError("campaign count limits must be positive integers or None")
        if (
            not isinstance(self.filtered_action_steps_per_profile, int)
            or isinstance(self.filtered_action_steps_per_profile, bool)
            or self.filtered_action_steps_per_profile <= 0
        ):
            raise ValueError(
                "filtered_action_steps_per_profile must be a positive integer"
            )
        if self.seconds_per_state is not None and (
            not isinstance(self.seconds_per_state, (int, float))
            or isinstance(self.seconds_per_state, bool)
            or not math.isfinite(self.seconds_per_state)
            or self.seconds_per_state <= 0
        ):
            raise ValueError(
                "seconds_per_state must be a positive finite number or None"
            )

    @property
    def has_coverage_caps(self) -> bool:
        """Whether any guard can leave the requested finite cover incomplete."""

        return any(
            value is not None
            for value in (
                self.profiles_per_state,
                self.seconds_per_state,
                self.homogeneous_extensions_per_stage,
                self.homogeneous_orbits_per_profile,
                self.target_aware_graph_rank_tests_per_stage,
                self.tail_assignments_per_orbit,
                self.census_tail_evaluations_per_orbit,
                self.flat_ideal_classes_per_profile,
                self.qpa_representatives_per_profile,
            )
        )

    def to_dict(self) -> dict[str, object]:
        return asdict(self)
