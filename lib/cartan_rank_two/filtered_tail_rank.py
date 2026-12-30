"""Exact stagewise rank filtering for bipartite filtered tail covers.

For a fixed homogeneous radical flag, a filtered presentation adds reduced
same-parity tails to its minimal homogeneous relations.  The quotient must
have the prescribed dimension at every radical prefix.  This module evaluates
those prefix dimensions over ``GF(2)`` without constructing one quotient
algebra per tail assignment.
"""

from __future__ import annotations

import collections
from bisect import bisect_right
from dataclasses import dataclass
from functools import lru_cache
from typing import TYPE_CHECKING

from .flags import (
    bipartite_words,
    gf2_minimal_bipartite_relation_layers,
    gf2_primal_representatives_dual_to,
)
from .filtered import gf2_bipartite_arrow_lift_gauge_basis
from .gf2 import gf2_canonical_basis, gf2_nullspace

if TYPE_CHECKING:
    from .filtered_tail_charts import GF2NonlinearFlatRankCore


BipartiteLayer = tuple[tuple[int, ...], tuple[int, ...]]
BipartiteLayers = tuple[BipartiteLayer, ...]
RowTemplate = tuple[int, tuple[tuple[int, int], ...]]
PathBlock = tuple[int, int]


@dataclass(frozen=True)
class GF2PreparedFilteredRank:
    """One exact affine row family modulo its tail-independent span."""

    fixed_basis: tuple[int, ...]
    variable_templates: tuple[RowTemplate, ...]

    @property
    def fixed_rank(self) -> int:
        return len(self.fixed_basis)


@dataclass(frozen=True)
class _IsolatedTwoBlockComponent:
    """One exact symbolic Schur obstruction over ``GF(2)``."""

    source_block: PathBlock
    target_block: PathBlock
    symbolic_rows: tuple[tuple[tuple[int, int], ...], ...]


@dataclass(frozen=True)
class _PreparedIsolatedTwoBlockObstruction:
    """Independent two-block components of a filtered ideal matrix."""

    components: tuple[_IsolatedTwoBlockComponent, ...]
    equation_masks: tuple[int, ...]
    active_slot_mask: int

    @property
    def equation_rank(self) -> int:
        return len(self.equation_masks)


@dataclass(frozen=True)
class FilteredTailSlot:
    """One reduced later-degree coordinate of a minimal relation."""

    degree: int
    start: int
    relation_index: int
    relation: int
    target_degree: int
    target_index: int
    target_representative: int


@dataclass(frozen=True)
class StagewiseFlatTailStage:
    """One exact radical-prefix rank stage."""

    degree: int
    new_tail_slot_indices: tuple[int, ...]
    input_branch_count: int
    expected_prefix_dimension: int
    truncated_dimension_distribution: tuple[tuple[int, int], ...]
    survivor_count: int
    ideal_row_template_count: int

    def to_dict(self) -> dict[str, object]:
        return {
            "degree": self.degree,
            "new_tail_slot_indices": list(self.new_tail_slot_indices),
            "new_tail_bit_count": len(self.new_tail_slot_indices),
            "input_branch_count": self.input_branch_count,
            "expected_prefix_dimension": self.expected_prefix_dimension,
            "truncated_dimension_distribution": {
                str(dimension): count
                for dimension, count in (self.truncated_dimension_distribution)
            },
            "survivor_count": self.survivor_count,
            "ideal_row_template_count": self.ideal_row_template_count,
        }


@dataclass(frozen=True)
class StagewiseFlatTailCensus:
    """Complete exact prefix-flat subset of a binary tail cube."""

    raw_tail_assignment_count: int
    terminal_flat_tails: tuple[int, ...]
    stages: tuple[StagewiseFlatTailStage, ...]

    def to_dict(
        self,
        *,
        include_terminal_flat_tails: bool = True,
    ) -> dict[str, object]:
        answer: dict[str, object] = {
            "raw_tail_assignments": self.raw_tail_assignment_count,
            "terminal_flat_tail_count": len(self.terminal_flat_tails),
            "stages": [stage.to_dict() for stage in self.stages],
        }
        if include_terminal_flat_tails:
            answer["terminal_flat_tails"] = list(self.terminal_flat_tails)
        return answer


class StagewiseFlatTailCensusWorkLimitExceeded(RuntimeError):
    """One census stage needs more explicit tail evaluations than allowed.

    Raised before any work is spent: every explicit enumeration path knows
    its exact evaluation count in closed form.  This is an operational
    refusal, never a mathematical statement about the census.
    """

    def __init__(
        self,
        *,
        degree: int,
        path: str,
        explicit_evaluations: int,
        limit: int,
    ) -> None:
        self.degree = degree
        self.path = path
        self.explicit_evaluations = explicit_evaluations
        self.limit = limit
        super().__init__(
            f"degree-{degree} filtered-tail census needs "
            f"{explicit_evaluations} explicit tail evaluations on its "
            f"{path} path, exceeding cap {limit}"
        )

    def to_dict(self) -> dict[str, object]:
        return {
            "degree": self.degree,
            "path": self.path,
            "explicit_evaluations": self.explicit_evaluations,
            "limit": self.limit,
            "meaning": "operational incomplete-cover guard; never a closure",
        }


@dataclass(frozen=True)
class GF2SingleJumpGaugeTransitivityCertificate:
    """Exact one-orbit certificate for a complete single-jump tail chart."""

    truncation_degree: int
    least_relation_degree: int
    degree_jump: int
    first_ignored_nonlinear_degree: int
    tail_coordinate_count: int
    raw_arrow_lift_parameter_count: int
    gauge_basis: tuple[int, ...]
    obstruction_degrees: tuple[int, ...]
    obstruction_equation_masks: tuple[int, ...]
    obstruction_active_slot_mask: int

    @property
    def gauge_rank(self) -> int:
        return len(self.gauge_basis)

    @property
    def obstruction_rank(self) -> int:
        return len(self.obstruction_equation_masks)

    @property
    def raw_tail_assignment_count(self) -> int:
        return 1 << self.tail_coordinate_count

    @property
    def flat_tail_assignment_count(self) -> int:
        return 1 << self.gauge_rank

    @property
    def nonflat_tail_assignment_count(self) -> int:
        return self.raw_tail_assignment_count - self.flat_tail_assignment_count

    def to_dict(self) -> dict[str, object]:
        return {
            "method": "complete-single-jump-cubic-gauge-transitivity-v1",
            "field": "GF(2)",
            "truncation_degree": self.truncation_degree,
            "least_relation_degree": self.least_relation_degree,
            "degree_jump": self.degree_jump,
            "first_ignored_nonlinear_degree": (self.first_ignored_nonlinear_degree),
            "strict_cutoff_verified": (
                self.truncation_degree < self.first_ignored_nonlinear_degree
            ),
            "tail_coordinate_count": self.tail_coordinate_count,
            "raw_tail_assignments": self.raw_tail_assignment_count,
            "raw_arrow_lift_parameters": (self.raw_arrow_lift_parameter_count),
            "gauge_basis": list(self.gauge_basis),
            "gauge_rank": self.gauge_rank,
            "obstruction_degrees": list(self.obstruction_degrees),
            "obstruction_equation_masks": list(self.obstruction_equation_masks),
            "obstruction_active_slot_mask": (self.obstruction_active_slot_mask),
            "obstruction_rank": self.obstruction_rank,
            "rank_complementarity_verified": (
                self.gauge_rank + self.obstruction_rank == self.tail_coordinate_count
            ),
            "flat_tail_assignments": self.flat_tail_assignment_count,
            "nonflat_tail_assignments": (self.nonflat_tail_assignment_count),
            "filtered_isomorphism_classes": 1,
            "representative_tail": 0,
            "conclusion": (
                "the exact flat tail family is the cubic-arrow gauge "
                "orbit of the homogeneous tail"
            ),
        }


def gf2_same_parity_tail_slots(
    signature: BipartiteLayers,
    minimal: BipartiteLayers,
    arrows: tuple[int, int],
) -> tuple[FilteredTailSlot, ...]:
    """Return every reduced tail coordinate in degrees ``d+2,d+4,...``."""

    _validate_arrows(arrows)
    if len(signature) != len(minimal):
        raise ValueError("signature and minimal layers have different lengths")
    slots = []
    for degree in range(2, len(minimal) + 1):
        for target_degree in range(
            degree + 2,
            len(signature) + 1,
            2,
        ):
            for start in (0, 1):
                dual = signature[target_degree - 1][start]
                representatives = gf2_primal_representatives_dual_to(
                    dual,
                    len(bipartite_words(arrows, start, target_degree)),
                )
                for relation_index, relation in enumerate(minimal[degree - 1][start]):
                    for target_index, representative in enumerate(representatives):
                        slots.append(
                            FilteredTailSlot(
                                degree=degree,
                                start=start,
                                relation_index=relation_index,
                                relation=relation,
                                target_degree=target_degree,
                                target_index=target_index,
                                target_representative=representative,
                            )
                        )
    return tuple(slots)


def gf2_single_jump_gauge_transitivity_certificate(
    signature: BipartiteLayers,
    arrows: tuple[int, int],
    layers: tuple[tuple[int, int], ...],
    minimal: BipartiteLayers,
    slots: tuple[FilteredTailSlot, ...],
) -> GF2SingleJumpGaugeTransitivityCertificate | None:
    """Certify that every flat tail is gauge-equivalent to the zero tail.

    This deliberately recognizes only complete canonical degree-two-jump
    charts below the first possible nonlinear substitution degree.  It uses
    exact prefix equations as necessary flatness conditions and the
    cubic-arrow gauge orbit as sufficient flatness conditions.  Equality of
    their dimensions proves that the two families coincide.  A mathematically
    unsupported chart returns ``None`` so callers can retain their exact
    fallback.
    """

    _validate_inputs(arrows, layers, minimal, slots)
    truncation_degree = len(layers)
    if len(signature) != truncation_degree + 1:
        raise ValueError(
            "the quotient-dual signature must end at the radical-zero degree"
        )
    expected_dimensions = (*layers, (0, 0))
    validated_signature = []
    for degree, (layer, dimensions) in enumerate(
        zip(signature, expected_dimensions, strict=True),
        start=1,
    ):
        if len(layer) != 2:
            raise ValueError("the quotient-dual signature must be bipartite")
        validated_layer = []
        for start, (basis, dimension) in enumerate(zip(layer, dimensions, strict=True)):
            width = len(bipartite_words(arrows, start, degree))
            if any(
                not isinstance(vector, int)
                or isinstance(vector, bool)
                or vector < 0
                or vector >= 1 << width
                for vector in basis
            ):
                raise ValueError("a quotient-dual signature vector is invalid")
            if len(gf2_canonical_basis(basis)) != len(basis):
                raise ValueError("a quotient-dual signature basis is dependent")
            if len(basis) != dimension:
                raise ValueError("the quotient-dual signature dimensions changed")
            validated_layer.append(tuple(basis))
        validated_signature.append(tuple(validated_layer))
    validated_signature_tuple = tuple(validated_signature)
    if (
        gf2_minimal_bipartite_relation_layers(
            validated_signature_tuple,
            arrows,
        )
        != minimal
    ):
        raise ValueError("minimal relations do not match the quotient-dual signature")
    if (
        gf2_same_parity_tail_slots(
            validated_signature_tuple,
            minimal,
            arrows,
        )
        != slots
    ):
        raise ValueError("the filtered tail slots are not the complete canonical chart")
    if not slots:
        return None
    degree_jumps = {slot.target_degree - slot.degree for slot in slots}
    if degree_jumps != {2}:
        return None
    relation_degrees = tuple(
        degree for degree, layer in enumerate(minimal, start=1) if any(layer)
    )
    if not relation_degrees:
        return None
    least_relation_degree = min(relation_degrees)
    degree_jump = 2
    first_ignored_nonlinear_degree = least_relation_degree + 2 * degree_jump
    if truncation_degree >= first_ignored_nonlinear_degree:
        return None
    if len(signature) < 3:
        return None

    gauge_basis = gf2_bipartite_arrow_lift_gauge_basis(
        validated_signature_tuple,
        arrows,
        slots,
        lift_degree=1 + degree_jump,
    )
    equation_masks = []
    obstruction_degrees = []
    active_slot_mask = 0
    first_target_degree = min(slot.target_degree for slot in slots)
    for degree in range(first_target_degree, truncation_degree + 1):
        templates = filtered_ideal_row_templates(
            arrows,
            minimal,
            slots,
            degree,
        )
        prepared_rank = gf2_prepare_filtered_rank(
            templates,
            coordinate_blocks=tuple(_block_offsets(arrows, degree)[0].values()),
        )
        expected_dimension = 2 + sum(sum(layer) for layer in layers[:degree])
        if (
            _prepared_filtered_truncated_dimension(
                arrows,
                prepared_rank,
                0,
                degree,
            )
            != expected_dimension
        ):
            raise ValueError("the homogeneous tail has the wrong prescribed prefix")
        obstruction = _prepare_isolated_two_block_obstruction(
            arrows,
            templates,
            degree,
        )
        if obstruction is None or not obstruction.equation_masks:
            continue
        obstruction_degrees.append(degree)
        equation_masks.extend(obstruction.equation_masks)
        active_slot_mask |= obstruction.active_slot_mask
    canonical_equations = _reduced_binary_span(equation_masks)
    if any(
        (gauge_vector & equation).bit_count() % 2
        for gauge_vector in gauge_basis
        for equation in canonical_equations
    ):
        return None
    if len(gauge_basis) + len(canonical_equations) != len(slots):
        return None
    return GF2SingleJumpGaugeTransitivityCertificate(
        truncation_degree=truncation_degree,
        least_relation_degree=least_relation_degree,
        degree_jump=degree_jump,
        first_ignored_nonlinear_degree=(first_ignored_nonlinear_degree),
        tail_coordinate_count=len(slots),
        raw_arrow_lift_parameter_count=sum(
            arrows[start] * len(validated_signature_tuple[2][start]) for start in (0, 1)
        ),
        gauge_basis=gauge_basis,
        obstruction_degrees=tuple(obstruction_degrees),
        obstruction_equation_masks=canonical_equations,
        obstruction_active_slot_mask=active_slot_mask,
    )


def gf2_same_parity_tail_slot_count(
    signature: BipartiteLayers,
    minimal: BipartiteLayers,
) -> int:
    """Count the reduced tail coordinates without constructing them."""

    if len(signature) != len(minimal):
        raise ValueError("signature and minimal layers have different lengths")
    if any(len(layer) != 2 for layer in (*signature, *minimal)):
        raise ValueError("signature and minimal layers must be bipartite")
    return sum(
        len(minimal[degree - 1][start]) * len(signature[target_degree - 1][start])
        for degree in range(2, len(minimal) + 1)
        for target_degree in range(
            degree + 2,
            len(signature) + 1,
            2,
        )
        for start in (0, 1)
    )


def _validate_arrows(arrows: tuple[int, int]) -> None:
    if len(arrows) != 2 or any(
        not isinstance(value, int) or isinstance(value, bool) or value < 1
        for value in arrows
    ):
        raise ValueError("arrows must be two positive integers")


def _validate_inputs(
    arrows: tuple[int, int],
    layers: tuple[tuple[int, int], ...],
    minimal: BipartiteLayers,
    slots: tuple[FilteredTailSlot, ...],
) -> None:
    _validate_arrows(arrows)
    if not layers or layers[0] != arrows:
        raise ValueError("degree-one layer must equal the arrow counts")
    if any(
        len(layer) != 2
        or any(
            not isinstance(value, int) or isinstance(value, bool) or value < 0
            for value in layer
        )
        for layer in layers
    ):
        raise ValueError("layers must be nonnegative integer pairs")
    if any(sum(layer) == 0 for layer in layers):
        raise ValueError("a radical layer cannot vanish before the radical")
    radical_zero_degree = len(layers) + 1
    if len(minimal) != radical_zero_degree:
        raise ValueError("minimal relation layers must end at the radical-zero degree")
    for degree, layer in enumerate(minimal, start=1):
        if len(layer) != 2:
            raise ValueError("minimal relation layers must be bipartite")
        if degree == 1 and any(layer):
            raise ValueError("degree-one minimal relations are not allowed")
        for start, relations in enumerate(layer):
            width = len(bipartite_words(arrows, start, degree))
            if any(
                not isinstance(relation, int)
                or isinstance(relation, bool)
                or relation <= 0
                or relation >= 1 << width
                for relation in relations
            ):
                raise ValueError("minimal relation vector is invalid")
    for slot in slots:
        if (
            slot.start not in (0, 1)
            or not 2 <= slot.degree < slot.target_degree
            or (slot.target_degree - slot.degree) % 2
            or slot.target_degree > len(layers)
            or not 0 <= slot.relation_index < len(minimal[slot.degree - 1][slot.start])
            or slot.relation
            != minimal[slot.degree - 1][slot.start][slot.relation_index]
            or slot.target_index < 0
        ):
            raise ValueError("filtered tail slot is inconsistent")
        target_width = len(bipartite_words(arrows, slot.start, slot.target_degree))
        if (
            slot.target_representative <= 0
            or slot.target_representative >= 1 << target_width
        ):
            raise ValueError("tail representative is outside its path block")


@lru_cache(maxsize=None)
def _block_offsets(
    arrows: tuple[int, int],
    max_degree: int,
) -> tuple[dict[tuple[int, int], tuple[int, int]], int]:
    offsets = {}
    cursor = 0
    for degree in range(2, max_degree + 1):
        for start in (0, 1):
            width = len(bipartite_words(arrows, start, degree))
            offsets[(degree, start)] = (cursor, width)
            cursor += width
    return offsets, cursor


def _embed(
    arrows: tuple[int, int],
    max_degree: int,
    degree: int,
    start: int,
    bits: int,
) -> int:
    offset, width = _block_offsets(arrows, max_degree)[0][(degree, start)]
    if bits < 0 or bits >= 1 << width:
        raise ValueError("path vector lies outside its block")
    return bits << offset


@lru_cache(maxsize=None)
def _word_index(
    arrows: tuple[int, int],
    start: int,
    degree: int,
) -> dict[tuple[int, ...], int]:
    return {
        word: index for index, word in enumerate(bipartite_words(arrows, start, degree))
    }


def _multiply_block(
    arrows: tuple[int, int],
    bits: int,
    start: int,
    degree: int,
    left_word: tuple[int, ...],
    right_word: tuple[int, ...],
) -> tuple[int, int, int]:
    old_words = bipartite_words(arrows, start, degree)
    new_start = (start - len(left_word)) % 2
    new_degree = degree + len(left_word) + len(right_word)
    lookup = _word_index(arrows, new_start, new_degree)
    answer = 0
    for index, word in enumerate(old_words):
        if bits >> index & 1:
            answer ^= 1 << lookup[left_word + word + right_word]
    return new_start, new_degree, answer


@lru_cache(maxsize=None)
def _multiplier_words(
    arrows: tuple[int, int],
    relation_start: int,
    relation_degree: int,
    max_degree: int,
) -> tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]:
    relation_end = (relation_start + relation_degree) % 2
    rows = []
    for added in range(max_degree - relation_degree + 1):
        for left_degree in range(added + 1):
            right_degree = added - left_degree
            left_start = (relation_start - left_degree) % 2
            for left_word in bipartite_words(
                arrows,
                left_start,
                left_degree,
            ):
                for right_word in bipartite_words(
                    arrows,
                    relation_end,
                    right_degree,
                ):
                    rows.append((left_word, right_word))
    return tuple(rows)


def _filtered_relation_multiple_row_templates(
    arrows: tuple[int, int],
    minimal: BipartiteLayers,
    slots: tuple[FilteredTailSlot, ...],
    max_degree: int,
    *,
    include_defining_relations: bool,
) -> tuple[RowTemplate, ...]:
    """Return affine rows generated by the filtered relation lifts."""

    if max_degree < 2 or max_degree > len(minimal):
        raise ValueError("max_degree lies outside the relation profile")
    local_slots: dict[
        tuple[int, int, int],
        list[tuple[int, FilteredTailSlot]],
    ] = collections.defaultdict(list)
    for slot_index, slot in enumerate(slots):
        local_slots[(slot.degree, slot.start, slot.relation_index)].append(
            (slot_index, slot)
        )

    templates = []
    for degree in range(2, len(minimal) + 1):
        for start in (0, 1):
            for relation_index, leading in enumerate(minimal[degree - 1][start]):
                relation_slots = local_slots.get(
                    (degree, start, relation_index),
                    (),
                )
                for left_word, right_word in _multiplier_words(
                    arrows,
                    start,
                    degree,
                    max_degree,
                ):
                    if (
                        not include_defining_relations
                        and not left_word
                        and not right_word
                    ):
                        continue
                    new_start, new_degree, base = _multiply_block(
                        arrows,
                        leading,
                        start,
                        degree,
                        left_word,
                        right_word,
                    )
                    base = _embed(
                        arrows,
                        max_degree,
                        new_degree,
                        new_start,
                        base,
                    )
                    effects = []
                    for slot_index, slot in relation_slots:
                        target_degree = (
                            slot.target_degree + len(left_word) + len(right_word)
                        )
                        if target_degree > max_degree:
                            continue
                        (
                            target_start,
                            checked_degree,
                            effect,
                        ) = _multiply_block(
                            arrows,
                            slot.target_representative,
                            start,
                            slot.target_degree,
                            left_word,
                            right_word,
                        )
                        if checked_degree != target_degree:
                            raise RuntimeError("tail-product degree changed")
                        effects.append(
                            (
                                slot_index,
                                _embed(
                                    arrows,
                                    max_degree,
                                    target_degree,
                                    target_start,
                                    effect,
                                ),
                            )
                        )
                    templates.append((base, tuple(effects)))
    return tuple(templates)


def filtered_ideal_row_templates(
    arrows: tuple[int, int],
    minimal: BipartiteLayers,
    slots: tuple[FilteredTailSlot, ...],
    max_degree: int,
) -> tuple[RowTemplate, ...]:
    """Return affine row templates for the truncated generated ideal."""

    return _filtered_relation_multiple_row_templates(
        arrows,
        minimal,
        slots,
        max_degree,
        include_defining_relations=True,
    )


def filtered_radical_multiple_row_templates(
    arrows: tuple[int, int],
    minimal: BipartiteLayers,
    slots: tuple[FilteredTailSlot, ...],
    max_degree: int,
) -> tuple[RowTemplate, ...]:
    """Return affine rows for ``RI+IR`` in the truncated path space.

    Here ``I`` is generated by the filtered relation lifts and ``R`` is the
    arrow ideal.  Omitting only the empty left/right multiplier is exact:
    every positive path multiplier factors through an arrow, while every
    element of ``RI+IR`` is a sum of such positive multiples.
    """

    return _filtered_relation_multiple_row_templates(
        arrows,
        minimal,
        slots,
        max_degree,
        include_defining_relations=False,
    )


def _reduced_binary_span(vectors) -> tuple[int, ...]:
    pivots = {}
    for vector in vectors:
        value = int(vector)
        while value:
            pivot = value.bit_length() - 1
            row = pivots.get(pivot)
            if row is None:
                pivots[pivot] = value
                break
            value ^= row
    for pivot in sorted(pivots):
        row = pivots[pivot]
        for old_pivot in tuple(pivots):
            if old_pivot > pivot and pivots[old_pivot] >> pivot & 1:
                pivots[old_pivot] ^= row
    return tuple(pivots[pivot] for pivot in sorted(pivots, reverse=True))


def _binary_rank(vectors) -> int:
    pivots = {}
    for vector in vectors:
        value = int(vector)
        while value:
            pivot = value.bit_length() - 1
            row = pivots.get(pivot)
            if row is None:
                pivots[pivot] = value
                break
            value ^= row
    return len(pivots)


def _reduce_mod_binary_basis(vector: int, basis: tuple[int, ...]) -> int:
    """Return the canonical residue modulo a reduced binary row basis."""

    value = vector
    for row in basis:
        pivot = row.bit_length() - 1
        if value >> pivot & 1:
            value ^= row
    return value


def _reduce_effects_mod_binary_basis(
    effects: tuple[tuple[int, int], ...],
    basis: tuple[int, ...],
) -> tuple[tuple[int, int], ...]:
    """Combine each slot's effects and reduce them modulo ``basis``."""

    effects_by_slot: dict[int, int] = collections.defaultdict(int)
    for slot_index, effect in effects:
        effects_by_slot[slot_index] ^= _reduce_mod_binary_basis(
            effect,
            basis,
        )
    return tuple(
        (slot_index, effect)
        for slot_index, effect in sorted(effects_by_slot.items())
        if effect
    )


def _embedded_path_block(
    vector: int,
    offsets: dict[PathBlock, tuple[int, int]],
) -> tuple[PathBlock, int]:
    """Return the unique homogeneous path block containing ``vector``."""

    matches = []
    for block, (offset, width) in offsets.items():
        local = (vector >> offset) & ((1 << width) - 1)
        if local:
            matches.append((block, local))
    if len(matches) != 1:
        raise RuntimeError(
            "an ideal row or tail effect is not supported in one path block"
        )
    return matches[0]


def _gf2_left_kernel_dependencies(rows: tuple[int, ...]) -> tuple[int, ...]:
    """Return a basis of linear dependencies among the ordered rows."""

    pivots: dict[int, tuple[int, int]] = {}
    dependencies = []
    for row_index, row in enumerate(rows):
        value = row
        combination = 1 << row_index
        while value:
            pivot = value.bit_length() - 1
            old = pivots.get(pivot)
            if old is None:
                pivots[pivot] = (value, combination)
                break
            value ^= old[0]
            combination ^= old[1]
        if not value:
            dependencies.append(combination)
    return tuple(dependencies)


def _symbolic_obstruction_equation_masks(
    symbolic_rows: tuple[tuple[tuple[int, int], ...], ...],
) -> tuple[int, ...]:
    """Flatten symbolic obstruction entries without merging dependency rows."""

    equations: dict[tuple[int, int], int] = collections.defaultdict(int)
    for dependency_index, effects in enumerate(symbolic_rows):
        for slot_index, effect in effects:
            remaining = effect
            while remaining:
                coordinate = (remaining & -remaining).bit_length() - 1
                equations[(dependency_index, coordinate)] ^= 1 << slot_index
                remaining &= remaining - 1
    return _reduced_binary_span(equations.values())


def _prepare_isolated_two_block_obstruction(
    arrows: tuple[int, int],
    templates: tuple[RowTemplate, ...],
    max_degree: int,
) -> _PreparedIsolatedTwoBlockObstruction | None:
    """Prepare exact obstructions when every variable block is isolated.

    For one component the row matrix has the form

    ``[[B,T(t)],[0,C]]``.

    If ``L`` spans the left kernel of ``B``, filtered flatness is exactly
    ``L T(t)=0`` in the quotient by the row space of ``C``.  Components with
    three or more incident blocks are deliberately rejected because their
    Schur complements need not stay linear in the tail coordinates.
    """

    offsets = _block_offsets(arrows, max_degree)[0]
    rows_by_block: dict[
        PathBlock,
        list[tuple[int, tuple[tuple[int, PathBlock, int], ...]]],
    ] = collections.defaultdict(list)
    directed_edges = set()
    adjacency: dict[PathBlock, set[PathBlock]] = collections.defaultdict(set)
    for base, effects in templates:
        base_block, local_base = _embedded_path_block(base, offsets)
        local_effects = []
        for slot_index, effect in effects:
            target_block, local_effect = _embedded_path_block(effect, offsets)
            if target_block == base_block:
                return None
            local_effects.append((slot_index, target_block, local_effect))
            directed_edges.add((base_block, target_block))
            adjacency[base_block].add(target_block)
            adjacency[target_block].add(base_block)
        rows_by_block[base_block].append((local_base, tuple(local_effects)))

    if not directed_edges:
        return None

    connected_components = []
    unseen = set(adjacency)
    while unseen:
        root = next(iter(unseen))
        component = {root}
        frontier = [root]
        while frontier:
            block = frontier.pop()
            for neighbor in adjacency[block]:
                if neighbor not in component:
                    component.add(neighbor)
                    frontier.append(neighbor)
        unseen.difference_update(component)
        connected_components.append(frozenset(component))

    prepared_components = []
    all_symbolic_rows = []
    for component in connected_components:
        if len(component) != 2:
            return None
        component_edges = {
            edge
            for edge in directed_edges
            if edge[0] in component and edge[1] in component
        }
        if len(component_edges) != 1:
            return None
        source_block, target_block = next(iter(component_edges))
        source_rows = rows_by_block[source_block]
        target_rows = rows_by_block.get(target_block, ())
        if any(
            effect_block != target_block
            for _base, effects in source_rows
            for _slot_index, effect_block, _effect in effects
        ) or any(effects for _base, effects in target_rows):
            return None

        dependencies = _gf2_left_kernel_dependencies(
            tuple(base for base, _effects in source_rows)
        )
        target_basis = _reduced_binary_span(base for base, _effects in target_rows)
        symbolic_rows = set()
        for dependency in dependencies:
            effects_by_slot: dict[int, int] = collections.defaultdict(int)
            for row_index, (_base, effects) in enumerate(source_rows):
                if dependency >> row_index & 1:
                    for slot_index, _effect_block, effect in effects:
                        effects_by_slot[slot_index] ^= effect
            reduced_effects = tuple(
                (slot_index, reduced)
                for slot_index, effect in sorted(effects_by_slot.items())
                if (
                    reduced := _reduce_mod_binary_basis(
                        effect,
                        target_basis,
                    )
                )
            )
            if reduced_effects:
                symbolic_rows.add(reduced_effects)
        ordered_symbolic_rows = tuple(sorted(symbolic_rows))
        all_symbolic_rows.extend(ordered_symbolic_rows)
        prepared_components.append(
            _IsolatedTwoBlockComponent(
                source_block=source_block,
                target_block=target_block,
                symbolic_rows=ordered_symbolic_rows,
            )
        )

    equation_masks = _symbolic_obstruction_equation_masks(tuple(all_symbolic_rows))
    return _PreparedIsolatedTwoBlockObstruction(
        components=tuple(
            sorted(
                prepared_components,
                key=lambda component: (
                    component.source_block,
                    component.target_block,
                ),
            )
        ),
        equation_masks=equation_masks,
        active_slot_mask=sum(
            {
                1 << slot_index
                for component in prepared_components
                for row in component.symbolic_rows
                for slot_index, _effect in row
            }
        ),
    )


def _isolated_two_block_rank_defect(
    prepared: _PreparedIsolatedTwoBlockObstruction,
    tail: int,
) -> int:
    """Return the exact ideal-rank excess over the homogeneous block matrix."""

    defect = 0
    for component in prepared.components:
        rows = []
        for effects in component.symbolic_rows:
            row = 0
            for slot_index, effect in effects:
                if tail >> slot_index & 1:
                    row ^= effect
            rows.append(row)
        defect += _binary_rank(rows)
    return defect


def _gf2_prepare_filtered_rank_generic(
    templates: tuple[RowTemplate, ...],
) -> GF2PreparedFilteredRank:
    """Generic preparation without assumptions on coordinate support."""

    fixed = [base for base, effects in templates if not effects]
    remaining = [(base, effects) for base, effects in templates if effects]
    while True:
        basis = _reduced_binary_span(fixed)
        promoted = []
        residual = []
        for base, effects in remaining:
            if not _reduce_effects_mod_binary_basis(effects, basis):
                promoted.append(base)
            else:
                residual.append((base, effects))
        if not promoted:
            break
        fixed.extend(promoted)
        remaining = residual

    reduced_templates = set()
    for base, effects in remaining:
        reduced_templates.add(
            (
                _reduce_mod_binary_basis(base, basis),
                _reduce_effects_mod_binary_basis(effects, basis),
            )
        )
    return GF2PreparedFilteredRank(
        fixed_basis=basis,
        variable_templates=tuple(sorted(reduced_templates)),
    )


def _gf2_prepare_filtered_rank_in_blocks(
    templates: tuple[RowTemplate, ...],
    coordinate_blocks: tuple[tuple[int, int], ...],
) -> GF2PreparedFilteredRank | None:
    """Prepare in certified direct-sum coordinate blocks, or decline."""

    ordered_blocks = tuple(
        (offset, offset + width, index, (1 << width) - 1)
        for index, (offset, width) in enumerate(coordinate_blocks)
    )
    starts = tuple(row[0] for row in ordered_blocks)

    def locate(value: int) -> tuple[int, int] | None:
        if not value:
            return (-1, 0)
        position = (
            bisect_right(
                starts,
                value.bit_length() - 1,
            )
            - 1
        )
        if position < 0:
            return None
        offset, end, block_index, local_mask = ordered_blocks[position]
        if value.bit_length() - 1 >= end or value & ~(local_mask << offset):
            return None
        return block_index, value >> offset

    occupied_blocks = set()
    for base, effects in templates:
        located_base = locate(base)
        if located_base is None:
            return None
        if located_base[0] >= 0:
            occupied_blocks.add(located_base[0])
        effect_blocks: dict[int, int] = {}
        for slot_index, effect in effects:
            located_effect = locate(effect)
            if located_effect is None:
                return None
            block_index = located_effect[0]
            if block_index < 0:
                continue
            previous_block = effect_blocks.setdefault(
                slot_index,
                block_index,
            )
            if previous_block != block_index:
                return None
            occupied_blocks.add(block_index)
    if len(occupied_blocks) < 2:
        return None

    fixed_by_block: dict[int, list[int]] = collections.defaultdict(list)
    remaining = []
    for base, effects in templates:
        if effects:
            remaining.append((base, effects))
            continue
        located = locate(base)
        if located is None:
            return None
        block_index, local = located
        if block_index >= 0:
            fixed_by_block[block_index].append(local)

    local_bases: dict[int, tuple[int, ...]] = {}
    while True:
        local_bases = {
            block_index: _reduced_binary_span(rows)
            for block_index, rows in fixed_by_block.items()
        }

        def reduce_value(value: int) -> int | None:
            located = locate(value)
            if located is None:
                return None
            block_index, local = located
            if block_index < 0:
                return 0
            reduced = _reduce_mod_binary_basis(
                local,
                local_bases.get(block_index, ()),
            )
            return reduced << coordinate_blocks[block_index][0]

        promoted = []
        residual = []
        for base, effects in remaining:
            effects_by_slot: dict[int, int] = collections.defaultdict(int)
            for slot_index, effect in effects:
                reduced = reduce_value(effect)
                if reduced is None:
                    return None
                effects_by_slot[slot_index] ^= reduced
            reduced_effects = tuple(
                (slot_index, effect)
                for slot_index, effect in sorted(effects_by_slot.items())
                if effect
            )
            if reduced_effects:
                residual.append((base, reduced_effects))
            else:
                promoted.append(base)
        if not promoted:
            remaining = residual
            break
        for base in promoted:
            located = locate(base)
            if located is None:
                return None
            block_index, local = located
            if block_index >= 0:
                fixed_by_block[block_index].append(local)
        remaining = residual

    fixed_basis = tuple(
        sorted(
            (
                local << coordinate_blocks[block_index][0]
                for block_index, basis in local_bases.items()
                for local in basis
            ),
            key=int.bit_length,
            reverse=True,
        )
    )
    reduced_templates = set()
    for base, effects in remaining:
        reduced_base = reduce_value(base)
        if reduced_base is None:
            return None
        reduced_templates.add((reduced_base, effects))
    return GF2PreparedFilteredRank(
        fixed_basis=fixed_basis,
        variable_templates=tuple(sorted(reduced_templates)),
    )


def gf2_prepare_filtered_rank(
    templates: tuple[RowTemplate, ...],
    *,
    coordinate_blocks: tuple[tuple[int, int], ...] | None = None,
) -> GF2PreparedFilteredRank:
    """Quotient an affine row family by every constant row available.

    A row whose tail effects already lie in the fixed span contributes its
    base vector independently of the tail assignment, so it can itself be
    promoted to that span. Iterating this exact reduction leaves only the
    genuinely tail-dependent quotient rows.

    Callers may declare disjoint ``(offset, width)`` coordinate blocks. The
    faster direct-sum reduction is used only after its row support is
    certified; otherwise the unrestricted exact calculation is used.
    """

    if coordinate_blocks is not None:
        if not coordinate_blocks:
            raise ValueError("coordinate_blocks must be nonempty")
        try:
            checked_blocks = tuple(
                sorted((offset, width) for offset, width in coordinate_blocks)
            )
        except (TypeError, ValueError) as error:
            raise ValueError("coordinate blocks must be offset-width pairs") from error
        previous_end = -1
        for offset, width in checked_blocks:
            if (
                not isinstance(offset, int)
                or isinstance(offset, bool)
                or not isinstance(width, int)
                or isinstance(width, bool)
                or offset < 0
                or width <= 0
            ):
                raise ValueError(
                    "coordinate blocks need nonnegative offsets and positive widths"
                )
            if offset < previous_end:
                raise ValueError("coordinate blocks must not overlap")
            previous_end = offset + width
        prepared = _gf2_prepare_filtered_rank_in_blocks(
            templates,
            checked_blocks,
        )
        if prepared is not None:
            return prepared
    return _gf2_prepare_filtered_rank_generic(templates)


def _prepared_filtered_quotient_signature(
    prepared: GF2PreparedFilteredRank,
    tail: int,
) -> tuple[int, ...]:
    """Return the residual ideal row space modulo the fixed ideal span."""

    rows = []
    for base, effects in prepared.variable_templates:
        row = base
        for slot_index, effect in effects:
            if tail >> slot_index & 1:
                row ^= effect
        rows.append(row)
    return _reduced_binary_span(rows)


def _lift_prepared_filtered_signature(
    prepared: GF2PreparedFilteredRank,
    quotient_signature: tuple[int, ...],
) -> tuple[int, ...]:
    """Lift a quotient signature to the canonical full ideal signature."""

    adjusted_fixed = []
    for fixed_row in prepared.fixed_basis:
        row = fixed_row
        for quotient_row in quotient_signature:
            pivot = quotient_row.bit_length() - 1
            if row >> pivot & 1:
                row ^= quotient_row
        adjusted_fixed.append(row)
    return tuple(
        sorted(
            (*adjusted_fixed, *quotient_signature),
            key=int.bit_length,
            reverse=True,
        )
    )


def _prepared_filtered_truncated_dimension(
    arrows: tuple[int, int],
    prepared: GF2PreparedFilteredRank,
    tail: int,
    max_degree: int,
) -> int:
    rows = []
    for base, effects in prepared.variable_templates:
        row = base
        for slot_index, effect in effects:
            if tail >> slot_index & 1:
                row ^= effect
        rows.append(row)
    ideal_rank = prepared.fixed_rank + _binary_rank(rows)
    ambient = _block_offsets(arrows, max_degree)[1]
    return 2 + sum(arrows) + ambient - ideal_rank


def filtered_ideal_signature(
    templates: tuple[RowTemplate, ...],
    tail: int,
) -> tuple[int, ...]:
    """Return the canonical truncated ideal row space for one tail."""

    if not isinstance(tail, int) or isinstance(tail, bool) or tail < 0:
        raise ValueError("tail must be a nonnegative integer")
    rows = []
    for base, effects in templates:
        row = base
        for slot_index, effect in effects:
            if tail >> slot_index & 1:
                row ^= effect
        rows.append(row)
    return _reduced_binary_span(rows)


def filtered_truncated_dimension(
    arrows: tuple[int, int],
    templates: tuple[RowTemplate, ...],
    tail: int,
    max_degree: int,
) -> int:
    """Evaluate one tail's quotient dimension through ``max_degree``."""

    if not isinstance(tail, int) or isinstance(tail, bool) or tail < 0:
        raise ValueError("tail must be a nonnegative integer")
    rows = []
    for base, effects in templates:
        row = base
        for slot_index, effect in effects:
            if tail >> slot_index & 1:
                row ^= effect
        rows.append(row)
    ideal_rank = _binary_rank(rows)
    ambient = _block_offsets(arrows, max_degree)[1]
    return 2 + sum(arrows) + ambient - ideal_rank


def _iter_tail_extensions(
    candidates: tuple[int, ...],
    coordinate_basis: tuple[int, ...],
):
    """Yield one disjoint coordinate extension at a time."""

    coordinate_mask = sum(coordinate_basis)
    if any(candidate & coordinate_mask for candidate in candidates):
        raise RuntimeError("stagewise tail branches overlap")
    for candidate in candidates:
        for extension in _iter_binary_span_values(coordinate_basis):
            yield candidate | extension


def _binary_linear_combination(
    basis: tuple[int, ...],
    coefficients: int,
) -> int:
    value = 0
    while coefficients:
        bit = coefficients & -coefficients
        value ^= basis[bit.bit_length() - 1]
        coefficients ^= bit
    return value


def _iter_binary_span_values(basis: tuple[int, ...]):
    """Yield a binary span in historical coefficient order."""

    value = 0
    yield value
    for coefficients in range(1, 1 << len(basis)):
        changed = coefficients ^ (coefficients - 1)
        while changed:
            bit = changed & -changed
            value ^= basis[bit.bit_length() - 1]
            changed ^= bit
        yield value


def _binary_span_values(basis: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(_iter_binary_span_values(basis))


def _binary_span_equation_kernel(
    basis: tuple[int, ...],
    equations: tuple[int, ...],
) -> tuple[int, ...]:
    """Return parameter vectors whose combinations satisfy ``equations``."""

    parameter_equations = tuple(
        sum(
            ((basis_vector & equation).bit_count() % 2) << index
            for index, basis_vector in enumerate(basis)
        )
        for equation in equations
    )
    return gf2_nullspace(
        parameter_equations,
        len(basis),
    )


def _fixed_chart_tail_family_reduction(
    arrows: tuple[int, int],
    prepared: GF2PreparedFilteredRank,
    input_basis: tuple[int, ...],
    *,
    degree: int,
    expected_quotient_dimension: int,
) -> tuple[
    tuple[int, ...] | None,
    GF2NonlinearFlatRankCore | None,
]:
    """Reduce a linear tail family before any ambient-cube enumeration.

    The fixed-chart kernel detects a linear flat locus.  Independently, the
    active/inactive split gives the complete rank distribution when its active
    cube is modest.  Exceeding that optimization budget returns no core; the
    caller then falls through to exact streaming enumeration.
    """

    from .filtered_tail_charts import (
        GF2FlatChartWorkLimitExceeded,
        GF2FlatChartWorkLimits,
        gf2_linear_flat_kernel,
        gf2_nonlinear_flat_rank_core,
        gf2_transform_tail_templates,
    )

    ambient = _block_offsets(arrows, degree)[1]
    target_rank = (
        2 + sum(arrows) + ambient - expected_quotient_dimension - prepared.fixed_rank
    )
    transformed = gf2_transform_tail_templates(
        prepared.variable_templates,
        input_basis,
    )
    parameter_kernel, _audit = gf2_linear_flat_kernel(
        transformed,
        target_rank,
        len(input_basis),
    )
    tail_kernel = (
        None
        if parameter_kernel is None
        else tuple(
            _binary_linear_combination(input_basis, coefficients)
            for coefficients in reversed(parameter_kernel)
        )
    )
    if parameter_kernel is not None and len(_reduced_binary_span(tail_kernel)) != len(
        parameter_kernel
    ):
        raise RuntimeError("a fixed-chart tail kernel lost dimension")
    try:
        core = gf2_nonlinear_flat_rank_core(
            transformed,
            input_basis=input_basis,
            target_rank=target_rank,
            limits=GF2FlatChartWorkLimits(),
        )
    except GF2FlatChartWorkLimitExceeded:
        core = None
    return tail_kernel, core


def _flat_core_dimension_distribution(
    core: GF2NonlinearFlatRankCore,
    *,
    expected_quotient_dimension: int,
    input_count: int,
) -> collections.Counter[int]:
    """Lift an active-cube rank distribution across its inactive fiber."""

    multiplicity = 1 << core.inactive_parameter_dimension
    distribution: collections.Counter[int] = collections.Counter()
    for residual_rank, count in core.rank_distribution:
        dimension = expected_quotient_dimension - (
            residual_rank - core.target_residual_rank
        )
        if dimension > expected_quotient_dimension:
            raise RuntimeError("a filtered quotient exceeded its homogeneous prefix")
        distribution[dimension] += count * multiplicity
    if sum(distribution.values()) != input_count:
        raise RuntimeError("the active/inactive rank census has the wrong size")
    return distribution


def _flat_core_survivor_family(
    core: GF2NonlinearFlatRankCore,
) -> tuple[tuple[int, ...] | None, tuple[int, ...] | None]:
    """Return an exact linear basis or explicit graph-times-fiber points."""

    basis = _flat_core_linear_survivor_basis(core)
    if basis is not None:
        return basis, None
    flat_active_tails = tuple(
        _binary_linear_combination(core.active_tail_basis, state)
        for state in core.flat_active_states
    )
    inactive_tails = tuple(_iter_binary_span_values(core.inactive_tail_basis))
    candidates = tuple(
        active_tail ^ inactive_tail
        for active_tail in flat_active_tails
        for inactive_tail in inactive_tails
    )
    expected_count = len(core.flat_active_states) << core.inactive_parameter_dimension
    if len(candidates) != expected_count:
        raise RuntimeError("the active/inactive survivor family is malformed")
    return None, candidates


def _flat_core_linear_survivor_basis(
    core: GF2NonlinearFlatRankCore,
) -> tuple[int, ...] | None:
    """Return the full flat basis exactly when the active flat set is linear."""

    flat_active_tails = tuple(
        _binary_linear_combination(core.active_tail_basis, state)
        for state in core.flat_active_states
    )
    flat_active_basis = _reduced_binary_span(flat_active_tails)
    if len(flat_active_tails) != 1 << len(flat_active_basis):
        return None
    return _reduced_binary_span((*core.inactive_tail_basis, *flat_active_basis))


def _boolean_tail_chart_values(
    chart,
    *,
    order_columns: tuple[int, ...] | None = None,
) -> tuple[int, ...]:
    """Materialize a Boolean tail chart by a vectorized subset transform."""

    from .symbolic_recurrence import GF2BooleanTailChart

    if not isinstance(chart, GF2BooleanTailChart):
        raise TypeError("a Boolean tail chart was expected")
    if chart.parameter_count < 0:
        raise ValueError("parameter_count must be nonnegative")
    if any(
        monomial >> chart.parameter_count
        for polynomial in chart.tail_expressions
        for monomial in polynomial
    ):
        raise ValueError("a tail expression uses an undeclared parameter")
    if len(chart.tail_expressions) <= 64 and chart.parameter_count <= 30:
        import numpy as np

        values = np.zeros(1 << chart.parameter_count, dtype=np.uint64)
        for slot_index, polynomial in enumerate(chart.tail_expressions):
            tail_bit = np.uint64(1 << slot_index)
            for monomial in polynomial:
                values[monomial] ^= tail_bit
        for parameter in range(chart.parameter_count):
            step = 1 << parameter
            blocks = values.reshape(-1, 2 * step)
            blocks[:, step:] ^= blocks[:, :step]
        if order_columns is not None:
            if len(order_columns) != len(chart.tail_expressions):
                raise ValueError("the tail-order columns have the wrong size")
            keys = np.zeros(len(values), dtype=np.uint64)
            for slot_index, column in enumerate(order_columns):
                keys |= ((values >> slot_index) & 1) * np.uint64(column)
            values = values[np.argsort(keys, kind="stable")]
        return tuple(int(value) for value in values)

    from .symbolic_recurrence import gf2_boolean_evaluate

    values = tuple(
        sum(
            gf2_boolean_evaluate(expression, assignment) << slot_index
            for slot_index, expression in enumerate(chart.tail_expressions)
        )
        for assignment in range(1 << chart.parameter_count)
    )
    if order_columns is None:
        return values
    if len(order_columns) != len(chart.tail_expressions):
        raise ValueError("the tail-order columns have the wrong size")
    return tuple(
        sorted(
            values,
            key=lambda tail: _tail_assignment_order_key(
                tail,
                order_columns,
            ),
        )
    )


def _boolean_tail_chart_flat_values(chart, locus) -> tuple[int, ...]:
    """Materialize an exact chart locus after a graph-chart miss."""

    from .symbolic_recurrence import gf2_boolean_evaluate

    active = locus.active_parameters
    flat = set(locus.flat_active_assignments)
    values = []
    for assignment in range(1 << chart.parameter_count):
        active_assignment = sum(
            ((assignment >> parameter) & 1) << position
            for position, parameter in enumerate(active)
        )
        if active_assignment not in flat:
            continue
        values.append(
            sum(
                gf2_boolean_evaluate(expression, assignment) << slot_index
                for slot_index, expression in enumerate(chart.tail_expressions)
            )
        )
    if len(values) != locus.flat_full_assignment_count:
        raise RuntimeError("the explicit Boolean chart locus has the wrong size")
    return tuple(values)


def _tail_assignment_order_columns(
    slots: tuple[FilteredTailSlot, ...],
) -> tuple[int, ...]:
    """Map tail bits to their historical stagewise-enumeration positions."""

    groups = tuple(
        tuple(index for index, slot in enumerate(slots) if slot.target_degree == degree)
        for degree in sorted({slot.target_degree for slot in slots})
    )
    columns = [0] * len(slots)
    offset = 0
    for group in reversed(groups):
        for position, index in enumerate(group):
            columns[index] = 1 << (offset + position)
        offset += len(group)
    return tuple(columns)


def _tail_assignment_order_key(
    tail: int,
    order_columns: tuple[int, ...],
) -> int:
    """Return the raw nested-loop position of one tail assignment."""

    key = 0
    remaining = tail
    while remaining:
        bit = remaining & -remaining
        key |= order_columns[bit.bit_length() - 1]
        remaining ^= bit
    return key


def _stagewise_flat_tail_census_uncached(
    arrows: tuple[int, int],
    layers: tuple[tuple[int, int], ...],
    minimal: BipartiteLayers,
    slots: tuple[FilteredTailSlot, ...],
    *,
    max_explicit_evaluations: int | None = None,
) -> StagewiseFlatTailCensus:
    """Return every tail preserving all prescribed radical-prefix ranks."""

    _validate_inputs(arrows, layers, minimal, slots)

    def _require_explicit_work(count: int, *, degree: int, path: str) -> None:
        # Every explicit enumeration path knows its exact evaluation count
        # before spending any work, so the refusal costs nothing.
        if max_explicit_evaluations is not None and count > max_explicit_evaluations:
            raise StagewiseFlatTailCensusWorkLimitExceeded(
                degree=degree,
                path=path,
                explicit_evaluations=count,
                limit=max_explicit_evaluations,
            )

    radical_zero_degree = len(layers) + 1
    first_target = min(
        (slot.target_degree for slot in slots),
        default=radical_zero_degree,
    )
    candidate_basis: tuple[int, ...] | None = ()
    candidates: tuple[int, ...] | None = None
    boolean_chart = None
    terminal_order_changed = False
    stages = []
    for degree in range(first_target, radical_zero_degree + 1):
        indices = tuple(
            index for index, slot in enumerate(slots) if slot.target_degree == degree
        )
        new_coordinate_basis = tuple(1 << index for index in indices)
        if boolean_chart is not None:
            from .symbolic_recurrence import gf2_boolean_extend_tail_chart

            boolean_chart = gf2_boolean_extend_tail_chart(
                boolean_chart,
                indices,
            )
            input_values = None
            input_basis = None
            input_count = 1 << boolean_chart.parameter_count
        elif candidate_basis is None:
            if candidates is None:
                raise RuntimeError("the explicit tail family is missing")
            input_values = _iter_tail_extensions(
                candidates,
                new_coordinate_basis,
            )
            input_basis = None
            input_count = len(candidates) << len(new_coordinate_basis)
        else:
            # The new coordinates vary in the inner loop of the historical
            # explicit product, so they are the low parameter bits.  Keeping
            # this order lets a later linear kernel reproduce the old
            # deterministic survivor order without enumerating rejected
            # assignments.
            input_basis = (*new_coordinate_basis, *candidate_basis)
            input_values = None
            input_count = 1 << len(input_basis)
        templates = filtered_ideal_row_templates(
            arrows,
            minimal,
            slots,
            degree,
        )
        expected = 2 + sum(sum(layer) for layer in layers[: min(degree, len(layers))])
        distribution: collections.Counter[int] = collections.Counter()
        if degree == first_target and indices:
            # At the first tail degree, every new tail occurs only in its
            # unmultiplied minimal relation.  Its lower-degree leading term
            # is independent modulo products of lower relations, so replacing
            # that row by its graph into the new degree preserves rank.
            if input_basis is None:
                candidates = tuple(input_values)
                candidate_basis = None
            else:
                candidate_basis = input_basis
                candidates = None
            boolean_chart = None
            survivor_count = input_count
            distribution[expected] = input_count
        else:
            prepared_rank = gf2_prepare_filtered_rank(
                templates,
                coordinate_blocks=tuple(_block_offsets(arrows, degree)[0].values()),
            )
            if boolean_chart is not None:
                from .filtered_tail_charts import (
                    GF2FlatChartWorkLimitExceeded,
                    GF2FlatChartWorkLimits,
                )
                from .symbolic_recurrence import (
                    GF2BooleanGraphChartUnavailable,
                    gf2_boolean_filtered_flat_rank_locus,
                    gf2_boolean_restrict_tail_chart,
                )

                try:
                    locus = gf2_boolean_filtered_flat_rank_locus(
                        arrow_counts=arrows,
                        minimal_relations=minimal,
                        slots=slots,
                        tail_expressions=boolean_chart.tail_expressions,
                        parameter_count=boolean_chart.parameter_count,
                        degree=degree,
                        expected_quotient_dimension=expected,
                        limits=GF2FlatChartWorkLimits(),
                    )
                except GF2FlatChartWorkLimitExceeded:
                    _require_explicit_work(
                        input_count,
                        degree=degree,
                        path="boolean-chart-materialization",
                    )
                    input_values = iter(_boolean_tail_chart_values(boolean_chart))
                    boolean_chart = None
                else:
                    multiplicity = 1 << (
                        locus.parameter_count - len(locus.active_parameters)
                    )
                    for residual_rank, count in locus.rank_distribution:
                        dimension = expected - (
                            residual_rank - locus.target_residual_rank
                        )
                        if dimension > expected:
                            raise RuntimeError(
                                "a filtered quotient exceeded its homogeneous prefix"
                            )
                        distribution[dimension] += count * multiplicity
                    if sum(distribution.values()) != input_count:
                        raise RuntimeError(
                            "the Boolean chart rank census has the wrong size"
                        )
                    survivor_count = locus.flat_full_assignment_count
                    try:
                        restricted = gf2_boolean_restrict_tail_chart(
                            boolean_chart,
                            locus,
                            maximum_projection_trials=(
                                GF2FlatChartWorkLimits().maximum_graph_projection_trials
                            ),
                        )
                    except (
                        GF2BooleanGraphChartUnavailable,
                        GF2FlatChartWorkLimitExceeded,
                    ):
                        _require_explicit_work(
                            input_count,
                            degree=degree,
                            path="boolean-chart-flat-materialization",
                        )
                        candidate_basis = None
                        candidates = _boolean_tail_chart_flat_values(
                            boolean_chart,
                            locus,
                        )
                        boolean_chart = None
                    else:
                        candidate_basis = None
                        candidates = () if restricted is None else None
                        boolean_chart = restricted
                    terminal_order_changed = True
                    stages.append(
                        StagewiseFlatTailStage(
                            degree=degree,
                            new_tail_slot_indices=indices,
                            input_branch_count=input_count,
                            expected_prefix_dimension=expected,
                            truncated_dimension_distribution=tuple(
                                sorted(distribution.items())
                            ),
                            survivor_count=survivor_count,
                            ideal_row_template_count=len(templates),
                        )
                    )
                    continue
            prepared_two_block = _prepare_isolated_two_block_obstruction(
                arrows,
                templates,
                degree,
            )
            if prepared_two_block is None:
                fixed_chart_basis = None
                flat_core = None
                if input_basis is not None:
                    fixed_chart_basis, flat_core = _fixed_chart_tail_family_reduction(
                        arrows,
                        prepared_rank,
                        input_basis,
                        degree=degree,
                        expected_quotient_dimension=expected,
                    )
                if flat_core is not None:
                    distribution = _flat_core_dimension_distribution(
                        flat_core,
                        expected_quotient_dimension=expected,
                        input_count=input_count,
                    )
                    survivor_count = (
                        len(flat_core.flat_active_states)
                        << flat_core.inactive_parameter_dimension
                    )
                    if fixed_chart_basis is not None:
                        if survivor_count != 1 << len(fixed_chart_basis):
                            raise RuntimeError(
                                "the fixed-chart kernel and active census disagree"
                            )
                        candidate_basis = fixed_chart_basis
                        candidates = None
                    else:
                        linear_basis = _flat_core_linear_survivor_basis(flat_core)
                        if linear_basis is not None:
                            candidate_basis = linear_basis
                            candidates = None
                            boolean_chart = None
                        elif not flat_core.flat_active_states:
                            candidate_basis = None
                            candidates = ()
                            boolean_chart = None
                        else:
                            from .filtered_tail_charts import (
                                GF2FlatChartWorkLimitExceeded,
                                GF2FlatChartWorkLimits,
                            )
                            from .symbolic_recurrence import (
                                GF2BooleanGraphChartUnavailable,
                                GF2BooleanTailChart,
                                gf2_boolean_tail_graph_chart,
                            )

                            flat_count = len(flat_core.flat_active_states)
                            graph_dimension = flat_count.bit_length() - 1
                            try:
                                if 1 << graph_dimension != flat_count:
                                    raise GF2BooleanGraphChartUnavailable(
                                        "the nonlinear flat locus does not have "
                                        "power-of-two cardinality"
                                    )
                                graph_family = gf2_boolean_tail_graph_chart(
                                    slots=slots,
                                    active_tail_basis=(flat_core.active_tail_basis),
                                    inactive_tail_basis=(flat_core.inactive_tail_basis),
                                    flat_active_states=(flat_core.flat_active_states),
                                    graph_input_dimension=graph_dimension,
                                    free_target_degrees=(),
                                    limits=GF2FlatChartWorkLimits(),
                                )
                            except (
                                GF2BooleanGraphChartUnavailable,
                                GF2FlatChartWorkLimitExceeded,
                            ):
                                candidate_basis, candidates = (
                                    _flat_core_survivor_family(flat_core)
                                )
                                boolean_chart = None
                            else:
                                boolean_chart = GF2BooleanTailChart(
                                    tail_expressions=(graph_family.tail_expressions),
                                    parameter_count=(graph_family.parameter_count),
                                )
                                candidate_basis = None
                                candidates = None
                        terminal_order_changed = True
                else:
                    if input_values is None:
                        if input_basis is None:
                            raise RuntimeError("the linear tail family is missing")
                        input_values = _iter_binary_span_values(input_basis)
                    _require_explicit_work(
                        input_count,
                        degree=degree,
                        path="streamed-rank",
                    )
                    survivors = []
                    counted_survivors = 0
                    for tail in input_values:
                        dimension = _prepared_filtered_truncated_dimension(
                            arrows,
                            prepared_rank,
                            tail,
                            degree,
                        )
                        distribution[dimension] += 1
                        if dimension == expected:
                            counted_survivors += 1
                            if fixed_chart_basis is None:
                                survivors.append(tail)
                        elif dimension > expected:
                            raise RuntimeError(
                                "a filtered quotient exceeded its homogeneous prefix"
                            )
                    survivor_count = counted_survivors
                    if fixed_chart_basis is not None:
                        if survivor_count != 1 << len(fixed_chart_basis):
                            raise RuntimeError(
                                "the streamed census disagrees with its "
                                "fixed-chart kernel"
                            )
                        candidate_basis = fixed_chart_basis
                        candidates = None
                    elif input_basis is not None and survivor_count == input_count:
                        candidate_basis = input_basis
                        candidates = None
                    else:
                        candidate_basis = None
                        candidates = tuple(survivors)
                    if sum(distribution.values()) != input_count:
                        raise RuntimeError(
                            "the streamed rank census has the wrong size"
                        )
            else:
                zero_dimension = _prepared_filtered_truncated_dimension(
                    arrows,
                    prepared_rank,
                    0,
                    degree,
                )
                if zero_dimension != expected:
                    raise RuntimeError(
                        "the homogeneous filtered prefix has the wrong dimension"
                    )
                if input_basis is not None:
                    parameter_kernel = _binary_span_equation_kernel(
                        input_basis,
                        prepared_two_block.equation_masks,
                    )
                    candidate_basis = tuple(
                        _binary_linear_combination(
                            input_basis,
                            coefficients,
                        )
                        for coefficients in reversed(parameter_kernel)
                    )
                    if len(_reduced_binary_span(candidate_basis)) != len(
                        parameter_kernel
                    ):
                        raise RuntimeError(
                            "the linear obstruction kernel lost dimension"
                        )
                    candidates = None
                    survivor_count = 1 << len(candidate_basis)
                    effective_basis = _reduced_binary_span(
                        vector & prepared_two_block.active_slot_mask
                        for vector in input_basis
                    )
                    multiplicity = 1 << (len(input_basis) - len(effective_basis))
                    _require_explicit_work(
                        1 << len(effective_basis),
                        degree=degree,
                        path="two-block-effective-span",
                    )
                    for effective_tail in _iter_binary_span_values(effective_basis):
                        defect = _isolated_two_block_rank_defect(
                            prepared_two_block,
                            effective_tail,
                        )
                        distribution[expected - defect] += multiplicity
                    if sum(distribution.values()) != input_count:
                        raise RuntimeError(
                            "the linear obstruction distribution has the wrong size"
                        )
                else:
                    if input_values is None:
                        raise RuntimeError("the explicit tail family is missing")
                    _require_explicit_work(
                        input_count,
                        degree=degree,
                        path="two-block-streamed-rank",
                    )
                    defect_cache = {}
                    survivors = []
                    for tail in input_values:
                        effective_tail = tail & prepared_two_block.active_slot_mask
                        defect = defect_cache.get(effective_tail)
                        if defect is None:
                            defect = _isolated_two_block_rank_defect(
                                prepared_two_block,
                                effective_tail,
                            )
                            defect_cache[effective_tail] = defect
                        dimension = expected - defect
                        distribution[dimension] += 1
                        if dimension == expected:
                            survivors.append(tail)
                    survivor_count = len(survivors)
                    candidate_basis = None
                    candidates = tuple(survivors)
        stages.append(
            StagewiseFlatTailStage(
                degree=degree,
                new_tail_slot_indices=indices,
                input_branch_count=input_count,
                expected_prefix_dimension=expected,
                truncated_dimension_distribution=tuple(sorted(distribution.items())),
                survivor_count=survivor_count,
                ideal_row_template_count=len(templates),
            )
        )
    if boolean_chart is not None:
        terminal_count = 1 << boolean_chart.parameter_count
    elif candidate_basis is not None:
        terminal_count = 1 << len(candidate_basis)
    else:
        terminal_count = len(candidates) if candidates is not None else 0
    _require_explicit_work(
        terminal_count,
        degree=radical_zero_degree,
        path="terminal-materialization",
    )
    terminal_flat_tails = None
    if boolean_chart is not None:
        terminal_flat_tails = _boolean_tail_chart_values(
            boolean_chart,
            order_columns=_tail_assignment_order_columns(slots),
        )
        terminal_values = iter(())
    elif candidate_basis is not None:
        terminal_values = _iter_binary_span_values(candidate_basis)
    elif candidates is not None:
        terminal_values = iter(candidates)
    else:
        raise RuntimeError("the terminal tail family is missing")
    if terminal_flat_tails is None:
        if terminal_order_changed:
            order_columns = _tail_assignment_order_columns(slots)
            terminal_flat_tails = tuple(
                sorted(
                    terminal_values,
                    key=lambda tail: _tail_assignment_order_key(
                        tail,
                        order_columns,
                    ),
                )
            )
        else:
            terminal_flat_tails = tuple(terminal_values)
    return StagewiseFlatTailCensus(
        raw_tail_assignment_count=1 << len(slots),
        terminal_flat_tails=terminal_flat_tails,
        stages=tuple(stages),
    )


# The census is recomputed with identical inputs by the compact-cover audit
# immediately after a fresh profile computation writes its artifact.  A small
# process-local memo lets that same-process audit reuse the exact object; the
# audit still compares the artifact's recorded census against this canonical
# value bit for bit.  Oversized results are never retained so the memo cannot
# grow past a few hundred megabytes even in pathological profiles.
_CENSUS_MEMO: collections.OrderedDict[
    tuple[object, ...],
    StagewiseFlatTailCensus,
] = collections.OrderedDict()
_CENSUS_MEMO_MAX_ENTRIES = 256
_CENSUS_MEMO_MAX_TAILS_PER_ENTRY = 50_000


def stagewise_flat_tail_census(
    arrows: tuple[int, int],
    layers: tuple[tuple[int, int], ...],
    minimal: BipartiteLayers,
    slots: tuple[FilteredTailSlot, ...],
    *,
    max_explicit_evaluations: int | None = None,
) -> StagewiseFlatTailCensus:
    """Return every tail preserving all prescribed radical-prefix ranks."""

    # The memo key excludes the work cap on purpose: a completed census is
    # exact regardless of the cap it ran under, and a cap refusal stores
    # nothing, so hits are always sound.
    key = (arrows, layers, minimal, slots)
    cached = _CENSUS_MEMO.get(key)
    if cached is not None:
        _CENSUS_MEMO.move_to_end(key)
        return cached
    census = _stagewise_flat_tail_census_uncached(
        arrows,
        layers,
        minimal,
        slots,
        max_explicit_evaluations=max_explicit_evaluations,
    )
    if len(census.terminal_flat_tails) <= _CENSUS_MEMO_MAX_TAILS_PER_ENTRY:
        _CENSUS_MEMO[key] = census
        while len(_CENSUS_MEMO) > _CENSUS_MEMO_MAX_ENTRIES:
            _CENSUS_MEMO.popitem(last=False)
    return census
