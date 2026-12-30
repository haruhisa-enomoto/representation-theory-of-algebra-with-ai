"""Automatic exact syzygy-recurrence screens for binary presentation families.

The screen in this module is deliberately optional.  It either constructs a
complete Boolean chart for every flat filtered tail and proves a uniform
line-module recurrence, or returns a typed miss.  A miss never removes a
presentation and callers must continue through the ordinary exact pipeline.
"""

from __future__ import annotations

import collections
import copy
from collections.abc import Sequence
from dataclasses import dataclass

from lib.cartan_rank_two.filtered_tail_charts import (
    GF2CompleteLinearFlatChart,
    GF2FlatChartWorkLimitExceeded,
    GF2FlatChartWorkLimits,
    gf2_flat_tail_rank_chart,
)
from lib.cartan_rank_two.filtered_tail_rank import (
    FilteredTailSlot,
)
from lib.cartan_rank_two.flags import (
    BipartiteDualLayer,
    serialize_bipartite_signature,
)
from lib.cartan_rank_two.symbolic_recurrence import (
    GF2BooleanGraphChartUnavailable,
    GF2BooleanTailChart,
    gf2_boolean_filtered_flat_rank_locus,
    gf2_boolean_filtered_quotient_chart,
    gf2_boolean_line_module_omega2,
    gf2_boolean_restrict_tail_chart,
    gf2_boolean_tail_graph_chart,
    gf2_boolean_unit_reduce,
)


AUTOMATIC_LINE_RECURRENCE_SCHEMA = "gf2-automatic-flat-family-line-omega2-recurrence-v1"


@dataclass(frozen=True)
class GF2AutomaticLineRecurrenceLimits:
    """Work limits for the completion-safe optional screen."""

    minimum_tail_slots: int = 18
    maximum_forward_arrow_count: int = 4
    flat_chart: GF2FlatChartWorkLimits = GF2FlatChartWorkLimits()

    def __post_init__(self) -> None:
        if self.minimum_tail_slots < 0:
            raise ValueError("minimum_tail_slots must be nonnegative")
        if self.maximum_forward_arrow_count < 1:
            raise ValueError("maximum_forward_arrow_count must be positive")


DEFAULT_AUTOMATIC_LINE_RECURRENCE_LIMITS = GF2AutomaticLineRecurrenceLimits()


@dataclass(frozen=True)
class GF2AutomaticLineRecurrenceAttempt:
    """The exact result or completion-safe miss from one automatic screen."""

    closure: dict[str, object] | None
    reason: str
    lines_attempted: int
    flat_parameter_count: int | None = None

    @property
    def closes_family(self) -> bool:
        return self.closure is not None


def _miss(
    reason: str,
    *,
    lines_attempted: int = 0,
    flat_parameter_count: int | None = None,
) -> GF2AutomaticLineRecurrenceAttempt:
    return GF2AutomaticLineRecurrenceAttempt(
        closure=None,
        reason=reason,
        lines_attempted=lines_attempted,
        flat_parameter_count=flat_parameter_count,
    )


def _stage_record(stage: object) -> dict[str, int]:
    to_dict = getattr(stage, "to_dict", None)
    if not callable(to_dict):
        raise TypeError("a flat-chart stage has no record form")
    return to_dict()


def _residual_rank_cap(reduction: object) -> int:
    rows = getattr(reduction, "residual_rows")
    columns = getattr(reduction, "residual_columns")
    return min(len(rows), len(columns))


def coordinate_recurrence_rank_lower_bound(
    *,
    unit_ranks: tuple[int, int, int],
    residual_rank_caps: tuple[int, int, int],
) -> int:
    """Return Claim 57's completion-safe lower bound in ``C,D,T`` order."""

    if any(value < 0 for value in (*unit_ranks, *residual_rank_caps)):
        raise ValueError("coordinate rank data must be nonnegative")
    c_unit, d_unit, t_unit = unit_ranks
    c_cap, d_cap, _t_cap = residual_rank_caps
    return t_unit - c_unit - c_cap - d_unit - d_cap


def _automatic_gf2_line_omega2_recurrence(
    *,
    dimension: int,
    arrows: tuple[int, int],
    quotient_layers: Sequence[tuple[int, int]],
    homogeneous_signature: Sequence[BipartiteDualLayer],
    minimal_relations: Sequence[BipartiteDualLayer],
    slots: Sequence[FilteredTailSlot],
    reported_signature: Sequence[BipartiteDualLayer],
    limits: GF2AutomaticLineRecurrenceLimits = (
        DEFAULT_AUTOMATIC_LINE_RECURRENCE_LIMITS
    ),
) -> GF2AutomaticLineRecurrenceAttempt:
    """Search both source vertices for a uniform ``M | Omega^2(M)``.

    The current generic chart covers the first nonlinear flatness locus when
    that locus is a coordinate graph times a linear fiber.  Later flatness
    conditions are imposed exactly as Boolean rank loci.  Every unsupported
    chart, work-limit hit, nonunit projective-cover chart, or nonpositive
    rank bound is a safe miss.
    """

    checked_arrows = (int(arrows[0]), int(arrows[1]))
    checked_layers = tuple((int(layer[0]), int(layer[1])) for layer in quotient_layers)
    signature = tuple(
        (tuple(layer[0]), tuple(layer[1])) for layer in homogeneous_signature
    )
    minimal = tuple((tuple(layer[0]), tuple(layer[1])) for layer in minimal_relations)
    checked_slots = tuple(slots)
    if dimension < 1 or min(checked_arrows) < 1:
        raise ValueError("dimension and arrow counts must be positive")
    if len(signature) != len(minimal):
        raise ValueError("the signature and minimal relations have different lengths")
    if len(checked_layers) != len(signature):
        raise ValueError("the quotient layers and signature have different lengths")
    if len(checked_slots) < limits.minimum_tail_slots:
        return _miss("below-tail-cost-gate")
    eligible_sources = tuple(
        source
        for source in (0, 1)
        if checked_arrows[source] <= limits.maximum_forward_arrow_count
    )
    if not eligible_sources:
        return _miss("both-line-banks-above-work-limit")
    if not checked_slots:
        return _miss("no-filtered-tail-coordinates")

    first_degree = min(slot.target_degree for slot in checked_slots)
    max_degree = len(signature)
    try:
        flat_rank_chart = gf2_flat_tail_rank_chart(
            arrows=checked_arrows,
            quotient_layers=checked_layers,
            minimal_relations=minimal,
            slots=checked_slots,
            first_degree=first_degree,
            last_degree=max_degree,
            limits=limits.flat_chart,
        )
    except GF2FlatChartWorkLimitExceeded as error:
        return _miss(f"flat-chart-work-limit:{error.phase}")
    except (RuntimeError, ValueError) as error:
        return _miss(f"flat-chart-unavailable:{error}")
    try:
        if isinstance(flat_rank_chart, GF2CompleteLinearFlatChart):
            chart = GF2BooleanTailChart(
                tail_expressions=tuple(
                    frozenset(
                        1 << parameter
                        for parameter, direction in enumerate(
                            flat_rank_chart.parameter_basis
                        )
                        if direction >> slot_index & 1
                    )
                    for slot_index in range(len(checked_slots))
                ),
                parameter_count=flat_rank_chart.parameter_count,
            )
            flat_chart_record = {
                "kind": "complete-linear-flat-family",
                "first_degree": first_degree,
                "linear_stages": [
                    _stage_record(stage)
                    for stage in flat_rank_chart.linear_stages
                ],
                "linear_parameter_basis": list(
                    flat_rank_chart.parameter_basis
                ),
                "final_parameter_count": chart.parameter_count,
                "higher_loci": [],
            }
        else:
            flat_active_count = len(
                flat_rank_chart.core.flat_active_states
            )
            if flat_active_count == 0:
                return _miss("empty-flat-family")
            if flat_active_count & (flat_active_count - 1):
                return _miss(
                    "first-nonlinear-locus-is-not-a-power-of-two"
                )
            graph_dimension = flat_active_count.bit_length() - 1
            graph = gf2_boolean_tail_graph_chart(
                slots=checked_slots,
                active_tail_basis=flat_rank_chart.core.active_tail_basis,
                inactive_tail_basis=(
                    flat_rank_chart.core.inactive_tail_basis
                ),
                flat_active_states=flat_rank_chart.core.flat_active_states,
                graph_input_dimension=graph_dimension,
                free_target_degrees=range(
                    flat_rank_chart.nonlinear_degree + 1,
                    max_degree + 1,
                ),
                limits=limits.flat_chart,
            )
            chart = GF2BooleanTailChart(
                tail_expressions=graph.tail_expressions,
                parameter_count=graph.parameter_count,
            )
            higher_loci = []
            for degree in range(
                flat_rank_chart.nonlinear_degree + 1,
                max_degree + 1,
            ):
                locus = gf2_boolean_filtered_flat_rank_locus(
                    arrow_counts=checked_arrows,
                    minimal_relations=minimal,
                    slots=checked_slots,
                    tail_expressions=chart.tail_expressions,
                    parameter_count=chart.parameter_count,
                    degree=degree,
                    expected_quotient_dimension=dimension,
                    limits=limits.flat_chart,
                )
                higher_loci.append(locus)
                restricted = gf2_boolean_restrict_tail_chart(
                    chart,
                    locus,
                    maximum_projection_trials=(
                        limits.flat_chart.maximum_graph_projection_trials
                    ),
                )
                if restricted is None:
                    return _miss(
                        "empty-flat-family-after-higher-rank-locus"
                    )
                chart = restricted
            flat_chart_record = {
                "kind": "nonlinear-graph-flat-family",
                "first_degree": first_degree,
                "first_nonlinear_degree": (
                    flat_rank_chart.nonlinear_degree
                ),
                "linear_stages": [
                    _stage_record(stage)
                    for stage in flat_rank_chart.linear_stages
                ],
                "nonlinear_stage": _stage_record(
                    flat_rank_chart.nonlinear_stage
                ),
                "nonlinear_core": flat_rank_chart.core.to_dict(
                    include_states=False
                ),
                "graph_parameter_count": graph.parameter_count,
                "final_parameter_count": chart.parameter_count,
                "higher_loci": [
                    locus.to_dict(include_assignments=False)
                    for locus in higher_loci
                ],
            }
        quotient = gf2_boolean_filtered_quotient_chart(
            arrow_counts=checked_arrows,
            minimal_relations=minimal,
            slots=checked_slots,
            tail_expressions=chart.tail_expressions,
            max_degree=max_degree,
        )
    except GF2FlatChartWorkLimitExceeded as error:
        return _miss(f"flat-chart-work-limit:{error.phase}")
    except GF2BooleanGraphChartUnavailable:
        return _miss("flat-locus-has-no-coordinate-graph")
    except (RuntimeError, ValueError) as error:
        return _miss(f"symbolic-quotient-unavailable:{error}")
    if (
        len(quotient.basis) != dimension
        or not quotient.audit.all_dependent_tail_residuals_reduce_to_zero
    ):
        return _miss("symbolic-quotient-dimension-mismatch")

    line_records = []
    for source_vertex in eligible_sources:
        for line_bits in range(1, 1 << checked_arrows[source_vertex]):
            forward = tuple(
                (line_bits >> arrow) & 1
                for arrow in range(checked_arrows[source_vertex])
            )
            try:
                line = gf2_boolean_line_module_omega2(
                    chart=quotient,
                    forward_arrow_scalars=forward,
                    source_vertex=source_vertex,
                )
                reductions = {
                    name: gf2_boolean_unit_reduce(
                        getattr(line.coordinate_rank_blocks, name)
                    )
                    for name in ("C", "D", "T")
                }
            except (RuntimeError, ValueError) as error:
                line_records.append(
                    {
                        "source_vertex": source_vertex,
                        "forward_arrow_scalars": list(forward),
                        "status": "unit-chart-miss",
                        "reason": str(error),
                    }
                )
                continue
            ranks = {
                name: {
                    "unit_rank": reductions[name].unit_rank,
                    "residual_rank_cap": _residual_rank_cap(reductions[name]),
                }
                for name in ("C", "D", "T")
            }
            lower_bound = coordinate_recurrence_rank_lower_bound(
                unit_ranks=tuple(ranks[name]["unit_rank"] for name in ("C", "D", "T")),
                residual_rank_caps=tuple(
                    ranks[name]["residual_rank_cap"] for name in ("C", "D", "T")
                ),
            )
            record = {
                "source_vertex": source_vertex,
                "forward_arrow_scalars": list(forward),
                "status": ("recurrence" if lower_bound > 0 else "rank-bound-miss"),
                "pairing_rank_lower_bound": lower_bound,
                "coordinate_rank_blocks": ranks,
                "omega1_dimension_vector": list(
                    line.first_projective_cover.audit.kernel_dimension_vector
                ),
                "omega1_top_dimension_vector": list(
                    line.omega1_top.top_dimension_vector
                ),
                "omega2_dimension_vector": list(
                    line.second_projective_cover.audit.kernel_dimension_vector
                ),
            }
            line_records.append(record)
            if lower_bound <= 0:
                continue

            flat_count = 1 << chart.parameter_count
            raw_count = 1 << len(checked_slots)
            certificate = {
                "schema": AUTOMATIC_LINE_RECURRENCE_SCHEMA,
                "field": "GF(2)",
                "module_side": "right",
                "path_multiplication": "left-to-right",
                "selection": (
                    "both source vertices, then every nonzero source-arrow "
                    "functional in deterministic bit-mask order"
                ),
                "selected_line": list(forward),
                "selected_line_source_vertex": source_vertex,
                "lines_attempted": len(line_records),
                "line_record": record,
                "flat_chart": flat_chart_record,
                "quotient": {
                    "dimension": len(quotient.basis),
                    "relation_multiple_count": (quotient.audit.relation_multiple_count),
                    "selected_basis_row_count": (
                        quotient.audit.selected_basis_row_count
                    ),
                    "dependent_row_count": quotient.audit.dependent_row_count,
                    "all_dependent_tail_residuals_reduce_to_zero": (
                        quotient.audit.all_dependent_tail_residuals_reduce_to_zero
                    ),
                },
                "recurrence": "M is a direct summand of Omega^2(M)",
                "flat_family_parameter_dimension": chart.parameter_count,
                "flat_tail_assignments": flat_count,
                "zero_pairing_representatives": 0,
                "work_limits": {
                    "minimum_tail_slots": limits.minimum_tail_slots,
                    "maximum_forward_arrow_count": (limits.maximum_forward_arrow_count),
                    "maximum_active_dimension": (
                        limits.flat_chart.maximum_active_dimension
                    ),
                    "maximum_active_assignments": (
                        limits.flat_chart.maximum_active_assignments
                    ),
                    "maximum_graph_projection_trials": (
                        limits.flat_chart.maximum_graph_projection_trials
                    ),
                    "miss_falls_through": True,
                },
            }
            return GF2AutomaticLineRecurrenceAttempt(
                closure={
                    "closure": "certified-flat-family-syzygy-recurrence",
                    "evidence": [
                        "cartan-determinant-counterexample:57",
                        "cartan-determinant-counterexample:58",
                    ],
                    "conclusion": ("profile-mismatch-or-infinite-global-dimension"),
                    "homogeneous_signature": serialize_bipartite_signature(
                        reported_signature
                    ),
                    "covered_raw_tail_assignments": raw_count,
                    "rejected_nonflat_tail_assignments": (raw_count - flat_count),
                    "closed_flat_tail_assignments": flat_count,
                    "certificate": certificate,
                },
                reason="uniform-line-omega2-recurrence",
                lines_attempted=len(line_records),
                flat_parameter_count=chart.parameter_count,
            )
    return _miss(
        "no-source-line-has-positive-uniform-rank-bound",
        lines_attempted=len(line_records),
        flat_parameter_count=chart.parameter_count,
    )


def automatic_gf2_line_omega2_recurrence(
    *,
    dimension: int,
    arrows: tuple[int, int],
    quotient_layers: Sequence[tuple[int, int]],
    homogeneous_signature: Sequence[BipartiteDualLayer],
    minimal_relations: Sequence[BipartiteDualLayer],
    slots: Sequence[FilteredTailSlot],
    limits: GF2AutomaticLineRecurrenceLimits = (
        DEFAULT_AUTOMATIC_LINE_RECURRENCE_LIMITS
    ),
) -> GF2AutomaticLineRecurrenceAttempt:
    """Try every affordable exact line recurrence from both vertices.

    Both directions share the same exact filtered quotient chart.  The
    certificate reports the original signature and selected source vertex, so
    the result is independent of the runner's canonical orientation.
    """

    original_signature = tuple(
        (tuple(layer[0]), tuple(layer[1])) for layer in homogeneous_signature
    )
    # The compact-cover audit re-runs this screen with identical inputs right
    # after the fresh computation closed the orbit; on heavy profiles each
    # certificate costs minutes.  A bounded process-local memo returns a deep
    # copy of the exact attempt instead.  Non-default limits bypass the memo
    # so work caps always apply to the actual computation.
    key: tuple[object, ...] | None = None
    if limits is DEFAULT_AUTOMATIC_LINE_RECURRENCE_LIMITS:
        key = (
            dimension,
            tuple(arrows),
            tuple((int(a), int(b)) for a, b in quotient_layers),
            original_signature,
            tuple(
                (tuple(layer[0]), tuple(layer[1])) for layer in minimal_relations
            ),
            tuple(slots),
        )
        cached = _RECURRENCE_MEMO.get(key)
        if cached is not None:
            _RECURRENCE_MEMO.move_to_end(key)
            return _copy_recurrence_attempt(cached)
    attempt = _automatic_gf2_line_omega2_recurrence(
        dimension=dimension,
        arrows=arrows,
        quotient_layers=quotient_layers,
        homogeneous_signature=original_signature,
        minimal_relations=minimal_relations,
        slots=slots,
        reported_signature=original_signature,
        limits=limits,
    )
    if key is not None:
        _RECURRENCE_MEMO[key] = _copy_recurrence_attempt(attempt)
        while len(_RECURRENCE_MEMO) > _RECURRENCE_MEMO_MAX_ENTRIES:
            _RECURRENCE_MEMO.popitem(last=False)
    return attempt


_RECURRENCE_MEMO: collections.OrderedDict[
    tuple[object, ...],
    GF2AutomaticLineRecurrenceAttempt,
] = collections.OrderedDict()
_RECURRENCE_MEMO_MAX_ENTRIES = 256


def _copy_recurrence_attempt(
    attempt: GF2AutomaticLineRecurrenceAttempt,
) -> GF2AutomaticLineRecurrenceAttempt:
    """Return an attempt whose mutable closure no caller can share."""

    return GF2AutomaticLineRecurrenceAttempt(
        closure=copy.deepcopy(attempt.closure),
        reason=attempt.reason,
        lines_attempted=attempt.lines_attempted,
        flat_parameter_count=attempt.flat_parameter_count,
    )
