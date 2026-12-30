"""All-degree projective-socle capacities for rank-two syzygies."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, Sequence

from .betti import repository_cartan_from_bipartite_layers
from .gldim_four import opposite_bipartite_layers


DimensionPair = tuple[int, int]
ModuleSide = Literal["left", "right"]


def _checked_layers(
    layers: Sequence[Sequence[int]],
) -> tuple[DimensionPair, ...]:
    checked = []
    for degree, layer in enumerate(layers, start=1):
        if len(layer) != 2:
            raise ValueError(f"degree-{degree} layer must have two entries")
        pair = tuple(layer)
        if any(
            not isinstance(value, int) or isinstance(value, bool)
            for value in pair
        ):
            raise TypeError("layer entries must be integers")
        if any(value < 0 for value in pair):
            raise ValueError("layer entries must be nonnegative")
        checked.append(pair)
    if not checked:
        raise ValueError("at least the arrow layer is required")
    return tuple(checked)  # type: ignore[return-value]


@dataclass(frozen=True)
class RankTwoProjectiveSocleCapacityBlock:
    """One component bound for the socle of an indecomposable projective."""

    module_side: ModuleSide
    socle_vertex: int
    projective_source: int
    outgoing_arrow_count: int
    projective_component_dimension: int
    arrow_target_filtration_dimensions: tuple[tuple[int, int], ...]
    forced_arrow_rank_lower_bound: int
    socle_dimension_upper_bound: int

    @property
    def profile_compatible(self) -> bool:
        """Return whether the computed socle capacity is nonnegative."""

        return self.socle_dimension_upper_bound >= 0

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact capacity block."""

        return {
            "module_side": self.module_side,
            "socle_vertex": self.socle_vertex,
            "projective_source": self.projective_source,
            "outgoing_arrow_count": self.outgoing_arrow_count,
            "projective_component_dimension": (
                self.projective_component_dimension
            ),
            "arrow_target_filtration_dimensions": [
                list(row) for row in self.arrow_target_filtration_dimensions
            ],
            "forced_arrow_rank_lower_bound": (
                self.forced_arrow_rank_lower_bound
            ),
            "socle_dimension_upper_bound": (
                self.socle_dimension_upper_bound
            ),
            "profile_compatible": self.profile_compatible,
        }


@dataclass(frozen=True)
class RankTwoSyzygySocleIncidenceCertificate:
    """Projective-socle capacity matrices on both module sides."""

    blocks: tuple[RankTwoProjectiveSocleCapacityBlock, ...]

    def capacity_matrix(
        self,
        module_side: ModuleSide,
    ) -> tuple[DimensionPair, DimensionPair]:
        """Return rows by socle vertex and columns by projective source."""

        if module_side not in {"left", "right"}:
            raise ValueError("module_side must be 'left' or 'right'")
        return tuple(
            tuple(
                next(
                    block.socle_dimension_upper_bound
                    for block in self.blocks
                    if (
                        block.module_side == module_side
                        and block.socle_vertex == vertex
                        and block.projective_source == source
                    )
                )
                for source in (0, 1)
            )
            for vertex in (0, 1)
        )  # type: ignore[return-value]

    def outgoing_arrow_counts(
        self,
        module_side: ModuleSide,
    ) -> DimensionPair:
        """Return the two outgoing-arrow counts on one module side."""

        if module_side not in {"left", "right"}:
            raise ValueError("module_side must be 'left' or 'right'")
        return tuple(
            next(
                block.outgoing_arrow_count
                for block in self.blocks
                if (
                    block.module_side == module_side
                    and block.socle_vertex == vertex
                )
            )
            for vertex in (0, 1)
        )  # type: ignore[return-value]

    @property
    def closes_profile(self) -> bool:
        """Return whether a projective socle capacity is negative."""

        return any(not block.profile_compatible for block in self.blocks)

    def to_dict(self) -> dict[str, object]:
        """Return both exact side capacities and the incidence inequality."""

        return {
            "applicability": (
                "loopless split-basic rank-two algebra; each module side "
                "is computed independently"
            ),
            "inequality": (
                "x_l(j)-a_j*x_(l+1)(1-j) <= dim(soc K)e_j <= "
                "sum_i sigma_(j,i)*b_i for K inside sum_i P_i^b_i"
            ),
            "right_capacity_matrix": [
                list(row) for row in self.capacity_matrix("right")
            ],
            "left_capacity_matrix": [
                list(row) for row in self.capacity_matrix("left")
            ],
            "right_outgoing_arrow_counts": list(
                self.outgoing_arrow_counts("right")
            ),
            "left_outgoing_arrow_counts": list(
                self.outgoing_arrow_counts("left")
            ),
            "blocks": [block.to_dict() for block in self.blocks],
            "closes_profile": self.closes_profile,
        }


def _side_projective_socle_blocks(
    layers: tuple[DimensionPair, ...],
    *,
    module_side: ModuleSide,
) -> tuple[RankTwoProjectiveSocleCapacityBlock, ...]:
    cartan = repository_cartan_from_bipartite_layers(layers)
    arrow_counts = layers[0]
    blocks = []
    for vertex in (0, 1):
        other = 1 - vertex
        arrow_count = arrow_counts[vertex]
        for source in (0, 1):
            targets = tuple(
                (degree, layer[source])
                for degree, layer in enumerate(layers, start=1)
                if (
                    (source + degree) % 2 == other
                    and layer[source] > 0
                )
            )
            rank_lower = (
                sum(
                    (dimension + arrow_count - 1) // arrow_count
                    for _degree, dimension in targets
                )
                if arrow_count
                else 0
            )
            component_dimension = cartan[vertex][source]
            blocks.append(
                RankTwoProjectiveSocleCapacityBlock(
                    module_side=module_side,
                    socle_vertex=vertex,
                    projective_source=source,
                    outgoing_arrow_count=arrow_count,
                    projective_component_dimension=component_dimension,
                    arrow_target_filtration_dimensions=targets,
                    forced_arrow_rank_lower_bound=rank_lower,
                    socle_dimension_upper_bound=(
                        component_dimension - rank_lower
                    ),
                )
            )
    return tuple(blocks)


def rank_two_syzygy_socle_incidence_certificate(
    layers: Sequence[Sequence[int]],
) -> RankTwoSyzygySocleIncidenceCertificate:
    """Return profile-only syzygy-socle incidence capacities.

    For ``K <= direct_sum_i P_i^b_i`` on either module side, put
    ``x_l(j)=dim(rad^l K)e_j`` and let ``a_j`` be the number of arrows from
    ``j`` to the other vertex. The returned matrix ``sigma`` certifies

    ``x_l(j)-a_j*x_(l+1)(1-j) <= dim(soc K)e_j
       <= sum_i sigma[j][i]*b_i``.

    No determinant, coefficient-field, or finite-global-dimension hypothesis
    is needed.
    """

    checked = _checked_layers(layers)
    return RankTwoSyzygySocleIncidenceCertificate(
        blocks=(
            *_side_projective_socle_blocks(
                checked,
                module_side="right",
            ),
            *_side_projective_socle_blocks(
                opposite_bipartite_layers(checked),
                module_side="left",
            ),
        )
    )
