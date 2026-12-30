"""Exact affine charts for large binary filtered-presentation families."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from typing import Sequence

from .filtered_tail_action import (
    _canonical_basis_with_coefficients,
    _combine_affine_rows,
    _coordinates_in_reduced_basis,
    _fixed_projection_ideal_chart,
    apply_columns,
    filtered_path_action_columns,
)
from .filtered_tail_rank import (
    FilteredTailSlot,
    RowTemplate,
    _binary_linear_combination,
    _block_offsets,
    _reduce_mod_binary_basis,
    _reduced_binary_span,
    filtered_ideal_row_templates,
    gf2_prepare_filtered_rank,
)
from .flags import BipartiteDualLayer
from .gf2 import gf2_linear_map_kernel, gf2_nullspace


class GF2FlatChartWorkLimitExceeded(RuntimeError):
    """A completion-safe miss from an explicitly bounded chart search.

    This exception never certifies a family.  A production caller must either
    fall through to an exact method or report an explicitly incomplete
    diagnostic scope.
    """

    def __init__(
        self,
        *,
        phase: str,
        required_work: int,
        maximum_work: int,
    ) -> None:
        self.phase = str(phase)
        self.required_work = int(required_work)
        self.maximum_work = int(maximum_work)
        super().__init__(
            f"{self.phase} needs at least {self.required_work} work units, "
            f"above the explicit limit {self.maximum_work}"
        )


@dataclass(frozen=True)
class GF2FlatChartWorkLimits:
    """Deterministic limits for optional finite chart searches."""

    maximum_active_dimension: int = 20
    maximum_active_assignments: int = 1 << 20
    maximum_graph_projection_trials: int = 100_000

    def __post_init__(self) -> None:
        if self.maximum_active_dimension < 0:
            raise ValueError("maximum_active_dimension must be nonnegative")
        if self.maximum_active_assignments < 1:
            raise ValueError("maximum_active_assignments must be positive")
        if self.maximum_graph_projection_trials < 1:
            raise ValueError("maximum_graph_projection_trials must be positive")


def _substitute(
    templates,
    anchor: int,
    basis: tuple[int, ...],
):
    answer = []
    for base, effects in templates:
        by_slot = dict(effects)
        anchored = base
        remaining = anchor
        while remaining:
            bit = remaining & -remaining
            anchored ^= by_slot.get(bit.bit_length() - 1, 0)
            remaining ^= bit
        parameter_effects = []
        for parameter, direction in enumerate(basis):
            effect = 0
            remaining = direction
            while remaining:
                bit = remaining & -remaining
                effect ^= by_slot.get(bit.bit_length() - 1, 0)
                remaining ^= bit
            if effect:
                parameter_effects.append((parameter, effect))
        answer.append((anchored, tuple(parameter_effects)))
    return tuple(answer)


def _flatten(rows: Sequence[int], stride: int) -> int:
    return sum(row << (index * stride) for index, row in enumerate(rows))


def gf2_transform_tail_templates(
    templates: Sequence[RowTemplate],
    parameter_basis: Sequence[int],
) -> tuple[RowTemplate, ...]:
    """Rewrite tail-slot effects in a supplied binary parameter basis."""

    answer = []
    for base, effects in templates:
        by_slot: dict[int, int] = {}
        for slot, effect in effects:
            by_slot[slot] = by_slot.get(slot, 0) ^ effect
        parameter_effects = []
        for parameter, tail_direction in enumerate(parameter_basis):
            effect = 0
            remaining = tail_direction
            while remaining:
                bit = remaining & -remaining
                effect ^= by_slot.get(bit.bit_length() - 1, 0)
                remaining ^= bit
            if effect:
                parameter_effects.append((parameter, effect))
        answer.append((base, tuple(parameter_effects)))
    return tuple(answer)


def gf2_linear_flat_kernel(
    templates: Sequence[RowTemplate],
    expected_rank: int,
    parameter_count: int,
) -> tuple[tuple[int, ...] | None, dict[str, int]]:
    """Return the parameter kernel when fixed pivots make flatness linear."""

    effect_mask = 0
    ambient_mask = 0
    for base, effects in templates:
        ambient_mask |= base
        for _parameter, effect in effects:
            effect_mask |= effect
            ambient_mask |= effect
    stable_mask = ambient_mask ^ effect_mask
    stable_rows = tuple(base & stable_mask for base, _effects in templates)
    stable_basis, combinations = _canonical_basis_with_coefficients(
        stable_rows
    )
    if len(stable_basis) != expected_rank:
        return None, {
            "fixed_projection_rank": len(stable_basis),
            "expected_residual_rank": expected_rank,
        }
    chart_templates = tuple(
        _combine_affine_rows(templates, coefficients)
        for coefficients in combinations
    )
    equations = []
    nonzero_constants = 0
    for (base, effects), stable_row in zip(
        templates,
        stable_rows,
        strict=True,
    ):
        coordinates = _coordinates_in_reduced_basis(
            stable_row,
            stable_basis,
        )
        if coordinates is None:
            raise RuntimeError("a stable row left its fixed chart")
        chart_base, chart_effects = _combine_affine_rows(
            chart_templates,
            coordinates,
        )
        residual_base = base ^ chart_base
        residual_by_parameter: dict[int, int] = {}
        for parameter, effect in (*effects, *chart_effects):
            residual_by_parameter[parameter] = (
                residual_by_parameter.get(parameter, 0) ^ effect
            )
        nonzero_constants += residual_base.bit_count()
        active = residual_base
        for effect in residual_by_parameter.values():
            active |= effect
        while active:
            bit = active & -active
            equation = 0
            for parameter, effect in residual_by_parameter.items():
                if effect & bit:
                    equation |= 1 << parameter
            if residual_base & bit:
                equation |= 1 << parameter_count
            equations.append(equation)
            active ^= bit
    reduced = _reduced_binary_span(equations)
    if any(equation >> parameter_count & 1 for equation in reduced):
        raise RuntimeError("the homogeneous point left a proposed flat chart")
    linear_equations = tuple(
        equation & ((1 << parameter_count) - 1)
        for equation in reduced
        if equation & ((1 << parameter_count) - 1)
    )
    kernel = gf2_nullspace(linear_equations, parameter_count)
    return kernel, {
        "fixed_projection_rank": len(stable_basis),
        "expected_residual_rank": expected_rank,
        "raw_equation_count": len(equations),
        "equation_rank": len(linear_equations),
        "nonzero_constant_coordinates": nonzero_constants,
        "output_parameter_dimension": len(kernel),
    }


@dataclass(frozen=True)
class GF2FlatChartStageAudit:
    """One attempted flat-chart stage.

    ``output_parameter_dimension`` is present exactly when the stage was
    linear.  The enclosing first-nonlinear result stores preceding linear
    stages and the nonlinear stage separately.
    """

    degree: int
    new_coordinate_count: int
    input_parameter_dimension: int
    fixed_projection_rank: int
    expected_residual_rank: int
    raw_equation_count: int | None = None
    equation_rank: int | None = None
    nonzero_constant_coordinates: int | None = None
    output_parameter_dimension: int | None = None

    def to_dict(self) -> dict[str, int]:
        """Return the compact machine-record form, omitting absent fields."""

        answer = {
            "degree": self.degree,
            "new_coordinate_count": self.new_coordinate_count,
            "input_parameter_dimension": self.input_parameter_dimension,
            "fixed_projection_rank": self.fixed_projection_rank,
            "expected_residual_rank": self.expected_residual_rank,
        }
        for key in (
            "raw_equation_count",
            "equation_rank",
            "nonzero_constant_coordinates",
            "output_parameter_dimension",
        ):
            value = getattr(self, key)
            if value is not None:
                answer[key] = value
        return answer


@dataclass(frozen=True)
class GF2NonlinearFlatRankCore:
    """An exhaustive active-times-inactive split of one rank condition."""

    stable_rank: int
    target_residual_rank: int
    residual_base_rank: int
    residual_row_count: int
    active_parameter_dimension: int
    inactive_parameter_dimension: int
    active_tail_basis: tuple[int, ...]
    inactive_tail_basis: tuple[int, ...]
    rank_distribution: tuple[tuple[int, int], ...]
    flat_active_states: tuple[int, ...]

    def to_dict(self, *, include_states: bool = True) -> dict[str, object]:
        """Return exact finite-census data for a computation record."""

        answer: dict[str, object] = {
            "stable_rank": self.stable_rank,
            "target_residual_rank": self.target_residual_rank,
            "residual_base_rank": self.residual_base_rank,
            "residual_row_count": self.residual_row_count,
            "active_parameter_dimension": self.active_parameter_dimension,
            "inactive_parameter_dimension": self.inactive_parameter_dimension,
            "active_tail_basis": list(self.active_tail_basis),
            "inactive_tail_basis": list(self.inactive_tail_basis),
            "rank_distribution": {
                str(rank): count for rank, count in self.rank_distribution
            },
            "flat_active_state_count": len(self.flat_active_states),
            "flat_prefix_count": (
                len(self.flat_active_states) << self.inactive_parameter_dimension
            ),
        }
        if include_states:
            answer["flat_active_states"] = list(self.flat_active_states)
        return answer


@dataclass(frozen=True)
class GF2FirstNonlinearFlatChart:
    """The exact linear prefix and first nonlinear flat-rank core."""

    nonlinear_degree: int
    linear_stages: tuple[GF2FlatChartStageAudit, ...]
    nonlinear_stage: GF2FlatChartStageAudit
    last_linear_basis_dimension: int
    core: GF2NonlinearFlatRankCore


@dataclass(frozen=True)
class GF2CompleteLinearFlatChart:
    """The complete flat tail space when every rank stage is linear."""

    linear_stages: tuple[GF2FlatChartStageAudit, ...]
    parameter_basis: tuple[int, ...]

    @property
    def parameter_count(self) -> int:
        """Return the dimension of the exact flat tail space."""

        return len(self.parameter_basis)

    def to_dict(self) -> dict[str, object]:
        """Return the compact exact chart record."""

        return {
            "method": "complete-linear-filtered-flat-rank-chart-v1",
            "linear_stages": [stage.to_dict() for stage in self.linear_stages],
            "parameter_count": self.parameter_count,
            "parameter_basis": list(self.parameter_basis),
            "flat_tail_assignments": 1 << self.parameter_count,
        }


def gf2_nonlinear_flat_rank_core(
    templates: Sequence[RowTemplate],
    *,
    input_basis: Sequence[int],
    target_rank: int,
    limits: GF2FlatChartWorkLimits,
) -> GF2NonlinearFlatRankCore:
    """Split and exhaust one affine binary rank condition exactly.

    The parameter map is first split into its image (the active variables) and
    kernel (the inactive variables).  Only the active cube is enumerated.
    Crossing either declared active-work limit raises
    :class:`GF2FlatChartWorkLimitExceeded`; it does not return a partial chart.
    """

    checked_templates = tuple(templates)
    checked_input_basis = tuple(int(value) for value in input_basis)
    if target_rank < 0:
        raise ValueError("target_rank must be nonnegative")
    if any(value < 0 for value in checked_input_basis):
        raise ValueError("tail-basis vectors must be nonnegative")
    if len(_reduced_binary_span(checked_input_basis)) != len(checked_input_basis):
        raise ValueError("the supplied tail-parameter basis is dependent")

    effect_mask = 0
    ambient_mask = 0
    for base, effects in checked_templates:
        ambient_mask |= base
        for _parameter, effect in effects:
            effect_mask |= effect
            ambient_mask |= effect
    stable_mask = ambient_mask ^ effect_mask
    stable_rows = tuple(base & stable_mask for base, _effects in checked_templates)
    stable_basis, combinations = _canonical_basis_with_coefficients(stable_rows)
    chart_templates = tuple(
        _combine_affine_rows(checked_templates, coefficients)
        for coefficients in combinations
    )
    residual_rows = []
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
            raise RuntimeError("a row left the stable nonlinear chart")
        chart_base, chart_effects = _combine_affine_rows(
            chart_templates,
            coordinates,
        )
        by_parameter: dict[int, int] = {}
        for parameter, effect in (*effects, *chart_effects):
            by_parameter[parameter] = by_parameter.get(parameter, 0) ^ effect
        residual_base = base ^ chart_base
        checked_effects = tuple(
            (parameter, effect)
            for parameter, effect in sorted(by_parameter.items())
            if effect
        )
        if residual_base or checked_effects:
            residual_rows.append((residual_base, checked_effects))

    stride = max(
        (
            value.bit_length()
            for base, effects in residual_rows
            for value in (base, *(effect for _parameter, effect in effects))
        ),
        default=1,
    )
    row_mask = (1 << stride) - 1
    packed_base = 0
    columns = [0] * len(checked_input_basis)
    for row_index, (base, effects) in enumerate(residual_rows):
        shift = row_index * stride
        packed_base |= base << shift
        for parameter, effect in effects:
            if not 0 <= parameter < len(checked_input_basis):
                raise ValueError("a template parameter lies outside the input basis")
            columns[parameter] |= effect << shift
    image_basis, active_combinations = _canonical_basis_with_coefficients(columns)
    parameter_kernel = gf2_linear_map_kernel(columns)
    active_dimension = len(image_basis)
    assignment_count = 1 << active_dimension
    if active_dimension > limits.maximum_active_dimension:
        raise GF2FlatChartWorkLimitExceeded(
            phase="nonlinear-active-dimension",
            required_work=active_dimension,
            maximum_work=limits.maximum_active_dimension,
        )
    if assignment_count > limits.maximum_active_assignments:
        raise GF2FlatChartWorkLimitExceeded(
            phase="nonlinear-active-assignments",
            required_work=assignment_count,
            maximum_work=limits.maximum_active_assignments,
        )

    active_tail_basis = tuple(
        _binary_linear_combination(
            checked_input_basis,
            coefficients,
        )
        for coefficients in active_combinations
    )
    inactive_tail_basis = _reduced_binary_span(
        _binary_linear_combination(
            checked_input_basis,
            coefficients,
        )
        for coefficients in parameter_kernel
    )
    if len(active_tail_basis) + len(inactive_tail_basis) != len(checked_input_basis):
        raise RuntimeError("the active/inactive tail split lost dimension")
    target_residual_rank = target_rank - len(stable_basis)
    if target_residual_rank < 0:
        raise RuntimeError("the stable rank already exceeds the target rank")

    def residual_rank(state: int) -> int:
        packed = packed_base ^ _binary_linear_combination(
            image_basis,
            state,
        )
        return len(
            _reduced_binary_span(
                (packed >> (row * stride)) & row_mask
                for row in range(len(residual_rows))
            )
        )

    distribution: Counter[int] = Counter()
    flat_states = []
    for state in range(assignment_count):
        rank = residual_rank(state)
        distribution[rank] += 1
        if rank == target_residual_rank:
            flat_states.append(state)
    return GF2NonlinearFlatRankCore(
        stable_rank=len(stable_basis),
        target_residual_rank=target_residual_rank,
        residual_base_rank=residual_rank(0),
        residual_row_count=len(residual_rows),
        active_parameter_dimension=active_dimension,
        inactive_parameter_dimension=len(parameter_kernel),
        active_tail_basis=active_tail_basis,
        inactive_tail_basis=inactive_tail_basis,
        rank_distribution=tuple(sorted(distribution.items())),
        flat_active_states=tuple(flat_states),
    )


def gf2_flat_tail_rank_chart(
    *,
    arrows: tuple[int, int],
    quotient_layers: Sequence[tuple[int, int]],
    minimal_relations: Sequence[BipartiteDualLayer],
    slots: Sequence[FilteredTailSlot],
    first_degree: int,
    last_degree: int,
    limits: GF2FlatChartWorkLimits,
) -> GF2FirstNonlinearFlatChart | GF2CompleteLinearFlatChart:
    """Construct the exact linear prefix and first nonlinear rank stage.

    Linear stages are solved by kernels.  The first nonlinear stage is split
    into active and inactive directions and exhaustively enumerated subject to
    ``limits``.  If every requested stage is linear, the return value instead
    carries a basis of the complete flat tail space.  A work-limit exception
    is an explicit miss for callers to handle.
    """

    checked_layers = tuple((int(layer[0]), int(layer[1])) for layer in quotient_layers)
    checked_minimal = tuple(
        (tuple(layer[0]), tuple(layer[1])) for layer in minimal_relations
    )
    checked_slots = tuple(slots)
    if not 2 <= first_degree <= last_degree:
        raise ValueError("invalid nonlinear-chart degree interval")
    if last_degree > len(checked_layers):
        raise ValueError("quotient layers do not reach the requested degree")
    if last_degree > len(checked_minimal):
        raise ValueError("minimal relations do not reach the requested degree")
    if any(slot.target_degree < first_degree for slot in checked_slots):
        raise ValueError("first_degree skips an existing filtered-tail coordinate")

    basis: tuple[int, ...] = ()
    stages: list[GF2FlatChartStageAudit] = []
    for degree in range(first_degree, last_degree + 1):
        new = tuple(
            1 << index
            for index, slot in enumerate(checked_slots)
            if slot.target_degree == degree
        )
        input_basis = (*new, *basis)
        templates = filtered_ideal_row_templates(
            arrows,
            checked_minimal,
            checked_slots,
            degree,
        )
        prepared = gf2_prepare_filtered_rank(
            templates,
            coordinate_blocks=tuple(_block_offsets(arrows, degree)[0].values()),
        )
        expected_quotient_dimension = 2 + sum(
            sum(layer) for layer in checked_layers[:degree]
        )
        ambient = _block_offsets(arrows, degree)[1]
        expected_rank = (
            2
            + sum(arrows)
            + ambient
            - expected_quotient_dimension
            - prepared.fixed_rank
        )
        transformed = gf2_transform_tail_templates(
            prepared.variable_templates,
            input_basis,
        )
        kernel, raw_stage = gf2_linear_flat_kernel(
            transformed,
            expected_rank,
            len(input_basis),
        )
        stage = GF2FlatChartStageAudit(
            degree=degree,
            new_coordinate_count=len(new),
            input_parameter_dimension=len(input_basis),
            fixed_projection_rank=int(raw_stage["fixed_projection_rank"]),
            expected_residual_rank=int(raw_stage["expected_residual_rank"]),
            raw_equation_count=raw_stage.get("raw_equation_count"),
            equation_rank=raw_stage.get("equation_rank"),
            nonzero_constant_coordinates=raw_stage.get("nonzero_constant_coordinates"),
            output_parameter_dimension=raw_stage.get("output_parameter_dimension"),
        )
        if kernel is None:
            core = gf2_nonlinear_flat_rank_core(
                transformed,
                input_basis=input_basis,
                target_rank=expected_rank,
                limits=limits,
            )
            return GF2FirstNonlinearFlatChart(
                nonlinear_degree=degree,
                linear_stages=tuple(stages),
                nonlinear_stage=stage,
                last_linear_basis_dimension=len(basis),
                core=core,
            )
        stages.append(stage)
        basis = _reduced_binary_span(
            _binary_linear_combination(input_basis, coefficients)
            for coefficients in kernel
        )
    return GF2CompleteLinearFlatChart(
        linear_stages=tuple(stages),
        parameter_basis=basis,
    )


def gf2_first_nonlinear_flat_chart(
    *,
    arrows: tuple[int, int],
    quotient_layers: Sequence[tuple[int, int]],
    minimal_relations: Sequence[BipartiteDualLayer],
    slots: Sequence[FilteredTailSlot],
    first_degree: int,
    last_degree: int,
    limits: GF2FlatChartWorkLimits,
) -> GF2FirstNonlinearFlatChart | None:
    """Return the first nonlinear stage, preserving the historical API.

    ``None`` means that every requested stage was linear.  Use
    :func:`gf2_flat_tail_rank_chart` when the complete linear chart itself is
    useful.
    """

    result = gf2_flat_tail_rank_chart(
        arrows=arrows,
        quotient_layers=quotient_layers,
        minimal_relations=minimal_relations,
        slots=slots,
        first_degree=first_degree,
        last_degree=last_degree,
        limits=limits,
    )
    return result if isinstance(result, GF2FirstNonlinearFlatChart) else None


@dataclass(frozen=True)
class GF2FlatTailChartAction:
    """One exact affine action, indexed by graph state."""

    active_map: tuple[int, ...]
    fiber_offsets: tuple[int, ...]
    fiber_linear_columns: tuple[int, ...]


class GF2FlatTailChartInverse:
    """Invert compact ideal signatures on a finite graph-times-fiber chart."""

    def __init__(
        self,
        *,
        arrows: tuple[int, int],
        minimal: Sequence[BipartiteDualLayer],
        slots: Sequence[FilteredTailSlot],
        max_degree: int,
        expected_quotient_dimension: int,
        active_tail_basis: Sequence[int],
        inactive_tail_basis: Sequence[int],
        flat_active_states: Sequence[int],
        graph_input_coordinates: Sequence[int],
    ) -> None:
        self.arrows = tuple(arrows)
        self.minimal = tuple(minimal)
        self.slots = tuple(slots)
        self.max_degree = max_degree
        self.active_basis = tuple(active_tail_basis)
        self.inactive_basis = tuple(inactive_tail_basis)
        self.active_states = tuple(flat_active_states)
        self.graph_inputs = tuple(graph_input_coordinates)
        if (
            not self.active_basis
            or not self.active_states
            or len(self.active_states) != 1 << len(self.graph_inputs)
            or len(set(self.active_states)) != len(self.active_states)
        ):
            raise ValueError("the active graph chart is malformed")
        if any(
            state < 0 or state >= 1 << len(self.active_basis)
            for state in self.active_states
        ):
            raise ValueError("an active state lies outside its coordinate space")

        self.graph_to_active = {
            self.graph_state(active_state): active_state
            for active_state in self.active_states
        }
        if set(self.graph_to_active) != set(
            range(1 << len(self.graph_inputs))
        ):
            raise ValueError("the graph projection is not bijective")

        templates = filtered_ideal_row_templates(
            self.arrows,
            self.minimal,
            self.slots,
            max_degree,
        )
        offsets, ambient = _block_offsets(self.arrows, max_degree)
        self.ambient = ambient
        self.prepared = gf2_prepare_filtered_rank(
            templates,
            coordinate_blocks=tuple(offsets.values()),
        )
        fixed_pivots = {
            row.bit_length() - 1 for row in self.prepared.fixed_basis
        }
        self.free_coordinates = tuple(
            coordinate
            for coordinate in range(ambient)
            if coordinate not in fixed_pivots
        )
        packed = {
            coordinate: index
            for index, coordinate in enumerate(self.free_coordinates)
        }

        def pack_reduced(value: int) -> int:
            reduced = _reduce_mod_binary_basis(
                value,
                self.prepared.fixed_basis,
            )
            answer = 0
            while reduced:
                bit = reduced & -reduced
                coordinate = bit.bit_length() - 1
                if coordinate not in packed:
                    raise RuntimeError("a reduced row retained a fixed pivot")
                answer |= 1 << packed[coordinate]
                reduced ^= bit
            return answer

        self.pack_reduced = pack_reduced
        self.compact_templates = tuple(
            (
                pack_reduced(base),
                tuple(
                    (slot, pack_reduced(effect))
                    for slot, effect in effects
                ),
            )
            for base, effects in self.prepared.variable_templates
        )
        self.expected_rank = (
            2
            + sum(self.arrows)
            + ambient
            - self.prepared.fixed_rank
            - expected_quotient_dimension
        )

        probe = (
            0,
            *(1 << index for index in range(len(self.inactive_basis))),
        )
        candidate_pivots = []
        for active_state in self.active_states:
            result = _fixed_projection_ideal_chart(
                _substitute(
                    self.compact_templates,
                    self.active_tail(active_state),
                    self.inactive_basis,
                ),
                probe,
                ambient_dimension=len(self.free_coordinates),
                expected_rank=self.expected_rank,
            )
            if result is None:
                raise RuntimeError("an inactive fiber has no affine chart")
            pivots = result[0].pivot_coordinates
            if pivots not in candidate_pivots:
                candidate_pivots.append(pivots)
        active_signatures = {
            state: self.signature_at(self.active_tail(state))
            for state in self.active_states
        }
        self.pivots = next(
            (
                pivots
                for pivots in candidate_pivots
                if all(
                    self._projection_rank(signature, pivots)
                    == self.expected_rank
                    for signature in active_signatures.values()
                )
            ),
            None,
        )
        if self.pivots is None:
            raise RuntimeError("the active fibers have no common pivot chart")
        self.pivot_mask = sum(1 << pivot for pivot in self.pivots)

        self.base_keys: dict[int, int] = {}
        self.parameter_columns: dict[int, tuple[int, ...]] = {}
        self.parameter_preimages: dict[int, tuple[int, ...]] = {}
        common_space = None
        for active_state in self.active_states:
            graph_templates = self._fiber_graph_templates(active_state)
            base_key = _flatten(
                tuple(base for base, _effects in graph_templates),
                len(self.free_coordinates),
            )
            columns = [0] * len(self.inactive_basis)
            for row_index, (_base, effects) in enumerate(graph_templates):
                shift = row_index * len(self.free_coordinates)
                for parameter, effect in effects:
                    columns[parameter] ^= effect << shift
            basis, preimages = _canonical_basis_with_coefficients(columns)
            if len(basis) != len(self.inactive_basis):
                raise RuntimeError("an inactive key map is not injective")
            if common_space is None:
                common_space = basis
            elif basis != common_space:
                raise RuntimeError("inactive key spaces vary with graph state")
            self.base_keys[active_state] = base_key
            self.parameter_columns[active_state] = tuple(columns)
            self.parameter_preimages[active_state] = preimages
        if common_space is None:
            raise RuntimeError("the active state set is empty")
        self.inactive_key_space = common_space
        self.residue_to_active = {
            _reduce_mod_binary_basis(base, common_space): state
            for state, base in self.base_keys.items()
        }
        if len(self.residue_to_active) != len(self.active_states):
            raise RuntimeError("active fibers collide modulo inactive keys")

    def graph_state(self, active_state: int) -> int:
        """Project one active state to its graph parameters."""

        return sum(
            ((active_state >> coordinate) & 1) << index
            for index, coordinate in enumerate(self.graph_inputs)
        )

    def active_tail(self, active_state: int) -> int:
        return _binary_linear_combination(self.active_basis, active_state)

    def inactive_tail(self, inactive_state: int) -> int:
        return _binary_linear_combination(
            self.inactive_basis,
            inactive_state,
        )

    @staticmethod
    def _row_at(base, effects, tail):
        value = base
        for slot, effect in effects:
            if tail >> slot & 1:
                value ^= effect
        return value

    def signature_at(self, tail: int) -> tuple[int, ...]:
        return _reduced_binary_span(
            self._row_at(base, effects, tail)
            for base, effects in self.compact_templates
        )

    @staticmethod
    def _projection_rank(signature, pivots):
        mask = sum(1 << pivot for pivot in pivots)
        return len(_reduced_binary_span(row & mask for row in signature))

    def _fiber_graph_templates(self, active_state: int):
        substituted = _substitute(
            self.compact_templates,
            self.active_tail(active_state),
            self.inactive_basis,
        )
        if any(
            effect & self.pivot_mask
            for _base, effects in substituted
            for _parameter, effect in effects
        ):
            raise RuntimeError("an inactive direction touches a chart pivot")
        projected, combinations = _canonical_basis_with_coefficients(
            tuple(base & self.pivot_mask for base, _effects in substituted)
        )
        if projected != tuple(1 << pivot for pivot in self.pivots):
            raise RuntimeError("the universal pivot projection lost rank")
        graph_templates = tuple(
            _combine_affine_rows(substituted, coefficients)
            for coefficients in combinations
        )
        for base, effects in substituted:
            coefficients = sum(
                ((base >> pivot) & 1) << index
                for index, pivot in enumerate(self.pivots)
            )
            graph_base, graph_effects = _combine_affine_rows(
                graph_templates,
                coefficients,
            )
            if graph_base != base or dict(graph_effects) != dict(effects):
                raise RuntimeError("the graph rows do not span a fiber")
        return graph_templates

    def graph_key(self, signature: tuple[int, ...]) -> int:
        if len(signature) != self.expected_rank:
            raise ValueError("compact ideal signature has the wrong rank")
        projected, combinations = _canonical_basis_with_coefficients(
            tuple(row & self.pivot_mask for row in signature)
        )
        if projected != tuple(1 << pivot for pivot in self.pivots):
            raise ValueError("compact ideal lies outside the universal chart")
        rows = tuple(
            _binary_linear_combination(signature, coefficients)
            for coefficients in combinations
        )
        return _flatten(rows, len(self.free_coordinates))

    def invert(self, signature: tuple[int, ...]) -> dict[str, int]:
        """Recover the unique graph and fiber coordinates of a signature."""

        key = self.graph_key(signature)
        residue = _reduce_mod_binary_basis(
            key,
            self.inactive_key_space,
        )
        active_state = self.residue_to_active.get(residue)
        if active_state is None:
            raise ValueError("compact ideal is outside the flat chart")
        delta = key ^ self.base_keys[active_state]
        coordinates = _coordinates_in_reduced_basis(
            delta,
            self.inactive_key_space,
        )
        if coordinates is None:
            raise RuntimeError("a recognized residue left its fiber")
        inactive_state = _binary_linear_combination(
            self.parameter_preimages[active_state],
            coordinates,
        )
        if (
            _binary_linear_combination(
                self.parameter_columns[active_state],
                inactive_state,
            )
            != delta
        ):
            raise RuntimeError("inactive parameter inversion failed")
        tail = self.active_tail(active_state) ^ self.inactive_tail(
            inactive_state
        )
        if self.signature_at(tail) != signature:
            raise RuntimeError("the recovered tail does not reproduce")
        return {
            "tail": tail,
            "active_state": active_state,
            "active_graph_state": self.graph_state(active_state),
            "inactive_state": inactive_state,
        }

    def quotient_action(self, arrow_images):
        """Induce one filtered-arrow action on the compact ideal quotient."""

        path_action = filtered_path_action_columns(
            self.arrows,
            arrow_images,
            max_degree=self.max_degree,
        )
        if any(
            self.pack_reduced(apply_columns(path_action, row))
            for row in self.prepared.fixed_basis
        ):
            raise ValueError("arrow action does not preserve the quotient")
        return tuple(
            self.pack_reduced(path_action[coordinate])
            for coordinate in self.free_coordinates
        )

    def transform(
        self,
        quotient_action,
        graph_state: int,
        inactive_state: int,
    ) -> dict[str, int]:
        """Apply an induced action to one chart point."""

        active_state = self.graph_to_active[graph_state]
        tail = self.active_tail(active_state) ^ self.inactive_tail(
            inactive_state
        )
        target_signature = _reduced_binary_span(
            apply_columns(quotient_action, row)
            for row in self.signature_at(tail)
        )
        return self.invert(target_signature)

    def affine_action(self, arrow_images) -> GF2FlatTailChartAction:
        """Certify and return the exact affine action on the whole chart."""

        quotient_action = self.quotient_action(arrow_images)
        active_map = []
        offsets = []
        common_columns = None
        for graph_state in range(1 << len(self.graph_inputs)):
            active_state = self.graph_to_active[graph_state]
            for _base, effects in self._fiber_graph_templates(active_state):
                if any(
                    apply_columns(quotient_action, effect) & self.pivot_mask
                    for _parameter, effect in effects
                ):
                    raise RuntimeError(
                        "an action has parameter-dependent chart pivots"
                    )
            zero = self.transform(quotient_action, graph_state, 0)
            active_map.append(zero["active_graph_state"])
            offsets.append(zero["inactive_state"])
            columns = []
            for parameter in range(len(self.inactive_basis)):
                image = self.transform(
                    quotient_action,
                    graph_state,
                    1 << parameter,
                )
                if image["active_graph_state"] != zero["active_graph_state"]:
                    raise RuntimeError(
                        "an inactive direction changes the graph state"
                    )
                columns.append(
                    image["inactive_state"] ^ zero["inactive_state"]
                )
            checked_columns = tuple(columns)
            if common_columns is None:
                common_columns = checked_columns
            elif common_columns != checked_columns:
                raise RuntimeError("the fiber linear part varies")
        if len(set(active_map)) != len(active_map):
            raise RuntimeError("an action is not a graph-state permutation")
        if common_columns is None or len(
            _reduced_binary_span(common_columns)
        ) != len(self.inactive_basis):
            raise RuntimeError("an action has a singular fiber linear part")
        return GF2FlatTailChartAction(
            active_map=tuple(active_map),
            fiber_offsets=tuple(offsets),
            fiber_linear_columns=common_columns,
        )
