"""Exact Boolean certificate arithmetic for filtered recurrence families.

This module checks polynomial identities for *declared* ``GF(2)`` filtered
presentations and module maps.  It deliberately does not choose modules,
projective covers, syzygies, or recurrence depths.  Those mathematical choices
remain with an orbit-specific experiment and are checked against QPA.

A Boolean polynomial is stored in algebraic normal form.  Each integer in its
``frozenset`` is the support mask of one square-free monomial; addition is
symmetric difference and multiplication unions support masks.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from functools import lru_cache
from itertools import combinations

from .filtered_tail_action import (
    _canonical_basis_with_coefficients,
    _coordinates_in_reduced_basis,
)
from .filtered_tail_rank import (
    FilteredTailSlot,
    _block_offsets,
    _reduced_binary_span,
    filtered_ideal_row_templates,
    gf2_prepare_filtered_rank,
)
from .filtered_tail_charts import (
    GF2FlatChartWorkLimitExceeded,
    GF2FlatChartWorkLimits,
)
from .flags import (
    BipartiteArrowCounts,
    BipartiteDualLayer,
    bipartite_words,
)
from .gf2 import gf2_canonical_basis


GF2BooleanPolynomial = frozenset[int]
GF2BooleanMatrix = list[list[GF2BooleanPolynomial]]

GF2_BOOLEAN_ZERO: GF2BooleanPolynomial = frozenset()
GF2_BOOLEAN_ONE: GF2BooleanPolynomial = frozenset((0,))


class GF2BooleanGraphChartUnavailable(RuntimeError):
    """An exact finite Boolean set has no chart in coordinate variables."""


def gf2_boolean_add(
    left: GF2BooleanPolynomial,
    right: GF2BooleanPolynomial,
) -> GF2BooleanPolynomial:
    """Add Boolean ANFs."""

    return left.symmetric_difference(right)


@lru_cache(maxsize=None)
def gf2_boolean_multiply(
    left: GF2BooleanPolynomial,
    right: GF2BooleanPolynomial,
) -> GF2BooleanPolynomial:
    """Multiply Boolean ANFs, imposing ``z_i^2=z_i``."""

    if not left or not right:
        return GF2_BOOLEAN_ZERO
    answer: set[int] = set()
    for left_monomial in left:
        for right_monomial in right:
            monomial = left_monomial | right_monomial
            if monomial in answer:
                answer.remove(monomial)
            else:
                answer.add(monomial)
    return frozenset(answer)


def gf2_boolean_evaluate(
    polynomial: GF2BooleanPolynomial,
    assignment: int,
) -> int:
    """Evaluate an ANF at a bit-mask assignment."""

    return sum((assignment & monomial) == monomial for monomial in polynomial) & 1


def gf2_boolean_degree(polynomial: GF2BooleanPolynomial) -> int:
    """Return the largest square-free monomial degree, or ``-1`` for zero."""

    return max((monomial.bit_count() for monomial in polynomial), default=-1)


def gf2_boolean_specialize(
    polynomial: GF2BooleanPolynomial,
    assignments: Mapping[int, bool],
) -> GF2BooleanPolynomial:
    """Substitute fixed Boolean variables in an ANF."""

    true_mask = sum(1 << variable for variable, value in assignments.items() if value)
    false_mask = sum(
        1 << variable for variable, value in assignments.items() if not value
    )
    answer = GF2_BOOLEAN_ZERO
    for monomial in polynomial:
        if monomial & false_mask:
            continue
        answer = gf2_boolean_add(
            answer,
            frozenset((monomial & ~true_mask,)),
        )
    return answer


def gf2_boolean_substitute(
    polynomial: GF2BooleanPolynomial,
    expressions: Sequence[GF2BooleanPolynomial],
) -> GF2BooleanPolynomial:
    """Substitute Boolean ANFs for all variables occurring in an ANF."""

    checked = tuple(expressions)
    answer = GF2_BOOLEAN_ZERO
    for monomial in polynomial:
        term = GF2_BOOLEAN_ONE
        remaining = monomial
        while remaining:
            bit = remaining & -remaining
            variable = bit.bit_length() - 1
            if variable >= len(checked):
                raise ValueError("a substituted variable has no expression")
            term = gf2_boolean_multiply(term, checked[variable])
            if not term:
                break
            remaining ^= bit
        answer = gf2_boolean_add(answer, term)
    return answer


@dataclass(frozen=True)
class GF2BooleanGraphChart:
    """A coordinate graph parametrization of a finite Boolean set."""

    ambient_dimension: int
    input_dimension: int
    input_coordinates: tuple[int, ...]
    coordinate_expressions: tuple[GF2BooleanPolynomial, ...]
    maximum_anf_degree: int
    projection_trials: int


def gf2_boolean_graph_chart(
    states: Sequence[int],
    ambient_dimension: int,
    input_dimension: int,
    *,
    maximum_projection_trials: int | None = None,
) -> GF2BooleanGraphChart:
    """Parametrize ``2^input_dimension`` Boolean states as a coordinate graph."""

    checked = tuple(int(state) for state in states)
    if ambient_dimension < 0 or input_dimension < 0:
        raise ValueError("Boolean graph dimensions must be nonnegative")
    if input_dimension > ambient_dimension:
        raise ValueError("the graph input dimension exceeds its ambient space")
    if len(checked) != 1 << input_dimension:
        raise ValueError("the state count does not match the graph dimension")
    if len(set(checked)) != len(checked):
        raise ValueError("Boolean graph states must be distinct")
    if any(state < 0 or state >= 1 << ambient_dimension for state in checked):
        raise ValueError("a Boolean graph state lies outside its ambient space")
    if maximum_projection_trials is not None and maximum_projection_trials < 1:
        raise ValueError("maximum_projection_trials must be positive")

    def project(state: int, coordinates: tuple[int, ...]) -> int:
        return sum(
            ((state >> coordinate) & 1) << index
            for index, coordinate in enumerate(coordinates)
        )

    input_coordinates = None
    projection_trials = 0
    for coordinates in combinations(
        range(ambient_dimension),
        input_dimension,
    ):
        projection_trials += 1
        if (
            maximum_projection_trials is not None
            and projection_trials > maximum_projection_trials
        ):
            raise GF2FlatChartWorkLimitExceeded(
                phase="coordinate-graph-projections",
                required_work=projection_trials,
                maximum_work=maximum_projection_trials,
            )
        if len({project(state, coordinates) for state in checked}) == len(checked):
            input_coordinates = coordinates
            break
    if input_coordinates is None:
        raise GF2BooleanGraphChartUnavailable(
            "the Boolean set has no coordinate graph chart"
        )
    input_position = {
        coordinate: position for position, coordinate in enumerate(input_coordinates)
    }
    state_by_input = {project(state, input_coordinates): state for state in checked}
    expressions: list[GF2BooleanPolynomial] = []
    maximum_degree = 0
    for coordinate in range(ambient_dimension):
        position = input_position.get(coordinate)
        if position is not None:
            expression = frozenset((1 << position,))
        else:
            coefficients = [
                (state_by_input[value] >> coordinate) & 1
                for value in range(1 << input_dimension)
            ]
            for variable in range(input_dimension):
                bit = 1 << variable
                for mask in range(1 << input_dimension):
                    if mask & bit:
                        coefficients[mask] ^= coefficients[mask ^ bit]
            expression = frozenset(
                mask for mask, coefficient in enumerate(coefficients) if coefficient
            )
        expressions.append(expression)
        maximum_degree = max(
            maximum_degree,
            gf2_boolean_degree(expression),
        )
    return GF2BooleanGraphChart(
        ambient_dimension=ambient_dimension,
        input_dimension=input_dimension,
        input_coordinates=input_coordinates,
        coordinate_expressions=tuple(expressions),
        maximum_anf_degree=maximum_degree,
        projection_trials=projection_trials,
    )


@dataclass(frozen=True)
class GF2BooleanTailGraphChart:
    """An injective active-graph-times-linear tail parametrization."""

    tail_expressions: tuple[GF2BooleanPolynomial, ...]
    parameter_count: int
    inactive_parameter_count: int
    graph_parameter_count: int
    free_tail_parameter_count: int
    free_tail_slot_indices: tuple[int, ...]
    active_graph: GF2BooleanGraphChart


@dataclass(frozen=True)
class GF2BooleanTailChart:
    """An injective Boolean parametrization of a filtered-tail family."""

    tail_expressions: tuple[GF2BooleanPolynomial, ...]
    parameter_count: int


def gf2_boolean_tail_graph_chart(
    *,
    slots: Sequence[FilteredTailSlot],
    active_tail_basis: Sequence[int],
    inactive_tail_basis: Sequence[int],
    flat_active_states: Sequence[int],
    graph_input_dimension: int,
    free_target_degrees: Sequence[int],
    limits: GF2FlatChartWorkLimits,
) -> GF2BooleanTailGraphChart:
    """Assemble a complete Boolean chart from an exact active flat set.

    The supplied active and inactive tail directions must be independent.
    Slots in ``free_target_degrees`` are then added as fresh coordinate
    variables.  Graph-coordinate search is bounded by ``limits`` and raises a
    typed completion-safe miss rather than returning a partial chart.
    """

    checked_slots = tuple(slots)
    active = tuple(int(value) for value in active_tail_basis)
    inactive = tuple(int(value) for value in inactive_tail_basis)
    slot_count = len(checked_slots)
    if any(value < 0 or value >= 1 << slot_count for value in (*active, *inactive)):
        raise ValueError("a tail direction lies outside the declared slots")
    if len(gf2_canonical_basis((*active, *inactive))) != (len(active) + len(inactive)):
        raise ValueError("active and inactive tail directions are dependent")
    graph = gf2_boolean_graph_chart(
        flat_active_states,
        len(active),
        graph_input_dimension,
        maximum_projection_trials=limits.maximum_graph_projection_trials,
    )
    inactive_count = len(inactive)
    shifted_graph_variables = tuple(
        frozenset((1 << (inactive_count + variable),))
        for variable in range(graph.input_dimension)
    )
    active_expressions = tuple(
        gf2_boolean_substitute(
            expression,
            shifted_graph_variables,
        )
        for expression in graph.coordinate_expressions
    )
    free_degrees = {int(degree) for degree in free_target_degrees}
    if any(degree < 0 for degree in free_degrees):
        raise ValueError("free tail target degrees must be nonnegative")
    free_slots = tuple(
        index
        for index, slot in enumerate(checked_slots)
        if slot.target_degree in free_degrees
    )
    linear_directions = (
        *active,
        *inactive,
        *(1 << slot_index for slot_index in free_slots),
    )
    if len(gf2_canonical_basis(linear_directions)) != len(linear_directions):
        raise ValueError("fresh free tail coordinates overlap the established chart")
    free_parameter = {
        slot_index: (inactive_count + graph.input_dimension + position)
        for position, slot_index in enumerate(free_slots)
    }
    expressions = []
    for slot_index in range(slot_count):
        polynomial = GF2_BOOLEAN_ZERO
        for parameter, direction in enumerate(inactive):
            if direction >> slot_index & 1:
                polynomial = gf2_boolean_add(
                    polynomial,
                    frozenset((1 << parameter,)),
                )
        for coordinate, direction in enumerate(active):
            if direction >> slot_index & 1:
                polynomial = gf2_boolean_add(
                    polynomial,
                    active_expressions[coordinate],
                )
        parameter = free_parameter.get(slot_index)
        if parameter is not None:
            polynomial = gf2_boolean_add(
                polynomial,
                frozenset((1 << parameter,)),
            )
        expressions.append(polynomial)
    return GF2BooleanTailGraphChart(
        tail_expressions=tuple(expressions),
        parameter_count=(inactive_count + graph.input_dimension + len(free_slots)),
        inactive_parameter_count=inactive_count,
        graph_parameter_count=graph.input_dimension,
        free_tail_parameter_count=len(free_slots),
        free_tail_slot_indices=free_slots,
        active_graph=graph,
    )


def gf2_boolean_extend_tail_chart(
    chart: GF2BooleanTailChart,
    free_tail_slot_indices: Sequence[int],
) -> GF2BooleanTailChart:
    """Add fresh coordinate parameters at previously zero tail slots."""

    expressions = list(chart.tail_expressions)
    free_slots = tuple(int(index) for index in free_tail_slot_indices)
    if chart.parameter_count < 0:
        raise ValueError("parameter_count must be nonnegative")
    if len(set(free_slots)) != len(free_slots):
        raise ValueError("fresh tail-slot indices must be distinct")
    if any(not 0 <= index < len(expressions) for index in free_slots):
        raise ValueError("a fresh tail-slot index lies outside the chart")
    if any(expressions[index] for index in free_slots):
        raise ValueError("a fresh tail slot is already parametrized")
    if any(
        monomial >> chart.parameter_count
        for polynomial in expressions
        for monomial in polynomial
    ):
        raise ValueError("a tail expression uses an undeclared parameter")
    for position, slot_index in enumerate(free_slots):
        expressions[slot_index] = frozenset((1 << (chart.parameter_count + position),))
    return GF2BooleanTailChart(
        tail_expressions=tuple(expressions),
        parameter_count=chart.parameter_count + len(free_slots),
    )


@dataclass(frozen=True)
class GF2BooleanFilteredFlatRankLocus:
    """An exhaustive flat-rank locus inside a Boolean tail chart."""

    degree: int
    parameter_count: int
    active_parameters: tuple[int, ...]
    active_monomial_count: int
    maximum_monomial_degree: int
    stable_rank: int
    target_residual_rank: int
    rank_distribution: tuple[tuple[int, int], ...]
    flat_active_assignments: tuple[int, ...]

    @property
    def flat_full_assignment_count(self) -> int:
        """Return the number of full chart points satisfying this condition."""

        return len(self.flat_active_assignments) << (
            self.parameter_count - len(self.active_parameters)
        )

    def to_dict(self, *, include_assignments: bool = True) -> dict[str, object]:
        """Return exact finite-census data for a computation record."""

        answer: dict[str, object] = {
            "degree": self.degree,
            "parameter_count": self.parameter_count,
            "active_parameter_count": len(self.active_parameters),
            "active_parameters": list(self.active_parameters),
            "active_monomial_count": self.active_monomial_count,
            "maximum_monomial_degree": self.maximum_monomial_degree,
            "stable_rank": self.stable_rank,
            "target_residual_rank": self.target_residual_rank,
            "rank_distribution": {
                str(rank): count for rank, count in self.rank_distribution
            },
            "flat_active_assignment_count": len(self.flat_active_assignments),
            "flat_full_assignment_count": self.flat_full_assignment_count,
        }
        if include_assignments:
            answer["flat_active_assignments"] = list(self.flat_active_assignments)
        return answer


def gf2_boolean_restrict_tail_chart(
    chart: GF2BooleanTailChart,
    locus: GF2BooleanFilteredFlatRankLocus,
    *,
    maximum_projection_trials: int | None = None,
) -> GF2BooleanTailChart | None:
    """Restrict a tail chart to an exact flat-rank locus.

    ``None`` represents the empty locus.  A nonempty locus whose cardinality
    is not a power of two, or which has no coordinate graph chart, raises
    :class:`GF2BooleanGraphChartUnavailable`; callers can then retain an exact
    explicit fallback.
    """

    if chart.parameter_count < 0:
        raise ValueError("parameter_count must be nonnegative")
    if locus.parameter_count != chart.parameter_count:
        raise ValueError("the flat locus belongs to a different tail chart")
    if any(
        monomial >> chart.parameter_count
        for polynomial in chart.tail_expressions
        for monomial in polynomial
    ):
        raise ValueError("a tail expression uses an undeclared parameter")
    active = locus.active_parameters
    if tuple(sorted(set(active))) != active or any(
        not 0 <= parameter < chart.parameter_count for parameter in active
    ):
        raise ValueError("the flat locus has invalid active parameters")
    flat_count = len(locus.flat_active_assignments)
    if flat_count == 0:
        return None
    if any(
        state < 0 or state >= 1 << len(active)
        for state in locus.flat_active_assignments
    ):
        raise ValueError("a flat active assignment lies outside its cube")
    if flat_count == 1 << len(active):
        return chart
    graph_dimension = flat_count.bit_length() - 1
    if 1 << graph_dimension != flat_count:
        raise GF2BooleanGraphChartUnavailable(
            "the flat active locus does not have power-of-two cardinality"
        )
    graph = gf2_boolean_graph_chart(
        locus.flat_active_assignments,
        len(active),
        graph_dimension,
        maximum_projection_trials=maximum_projection_trials,
    )
    active_set = set(active)
    inactive = tuple(
        parameter
        for parameter in range(chart.parameter_count)
        if parameter not in active_set
    )
    shifted_graph_expressions = tuple(
        frozenset(monomial << len(inactive) for monomial in expression)
        for expression in graph.coordinate_expressions
    )
    active_position = {parameter: position for position, parameter in enumerate(active)}
    inactive_position = {
        parameter: position for position, parameter in enumerate(inactive)
    }
    substitutions = tuple(
        frozenset((1 << inactive_position[parameter],))
        if parameter in inactive_position
        else shifted_graph_expressions[active_position[parameter]]
        for parameter in range(chart.parameter_count)
    )
    return GF2BooleanTailChart(
        tail_expressions=tuple(
            gf2_boolean_substitute(expression, substitutions)
            for expression in chart.tail_expressions
        ),
        parameter_count=len(inactive) + graph.input_dimension,
    )


def _toggle_integer(
    mapping: dict[int, int],
    key: int,
    value: int,
) -> None:
    if not value:
        return
    updated = mapping.get(key, 0) ^ value
    if updated:
        mapping[key] = updated
    else:
        mapping.pop(key, None)


def _combine_boolean_effect_rows(
    rows: Sequence[tuple[int, Mapping[int, int]]],
    coefficients: int,
) -> tuple[int, dict[int, int]]:
    base = 0
    effects: dict[int, int] = {}
    remaining = coefficients
    while remaining:
        bit = remaining & -remaining
        row_base, row_effects = rows[bit.bit_length() - 1]
        base ^= row_base
        for monomial, effect in row_effects.items():
            _toggle_integer(effects, monomial, effect)
        remaining ^= bit
    return base, effects


def gf2_boolean_filtered_flat_rank_locus(
    *,
    arrow_counts: BipartiteArrowCounts,
    minimal_relations: Sequence[BipartiteDualLayer],
    slots: Sequence[FilteredTailSlot],
    tail_expressions: Sequence[GF2BooleanPolynomial],
    parameter_count: int,
    degree: int,
    expected_quotient_dimension: int,
    limits: GF2FlatChartWorkLimits | None = None,
) -> GF2BooleanFilteredFlatRankLocus:
    """Exhaust one filtered flatness condition on a Boolean tail chart.

    Only parameters occurring in the residual polynomial matrix are
    enumerated.  With ``limits=None`` (the default), the computation is exact
    and unbounded.  An explicit limit miss raises
    :class:`GF2FlatChartWorkLimitExceeded` and never returns a partial locus.
    """

    arrows = (int(arrow_counts[0]), int(arrow_counts[1]))
    minimal = tuple((tuple(layer[0]), tuple(layer[1])) for layer in minimal_relations)
    checked_slots = tuple(slots)
    expressions = tuple(tail_expressions)
    if min(arrows) <= 0:
        raise ValueError("arrow counts must be positive")
    if len(expressions) != len(checked_slots):
        raise ValueError("there must be one Boolean expression per tail slot")
    if parameter_count < 0:
        raise ValueError("parameter_count must be nonnegative")
    if degree < 2:
        raise ValueError("the flatness degree must be at least two")
    if expected_quotient_dimension < 0:
        raise ValueError("expected_quotient_dimension must be nonnegative")
    if any(
        monomial >> parameter_count
        for polynomial in expressions
        for monomial in polynomial
    ):
        raise ValueError("a tail expression uses an undeclared parameter")

    templates = filtered_ideal_row_templates(
        arrows,
        minimal,
        checked_slots,
        degree,
    )
    offsets, ambient = _block_offsets(arrows, degree)
    prepared = gf2_prepare_filtered_rank(
        templates,
        coordinate_blocks=tuple(offsets.values()),
    )
    polynomial_templates = []
    for base, effects in prepared.variable_templates:
        polynomial_effects: dict[int, int] = {}
        for slot_index, effect in effects:
            for monomial in expressions[slot_index]:
                _toggle_integer(
                    polynomial_effects,
                    monomial,
                    effect,
                )
        polynomial_templates.append((base, polynomial_effects))
    checked_templates = tuple(polynomial_templates)

    effect_mask = 0
    ambient_mask = 0
    for base, effects in checked_templates:
        ambient_mask |= base
        for effect in effects.values():
            effect_mask |= effect
            ambient_mask |= effect
    stable_mask = ambient_mask ^ effect_mask
    stable_rows = tuple(base & stable_mask for base, _effects in checked_templates)
    stable_basis, combinations_with_stable_pivots = _canonical_basis_with_coefficients(
        stable_rows
    )
    chart_templates = tuple(
        _combine_boolean_effect_rows(
            checked_templates,
            coefficients,
        )
        for coefficients in combinations_with_stable_pivots
    )
    residual_rows = []
    active_parameter_mask = 0
    active_monomials: set[int] = set()
    for (base, effects), stable_row in zip(
        checked_templates,
        stable_rows,
        strict=True,
    ):
        coordinates = _coordinates_in_reduced_basis(
            stable_row,
            stable_basis,
        )
        if coordinates is None:
            raise RuntimeError("a row left its stable Boolean chart")
        chart_base, chart_effects = _combine_boolean_effect_rows(
            chart_templates,
            coordinates,
        )
        residual_base = base ^ chart_base
        residual_effects = dict(effects)
        for monomial, effect in chart_effects.items():
            _toggle_integer(
                residual_effects,
                monomial,
                effect,
            )
        active = residual_base
        for monomial, effect in residual_effects.items():
            active |= effect
            active_parameter_mask |= monomial
            active_monomials.add(monomial)
        if active:
            residual_rows.append((residual_base, residual_effects))

    active_parameters = tuple(
        parameter
        for parameter in range(parameter_count)
        if active_parameter_mask >> parameter & 1
    )
    active_dimension = len(active_parameters)
    assignment_count = 1 << active_dimension
    if limits is not None:
        if active_dimension > limits.maximum_active_dimension:
            raise GF2FlatChartWorkLimitExceeded(
                phase="boolean-flat-active-dimension",
                required_work=active_dimension,
                maximum_work=limits.maximum_active_dimension,
            )
        if assignment_count > limits.maximum_active_assignments:
            raise GF2FlatChartWorkLimitExceeded(
                phase="boolean-flat-active-assignments",
                required_work=assignment_count,
                maximum_work=limits.maximum_active_assignments,
            )
    compressed_position = {
        parameter: position for position, parameter in enumerate(active_parameters)
    }
    compressed_rows = []
    for base, effects in residual_rows:
        compressed_effects: dict[int, int] = {}
        for monomial, effect in effects.items():
            compressed = sum(
                1 << compressed_position[parameter]
                for parameter in active_parameters
                if monomial >> parameter & 1
            )
            _toggle_integer(
                compressed_effects,
                compressed,
                effect,
            )
        compressed_rows.append((base, compressed_effects))

    expected_prepared_rank = (
        2 + sum(arrows) + ambient - expected_quotient_dimension - prepared.fixed_rank
    )
    target_residual_rank = expected_prepared_rank - len(stable_basis)
    if target_residual_rank < 0:
        raise RuntimeError("the stable rank exceeds the target flat rank")

    distribution: Counter[int] = Counter()
    flat_assignments = []
    for assignment in range(assignment_count):
        rows = []
        for base, effects in compressed_rows:
            row = base
            for monomial, effect in effects.items():
                if assignment & monomial == monomial:
                    row ^= effect
            rows.append(row)
        rank = len(_reduced_binary_span(rows))
        distribution[rank] += 1
        if rank == target_residual_rank:
            flat_assignments.append(assignment)
    return GF2BooleanFilteredFlatRankLocus(
        degree=degree,
        parameter_count=parameter_count,
        active_parameters=active_parameters,
        active_monomial_count=len(active_monomials),
        maximum_monomial_degree=max(
            (monomial.bit_count() for monomial in active_monomials),
            default=0,
        ),
        stable_rank=len(stable_basis),
        target_residual_rank=target_residual_rank,
        rank_distribution=tuple(sorted(distribution.items())),
        flat_active_assignments=tuple(flat_assignments),
    )


def _toggle(
    mapping: dict[int, GF2BooleanPolynomial],
    coordinate: int,
    polynomial: GF2BooleanPolynomial,
) -> None:
    if not polynomial:
        return
    value = gf2_boolean_add(
        mapping.get(coordinate, GF2_BOOLEAN_ZERO),
        polynomial,
    )
    if value:
        mapping[coordinate] = value
    else:
        mapping.pop(coordinate, None)


def _xor_sparse(
    target: dict[int, GF2BooleanPolynomial],
    source: Mapping[int, GF2BooleanPolynomial],
) -> None:
    for coordinate, polynomial in source.items():
        _toggle(target, coordinate, polynomial)


def _matrix_shape(matrix: GF2BooleanMatrix) -> tuple[int, int]:
    if not matrix:
        return 0, 0
    width = len(matrix[0])
    if any(len(row) != width for row in matrix):
        raise ValueError("a Boolean matrix is ragged")
    return len(matrix), width


def gf2_boolean_zero_matrix(rows: int, columns: int) -> GF2BooleanMatrix:
    """Construct a zero Boolean-polynomial matrix."""

    if rows < 0 or columns < 0:
        raise ValueError("matrix dimensions must be nonnegative")
    return [[GF2_BOOLEAN_ZERO for _column in range(columns)] for _row in range(rows)]


def gf2_boolean_matrix_multiply(
    left: GF2BooleanMatrix,
    right: GF2BooleanMatrix,
) -> GF2BooleanMatrix:
    """Multiply matrices over the Boolean function ring."""

    left_rows, left_columns = _matrix_shape(left)
    right_rows, right_columns = _matrix_shape(right)
    if left_columns != right_rows:
        raise ValueError("incompatible Boolean matrices")
    answer = gf2_boolean_zero_matrix(left_rows, right_columns)
    for row, left_row in enumerate(left):
        for middle, left_entry in enumerate(left_row):
            if not left_entry:
                continue
            for column, right_entry in enumerate(right[middle]):
                if right_entry:
                    answer[row][column] = gf2_boolean_add(
                        answer[row][column],
                        gf2_boolean_multiply(left_entry, right_entry),
                    )
    return answer


def _transpose(matrix: GF2BooleanMatrix) -> GF2BooleanMatrix:
    rows, columns = _matrix_shape(matrix)
    return [[matrix[row][column] for row in range(rows)] for column in range(columns)]


def gf2_boolean_matrix_horizontal(
    *matrices: GF2BooleanMatrix,
) -> GF2BooleanMatrix:
    """Concatenate matrices with a common row count."""

    if not matrices:
        return []
    shapes = tuple(_matrix_shape(matrix) for matrix in matrices)
    row_count = shapes[0][0]
    if any(rows != row_count for rows, _columns in shapes):
        raise ValueError("horizontal Boolean blocks have different heights")
    return [sum((matrix[row] for matrix in matrices), []) for row in range(row_count)]


def gf2_boolean_matrix_specialize(
    matrix: GF2BooleanMatrix,
    assignments: Mapping[int, bool],
) -> GF2BooleanMatrix:
    """Specialize every entry of a Boolean matrix."""

    _matrix_shape(matrix)
    return [
        [gf2_boolean_specialize(entry, assignments) for entry in row] for row in matrix
    ]


def gf2_boolean_matrix_rank_at(
    matrix: GF2BooleanMatrix,
    assignment: int,
) -> int:
    """Evaluate a Boolean matrix and return its exact binary rank."""

    _matrix_shape(matrix)
    pivots: dict[int, int] = {}
    for row in matrix:
        value = sum(
            gf2_boolean_evaluate(entry, assignment) << column
            for column, entry in enumerate(row)
        )
        while value:
            pivot = value.bit_length() - 1
            previous = pivots.get(pivot)
            if previous is None:
                pivots[pivot] = value
                break
            value ^= previous
    return len(pivots)


@dataclass(frozen=True)
class GF2BooleanUnitReduction:
    """A constant-unit reduction and its residual polynomial block."""

    unit_rank: int
    residual_rows: tuple[
        tuple[tuple[int, GF2BooleanPolynomial], ...],
        ...,
    ]
    residual_columns: tuple[int, ...]

    def row_dicts(self) -> list[dict[int, GF2BooleanPolynomial]]:
        """Return mutable residual rows for further minor calculations."""

        return [dict(row) for row in self.residual_rows]

    def summary(self) -> dict[str, object]:
        """Return compact residual-size statistics."""

        entries = [entry for row in self.residual_rows for _column, entry in row]
        return {
            "nonzero_rows": len(self.residual_rows),
            "nonzero_columns": len(self.residual_columns),
            "nonzero_entries": len(entries),
            "distinct_nonzero_entries": len(set(entries)),
            "maximum_entry_anf_degree": max(
                (gf2_boolean_degree(entry) for entry in entries),
                default=-1,
            ),
            "maximum_entry_monomial_count": max(
                (len(entry) for entry in entries),
                default=0,
            ),
        }

    def serialized_rows(self) -> list[dict[str, object]]:
        """Return the established JSON form of the residual block."""

        return [
            {
                "row": row_index,
                "entries": {str(column): sorted(entry) for column, entry in row},
            }
            for row_index, row in enumerate(self.residual_rows)
        ]


def gf2_boolean_unit_reduce(
    matrix: GF2BooleanMatrix,
) -> GF2BooleanUnitReduction:
    """Eliminate literal unit pivots and return the exact residual block."""

    _matrix_shape(matrix)
    rows = [
        {column: entry for column, entry in enumerate(row) if entry} for row in matrix
    ]
    unit_rank = 0
    while True:
        occurrences: Counter[int] = Counter(column for row in rows for column in row)
        choice = min(
            (
                (len(row) * occurrences[column], row_index, column)
                for row_index, row in enumerate(rows)
                for column, entry in row.items()
                if entry == GF2_BOOLEAN_ONE
            ),
            default=None,
        )
        if choice is None:
            break
        _score, pivot_row_index, pivot_column = choice
        pivot_row = rows.pop(pivot_row_index)
        for row in rows:
            coefficient = row.get(pivot_column, GF2_BOOLEAN_ZERO)
            if not coefficient:
                continue
            for column, entry in pivot_row.items():
                _toggle(
                    row,
                    column,
                    gf2_boolean_multiply(coefficient, entry),
                )
        for row in rows:
            row.pop(pivot_column, None)
        unit_rank += 1
    residual = tuple(tuple(sorted(row.items())) for row in rows if row)
    active_columns = tuple(
        sorted({column for row in residual for column, _entry in row})
    )
    return GF2BooleanUnitReduction(
        unit_rank=unit_rank,
        residual_rows=residual,
        residual_columns=active_columns,
    )


def gf2_boolean_unit_row_basis(
    matrix: GF2BooleanMatrix,
) -> tuple[
    tuple[int, tuple[tuple[int, GF2BooleanPolynomial], ...]],
    ...,
]:
    """Return a row basis using only literal unit pivots.

    A nonzero residual without a literal unit raises: callers use this as an
    exact constant-rank certificate, not as a heuristic rank routine.
    """

    _matrix_shape(matrix)
    rows = [
        {column: entry for column, entry in enumerate(row) if entry} for row in matrix
    ]
    pivots: list[tuple[int, dict[int, GF2BooleanPolynomial]]] = []
    while True:
        choice = next(
            (
                (row_index, column)
                for row_index, row in enumerate(rows)
                for column, entry in row.items()
                if entry == GF2_BOOLEAN_ONE
            ),
            None,
        )
        if choice is None:
            break
        row_index, pivot_column = choice
        pivot_row = rows.pop(row_index)
        for row in rows:
            coefficient = row.get(pivot_column, GF2_BOOLEAN_ZERO)
            if coefficient:
                for column, entry in pivot_row.items():
                    _toggle(
                        row,
                        column,
                        gf2_boolean_multiply(coefficient, entry),
                    )
        for _old_column, old_row in pivots:
            coefficient = old_row.get(pivot_column, GF2_BOOLEAN_ZERO)
            if coefficient:
                for column, entry in pivot_row.items():
                    _toggle(
                        old_row,
                        column,
                        gf2_boolean_multiply(coefficient, entry),
                    )
        pivots.append((pivot_column, pivot_row))
    if any(rows):
        raise RuntimeError("a unit row basis retained a nonunit residual")
    return tuple((column, tuple(sorted(row.items()))) for column, row in pivots)


@dataclass(frozen=True)
class GF2BooleanKernelBasis:
    """A polynomial left-kernel basis with literal free coordinates."""

    rows: tuple[tuple[GF2BooleanPolynomial, ...], ...]
    pivot_columns: tuple[int, ...]
    free_columns: tuple[int, ...]

    def matrix(self) -> GF2BooleanMatrix:
        """Return a mutable matrix copy."""

        return [list(row) for row in self.rows]


def gf2_boolean_left_kernel_basis(
    matrix: GF2BooleanMatrix,
) -> GF2BooleanKernelBasis:
    """Construct a left kernel by exact literal-unit elimination."""

    row_count, _column_count = _matrix_shape(matrix)
    equations = [
        {column: entry for column, entry in enumerate(row) if entry}
        for row in _transpose(matrix)
    ]
    pivot_rows: list[tuple[int, dict[int, GF2BooleanPolynomial]]] = []
    while True:
        choice = next(
            (
                (row_index, column)
                for row_index, row in enumerate(equations)
                for column, entry in row.items()
                if entry == GF2_BOOLEAN_ONE
            ),
            None,
        )
        if choice is None:
            break
        pivot_row_index, pivot_column = choice
        pivot_row = equations.pop(pivot_row_index)
        for row in equations:
            coefficient = row.get(pivot_column, GF2_BOOLEAN_ZERO)
            if coefficient:
                for column, entry in pivot_row.items():
                    _toggle(
                        row,
                        column,
                        gf2_boolean_multiply(coefficient, entry),
                    )
        for _old_column, old_row in pivot_rows:
            coefficient = old_row.get(pivot_column, GF2_BOOLEAN_ZERO)
            if coefficient:
                for column, entry in pivot_row.items():
                    _toggle(
                        old_row,
                        column,
                        gf2_boolean_multiply(coefficient, entry),
                    )
        pivot_rows.append((pivot_column, pivot_row))
    if any(equations):
        raise RuntimeError("a left kernel retained a nonunit residual")
    pivot_columns = tuple(column for column, _row in pivot_rows)
    if len(set(pivot_columns)) != len(pivot_columns):
        raise RuntimeError("a left-kernel pivot column was repeated")
    pivot_set = set(pivot_columns)
    free_columns = tuple(
        column for column in range(row_count) if column not in pivot_set
    )
    basis = gf2_boolean_zero_matrix(len(free_columns), row_count)
    for basis_row, free_column in enumerate(free_columns):
        basis[basis_row][free_column] = GF2_BOOLEAN_ONE
        for pivot_column, equation in pivot_rows:
            basis[basis_row][pivot_column] = equation.get(
                free_column,
                GF2_BOOLEAN_ZERO,
            )
    if any(
        entry for row in gf2_boolean_matrix_multiply(basis, matrix) for entry in row
    ):
        raise RuntimeError("the symbolic left-kernel basis does not annihilate F")
    return GF2BooleanKernelBasis(
        rows=tuple(tuple(row) for row in basis),
        pivot_columns=pivot_columns,
        free_columns=free_columns,
    )


def gf2_boolean_restrict_left_kernel_action(
    source: GF2BooleanKernelBasis,
    action: GF2BooleanMatrix,
    target: GF2BooleanKernelBasis,
) -> GF2BooleanMatrix:
    """Restrict a declared row action to two displayed left kernels."""

    product = gf2_boolean_matrix_multiply(source.matrix(), action)
    restricted = [[row[column] for column in target.free_columns] for row in product]
    if gf2_boolean_matrix_multiply(restricted, target.matrix()) != product:
        raise RuntimeError("a declared action does not preserve its target kernel")
    return restricted


@dataclass(frozen=True)
class GF2BooleanBipartiteHomBasis:
    """A literal-free-coordinate basis of a symbolic bipartite Hom space."""

    source_dimensions: tuple[int, int]
    target_dimensions: tuple[int, int]
    variable_coordinates: tuple[tuple[int, int, int], ...]
    maps: tuple[dict[int, GF2BooleanMatrix], ...]


def gf2_boolean_bipartite_hom_basis(
    *,
    arrow_counts: BipartiteArrowCounts,
    source_dimensions: tuple[int, int],
    source_arrows: Mapping[tuple[int, int], GF2BooleanMatrix],
    target_dimensions: tuple[int, int],
    target_arrows: Mapping[tuple[int, int], GF2BooleanMatrix],
) -> GF2BooleanBipartiteHomBasis:
    """Construct an exact Hom basis for two declared right modules.

    Arrow matrices use rows at the source vertex and columns at the target
    vertex.  Literal-unit elimination must solve the complete commutation
    system; a nonunit residual raises rather than asserting a varying Hom
    basis.
    """

    arrows = (int(arrow_counts[0]), int(arrow_counts[1]))
    source = (int(source_dimensions[0]), int(source_dimensions[1]))
    target = (int(target_dimensions[0]), int(target_dimensions[1]))
    if min(arrows) < 0 or min(source) < 0 or min(target) < 0:
        raise ValueError("arrow counts and module dimensions must be nonnegative")
    expected_keys = {
        (start, arrow) for start in (0, 1) for arrow in range(arrows[start])
    }
    if set(source_arrows) != expected_keys or set(target_arrows) != expected_keys:
        raise ValueError("a declared module has the wrong arrow keys")
    for start, arrow in expected_keys:
        expected_source_shape = (source[start], source[1 - start])
        expected_target_shape = (target[start], target[1 - start])
        if _matrix_shape(source_arrows[(start, arrow)]) != expected_source_shape:
            raise ValueError("a source-module arrow has the wrong shape")
        if _matrix_shape(target_arrows[(start, arrow)]) != expected_target_shape:
            raise ValueError("a target-module arrow has the wrong shape")

    variables = tuple(
        (endpoint, row, column)
        for endpoint in (0, 1)
        for row in range(source[endpoint])
        for column in range(target[endpoint])
    )
    positions = {variable: index for index, variable in enumerate(variables)}
    equations = tuple(
        (start, arrow, row, column)
        for start in (0, 1)
        for arrow in range(arrows[start])
        for row in range(source[start])
        for column in range(target[1 - start])
    )
    coefficient = gf2_boolean_zero_matrix(len(variables), len(equations))
    for equation_index, (start, arrow, row, column) in enumerate(equations):
        source_action = source_arrows[(start, arrow)]
        target_action = target_arrows[(start, arrow)]
        for middle in range(source[1 - start]):
            variable = positions[(1 - start, middle, column)]
            coefficient[variable][equation_index] = gf2_boolean_add(
                coefficient[variable][equation_index],
                source_action[row][middle],
            )
        for middle in range(target[start]):
            variable = positions[(start, row, middle)]
            coefficient[variable][equation_index] = gf2_boolean_add(
                coefficient[variable][equation_index],
                target_action[middle][column],
            )
    kernel = gf2_boolean_left_kernel_basis(coefficient)
    maps = []
    for vector in kernel.rows:
        matrices = {
            endpoint: gf2_boolean_zero_matrix(
                source[endpoint],
                target[endpoint],
            )
            for endpoint in (0, 1)
        }
        for value, (endpoint, row, column) in zip(
            vector,
            variables,
            strict=True,
        ):
            matrices[endpoint][row][column] = value
        maps.append(matrices)
    return GF2BooleanBipartiteHomBasis(
        source_dimensions=source,
        target_dimensions=target,
        variable_coordinates=variables,
        maps=tuple(maps),
    )


@dataclass(frozen=True)
class GF2BooleanBrickSplitPairing:
    """Exact composition pairing from a declared brick through a target."""

    endomorphisms: GF2BooleanBipartiteHomBasis
    forward: GF2BooleanBipartiteHomBasis
    backward: GF2BooleanBipartiteHomBasis
    pairing: GF2BooleanMatrix
    reduction: GF2BooleanUnitReduction


def gf2_boolean_brick_split_pairing(
    *,
    arrow_counts: BipartiteArrowCounts,
    module_dimensions: tuple[int, int],
    module_arrows: Mapping[tuple[int, int], GF2BooleanMatrix],
    target_dimensions: tuple[int, int],
    target_arrows: Mapping[tuple[int, int], GF2BooleanMatrix],
) -> GF2BooleanBrickSplitPairing:
    """Certify the split-pairing rank of a brick through a target module.

    The declared module must have endomorphism space generated by its identity.
    The returned literal-unit rank is therefore a uniform lower bound on its
    direct-summand multiplicity in the target over every point of the Boolean
    chart.
    """

    if sum(module_dimensions) == 0:
        raise ValueError("the declared brick must be nonzero")
    endomorphisms = gf2_boolean_bipartite_hom_basis(
        arrow_counts=arrow_counts,
        source_dimensions=module_dimensions,
        source_arrows=module_arrows,
        target_dimensions=module_dimensions,
        target_arrows=module_arrows,
    )
    identity = {
        endpoint: [
            [
                GF2_BOOLEAN_ONE if row == column else GF2_BOOLEAN_ZERO
                for column in range(module_dimensions[endpoint])
            ]
            for row in range(module_dimensions[endpoint])
        ]
        for endpoint in (0, 1)
    }
    if len(endomorphisms.maps) != 1 or endomorphisms.maps[0] != identity:
        raise RuntimeError(
            "the declared module does not have endomorphism basis {identity}"
        )
    forward = gf2_boolean_bipartite_hom_basis(
        arrow_counts=arrow_counts,
        source_dimensions=module_dimensions,
        source_arrows=module_arrows,
        target_dimensions=target_dimensions,
        target_arrows=target_arrows,
    )
    backward = gf2_boolean_bipartite_hom_basis(
        arrow_counts=arrow_counts,
        source_dimensions=target_dimensions,
        source_arrows=target_arrows,
        target_dimensions=module_dimensions,
        target_arrows=module_arrows,
    )
    pairing = gf2_boolean_zero_matrix(
        len(forward.maps),
        len(backward.maps),
    )
    for row, first in enumerate(forward.maps):
        for column, second in enumerate(backward.maps):
            components = {
                endpoint: gf2_boolean_matrix_multiply(
                    first[endpoint],
                    second[endpoint],
                )
                for endpoint in (0, 1)
            }
            scalar = (
                components[0][0][0] if module_dimensions[0] else components[1][0][0]
            )
            for endpoint in (0, 1):
                for i in range(module_dimensions[endpoint]):
                    for j in range(module_dimensions[endpoint]):
                        expected = scalar if i == j else GF2_BOOLEAN_ZERO
                        if components[endpoint][i][j] != expected:
                            raise RuntimeError(
                                "a symbolic composition is not scalar on the brick"
                            )
            pairing[row][column] = scalar
    return GF2BooleanBrickSplitPairing(
        endomorphisms=endomorphisms,
        forward=forward,
        backward=backward,
        pairing=pairing,
        reduction=gf2_boolean_unit_reduce(pairing),
    )


@dataclass(frozen=True)
class GF2BooleanConstantSplitPair:
    """One constant injection-retraction pair and its new Boolean coverage."""

    seed_active_assignment: int
    forward_basis_combination: int
    backward_basis_combination: int
    new_active_point_count: int
    new_full_point_count: int
    forward_map: dict[int, tuple[tuple[int, ...], ...]]
    backward_map: dict[int, tuple[tuple[int, ...], ...]]

    def to_dict(self) -> dict[str, object]:
        """Return a machine-checkable record of the constant pair."""

        return {
            "seed_active_assignment": self.seed_active_assignment,
            "forward_basis_combination": self.forward_basis_combination,
            "backward_basis_combination": self.backward_basis_combination,
            "new_active_point_count": self.new_active_point_count,
            "new_full_point_count": self.new_full_point_count,
            "forward_map": {
                str(endpoint): [list(row) for row in self.forward_map[endpoint]]
                for endpoint in (0, 1)
            },
            "backward_map": {
                str(endpoint): [list(row) for row in self.backward_map[endpoint]]
                for endpoint in (0, 1)
            },
        }


@dataclass(frozen=True)
class GF2BooleanConstantSplitAtlas:
    """An exhaustive constant-map splitting atlas over one Boolean chart."""

    parameter_count: int
    active_variables: tuple[int, ...]
    inactive_parameter_count: int
    covered_active_point_count: int
    covered_full_point_count: int
    pairs: tuple[GF2BooleanConstantSplitPair, ...]

    def summary(self) -> dict[str, object]:
        """Return the compact exhaustive-coverage audit."""

        return {
            "parameter_count": self.parameter_count,
            "active_variables": list(self.active_variables),
            "active_parameter_count": len(self.active_variables),
            "inactive_parameter_count": self.inactive_parameter_count,
            "atlas_pair_count": len(self.pairs),
            "covered_active_point_count": self.covered_active_point_count,
            "covered_full_point_count": self.covered_full_point_count,
        }

    def to_dict(self, *, include_pairs: bool = True) -> dict[str, object]:
        """Return the compact audit, optionally with all splitting maps."""

        answer = self.summary()
        if include_pairs:
            answer["pairs"] = [pair.to_dict() for pair in self.pairs]
        return answer


def _gf2_boolean_active_variables(
    matrices: Mapping[object, GF2BooleanMatrix],
) -> tuple[int, ...]:
    variables: set[int] = set()
    for matrix in matrices.values():
        for row in matrix:
            for polynomial in row:
                for monomial in polynomial:
                    remaining = monomial
                    while remaining:
                        bit = remaining & -remaining
                        variables.add(bit.bit_length() - 1)
                        remaining ^= bit
    return tuple(sorted(variables))


def _gf2_truth_variable_masks(variable_count: int) -> tuple[int, tuple[int, ...]]:
    point_count = 1 << variable_count
    full = (1 << point_count) - 1
    masks = []
    for variable in range(variable_count):
        width = 1 << variable
        mask = ((1 << width) - 1) << width
        period = 2 * width
        while period < point_count:
            mask |= mask << period
            period *= 2
        masks.append(mask & full)
    return full, tuple(masks)


def _gf2_boolean_matrix_truth_tables(
    matrices: Mapping[object, GF2BooleanMatrix],
    active_variables: Sequence[int],
) -> tuple[int, dict[object, list[list[int]]]]:
    full, variable_masks = _gf2_truth_variable_masks(len(active_variables))
    active_positions = {
        variable: position for position, variable in enumerate(active_variables)
    }
    cache: dict[GF2BooleanPolynomial, int] = {}

    def table(polynomial: GF2BooleanPolynomial) -> int:
        if polynomial in cache:
            return cache[polynomial]
        answer = 0
        for monomial in polynomial:
            term = full
            remaining = monomial
            while remaining:
                bit = remaining & -remaining
                try:
                    position = active_positions[bit.bit_length() - 1]
                except KeyError as error:
                    raise RuntimeError(
                        "a truth-table polynomial uses an undeclared variable"
                    ) from error
                term &= variable_masks[position]
                remaining ^= bit
            answer ^= term
        cache[polynomial] = answer
        return answer

    return (
        full,
        {
            key: [[table(entry) for entry in row] for row in matrix]
            for key, matrix in matrices.items()
        },
    )


def _gf2_boolean_constant_bits(
    matrix: GF2BooleanMatrix,
) -> list[list[int]]:
    answer = []
    for row in matrix:
        checked_row = []
        for entry in row:
            if entry == GF2_BOOLEAN_ZERO:
                checked_row.append(0)
            elif entry == GF2_BOOLEAN_ONE:
                checked_row.append(1)
            else:
                raise RuntimeError("a specialized Hom map is not constant")
        answer.append(checked_row)
    return answer


def _gf2_constant_map_combination(
    basis: Sequence[dict[int, list[list[int]]]],
    combination: int,
) -> dict[int, list[list[int]]]:
    if not basis:
        raise RuntimeError("a constant-map basis is empty")
    answer = {
        endpoint: [
            [0 for _column in basis[0][endpoint][0]] for _row in basis[0][endpoint]
        ]
        for endpoint in (0, 1)
    }
    for basis_index, displayed in enumerate(basis):
        if not (combination >> basis_index) & 1:
            continue
        for endpoint in (0, 1):
            for row in range(len(answer[endpoint])):
                for column in range(len(answer[endpoint][row])):
                    answer[endpoint][row][column] ^= displayed[endpoint][row][column]
    return answer


def _gf2_constant_matrix_product(
    left: Sequence[Sequence[int]],
    right: Sequence[Sequence[int]],
) -> list[list[int]]:
    return [
        [
            sum(
                left[row][middle] * right[middle][column]
                for middle in range(len(right))
            )
            & 1
            for column in range(len(right[0]))
        ]
        for row in range(len(left))
    ]


def _xor_integers(values) -> int:
    answer = 0
    for value in values:
        answer ^= value
    return answer


def _gf2_constant_left_truth_product(
    left: Sequence[Sequence[int]],
    right: Sequence[Sequence[int]],
) -> list[list[int]]:
    return [
        [
            _xor_integers(
                right[middle][column]
                for middle in range(len(right))
                if left[row][middle]
            )
            for column in range(len(right[0]))
        ]
        for row in range(len(left))
    ]


def _gf2_truth_right_constant_product(
    left: Sequence[Sequence[int]],
    right: Sequence[Sequence[int]],
) -> list[list[int]]:
    return [
        [
            _xor_integers(
                left[row][middle]
                for middle in range(len(right))
                if right[middle][column]
            )
            for column in range(len(right[0]))
        ]
        for row in range(len(left))
    ]


def _gf2_boolean_constant_hom_validity_mask(
    *,
    direction: str,
    displayed: Mapping[int, Sequence[Sequence[int]]],
    arrow_counts: BipartiteArrowCounts,
    module_arrows: Mapping[tuple[int, int], Sequence[Sequence[int]]],
    target_arrows: Mapping[tuple[int, int], Sequence[Sequence[int]]],
    full: int,
) -> int:
    validity = full
    for start in (0, 1):
        for arrow in range(arrow_counts[start]):
            if direction == "forward":
                left = _gf2_constant_matrix_product(
                    module_arrows[(start, arrow)],
                    displayed[1 - start],
                )
                left_truth = [[full if entry else 0 for entry in row] for row in left]
                right_truth = _gf2_constant_left_truth_product(
                    displayed[start],
                    target_arrows[(start, arrow)],
                )
            elif direction == "backward":
                left_truth = _gf2_truth_right_constant_product(
                    target_arrows[(start, arrow)],
                    displayed[1 - start],
                )
                right = _gf2_constant_matrix_product(
                    displayed[start],
                    module_arrows[(start, arrow)],
                )
                right_truth = [[full if entry else 0 for entry in row] for row in right]
            else:
                raise ValueError("unknown Hom direction")
            for left_row, right_row in zip(left_truth, right_truth, strict=True):
                for left_entry, right_entry in zip(
                    left_row,
                    right_row,
                    strict=True,
                ):
                    validity &= full ^ (left_entry ^ right_entry)
                    if not validity:
                        return 0
    return validity


def _gf2_constant_pairing_value(
    pairing: Sequence[Sequence[int]],
    forward_combination: int,
    backward_combination: int,
) -> int:
    value = 0
    for row in range(len(pairing)):
        if not (forward_combination >> row) & 1:
            continue
        for column in range(len(pairing[row])):
            if (backward_combination >> column) & 1 and pairing[row][column]:
                value ^= 1
    return value


def _freeze_binary_map(
    displayed: Mapping[int, Sequence[Sequence[int]]],
) -> dict[int, tuple[tuple[int, ...], ...]]:
    return {
        endpoint: tuple(
            tuple(int(entry) for entry in row) for row in displayed[endpoint]
        )
        for endpoint in (0, 1)
    }


def gf2_boolean_brick_constant_split_atlas(
    *,
    arrow_counts: BipartiteArrowCounts,
    parameter_count: int,
    module_dimensions: tuple[int, int],
    module_arrows: Mapping[tuple[int, int], GF2BooleanMatrix],
    target_dimensions: tuple[int, int],
    target_arrows: Mapping[tuple[int, int], GF2BooleanMatrix],
) -> GF2BooleanConstantSplitAtlas:
    """Cover a Boolean family by constant injection-retraction pairs.

    A generic Hom basis can vary even when a fixed brick is a summand in every
    fiber.  This routine avoids a coordinate-by-coordinate Hom stratification.
    At the first uncovered active assignment it computes the two Hom spaces,
    chooses the constant split pair covering the largest still-uncovered
    Boolean region, and repeats.  Hom identities on all chart points are
    evaluated simultaneously as Python-integer truth tables.
    """

    arrows = (int(arrow_counts[0]), int(arrow_counts[1]))
    if parameter_count < 0:
        raise ValueError("parameter_count must be nonnegative")
    if min(module_dimensions) <= 0 or min(target_dimensions) <= 0:
        raise ValueError(
            "the constant split atlas currently requires positive dimensions "
            "at both vertices"
        )
    active_variables = _gf2_boolean_active_variables(target_arrows)
    if active_variables and max(active_variables) >= parameter_count:
        raise ValueError("a target arrow uses a variable outside the chart")
    full, target_truth = _gf2_boolean_matrix_truth_tables(
        target_arrows,
        active_variables,
    )
    inactive_count = parameter_count - len(active_variables)
    inactive_multiplier = 1 << inactive_count
    module_bits = {
        key: _gf2_boolean_constant_bits(matrix) for key, matrix in module_arrows.items()
    }
    uncovered = full
    records: list[GF2BooleanConstantSplitPair] = []
    while uncovered:
        seed = (uncovered & -uncovered).bit_length() - 1
        assignments = {
            variable: bool((seed >> position) & 1)
            for position, variable in enumerate(active_variables)
        }
        specialized = {
            key: gf2_boolean_matrix_specialize(matrix, assignments)
            for key, matrix in target_arrows.items()
        }
        split = gf2_boolean_brick_split_pairing(
            arrow_counts=arrows,
            module_dimensions=module_dimensions,
            module_arrows=module_arrows,
            target_dimensions=target_dimensions,
            target_arrows=specialized,
        )
        forward_basis = tuple(
            {
                endpoint: _gf2_boolean_constant_bits(displayed[endpoint])
                for endpoint in (0, 1)
            }
            for displayed in split.forward.maps
        )
        backward_basis = tuple(
            {
                endpoint: _gf2_boolean_constant_bits(displayed[endpoint])
                for endpoint in (0, 1)
            }
            for displayed in split.backward.maps
        )
        pairing = _gf2_boolean_constant_bits(split.pairing)
        forward_candidates = []
        for combination in range(1, 1 << len(forward_basis)):
            displayed = _gf2_constant_map_combination(
                forward_basis,
                combination,
            )
            validity = _gf2_boolean_constant_hom_validity_mask(
                direction="forward",
                displayed=displayed,
                arrow_counts=arrows,
                module_arrows=module_bits,
                target_arrows=target_truth,
                full=full,
            )
            forward_candidates.append((combination, displayed, validity))
        backward_candidates = []
        for combination in range(1, 1 << len(backward_basis)):
            displayed = _gf2_constant_map_combination(
                backward_basis,
                combination,
            )
            validity = _gf2_boolean_constant_hom_validity_mask(
                direction="backward",
                displayed=displayed,
                arrow_counts=arrows,
                module_arrows=module_bits,
                target_arrows=target_truth,
                full=full,
            )
            backward_candidates.append((combination, displayed, validity))
        best = None
        for (
            forward_combination,
            forward,
            forward_validity,
        ) in forward_candidates:
            for (
                backward_combination,
                backward,
                backward_validity,
            ) in backward_candidates:
                if not _gf2_constant_pairing_value(
                    pairing,
                    forward_combination,
                    backward_combination,
                ):
                    continue
                coverage = uncovered & forward_validity & backward_validity
                count = coverage.bit_count()
                if best is None or count > best[0]:
                    best = (
                        count,
                        coverage,
                        forward_combination,
                        backward_combination,
                        forward,
                        backward,
                    )
        if best is None or not best[0]:
            raise RuntimeError("the seed fiber has no replayable constant split pair")
        (
            new_count,
            coverage,
            forward_combination,
            backward_combination,
            forward,
            backward,
        ) = best
        records.append(
            GF2BooleanConstantSplitPair(
                seed_active_assignment=seed,
                forward_basis_combination=forward_combination,
                backward_basis_combination=backward_combination,
                new_active_point_count=new_count,
                new_full_point_count=new_count * inactive_multiplier,
                forward_map=_freeze_binary_map(forward),
                backward_map=_freeze_binary_map(backward),
            )
        )
        uncovered ^= coverage
    covered_active = full.bit_count()
    return GF2BooleanConstantSplitAtlas(
        parameter_count=parameter_count,
        active_variables=active_variables,
        inactive_parameter_count=inactive_count,
        covered_active_point_count=covered_active,
        covered_full_point_count=covered_active * inactive_multiplier,
        pairs=tuple(records),
    )


@dataclass(frozen=True)
class GF2BooleanRelationEchelonAudit:
    """Counts certifying a complete filtration-triangular relation chart."""

    relation_multiple_count: int
    selected_basis_row_count: int
    dependent_row_count: int
    nontrivial_dependent_tail_residual_count: int
    all_dependent_tail_residuals_reduce_to_zero: bool

    def to_dict(self) -> dict[str, object]:
        return {
            "relation_multiple_count": self.relation_multiple_count,
            "selected_basis_row_count": self.selected_basis_row_count,
            "dependent_row_count": self.dependent_row_count,
            "nontrivial_dependent_tail_residual_count": (
                self.nontrivial_dependent_tail_residual_count
            ),
            "all_dependent_tail_residuals_reduce_to_zero": (
                self.all_dependent_tail_residuals_reduce_to_zero
            ),
        }


EchelonRow = tuple[
    int,
    int,
    dict[int, GF2BooleanPolynomial],
]


@dataclass(frozen=True)
class GF2BooleanFilteredQuotientChart:
    """A path-normal-form certificate for one declared filtered family."""

    arrow_counts: BipartiteArrowCounts
    max_degree: int
    basis: tuple[tuple[int, int, tuple[int, ...]], ...]
    audit: GF2BooleanRelationEchelonAudit
    _echelon: dict[int, tuple[EchelonRow, ...]] = field(repr=False)
    _quotient_index: dict[
        tuple[int, int, tuple[int, ...]],
        int,
    ] = field(repr=False)

    def reduce_path(
        self,
        start: int,
        word: tuple[int, ...],
    ) -> dict[int, GF2BooleanPolynomial]:
        """Reduce one path to the certified polynomial quotient basis."""

        if start not in (0, 1):
            raise ValueError("a bipartite path must start at vertex zero or one")
        degree = len(word)
        if degree > self.max_degree:
            return {}
        if degree < 2:
            key = (start, degree, word)
            if key not in self._quotient_index:
                raise ValueError("the word is not a valid bipartite path")
            return {self._quotient_index[key]: GF2_BOOLEAN_ONE}
        words = bipartite_words(self.arrow_counts, start, degree)
        try:
            word_index = words.index(word)
        except ValueError as error:
            raise ValueError("the word is not a valid bipartite path") from error
        offsets, _ambient = _block_offsets(
            self.arrow_counts,
            self.max_degree,
        )
        offset, _width = offsets[(degree, start)]
        vector: dict[int, GF2BooleanPolynomial] = {offset + word_index: GF2_BOOLEAN_ONE}
        for current_degree in range(degree, self.max_degree + 1):
            for pivot, base, tails in self._echelon[current_degree]:
                coefficient = vector.get(pivot, GF2_BOOLEAN_ZERO)
                if not coefficient:
                    continue
                remaining = base
                while remaining:
                    bit = remaining & -remaining
                    _toggle(
                        vector,
                        bit.bit_length() - 1,
                        coefficient,
                    )
                    remaining ^= bit
                for target, tail_polynomial in tails.items():
                    _toggle(
                        vector,
                        target,
                        gf2_boolean_multiply(
                            coefficient,
                            tail_polynomial,
                        ),
                    )
        answer: dict[int, GF2BooleanPolynomial] = {}
        for coordinate, coefficient in vector.items():
            block = next(
                (
                    (block_degree, block_start, block_offset, width)
                    for (block_degree, block_start), (
                        block_offset,
                        width,
                    ) in offsets.items()
                    if block_offset <= coordinate < block_offset + width
                ),
                None,
            )
            if block is None:
                raise RuntimeError("a normal-form coordinate left the path space")
            block_degree, block_start, block_offset, _width = block
            path = bipartite_words(
                self.arrow_counts,
                block_start,
                block_degree,
            )[coordinate - block_offset]
            key = (block_start, block_degree, path)
            if key not in self._quotient_index:
                raise RuntimeError("a pivot survived path reduction")
            _toggle(answer, self._quotient_index[key], coefficient)
        return answer

    def right_arrow_matrices(
        self,
    ) -> dict[tuple[int, int], GF2BooleanMatrix]:
        """Write right-arrow actions in the certified quotient basis."""

        by_endpoint = {
            endpoint: tuple(
                index
                for index, (start, degree, _word) in enumerate(self.basis)
                if (start + degree) % 2 == endpoint
            )
            for endpoint in (0, 1)
        }
        local_position = {
            endpoint: {
                basis_index: position
                for position, basis_index in enumerate(by_endpoint[endpoint])
            }
            for endpoint in (0, 1)
        }
        answer: dict[tuple[int, int], GF2BooleanMatrix] = {}
        for arrow_start in (0, 1):
            for arrow_index in range(self.arrow_counts[arrow_start]):
                matrix = gf2_boolean_zero_matrix(
                    len(by_endpoint[arrow_start]),
                    len(by_endpoint[1 - arrow_start]),
                )
                for row, basis_index in enumerate(by_endpoint[arrow_start]):
                    path_start, _degree, word = self.basis[basis_index]
                    reduced = self.reduce_path(
                        path_start,
                        (*word, arrow_index),
                    )
                    for target_index, coefficient in reduced.items():
                        column = local_position[1 - arrow_start].get(target_index)
                        if column is None:
                            raise RuntimeError("right multiplication changed endpoint")
                        matrix[row][column] = coefficient
                answer[(arrow_start, arrow_index)] = matrix
        return answer

    def declared_right_projective_map(
        self,
        *,
        target_start: int,
        prefixes_by_source_start: Mapping[int, tuple[int, ...]],
    ) -> dict[int, GF2BooleanMatrix]:
        """Write a caller-declared map into one vertex projective.

        The source contains one copy of ``e_s A`` for every key ``s`` in
        ``prefixes_by_source_start``.  The generator of that copy maps to the
        declared path, which must start at ``target_start`` and end at ``s``.
        The method writes matrices only; it does not assert minimality,
        surjectivity, or a projective-cover property.
        """

        if target_start not in (0, 1):
            raise ValueError("target_start must be zero or one")
        if set(prefixes_by_source_start) - {0, 1}:
            raise ValueError("source projectives must start at vertex zero or one")
        for source_start, prefix in prefixes_by_source_start.items():
            if (target_start + len(prefix)) % 2 != source_start:
                raise ValueError(
                    "a declared prefix has the wrong endpoint for its source"
                )
            if any(
                arrow < 0 or arrow >= self.arrow_counts[(target_start + index) % 2]
                for index, arrow in enumerate(prefix)
            ):
                raise ValueError("a declared prefix is not a valid path")

        by_endpoint = {
            endpoint: tuple(
                index
                for index, (start, degree, _word) in enumerate(self.basis)
                if (start + degree) % 2 == endpoint
            )
            for endpoint in (0, 1)
        }
        target_by_endpoint = {
            endpoint: tuple(
                index
                for index in by_endpoint[endpoint]
                if self.basis[index][0] == target_start
            )
            for endpoint in (0, 1)
        }
        target_position = {
            endpoint: {
                basis_index: position
                for position, basis_index in enumerate(target_by_endpoint[endpoint])
            }
            for endpoint in (0, 1)
        }
        source_rows = {
            endpoint: tuple(
                (self.basis[basis_index][0], basis_index)
                for basis_index in by_endpoint[endpoint]
                if self.basis[basis_index][0] in prefixes_by_source_start
            )
            for endpoint in (0, 1)
        }
        answer: dict[int, GF2BooleanMatrix] = {}
        for endpoint in (0, 1):
            matrix = gf2_boolean_zero_matrix(
                len(source_rows[endpoint]),
                len(target_by_endpoint[endpoint]),
            )
            for row, (source_start, basis_index) in enumerate(source_rows[endpoint]):
                _path_start, _degree, word = self.basis[basis_index]
                reduced = self.reduce_path(
                    target_start,
                    (*prefixes_by_source_start[source_start], *word),
                )
                for target_index, coefficient in reduced.items():
                    column = target_position[endpoint].get(target_index)
                    if column is None:
                        raise RuntimeError(
                            "a declared projective map left its target summand"
                        )
                    matrix[row][column] = coefficient
            answer[endpoint] = matrix
        return answer


def _embedded_block(
    value: int,
    offsets: Mapping[tuple[int, int], tuple[int, int]],
) -> tuple[int, int]:
    matches = []
    for block, (offset, width) in offsets.items():
        if value >> offset & ((1 << width) - 1):
            matches.append(block)
    if len(matches) != 1:
        raise RuntimeError(f"row has {len(matches)} homogeneous blocks")
    return matches[0]


def gf2_boolean_filtered_quotient_chart(
    *,
    arrow_counts: BipartiteArrowCounts,
    minimal_relations: Sequence[BipartiteDualLayer],
    slots: Sequence[FilteredTailSlot],
    tail_expressions: Sequence[GF2BooleanPolynomial],
    max_degree: int,
) -> GF2BooleanFilteredQuotientChart:
    """Build a complete filtration-triangular quotient certificate."""

    arrows = (int(arrow_counts[0]), int(arrow_counts[1]))
    if min(arrows) <= 0:
        raise ValueError("arrow counts must be positive")
    minimal = tuple((tuple(layer[0]), tuple(layer[1])) for layer in minimal_relations)
    checked_slots = tuple(slots)
    expressions = tuple(tail_expressions)
    if len(expressions) != len(checked_slots):
        raise ValueError("there must be one Boolean expression per tail slot")
    if max_degree < 2:
        raise ValueError("the quotient cutoff must be at least two")

    offsets, _ambient = _block_offsets(arrows, max_degree)
    templates = filtered_ideal_row_templates(
        arrows,
        minimal,
        checked_slots,
        max_degree,
    )
    by_degree: dict[
        int,
        list[tuple[int, tuple[tuple[int, int], ...]]],
    ] = defaultdict(list)
    for base, effects in templates:
        degree, _start = _embedded_block(base, offsets)
        by_degree[degree].append((base, effects))

    echelon: dict[int, tuple[EchelonRow, ...]] = {}
    pivot_columns: dict[int, tuple[int, ...]] = {}
    dependent_tail_residuals: list[dict[int, GF2BooleanPolynomial]] = []
    dependent_row_count = 0
    for degree in range(2, max_degree + 1):
        pivots: dict[
            int,
            tuple[int, dict[int, GF2BooleanPolynomial]],
        ] = {}
        for base, effects in by_degree[degree]:
            tails: dict[int, GF2BooleanPolynomial] = {}
            for slot_index, effect in effects:
                coefficient = expressions[slot_index]
                remaining = effect
                while remaining:
                    bit = remaining & -remaining
                    _toggle(
                        tails,
                        bit.bit_length() - 1,
                        coefficient,
                    )
                    remaining ^= bit
            value = base
            while value:
                pivot = value.bit_length() - 1
                previous = pivots.get(pivot)
                if previous is None:
                    pivots[pivot] = (value, tails)
                    break
                value ^= previous[0]
                _xor_sparse(tails, previous[1])
            if not value and tails:
                dependent_tail_residuals.append(tails)
            if not value:
                dependent_row_count += 1
        rows = tuple((pivot, *pivots[pivot]) for pivot in sorted(pivots, reverse=True))
        echelon[degree] = rows
        pivot_columns[degree] = tuple(pivot for pivot, _base, _tails in rows)

    for residual in dependent_tail_residuals:
        vector = dict(residual)
        for degree in range(2, max_degree + 1):
            for pivot, base, tails in echelon[degree]:
                coefficient = vector.get(pivot, GF2_BOOLEAN_ZERO)
                if not coefficient:
                    continue
                remaining = base
                while remaining:
                    bit = remaining & -remaining
                    _toggle(
                        vector,
                        bit.bit_length() - 1,
                        coefficient,
                    )
                    remaining ^= bit
                for target, tail_polynomial in tails.items():
                    _toggle(
                        vector,
                        target,
                        gf2_boolean_multiply(
                            coefficient,
                            tail_polynomial,
                        ),
                    )
        if vector:
            raise RuntimeError(
                "a dependent relation multiple survived the flat quotient"
            )

    pivot_sets = {degree: set(columns) for degree, columns in pivot_columns.items()}
    basis: list[tuple[int, int, tuple[int, ...]]] = [
        (0, 0, ()),
        (1, 0, ()),
    ]
    for start in (0, 1):
        for word in bipartite_words(arrows, start, 1):
            basis.append((start, 1, word))
    for degree in range(2, max_degree + 1):
        for start in (0, 1):
            offset, _width = offsets[(degree, start)]
            for word_index, word in enumerate(bipartite_words(arrows, start, degree)):
                if offset + word_index not in pivot_sets[degree]:
                    basis.append((start, degree, word))
    basis_tuple = tuple(basis)
    quotient_index = {row: index for index, row in enumerate(basis_tuple)}
    audit = GF2BooleanRelationEchelonAudit(
        relation_multiple_count=len(templates),
        selected_basis_row_count=sum(map(len, echelon.values())),
        dependent_row_count=dependent_row_count,
        nontrivial_dependent_tail_residual_count=len(dependent_tail_residuals),
        all_dependent_tail_residuals_reduce_to_zero=True,
    )
    return GF2BooleanFilteredQuotientChart(
        arrow_counts=arrows,
        max_degree=max_degree,
        basis=basis_tuple,
        audit=audit,
        _echelon=echelon,
        _quotient_index=quotient_index,
    )


@dataclass(frozen=True)
class GF2BooleanCyclicCoverAudit:
    """Exact projective-cover data for a declared cyclic right module."""

    projective_dimension_vector: tuple[int, int]
    module_dimension_vector: tuple[int, int]
    cover_rank_vector: tuple[int, int]
    kernel_dimension_vector: tuple[int, int]
    cover_is_surjective: bool
    kernel_inside_projective_radical: bool
    cover_is_module_map: bool

    def to_dict(self) -> dict[str, object]:
        """Return a compact computation-record form."""

        return {
            "projective_dimension_vector": list(self.projective_dimension_vector),
            "module_dimension_vector": list(self.module_dimension_vector),
            "cover_rank_vector": list(self.cover_rank_vector),
            "kernel_dimension_vector": list(self.kernel_dimension_vector),
            "cover_is_surjective": self.cover_is_surjective,
            "kernel_inside_projective_radical": (self.kernel_inside_projective_radical),
            "cover_is_module_map": self.cover_is_module_map,
            "is_projective_cover": (
                self.cover_is_surjective
                and self.kernel_inside_projective_radical
                and self.cover_is_module_map
            ),
        }


@dataclass(frozen=True)
class GF2BooleanCyclicProjectiveCover:
    """A symbolic cyclic projective cover and its first-syzygy action."""

    generator_vertex: int
    generator_row: tuple[int, ...]
    cover_matrices: dict[int, GF2BooleanMatrix]
    kernels: tuple[GF2BooleanKernelBasis, GF2BooleanKernelBasis]
    omega1_arrow_matrices: dict[tuple[int, int], GF2BooleanMatrix]
    audit: GF2BooleanCyclicCoverAudit


def gf2_boolean_cyclic_module_projective_cover(
    *,
    chart: GF2BooleanFilteredQuotientChart,
    module_dimensions: tuple[int, int],
    module_arrows: Mapping[tuple[int, int], GF2BooleanMatrix],
    generator_vertex: int,
    generator_row: Sequence[int],
) -> GF2BooleanCyclicProjectiveCover:
    """Certify the projective cover and first syzygy of a fixed cyclic module."""

    dimensions = (int(module_dimensions[0]), int(module_dimensions[1]))
    if generator_vertex not in (0, 1):
        raise ValueError("the cyclic generator vertex must be zero or one")
    generator = tuple(int(value) for value in generator_row)
    if (
        len(generator) != dimensions[generator_vertex]
        or any(value not in (0, 1) for value in generator)
        or not any(generator)
    ):
        raise ValueError("the cyclic generator must be a nonzero GF(2) row")
    expected_keys = {
        (start, arrow) for start in (0, 1) for arrow in range(chart.arrow_counts[start])
    }
    if set(module_arrows) != expected_keys:
        raise ValueError("the declared cyclic module has the wrong arrow keys")
    for start, arrow in expected_keys:
        if _matrix_shape(module_arrows[(start, arrow)]) != (
            dimensions[start],
            dimensions[1 - start],
        ):
            raise ValueError("a cyclic-module arrow has the wrong shape")

    def path_value(word: tuple[int, ...]) -> list[GF2BooleanPolynomial]:
        row = [[GF2_BOOLEAN_ONE if value else GF2_BOOLEAN_ZERO for value in generator]]
        endpoint = generator_vertex
        for arrow in word:
            row = gf2_boolean_matrix_multiply(
                row,
                module_arrows[(endpoint, arrow)],
            )
            endpoint = 1 - endpoint
        return row[0]

    by_endpoint = {
        endpoint: tuple(
            index
            for index, (start, degree, _word) in enumerate(chart.basis)
            if (start + degree) % 2 == endpoint
        )
        for endpoint in (0, 1)
    }
    projective_positions = {
        endpoint: tuple(
            position
            for position, basis_index in enumerate(by_endpoint[endpoint])
            if chart.basis[basis_index][0] == generator_vertex
        )
        for endpoint in (0, 1)
    }
    projective_basis = {
        endpoint: tuple(
            chart.basis[by_endpoint[endpoint][position]]
            for position in projective_positions[endpoint]
        )
        for endpoint in (0, 1)
    }
    cover = {
        endpoint: [
            path_value(word) for _start, _degree, word in projective_basis[endpoint]
        ]
        for endpoint in (0, 1)
    }
    cover_reductions = tuple(
        gf2_boolean_unit_reduce(cover[endpoint]) for endpoint in (0, 1)
    )
    cover_ranks = tuple(reduction.unit_rank for reduction in cover_reductions)
    cover_is_surjective = all(
        reduction.unit_rank == dimensions[endpoint] and not reduction.residual_rows
        for endpoint, reduction in enumerate(cover_reductions)
    )
    if not cover_is_surjective:
        raise RuntimeError("the declared cyclic cover is not uniformly surjective")
    kernels = tuple(
        gf2_boolean_left_kernel_basis(cover[endpoint]) for endpoint in (0, 1)
    )
    top_coordinate = projective_basis[generator_vertex].index((generator_vertex, 0, ()))
    kernel_inside_radical = all(
        not row[top_coordinate] for row in kernels[generator_vertex].rows
    )
    if not kernel_inside_radical:
        raise RuntimeError("the declared cyclic-cover kernel meets its top")

    regular_arrows = chart.right_arrow_matrices()
    projective_arrows = {
        (start, arrow): [
            [
                regular_arrows[(start, arrow)][row][column]
                for column in projective_positions[1 - start]
            ]
            for row in projective_positions[start]
        ]
        for start in (0, 1)
        for arrow in range(chart.arrow_counts[start])
    }
    cover_is_module_map = all(
        gf2_boolean_matrix_multiply(
            projective_arrows[(start, arrow)],
            cover[1 - start],
        )
        == gf2_boolean_matrix_multiply(
            cover[start],
            module_arrows[(start, arrow)],
        )
        for start in (0, 1)
        for arrow in range(chart.arrow_counts[start])
    )
    if not cover_is_module_map:
        raise RuntimeError("the declared cyclic cover is not a module map")
    omega1_arrows = {
        (start, arrow): gf2_boolean_restrict_left_kernel_action(
            kernels[start],
            projective_arrows[(start, arrow)],
            kernels[1 - start],
        )
        for start in (0, 1)
        for arrow in range(chart.arrow_counts[start])
    }
    projective_dimensions = tuple(
        len(projective_basis[endpoint]) for endpoint in (0, 1)
    )
    kernel_dimensions = tuple(len(kernels[endpoint].rows) for endpoint in (0, 1))
    audit = GF2BooleanCyclicCoverAudit(
        projective_dimension_vector=projective_dimensions,
        module_dimension_vector=dimensions,
        cover_rank_vector=cover_ranks,
        kernel_dimension_vector=kernel_dimensions,
        cover_is_surjective=cover_is_surjective,
        kernel_inside_projective_radical=kernel_inside_radical,
        cover_is_module_map=cover_is_module_map,
    )
    return GF2BooleanCyclicProjectiveCover(
        generator_vertex=generator_vertex,
        generator_row=generator,
        cover_matrices=cover,
        kernels=kernels,
        omega1_arrow_matrices=omega1_arrows,
        audit=audit,
    )


@dataclass(frozen=True)
class GF2BooleanProjectiveCoverAudit:
    """Exact projective-cover data for a finitely generated right module."""

    generator_multiplicity_vector: tuple[int, int]
    projective_dimension_vector: tuple[int, int]
    module_dimension_vector: tuple[int, int]
    cover_rank_vector: tuple[int, int]
    kernel_dimension_vector: tuple[int, int]
    source_top_coordinates: tuple[tuple[int, ...], tuple[int, ...]]
    cover_is_surjective: bool
    kernel_inside_projective_radical: bool
    cover_is_module_map: bool

    def to_dict(self) -> dict[str, object]:
        """Return a compact computation-record form."""

        return {
            "generator_multiplicity_vector": list(self.generator_multiplicity_vector),
            "projective_dimension_vector": list(self.projective_dimension_vector),
            "module_dimension_vector": list(self.module_dimension_vector),
            "cover_rank_vector": list(self.cover_rank_vector),
            "kernel_dimension_vector": list(self.kernel_dimension_vector),
            "source_top_coordinates": {
                str(endpoint): list(coordinates)
                for endpoint, coordinates in enumerate(self.source_top_coordinates)
            },
            "cover_is_surjective": self.cover_is_surjective,
            "kernel_inside_projective_radical": (self.kernel_inside_projective_radical),
            "cover_is_module_map": self.cover_is_module_map,
            "is_projective_cover": (
                self.cover_is_surjective
                and self.kernel_inside_projective_radical
                and self.cover_is_module_map
            ),
        }


@dataclass(frozen=True)
class GF2BooleanProjectiveCover:
    """A symbolic projective cover and its kernel action."""

    generator_rows_by_vertex: tuple[
        tuple[tuple[int, ...], ...],
        tuple[tuple[int, ...], ...],
    ]
    projective_arrow_matrices: dict[tuple[int, int], GF2BooleanMatrix]
    cover_matrices: dict[int, GF2BooleanMatrix]
    kernels: tuple[GF2BooleanKernelBasis, GF2BooleanKernelBasis]
    kernel_arrow_matrices: dict[tuple[int, int], GF2BooleanMatrix]
    audit: GF2BooleanProjectiveCoverAudit


@dataclass(frozen=True)
class GF2BooleanConstantTopGenerators:
    """A constant standard-coordinate basis of a symbolic module top."""

    module_dimension_vector: tuple[int, int]
    radical_unit_rank_vector: tuple[int, int]
    generator_coordinates_by_vertex: tuple[
        tuple[int, ...],
        tuple[int, ...],
    ]
    generator_rows_by_vertex: tuple[
        tuple[tuple[int, ...], ...],
        tuple[tuple[int, ...], ...],
    ]

    @property
    def top_dimension_vector(self) -> tuple[int, int]:
        """Return the certified top multiplicities."""

        return tuple(
            len(coordinates) for coordinates in self.generator_coordinates_by_vertex
        )

    def to_dict(self) -> dict[str, object]:
        """Return a compact computation-record form."""

        return {
            "module_dimension_vector": list(self.module_dimension_vector),
            "radical_unit_rank_vector": list(self.radical_unit_rank_vector),
            "top_dimension_vector": list(self.top_dimension_vector),
            "generator_coordinates_by_vertex": {
                str(vertex): list(coordinates)
                for vertex, coordinates in enumerate(
                    self.generator_coordinates_by_vertex
                )
            },
        }


def gf2_boolean_constant_top_generators(
    *,
    arrow_counts: BipartiteArrowCounts,
    module_dimensions: tuple[int, int],
    module_arrows: Mapping[tuple[int, int], GF2BooleanMatrix],
) -> GF2BooleanConstantTopGenerators:
    """Choose a uniform standard-coordinate basis of a module top.

    For a right module on a loopless bipartite quiver, the radical at a
    vertex is the row span of all incoming arrow matrices.  Literal-unit
    elimination must certify that this span has constant rank and no
    residual block over the whole Boolean chart.  Standard coordinate rows
    are then added greedily until they give a constant complement.  The
    result is suitable as the generator input of
    :func:`gf2_boolean_module_projective_cover`.
    """

    arrows = (int(arrow_counts[0]), int(arrow_counts[1]))
    dimensions = (int(module_dimensions[0]), int(module_dimensions[1]))
    if min(arrows) < 0 or min(dimensions) < 0:
        raise ValueError("arrow counts and module dimensions must be nonnegative")
    expected_keys = {
        (start, arrow) for start in (0, 1) for arrow in range(arrows[start])
    }
    if set(module_arrows) != expected_keys:
        raise ValueError("the declared module has the wrong arrow keys")
    for start, arrow in expected_keys:
        if _matrix_shape(module_arrows[(start, arrow)]) != (
            dimensions[start],
            dimensions[1 - start],
        ):
            raise ValueError("a declared module arrow has the wrong shape")

    radical_ranks = []
    coordinates_by_vertex = []
    rows_by_vertex = []
    for endpoint in (0, 1):
        radical_rows = [
            row
            for arrow in range(arrows[1 - endpoint])
            for row in module_arrows[(1 - endpoint, arrow)]
        ]
        radical_reduction = gf2_boolean_unit_reduce(radical_rows)
        if radical_reduction.residual_rows:
            raise RuntimeError(
                f"the radical at vertex {endpoint} has a nonunit residual"
            )
        current_rows = list(radical_rows)
        current_rank = radical_reduction.unit_rank
        selected_coordinates = []
        for coordinate in range(dimensions[endpoint]):
            row = [
                GF2_BOOLEAN_ONE if index == coordinate else GF2_BOOLEAN_ZERO
                for index in range(dimensions[endpoint])
            ]
            extension = gf2_boolean_unit_reduce([*current_rows, row])
            if extension.residual_rows or extension.unit_rank == current_rank:
                continue
            if extension.unit_rank != current_rank + 1:
                raise RuntimeError(
                    "a standard top generator changed rank by more than one"
                )
            selected_coordinates.append(coordinate)
            current_rows.append(row)
            current_rank += 1
            if current_rank == dimensions[endpoint]:
                break
        if current_rank != dimensions[endpoint]:
            raise RuntimeError(
                f"the top at vertex {endpoint} has no constant standard basis"
            )
        radical_ranks.append(radical_reduction.unit_rank)
        coordinates_by_vertex.append(tuple(selected_coordinates))
        rows_by_vertex.append(
            tuple(
                tuple(int(index == coordinate) for index in range(dimensions[endpoint]))
                for coordinate in selected_coordinates
            )
        )
    return GF2BooleanConstantTopGenerators(
        module_dimension_vector=dimensions,
        radical_unit_rank_vector=tuple(radical_ranks),
        generator_coordinates_by_vertex=tuple(coordinates_by_vertex),
        generator_rows_by_vertex=tuple(rows_by_vertex),
    )


def gf2_boolean_module_projective_cover(
    *,
    chart: GF2BooleanFilteredQuotientChart,
    module_dimensions: tuple[int, int],
    module_arrows: Mapping[tuple[int, int], GF2BooleanMatrix],
    generators_by_vertex: Mapping[int, Sequence[Sequence[int]]],
) -> GF2BooleanProjectiveCover:
    """Certify a declared finite generating set as a projective cover.

    The source is one copy of ``e_v A`` for each displayed generator row at
    vertex ``v``.  Literal-unit elimination must certify surjectivity over the
    whole Boolean chart, and the kernel must avoid every source top coordinate.
    Thus the returned kernel action is the exact first syzygy of the module.
    """

    dimensions = (int(module_dimensions[0]), int(module_dimensions[1]))
    if min(dimensions) < 0:
        raise ValueError("module dimensions must be nonnegative")
    if set(generators_by_vertex) - {0, 1}:
        raise ValueError("module generators must lie at vertex zero or one")
    generators = tuple(
        tuple(
            tuple(int(value) for value in row)
            for row in generators_by_vertex.get(vertex, ())
        )
        for vertex in (0, 1)
    )
    for vertex in (0, 1):
        for row in generators[vertex]:
            if (
                len(row) != dimensions[vertex]
                or any(value not in (0, 1) for value in row)
                or not any(row)
            ):
                raise ValueError(
                    "each module generator must be a nonzero GF(2) row "
                    "of the declared vertex dimension"
                )
    expected_keys = {
        (start, arrow) for start in (0, 1) for arrow in range(chart.arrow_counts[start])
    }
    if set(module_arrows) != expected_keys:
        raise ValueError("the declared module has the wrong arrow keys")
    for start, arrow in expected_keys:
        if _matrix_shape(module_arrows[(start, arrow)]) != (
            dimensions[start],
            dimensions[1 - start],
        ):
            raise ValueError("a declared module arrow has the wrong shape")

    indexed_generators = tuple(
        (vertex, row) for vertex in (0, 1) for row in generators[vertex]
    )

    def path_value(
        vertex: int,
        generator: tuple[int, ...],
        word: tuple[int, ...],
    ) -> list[GF2BooleanPolynomial]:
        row = [[GF2_BOOLEAN_ONE if value else GF2_BOOLEAN_ZERO for value in generator]]
        endpoint = vertex
        for arrow in word:
            row = gf2_boolean_matrix_multiply(
                row,
                module_arrows[(endpoint, arrow)],
            )
            endpoint = 1 - endpoint
        return row[0]

    by_endpoint = {
        endpoint: tuple(
            index
            for index, (start, degree, _word) in enumerate(chart.basis)
            if (start + degree) % 2 == endpoint
        )
        for endpoint in (0, 1)
    }
    projective_positions = {
        (vertex, endpoint): tuple(
            position
            for position, basis_index in enumerate(by_endpoint[endpoint])
            if chart.basis[basis_index][0] == vertex
        )
        for vertex in (0, 1)
        for endpoint in (0, 1)
    }
    source_labels = {
        endpoint: tuple(
            (generator_index, position)
            for generator_index, (vertex, _row) in enumerate(indexed_generators)
            for position in projective_positions[(vertex, endpoint)]
        )
        for endpoint in (0, 1)
    }
    source_position = {
        endpoint: {
            label: position for position, label in enumerate(source_labels[endpoint])
        }
        for endpoint in (0, 1)
    }
    cover = {
        endpoint: [
            path_value(
                indexed_generators[generator_index][0],
                indexed_generators[generator_index][1],
                chart.basis[by_endpoint[endpoint][basis_position]][2],
            )
            for generator_index, basis_position in source_labels[endpoint]
        ]
        for endpoint in (0, 1)
    }
    cover_reductions = tuple(
        gf2_boolean_unit_reduce(cover[endpoint]) for endpoint in (0, 1)
    )
    cover_ranks = tuple(reduction.unit_rank for reduction in cover_reductions)
    cover_is_surjective = all(
        reduction.unit_rank == dimensions[endpoint] and not reduction.residual_rows
        for endpoint, reduction in enumerate(cover_reductions)
    )
    if not cover_is_surjective:
        raise RuntimeError("the declared generators are not uniformly surjective")
    kernels = tuple(
        gf2_boolean_left_kernel_basis(cover[endpoint]) for endpoint in (0, 1)
    )
    top_coordinates = tuple(
        tuple(
            source_position[endpoint][
                (
                    generator_index,
                    by_endpoint[endpoint].index(
                        chart._quotient_index[(endpoint, 0, ())]
                    ),
                )
            ]
            for generator_index, (vertex, _row) in enumerate(indexed_generators)
            if vertex == endpoint
        )
        for endpoint in (0, 1)
    )
    kernel_inside_radical = all(
        not row[coordinate]
        for endpoint in (0, 1)
        for row in kernels[endpoint].rows
        for coordinate in top_coordinates[endpoint]
    )
    if not kernel_inside_radical:
        raise RuntimeError("the declared projective-cover kernel meets its top")

    regular_arrows = chart.right_arrow_matrices()
    projective_arrows = {}
    for start in (0, 1):
        for arrow in range(chart.arrow_counts[start]):
            matrix = gf2_boolean_zero_matrix(
                len(source_labels[start]),
                len(source_labels[1 - start]),
            )
            for source_row, (generator_index, basis_position) in enumerate(
                source_labels[start]
            ):
                for target_position in projective_positions[
                    (indexed_generators[generator_index][0], 1 - start)
                ]:
                    target_column = source_position[1 - start][
                        (generator_index, target_position)
                    ]
                    matrix[source_row][target_column] = regular_arrows[(start, arrow)][
                        basis_position
                    ][target_position]
            projective_arrows[(start, arrow)] = matrix
    cover_is_module_map = all(
        gf2_boolean_matrix_multiply(
            projective_arrows[(start, arrow)],
            cover[1 - start],
        )
        == gf2_boolean_matrix_multiply(
            cover[start],
            module_arrows[(start, arrow)],
        )
        for start in (0, 1)
        for arrow in range(chart.arrow_counts[start])
    )
    if not cover_is_module_map:
        raise RuntimeError("the declared projective cover is not a module map")
    kernel_arrows = {
        (start, arrow): gf2_boolean_restrict_left_kernel_action(
            kernels[start],
            projective_arrows[(start, arrow)],
            kernels[1 - start],
        )
        for start in (0, 1)
        for arrow in range(chart.arrow_counts[start])
    }
    projective_dimensions = tuple(len(source_labels[endpoint]) for endpoint in (0, 1))
    kernel_dimensions = tuple(len(kernels[endpoint].rows) for endpoint in (0, 1))
    audit = GF2BooleanProjectiveCoverAudit(
        generator_multiplicity_vector=tuple(map(len, generators)),
        projective_dimension_vector=projective_dimensions,
        module_dimension_vector=dimensions,
        cover_rank_vector=cover_ranks,
        kernel_dimension_vector=kernel_dimensions,
        source_top_coordinates=top_coordinates,
        cover_is_surjective=cover_is_surjective,
        kernel_inside_projective_radical=kernel_inside_radical,
        cover_is_module_map=cover_is_module_map,
    )
    return GF2BooleanProjectiveCover(
        generator_rows_by_vertex=generators,
        projective_arrow_matrices=projective_arrows,
        cover_matrices=cover,
        kernels=kernels,
        kernel_arrow_matrices=kernel_arrows,
        audit=audit,
    )


@dataclass(frozen=True)
class GF2QuadraticMonomialComplement:
    """A lexicographic monomial complement in one quadratic quotient."""

    target_start: int
    annihilating_arrow_index: int
    quotient_dimension: int
    annihilating_arrow_multiple_dimension: int
    complement_dimension: int
    complement_word: tuple[int, int]
    complement_word_index: int


def gf2_quadratic_monomial_complement(
    *,
    arrow_counts: BipartiteArrowCounts,
    minimal_relations: Sequence[BipartiteDualLayer],
    target_start: int,
    annihilating_arrow_index: int,
) -> GF2QuadraticMonomialComplement:
    """Choose the first monomial complement to one arrow's right multiples.

    This is exact linear algebra in the degree-two path quotient.  It is
    intended for a caller that has independently identified the annihilating
    arrow of a one-dimensional coordinate module.
    """

    arrows = (int(arrow_counts[0]), int(arrow_counts[1]))
    if target_start not in (0, 1):
        raise ValueError("target_start must be zero or one")
    if not 0 <= annihilating_arrow_index < arrows[target_start]:
        raise ValueError("the annihilating arrow index is out of range")
    minimal = tuple((tuple(layer[0]), tuple(layer[1])) for layer in minimal_relations)
    if len(minimal) < 2:
        raise ValueError("quadratic minimal relations are required")
    words = bipartite_words(arrows, target_start, 2)
    relations = gf2_canonical_basis(minimal[1][target_start])
    if any(relation >= 1 << len(words) for relation in relations):
        raise ValueError("a quadratic relation leaves its path space")
    arrow_multiples = tuple(
        1 << index
        for index, word in enumerate(words)
        if word[0] == annihilating_arrow_index
    )
    relation_and_multiples = gf2_canonical_basis((*relations, *arrow_multiples))
    quotient_dimension = len(words) - len(relations)
    multiple_dimension = len(relation_and_multiples) - len(relations)
    complement_dimension = quotient_dimension - multiple_dimension
    if complement_dimension != 1:
        raise RuntimeError(
            "the annihilating-arrow multiples do not have codimension one "
            "in the quadratic quotient"
        )
    complement_index = next(
        (
            index
            for index in range(len(words))
            if len(gf2_canonical_basis((*relation_and_multiples, 1 << index)))
            > len(relation_and_multiples)
        ),
        None,
    )
    if complement_index is None:
        raise RuntimeError("the quadratic complement has no monomial")
    return GF2QuadraticMonomialComplement(
        target_start=target_start,
        annihilating_arrow_index=annihilating_arrow_index,
        quotient_dimension=quotient_dimension,
        annihilating_arrow_multiple_dimension=multiple_dimension,
        complement_dimension=complement_dimension,
        complement_word=words[complement_index],
        complement_word_index=complement_index,
    )


@dataclass(frozen=True)
class GF2BooleanCoordinatePresentationAudit:
    """Exact minimality data for a declared coordinate-module presentation."""

    target_projective_dimension_vector: tuple[int, int]
    module_dimension_vector: tuple[int, int]
    omega1_dimension_vector: tuple[int, int]
    presentation_source_dimension_vector: tuple[int, int]
    presentation_map_rank_vector: tuple[int, int]
    generator_images_annihilate_module: bool
    kernel_dimension_vector: tuple[int, int]
    source_top_coordinates: tuple[int, int]
    kernel_inside_source_radical: bool
    is_minimal_projective_presentation_of_omega1: bool

    def to_dict(self) -> dict[str, object]:
        """Return a compact computation-record form."""

        return {
            "P0_dimension_vector": list(self.target_projective_dimension_vector),
            "module_dimension_vector": list(self.module_dimension_vector),
            "P0_to_module_surjective": True,
            "P0_to_module_is_projective_cover": True,
            "omega1_dimension_vector": list(self.omega1_dimension_vector),
            "presentation_source": "e0A + e1A",
            "presentation_source_dimension_vector": list(
                self.presentation_source_dimension_vector
            ),
            "presentation_map_rank_vector": list(self.presentation_map_rank_vector),
            "generator_images_annihilate_module": (
                self.generator_images_annihilate_module
            ),
            "kernel_dimension_vector": list(self.kernel_dimension_vector),
            "source_top_coordinates": {
                str(endpoint): coordinate
                for endpoint, coordinate in enumerate(self.source_top_coordinates)
            },
            "kernel_inside_source_radical": (self.kernel_inside_source_radical),
            "is_minimal_projective_presentation_of_omega1": (
                self.is_minimal_projective_presentation_of_omega1
            ),
        }


@dataclass(frozen=True)
class GF2BooleanCoordinatePresentation:
    """Declared presentation and exact second-syzygy arrow restrictions."""

    normalized_forward_arrow_index: int
    kernel_forward_arrow_indices: tuple[int, ...]
    quadratic_complement: GF2QuadraticMonomialComplement
    generator_prefixes_by_source_start: tuple[
        tuple[int, tuple[int, ...]],
        ...,
    ]
    regular_arrow_matrices: dict[tuple[int, int], GF2BooleanMatrix]
    presentation_matrices: dict[int, GF2BooleanMatrix]
    kernels: tuple[GF2BooleanKernelBasis, GF2BooleanKernelBasis]
    omega2_arrow_matrices: dict[tuple[int, int], GF2BooleanMatrix]
    audit: GF2BooleanCoordinatePresentationAudit


def gf2_boolean_coordinate_module_omega2_presentation(
    *,
    chart: GF2BooleanFilteredQuotientChart,
    minimal_relations: Sequence[BipartiteDualLayer],
    forward_arrow_scalars: Sequence[int],
    backward_arrow_scalars: Sequence[int],
) -> GF2BooleanCoordinatePresentation:
    """Certify the standard one-dimensional coordinate-module presentation.

    The current reusable case has one nonzero forward arrow, one annihilating
    forward arrow, and all backward arrows zero.  The quadratic generator is
    derived rather than supplied: it is the lexicographically first monomial
    complement to the annihilating arrow's right multiples.  The construction
    and its minimality checks are self-contained; QPA may be used separately as
    an independent regression oracle.
    """

    forward = tuple(int(value) for value in forward_arrow_scalars)
    backward = tuple(int(value) for value in backward_arrow_scalars)
    if len(forward) != chart.arrow_counts[0]:
        raise ValueError("the forward scalar count does not match the quiver")
    if len(backward) != chart.arrow_counts[1]:
        raise ValueError("the backward scalar count does not match the quiver")
    if any(value not in (0, 1) for value in (*forward, *backward)):
        raise ValueError("coordinate-module arrow scalars must lie in GF(2)")
    normalized = tuple(index for index, value in enumerate(forward) if value)
    annihilating = tuple(index for index, value in enumerate(forward) if not value)
    if len(normalized) != 1 or len(annihilating) != 1 or any(backward):
        raise RuntimeError(
            "the declared module is outside the one-coordinate presentation case"
        )
    normalized_index = normalized[0]
    annihilating_index = annihilating[0]
    complement = gf2_quadratic_monomial_complement(
        arrow_counts=chart.arrow_counts,
        minimal_relations=minimal_relations,
        target_start=0,
        annihilating_arrow_index=annihilating_index,
    )
    prefixes = {
        0: complement.complement_word,
        1: (annihilating_index,),
    }
    regular_arrows = chart.right_arrow_matrices()
    presentation = chart.declared_right_projective_map(
        target_start=0,
        prefixes_by_source_start=prefixes,
    )
    kernels = (
        gf2_boolean_left_kernel_basis(presentation[0]),
        gf2_boolean_left_kernel_basis(presentation[1]),
    )
    omega2_arrows: dict[tuple[int, int], GF2BooleanMatrix] = {}
    for arrow_index in range(chart.arrow_counts[0]):
        omega2_arrows[(0, arrow_index)] = gf2_boolean_restrict_left_kernel_action(
            kernels[0],
            regular_arrows[(0, arrow_index)],
            kernels[1],
        )
    for arrow_index in range(chart.arrow_counts[1]):
        omega2_arrows[(1, arrow_index)] = gf2_boolean_restrict_left_kernel_action(
            kernels[1],
            regular_arrows[(1, arrow_index)],
            kernels[0],
        )

    by_endpoint = {
        endpoint: tuple(
            index
            for index, (start, degree, _word) in enumerate(chart.basis)
            if (start + degree) % 2 == endpoint
        )
        for endpoint in (0, 1)
    }
    target_by_endpoint = {
        endpoint: tuple(
            index for index in by_endpoint[endpoint] if chart.basis[index][0] == 0
        )
        for endpoint in (0, 1)
    }
    source_top_coordinates = tuple(
        next(
            position
            for position, basis_index in enumerate(by_endpoint[endpoint])
            if (
                chart.basis[basis_index][0] == endpoint
                and chart.basis[basis_index][1] == 0
            )
        )
        for endpoint in (0, 1)
    )
    kernel_inside_radical = all(
        not row[source_top_coordinates[endpoint]]
        for endpoint in (0, 1)
        for row in kernels[endpoint].rows
    )

    def path_value(start: int, word: tuple[int, ...]) -> int:
        value = 1
        endpoint = start
        for arrow in word:
            scalars = forward if endpoint == 0 else backward
            value &= scalars[arrow]
            endpoint = 1 - endpoint
        return value

    generator_images_annihilate = all(
        path_value(0, prefix) == 0 for prefix in prefixes.values()
    )
    target_dimension = tuple(len(target_by_endpoint[endpoint]) for endpoint in (0, 1))
    module_dimension = (1, 1)
    omega1_dimension = tuple(
        target_dimension[endpoint] - module_dimension[endpoint] for endpoint in (0, 1)
    )
    source_dimension = tuple(len(by_endpoint[endpoint]) for endpoint in (0, 1))
    kernel_dimension = tuple(len(kernels[endpoint].rows) for endpoint in (0, 1))
    image_rank = tuple(
        source_dimension[endpoint] - kernel_dimension[endpoint] for endpoint in (0, 1)
    )
    is_minimal = (
        min(omega1_dimension) >= 0
        and generator_images_annihilate
        and kernel_inside_radical
        and image_rank == omega1_dimension
    )
    if not is_minimal:
        raise RuntimeError("the declared coordinate-module presentation is not minimal")
    audit = GF2BooleanCoordinatePresentationAudit(
        target_projective_dimension_vector=target_dimension,
        module_dimension_vector=module_dimension,
        omega1_dimension_vector=omega1_dimension,
        presentation_source_dimension_vector=source_dimension,
        presentation_map_rank_vector=image_rank,
        generator_images_annihilate_module=generator_images_annihilate,
        kernel_dimension_vector=kernel_dimension,
        source_top_coordinates=source_top_coordinates,
        kernel_inside_source_radical=kernel_inside_radical,
        is_minimal_projective_presentation_of_omega1=is_minimal,
    )
    return GF2BooleanCoordinatePresentation(
        normalized_forward_arrow_index=normalized_index,
        kernel_forward_arrow_indices=annihilating,
        quadratic_complement=complement,
        generator_prefixes_by_source_start=tuple(sorted(prefixes.items())),
        regular_arrow_matrices=regular_arrows,
        presentation_matrices=presentation,
        kernels=kernels,
        omega2_arrow_matrices=omega2_arrows,
        audit=audit,
    )


@dataclass(frozen=True)
class GF2BooleanCoordinateRankBlocks:
    """Claim 57's three coordinate-module rank blocks."""

    C: GF2BooleanMatrix
    D: GF2BooleanMatrix
    T: GF2BooleanMatrix


def gf2_boolean_coordinate_rank_blocks(
    *,
    normalized_forward_arrow: GF2BooleanMatrix,
    kernel_forward_arrows: Sequence[GF2BooleanMatrix],
    backward_arrows: Sequence[GF2BooleanMatrix],
) -> GF2BooleanCoordinateRankBlocks:
    """Construct Claim 57's exact coordinate-module block matrices."""

    x = normalized_forward_arrow
    source_dimension, target_dimension = _matrix_shape(x)
    us = tuple(kernel_forward_arrows)
    ys = tuple(backward_arrows)
    for u in us:
        if _matrix_shape(u) != (source_dimension, target_dimension):
            raise ValueError("a kernel-forward arrow has the wrong shape")
    for y in ys:
        if _matrix_shape(y) != (target_dimension, source_dimension):
            raise ValueError("a backward arrow has the wrong shape")

    xy = [gf2_boolean_matrix_multiply(x, y) for y in ys]
    yx = [gf2_boolean_matrix_multiply(y, x) for y in ys]
    c_blocks = [*us, *xy]
    if c_blocks:
        c_matrix = gf2_boolean_matrix_horizontal(*c_blocks)
    else:
        c_matrix = gf2_boolean_zero_matrix(source_dimension, 0)
    d_matrix = [
        *(row for u in us for row in u),
        *(row for product in yx for row in product),
    ]
    c_width = len(c_matrix[0]) if c_matrix else 0
    t_matrix = gf2_boolean_zero_matrix(
        len(c_matrix) + len(d_matrix),
        c_width + target_dimension,
    )
    for row in range(len(c_matrix)):
        t_matrix[row][:c_width] = c_matrix[row]
        t_matrix[row][c_width:] = x[row]
    for row in range(len(d_matrix)):
        t_matrix[len(c_matrix) + row][c_width:] = d_matrix[row]
    return GF2BooleanCoordinateRankBlocks(
        C=c_matrix,
        D=d_matrix,
        T=t_matrix,
    )


@dataclass(frozen=True)
class GF2BooleanLineModuleOmega2:
    """Actual covers and Claim 57 blocks for a declared arrow-line module."""

    forward_arrow_scalars: tuple[int, ...]
    normalized_forward_arrow_index: int
    kernel_forward_combinations: tuple[tuple[int, ...], ...]
    module_arrow_matrices: dict[tuple[int, int], GF2BooleanMatrix]
    first_projective_cover: GF2BooleanCyclicProjectiveCover
    omega1_top: GF2BooleanConstantTopGenerators
    second_projective_cover: GF2BooleanProjectiveCover
    coordinate_rank_blocks: GF2BooleanCoordinateRankBlocks


def gf2_boolean_line_module_omega2(
    *,
    chart: GF2BooleanFilteredQuotientChart,
    forward_arrow_scalars: Sequence[int],
    source_vertex: int = 0,
) -> GF2BooleanLineModuleOmega2:
    """Construct ``Omega^2`` and coordinate blocks for a declared line.

    The module has dimension vector ``(1,1)``, the displayed nonzero
    source-arrow functional, and every arrow in the opposite direction zero.
    The first nonzero source arrow is normalized. For every other source
    arrow ``x_j``, the corresponding kernel arrow is
    ``x_j+a_j*x_normalized``. No module or recurrence witness is searched for
    here: the caller declares the line and its source vertex, and the routine
    certifies its two actual projective covers.
    """

    if source_vertex not in (0, 1):
        raise ValueError("source_vertex must be zero or one")
    target_vertex = 1 - source_vertex
    forward = tuple(int(value) for value in forward_arrow_scalars)
    if len(forward) != chart.arrow_counts[source_vertex]:
        raise ValueError("the forward scalar count does not match the quiver")
    if any(value not in (0, 1) for value in forward):
        raise ValueError("forward arrow scalars must lie in GF(2)")
    if not any(forward):
        raise ValueError("the declared forward arrow line must be nonzero")
    normalized = next(index for index, value in enumerate(forward) if value)
    module_arrows = {
        (source_vertex, arrow): [
            [GF2_BOOLEAN_ONE if forward[arrow] else GF2_BOOLEAN_ZERO]
        ]
        for arrow in range(chart.arrow_counts[source_vertex])
    }
    module_arrows.update(
        {
            (target_vertex, arrow): [[GF2_BOOLEAN_ZERO]]
            for arrow in range(chart.arrow_counts[target_vertex])
        }
    )
    first = gf2_boolean_cyclic_module_projective_cover(
        chart=chart,
        module_dimensions=(1, 1),
        module_arrows=module_arrows,
        generator_vertex=source_vertex,
        generator_row=(1,),
    )
    top = gf2_boolean_constant_top_generators(
        arrow_counts=chart.arrow_counts,
        module_dimensions=first.audit.kernel_dimension_vector,
        module_arrows=first.omega1_arrow_matrices,
    )
    second = gf2_boolean_module_projective_cover(
        chart=chart,
        module_dimensions=first.audit.kernel_dimension_vector,
        module_arrows=first.omega1_arrow_matrices,
        generators_by_vertex={
            vertex: top.generator_rows_by_vertex[vertex] for vertex in (0, 1)
        },
    )

    normalized_matrix = second.kernel_arrow_matrices[(source_vertex, normalized)]
    kernel_combinations = []
    kernel_matrices = []
    for arrow in range(chart.arrow_counts[source_vertex]):
        if arrow == normalized:
            continue
        coefficients = tuple(
            int(index == arrow or (index == normalized and forward[arrow]))
            for index in range(chart.arrow_counts[source_vertex])
        )
        kernel_combinations.append(coefficients)
        arrow_matrix = second.kernel_arrow_matrices[(source_vertex, arrow)]
        if forward[arrow]:
            if _matrix_shape(arrow_matrix) != _matrix_shape(normalized_matrix):
                raise RuntimeError(
                    "forward syzygy-arrow matrices have incompatible shapes"
                )
            arrow_matrix = [
                [
                    gf2_boolean_add(left, right)
                    for left, right in zip(
                        arrow_row,
                        normalized_row,
                        strict=True,
                    )
                ]
                for arrow_row, normalized_row in zip(
                    arrow_matrix,
                    normalized_matrix,
                    strict=True,
                )
            ]
        kernel_matrices.append(arrow_matrix)
    blocks = gf2_boolean_coordinate_rank_blocks(
        normalized_forward_arrow=normalized_matrix,
        kernel_forward_arrows=kernel_matrices,
        backward_arrows=tuple(
            second.kernel_arrow_matrices[(target_vertex, arrow)]
            for arrow in range(chart.arrow_counts[target_vertex])
        ),
    )
    return GF2BooleanLineModuleOmega2(
        forward_arrow_scalars=forward,
        normalized_forward_arrow_index=normalized,
        kernel_forward_combinations=tuple(kernel_combinations),
        module_arrow_matrices=module_arrows,
        first_projective_cover=first,
        omega1_top=top,
        second_projective_cover=second,
        coordinate_rank_blocks=blocks,
    )
