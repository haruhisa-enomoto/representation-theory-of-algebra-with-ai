"""Profile-level second-syzygy screens for a unique outgoing arrow."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, Mapping, Sequence

from .gldim_four import opposite_bipartite_layers


DimensionPair = tuple[int, int]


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
class UniqueArrowSecondSyzygyPiece:
    """One nonzero associated-graded piece of the strict kernel."""

    filtration_degree: int
    vertex: int
    dimension: int

    def to_dict(self) -> dict[str, int]:
        return {
            "filtration_degree": self.filtration_degree,
            "vertex": self.vertex,
            "dimension": self.dimension,
        }


@dataclass(frozen=True)
class UniqueArrowSecondSyzygyCertificate:
    """A profile-universal simple summand in a second syzygy."""

    module_side: Literal["left", "right"]
    simple_vertex: int
    other_vertex: int
    second_syzygy_pieces: tuple[UniqueArrowSecondSyzygyPiece, ...]
    other_component_first_degree: int | None
    other_component_dimension: int
    source_top_window_dimension: int
    top_socle_surplus: int

    def to_dict(self) -> dict[str, object]:
        return {
            "module_side": self.module_side,
            "simple_vertex": self.simple_vertex,
            "other_vertex": self.other_vertex,
            "second_syzygy_pieces": [
                piece.to_dict() for piece in self.second_syzygy_pieces
            ],
            "other_component_first_degree": (
                self.other_component_first_degree
            ),
            "other_component_dimension": self.other_component_dimension,
            "source_top_window_dimension": (
                self.source_top_window_dimension
            ),
            "top_socle_surplus": self.top_socle_surplus,
        }


@dataclass(frozen=True)
class RankTwoFilteredRankCertificate:
    """A top-socle split forced by filtered ranks of both arrow maps."""

    module_side: Literal["left", "right"]
    simple_vertex: int
    other_vertex: int
    outgoing_arrow_count: int
    reverse_arrow_count: int
    second_syzygy_pieces: tuple[UniqueArrowSecondSyzygyPiece, ...]
    source_component_dimension: int
    other_component_dimension: int
    source_to_other_rank_capacity: int
    other_to_source_rank_capacity: int
    source_socle_dimension_floor: int
    source_radical_dimension_ceiling: int
    top_socle_surplus: int

    def to_dict(self) -> dict[str, object]:
        return {
            "module_side": self.module_side,
            "simple_vertex": self.simple_vertex,
            "other_vertex": self.other_vertex,
            "outgoing_arrow_count": self.outgoing_arrow_count,
            "reverse_arrow_count": self.reverse_arrow_count,
            "second_syzygy_pieces": [
                piece.to_dict() for piece in self.second_syzygy_pieces
            ],
            "source_component_dimension": self.source_component_dimension,
            "other_component_dimension": self.other_component_dimension,
            "source_to_other_rank_capacity": (
                self.source_to_other_rank_capacity
            ),
            "other_to_source_rank_capacity": (
                self.other_to_source_rank_capacity
            ),
            "source_socle_dimension_floor": (
                self.source_socle_dimension_floor
            ),
            "source_radical_dimension_ceiling": (
                self.source_radical_dimension_ceiling
            ),
            "top_socle_surplus": self.top_socle_surplus,
        }


@dataclass(frozen=True)
class RankTwoSecondSyzygyTopFloor:
    """Filtered-rank lower bounds on the top of one second syzygy."""

    module_side: Literal["left", "right"]
    simple_vertex: int
    other_vertex: int
    second_syzygy_pieces: tuple[UniqueArrowSecondSyzygyPiece, ...]
    component_dimensions: DimensionPair
    radical_dimension_ceilings: DimensionPair
    top_dimension_floors: DimensionPair

    def to_dict(self) -> dict[str, object]:
        return {
            "module_side": self.module_side,
            "simple_vertex": self.simple_vertex,
            "other_vertex": self.other_vertex,
            "second_syzygy_pieces": [
                piece.to_dict() for piece in self.second_syzygy_pieces
            ],
            "component_dimensions": list(self.component_dimensions),
            "radical_dimension_ceilings": list(
                self.radical_dimension_ceilings
            ),
            "top_dimension_floors": list(self.top_dimension_floors),
        }


@dataclass(frozen=True)
class RankTwoSecondSyzygyBettiCapacityBlock:
    """One Betti upper bound from outgoing-arrow rank."""

    module_side: Literal["left", "right"]
    syzygy_simple: int
    summand_simple: int
    outgoing_arrow_count: int
    second_syzygy_pieces: tuple[UniqueArrowSecondSyzygyPiece, ...]
    component_filtration_dimensions: tuple[tuple[int, int], ...]
    arrow_target_filtration_dimensions: tuple[tuple[int, int], ...]
    component_dimension: int
    strict_arrow_rank_capacity: int

    @property
    def nontrivial(self) -> bool:
        return self.strict_arrow_rank_capacity < self.component_dimension

    def to_dict(self) -> dict[str, object]:
        return {
            "module_side": self.module_side,
            "syzygy_simple": self.syzygy_simple,
            "summand_simple": self.summand_simple,
            "outgoing_arrow_count": self.outgoing_arrow_count,
            "second_syzygy_pieces": [
                piece.to_dict() for piece in self.second_syzygy_pieces
            ],
            "component_filtration_dimensions": [
                list(row) for row in self.component_filtration_dimensions
            ],
            "arrow_target_filtration_dimensions": [
                list(row)
                for row in self.arrow_target_filtration_dimensions
            ],
            "component_dimension": self.component_dimension,
            "strict_arrow_rank_capacity": (
                self.strict_arrow_rank_capacity
            ),
            "finite_global_dimension_consequence": (
                "beta_2(syzygy_simple,summand_simple) is at most "
                "strict_arrow_rank_capacity under finite global "
                "dimension in rank two"
            ),
            "nontrivial": self.nontrivial,
        }


@dataclass(frozen=True)
class RankTwoSecondSyzygyBettiCapacityCertificate:
    """All same-side degree-two Betti capacities for one rank-two profile."""

    blocks: tuple[RankTwoSecondSyzygyBettiCapacityBlock, ...]

    def block(
        self,
        module_side: Literal["left", "right"],
        syzygy_simple: int,
        summand_simple: int,
    ) -> RankTwoSecondSyzygyBettiCapacityBlock:
        if module_side not in {"left", "right"}:
            raise ValueError("module_side must be 'left' or 'right'")
        if syzygy_simple not in (0, 1):
            raise ValueError("syzygy_simple must be zero or one")
        if summand_simple not in (0, 1):
            raise ValueError("summand_simple must be zero or one")
        return next(
            block
            for block in self.blocks
            if (
                block.module_side == module_side
                and block.syzygy_simple == syzygy_simple
                and block.summand_simple == summand_simple
            )
        )

    def to_dict(self) -> dict[str, object]:
        return {
            "applicability": (
                "rank-two finite-global-dimension necessary condition; "
                "each module side is independent"
            ),
            "all_component_bounds": (
                "beta_2(s,j)<=kappa(s,j) for every s,j on both module sides"
            ),
            "blocks": [block.to_dict() for block in self.blocks],
        }


@dataclass(frozen=True)
class RankTwoSecondSyzygyRadicalLandingBlock:
    """One coupled top bound from arrows landing in the target radical."""

    module_side: Literal["left", "right"]
    syzygy_simple: int
    excluded_summand_simple: int
    other_vertex: int
    outgoing_arrow_count: int
    second_syzygy_pieces: tuple[UniqueArrowSecondSyzygyPiece, ...]
    component_dimensions: DimensionPair
    coupled_upper_constant: int

    @property
    def excluded_component_dimension(self) -> int:
        """Dimension at the vertex of the prohibited simple summand."""

        return self.component_dimensions[self.excluded_summand_simple]

    @property
    def other_component_dimension(self) -> int:
        """Dimension of the component in which all arrow images land."""

        return self.component_dimensions[self.other_vertex]

    @property
    def nontrivial(self) -> bool:
        """Whether the inequality can improve componentwise top bounds."""

        return self.excluded_component_dimension > 0

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate block."""

        return {
            "module_side": self.module_side,
            "syzygy_simple": self.syzygy_simple,
            "excluded_summand_simple": self.excluded_summand_simple,
            "other_vertex": self.other_vertex,
            "outgoing_arrow_count": self.outgoing_arrow_count,
            "second_syzygy_pieces": [
                piece.to_dict() for piece in self.second_syzygy_pieces
            ],
            "component_dimensions": list(self.component_dimensions),
            "excluded_component_dimension": (
                self.excluded_component_dimension
            ),
            "other_component_dimension": self.other_component_dimension,
            "coupled_upper_constant": self.coupled_upper_constant,
            "absence_consequence": (
                "beta_2(s,j) + arrows(j->1-j) beta_2(s,1-j) "
                "<= arrows(j->1-j) dim Omega^2(S_s)e_(1-j)"
            ),
            "nontrivial": self.nontrivial,
        }


@dataclass(frozen=True)
class RankTwoSecondSyzygyRadicalLandingCertificate:
    """All same-side radical-landing constraints for one rank-two profile."""

    blocks: tuple[RankTwoSecondSyzygyRadicalLandingBlock, ...]

    def block(
        self,
        module_side: Literal["left", "right"],
        syzygy_simple: int,
        excluded_summand_simple: int,
    ) -> RankTwoSecondSyzygyRadicalLandingBlock:
        """Return the uniquely indexed coupled capacity block."""

        if module_side not in {"left", "right"}:
            raise ValueError("module_side must be 'left' or 'right'")
        if syzygy_simple not in (0, 1):
            raise ValueError("syzygy_simple must be zero or one")
        if excluded_summand_simple not in (0, 1):
            raise ValueError(
                "excluded_summand_simple must be zero or one"
            )
        return next(
            block
            for block in self.blocks
            if (
                block.module_side == module_side
                and block.syzygy_simple == syzygy_simple
                and block.excluded_summand_simple
                == excluded_summand_simple
            )
        )

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate."""

        return {
            "applicability": (
                "rank-two finite-global-dimension necessary condition; "
                "each module side is independent"
            ),
            "all_component_bounds": (
                "apply the coupled radical-landing inequality for every "
                "(s,j) on both module sides"
            ),
            "blocks": [block.to_dict() for block in self.blocks],
        }


@dataclass(frozen=True)
class RankTwoProjectiveRadicalTransitionBlock:
    """One filtered arrow-rank bound on a projective radical."""

    module_side: Literal["left", "right"]
    next_syzygy_vertex: int
    projective_source: int
    outgoing_arrow_count: int
    domain_filtration_dimensions: tuple[tuple[int, int], ...]
    arrow_target_filtration_dimensions: tuple[tuple[int, int], ...]
    cut_capacities: tuple[tuple[int, int], ...]
    strict_arrow_rank_capacity: int

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact capacity block."""

        return {
            "module_side": self.module_side,
            "next_syzygy_vertex": self.next_syzygy_vertex,
            "projective_source": self.projective_source,
            "outgoing_arrow_count": self.outgoing_arrow_count,
            "domain_filtration_dimensions": [
                list(row) for row in self.domain_filtration_dimensions
            ],
            "arrow_target_filtration_dimensions": [
                list(row)
                for row in self.arrow_target_filtration_dimensions
            ],
            "cut_capacities": [
                list(row) for row in self.cut_capacities
            ],
            "strict_arrow_rank_capacity": (
                self.strict_arrow_rank_capacity
            ),
        }


@dataclass(frozen=True)
class RankTwoProjectiveRadicalTransitionCertificate:
    """Higher-syzygy transition matrices on both module sides."""

    blocks: tuple[RankTwoProjectiveRadicalTransitionBlock, ...]

    def capacity_matrix(
        self,
        module_side: Literal["left", "right"],
    ) -> tuple[DimensionPair, DimensionPair]:
        """Return rows indexed by next top and columns by projective source."""

        if module_side not in {"left", "right"}:
            raise ValueError("module_side must be 'left' or 'right'")
        return tuple(
            tuple(
                next(
                    block.strict_arrow_rank_capacity
                    for block in self.blocks
                    if (
                        block.module_side == module_side
                        and block.next_syzygy_vertex == vertex
                        and block.projective_source == source
                    )
                )
                for source in (0, 1)
            )
            for vertex in (0, 1)
        )  # type: ignore[return-value]

    def to_dict(self) -> dict[str, object]:
        """Return both exact transition matrices and their cut data."""

        return {
            "applicability": (
                "rank-two finite-global-dimension necessary condition"
            ),
            "transition": "beta_(n+1)<=kappa beta_n for every n>=1",
            "right_capacity_matrix": [
                list(row) for row in self.capacity_matrix("right")
            ],
            "left_capacity_matrix": [
                list(row) for row in self.capacity_matrix("left")
            ],
            "blocks": [block.to_dict() for block in self.blocks],
        }


def _strict_kernel_pieces(
    layers: tuple[DimensionPair, ...],
    *,
    source: int,
) -> tuple[UniqueArrowSecondSyzygyPiece, ...]:
    other = 1 - source
    outgoing_arrow_count = layers[0][source]
    h = ((1, 1),) + layers + ((0, 0),)
    pieces = []
    for degree in range(len(layers) + 1):
        dimension = (
            outgoing_arrow_count * h[degree][other]
            - h[degree + 1][source]
        )
        if dimension < 0:
            raise ValueError(
                "rank-two strict-kernel recurrence is negative at "
                f"degree {degree} for source {source}"
            )
        if dimension:
            pieces.append(
                UniqueArrowSecondSyzygyPiece(
                    filtration_degree=degree,
                    vertex=(other + degree) % 2,
                    dimension=dimension,
                )
            )
    return tuple(pieces)


def _side_certificates(
    layers: tuple[DimensionPair, ...],
    *,
    module_side: Literal["left", "right"],
) -> tuple[UniqueArrowSecondSyzygyCertificate, ...]:
    arrow_counts = layers[0]
    certificates = []
    for source in (0, 1):
        if arrow_counts[source] != 1:
            continue
        other = 1 - source
        pieces = _strict_kernel_pieces(layers, source=source)

        source_pieces = tuple(
            piece for piece in pieces if piece.vertex == source
        )
        other_pieces = tuple(
            piece for piece in pieces if piece.vertex == other
        )
        other_dimension = sum(piece.dimension for piece in other_pieces)
        first_other_degree = (
            min(piece.filtration_degree for piece in other_pieces)
            if other_pieces
            else None
        )
        if first_other_degree is None:
            top_window_dimension = sum(
                piece.dimension for piece in source_pieces
            )
        else:
            top_window_dimension = sum(
                piece.dimension
                for piece in source_pieces
                if piece.filtration_degree <= first_other_degree
            )
        surplus = top_window_dimension - other_dimension
        if surplus <= 0:
            continue
        certificates.append(
            UniqueArrowSecondSyzygyCertificate(
                module_side=module_side,
                simple_vertex=source,
                other_vertex=other,
                second_syzygy_pieces=tuple(pieces),
                other_component_first_degree=first_other_degree,
                other_component_dimension=other_dimension,
                source_top_window_dimension=top_window_dimension,
                top_socle_surplus=surplus,
            )
        )
    return tuple(certificates)


def _filtered_shift_rank_capacity(
    domain: dict[int, int],
    target: dict[int, int],
) -> int:
    """Bound the rank of a map raising a finite filtration by one."""

    largest_degree = max((0, *domain, *target))
    return min(
        sum(
            dimension
            for degree, dimension in domain.items()
            if degree < threshold
        )
        + sum(
            dimension
            for degree, dimension in target.items()
            if degree >= threshold + 1
        )
        for threshold in range(largest_degree + 2)
    )


def filtered_shift_rank_capacity(
    domain: Mapping[int, int],
    target: Mapping[int, int],
) -> int:
    """Return the filtration-only rank capacity of a strict linear map."""

    checked = []
    for label, dimensions in (("domain", domain), ("target", target)):
        row = {}
        for degree, dimension in dimensions.items():
            if (
                not isinstance(degree, int)
                or isinstance(degree, bool)
                or degree < 0
            ):
                raise ValueError(
                    f"{label} filtration degrees must be nonnegative integers"
                )
            if (
                not isinstance(dimension, int)
                or isinstance(dimension, bool)
                or dimension < 0
            ):
                raise ValueError(
                    f"{label} filtration dimensions must be nonnegative integers"
                )
            if dimension:
                row[degree] = dimension
        checked.append(row)
    return _filtered_shift_rank_capacity(*checked)


def rank_two_strict_kernel_pieces(
    layers: Sequence[Sequence[int]],
    *,
    source: int,
) -> tuple[UniqueArrowSecondSyzygyPiece, ...]:
    """Return the profile-forced graded pieces of ``Omega^2(S_source)``."""

    if (
        not isinstance(source, int)
        or isinstance(source, bool)
        or source not in (0, 1)
    ):
        raise ValueError("source must be zero or one")
    return _strict_kernel_pieces(_checked_layers(layers), source=source)


def _side_filtered_rank_certificates(
    layers: tuple[DimensionPair, ...],
    *,
    module_side: Literal["left", "right"],
) -> tuple[RankTwoFilteredRankCertificate, ...]:
    arrow_counts = layers[0]
    certificates = []
    for source in (0, 1):
        outgoing_arrow_count = arrow_counts[source]
        if outgoing_arrow_count == 0:
            continue
        other = 1 - source
        pieces = _strict_kernel_pieces(layers, source=source)
        source_layers = {
            piece.filtration_degree: piece.dimension
            for piece in pieces
            if piece.vertex == source
        }
        other_layers = {
            piece.filtration_degree: piece.dimension
            for piece in pieces
            if piece.vertex == other
        }
        reverse_arrow_count = arrow_counts[other]
        source_to_other_capacity = _filtered_shift_rank_capacity(
            source_layers,
            {
                degree: outgoing_arrow_count * dimension
                for degree, dimension in other_layers.items()
            },
        )
        other_to_source_capacity = _filtered_shift_rank_capacity(
            {
                degree: reverse_arrow_count * dimension
                for degree, dimension in other_layers.items()
            },
            source_layers,
        )
        source_dimension = sum(source_layers.values())
        other_dimension = sum(other_layers.values())
        socle_floor = source_dimension - source_to_other_capacity
        radical_ceiling = other_to_source_capacity
        surplus = socle_floor - radical_ceiling
        if surplus <= 0:
            continue
        certificates.append(
            RankTwoFilteredRankCertificate(
                module_side=module_side,
                simple_vertex=source,
                other_vertex=other,
                outgoing_arrow_count=outgoing_arrow_count,
                reverse_arrow_count=reverse_arrow_count,
                second_syzygy_pieces=pieces,
                source_component_dimension=source_dimension,
                other_component_dimension=other_dimension,
                source_to_other_rank_capacity=source_to_other_capacity,
                other_to_source_rank_capacity=other_to_source_capacity,
                source_socle_dimension_floor=socle_floor,
                source_radical_dimension_ceiling=radical_ceiling,
                top_socle_surplus=surplus,
            )
        )
    return tuple(certificates)


def _side_second_syzygy_top_floors(
    layers: tuple[DimensionPair, ...],
    *,
    module_side: Literal["left", "right"],
) -> tuple[RankTwoSecondSyzygyTopFloor, ...]:
    """Bound every vertex-top of every second syzygy on one side."""

    arrow_counts = layers[0]
    floors = []
    for source in (0, 1):
        other = 1 - source
        outgoing_arrow_count = arrow_counts[source]
        reverse_arrow_count = arrow_counts[other]
        pieces = _strict_kernel_pieces(layers, source=source)
        source_layers = {
            piece.filtration_degree: piece.dimension
            for piece in pieces
            if piece.vertex == source
        }
        other_layers = {
            piece.filtration_degree: piece.dimension
            for piece in pieces
            if piece.vertex == other
        }
        source_dimension = sum(source_layers.values())
        other_dimension = sum(other_layers.values())
        source_radical_ceiling = _filtered_shift_rank_capacity(
            {
                degree: reverse_arrow_count * dimension
                for degree, dimension in other_layers.items()
            },
            source_layers,
        )
        other_radical_ceiling = _filtered_shift_rank_capacity(
            {
                degree: outgoing_arrow_count * dimension
                for degree, dimension in source_layers.items()
            },
            other_layers,
        )
        component_dimensions = [0, 0]
        radical_ceilings = [0, 0]
        component_dimensions[source] = source_dimension
        component_dimensions[other] = other_dimension
        radical_ceilings[source] = source_radical_ceiling
        radical_ceilings[other] = other_radical_ceiling
        top_floors = [
            component_dimensions[vertex] - radical_ceilings[vertex]
            for vertex in (0, 1)
        ]
        floors.append(
            RankTwoSecondSyzygyTopFloor(
                module_side=module_side,
                simple_vertex=source,
                other_vertex=other,
                second_syzygy_pieces=pieces,
                component_dimensions=tuple(component_dimensions),
                radical_dimension_ceilings=tuple(radical_ceilings),
                top_dimension_floors=tuple(top_floors),
            )
        )
    return tuple(floors)


def _side_second_syzygy_betti_capacities(
    layers: tuple[DimensionPair, ...],
    *,
    module_side: Literal["left", "right"],
) -> tuple[RankTwoSecondSyzygyBettiCapacityBlock, ...]:
    """Compute every outgoing-arrow rank capacity on one module side."""

    arrow_counts = layers[0]
    blocks = []
    for source in (0, 1):
        pieces = _strict_kernel_pieces(layers, source=source)
        component_layers = {
            vertex: {
                piece.filtration_degree: piece.dimension
                for piece in pieces
                if piece.vertex == vertex
            }
            for vertex in (0, 1)
        }
        for vertex in (0, 1):
            domain = component_layers[vertex]
            target = {
                degree: arrow_counts[vertex] * dimension
                for degree, dimension in component_layers[1 - vertex].items()
            }
            blocks.append(
                RankTwoSecondSyzygyBettiCapacityBlock(
                    module_side=module_side,
                    syzygy_simple=source,
                    summand_simple=vertex,
                    outgoing_arrow_count=arrow_counts[vertex],
                    second_syzygy_pieces=pieces,
                    component_filtration_dimensions=tuple(
                        sorted(domain.items())
                    ),
                    arrow_target_filtration_dimensions=tuple(
                        sorted(target.items())
                    ),
                    component_dimension=sum(domain.values()),
                    strict_arrow_rank_capacity=(
                        _filtered_shift_rank_capacity(domain, target)
                    ),
                )
            )
    return tuple(blocks)


def _side_second_syzygy_radical_landing_capacities(
    layers: tuple[DimensionPair, ...],
    *,
    module_side: Literal["left", "right"],
) -> tuple[RankTwoSecondSyzygyRadicalLandingBlock, ...]:
    """Compute every coupled arrow-to-radical top bound on one side."""

    arrow_counts = layers[0]
    blocks = []
    for source in (0, 1):
        pieces = _strict_kernel_pieces(layers, source=source)
        component_dimensions = tuple(
            sum(
                piece.dimension
                for piece in pieces
                if piece.vertex == vertex
            )
            for vertex in (0, 1)
        )
        for vertex in (0, 1):
            other = 1 - vertex
            arrows = arrow_counts[vertex]
            blocks.append(
                RankTwoSecondSyzygyRadicalLandingBlock(
                    module_side=module_side,
                    syzygy_simple=source,
                    excluded_summand_simple=vertex,
                    other_vertex=other,
                    outgoing_arrow_count=arrows,
                    second_syzygy_pieces=pieces,
                    component_dimensions=component_dimensions,
                    coupled_upper_constant=(
                        arrows * component_dimensions[other]
                    ),
                )
            )
    return tuple(blocks)


def _side_projective_radical_transition_blocks(
    layers: tuple[DimensionPair, ...],
    *,
    module_side: Literal["left", "right"],
) -> tuple[RankTwoProjectiveRadicalTransitionBlock, ...]:
    """Compute the projective-radical arrow ranks on one module side."""

    arrow_counts = layers[0]
    largest_degree = len(layers)
    blocks = []
    for vertex in (0, 1):
        other = 1 - vertex
        arrow_count = arrow_counts[vertex]
        for source in (0, 1):
            domain = {
                degree: layers[degree - 1][source]
                for degree in range(1, largest_degree + 1)
                if (source + degree) % 2 == vertex
                and layers[degree - 1][source]
            }
            target = {
                degree: arrow_count * layers[degree - 1][source]
                for degree in range(1, largest_degree + 1)
                if degree >= 2
                and (source + degree) % 2 == other
                and layers[degree - 1][source]
            }
            cut_capacities = tuple(
                (
                    cutoff,
                    sum(
                        dimension
                        for degree, dimension in domain.items()
                        if degree < cutoff
                    )
                    + sum(
                        dimension
                        for degree, dimension in target.items()
                        if degree >= cutoff + 1
                    ),
                )
                for cutoff in range(1, largest_degree + 2)
            )
            blocks.append(
                RankTwoProjectiveRadicalTransitionBlock(
                    module_side=module_side,
                    next_syzygy_vertex=vertex,
                    projective_source=source,
                    outgoing_arrow_count=arrow_count,
                    domain_filtration_dimensions=tuple(
                        sorted(domain.items())
                    ),
                    arrow_target_filtration_dimensions=tuple(
                        sorted(target.items())
                    ),
                    cut_capacities=cut_capacities,
                    strict_arrow_rank_capacity=min(
                        capacity
                        for _cutoff, capacity in cut_capacities
                    ),
                )
            )
    return tuple(blocks)


def unique_arrow_second_syzygy_certificates(
    layers: Sequence[Sequence[int]],
) -> tuple[UniqueArrowSecondSyzygyCertificate, ...]:
    """Return all right/left unique-arrow simple-summand certificates.

    The input records source-indexed radical layers of the two right
    projectives.  Left-module certificates are computed from the exact
    opposite-algebra profile.
    """

    checked = _checked_layers(layers)
    return (
        *_side_certificates(checked, module_side="right"),
        *_side_certificates(
            opposite_bipartite_layers(checked),
            module_side="left",
        ),
    )


def unique_arrow_second_syzygy_certificate(
    layers: Sequence[Sequence[int]],
) -> UniqueArrowSecondSyzygyCertificate | None:
    """Return the first deterministic certificate, if one exists."""

    certificates = unique_arrow_second_syzygy_certificates(layers)
    return certificates[0] if certificates else None


def rank_two_filtered_rank_certificates(
    layers: Sequence[Sequence[int]],
) -> tuple[RankTwoFilteredRankCertificate, ...]:
    """Return all right/left filtered-rank simple-summand certificates."""

    checked = _checked_layers(layers)
    return (
        *_side_filtered_rank_certificates(checked, module_side="right"),
        *_side_filtered_rank_certificates(
            opposite_bipartite_layers(checked),
            module_side="left",
        ),
    )


def rank_two_filtered_rank_certificate(
    layers: Sequence[Sequence[int]],
) -> RankTwoFilteredRankCertificate | None:
    """Return the first deterministic filtered-rank certificate."""

    certificates = rank_two_filtered_rank_certificates(layers)
    return certificates[0] if certificates else None


def rank_two_second_syzygy_top_floors(
    layers: Sequence[Sequence[int]],
) -> tuple[RankTwoSecondSyzygyTopFloor, ...]:
    """Return all right/left filtered-rank degree-two Betti floors."""

    checked = _checked_layers(layers)
    return (
        *_side_second_syzygy_top_floors(
            checked,
            module_side="right",
        ),
        *_side_second_syzygy_top_floors(
            opposite_bipartite_layers(checked),
            module_side="left",
        ),
    )


def rank_two_second_syzygy_betti_capacity_certificate(
    layers: Sequence[Sequence[int]],
) -> RankTwoSecondSyzygyBettiCapacityCertificate:
    """Return all finite-global-dimension degree-two Betti restrictions.

    For ``K_s=Omega^2(S_s)``, multiplication by the arrows leaving vertex
    ``j`` has filtered rank at most the recorded ``kappa(s,j)``.  If the
    degree-two Betti multiplicity ``beta_2(s,j)`` exceeds this capacity,
    ``S_j`` splits from ``K_s``.  Under finite global dimension, every
    second syzygy in rank two is simple-summand-free, so every one of the
    four bounds applies on each module side.
    """

    checked = _checked_layers(layers)
    return RankTwoSecondSyzygyBettiCapacityCertificate(
        blocks=(
            *_side_second_syzygy_betti_capacities(
                checked,
                module_side="right",
            ),
            *_side_second_syzygy_betti_capacities(
                opposite_bipartite_layers(checked),
                module_side="left",
            ),
        )
    )


def rank_two_second_syzygy_radical_landing_certificate(
    layers: Sequence[Sequence[int]],
) -> RankTwoSecondSyzygyRadicalLandingCertificate:
    """Return rank-two finite-gldim arrow-family landing restrictions.

    For ``K_s=Omega^2(S_s)``, write ``D_j=dim K_s e_j`` and let ``a_j``
    count arrows from ``j`` to ``1-j``. If ``S_j`` is not a direct summand
    of ``K_s``, the combined outgoing-arrow map has kernel
    ``soc(K_s)e_j``, contains at least the ``j``-top in its rank, and lands
    in ``a_j`` copies of ``rad(K_s)e_(1-j)``. Therefore

    ``beta_2(s,j)+a_j beta_2(s,1-j)<=a_j D_(1-j)``.

    Under finite global dimension, every second syzygy in rank two is
    simple-summand-free, so the inequality applies for every ``(s,j)`` on
    both module sides.
    """

    checked = _checked_layers(layers)
    return RankTwoSecondSyzygyRadicalLandingCertificate(
        blocks=(
            *_side_second_syzygy_radical_landing_capacities(
                checked,
                module_side="right",
            ),
            *_side_second_syzygy_radical_landing_capacities(
                opposite_bipartite_layers(checked),
                module_side="left",
            ),
        )
    )


def rank_two_projective_radical_transition_certificate(
    layers: Sequence[Sequence[int]],
) -> RankTwoProjectiveRadicalTransitionCertificate:
    """Return profile-only higher-syzygy transition matrices.

    If ``beta_n`` is one Betti row in a minimal resolution over a
    finite-global-dimension rank-two algebra, the returned matrix on the
    corresponding module side gives

    ``beta_(n+1) <= rho beta_n`` for every ``n >= 1``.
    """

    checked = _checked_layers(layers)
    return RankTwoProjectiveRadicalTransitionCertificate(
        blocks=(
            *_side_projective_radical_transition_blocks(
                checked,
                module_side="right",
            ),
            *_side_projective_radical_transition_blocks(
                opposite_bipartite_layers(checked),
                module_side="left",
            ),
        )
    )
