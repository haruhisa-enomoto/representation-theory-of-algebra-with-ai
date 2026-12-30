"""Terminal projective-socle capacities for rank-two resolutions."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, Sequence

from .betti import repository_cartan_from_bipartite_layers
from .gldim_four import (
    bipartite_projective_loewy_lengths,
    opposite_bipartite_layers,
)


DimensionPair = tuple[int, int]


def _checked_layers(
    layers: Sequence[Sequence[int]],
) -> tuple[DimensionPair, ...]:
    checked = []
    for degree, layer in enumerate(layers, start=1):
        if len(layer) != 2:
            raise ValueError(f"degree-{degree} layer must have two entries")
        pair = tuple(layer)
        if any(not isinstance(value, int) or isinstance(value, bool) for value in pair):
            raise TypeError("layer entries must be integers")
        if any(value < 0 for value in pair):
            raise ValueError("layer entries must be nonnegative")
        checked.append(pair)
    if not checked:
        raise ValueError("at least the arrow layer is required")
    return tuple(checked)  # type: ignore[return-value]


@dataclass(frozen=True)
class RankTwoTerminalSocleCapacitySide:
    """One module-side capacity for a terminal projective injection."""

    module_side: Literal["left", "right"]
    profile_orientation: Literal["source-indexed", "opposite"]
    projective_loewy_lengths: DimensionPair
    long_projective: int
    short_projective: int
    deepest_radical_degree: int
    deepest_top_vertex: int
    deepest_top_multiplicity: int
    outgoing_arrow_count: int
    short_projective_component_dimension: int
    filtered_target_layers: tuple[tuple[int, int], ...]
    filtered_arrow_rank_lower_bound: int
    short_projective_socle_upper_bound: int

    @property
    def applicable(self) -> bool:
        """Return whether the filtered arrow bound has a nonempty arrow family."""

        return self.outgoing_arrow_count > 0

    @property
    def profile_compatible(self) -> bool:
        """Return whether the profile leaves nonnegative socle capacity."""

        return not self.applicable or self.short_projective_socle_upper_bound >= 0

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact capacity certificate."""

        return {
            "module_side": self.module_side,
            "profile_orientation": self.profile_orientation,
            "projective_loewy_lengths": list(self.projective_loewy_lengths),
            "long_projective": self.long_projective,
            "short_projective": self.short_projective,
            "deepest_radical_degree": self.deepest_radical_degree,
            "deepest_top_vertex": self.deepest_top_vertex,
            "deepest_top_multiplicity": (self.deepest_top_multiplicity),
            "outgoing_arrow_count": self.outgoing_arrow_count,
            "short_projective_component_dimension": (
                self.short_projective_component_dimension
            ),
            "filtered_target_layers": [
                list(row) for row in self.filtered_target_layers
            ],
            "filtered_arrow_rank_lower_bound": (self.filtered_arrow_rank_lower_bound),
            "short_projective_socle_upper_bound": (
                self.short_projective_socle_upper_bound
            ),
            "terminal_inequality": (
                "predecessor_long_betti * deepest_top_multiplicity <= "
                "terminal_short_betti * "
                "short_projective_socle_upper_bound"
            ),
            "applicable": self.applicable,
            "profile_compatible": self.profile_compatible,
        }


@dataclass(frozen=True)
class RankTwoTerminalSocleCapacityCertificate:
    """Terminal top-layer capacities on both module sides."""

    sides: tuple[
        RankTwoTerminalSocleCapacitySide,
        RankTwoTerminalSocleCapacitySide,
    ]

    def side(
        self,
        module_side: Literal["left", "right"],
    ) -> RankTwoTerminalSocleCapacitySide:
        """Return the uniquely indexed module-side capacity."""

        if module_side not in {"left", "right"}:
            raise ValueError("module_side must be 'left' or 'right'")
        return next(row for row in self.sides if row.module_side == module_side)

    @property
    def closes_profile(self) -> bool:
        """Return whether a filtered projective-socle bound is negative."""

        return any(not row.profile_compatible for row in self.sides)

    def to_dict(self) -> dict[str, object]:
        """Return both exact side capacities."""

        return {
            "applicability": (
                "rank-two terminal injection in a minimal resolution; "
                "the terminal degree must be at least two"
            ),
            "profile_convention": {
                "source_indexed_layers": "right projectives",
                "opposite_profile": "left projectives",
            },
            "sides": [row.to_dict() for row in self.sides],
            "closes_profile": self.closes_profile,
        }


def _terminal_socle_capacity_side(
    layers: tuple[DimensionPair, ...],
    *,
    module_side: Literal["left", "right"],
    profile_orientation: Literal["source-indexed", "opposite"],
) -> RankTwoTerminalSocleCapacitySide:
    lengths = bipartite_projective_loewy_lengths(layers)
    if lengths[0] == lengths[1]:
        raise ValueError("projective Loewy lengths must be distinct")
    long_projective = 0 if lengths[0] > lengths[1] else 1
    short_projective = 1 - long_projective
    deepest_degree = lengths[long_projective] - 1
    top_vertex = (long_projective + deepest_degree) % 2
    top_multiplicity = layers[deepest_degree - 1][long_projective]
    if top_multiplicity <= 0:
        raise RuntimeError("the longest projective has an empty deepest layer")

    other_vertex = 1 - top_vertex
    arrow_count = layers[0][top_vertex]
    target_layers = tuple(
        (degree, layer[short_projective])
        for degree, layer in enumerate(layers, start=1)
        if (
            (short_projective + degree) % 2 == other_vertex
            and layer[short_projective] > 0
        )
    )
    rank_lower = (
        sum(
            (dimension + arrow_count - 1) // arrow_count
            for _degree, dimension in target_layers
        )
        if arrow_count > 0
        else 0
    )
    cartan = repository_cartan_from_bipartite_layers(layers)
    component_dimension = cartan[top_vertex][short_projective]
    return RankTwoTerminalSocleCapacitySide(
        module_side=module_side,
        profile_orientation=profile_orientation,
        projective_loewy_lengths=lengths,
        long_projective=long_projective,
        short_projective=short_projective,
        deepest_radical_degree=deepest_degree,
        deepest_top_vertex=top_vertex,
        deepest_top_multiplicity=top_multiplicity,
        outgoing_arrow_count=arrow_count,
        short_projective_component_dimension=component_dimension,
        filtered_target_layers=target_layers,
        filtered_arrow_rank_lower_bound=rank_lower,
        short_projective_socle_upper_bound=(component_dimension - rank_lower),
    )


def rank_two_terminal_socle_capacity_certificate(
    layers: Sequence[Sequence[int]],
) -> RankTwoTerminalSocleCapacityCertificate:
    """Return profile-only terminal projective-socle capacities.

    Suppose a minimal resolution on one side has a terminal segment

    ``0 -> P_l^m -> P_l^a + P_t^x -> ...``,

    where ``P_l`` is the shorter and ``P_t`` the longer projective.  The
    deepest radical layer of ``P_t^x`` lies inside ``soc(P_l^m)``.  For its
    simple support ``j`` this gives

    ``x [J^(L-1)P_t:S_j] <= m [soc(P_l):S_j]``.

    The returned filtered arrow ranks bound the socle multiplicity using
    only the prescribed radical layers.  A zero outgoing-arrow count is
    recorded as inapplicable rather than divided through.
    """

    checked = _checked_layers(layers)
    opposite = opposite_bipartite_layers(checked)
    return RankTwoTerminalSocleCapacityCertificate(
        sides=(
            _terminal_socle_capacity_side(
                checked,
                module_side="right",
                profile_orientation="source-indexed",
            ),
            _terminal_socle_capacity_side(
                opposite,
                module_side="left",
                profile_orientation="opposite",
            ),
        )
    )
