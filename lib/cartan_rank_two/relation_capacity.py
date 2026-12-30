"""Coefficient-free syzygy cycles from minimal-relation valuations."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, Sequence

from .gldim_four import opposite_bipartite_layers
from .unique_arrow import (
    filtered_shift_rank_capacity,
    rank_two_strict_kernel_pieces,
)


DimensionPair = tuple[int, int]
ValuationDimensions = tuple[tuple[int, int], ...]


@dataclass(frozen=True)
class RankTwoRelationValuationCapacityBlock:
    """One minimal-relation block tested against strict filtration."""

    module_side: Literal["left", "right"]
    syzygy_simple: int
    summand_simple: int
    module_side_arrow_count: int
    relation_valuation_dimensions: ValuationDimensions
    target_valuation_dimensions: ValuationDimensions
    relation_dimension: int
    strict_rank_capacity: int
    recurrence_rank_floor: int

    @property
    def forces_recurrence(self) -> bool:
        return self.recurrence_rank_floor > 0

    def to_dict(self) -> dict[str, object]:
        return {
            "module_side": self.module_side,
            "syzygy_simple": self.syzygy_simple,
            "summand_simple": self.summand_simple,
            "module_side_arrow_count": self.module_side_arrow_count,
            "arrow_orientation": ("outgoing in the stated module-side algebra"),
            "relation_valuation_dimensions": [
                list(row) for row in self.relation_valuation_dimensions
            ],
            "target_valuation_dimensions": [
                list(row) for row in self.target_valuation_dimensions
            ],
            "relation_dimension": self.relation_dimension,
            "strict_rank_capacity": self.strict_rank_capacity,
            "recurrence_rank_floor": self.recurrence_rank_floor,
            "rank_scope": "coefficient-independent-lower-bound",
            "forces_recurrence": self.forces_recurrence,
        }


@dataclass(frozen=True)
class RankTwoRelationValuationCapacityCertificate:
    """All right/left forced-simple capacity tests for one profile."""

    loewy_length: int
    blocks: tuple[RankTwoRelationValuationCapacityBlock, ...]

    def side_edges(
        self,
        module_side: Literal["left", "right"],
    ) -> frozenset[tuple[int, int]]:
        if module_side not in {"left", "right"}:
            raise ValueError("module_side must be 'left' or 'right'")
        return frozenset(
            (block.syzygy_simple, block.summand_simple)
            for block in self.blocks
            if block.module_side == module_side and block.forces_recurrence
        )

    def side_cycle(self, module_side: Literal["left", "right"]) -> bool:
        edges = self.side_edges(module_side)
        return (
            (0, 0) in edges or (1, 1) in edges or ((0, 1) in edges and (1, 0) in edges)
        )

    @property
    def right_cycle(self) -> bool:
        return self.side_cycle("right")

    @property
    def left_cycle(self) -> bool:
        return self.side_cycle("left")

    @property
    def has_forced_simple_summand(self) -> bool:
        """Whether a capacity block forces any simple direct summand."""

        return bool(self.side_edges("right") or self.side_edges("left"))

    @property
    def closes_prescribed_profile(self) -> bool:
        return self.has_forced_simple_summand

    def to_dict(self) -> dict[str, object]:
        return {
            "loewy_length": self.loewy_length,
            "applicability": (
                "independently-certified-filtration-adapted-minimal-section"
            ),
            "cutoff_assumption": (
                f"arrow_ideal^{self.loewy_length} is contained in the defining ideal"
            ),
            "prescribed_profile_decision": (
                "profile-mismatch-or-infinite-global-dimension"
                if self.closes_prescribed_profile
                else "not-closed"
            ),
            "blocks": [block.to_dict() for block in self.blocks],
            "right_edges": [list(edge) for edge in sorted(self.side_edges("right"))],
            "left_edges": [list(edge) for edge in sorted(self.side_edges("left"))],
            "right_cycle": self.right_cycle,
            "left_cycle": self.left_cycle,
            "has_forced_simple_summand": self.has_forced_simple_summand,
            "closes_prescribed_profile": self.closes_prescribed_profile,
        }


@dataclass(frozen=True)
class RankTwoPartialRelationValuationCapacityCertificate:
    """Completion-safe capacity bounds from an exact relation-count prefix."""

    known_through_relation_degree: int
    known_minimal_relation_counts: tuple[DimensionPair, ...]
    zero_padded_relation_counts: tuple[DimensionPair, ...]
    lower_bound_certificate: RankTwoRelationValuationCapacityCertificate

    @property
    def loewy_length(self) -> int:
        return self.lower_bound_certificate.loewy_length

    @property
    def blocks(self) -> tuple[RankTwoRelationValuationCapacityBlock, ...]:
        return self.lower_bound_certificate.blocks

    def side_edges(
        self,
        module_side: Literal["left", "right"],
    ) -> frozenset[tuple[int, int]]:
        return self.lower_bound_certificate.side_edges(module_side)

    def side_cycle(self, module_side: Literal["left", "right"]) -> bool:
        return self.lower_bound_certificate.side_cycle(module_side)

    @property
    def right_cycle(self) -> bool:
        return self.lower_bound_certificate.right_cycle

    @property
    def left_cycle(self) -> bool:
        return self.lower_bound_certificate.left_cycle

    @property
    def has_forced_simple_summand(self) -> bool:
        return self.lower_bound_certificate.has_forced_simple_summand

    @property
    def closes_all_completions(self) -> bool:
        """Close every compatible homogeneous completion in the fixed profile."""

        return self.has_forced_simple_summand

    def to_dict(self) -> dict[str, object]:
        lower_bound = self.lower_bound_certificate.to_dict()
        lower_bound.pop("prescribed_profile_decision")
        lower_bound.pop("closes_prescribed_profile")
        lower_bound.update(
            {
                "applicability": (
                    "fixed-complete-profile-partial-relation-prefix; "
                    "independently-certified-minimal-section"
                ),
                "known_through_relation_degree": self.known_through_relation_degree,
                "known_minimal_relation_counts": [
                    list(row) for row in self.known_minimal_relation_counts
                ],
                "zero_padded_relation_counts": [
                    list(row) for row in self.zero_padded_relation_counts
                ],
                "relation_count_scope": (
                    "exact through the known degree; unknown later "
                    "minimal-relation counts are zero lower bounds"
                ),
                "lower_bound_semantics": (
                    "forced-simple floors and side edges "
                    "persist under every coordinatewise-nonnegative later "
                    "relation-count completion compatible with the fixed "
                    "complete radical profile"
                ),
                "completion_decision": (
                    "all-compatible-fixed-profile-homogeneous-completions-"
                    "profile-mismatch-or-infinite-global-dimension"
                    if self.closes_all_completions
                    else "not-closed"
                ),
                "closes_all_completions": self.closes_all_completions,
            }
        )
        return lower_bound


def _checked_relation_counts(
    relation_counts: Sequence[Sequence[int]],
    *,
    expected_degrees: int,
) -> tuple[DimensionPair, ...]:
    if len(relation_counts) != expected_degrees:
        raise ValueError(
            "minimal relation counts must include every path degree through "
            "the Loewy cutoff"
        )
    checked = []
    for degree, row in enumerate(relation_counts, start=1):
        if len(row) != 2:
            raise ValueError(f"degree-{degree} relation counts need two entries")
        pair = tuple(row)
        if any(
            not isinstance(value, int) or isinstance(value, bool) or value < 0
            for value in pair
        ):
            raise ValueError("minimal relation counts must be nonnegative integers")
        checked.append(pair)
    if checked and checked[0] != (0, 0):
        raise ValueError("an admissible presentation has no degree-one relations")
    return tuple(checked)  # type: ignore[return-value]


def _opposite_relation_counts(
    relation_counts: tuple[DimensionPair, ...],
) -> tuple[DimensionPair, ...]:
    rows = []
    for degree, counts in enumerate(relation_counts, start=1):
        rows.append(
            tuple(counts[(opposite_start + degree) % 2] for opposite_start in (0, 1))
        )
    return tuple(rows)  # type: ignore[return-value]


def _side_blocks(
    layers: tuple[DimensionPair, ...],
    relation_counts: tuple[DimensionPair, ...],
    *,
    module_side: Literal["left", "right"],
) -> tuple[RankTwoRelationValuationCapacityBlock, ...]:
    arrow_counts = layers[0]
    blocks = []
    for source in (0, 1):
        pieces = rank_two_strict_kernel_pieces(layers, source=source)
        component_layers = {
            vertex: {
                piece.filtration_degree: piece.dimension
                for piece in pieces
                if piece.vertex == vertex
            }
            for vertex in (0, 1)
        }
        for end in (0, 1):
            domain = {
                degree - 1: counts[source]
                for degree, counts in enumerate(relation_counts, start=1)
                if counts[source] and (source + degree) % 2 == end
            }
            if not domain:
                continue
            outgoing_arrow_count = arrow_counts[end]
            target = {
                degree: outgoing_arrow_count * dimension
                for degree, dimension in component_layers[1 - end].items()
            }
            capacity = filtered_shift_rank_capacity(domain, target)
            relation_dimension = sum(domain.values())
            blocks.append(
                RankTwoRelationValuationCapacityBlock(
                    module_side=module_side,
                    syzygy_simple=source,
                    summand_simple=end,
                    module_side_arrow_count=outgoing_arrow_count,
                    relation_valuation_dimensions=tuple(sorted(domain.items())),
                    target_valuation_dimensions=tuple(sorted(target.items())),
                    relation_dimension=relation_dimension,
                    strict_rank_capacity=capacity,
                    recurrence_rank_floor=relation_dimension - capacity,
                )
            )
    return tuple(blocks)


def rank_two_relation_valuation_capacity_certificate(
    layers: Sequence[Sequence[int]],
    minimal_relation_counts: Sequence[Sequence[int]],
) -> RankTwoRelationValuationCapacityCertificate:
    """Force coefficient-independent second-syzygy recurrence cycles.

    ``minimal_relation_counts[d-1][s]`` is the valuation dimension in path
    degree ``d`` of an adapted minimal-relation section starting at vertex
    ``s``.  It must come from the same terminal-zero quotient signature as
    ``layers``, and minimality modulo ``RI+IR`` must be certified independently;
    terminal flatness of filtered lifts is not enough. Counts from arbitrary
    displayed or associated-graded-minimal generators are insufficient. The
    degree-two section is automatically safe because ``RI+IR`` begins in
    degree three. The final row is the Loewy-cutoff degree.
    """

    checked_layers = tuple(tuple(row) for row in layers)
    # The strict-kernel helper supplies the detailed validation.
    rank_two_strict_kernel_pieces(checked_layers, source=0)
    counts = _checked_relation_counts(
        minimal_relation_counts,
        expected_degrees=len(checked_layers) + 1,
    )
    right_blocks = _side_blocks(
        checked_layers,  # type: ignore[arg-type]
        counts,
        module_side="right",
    )
    opposite_layers = opposite_bipartite_layers(checked_layers)
    left_blocks = _side_blocks(
        opposite_layers,
        _opposite_relation_counts(counts),
        module_side="left",
    )
    return RankTwoRelationValuationCapacityCertificate(
        loewy_length=len(checked_layers) + 1,
        blocks=(*right_blocks, *left_blocks),
    )


def rank_two_partial_relation_valuation_capacity_certificate(
    layers: Sequence[Sequence[int]],
    known_minimal_relation_counts: Sequence[Sequence[int]],
) -> RankTwoPartialRelationValuationCapacityCertificate:
    """Bound every compatible fixed-profile homogeneous completion.

    The supplied rows are the independently certified exact degree-``1``
    through degree-``d`` minimal-relation counts. The degree-two prefix is
    automatically certified for every admissible filtered lift; higher
    associated-graded counts need a separate minimality certificate.
    ``layers`` is the fixed complete radical-layer profile. Unknown rows after
    degree ``d`` are replaced by zero, which gives completion-safe lower
    bounds because every recurrence floor is coordinatewise nondecreasing in
    the relation counts.
    """

    known_rows = tuple(known_minimal_relation_counts)
    cutoff_degree = len(layers) + 1
    if not 1 <= len(known_rows) <= cutoff_degree:
        raise ValueError(
            "known minimal-relation counts must be a nonempty degree prefix "
            "through at most the Loewy cutoff"
        )
    padded_rows = (
        *known_rows,
        *((0, 0),) * (cutoff_degree - len(known_rows)),
    )
    checked = _checked_relation_counts(
        padded_rows,
        expected_degrees=cutoff_degree,
    )
    lower_bound = rank_two_relation_valuation_capacity_certificate(
        layers,
        checked,
    )
    return RankTwoPartialRelationValuationCapacityCertificate(
        known_through_relation_degree=len(known_rows),
        known_minimal_relation_counts=checked[: len(known_rows)],
        zero_padded_relation_counts=checked,
        lower_bound_certificate=lower_bound,
    )
