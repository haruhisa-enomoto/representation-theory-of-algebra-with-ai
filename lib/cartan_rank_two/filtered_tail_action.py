"""Exact filtered arrow actions and dual-annihilator ideal classes."""

from __future__ import annotations

from collections.abc import Callable, Iterable, Iterator, Sequence
from dataclasses import dataclass, field
from functools import lru_cache
from typing import TYPE_CHECKING, Literal

from .cubic_lines import gf2_dual_action_to_primal_columns
from .flags import bipartite_words, gf2_primal_representatives_dual_to
from .gf2 import (
    GF2QuotientSyndromeBatch,
    gf2_canonical_basis,
    gf2_dot_product_syndromes,
    gf2_standard_basis,
)
from .filtered_tail_rank import (
    BipartiteLayers,
    FilteredTailSlot,
    _binary_linear_combination,
    _lift_prepared_filtered_signature,
    _reduce_mod_binary_basis,
    _reduced_binary_span,
    filtered_ideal_row_templates,
    gf2_prepare_filtered_rank,
)

if TYPE_CHECKING:
    from .flag_orbits import (
        GF2BipartiteFlagOrbit,
        GF2BipartiteGroupElement,
    )


GF2PathWord = tuple[int, ...]
GF2ArrowImage = tuple[GF2PathWord, ...]
GF2BipartiteArrowImages = tuple[
    tuple[GF2ArrowImage, ...],
    tuple[GF2ArrowImage, ...],
]
FilteredArrowActionKind = Literal[
    "homogeneous_stabilizer",
    "filtered_arrow_lift",
]
FilteredSignature = tuple[int, ...]


class _LazySignatureSequence(Sequence[FilteredSignature]):
    """Compute indexed signatures on demand and materialize only on iteration."""

    def __init__(
        self,
        count: int,
        builder: Callable[[int], FilteredSignature],
    ) -> None:
        self._count = count
        self._builder = builder
        self._materialized: tuple[FilteredSignature, ...] | None = None
        self._last_index: int | None = None
        self._last_value: FilteredSignature | None = None

    def __len__(self) -> int:
        return self._count

    def __getitem__(
        self,
        index: int | slice,
    ) -> FilteredSignature | tuple[FilteredSignature, ...]:
        if isinstance(index, slice):
            return tuple(
                self[position]
                for position in range(*index.indices(self._count))
            )
        if index < 0:
            index += self._count
        if not 0 <= index < self._count:
            raise IndexError(index)
        if self._materialized is not None:
            return self._materialized[index]
        if self._last_index == index and self._last_value is not None:
            return self._last_value
        value = self._builder(index)
        self._last_index = index
        self._last_value = value
        return value

    def __iter__(self) -> Iterator[FilteredSignature]:
        if self._materialized is None:
            self._materialized = tuple(
                self._builder(index) for index in range(self._count)
            )
        return iter(self._materialized)


@dataclass(frozen=True)
class FilteredArrowActionGenerator:
    """One generator of the vertex-fixing filtered arrow action."""

    name: str
    kind: FilteredArrowActionKind
    arrow_images: GF2BipartiteArrowImages
    dual_arrow_change: GF2BipartiteGroupElement | None = None
    degree: int | None = None
    start: int | None = None
    arrow_index: int | None = None
    quotient_basis_index: int | None = None
    lift_bits: int | None = None


@dataclass(frozen=True)
class FilteredIdealClassSpace:
    """Exact ideal classes with lazily reconstructed signatures."""

    arrows: tuple[int, int]
    max_degree: int
    ambient_dimension: int
    fixed_ideal_basis: FilteredSignature
    quotient_coordinates: tuple[int, ...]
    quotient_signatures: Sequence[FilteredSignature]
    ideal_signatures: Sequence[FilteredSignature]
    equality_classes: tuple[tuple[int, ...], ...]
    annihilator_signatures: Sequence[FilteredSignature]
    _quotient_syndrome_builder: Callable[
        [int, tuple[int, ...]],
        GF2QuotientSyndromeBatch,
    ] = field(repr=False, compare=False)

    @property
    def class_count(self) -> int:
        return len(self.equality_classes)

    @property
    def representatives(self) -> tuple[int, ...]:
        return tuple(row[0] for row in self.equality_classes)

    def quotient_syndromes(
        self,
        class_index: int,
        polynomials: Iterable[int],
    ) -> GF2QuotientSyndromeBatch:
        """Evaluate the exact quotient map for one filtered ideal class."""

        if (
            not isinstance(class_index, int)
            or isinstance(class_index, bool)
            or not 0 <= class_index < self.class_count
        ):
            raise IndexError(class_index)
        values = tuple(dict.fromkeys(polynomials))
        if any(
            not isinstance(value, int)
            or isinstance(value, bool)
            or not 0 <= value < 1 << self.ambient_dimension
            for value in values
        ):
            raise ValueError(
                "a quotient-syndrome polynomial lies outside the ambient"
            )
        return self._quotient_syndrome_builder(
            class_index,
            values,
        )


def _identity_arrow_images(
    arrows: tuple[int, int],
) -> GF2BipartiteArrowImages:
    return (
        tuple(((index,),) for index in range(arrows[0])),
        tuple(((index,),) for index in range(arrows[1])),
    )


def _linear_arrow_images(
    element: GF2BipartiteGroupElement,
) -> GF2BipartiteArrowImages:
    answer = []
    for dual_matrix in element:
        primal_matrix = gf2_dual_action_to_primal_columns(dual_matrix)
        answer.append(
            tuple(
                tuple(
                    (target_index,)
                    for target_index in range(len(primal_matrix))
                    if column >> target_index & 1
                )
                for column in primal_matrix
            )
        )
    return (answer[0], answer[1])


def _elementary_lift_arrow_images(
    arrows: tuple[int, int],
    *,
    start: int,
    arrow_index: int,
    degree: int,
    lift_bits: int,
) -> GF2BipartiteArrowImages:
    images = [
        [((index,),) for index in range(arrows[vertex])] for vertex in (0, 1)
    ]
    lifted = set(images[start][arrow_index])
    for path_index, word in enumerate(bipartite_words(arrows, start, degree)):
        if lift_bits >> path_index & 1:
            if word in lifted:
                lifted.remove(word)
            else:
                lifted.add(word)
    images[start][arrow_index] = tuple(sorted(lifted))
    return (tuple(images[0]), tuple(images[1]))


def gf2_filtered_arrow_action_generators(
    orbit: GF2BipartiteFlagOrbit,
    arrows: tuple[int, int],
    *,
    max_degree: int | None = None,
) -> tuple[FilteredArrowActionGenerator, ...]:
    """Return complete generators for the vertex-fixing filtered action.

    The homogeneous part is the stored quotient-dual flag stabilizer,
    converted componentwise to its inverse-transpose primal arrow action.
    The unipotent part consists of every elementary lift of every arrow by a
    basis representative of each odd-degree quotient layer from degree three
    through the final nonzero layer.

    ``orbit`` is expected to come from the exact flag-orbit enumerator.  A
    trailing radical-zero layer is allowed.  ``max_degree`` declares the
    truncated path range on which the images will be used and may not omit a
    nonzero quotient layer.
    """

    from .flag_orbits import (
        GF2BipartiteFlagOrbit,
        gf2_bipartite_arrow_change_order,
        gf2_generated_bipartite_group_order,
        gf2_transform_bipartite_signature,
    )

    if not isinstance(orbit, GF2BipartiteFlagOrbit):
        raise ValueError("orbit must be a GF2BipartiteFlagOrbit")
    arrows = tuple(arrows)
    group_order = gf2_bipartite_arrow_change_order(arrows)
    try:
        raw_signature = tuple(orbit.signature)
        if not raw_signature or any(
            len(layer) != 2 for layer in raw_signature
        ):
            raise ValueError(
                "the orbit signature must be nonempty and bipartite"
            )
        signature = tuple(
            (tuple(layer[0]), tuple(layer[1]))
            for layer in raw_signature
        )
    except (IndexError, TypeError) as error:
        raise ValueError("the orbit signature must be bipartite") from error
    if signature[0] != (
        gf2_standard_basis(arrows[0]),
        gf2_standard_basis(arrows[1]),
    ):
        raise ValueError("the degree-one signature does not match the arrows")
    for degree, layer in enumerate(signature, start=1):
        for start in (0, 1):
            width = len(bipartite_words(arrows, start, degree))
            basis = layer[start]
            if any(
                not isinstance(value, int)
                or isinstance(value, bool)
                or value <= 0
                or value >= 1 << width
                for value in basis
            ) or (degree > 1 and gf2_canonical_basis(basis) != basis):
                raise ValueError("the orbit signature has an invalid layer")
    nonzero_degrees = tuple(
        degree for degree, layer in enumerate(signature, start=1) if any(layer)
    )
    final_nonzero_degree = nonzero_degrees[-1]
    if any(
        not any(signature[degree - 1])
        for degree in range(1, final_nonzero_degree)
    ):
        raise ValueError("the orbit signature vanishes before its final layer")
    if max_degree is None:
        max_degree = final_nonzero_degree
    if (
        not isinstance(max_degree, int)
        or isinstance(max_degree, bool)
        or not final_nonzero_degree <= max_degree <= len(signature)
    ):
        raise ValueError(
            "max_degree must cover the signature through its final nonzero layer"
        )
    if (
        not isinstance(orbit.raw_weight, int)
        or isinstance(orbit.raw_weight, bool)
        or orbit.raw_weight < 1
        or not isinstance(orbit.stabilizer_order, int)
        or isinstance(orbit.stabilizer_order, bool)
        or orbit.stabilizer_order < 1
        or orbit.raw_weight * orbit.stabilizer_order != group_order
    ):
        raise ValueError("the orbit has inconsistent orbit-stabilizer data")
    try:
        raw_generators = tuple(orbit.stabilizer_generators)
        if any(len(element) != 2 for element in raw_generators):
            raise ValueError(
                "a homogeneous stabilizer generator must have two blocks"
            )
        stabilizer_generators = tuple(
            (
                tuple(element[0]),
                tuple(element[1]),
            )
            for element in raw_generators
        )
    except (IndexError, TypeError) as error:
        raise ValueError(
            "the homogeneous stabilizer generators are malformed"
        ) from error
    if gf2_generated_bipartite_group_order(
        stabilizer_generators,
        arrows,
    ) != orbit.stabilizer_order or any(
        gf2_transform_bipartite_signature(signature, element) != signature
        for element in stabilizer_generators
    ):
        raise ValueError("the orbit has incomplete or invalid stabilizer data")

    identity = _identity_arrow_images(arrows)
    rows = []
    for generator_index, element in enumerate(
        stabilizer_generators,
        start=1,
    ):
        images = _linear_arrow_images(element)
        if images == identity:
            raise ValueError(
                "the homogeneous stabilizer contains the identity"
            )
        rows.append(
            FilteredArrowActionGenerator(
                name=f"homogeneous-{generator_index}",
                kind="homogeneous_stabilizer",
                arrow_images=images,
                dual_arrow_change=element,
            )
        )

    for degree in range(3, final_nonzero_degree + 1, 2):
        for start in (0, 1):
            lifts = gf2_primal_representatives_dual_to(
                signature[degree - 1][start],
                len(bipartite_words(arrows, start, degree)),
            )
            for arrow_index in range(arrows[start]):
                for quotient_basis_index, lift_bits in enumerate(lifts):
                    rows.append(
                        FilteredArrowActionGenerator(
                            name=(
                                f"lift-d{degree}-s{start}-a{arrow_index}-"
                                f"q{quotient_basis_index}"
                            ),
                            kind="filtered_arrow_lift",
                            arrow_images=_elementary_lift_arrow_images(
                                arrows,
                                start=start,
                                arrow_index=arrow_index,
                                degree=degree,
                                lift_bits=lift_bits,
                            ),
                            degree=degree,
                            start=start,
                            arrow_index=arrow_index,
                            quotient_basis_index=quotient_basis_index,
                            lift_bits=lift_bits,
                        )
                    )
    return tuple(rows)


@lru_cache(maxsize=None)
def _path_offsets(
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
    offset, width = _path_offsets(arrows, max_degree)[0][(degree, start)]
    if bits < 0 or bits >= 1 << width:
        raise ValueError("path vector lies outside its block")
    return bits << offset


def annihilator_signature(
    ideal_signature: tuple[int, ...],
    ambient_dimension: int,
) -> tuple[int, ...]:
    """Return the canonical orthogonal complement of an RREF ideal basis."""

    pivot_rows = {
        int(row).bit_length() - 1: int(row) for row in ideal_signature
    }
    if len(pivot_rows) != len(ideal_signature):
        raise ValueError("ideal signature has repeated pivots")
    pivot_mask = sum(1 << pivot for pivot in pivot_rows)
    for pivot, row in pivot_rows.items():
        if row & pivot_mask != 1 << pivot:
            raise ValueError("ideal signature is not reduced")
    free = tuple(
        coordinate
        for coordinate in range(ambient_dimension)
        if not pivot_mask >> coordinate & 1
    )
    basis = gf2_canonical_basis(
        (1 << coordinate)
        ^ sum(
            1 << pivot
            for pivot, row in pivot_rows.items()
            if row >> coordinate & 1
        )
        for coordinate in free
    )
    if len(basis) + len(ideal_signature) != ambient_dimension:
        raise RuntimeError("ideal annihilator has the wrong dimension")
    return basis


@dataclass(frozen=True)
class _FixedProjectionIdealChart:
    """A common pivot chart for an exact affine family of ideal spaces."""

    pivot_coordinates: tuple[int, ...]
    row_templates: tuple[
        tuple[int, tuple[tuple[int, int], ...]],
        ...,
    ]
    key_effects: tuple[tuple[int, int], ...]

    def rows_at(self, tail: int) -> FilteredSignature:
        return tuple(
            _evaluate_affine_row(base, effects, tail)
            for base, effects in self.row_templates
        )

    def key_at(self, tail: int) -> int:
        return _evaluate_affine_row(0, self.key_effects, tail)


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


def _canonical_basis_with_coefficients(
    vectors: Sequence[int],
) -> tuple[FilteredSignature, tuple[int, ...]]:
    """Reduce rows while retaining each result's input coefficients."""

    pivots: dict[int, tuple[int, int]] = {}
    for index, original in enumerate(vectors):
        value = original
        coefficients = 1 << index
        while value:
            pivot = value.bit_length() - 1
            old = pivots.get(pivot)
            if old is None:
                pivots[pivot] = (value, coefficients)
                break
            value ^= old[0]
            coefficients ^= old[1]
    ordered_pivots = sorted(pivots)
    for position, pivot in enumerate(ordered_pivots):
        row, coefficients = pivots[pivot]
        pivot_bit = 1 << pivot
        for higher_pivot in ordered_pivots[position + 1 :]:
            higher_row, higher_coefficients = pivots[higher_pivot]
            if higher_row & pivot_bit:
                pivots[higher_pivot] = (
                    higher_row ^ row,
                    higher_coefficients ^ coefficients,
                )
    descending = tuple(reversed(ordered_pivots))
    return (
        tuple(pivots[pivot][0] for pivot in descending),
        tuple(pivots[pivot][1] for pivot in descending),
    )


def _combine_affine_rows(
    templates: Sequence[
        tuple[int, tuple[tuple[int, int], ...]]
    ],
    coefficients: int,
) -> tuple[int, tuple[tuple[int, int], ...]]:
    base = 0
    effects: dict[int, int] = {}
    remaining = coefficients
    while remaining:
        bit = remaining & -remaining
        row_base, row_effects = templates[bit.bit_length() - 1]
        base ^= row_base
        for slot_index, effect in row_effects:
            effects[slot_index] = effects.get(slot_index, 0) ^ effect
        remaining ^= bit
    return (
        base,
        tuple(
            (slot_index, effect)
            for slot_index, effect in sorted(effects.items())
            if effect
        ),
    )


def _coordinates_in_reduced_basis(
    value: int,
    basis: FilteredSignature,
) -> int | None:
    coefficients = 0
    for index, row in enumerate(basis):
        pivot = row.bit_length() - 1
        if value >> pivot & 1:
            value ^= row
            coefficients ^= 1 << index
    return coefficients if not value else None


def _fixed_projection_ideal_chart(
    compact_templates: tuple[
        tuple[int, tuple[tuple[int, int], ...]],
        ...,
    ],
    tails: tuple[int, ...],
    *,
    ambient_dimension: int,
    expected_rank: int,
) -> tuple[
    _FixedProjectionIdealChart,
    tuple[tuple[int, ...], ...],
] | None:
    """Certify an affine ideal family in one tail-independent graph chart.

    The caller supplies nonempty validated tails and in-range compact rows.
    """

    if not 0 <= expected_rank <= ambient_dimension:
        return None
    effect_mask = 0
    for _base, effects in compact_templates:
        for _slot_index, effect in effects:
            effect_mask |= effect
    stable_mask = ((1 << ambient_dimension) - 1) ^ effect_mask
    stable_rows = tuple(
        base & stable_mask for base, _effects in compact_templates
    )
    stable_basis, stable_combinations = (
        _canonical_basis_with_coefficients(stable_rows)
    )
    if len(stable_basis) != expected_rank:
        return None
    chart_templates = tuple(
        _combine_affine_rows(compact_templates, coefficients)
        for coefficients in stable_combinations
    )
    pivot_coordinates = tuple(
        row.bit_length() - 1 for row in stable_basis
    )
    pivot_mask = sum(1 << pivot for pivot in pivot_coordinates)
    if any(
        base & stable_mask != stable_row
        or any(effect & stable_mask for _slot, effect in effects)
        for stable_row, (base, effects) in zip(
            stable_basis,
            chart_templates,
            strict=True,
        )
    ) or any(
        row & pivot_mask != 1 << pivot
        for row, pivot in zip(
            (base for base, _effects in chart_templates),
            pivot_coordinates,
            strict=True,
        )
    ):
        raise RuntimeError("the fixed-projection ideal chart is not reduced")

    anchor = tails[0]
    tail_directions = _reduced_binary_span(
        tail ^ anchor for tail in tails[1:]
    )
    for (base, effects), stable_row in zip(
        compact_templates,
        stable_rows,
        strict=True,
    ):
        coordinates = _coordinates_in_reduced_basis(
            stable_row,
            stable_basis,
        )
        if coordinates is None:
            return None
        chart_base, chart_effects = _combine_affine_rows(
            chart_templates,
            coordinates,
        )
        residual_effects: dict[int, int] = {}
        for slot_index, effect in effects:
            residual_effects[slot_index] = (
                residual_effects.get(slot_index, 0) ^ effect
            )
        for slot_index, effect in chart_effects:
            residual_effects[slot_index] = (
                residual_effects.get(slot_index, 0) ^ effect
            )
        checked_residual_effects = tuple(
            (slot_index, effect)
            for slot_index, effect in sorted(residual_effects.items())
            if effect
        )
        residual_base = base ^ chart_base
        if _evaluate_affine_row(
            residual_base,
            checked_residual_effects,
            anchor,
        ) or any(
            _evaluate_affine_row(
                0,
                checked_residual_effects,
                direction,
            )
            for direction in tail_directions
        ):
            return None

    key_effects: dict[int, int] = {}
    for row_index, (_base, effects) in enumerate(chart_templates):
        shift = row_index * ambient_dimension
        for slot_index, effect in effects:
            key_effects[slot_index] = (
                key_effects.get(slot_index, 0)
                ^ (effect << shift)
            )
    checked_key_effects = tuple(
        (slot_index, effect)
        for slot_index, effect in sorted(key_effects.items())
        if effect
    )
    chart = _FixedProjectionIdealChart(
        pivot_coordinates=pivot_coordinates,
        row_templates=chart_templates,
        key_effects=checked_key_effects,
    )
    key_direction_rank = len(
        _reduced_binary_span(
            chart.key_at(direction) for direction in tail_directions
        )
    )
    if key_direction_rank == len(tail_directions):
        equality_classes = tuple((tail,) for tail in tails)
    else:
        key_to_tails: dict[int, list[int]] = {}
        for tail in tails:
            key_to_tails.setdefault(chart.key_at(tail), []).append(tail)
        equality_classes = tuple(
            sorted(tuple(group) for group in key_to_tails.values())
        )
    return chart, equality_classes


def _annihilator_signature_from_pivoted_rows(
    rows: FilteredSignature,
    pivot_coordinates: tuple[int, ...],
    ambient_dimension: int,
) -> FilteredSignature:
    """Return the complement of rows with prescribed identity pivots."""

    if len(rows) != len(pivot_coordinates):
        raise RuntimeError("the pivoted ideal chart has the wrong rank")
    pivot_mask = sum(1 << pivot for pivot in pivot_coordinates)
    if len(set(pivot_coordinates)) != len(pivot_coordinates) or any(
        row & pivot_mask != 1 << pivot
        for row, pivot in zip(rows, pivot_coordinates, strict=True)
    ):
        raise RuntimeError("the pivoted ideal chart is not reduced")
    answer = gf2_canonical_basis(
        (1 << coordinate)
        ^ sum(
            1 << pivot
            for row, pivot in zip(
                rows,
                pivot_coordinates,
                strict=True,
            )
            if row >> coordinate & 1
        )
        for coordinate in range(ambient_dimension)
        if not pivot_mask >> coordinate & 1
    )
    if len(answer) + len(rows) != ambient_dimension:
        raise RuntimeError("the pivoted ideal annihilator has the wrong rank")
    return answer


def filtered_ideal_class_space(
    arrows: tuple[int, int],
    minimal: BipartiteLayers,
    slots: tuple[FilteredTailSlot, ...],
    tails: tuple[int, ...],
    *,
    max_degree: int,
    expected_quotient_dimension: int,
) -> FilteredIdealClassSpace:
    """Form exact ideal classes, reconstructing ambient signatures lazily."""

    tails = tuple(tails)
    if (
        not tails
        or any(
            not isinstance(tail, int)
            or isinstance(tail, bool)
            or not 0 <= tail < 1 << len(slots)
            for tail in tails
        )
        or len(tails) != len(set(tails))
    ):
        raise ValueError("tails must be a nonempty unique tuple")
    tails = tuple(sorted(tails))
    templates = filtered_ideal_row_templates(
        arrows,
        minimal,
        slots,
        max_degree,
    )
    ambient = _path_offsets(arrows, max_degree)[1]
    prepared = gf2_prepare_filtered_rank(
        templates,
        coordinate_blocks=tuple(
            _path_offsets(arrows, max_degree)[0].values()
        ),
    )
    fixed_pivot_rows = {
        row.bit_length() - 1: row for row in prepared.fixed_basis
    }
    fixed_pivot_mask = sum(1 << pivot for pivot in fixed_pivot_rows)
    if any(
        row & fixed_pivot_mask != 1 << pivot
        for pivot, row in fixed_pivot_rows.items()
    ):
        raise RuntimeError("the prepared fixed ideal basis is not reduced")
    free_coordinates = tuple(
        coordinate
        for coordinate in range(ambient)
        if not fixed_pivot_mask >> coordinate & 1
    )
    packed_coordinate = {
        coordinate: index
        for index, coordinate in enumerate(free_coordinates)
    }

    def pack(value: int) -> int:
        answer = 0
        remaining = value
        while remaining:
            bit = remaining & -remaining
            coordinate = bit.bit_length() - 1
            target = packed_coordinate.get(coordinate)
            if target is None:
                raise RuntimeError(
                    "a prepared quotient row retained a fixed pivot"
                )
            answer |= 1 << target
            remaining ^= bit
        return answer

    def expand(value: int) -> int:
        answer = 0
        remaining = value
        while remaining:
            bit = remaining & -remaining
            answer |= 1 << free_coordinates[bit.bit_length() - 1]
            remaining ^= bit
        return answer

    compact_templates = tuple(
        (
            pack(base),
            tuple(
                (slot_index, pack(effect))
                for slot_index, effect in effects
            ),
        )
        for base, effects in prepared.variable_templates
    )

    def compact_quotient_signature(tail: int) -> FilteredSignature:
        return _reduced_binary_span(
            _evaluate_affine_row(base, effects, tail)
            for base, effects in compact_templates
        )

    expected_residual_rank = (
        2
        + sum(arrows)
        + ambient
        - prepared.fixed_rank
        - expected_quotient_dimension
    )
    chart_result = _fixed_projection_ideal_chart(
        compact_templates,
        tails,
        ambient_dimension=len(free_coordinates),
        expected_rank=expected_residual_rank,
    )
    chart = None
    if chart_result is None:
        quotient_signature_to_tails = {}
        for tail in tails:
            quotient_signature = compact_quotient_signature(tail)
            dimension = (
                2
                + sum(arrows)
                + ambient
                - prepared.fixed_rank
                - len(quotient_signature)
            )
            if dimension != expected_quotient_dimension:
                raise ValueError(
                    f"tail {tail} has quotient dimension {dimension}, not "
                    f"{expected_quotient_dimension}"
                )
            quotient_signature_to_tails.setdefault(
                quotient_signature,
                [],
            ).append(tail)
        ordered_classes = tuple(
            sorted(
                (
                    tuple(quotient_signature_to_tails[signature]),
                    signature,
                )
                for signature in quotient_signature_to_tails
            )
        )
        equality_classes = tuple(row[0] for row in ordered_classes)
        quotient_signatures: Sequence[FilteredSignature] = tuple(
            row[1] for row in ordered_classes
        )
    else:
        chart, equality_classes = chart_result
        quotient_signatures = _LazySignatureSequence(
            len(equality_classes),
            lambda index: _reduced_binary_span(
                chart.rows_at(equality_classes[index][0])
            ),
        )
    dual_section_basis = tuple(
        (1 << coordinate)
        ^ sum(
            1 << pivot
            for pivot, fixed_row in fixed_pivot_rows.items()
            if fixed_row >> coordinate & 1
        )
        for coordinate in free_coordinates
    )

    def ideal_signature_at(index: int) -> FilteredSignature:
        quotient_signature = tuple(
            expand(row) for row in quotient_signatures[index]
        )
        return _lift_prepared_filtered_signature(
            prepared,
            quotient_signature,
        )

    def annihilator_signature_at(index: int) -> FilteredSignature:
        if chart is None:
            quotient_signature = quotient_signatures[index]
            quotient_rank = len(quotient_signature)
            compact_annihilator = annihilator_signature(
                quotient_signature,
                len(free_coordinates),
            )
        else:
            chart_rows = chart.rows_at(equality_classes[index][0])
            quotient_rank = len(chart_rows)
            compact_annihilator = (
                _annihilator_signature_from_pivoted_rows(
                    chart_rows,
                    chart.pivot_coordinates,
                    len(free_coordinates),
                )
            )
        answer = gf2_canonical_basis(
            _binary_linear_combination(
                dual_section_basis,
                coefficients,
            )
            for coefficients in compact_annihilator
        )
        expected_dimension = (
            ambient
            - prepared.fixed_rank
            - quotient_rank
        )
        if len(answer) != expected_dimension:
            raise RuntimeError(
                "the prepared ideal annihilator has the wrong dimension"
            )
        return answer

    class_count = len(equality_classes)
    ideal_signatures: Sequence[FilteredSignature] = (
        _LazySignatureSequence(
            class_count,
            ideal_signature_at,
        )
    )
    annihilator_signatures: Sequence[FilteredSignature] = (
        _LazySignatureSequence(
            class_count,
            annihilator_signature_at,
        )
    )
    if chart is None:

        def quotient_syndrome_builder(
            index: int,
            polynomials: tuple[int, ...],
        ) -> GF2QuotientSyndromeBatch:
            annihilator = annihilator_signatures[index]
            return GF2QuotientSyndromeBatch(
                dimension=len(annihilator),
                syndromes=gf2_dot_product_syndromes(
                    polynomials,
                    annihilator,
                ),
            )

    else:
        chart_pivot_mask = sum(
            1 << pivot for pivot in chart.pivot_coordinates
        )
        chart_nonpivots = tuple(
            coordinate
            for coordinate in range(len(free_coordinates))
            if not chart_pivot_mask >> coordinate & 1
        )
        packed_nonpivot = {
            coordinate: index
            for index, coordinate in enumerate(chart_nonpivots)
        }

        def pack_nonpivots(value: int) -> int:
            answer = 0
            remaining = value & ~chart_pivot_mask
            while remaining:
                bit = remaining & -remaining
                answer |= (
                    1
                    << packed_nonpivot[bit.bit_length() - 1]
                )
                remaining ^= bit
            return answer

        packed_chart_rows = tuple(
            (
                pack_nonpivots(base),
                tuple(
                    (slot_index, packed)
                    for slot_index, effect in effects
                    if (packed := pack_nonpivots(effect))
                ),
            )
            for base, effects in chart.row_templates
        )
        pivot_to_row = {
            pivot: index
            for index, pivot in enumerate(chart.pivot_coordinates)
        }
        affine_syndrome_cache: dict[
            int,
            tuple[int, tuple[tuple[int, int], ...]],
        ] = {0: (0, ())}

        def prepare_affine_syndromes(
            polynomials: tuple[int, ...],
        ) -> None:
            missing = tuple(
                polynomial
                for polynomial in polynomials
                if polynomial not in affine_syndrome_cache
            )
            if not missing:
                return
            fixed_syndromes = gf2_dot_product_syndromes(
                missing,
                dual_section_basis,
            )
            for polynomial, section in fixed_syndromes.items():
                base = pack_nonpivots(section)
                effects: dict[int, int] = {}
                remaining = section & chart_pivot_mask
                while remaining:
                    bit = remaining & -remaining
                    row_base, row_effects = packed_chart_rows[
                        pivot_to_row[bit.bit_length() - 1]
                    ]
                    base ^= row_base
                    for slot_index, effect in row_effects:
                        effects[slot_index] = (
                            effects.get(slot_index, 0) ^ effect
                        )
                    remaining ^= bit
                affine_syndrome_cache[polynomial] = (
                    base,
                    tuple(
                        (slot_index, effect)
                        for slot_index, effect in sorted(
                            effects.items()
                        )
                        if effect
                    ),
                )

        def quotient_syndrome_builder(
            index: int,
            polynomials: tuple[int, ...],
        ) -> GF2QuotientSyndromeBatch:
            prepare_affine_syndromes(polynomials)
            tail = equality_classes[index][0]
            syndromes = {}
            for polynomial in polynomials:
                base, effects = affine_syndrome_cache[polynomial]
                syndromes[polynomial] = _evaluate_affine_row(
                    base,
                    effects,
                    tail,
                )
            return GF2QuotientSyndromeBatch(
                dimension=len(chart_nonpivots),
                syndromes=syndromes,
            )

    return FilteredIdealClassSpace(
        arrows=arrows,
        max_degree=max_degree,
        ambient_dimension=ambient,
        fixed_ideal_basis=prepared.fixed_basis,
        quotient_coordinates=free_coordinates,
        quotient_signatures=quotient_signatures,
        ideal_signatures=ideal_signatures,
        equality_classes=equality_classes,
        annihilator_signatures=annihilator_signatures,
        _quotient_syndrome_builder=quotient_syndrome_builder,
    )


def _toggle(values: set[tuple[int, ...]], item: tuple[int, ...]) -> None:
    if item in values:
        values.remove(item)
    else:
        values.add(item)


@lru_cache(maxsize=None)
def _transformed_word(
    arrows: tuple[int, int],
    start: int,
    word: tuple[int, ...],
    arrow_images,
    max_degree: int,
) -> tuple[tuple[int, ...], ...]:
    partial = {()}
    vertex = start
    for arrow_index in word:
        next_partial = set()
        for prefix in partial:
            for image_word in arrow_images[vertex][arrow_index]:
                combined = prefix + image_word
                if len(combined) <= max_degree:
                    _toggle(next_partial, combined)
        partial = next_partial
        vertex = 1 - vertex
    return tuple(sorted(partial))


@lru_cache(maxsize=None)
def _word_lookup(
    arrows: tuple[int, int],
    start: int,
    degree: int,
) -> dict[tuple[int, ...], int]:
    return {
        word: index
        for index, word in enumerate(
            bipartite_words(arrows, start, degree)
        )
    }


def filtered_path_action_columns(
    arrows: tuple[int, int],
    arrow_images,
    *,
    max_degree: int,
) -> tuple[int, ...]:
    """Return one filtered arrow action on paths of degrees two and above."""

    if max_degree < 2:
        raise ValueError("max_degree must be at least two")
    arrow_images = tuple(
        tuple(
            tuple(tuple(word) for word in image)
            for image in row
        )
        for row in arrow_images
    )
    if tuple(len(row) for row in arrow_images) != arrows:
        raise ValueError("arrow images have the wrong arrow counts")
    for start, row in enumerate(arrow_images):
        for arrow_image in row:
            if (
                not arrow_image
                or len(arrow_image) != len(set(arrow_image))
            ):
                raise ValueError(
                    "an arrow image must be a nonempty binary path sum"
                )
            for word in arrow_image:
                if not word or len(word) % 2 == 0:
                    raise ValueError(
                        "an arrow image word must be a nonempty odd path"
                    )
                vertex = start
                for arrow_index in word:
                    if (
                        not isinstance(arrow_index, int)
                        or isinstance(arrow_index, bool)
                        or not 0 <= arrow_index < arrows[vertex]
                    ):
                        raise ValueError(
                            "an arrow image word is not a path from its "
                            "source vertex"
                        )
                    vertex = 1 - vertex
    offsets, ambient = _path_offsets(arrows, max_degree)
    columns = [0] * ambient
    for degree in range(2, max_degree + 1):
        for start in (0, 1):
            offset, width = offsets[(degree, start)]
            words = bipartite_words(arrows, start, degree)
            if len(words) != width:
                raise RuntimeError("path block width changed")
            for word_index, word in enumerate(words):
                image = 0
                for image_word in _transformed_word(
                    arrows,
                    start,
                    word,
                    arrow_images,
                    max_degree,
                ):
                    target_degree = len(image_word)
                    if not 2 <= target_degree <= max_degree:
                        raise ValueError(
                            "filtered arrow image changed the path range"
                        )
                    image ^= _embed(
                        arrows,
                        max_degree,
                        target_degree,
                        start,
                        1
                        << _word_lookup(
                            arrows,
                            start,
                            target_degree,
                        )[image_word],
                    )
                columns[offset + word_index] = image
    return tuple(columns)


def inverse_transpose_columns(columns: tuple[int, ...]) -> tuple[int, ...]:
    """Return columns of the inverse transpose over ``GF(2)``."""

    dimension = len(columns)
    matrix_rows = [0] * dimension
    for source, column in enumerate(columns):
        if column < 0 or column >= 1 << dimension:
            raise ValueError("path action lies outside its ambient space")
        value = int(column)
        while value:
            low_bit = value & -value
            target = low_bit.bit_length() - 1
            matrix_rows[target] |= 1 << source
            value ^= low_bit
    rows = [
        row | (1 << (dimension + index))
        for index, row in enumerate(matrix_rows)
    ]
    for pivot in range(dimension):
        hit = next(
            (
                row_index
                for row_index in range(pivot, dimension)
                if rows[row_index] >> pivot & 1
            ),
            None,
        )
        if hit is None:
            raise ValueError("filtered path action is singular")
        rows[pivot], rows[hit] = rows[hit], rows[pivot]
        pivot_row = rows[pivot]
        for row_index in range(dimension):
            if row_index != pivot and rows[row_index] >> pivot & 1:
                rows[row_index] ^= pivot_row
    left_mask = (1 << dimension) - 1
    if any(
        row & left_mask != 1 << index
        for index, row in enumerate(rows)
    ):
        raise RuntimeError("filtered path inverse failed")
    return tuple(row >> dimension for row in rows)


def apply_columns(columns: tuple[int, ...], value: int) -> int:
    """Apply a binary column matrix to one bit vector."""

    answer = 0
    remaining = int(value)
    while remaining:
        low_bit = remaining & -remaining
        answer ^= columns[low_bit.bit_length() - 1]
        remaining ^= low_bit
    return answer


def filtered_annihilator_permutation(
    space: FilteredIdealClassSpace,
    arrow_images,
) -> tuple[int, ...]:
    """Return the exact ideal-class permutation of one filtered generator."""

    dual_action = inverse_transpose_columns(
        filtered_path_action_columns(
            space.arrows,
            arrow_images,
            max_degree=space.max_degree,
        )
    )
    target_index = {
        signature: index
        for index, signature in enumerate(space.annihilator_signatures)
    }
    permutation = []
    for source, annihilator in enumerate(space.annihilator_signatures):
        transformed = gf2_canonical_basis(
            apply_columns(dual_action, vector)
            for vector in annihilator
        )
        target = target_index.get(transformed)
        if target is None:
            raise ValueError(
                f"filtered generator moves ideal class {source} "
                "outside the exact cover"
            )
        permutation.append(target)
    if len(set(permutation)) != space.class_count:
        raise RuntimeError("filtered generator is not a permutation")
    return tuple(permutation)


def filtered_ideal_permutation(
    space: FilteredIdealClassSpace,
    arrow_images,
) -> tuple[int, ...]:
    """Return an exact ideal-class permutation in the common fixed quotient.

    Every ideal in ``space`` is represented as ``F + W`` for one common fixed
    ideal subspace ``F`` and a compact subspace ``W`` of the quotient by
    ``F``.  A filtered arrow action preserving the family preserves ``F`` and
    therefore induces an action on that compact quotient.  Acting there avoids
    materializing the much larger ambient annihilator of every ideal class.
    If the prepared common span is not itself invariant, the exact ambient
    annihilator implementation remains the fallback.
    """

    return _filtered_ideal_permutation(
        space,
        arrow_images,
        target_index=None,
    )[0]


def _compact_ideal_class_index(
    space: FilteredIdealClassSpace,
) -> dict[FilteredSignature, int]:
    if (
        len(space.quotient_signatures) != space.class_count
        or len(set(space.quotient_signatures)) != space.class_count
        or len(space.fixed_ideal_basis) + len(space.quotient_coordinates)
        != space.ambient_dimension
    ):
        raise ValueError("the compact ideal-class space is inconsistent")
    return {
        signature: index
        for index, signature in enumerate(space.quotient_signatures)
    }


def _filtered_ideal_permutation(
    space: FilteredIdealClassSpace,
    arrow_images,
    *,
    target_index: dict[FilteredSignature, int] | None,
) -> tuple[
    tuple[int, ...],
    dict[FilteredSignature, int] | None,
]:
    path_action = filtered_path_action_columns(
        space.arrows,
        arrow_images,
        max_degree=space.max_degree,
    )
    coordinate_index = {
        coordinate: index
        for index, coordinate in enumerate(space.quotient_coordinates)
    }

    def reduce_and_pack(value: int) -> int:
        reduced = _reduce_mod_binary_basis(
            value,
            space.fixed_ideal_basis,
        )
        answer = 0
        while reduced:
            bit = reduced & -reduced
            coordinate = bit.bit_length() - 1
            target = coordinate_index.get(coordinate)
            if target is None:
                raise RuntimeError(
                    "a fixed-ideal quotient remainder retained a pivot"
                )
            answer |= 1 << target
            reduced ^= bit
        return answer

    if any(
        reduce_and_pack(apply_columns(path_action, row))
        for row in space.fixed_ideal_basis
    ):
        return (
            filtered_annihilator_permutation(
                space,
                arrow_images,
            ),
            target_index,
        )
    quotient_action = tuple(
        reduce_and_pack(path_action[coordinate])
        for coordinate in space.quotient_coordinates
    )
    if target_index is None:
        target_index = _compact_ideal_class_index(space)
    permutation = []
    for source, signature in enumerate(space.quotient_signatures):
        transformed = _reduced_binary_span(
            apply_columns(quotient_action, row)
            for row in signature
        )
        target = target_index.get(transformed)
        if target is None:
            raise ValueError(
                f"filtered generator moves ideal class {source} "
                "outside the exact compact cover"
            )
        permutation.append(target)
    if len(set(permutation)) != space.class_count:
        raise RuntimeError("filtered generator is not a compact permutation")
    return tuple(permutation), target_index


def filtered_ideal_action_components(
    space: FilteredIdealClassSpace,
    arrow_images: Iterable[GF2BipartiteArrowImages],
    *,
    on_progress: Callable[[int, int], None] | None = None,
) -> tuple[tuple[int, ...], ...]:
    """Stream exact compact ideal actions into their connected components."""

    arrow_images = tuple(arrow_images)
    target_index = None
    parents = list(range(space.class_count))
    sizes = [1] * space.class_count

    def root(index: int) -> int:
        while parents[index] != index:
            parents[index] = parents[parents[index]]
            index = parents[index]
        return index

    def union(left: int, right: int) -> None:
        left_root = root(left)
        right_root = root(right)
        if left_root == right_root:
            return
        if sizes[left_root] < sizes[right_root]:
            left_root, right_root = right_root, left_root
        parents[right_root] = left_root
        sizes[left_root] += sizes[right_root]

    if on_progress is not None:
        on_progress(0, len(arrow_images))
    for completed, images in enumerate(arrow_images, start=1):
        permutation, target_index = _filtered_ideal_permutation(
            space,
            images,
            target_index=target_index,
        )
        for source, target in enumerate(permutation):
            union(source, target)
        if on_progress is not None:
            on_progress(completed, len(arrow_images))

    groups: dict[int, list[int]] = {}
    for index in range(space.class_count):
        groups.setdefault(root(index), []).append(index)
    return tuple(tuple(group) for group in groups.values())


def filtered_action_components(
    class_count: int,
    permutations: tuple[tuple[int, ...], ...],
) -> tuple[tuple[int, ...], ...]:
    """Return connected ideal-class orbits under all generators."""

    adjacency = [set() for _ in range(class_count)]
    for permutation in permutations:
        if (
            len(permutation) != class_count
            or set(permutation) != set(range(class_count))
        ):
            raise ValueError("generator is not a class permutation")
        for source, target in enumerate(permutation):
            adjacency[source].add(target)
            adjacency[target].add(source)
    seen = set()
    answer = []
    for seed in range(class_count):
        if seed in seen:
            continue
        seen.add(seed)
        pending = [seed]
        component = []
        while pending:
            current = pending.pop()
            component.append(current)
            for target in adjacency[current]:
                if target not in seen:
                    seen.add(target)
                    pending.append(target)
        answer.append(tuple(sorted(component)))
    return tuple(answer)
