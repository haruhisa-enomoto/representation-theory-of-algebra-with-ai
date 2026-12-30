"""Exact symbolic screens for complete ``GF(2)`` filtered-tail families.

The same-parity tail parameters are Boolean variables.  A filtered ideal-row
matrix has a constant homogeneous leading matrix plus terms that strictly
raise path degree.  A row basis of the homogeneous matrix therefore lifts to
a polynomial unit-pivot chart.  Reducing the remaining rows against that
chart gives exact equations for terminal flatness, without enumerating the
tail cube.

The first screen uses one defining relation, possibly affine in the filtered
tails.  Besides forcing its arrow-annihilation channels from ideal flatness,
it separately certifies minimality modulo ``RI+IR`` one path degree farther
out.  It first transfers a constant-rank unit-pivot chart; for a
tail-independent candidate, when that global condition fails, a
candidate-local fixed dual may instead separate the relation from every
constant and parameter coefficient of ``RI+IR``.

The completion-safe fallback screen works one small endpoint block at a time.
It permits an annihilated representative to differ from a defining-relation
combination by an element of ``RI+IR``.  A fixed dual first proves the source
class nonzero for every tail specialization.  Exact Boolean linear-algebra
incidence then proves that some such source has an arrow-annihilated
representative on every flat specialization.  Some minimality gate is
essential in both screens: terminal ideal flatness alone does not prevent
cancellations among radical multiples from making a lifted relation
decomposable.
"""

from __future__ import annotations

import collections
import copy
import pickle
from dataclasses import dataclass
from typing import Sequence

from .filtered import (
    GF2RelationSocleRecurrenceBlock,
    GF2RelationSocleRecurrenceCertificate,
    _relation_annihilation_channel_polynomials,
)
from .filtered_tail_action import (
    _canonical_basis_with_coefficients,
    _combine_affine_rows,
)
from .filtered_tail_rank import (
    FilteredTailSlot,
    RowTemplate,
    _block_offsets,
    filtered_ideal_row_templates,
    filtered_radical_multiple_row_templates,
)
from .filtered_tail_charts import (
    GF2CompleteLinearFlatChart,
    GF2FlatChartWorkLimitExceeded,
    GF2FlatChartWorkLimits,
    gf2_flat_tail_rank_chart,
    gf2_transform_tail_templates,
)
from .flags import BipartiteArrowCounts, BipartiteDualLayer
from .gf2 import gf2_canonical_basis
from .symbolic_recurrence import (
    GF2_BOOLEAN_ZERO,
    GF2BooleanUnitReduction,
    gf2_boolean_matrix_rank_at,
    gf2_boolean_unit_reduce,
)


BooleanPolynomial = frozenset[int]
PolynomialVector = dict[int, BooleanPolynomial]
RelationComponents = tuple[tuple[int, int, int], ...]
RelationTailComponents = tuple[tuple[int, int, int, int], ...]

_ZERO: BooleanPolynomial = frozenset()
_ONE: BooleanPolynomial = frozenset((0,))

# These are completion-safe optimization budgets, never coverage limits.
FILTERED_FAMILY_MINIMUM_TAIL_COORDINATES = 20
FILTERED_FAMILY_MAXIMUM_IDEAL_ROWS = 60_000
FILTERED_FAMILY_MAXIMUM_CHART_RANK = 15_000
FILTERED_FAMILY_MAXIMUM_POLYNOMIAL_TERMS = 4_096
FILTERED_FAMILY_MAXIMUM_MULTIPLICATION_PAIRS = 8_000_000
FILTERED_FAMILY_ADJUSTED_MAXIMUM_BLOCK_RELATIONS = 8
FILTERED_FAMILY_ADJUSTED_MAXIMUM_ENDPOINT_RADICAL_ROWS = 8_000
FILTERED_FAMILY_ADJUSTED_MAXIMUM_DISTINCT_CHANNEL_COLUMNS = 256
FILTERED_FAMILY_ADJUSTED_MAXIMUM_CHANNEL_COORDINATES = 256
FILTERED_FAMILY_ADJUSTED_Z3_TIMEOUT_MILLISECONDS = 10_000
FILTERED_FAMILY_COMPLETE_LINEAR_MAXIMUM_ACTIVE_PARAMETERS = 16


class _PolynomialBudgetExceeded(RuntimeError):
    """Internal signal that the optional symbolic screen should fall through."""


class _AdjustedSolverResourceFailure(RuntimeError):
    """Internal signal that the optional adjusted screen should fall through."""


@dataclass
class _PolynomialBudget:
    remaining_multiplication_pairs: int = (
        FILTERED_FAMILY_MAXIMUM_MULTIPLICATION_PAIRS
    )

    def check(self, polynomial: BooleanPolynomial) -> BooleanPolynomial:
        if len(polynomial) > FILTERED_FAMILY_MAXIMUM_POLYNOMIAL_TERMS:
            raise _PolynomialBudgetExceeded
        return polynomial

    def multiply(
        self,
        left: BooleanPolynomial,
        right: BooleanPolynomial,
    ) -> BooleanPolynomial:
        if not left or not right:
            return _ZERO
        pairs = len(left) * len(right)
        if pairs > self.remaining_multiplication_pairs:
            raise _PolynomialBudgetExceeded
        self.remaining_multiplication_pairs -= pairs
        terms: set[int] = set()
        for first in left:
            for second in right:
                product = first | second
                if product in terms:
                    terms.remove(product)
                else:
                    terms.add(product)
        return self.check(frozenset(terms))


@dataclass(frozen=True)
class GF2FilteredFamilyRelationSocleCertificate:
    """One certified-minimal relation annihilated on every flat specialization."""

    loewy_length: int
    tail_coordinate_count: int
    raw_tail_assignment_count: int
    ideal_row_template_count: int
    homogeneous_ideal_rank: int
    radical_multiple_row_template_count: int
    homogeneous_radical_multiple_rank: int
    below_cutoff_minimal_relation_count: int
    flatness_equation_count: int
    radical_multiple_rank_equation_count: int
    minimality_implication_method: str
    channel_implication_method: str
    witness_relation_index: int
    witness_relation_components: RelationComponents
    witness_relation_tail_components: RelationTailComponents
    module_side: str
    relation_start: int
    relation_end: int
    channel_count: int
    nonzero_channel_residual_count: int
    channel_residual_polynomials: tuple[tuple[int, ...], ...]
    flatness_witnesses: tuple[
        tuple[tuple[int, ...], int, int],
        ...,
    ]
    fixed_minimality_dual: _FixedMinimalityDual | None
    relation_socle_certificate: GF2RelationSocleRecurrenceCertificate

    @property
    def closes_prescribed_profile(self) -> bool:
        """Whether every flat member has a forbidden second-syzygy summand."""

        return self.relation_socle_certificate.closes_prescribed_profile

    def to_dict(self) -> dict[str, object]:
        answer = {
            "method": (
                "boolean-unit-pivot-certified-minimal-affine-relation-v4"
                if self.witness_relation_tail_components
                else (
                    "boolean-unit-pivot-fixed-dual-minimal-relation-v3"
                    if self.fixed_minimality_dual is not None
                    else "boolean-unit-pivot-certified-minimal-relation-v2"
                )
            ),
            "field": "GF(2)",
            "loewy_length": self.loewy_length,
            "tail_coordinate_count": self.tail_coordinate_count,
            "raw_tail_assignment_count": self.raw_tail_assignment_count,
            "ideal_row_template_count": self.ideal_row_template_count,
            "homogeneous_ideal_rank": self.homogeneous_ideal_rank,
            "radical_multiple_row_template_count": (
                self.radical_multiple_row_template_count
            ),
            "homogeneous_radical_multiple_rank": (
                self.homogeneous_radical_multiple_rank
            ),
            "below_cutoff_minimal_relation_count": (
                self.below_cutoff_minimal_relation_count
            ),
            "flatness_equation_count": self.flatness_equation_count,
            "radical_multiple_rank_equation_count": (
                self.radical_multiple_rank_equation_count
            ),
            "minimality_implication_method": (
                self.minimality_implication_method
            ),
            "channel_implication_method": self.channel_implication_method,
            "witness_relation_index": self.witness_relation_index,
            "witness_relation_components": [
                list(component) for component in self.witness_relation_components
            ],
            "witness_relation_tail_components": [
                {
                    "tail_coordinate": slot_index,
                    "component": [start, degree, bits],
                }
                for slot_index, start, degree, bits in (
                    self.witness_relation_tail_components
                )
            ],
            "module_side": self.module_side,
            "relation_start": self.relation_start,
            "relation_end": self.relation_end,
            "channel_count": self.channel_count,
            "nonzero_channel_residual_count": (
                self.nonzero_channel_residual_count
            ),
            "channel_residual_polynomials": [
                list(polynomial)
                for polynomial in self.channel_residual_polynomials
            ],
            "flatness_witnesses": [
                {
                    "polynomial": list(polynomial),
                    "ideal_row_index": row_index,
                    "path_coordinate": coordinate,
                }
                for polynomial, row_index, coordinate in self.flatness_witnesses
            ],
            "relation_socle_certificate": (
                self.relation_socle_certificate.to_dict()
            ),
            "conclusion": (
                "every terminal-flat specialization has a simple direct "
                "summand in a second syzygy"
            ),
        }
        if self.fixed_minimality_dual is not None:
            answer["fixed_minimality_dual"] = (
                self.fixed_minimality_dual.to_dict()
            )
        return answer


@dataclass(frozen=True)
class _FixedMinimalityDual:
    """A fixed block functional separating one relation from every ``RI+IR``."""

    degree: int
    start: int
    block_dimension: int
    coefficient_vector_count: int
    coefficient_span_rank: int
    functional: int

    def to_dict(self) -> dict[str, object]:
        return {
            "method": "fixed-radical-multiple-coefficient-span-dual",
            "degree": self.degree,
            "start": self.start,
            "block_dimension": self.block_dimension,
            "coefficient_vector_count": self.coefficient_vector_count,
            "coefficient_span_rank": self.coefficient_span_rank,
            "functional": self.functional,
            "relation_evaluation": 1,
            "radical_multiple_coefficient_evaluation": 0,
        }


SymbolicChannelCoordinate = tuple[int, int]
SymbolicChannelColumn = tuple[tuple[int, tuple[int, ...]], ...]


@dataclass(frozen=True)
class GF2FilteredFamilyAdjustedSourceDual:
    """A fixed functional detecting one affine source modulo every ``RI+IR``."""

    ambient_dimension: int
    radical_coefficient_vector_count: int
    candidate_tail_coefficient_count: int
    coefficient_span_rank: int
    functional: int

    def to_dict(self) -> dict[str, object]:
        return {
            "method": "fixed-radical-multiple-and-tail-coefficient-dual",
            "ambient_dimension": self.ambient_dimension,
            "radical_coefficient_vector_count": (
                self.radical_coefficient_vector_count
            ),
            "candidate_tail_coefficient_count": (
                self.candidate_tail_coefficient_count
            ),
            "coefficient_span_rank": self.coefficient_span_rank,
            "functional": self.functional,
            "candidate_evaluation": 1,
            "candidate_tail_coefficient_evaluation": 0,
            "radical_multiple_coefficient_evaluation": 0,
        }


@dataclass(frozen=True)
class GF2FilteredFamilyAdjustedRelationCandidate:
    """One uniformly minimal source tested in a symbolic channel block."""

    coefficient_vector: int
    relation_indices: tuple[int, ...]
    relation_components: RelationComponents
    relation_tail_components: RelationTailComponents
    source_dual: GF2FilteredFamilyAdjustedSourceDual
    channel_column: SymbolicChannelColumn

    def to_dict(self) -> dict[str, object]:
        return {
            "coefficient_vector": self.coefficient_vector,
            "relation_indices": list(self.relation_indices),
            "relation_components": [
                list(component) for component in self.relation_components
            ],
            "relation_tail_components": [
                {
                    "tail_coordinate": slot_index,
                    "component": [start, degree, bits],
                }
                for slot_index, start, degree, bits in (
                    self.relation_tail_components
                )
            ],
            "source_dual": self.source_dual.to_dict(),
            "channel_column": [
                {
                    "coordinate": coordinate,
                    "polynomial": list(polynomial),
                }
                for coordinate, polynomial in self.channel_column
            ],
        }


@dataclass(frozen=True)
class GF2FilteredFamilyAdjustedRelationSocleCertificate:
    """A whole-family relation-socle block obtained modulo ``L(RI+IR)``."""

    loewy_length: int
    tail_coordinate_count: int
    raw_tail_assignment_count: int
    ideal_row_template_count: int
    homogeneous_ideal_rank: int
    flatness_equation_count: int
    flatness_equations: tuple[tuple[int, ...], ...]
    fixed_tail_assignments: tuple[tuple[int, bool], ...]
    radical_multiple_row_template_count: int
    endpoint_radical_multiple_row_template_count: int
    endpoint_radical_coefficient_vector_count: int
    defining_relation_count: int
    block_relation_indices: tuple[int, ...]
    module_side: str
    relation_start: int
    relation_end: int
    channel_count: int
    channel_coordinates: tuple[SymbolicChannelCoordinate, ...]
    nonzero_radical_channel_column_count: int
    distinct_radical_channel_columns: tuple[SymbolicChannelColumn, ...]
    distinct_radical_channel_column_sources: tuple[int, ...]
    tested_candidates: tuple[
        GF2FilteredFamilyAdjustedRelationCandidate,
        ...,
    ]
    solver_result: str
    relation_socle_certificate: GF2RelationSocleRecurrenceCertificate

    @property
    def closes_prescribed_profile(self) -> bool:
        """Whether every flat member has a forbidden second-syzygy summand."""

        return self.relation_socle_certificate.closes_prescribed_profile

    def to_dict(self) -> dict[str, object]:
        return {
            "method": "boolean-unit-pivot-W-adjusted-relation-incidence-v1",
            "field": "GF(2)",
            "loewy_length": self.loewy_length,
            "tail_coordinate_count": self.tail_coordinate_count,
            "raw_tail_assignment_count": self.raw_tail_assignment_count,
            "ideal_row_template_count": self.ideal_row_template_count,
            "homogeneous_ideal_rank": self.homogeneous_ideal_rank,
            "flatness_equation_count": self.flatness_equation_count,
            "residual_flatness_equation_count": len(
                self.flatness_equations
            ),
            "flatness_equations": [
                list(polynomial) for polynomial in self.flatness_equations
            ],
            "fixed_tail_assignments": [
                {
                    "tail_coordinate": coordinate,
                    "value": int(value),
                }
                for coordinate, value in self.fixed_tail_assignments
            ],
            "radical_multiple_row_template_count": (
                self.radical_multiple_row_template_count
            ),
            "endpoint_radical_multiple_row_template_count": (
                self.endpoint_radical_multiple_row_template_count
            ),
            "endpoint_radical_coefficient_vector_count": (
                self.endpoint_radical_coefficient_vector_count
            ),
            "defining_relation_count": self.defining_relation_count,
            "block_relation_indices": list(self.block_relation_indices),
            "module_side": self.module_side,
            "relation_start": self.relation_start,
            "relation_end": self.relation_end,
            "channel_count": self.channel_count,
            "channel_quotient_coordinate_count": len(
                self.channel_coordinates
            ),
            "channel_coordinates": [
                {
                    "channel": channel,
                    "ideal_remainder_coordinate": coordinate,
                }
                for channel, coordinate in self.channel_coordinates
            ],
            "nonzero_radical_channel_column_count": (
                self.nonzero_radical_channel_column_count
            ),
            "distinct_radical_channel_column_count": len(
                self.distinct_radical_channel_columns
            ),
            "distinct_radical_channel_columns": [
                [
                    {
                        "coordinate": coordinate,
                        "polynomial": list(polynomial),
                    }
                    for coordinate, polynomial in column
                ]
                for column in self.distinct_radical_channel_columns
            ],
            "distinct_radical_channel_column_sources": list(
                self.distinct_radical_channel_column_sources
            ),
            "tested_candidate_count": len(self.tested_candidates),
            "tested_candidates": [
                candidate.to_dict() for candidate in self.tested_candidates
            ],
            "incidence_method": (
                "z3-exact-dual-nonmembership-conjunction"
            ),
            "solver_result": self.solver_result,
            "relation_socle_certificate": (
                self.relation_socle_certificate.to_dict()
            ),
            "conclusion": (
                "every terminal-flat specialization has a nonzero "
                "relation class with an arrow-annihilated representative"
            ),
        }


GF2FilteredFamilySymbolicRelationSocleCertificate = (
    GF2FilteredFamilyRelationSocleCertificate
    | GF2FilteredFamilyAdjustedRelationSocleCertificate
)


@dataclass(frozen=True)
class _Candidate:
    relation_index: int
    components: RelationComponents
    tail_components: RelationTailComponents
    relation_template: RowTemplate
    module_side: str
    start: int
    end: int
    channels: tuple[int, ...]
    residual_polynomials: tuple[tuple[int, ...], ...]

    @property
    def required_polynomials(self) -> frozenset[tuple[int, ...]]:
        return frozenset(self.residual_polynomials)


@dataclass(frozen=True)
class _AdjustedDefiningRelation:
    relation_index: int
    components: RelationComponents
    tail_components: RelationTailComponents
    template: RowTemplate
    start: int
    end: int


def _fixed_minimality_dual(
    candidate: _Candidate,
    radical_multiple_templates: tuple[RowTemplate, ...],
    *,
    arrow_counts: tuple[int, int],
    max_degree: int,
) -> _FixedMinimalityDual | None:
    """Separate one fixed homogeneous relation from every affine ``RI+IR``.

    Every specialized radical-multiple row lies in the span of the constant
    and variable coefficient vectors of its affine template.  A functional
    annihilating that coefficient span but not the relation therefore proves
    the relation nonzero modulo ``RI+IR`` for every specialization, without
    requiring the rank of ``RI+IR`` to be constant.
    """

    if candidate.tail_components or len(candidate.components) != 1:
        return None
    start, degree, relation = candidate.components[0]
    offsets = _block_offsets(arrow_counts, max_degree)[0]
    offset, width = offsets[(degree, start)]
    block_mask = (1 << width) - 1
    coefficient_vectors = tuple(
        projected
        for base, effects in radical_multiple_templates
        for vector in (base, *(effect for _slot_index, effect in effects))
        if (
            projected := (vector >> offset) & block_mask
        )
    )
    coefficient_basis = gf2_canonical_basis(coefficient_vectors)
    remainder = relation
    for row in coefficient_basis:
        if remainder >> (row.bit_length() - 1) & 1:
            remainder ^= row
    if not remainder:
        return None
    free_bit = remainder & -remainder
    free_coordinate = free_bit.bit_length() - 1
    functional = free_bit | sum(
        1 << (row.bit_length() - 1)
        for row in coefficient_basis
        if row >> free_coordinate & 1
    )
    if (functional & relation).bit_count() % 2 != 1:
        raise RuntimeError(
            "the coefficient-span separator does not detect its relation"
        )
    if any(
        (functional & vector).bit_count() % 2
        for vector in coefficient_vectors
    ):
        raise RuntimeError(
            "the fixed minimality dual does not annihilate its coefficient span"
        )
    return _FixedMinimalityDual(
        degree=degree,
        start=start,
        block_dimension=width,
        coefficient_vector_count=len(coefficient_vectors),
        coefficient_span_rank=len(coefficient_basis),
        functional=functional,
    )


def _add(
    left: BooleanPolynomial,
    right: BooleanPolynomial,
    budget: _PolynomialBudget,
) -> BooleanPolynomial:
    return budget.check(left.symmetric_difference(right))


def _toggle(
    vector: PolynomialVector,
    coordinate: int,
    polynomial: BooleanPolynomial,
    budget: _PolynomialBudget,
) -> None:
    value = _add(vector.get(coordinate, _ZERO), polynomial, budget)
    if value:
        vector[coordinate] = value
    else:
        vector.pop(coordinate, None)


def _affine_vector(
    template: RowTemplate,
    budget: _PolynomialBudget,
) -> PolynomialVector:
    base, effects = template
    answer: PolynomialVector = {}
    remaining = base
    while remaining:
        bit = remaining & -remaining
        _toggle(answer, bit.bit_length() - 1, _ONE, budget)
        remaining ^= bit
    for slot_index, effect in effects:
        variable = frozenset((1 << slot_index,))
        remaining = effect
        while remaining:
            bit = remaining & -remaining
            _toggle(
                answer,
                bit.bit_length() - 1,
                variable,
                budget,
            )
            remaining ^= bit
    return answer


def _constant_vector(
    value: int,
) -> PolynomialVector:
    answer: PolynomialVector = {}
    while value:
        bit = value & -value
        answer[bit.bit_length() - 1] = _ONE
        value ^= bit
    return answer


def _component_vector(
    components: RelationComponents,
    *,
    arrow_counts: tuple[int, int],
    max_degree: int,
) -> int:
    offsets = _block_offsets(arrow_counts, max_degree)[0]
    value = 0
    for start, degree, bits in components:
        if degree > max_degree:
            continue
        offset, _width = offsets[(degree, start)]
        value ^= bits << offset
    return value


def _reduce_vector(
    vector: PolynomialVector,
    chart: tuple[tuple[int, PolynomialVector], ...],
    budget: _PolynomialBudget,
) -> PolynomialVector:
    answer = dict(vector)
    for pivot, row in chart:
        coefficient = answer.pop(pivot, _ZERO)
        if not coefficient:
            continue
        if row.get(pivot) != _ONE:
            raise RuntimeError("a Boolean unit-pivot chart changed its pivot")
        for coordinate, entry in row.items():
            if coordinate == pivot:
                continue
            _toggle(
                answer,
                coordinate,
                budget.multiply(coefficient, entry),
                budget,
            )
    return answer


def _checked_minimal_relations(
    minimal_relations: Sequence[BipartiteDualLayer],
) -> tuple[BipartiteDualLayer, ...]:
    try:
        minimal = tuple(
            (tuple(layer[0]), tuple(layer[1]))
            for layer in minimal_relations
        )
    except (IndexError, TypeError) as error:
        raise ValueError(
            "minimal relation layers must be bipartite"
        ) from error
    if not minimal or any(len(layer) != 2 for layer in minimal):
        raise ValueError("minimal relation layers must be nonempty and bipartite")
    if any(minimal[0]):
        raise ValueError("degree-one minimal relations are not allowed")
    return minimal


def _affine_defining_relations(
    minimal: tuple[BipartiteDualLayer, ...],
    slots: tuple[FilteredTailSlot, ...],
) -> tuple[
    tuple[int, RelationComponents, RelationTailComponents],
    ...,
]:
    """Return every defining relation with its filtered-tail components."""

    tails: dict[
        tuple[int, int, int],
        list[tuple[int, int, int, int]],
    ] = {}
    for slot_index, slot in enumerate(slots):
        tails.setdefault(
            (slot.degree, slot.start, slot.relation_index),
            [],
        ).append(
            (
                slot_index,
                slot.start,
                slot.target_degree,
                slot.target_representative,
            )
        )
    answer = []
    flat_index = 0
    for degree in range(2, len(minimal) + 1):
        for start in (0, 1):
            for relation_index, leading in enumerate(
                minimal[degree - 1][start]
            ):
                answer.append(
                    (
                        flat_index,
                        ((start, degree, int(leading)),),
                        tuple(
                            tails.get(
                                (degree, start, relation_index),
                                (),
                            )
                        ),
                    )
                )
                flat_index += 1
    return tuple(answer)


def _build_unit_pivot_chart(
    templates: tuple[RowTemplate, ...],
    *,
    expected_ideal_rank: int | None,
    budget: _PolynomialBudget,
) -> tuple[tuple[int, PolynomialVector], ...] | None:
    bases, combinations = _canonical_basis_with_coefficients(
        tuple(base for base, _effects in templates)
    )
    if (
        expected_ideal_rank is not None
        and len(bases) != expected_ideal_rank
    ):
        raise RuntimeError(
            "the homogeneous ideal rank does not match the prescribed quotient"
        )
    if len(bases) > FILTERED_FAMILY_MAXIMUM_CHART_RANK:
        return None
    chart_templates = tuple(
        _combine_affine_rows(templates, coefficients)
        for coefficients in combinations
    )
    pivot_coordinates = tuple(base.bit_length() - 1 for base in bases)
    pivot_set = set(pivot_coordinates)
    if len(pivot_set) != len(pivot_coordinates):
        raise RuntimeError("the homogeneous ideal basis repeats a pivot")
    rows = []
    for base, template in zip(bases, chart_templates, strict=True):
        pivot = base.bit_length() - 1
        vector = _affine_vector(template, budget)
        if vector.get(pivot) != _ONE:
            raise RuntimeError(
                "a homogeneous ideal pivot acquired a tail coefficient"
            )
        if any(
            coordinate in pivot_set
            and coordinate < pivot
            and polynomial
            for coordinate, polynomial in vector.items()
        ):
            raise RuntimeError(
                "filtered tails violated the unit-pivot degree order"
            )
        rows.append((pivot, vector))
    chart = tuple(sorted(rows))
    if any(
        coordinate in pivot_set
        for template in chart_templates
        for coordinate in _reduce_vector(
            _affine_vector(template, budget),
            chart,
            budget,
        )
    ):
        raise RuntimeError("the Boolean unit-pivot chart did not eliminate itself")
    return chart


def _polynomial_key(
    polynomial: BooleanPolynomial,
) -> tuple[int, ...]:
    return tuple(
        sorted(
            polynomial,
            key=lambda monomial: (monomial.bit_count(), monomial),
        )
    )


def _boolean_equations_imply_zero(
    equations: frozenset[tuple[int, ...]],
    targets: frozenset[tuple[int, ...]],
    *,
    variable_count: int,
) -> str | None:
    """Prove that Boolean equations force every target to vanish.

    The polynomial representation is algebraic normal form: each integer is
    the support mask of a square-free monomial, and the tuple is their XOR.
    Literal inclusion is the cheap certificate.  Otherwise Z3 decides the
    exact finite Boolean implication by searching for an assignment satisfying
    all equations and at least one nonzero target.
    """

    nonzero_targets = frozenset(target for target in targets if target)
    if not nonzero_targets:
        return "vacuous"
    if nonzero_targets <= equations:
        return "direct-flatness-equation-membership"

    import z3

    variables = tuple(
        z3.Bool(f"filtered_tail_{index}") for index in range(variable_count)
    )
    monomials: dict[int, z3.BoolRef] = {
        0: z3.BoolVal(True),
    }

    def monomial(mask: int) -> z3.BoolRef:
        cached = monomials.get(mask)
        if cached is not None:
            return cached
        factors = tuple(
            variables[index]
            for index in range(variable_count)
            if mask >> index & 1
        )
        if not factors:
            value = z3.BoolVal(True)
        elif len(factors) == 1:
            value = factors[0]
        else:
            value = z3.And(*factors)
        monomials[mask] = value
        return value

    def polynomial(key: tuple[int, ...]) -> z3.BoolRef:
        terms = tuple(monomial(mask) for mask in key)
        if not terms:
            return z3.BoolVal(False)
        if len(terms) == 1:
            return terms[0]
        return z3.Xor(*terms)

    solver = z3.Solver()
    solver.add(*(z3.Not(polynomial(equation)) for equation in equations))
    solver.add(z3.Or(*(polynomial(target) for target in nonzero_targets)))
    result = solver.check()
    if result == z3.unsat:
        return "z3-exact-boolean-implication"
    if result == z3.sat or result == z3.unknown:
        return None
    raise RuntimeError("Z3 returned an unrecognized Boolean result")


def gf2_filtered_family_common_relation_socle_certificate(
    arrow_counts: BipartiteArrowCounts,
    minimal_relations: Sequence[BipartiteDualLayer],
    slots: Sequence[FilteredTailSlot],
    *,
    max_degree: int,
    expected_quotient_dimension: int,
    ideal_row_templates: Sequence[RowTemplate] | None = None,
) -> GF2FilteredFamilyRelationSocleCertificate | None:
    """Close a complete binary tail family by one minimal defining relation.

    The function is an optional completion-safe screen.  It returns ``None``
    for a miss, an unsupported large chart, or a symbolic-budget exhaustion;
    callers then continue with their exact tail census.

    A returned certificate covers the whole raw tail cube in the following
    sense: non-flat specializations do not realize the prescribed radical
    profile. On the flat locus, minimality is certified either by transferring
    a second unit-pivot chart for ``RI+IR`` through degree
    ``max_degree + 1`` or, for a tail-independent candidate, by a fixed
    functional that separates the chosen relation from every coefficient of
    that affine row family.  The chosen relation itself may have filtered
    tails.  Its annihilation channels then vanish on the flat locus, so every
    flat specialization has the recorded relation-socle recurrence.
    """

    try:
        arrows = tuple(arrow_counts)
    except TypeError as error:
        raise ValueError("arrow_counts must contain two entries") from error
    if (
        len(arrows) != 2
        or any(
            not isinstance(value, int)
            or isinstance(value, bool)
            or value < 1
            for value in arrows
        )
    ):
        raise ValueError("arrow_counts must be two positive integers")
    if (
        not isinstance(max_degree, int)
        or isinstance(max_degree, bool)
        or max_degree < 2
    ):
        raise ValueError("max_degree must be an integer at least two")
    if (
        not isinstance(expected_quotient_dimension, int)
        or isinstance(expected_quotient_dimension, bool)
        or expected_quotient_dimension < 2 + sum(arrows)
    ):
        raise ValueError("expected_quotient_dimension is invalid")
    minimal = _checked_minimal_relations(minimal_relations)
    try:
        checked_slots = tuple(slots)
    except TypeError as error:
        raise ValueError("slots must be a sequence") from error
    if any(not isinstance(slot, FilteredTailSlot) for slot in checked_slots):
        raise ValueError("slots must contain FilteredTailSlot values")
    if (
        len(checked_slots)
        < FILTERED_FAMILY_MINIMUM_TAIL_COORDINATES
    ):
        return None
    defining_relations = _affine_defining_relations(
        minimal,
        checked_slots,
    )
    if not defining_relations:
        return None
    templates = (
        tuple(ideal_row_templates)
        if ideal_row_templates is not None
        else filtered_ideal_row_templates(
            arrows,
            minimal,
            checked_slots,
            max_degree,
        )
    )
    if len(templates) > FILTERED_FAMILY_MAXIMUM_IDEAL_ROWS:
        return None
    ambient = _block_offsets(arrows, max_degree)[1]
    expected_ideal_rank = (
        2
        + sum(arrows)
        + ambient
        - expected_quotient_dimension
    )
    if expected_ideal_rank < 0:
        raise ValueError("the prescribed quotient exceeds its path ambient")
    below_cutoff_minimal_relation_count = sum(
        len(minimal[degree - 1][start])
        for degree in range(2, max_degree + 1)
        for start in (0, 1)
    )
    radical_multiple_templates = filtered_radical_multiple_row_templates(
        arrows,
        minimal,
        checked_slots,
        max_degree + 1,
    )
    if (
        len(radical_multiple_templates)
        > FILTERED_FAMILY_MAXIMUM_IDEAL_ROWS
    ):
        return None

    budget = _PolynomialBudget()
    try:
        chart = _build_unit_pivot_chart(
            templates,
            expected_ideal_rank=expected_ideal_rank,
            budget=budget,
        )
        if chart is None:
            return None
        candidates = []
        for relation_index, components, tail_components in defining_relations:
            start = components[0][0]
            end = (start + components[0][1]) % 2
            relation_template = (
                _component_vector(
                    components,
                    arrow_counts=arrows,
                    max_degree=max_degree + 1,
                ),
                tuple(
                    (
                        slot_index,
                        _component_vector(
                            ((tail_start, degree, bits),),
                            arrow_counts=arrows,
                            max_degree=max_degree + 1,
                        ),
                    )
                    for slot_index, tail_start, degree, bits in tail_components
                ),
            )
            for module_side in ("right", "left"):
                channels = _relation_annihilation_channel_polynomials(
                    components,
                    arrow_counts=arrows,
                    max_degree=max_degree,
                    module_side=module_side,
                )
                channel_effects = tuple(
                    (
                        slot_index,
                        _relation_annihilation_channel_polynomials(
                            ((tail_start, degree, bits),),
                            arrow_counts=arrows,
                            max_degree=max_degree,
                            module_side=module_side,
                        ),
                    )
                    for slot_index, tail_start, degree, bits in tail_components
                )
                residuals = tuple(
                    _reduce_vector(
                        _affine_vector(
                            (
                                channel,
                                tuple(
                                    (slot_index, effects[channel_index])
                                    for slot_index, effects in channel_effects
                                    if effects[channel_index]
                                ),
                            ),
                            budget,
                        ),
                        chart,
                        budget,
                    )
                    for channel_index, channel in enumerate(channels)
                )
                polynomial_keys = tuple(
                    sorted(
                        {
                            _polynomial_key(polynomial)
                            for residual in residuals
                            for polynomial in residual.values()
                            if polynomial
                        },
                        key=lambda polynomial: (
                            max(
                                (
                                    monomial.bit_count()
                                    for monomial in polynomial
                                ),
                                default=-1,
                            ),
                            len(polynomial),
                            polynomial,
                        ),
                    )
                )
                if (0,) in polynomial_keys:
                    continue
                candidates.append(
                    _Candidate(
                        relation_index=relation_index,
                        components=components,
                        tail_components=tail_components,
                        relation_template=relation_template,
                        module_side=module_side,
                        start=start,
                        end=end,
                        channels=channels,
                        residual_polynomials=polynomial_keys,
                    )
                )
        if not candidates:
            return None
        candidates.sort(
            key=lambda candidate: (
                len(candidate.required_polynomials),
                bool(candidate.tail_components),
                -candidate.components[0][1],
                candidate.relation_index,
                candidate.module_side,
            )
        )
        required_channel_polynomials = frozenset(
            polynomial
            for candidate in candidates
            for polynomial in candidate.required_polynomials
        )
        witnesses: dict[tuple[int, ...], tuple[int, int]] = {}
        flatness_equations = set()
        for row_index, template in enumerate(templates):
            residual = _reduce_vector(
                _affine_vector(template, budget),
                chart,
                budget,
            )
            for coordinate, polynomial in residual.items():
                if not polynomial:
                    continue
                key = _polynomial_key(polynomial)
                flatness_equations.add(key)
                if (
                    key in required_channel_polynomials
                    and key not in witnesses
                ):
                    witnesses[key] = (row_index, coordinate)

        radical_multiple_chart = _build_unit_pivot_chart(
            radical_multiple_templates,
            expected_ideal_rank=None,
            budget=budget,
        )
        if radical_multiple_chart is None:
            return None
        homogeneous_radical_multiple_rank = len(
            radical_multiple_chart
        )
        radical_multiple_equations = {
            _polynomial_key(polynomial)
            for template in radical_multiple_templates
            for polynomial in _reduce_vector(
                _affine_vector(template, budget),
                radical_multiple_chart,
                budget,
            ).values()
            if polynomial
        }
        checked_flatness_equations = frozenset(flatness_equations)
        checked_radical_multiple_equations = frozenset(
            radical_multiple_equations
        )
        minimality_implication_method = _boolean_equations_imply_zero(
            checked_flatness_equations,
            checked_radical_multiple_equations,
            variable_count=len(checked_slots),
        )

        selected = None
        selected_fixed_minimality_dual = None
        selected_minimality_method = None
        channel_implication_method = None
        fixed_minimality_duals: dict[
            int,
            _FixedMinimalityDual | None,
        ] = {}
        for candidate in candidates:
            minimality_residual = _reduce_vector(
                _affine_vector(candidate.relation_template, budget),
                radical_multiple_chart,
                budget,
            )
            candidate_minimality_method = None
            candidate_fixed_minimality_dual = None
            if (
                minimality_implication_method is not None
                and _ONE in minimality_residual.values()
            ):
                candidate_minimality_method = minimality_implication_method
            else:
                if candidate.relation_index not in fixed_minimality_duals:
                    fixed_minimality_duals[candidate.relation_index] = (
                        _fixed_minimality_dual(
                            candidate,
                            radical_multiple_templates,
                            arrow_counts=arrows,
                            max_degree=max_degree + 1,
                        )
                    )
                candidate_fixed_minimality_dual = (
                    fixed_minimality_duals[candidate.relation_index]
                )
                if candidate_fixed_minimality_dual is not None:
                    candidate_minimality_method = (
                        "fixed-radical-multiple-coefficient-span-dual"
                    )
            if candidate_minimality_method is None:
                continue
            implication_method = _boolean_equations_imply_zero(
                checked_flatness_equations,
                candidate.required_polynomials,
                variable_count=len(checked_slots),
            )
            if implication_method is not None:
                selected = candidate
                selected_fixed_minimality_dual = (
                    candidate_fixed_minimality_dual
                )
                selected_minimality_method = candidate_minimality_method
                channel_implication_method = implication_method
                break
        if selected is None:
            return None
    except _PolynomialBudgetExceeded:
        return None
    if channel_implication_method is None:
        raise RuntimeError("a selected relation has no implication certificate")
    if selected_minimality_method is None:
        raise RuntimeError("a selected relation has no minimality certificate")

    rank_scope = (
        "flat-family-certified-minimal-affine-relation"
        if selected.tail_components
        else "flat-family-certified-minimal-relation"
    )
    block = GF2RelationSocleRecurrenceBlock(
        module_side=selected.module_side,
        relation_start=selected.start,
        relation_end=selected.end,
        recurrence_rank=1,
        rank_scope=rank_scope,
        witness_components=(selected.components,),
        witness_tail_components=(
            (selected.tail_components,)
            if selected.tail_components
            else ()
        ),
    )
    relation_certificate = GF2RelationSocleRecurrenceCertificate(
        loewy_length=max_degree + 1,
        blocks=(block,),
        search_scope=rank_scope,
    )
    flatness_witnesses = tuple(
        (
            polynomial,
            witnesses[polynomial][0],
            witnesses[polynomial][1],
        )
        for polynomial in selected.residual_polynomials
        if polynomial in witnesses
    )
    return GF2FilteredFamilyRelationSocleCertificate(
        loewy_length=max_degree + 1,
        tail_coordinate_count=len(checked_slots),
        raw_tail_assignment_count=1 << len(checked_slots),
        ideal_row_template_count=len(templates),
        homogeneous_ideal_rank=expected_ideal_rank,
        radical_multiple_row_template_count=len(
            radical_multiple_templates
        ),
        homogeneous_radical_multiple_rank=(
            homogeneous_radical_multiple_rank
        ),
        below_cutoff_minimal_relation_count=(
            below_cutoff_minimal_relation_count
        ),
        flatness_equation_count=len(checked_flatness_equations),
        radical_multiple_rank_equation_count=len(
            checked_radical_multiple_equations
        ),
        minimality_implication_method=selected_minimality_method,
        channel_implication_method=channel_implication_method,
        witness_relation_index=selected.relation_index,
        witness_relation_components=selected.components,
        witness_relation_tail_components=selected.tail_components,
        module_side=selected.module_side,
        relation_start=selected.start,
        relation_end=selected.end,
        channel_count=len(selected.channels),
        nonzero_channel_residual_count=len(
            selected.residual_polynomials
        ),
        channel_residual_polynomials=selected.residual_polynomials,
        flatness_witnesses=flatness_witnesses,
        fixed_minimality_dual=selected_fixed_minimality_dual,
        relation_socle_certificate=relation_certificate,
    )


def _sum_row_templates(
    templates: Sequence[RowTemplate],
) -> RowTemplate:
    """Return the pointwise sum of affine binary row templates."""

    base = 0
    effects: dict[int, int] = {}
    for template_base, template_effects in templates:
        base ^= template_base
        for slot_index, effect in template_effects:
            value = effects.get(slot_index, 0) ^ effect
            if value:
                effects[slot_index] = value
            else:
                effects.pop(slot_index, None)
    return base, tuple(sorted(effects.items()))


def _vector_components(
    value: int,
    *,
    arrow_counts: tuple[int, int],
    max_degree: int,
) -> RelationComponents:
    """Split one truncated path vector into its homogeneous components."""

    offsets, ambient = _block_offsets(arrow_counts, max_degree)
    if value < 0 or value >> ambient:
        raise RuntimeError("a filtered row lies outside its path ambient")
    answer = []
    for degree in range(2, max_degree + 1):
        for start in (0, 1):
            offset, width = offsets[(degree, start)]
            bits = (value >> offset) & ((1 << width) - 1)
            if bits:
                answer.append((start, degree, bits))
    return tuple(answer)


def _template_endpoint(
    template: RowTemplate,
    *,
    arrow_counts: tuple[int, int],
    max_degree: int,
) -> tuple[int, int] | None:
    """Return the common endpoint block of every coefficient in a row."""

    endpoints = {
        (start, (start + degree) % 2)
        for value in (
            template[0],
            *(effect for _slot_index, effect in template[1]),
        )
        for start, degree, _bits in _vector_components(
            value,
            arrow_counts=arrow_counts,
            max_degree=max_degree,
        )
    }
    if not endpoints:
        return None
    if len(endpoints) != 1:
        raise RuntimeError(
            "an affine radical-multiple row mixes endpoint blocks"
        )
    return next(iter(endpoints))


def _channel_count(
    *,
    arrow_counts: tuple[int, int],
    endpoint: tuple[int, int],
    module_side: str,
) -> int:
    start, end = endpoint
    if module_side == "right":
        return arrow_counts[start] * arrow_counts[end]
    if module_side == "left":
        return arrow_counts[1 - end] * arrow_counts[1 - start]
    raise ValueError("module_side must be 'right' or 'left'")


def _vector_channel_values(
    value: int,
    *,
    arrow_counts: tuple[int, int],
    endpoint: tuple[int, int],
    max_degree: int,
    module_side: str,
) -> tuple[int, ...]:
    """Return the ordered channel values of one path vector."""

    components = tuple(
        component
        for component in _vector_components(
            value,
            arrow_counts=arrow_counts,
            max_degree=max_degree + 1,
        )
        if component[1] <= max_degree
    )
    count = _channel_count(
        arrow_counts=arrow_counts,
        endpoint=endpoint,
        module_side=module_side,
    )
    if not components:
        return (0,) * count
    if {
        (start, (start + degree) % 2)
        for start, degree, _bits in components
    } != {endpoint}:
        raise RuntimeError("a channel source has the wrong endpoint block")
    channels = _relation_annihilation_channel_polynomials(
        components,
        arrow_counts=arrow_counts,
        max_degree=max_degree,
        module_side=module_side,
    )
    if len(channels) != count:
        raise RuntimeError("a relation channel block has the wrong width")
    return channels


def _reduced_symbolic_channel_column(
    template: RowTemplate,
    *,
    arrow_counts: tuple[int, int],
    endpoint: tuple[int, int],
    max_degree: int,
    module_side: str,
    ideal_chart: tuple[tuple[int, PolynomialVector], ...],
    budget: _PolynomialBudget,
) -> dict[SymbolicChannelCoordinate, BooleanPolynomial]:
    """Reduce all arrow channels of one affine row modulo the ideal chart."""

    base, effects = template
    base_channels = _vector_channel_values(
        base,
        arrow_counts=arrow_counts,
        endpoint=endpoint,
        max_degree=max_degree,
        module_side=module_side,
    )
    effect_channels = tuple(
        (
            slot_index,
            _vector_channel_values(
                effect,
                arrow_counts=arrow_counts,
                endpoint=endpoint,
                max_degree=max_degree,
                module_side=module_side,
            ),
        )
        for slot_index, effect in effects
    )
    answer = {}
    for channel_index, base_channel in enumerate(base_channels):
        residual = _reduce_vector(
            _affine_vector(
                (
                    base_channel,
                    tuple(
                        (slot_index, channels[channel_index])
                        for slot_index, channels in effect_channels
                        if channels[channel_index]
                    ),
                ),
                budget,
            ),
            ideal_chart,
            budget,
        )
        for coordinate, polynomial in residual.items():
            if polynomial:
                answer[(channel_index, coordinate)] = polynomial
    return answer


def _specialize_polynomial(
    polynomial: BooleanPolynomial,
    assignments: dict[int, bool],
) -> BooleanPolynomial:
    """Substitute fixed Boolean variables in algebraic normal form."""

    zero_mask = sum(
        1 << variable
        for variable, value in assignments.items()
        if not value
    )
    one_mask = sum(
        1 << variable
        for variable, value in assignments.items()
        if value
    )
    terms: set[int] = set()
    for monomial in polynomial:
        if monomial & zero_mask:
            continue
        specialized = monomial & ~one_mask
        if specialized in terms:
            terms.remove(specialized)
        else:
            terms.add(specialized)
    return frozenset(terms)


def _literal_specialization(
    equations: frozenset[tuple[int, ...]],
) -> tuple[
    tuple[tuple[int, bool], ...],
    tuple[tuple[int, ...], ...],
] | None:
    """Propagate literal equations and return an equivalent residual system."""

    assignments: dict[int, bool] = {}
    working = {
        frozenset(polynomial)
        for polynomial in equations
        if polynomial
    }
    while True:
        new_assignments: dict[int, bool] = {}
        for polynomial in working:
            value: tuple[int, bool] | None = None
            if (
                len(polynomial) == 1
                and (monomial := next(iter(polynomial)))
                and monomial & (monomial - 1) == 0
            ):
                value = (monomial.bit_length() - 1, False)
            elif (
                len(polynomial) == 2
                and 0 in polynomial
                and (
                    monomial := next(
                        term for term in polynomial if term
                    )
                )
                & (monomial - 1)
                == 0
            ):
                value = (monomial.bit_length() - 1, True)
            if value is None:
                continue
            coordinate, scalar = value
            previous = assignments.get(coordinate)
            if previous is not None and previous != scalar:
                return None
            pending = new_assignments.get(coordinate)
            if pending is not None and pending != scalar:
                return None
            if previous is None:
                new_assignments[coordinate] = scalar
        if not new_assignments:
            break
        assignments.update(new_assignments)
        specialized = {
            _specialize_polynomial(polynomial, assignments)
            for polynomial in working
        }
        if _ONE in specialized:
            return None
        working = {
            polynomial for polynomial in specialized if polynomial
        }
    if _ONE in working:
        return None
    residual = tuple(
        sorted(
            (_polynomial_key(polynomial) for polynomial in working),
            key=lambda polynomial: (
                max(
                    (
                        monomial.bit_count()
                        for monomial in polynomial
                    ),
                    default=-1,
                ),
                len(polynomial),
                polynomial,
            ),
        )
    )
    return tuple(sorted(assignments.items())), residual


def _specialized_symbolic_column(
    column: dict[SymbolicChannelCoordinate, BooleanPolynomial],
    assignments: dict[int, bool],
) -> dict[SymbolicChannelCoordinate, BooleanPolynomial]:
    answer = {}
    for coordinate, polynomial in column.items():
        specialized = _specialize_polynomial(polynomial, assignments)
        if specialized:
            answer[coordinate] = specialized
    return answer


def _freeze_symbolic_column(
    column: dict[int, BooleanPolynomial],
) -> SymbolicChannelColumn:
    return tuple(
        (coordinate, _polynomial_key(polynomial))
        for coordinate, polynomial in sorted(column.items())
        if polynomial
    )


def _xor_symbolic_columns(
    columns: Sequence[dict[int, BooleanPolynomial]],
) -> dict[int, BooleanPolynomial]:
    answer: dict[int, BooleanPolynomial] = {}
    for column in columns:
        for coordinate, polynomial in column.items():
            value = answer.get(coordinate, _ZERO).symmetric_difference(
                polynomial
            )
            if value:
                answer[coordinate] = frozenset(value)
            else:
                answer.pop(coordinate, None)
    return answer


def _adjusted_source_dual(
    candidate_template: RowTemplate,
    radical_coefficient_vectors: tuple[int, ...],
    *,
    ambient_dimension: int,
) -> GF2FilteredFamilyAdjustedSourceDual | None:
    """Detect an affine candidate modulo every specialized radical span."""

    base, effects = candidate_template
    candidate_effects = tuple(
        dict.fromkeys(
            effect for _slot_index, effect in effects if effect
        )
    )
    coefficient_basis = gf2_canonical_basis(
        (*radical_coefficient_vectors, *candidate_effects)
    )
    remainder = base
    for row in coefficient_basis:
        if remainder >> (row.bit_length() - 1) & 1:
            remainder ^= row
    if not remainder:
        return None
    free_bit = remainder & -remainder
    free_coordinate = free_bit.bit_length() - 1
    functional = free_bit | sum(
        1 << (row.bit_length() - 1)
        for row in coefficient_basis
        if row >> free_coordinate & 1
    )
    if (functional & base).bit_count() & 1 != 1:
        raise RuntimeError("the adjusted source dual misses its candidate")
    if any(
        (functional & vector).bit_count() & 1
        for vector in (
            *radical_coefficient_vectors,
            *candidate_effects,
        )
    ):
        raise RuntimeError(
            "the adjusted source dual does not annihilate its coefficient span"
        )
    return GF2FilteredFamilyAdjustedSourceDual(
        ambient_dimension=ambient_dimension,
        radical_coefficient_vector_count=len(
            radical_coefficient_vectors
        ),
        candidate_tail_coefficient_count=len(candidate_effects),
        coefficient_span_rank=len(coefficient_basis),
        functional=functional,
    )


def _z3_adjusted_incidence_prefix(
    *,
    equations: tuple[tuple[int, ...], ...],
    radical_columns: tuple[SymbolicChannelColumn, ...],
    candidates: tuple[
        GF2FilteredFamilyAdjustedRelationCandidate,
        ...,
    ],
    coordinate_count: int,
    variable_count: int,
) -> tuple[GF2FilteredFamilyAdjustedRelationCandidate, ...] | None:
    """Return the first candidate prefix whose common nonmembership is UNSAT."""

    import z3

    variables = tuple(
        z3.Bool(f"adjusted_tail_{index}")
        for index in range(variable_count)
    )
    monomial_cache: dict[int, z3.BoolRef] = {
        0: z3.BoolVal(True),
    }
    polynomial_cache: dict[tuple[int, ...], z3.BoolRef] = {
        (): z3.BoolVal(False),
    }

    def xor_all(expressions: Sequence[z3.BoolRef]) -> z3.BoolRef:
        values = tuple(expressions)
        if not values:
            return z3.BoolVal(False)
        answer = values[0]
        for value in values[1:]:
            answer = z3.Xor(answer, value)
        return answer

    def monomial(mask: int) -> z3.BoolRef:
        cached = monomial_cache.get(mask)
        if cached is not None:
            return cached
        factors = tuple(
            variables[index]
            for index in range(variable_count)
            if mask >> index & 1
        )
        value = factors[0] if len(factors) == 1 else z3.And(*factors)
        monomial_cache[mask] = value
        return value

    def polynomial(key: tuple[int, ...]) -> z3.BoolRef:
        cached = polynomial_cache.get(key)
        if cached is not None:
            return cached
        value = xor_all(tuple(monomial(mask) for mask in key))
        polynomial_cache[key] = value
        return value

    solver = z3.Solver()
    solver.set(
        timeout=FILTERED_FAMILY_ADJUSTED_Z3_TIMEOUT_MILLISECONDS
    )
    if equations:
        solver.add(
            *(z3.Not(polynomial(equation)) for equation in equations)
        )
    tested = []
    for candidate_index, candidate in enumerate(candidates):
        dual = tuple(
            z3.Bool(f"adjusted_dual_{candidate_index}_{coordinate}")
            for coordinate in range(coordinate_count)
        )
        for column in radical_columns:
            solver.add(
                z3.Not(
                    xor_all(
                        tuple(
                            z3.And(dual[coordinate], polynomial(entry))
                            for coordinate, entry in column
                        )
                    )
                )
            )
        solver.add(
            xor_all(
                tuple(
                    z3.And(dual[coordinate], polynomial(entry))
                    for coordinate, entry in candidate.channel_column
                )
            )
        )
        tested.append(candidate)
        result = solver.check()
        if result == z3.unsat:
            return tuple(tested)
        if result == z3.unknown:
            raise _AdjustedSolverResourceFailure(
                f"Z3 did not decide the adjusted incidence query: "
                f"{solver.reason_unknown()}"
            )
        if result != z3.sat:
            raise RuntimeError("Z3 returned an unrecognized Boolean result")
    return None


def gf2_filtered_family_adjusted_relation_socle_certificate(
    arrow_counts: BipartiteArrowCounts,
    minimal_relations: Sequence[BipartiteDualLayer],
    slots: Sequence[FilteredTailSlot],
    *,
    max_degree: int,
    expected_quotient_dimension: int,
    ideal_row_templates: Sequence[RowTemplate] | None = None,
) -> GF2FilteredFamilyAdjustedRelationSocleCertificate | None:
    """Close a binary tail family by a small ``RI+IR``-adjusted block.

    The function is an optional exact screen.  A positive result proves that
    every flat specialization has a uniformly nonzero minimal-relation class
    with an arrow-annihilated representative.  Unsupported block sizes,
    exhausted symbolic budgets, solver resource failures, and ordinary misses
    return ``None`` so that callers continue with the complete tail census.
    """

    try:
        arrows = tuple(arrow_counts)
    except TypeError as error:
        raise ValueError("arrow_counts must contain two entries") from error
    if (
        len(arrows) != 2
        or any(
            not isinstance(value, int)
            or isinstance(value, bool)
            or value < 1
            for value in arrows
        )
    ):
        raise ValueError("arrow_counts must be two positive integers")
    if (
        not isinstance(max_degree, int)
        or isinstance(max_degree, bool)
        or max_degree < 2
    ):
        raise ValueError("max_degree must be an integer at least two")
    if (
        not isinstance(expected_quotient_dimension, int)
        or isinstance(expected_quotient_dimension, bool)
        or expected_quotient_dimension < 2 + sum(arrows)
    ):
        raise ValueError("expected_quotient_dimension is invalid")
    minimal = _checked_minimal_relations(minimal_relations)
    try:
        checked_slots = tuple(slots)
    except TypeError as error:
        raise ValueError("slots must be a sequence") from error
    if any(not isinstance(slot, FilteredTailSlot) for slot in checked_slots):
        raise ValueError("slots must contain FilteredTailSlot values")
    if len(checked_slots) < FILTERED_FAMILY_MINIMUM_TAIL_COORDINATES:
        return None
    templates = (
        tuple(ideal_row_templates)
        if ideal_row_templates is not None
        else filtered_ideal_row_templates(
            arrows,
            minimal,
            checked_slots,
            max_degree,
        )
    )
    if len(templates) > FILTERED_FAMILY_MAXIMUM_IDEAL_ROWS:
        return None
    ambient = _block_offsets(arrows, max_degree)[1]
    expected_ideal_rank = (
        2
        + sum(arrows)
        + ambient
        - expected_quotient_dimension
    )
    if expected_ideal_rank < 0:
        raise ValueError("the prescribed quotient exceeds its path ambient")
    defining_rows = _affine_defining_relations(minimal, checked_slots)
    if not defining_rows:
        return None
    radical_templates = filtered_radical_multiple_row_templates(
        arrows,
        minimal,
        checked_slots,
        max_degree + 1,
    )
    if len(radical_templates) > FILTERED_FAMILY_MAXIMUM_IDEAL_ROWS:
        return None

    budget = _PolynomialBudget()
    try:
        ideal_chart = _build_unit_pivot_chart(
            templates,
            expected_ideal_rank=expected_ideal_rank,
            budget=budget,
        )
        if ideal_chart is None:
            return None
        flatness_equations = frozenset(
            _polynomial_key(polynomial)
            for template in templates
            for polynomial in _reduce_vector(
                _affine_vector(template, budget),
                ideal_chart,
                budget,
            ).values()
            if polynomial
        )
        specialization = _literal_specialization(flatness_equations)
        if specialization is None:
            return None
        fixed_assignments, residual_equations = specialization
        fixed_assignment_map = dict(fixed_assignments)

        adjusted_relations = []
        for relation_index, components, tail_components in defining_rows:
            start = components[0][0]
            end = (start + components[0][1]) % 2
            adjusted_relations.append(
                _AdjustedDefiningRelation(
                    relation_index=relation_index,
                    components=components,
                    tail_components=tail_components,
                    template=(
                        _component_vector(
                            components,
                            arrow_counts=arrows,
                            max_degree=max_degree + 1,
                        ),
                        tuple(
                            (
                                slot_index,
                                _component_vector(
                                    ((tail_start, degree, bits),),
                                    arrow_counts=arrows,
                                    max_degree=max_degree + 1,
                                ),
                            )
                            for (
                                slot_index,
                                tail_start,
                                degree,
                                bits,
                            ) in tail_components
                        ),
                    ),
                    start=start,
                    end=end,
                )
            )
        relations_by_endpoint: dict[
            tuple[int, int],
            list[_AdjustedDefiningRelation],
        ] = {}
        for relation in adjusted_relations:
            relations_by_endpoint.setdefault(
                (relation.start, relation.end),
                [],
            ).append(relation)
        radical_by_endpoint: dict[
            tuple[int, int],
            list[tuple[int, RowTemplate]],
        ] = {}
        for template_index, template in enumerate(radical_templates):
            endpoint = _template_endpoint(
                template,
                arrow_counts=arrows,
                max_degree=max_degree + 1,
            )
            if endpoint is not None:
                radical_by_endpoint.setdefault(endpoint, []).append(
                    (template_index, template)
                )

        endpoint_order = sorted(
            relations_by_endpoint,
            key=lambda endpoint: (
                endpoint[0] != endpoint[1],
                endpoint,
            ),
        )
        source_cache: dict[
            tuple[tuple[int, int], int],
            tuple[
                RowTemplate,
                RelationComponents,
                RelationTailComponents,
                GF2FilteredFamilyAdjustedSourceDual,
            ]
            | None,
        ] = {}
        path_ambient = _block_offsets(arrows, max_degree + 1)[1]
        for endpoint in endpoint_order:
            block_relations = tuple(relations_by_endpoint[endpoint])
            if not (
                1
                <= len(block_relations)
                <= FILTERED_FAMILY_ADJUSTED_MAXIMUM_BLOCK_RELATIONS
            ):
                continue
            endpoint_radical_rows = tuple(
                radical_by_endpoint.get(endpoint, ())
            )
            if (
                len(endpoint_radical_rows)
                > FILTERED_FAMILY_ADJUSTED_MAXIMUM_ENDPOINT_RADICAL_ROWS
            ):
                continue
            endpoint_radical_templates = tuple(
                template for _template_index, template in endpoint_radical_rows
            )
            radical_coefficient_vectors = tuple(
                dict.fromkeys(
                    vector
                    for base, effects in endpoint_radical_templates
                    for vector in (
                        base,
                        *(effect for _slot_index, effect in effects),
                    )
                    if vector
                )
            )
            for coefficient_vector in range(
                1,
                1 << len(block_relations),
            ):
                selected_relations = tuple(
                    relation
                    for index, relation in enumerate(block_relations)
                    if coefficient_vector >> index & 1
                )
                candidate_template = _sum_row_templates(
                    tuple(
                        relation.template
                        for relation in selected_relations
                    )
                )
                source_dual = _adjusted_source_dual(
                    candidate_template,
                    radical_coefficient_vectors,
                    ambient_dimension=path_ambient,
                )
                if source_dual is None:
                    source_cache[(endpoint, coefficient_vector)] = None
                    continue
                components = _vector_components(
                    candidate_template[0],
                    arrow_counts=arrows,
                    max_degree=max_degree + 1,
                )
                tail_components = tuple(
                    (
                        slot_index,
                        start,
                        degree,
                        bits,
                    )
                    for slot_index, effect in candidate_template[1]
                    for start, degree, bits in _vector_components(
                        effect,
                        arrow_counts=arrows,
                        max_degree=max_degree + 1,
                    )
                )
                source_cache[(endpoint, coefficient_vector)] = (
                    candidate_template,
                    components,
                    tail_components,
                    source_dual,
                )
            if not any(
                source_cache[(endpoint, coefficient_vector)]
                is not None
                for coefficient_vector in range(
                    1,
                    1 << len(block_relations),
                )
            ):
                continue

            for module_side in ("right", "left"):
                raw_radical_rows = tuple(
                    (
                        template_index,
                        _specialized_symbolic_column(
                            _reduced_symbolic_channel_column(
                                template,
                                arrow_counts=arrows,
                                endpoint=endpoint,
                                max_degree=max_degree,
                                module_side=module_side,
                                ideal_chart=ideal_chart,
                                budget=budget,
                            ),
                            fixed_assignment_map,
                        ),
                    )
                    for template_index, template in endpoint_radical_rows
                )
                nonzero_radical_rows = tuple(
                    (template_index, column)
                    for template_index, column in raw_radical_rows
                    if column
                )
                nonzero_radical_columns = tuple(
                    column for _template_index, column in nonzero_radical_rows
                )
                distinct_raw_radical_columns = tuple(
                    dict.fromkeys(
                        tuple(
                            (
                                coordinate,
                                _polynomial_key(polynomial),
                            )
                            for coordinate, polynomial in sorted(
                                column.items()
                            )
                        )
                        for column in nonzero_radical_columns
                    )
                )
                if (
                    len(distinct_raw_radical_columns)
                    > FILTERED_FAMILY_ADJUSTED_MAXIMUM_DISTINCT_CHANNEL_COLUMNS
                ):
                    continue
                raw_relation_columns = tuple(
                    _specialized_symbolic_column(
                        _reduced_symbolic_channel_column(
                            relation.template,
                            arrow_counts=arrows,
                            endpoint=endpoint,
                            max_degree=max_degree,
                            module_side=module_side,
                            ideal_chart=ideal_chart,
                            budget=budget,
                        ),
                        fixed_assignment_map,
                    )
                    for relation in block_relations
                )
                channel_coordinates = tuple(
                    sorted(
                        {
                            coordinate
                            for column in (
                                *nonzero_radical_columns,
                                *raw_relation_columns,
                            )
                            for coordinate in column
                        }
                    )
                )
                if (
                    len(channel_coordinates)
                    > FILTERED_FAMILY_ADJUSTED_MAXIMUM_CHANNEL_COORDINATES
                ):
                    continue
                coordinate_indices = {
                    coordinate: index
                    for index, coordinate in enumerate(channel_coordinates)
                }

                def compressed(
                    column: dict[
                        SymbolicChannelCoordinate,
                        BooleanPolynomial,
                    ],
                ) -> dict[int, BooleanPolynomial]:
                    return {
                        coordinate_indices[coordinate]: polynomial
                        for coordinate, polynomial in column.items()
                    }

                radical_column_sources = {}
                for template_index, column in nonzero_radical_rows:
                    frozen = _freeze_symbolic_column(
                        compressed(column)
                    )
                    radical_column_sources.setdefault(
                        frozen,
                        template_index,
                    )
                distinct_radical_columns = tuple(
                    radical_column_sources
                )
                distinct_radical_column_sources = tuple(
                    radical_column_sources.values()
                )
                compressed_relation_columns = tuple(
                    compressed(column)
                    for column in raw_relation_columns
                )
                candidates = []
                for coefficient_vector in range(
                    1,
                    1 << len(block_relations),
                ):
                    source = source_cache[
                        (endpoint, coefficient_vector)
                    ]
                    if source is None:
                        continue
                    (
                        _candidate_template,
                        components,
                        tail_components,
                        source_dual,
                    ) = source
                    selected_indices = tuple(
                        index
                        for index in range(len(block_relations))
                        if coefficient_vector >> index & 1
                    )
                    candidate_column = _xor_symbolic_columns(
                        tuple(
                            compressed_relation_columns[index]
                            for index in selected_indices
                        )
                    )
                    frozen_column = _freeze_symbolic_column(
                        candidate_column
                    )
                    candidates.append(
                        GF2FilteredFamilyAdjustedRelationCandidate(
                            coefficient_vector=coefficient_vector,
                            relation_indices=tuple(
                                block_relations[index].relation_index
                                for index in selected_indices
                            ),
                            relation_components=components,
                            relation_tail_components=tail_components,
                            source_dual=source_dual,
                            channel_column=frozen_column,
                        )
                    )
                candidates.sort(
                    key=lambda candidate: (
                        sum(
                            0 in polynomial
                            for _coordinate, polynomial in (
                                candidate.channel_column
                            )
                        ),
                        len(candidate.channel_column),
                        sum(
                            len(polynomial)
                            for _coordinate, polynomial in (
                                candidate.channel_column
                            )
                        ),
                        candidate.coefficient_vector.bit_count(),
                        candidate.coefficient_vector,
                    )
                )
                try:
                    import z3
                except ImportError:
                    return None
                try:
                    tested_candidates = _z3_adjusted_incidence_prefix(
                        equations=residual_equations,
                        radical_columns=distinct_radical_columns,
                        candidates=tuple(candidates),
                        coordinate_count=len(channel_coordinates),
                        variable_count=len(checked_slots),
                    )
                except (
                    _AdjustedSolverResourceFailure,
                    z3.Z3Exception,
                ):
                    return None
                if tested_candidates is None:
                    continue

                block = GF2RelationSocleRecurrenceBlock(
                    module_side=module_side,
                    relation_start=endpoint[0],
                    relation_end=endpoint[1],
                    recurrence_rank=1,
                    rank_scope=(
                        "flat-family-W-adjusted-relation-incidence-"
                        "lower-bound"
                    ),
                    witness_components=(),
                    witness_tail_components=(),
                )
                relation_certificate = (
                    GF2RelationSocleRecurrenceCertificate(
                        loewy_length=max_degree + 1,
                        blocks=(block,),
                        search_scope=(
                            "flat-family-W-adjusted-relation-incidence"
                        ),
                    )
                )
                return (
                    GF2FilteredFamilyAdjustedRelationSocleCertificate(
                        loewy_length=max_degree + 1,
                        tail_coordinate_count=len(checked_slots),
                        raw_tail_assignment_count=(
                            1 << len(checked_slots)
                        ),
                        ideal_row_template_count=len(templates),
                        homogeneous_ideal_rank=expected_ideal_rank,
                        flatness_equation_count=len(
                            flatness_equations
                        ),
                        flatness_equations=residual_equations,
                        fixed_tail_assignments=fixed_assignments,
                        radical_multiple_row_template_count=len(
                            radical_templates
                        ),
                        endpoint_radical_multiple_row_template_count=len(
                            endpoint_radical_templates
                        ),
                        endpoint_radical_coefficient_vector_count=len(
                            radical_coefficient_vectors
                        ),
                        defining_relation_count=len(adjusted_relations),
                        block_relation_indices=tuple(
                            relation.relation_index
                            for relation in block_relations
                        ),
                        module_side=module_side,
                        relation_start=endpoint[0],
                        relation_end=endpoint[1],
                        channel_count=_channel_count(
                            arrow_counts=arrows,
                            endpoint=endpoint,
                            module_side=module_side,
                        ),
                        channel_coordinates=channel_coordinates,
                        nonzero_radical_channel_column_count=len(
                            nonzero_radical_columns
                        ),
                        distinct_radical_channel_columns=(
                            distinct_radical_columns
                        ),
                        distinct_radical_channel_column_sources=(
                            distinct_radical_column_sources
                        ),
                        tested_candidates=tested_candidates,
                        solver_result="unsat",
                        relation_socle_certificate=relation_certificate,
                    )
                )
    except _PolynomialBudgetExceeded:
        return None
    return None


@dataclass(frozen=True)
class GF2CompleteLinearFamilyRelationSocleCertificate:
    """An exact positive relation-socle rank on a complete linear flat chart."""

    loewy_length: int
    tail_coordinate_count: int
    raw_tail_assignment_count: int
    flat_parameter_count: int
    flat_tail_assignment_count: int
    parameter_basis: tuple[int, ...]
    linear_flat_stages: tuple[dict[str, int], ...]
    module_side: str
    relation_start: int
    relation_end: int
    radical_multiple_row_count: int
    defining_relation_count: int
    active_parameters: tuple[int, ...]
    tested_active_assignment_count: int
    minimum_recurrence_rank: int
    source_quotient_reduction: GF2BooleanUnitReduction
    radical_channel_reduction: GF2BooleanUnitReduction
    combined_channel_reduction: GF2BooleanUnitReduction
    relation_socle_certificate: GF2RelationSocleRecurrenceCertificate

    @property
    def closes_prescribed_profile(self) -> bool:
        """Whether every flat specialization has a forbidden simple summand."""

        return (
            self.minimum_recurrence_rank > 0
            and self.relation_socle_certificate.closes_prescribed_profile
        )

    def to_dict(self) -> dict[str, object]:
        """Return the exact finite rank-certificate record."""

        def reduction_record(
            reduction: GF2BooleanUnitReduction,
        ) -> dict[str, object]:
            return {
                "unit_rank": reduction.unit_rank,
                "residual_summary": reduction.summary(),
                "residual_rows": reduction.serialized_rows(),
                "residual_columns": list(reduction.residual_columns),
            }

        return {
            "method": "complete-linear-flat-family-exact-rank-difference-v1",
            "field": "GF(2)",
            "loewy_length": self.loewy_length,
            "tail_coordinate_count": self.tail_coordinate_count,
            "raw_tail_assignment_count": self.raw_tail_assignment_count,
            "flat_parameter_count": self.flat_parameter_count,
            "flat_tail_assignment_count": self.flat_tail_assignment_count,
            "linear_parameter_basis": list(self.parameter_basis),
            "linear_flat_stages": list(self.linear_flat_stages),
            "module_side": self.module_side,
            "relation_start": self.relation_start,
            "relation_end": self.relation_end,
            "radical_multiple_row_count": self.radical_multiple_row_count,
            "defining_relation_count": self.defining_relation_count,
            "active_parameters": list(self.active_parameters),
            "tested_active_assignment_count": (
                self.tested_active_assignment_count
            ),
            "minimum_recurrence_rank": self.minimum_recurrence_rank,
            "rank_formula": (
                "rank(defining relations modulo RI+IR) "
                "- rank(combined arrow channels) "
                "+ rank((RI+IR) arrow channels)"
            ),
            "source_quotient_reduction": reduction_record(
                self.source_quotient_reduction
            ),
            "radical_channel_reduction": reduction_record(
                self.radical_channel_reduction
            ),
            "combined_channel_reduction": reduction_record(
                self.combined_channel_reduction
            ),
            "relation_socle_certificate": (
                self.relation_socle_certificate.to_dict()
            ),
            "work_limits": {
                "maximum_active_parameters": (
                    FILTERED_FAMILY_COMPLETE_LINEAR_MAXIMUM_ACTIVE_PARAMETERS
                ),
                "miss_falls_through": True,
            },
            "conclusion": (
                "every flat specialization has a nonzero "
                "minimal-relation socle block"
            ),
        }


def _dense_boolean_unit_reduction(
    rows: Sequence[PolynomialVector],
) -> GF2BooleanUnitReduction:
    """Compress sparse polynomial rows and perform exact unit reduction."""

    coordinates = tuple(
        sorted(
            {
                coordinate
                for row in rows
                for coordinate, polynomial in row.items()
                if polynomial
            }
        )
    )
    return gf2_boolean_unit_reduce(
        [
            [
                row.get(coordinate, GF2_BOOLEAN_ZERO)
                for coordinate in coordinates
            ]
            for row in rows
        ]
    )


def _unit_reduction_active_parameters(
    reductions: Sequence[GF2BooleanUnitReduction],
) -> tuple[int, ...]:
    mask = 0
    for reduction in reductions:
        for row in reduction.residual_rows:
            for _column, polynomial in row:
                for monomial in polynomial:
                    mask |= monomial
    return tuple(
        parameter
        for parameter in range(mask.bit_length())
        if mask >> parameter & 1
    )


def _unit_reduction_residual_matrix(
    reduction: GF2BooleanUnitReduction,
) -> list[list[BooleanPolynomial]]:
    return [
        [
            dict(row).get(column, GF2_BOOLEAN_ZERO)
            for column in reduction.residual_columns
        ]
        for row in reduction.residual_rows
    ]


def _minimum_complete_linear_relation_socle_rank(
    *,
    source_quotient: GF2BooleanUnitReduction,
    radical_channel: GF2BooleanUnitReduction,
    combined_channel: GF2BooleanUnitReduction,
    active_parameters: tuple[int, ...],
) -> int:
    """Evaluate the exact relation-socle rank on the active Boolean cube."""

    reductions = (source_quotient, radical_channel, combined_channel)
    residual_matrices = tuple(
        _unit_reduction_residual_matrix(reduction)
        for reduction in reductions
    )
    minimum = None
    for dense_assignment in range(1 << len(active_parameters)):
        assignment = sum(
            ((dense_assignment >> position) & 1) << parameter
            for position, parameter in enumerate(active_parameters)
        )
        ranks = tuple(
            reduction.unit_rank
            + gf2_boolean_matrix_rank_at(matrix, assignment)
            for reduction, matrix in zip(
                reductions,
                residual_matrices,
                strict=True,
            )
        )
        value = ranks[0] - ranks[2] + ranks[1]
        if value < 0:
            raise RuntimeError("a relation-socle rank became negative")
        minimum = value if minimum is None else min(minimum, value)
        if minimum == 0:
            break
    if minimum is None:
        raise RuntimeError("the active Boolean cube is empty")
    return minimum


def _complete_linear_defining_templates(
    minimal: tuple[BipartiteDualLayer, ...],
    slots: tuple[FilteredTailSlot, ...],
    *,
    arrow_counts: tuple[int, int],
    max_degree: int,
) -> tuple[RowTemplate, ...]:
    return tuple(
        (
            _component_vector(
                components,
                arrow_counts=arrow_counts,
                max_degree=max_degree,
            ),
            tuple(
                (
                    slot_index,
                    _component_vector(
                        ((start, degree, bits),),
                        arrow_counts=arrow_counts,
                        max_degree=max_degree,
                    ),
                )
                for slot_index, start, degree, bits in tail_components
            ),
        )
        for _relation_index, components, tail_components in (
            _affine_defining_relations(minimal, slots)
        )
    )


# The compact-cover audit recomputes each orbit's relation-socle
# certificate with identical inputs in the same worker process right after
# the screen computes it, doubling multi-hour screens on socle-heavy
# profiles.  This process-local memo lets the audit reuse the exact
# object; the audit still compares the artifact's recorded certificate
# against this canonical value field by field.  The entry capacity must
# exceed the largest per-profile orbit count (1,536 seen in production):
# the audit revisits orbits in the same order as the screen, so any
# smaller LRU evicts every entry before its one hit.  Both stores and
# hits deep-copy because some certificate fields hold mutable
# dictionaries.  A pickled-size budget bounds the resident total; refused
# and oversized results are simply not retained.
_SOCLE_CERTIFICATE_MEMO: collections.OrderedDict[
    tuple[object, ...],
    tuple[object, int],
] = collections.OrderedDict()
_SOCLE_CERTIFICATE_MEMO_MAX_ENTRIES = 4096
_SOCLE_CERTIFICATE_MEMO_MAX_ENTRY_BYTES = 8 * 1024 * 1024
_SOCLE_CERTIFICATE_MEMO_MAX_TOTAL_BYTES = 512 * 1024 * 1024
_socle_certificate_memo_bytes = 0


def _socle_certificate_memo_clear() -> None:
    global _socle_certificate_memo_bytes
    _SOCLE_CERTIFICATE_MEMO.clear()
    _socle_certificate_memo_bytes = 0


def _socle_certificate_memo_get(key: tuple[object, ...]) -> object | None:
    entry = _SOCLE_CERTIFICATE_MEMO.get(key)
    if entry is None:
        return None
    _SOCLE_CERTIFICATE_MEMO.move_to_end(key)
    return copy.deepcopy(entry[0])


def _socle_certificate_memo_put(key: tuple[object, ...], value: object) -> None:
    global _socle_certificate_memo_bytes
    if value is None or key in _SOCLE_CERTIFICATE_MEMO:
        return
    try:
        size = len(pickle.dumps(value, protocol=pickle.HIGHEST_PROTOCOL))
    except Exception:
        return
    if size > _SOCLE_CERTIFICATE_MEMO_MAX_ENTRY_BYTES:
        return
    _SOCLE_CERTIFICATE_MEMO[key] = (copy.deepcopy(value), size)
    _socle_certificate_memo_bytes += size
    while _SOCLE_CERTIFICATE_MEMO and (
        len(_SOCLE_CERTIFICATE_MEMO) > _SOCLE_CERTIFICATE_MEMO_MAX_ENTRIES
        or _socle_certificate_memo_bytes > _SOCLE_CERTIFICATE_MEMO_MAX_TOTAL_BYTES
    ):
        _, (_, evicted_size) = _SOCLE_CERTIFICATE_MEMO.popitem(last=False)
        _socle_certificate_memo_bytes -= evicted_size


def gf2_complete_linear_family_relation_socle_certificate(
    arrow_counts: BipartiteArrowCounts,
    quotient_layers: Sequence[tuple[int, int]],
    minimal_relations: Sequence[BipartiteDualLayer],
    slots: Sequence[FilteredTailSlot],
    *,
    max_degree: int,
    expected_quotient_dimension: int,
    ideal_row_templates: Sequence[RowTemplate] | None = None,
    flat_chart_limits: GF2FlatChartWorkLimits = GF2FlatChartWorkLimits(),
) -> GF2CompleteLinearFamilyRelationSocleCertificate | None:
    """Close a complete linear flat family by its full rank block."""

    memo_key = None
    cached = None
    if flat_chart_limits == GF2FlatChartWorkLimits():
        try:
            memo_key = (
                "complete-linear",
                tuple(arrow_counts),
                tuple(tuple(layer) for layer in quotient_layers),
                tuple(minimal_relations),
                tuple(slots),
                int(max_degree),
                int(expected_quotient_dimension),
                (
                    None
                    if ideal_row_templates is None
                    else tuple(ideal_row_templates)
                ),
            )
            cached = _socle_certificate_memo_get(memo_key)
        except TypeError:
            memo_key = None
    if cached is not None:
        return cached
    certificate = _gf2_complete_linear_family_relation_socle_certificate_uncached(
        arrow_counts,
        quotient_layers,
        minimal_relations,
        slots,
        max_degree=max_degree,
        expected_quotient_dimension=expected_quotient_dimension,
        ideal_row_templates=ideal_row_templates,
        flat_chart_limits=flat_chart_limits,
    )
    if memo_key is not None:
        _socle_certificate_memo_put(memo_key, certificate)
    return certificate


def _gf2_complete_linear_family_relation_socle_certificate_uncached(
    arrow_counts: BipartiteArrowCounts,
    quotient_layers: Sequence[tuple[int, int]],
    minimal_relations: Sequence[BipartiteDualLayer],
    slots: Sequence[FilteredTailSlot],
    *,
    max_degree: int,
    expected_quotient_dimension: int,
    ideal_row_templates: Sequence[RowTemplate] | None = None,
    flat_chart_limits: GF2FlatChartWorkLimits = GF2FlatChartWorkLimits(),
) -> GF2CompleteLinearFamilyRelationSocleCertificate | None:
    """Close a complete linear flat family by its full rank block.

    This is an optional completion-safe screen.  It retains the complete
    linear kernel of all flatness stages, forms Claim 41's exact
    ``rank[S T]-rank(S)-rank[B A]+rank(B)`` block, and enumerates only the
    Boolean parameters occurring in the three unit-reduction residuals.
    Nonlinear flat charts, unsupported symbolic charts, work-budget misses,
    and nonpositive minima return ``None``; the caller must then continue
    through another exact screen or the ordinary tail census.
    """

    arrows = tuple(int(value) for value in arrow_counts)
    if len(arrows) != 2 or min(arrows) < 1:
        raise ValueError("arrow_counts must be two positive integers")
    minimal = _checked_minimal_relations(minimal_relations)
    checked_slots = tuple(slots)
    if any(not isinstance(slot, FilteredTailSlot) for slot in checked_slots):
        raise ValueError("slots must contain FilteredTailSlot values")
    layers = tuple(
        (int(layer[0]), int(layer[1])) for layer in quotient_layers
    )
    if len(layers) != len(minimal):
        raise ValueError("quotient layers and minimal relations differ in length")
    if (
        not isinstance(max_degree, int)
        or isinstance(max_degree, bool)
        or max_degree < 2
        or max_degree + 1 != len(minimal)
    ):
        raise ValueError(
            "max_degree must be one below the terminal relation-layer count"
        )
    if len(checked_slots) < FILTERED_FAMILY_MINIMUM_TAIL_COORDINATES:
        return None
    if not checked_slots:
        return None

    try:
        flat_chart = gf2_flat_tail_rank_chart(
            arrows=arrows,
            quotient_layers=layers,
            minimal_relations=minimal,
            slots=checked_slots,
            first_degree=min(slot.target_degree for slot in checked_slots),
            last_degree=len(minimal),
            limits=flat_chart_limits,
        )
    except (GF2FlatChartWorkLimitExceeded, RuntimeError, ValueError):
        return None
    if not isinstance(flat_chart, GF2CompleteLinearFlatChart):
        return None

    raw_ideal_templates = (
        tuple(ideal_row_templates)
        if ideal_row_templates is not None
        else filtered_ideal_row_templates(
            arrows,
            minimal,
            checked_slots,
            max_degree,
        )
    )
    if len(raw_ideal_templates) > FILTERED_FAMILY_MAXIMUM_IDEAL_ROWS:
        return None
    raw_radical_templates = filtered_radical_multiple_row_templates(
        arrows,
        minimal,
        checked_slots,
        max_degree + 1,
    )
    if len(raw_radical_templates) > FILTERED_FAMILY_MAXIMUM_IDEAL_ROWS:
        return None
    raw_defining_templates = _complete_linear_defining_templates(
        minimal,
        checked_slots,
        arrow_counts=arrows,
        max_degree=max_degree + 1,
    )
    parameter_basis = flat_chart.parameter_basis
    ideal_templates = gf2_transform_tail_templates(
        raw_ideal_templates,
        parameter_basis,
    )
    radical_templates = gf2_transform_tail_templates(
        raw_radical_templates,
        parameter_basis,
    )
    defining_templates = gf2_transform_tail_templates(
        raw_defining_templates,
        parameter_basis,
    )
    ambient = _block_offsets(arrows, max_degree)[1]
    expected_ideal_rank = (
        2 + sum(arrows) + ambient - expected_quotient_dimension
    )
    budget = _PolynomialBudget()
    try:
        ideal_chart = _build_unit_pivot_chart(
            ideal_templates,
            expected_ideal_rank=expected_ideal_rank,
            budget=budget,
        )
        if ideal_chart is None:
            return None
        radical_by_endpoint: dict[
            tuple[int, int],
            list[RowTemplate],
        ] = {}
        for template in radical_templates:
            endpoint = _template_endpoint(
                template,
                arrow_counts=arrows,
                max_degree=max_degree + 1,
            )
            if endpoint is not None:
                radical_by_endpoint.setdefault(endpoint, []).append(template)
        defining_by_endpoint: dict[
            tuple[int, int],
            list[RowTemplate],
        ] = {}
        for template in defining_templates:
            endpoint = _template_endpoint(
                template,
                arrow_counts=arrows,
                max_degree=max_degree + 1,
            )
            if endpoint is not None:
                defining_by_endpoint.setdefault(endpoint, []).append(template)

        for endpoint in sorted(defining_by_endpoint):
            endpoint_radical = tuple(radical_by_endpoint.get(endpoint, ()))
            source_chart = _build_unit_pivot_chart(
                endpoint_radical,
                expected_ideal_rank=None,
                budget=budget,
            )
            if source_chart is None:
                continue
            source_quotient = _dense_boolean_unit_reduction(
                tuple(
                    _reduce_vector(
                        _affine_vector(template, budget),
                        source_chart,
                        budget,
                    )
                    for template in defining_by_endpoint[endpoint]
                )
            )
            for module_side in ("right", "left"):
                radical_channels = tuple(
                    _reduced_symbolic_channel_column(
                        template,
                        arrow_counts=arrows,
                        endpoint=endpoint,
                        max_degree=max_degree,
                        module_side=module_side,
                        ideal_chart=ideal_chart,
                        budget=budget,
                    )
                    for template in endpoint_radical
                )
                defining_channels = tuple(
                    _reduced_symbolic_channel_column(
                        template,
                        arrow_counts=arrows,
                        endpoint=endpoint,
                        max_degree=max_degree,
                        module_side=module_side,
                        ideal_chart=ideal_chart,
                        budget=budget,
                    )
                    for template in defining_by_endpoint[endpoint]
                )
                radical_channel = _dense_boolean_unit_reduction(
                    radical_channels
                )
                combined_channel = _dense_boolean_unit_reduction(
                    (*radical_channels, *defining_channels)
                )
                reductions = (
                    source_quotient,
                    radical_channel,
                    combined_channel,
                )
                active_parameters = _unit_reduction_active_parameters(
                    reductions
                )
                if (
                    len(active_parameters)
                    > FILTERED_FAMILY_COMPLETE_LINEAR_MAXIMUM_ACTIVE_PARAMETERS
                    or (
                        active_parameters
                        and max(active_parameters) >= flat_chart.parameter_count
                    )
                ):
                    continue
                minimum_rank = _minimum_complete_linear_relation_socle_rank(
                    source_quotient=source_quotient,
                    radical_channel=radical_channel,
                    combined_channel=combined_channel,
                    active_parameters=active_parameters,
                )
                if minimum_rank <= 0:
                    continue
                block = GF2RelationSocleRecurrenceBlock(
                    module_side=module_side,
                    relation_start=endpoint[0],
                    relation_end=endpoint[1],
                    recurrence_rank=minimum_rank,
                    rank_scope=(
                        "complete-linear-flat-family-exact-rank-difference"
                    ),
                    witness_components=(),
                    witness_tail_components=(),
                )
                relation_certificate = GF2RelationSocleRecurrenceCertificate(
                    loewy_length=max_degree + 1,
                    blocks=(block,),
                    search_scope=(
                        "complete-linear-flat-family-exact-rank-difference"
                    ),
                )
                return GF2CompleteLinearFamilyRelationSocleCertificate(
                    loewy_length=max_degree + 1,
                    tail_coordinate_count=len(checked_slots),
                    raw_tail_assignment_count=1 << len(checked_slots),
                    flat_parameter_count=flat_chart.parameter_count,
                    flat_tail_assignment_count=(
                        1 << flat_chart.parameter_count
                    ),
                    parameter_basis=parameter_basis,
                    linear_flat_stages=tuple(
                        stage.to_dict()
                        for stage in flat_chart.linear_stages
                    ),
                    module_side=module_side,
                    relation_start=endpoint[0],
                    relation_end=endpoint[1],
                    radical_multiple_row_count=len(endpoint_radical),
                    defining_relation_count=len(
                        defining_by_endpoint[endpoint]
                    ),
                    active_parameters=active_parameters,
                    tested_active_assignment_count=(
                        1 << len(active_parameters)
                    ),
                    minimum_recurrence_rank=minimum_rank,
                    source_quotient_reduction=source_quotient,
                    radical_channel_reduction=radical_channel,
                    combined_channel_reduction=combined_channel,
                    relation_socle_certificate=relation_certificate,
                )
    except _PolynomialBudgetExceeded:
        return None
    return None


def gf2_filtered_family_relation_socle_certificate(
    arrow_counts: BipartiteArrowCounts,
    minimal_relations: Sequence[BipartiteDualLayer],
    slots: Sequence[FilteredTailSlot],
    *,
    max_degree: int,
    expected_quotient_dimension: int,
    ideal_row_templates: Sequence[RowTemplate] | None = None,
) -> GF2FilteredFamilySymbolicRelationSocleCertificate | None:
    """Try the common-relation screen, then the exact adjusted-block screen."""

    memo_key = None
    cached = None
    try:
        memo_key = (
            "filtered-family",
            tuple(arrow_counts),
            tuple(minimal_relations),
            tuple(slots),
            int(max_degree),
            int(expected_quotient_dimension),
            (
                None
                if ideal_row_templates is None
                else tuple(ideal_row_templates)
            ),
        )
        cached = _socle_certificate_memo_get(memo_key)
    except TypeError:
        memo_key = None
    if cached is not None:
        return cached
    certificate = _gf2_filtered_family_relation_socle_certificate_uncached(
        arrow_counts,
        minimal_relations,
        slots,
        max_degree=max_degree,
        expected_quotient_dimension=expected_quotient_dimension,
        ideal_row_templates=ideal_row_templates,
    )
    if memo_key is not None:
        _socle_certificate_memo_put(memo_key, certificate)
    return certificate


def _gf2_filtered_family_relation_socle_certificate_uncached(
    arrow_counts: BipartiteArrowCounts,
    minimal_relations: Sequence[BipartiteDualLayer],
    slots: Sequence[FilteredTailSlot],
    *,
    max_degree: int,
    expected_quotient_dimension: int,
    ideal_row_templates: Sequence[RowTemplate] | None = None,
) -> GF2FilteredFamilySymbolicRelationSocleCertificate | None:
    """Try the common-relation screen, then the exact adjusted-block screen."""

    common = gf2_filtered_family_common_relation_socle_certificate(
        arrow_counts,
        minimal_relations,
        slots,
        max_degree=max_degree,
        expected_quotient_dimension=expected_quotient_dimension,
        ideal_row_templates=ideal_row_templates,
    )
    if common is not None:
        return common
    return gf2_filtered_family_adjusted_relation_socle_certificate(
        arrow_counts,
        minimal_relations,
        slots,
        max_degree=max_degree,
        expected_quotient_dimension=expected_quotient_dimension,
        ideal_row_templates=ideal_row_templates,
    )
