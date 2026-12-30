"""Shared exact flat-chart construction for the binary P9666 profile."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from lib.cartan_rank_two.filtered_tail_charts import (
    GF2FirstNonlinearFlatChart,
    GF2FlatChartWorkLimits,
    gf2_first_nonlinear_flat_chart,
)
from lib.cartan_rank_two.filtered_tail_rank import (
    FilteredTailSlot,
    gf2_same_parity_tail_slots,
)
from lib.cartan_rank_two.flags import (
    BipartiteDualLayer,
    gf2_minimal_bipartite_relation_layers,
)
from lib.cartan_rank_two.symbolic_recurrence import (
    GF2BooleanFilteredFlatRankLocus,
    GF2BooleanFilteredQuotientChart,
    GF2BooleanTailChart,
    GF2BooleanTailGraphChart,
    gf2_boolean_filtered_flat_rank_locus,
    gf2_boolean_filtered_quotient_chart,
    gf2_boolean_evaluate,
    gf2_boolean_line_module_omega2,
    gf2_boolean_matrix_rank_at,
    gf2_boolean_restrict_tail_chart,
    gf2_boolean_tail_graph_chart,
    gf2_boolean_unit_reduce,
)
from lib.cartan_rank_two.qpa import (
    gf2_multi_filtered_bipartite_qpa_quotient,
    gf2_qpa_composition_pairing,
)


P9666_ARROW_COUNTS = (2, 4)
P9666_QUOTIENT_LAYERS = (
    (2, 4),
    (3, 4),
    (3, 2),
    (2, 2),
    (2, 2),
    (2, 2),
    (2, 1),
    (0, 1),
)
P9666_FLAT_CHART_WORK_LIMITS = GF2FlatChartWorkLimits(
    maximum_active_dimension=22,
    maximum_active_assignments=1 << 22,
    maximum_graph_projection_trials=500_000,
)


@dataclass(frozen=True)
class P9666ExactFlatChart:
    """One complete exact P9666 flat-tail chart and its construction audit."""

    minimal_relations: tuple[BipartiteDualLayer, ...]
    slots: tuple[FilteredTailSlot, ...]
    first_nonlinear_chart: GF2FirstNonlinearFlatChart
    tail_graph_chart: GF2BooleanTailGraphChart
    higher_flat_loci: tuple[
        GF2BooleanFilteredFlatRankLocus,
        GF2BooleanFilteredFlatRankLocus,
    ]
    tail_chart: GF2BooleanTailChart
    quotient_chart: GF2BooleanFilteredQuotientChart


@dataclass(frozen=True)
class P9666LineOmega2Spec:
    """Declared exact expectations for one P9666 arrow-line recurrence."""

    orbit_index: int
    homogeneous_signature: Sequence[BipartiteDualLayer]
    minimal_relation_counts: tuple[tuple[int, int], ...]
    tail_slot_count: int
    flat_parameter_count: int
    forward_arrow_scalars: tuple[int, int]
    sample_assignments: tuple[int, ...]
    expected_omega1_dimension: tuple[int, int]
    expected_omega1_top: tuple[int, int]
    expected_omega2_dimension: tuple[int, int]
    expected_unit_ranks: tuple[int, int, int]
    expected_residual_rank_caps: tuple[int, int, int]
    expected_sample_pairing_ranks: tuple[int, ...]


def p9666_exact_flat_chart(
    *,
    homogeneous_signature: Sequence[BipartiteDualLayer],
    expected_minimal_relation_counts: Sequence[tuple[int, int]],
    expected_tail_slot_count: int,
    expected_flat_parameter_count: int,
    limits: GF2FlatChartWorkLimits = P9666_FLAT_CHART_WORK_LIMITS,
) -> P9666ExactFlatChart:
    """Construct and validate one complete binary P9666 flat-tail chart."""

    minimal = tuple(
        gf2_minimal_bipartite_relation_layers(
            homogeneous_signature,
            P9666_ARROW_COUNTS,
        )
    )
    relation_counts = tuple(
        (len(left), len(right)) for left, right in minimal
    )
    expected_counts = tuple(
        (int(left), int(right))
        for left, right in expected_minimal_relation_counts
    )
    if relation_counts != expected_counts:
        raise RuntimeError("the P9666 minimal-relation fixture changed")
    slots = tuple(
        gf2_same_parity_tail_slots(
            homogeneous_signature,
            minimal,
            P9666_ARROW_COUNTS,
        )
    )
    if len(slots) != expected_tail_slot_count:
        raise RuntimeError("the P9666 tail-slot fixture changed")

    first = gf2_first_nonlinear_flat_chart(
        arrows=P9666_ARROW_COUNTS,
        quotient_layers=P9666_QUOTIENT_LAYERS,
        minimal_relations=minimal,
        slots=slots,
        first_degree=4,
        last_degree=7,
        limits=limits,
    )
    if first is None or first.nonlinear_degree != 7:
        raise RuntimeError("the P9666 degree-seven nonlinear core changed")
    graph = gf2_boolean_tail_graph_chart(
        slots=slots,
        active_tail_basis=first.core.active_tail_basis,
        inactive_tail_basis=first.core.inactive_tail_basis,
        flat_active_states=first.core.flat_active_states,
        graph_input_dimension=8,
        free_target_degrees=(8,),
        limits=limits,
    )
    chart = GF2BooleanTailChart(
        tail_expressions=graph.tail_expressions,
        parameter_count=graph.parameter_count,
    )
    higher_loci = []
    for degree in (8, 9):
        locus = gf2_boolean_filtered_flat_rank_locus(
            arrow_counts=P9666_ARROW_COUNTS,
            minimal_relations=minimal,
            slots=slots,
            tail_expressions=chart.tail_expressions,
            parameter_count=chart.parameter_count,
            degree=degree,
            expected_quotient_dimension=36,
            limits=limits,
        )
        higher_loci.append(locus)
        restricted = gf2_boolean_restrict_tail_chart(
            chart,
            locus,
            maximum_projection_trials=(
                limits.maximum_graph_projection_trials
            ),
        )
        if restricted is None:
            raise RuntimeError("the P9666 orbit has no complete flat tail")
        chart = restricted
    if chart.parameter_count != expected_flat_parameter_count:
        raise RuntimeError("the P9666 final flat-chart dimension changed")

    quotient = gf2_boolean_filtered_quotient_chart(
        arrow_counts=P9666_ARROW_COUNTS,
        minimal_relations=minimal,
        slots=slots,
        tail_expressions=chart.tail_expressions,
        max_degree=9,
    )
    if (
        len(quotient.basis) != 36
        or not quotient.audit.all_dependent_tail_residuals_reduce_to_zero
    ):
        raise RuntimeError("the P9666 symbolic quotient chart changed")
    return P9666ExactFlatChart(
        minimal_relations=minimal,
        slots=slots,
        first_nonlinear_chart=first,
        tail_graph_chart=graph,
        higher_flat_loci=tuple(higher_loci),
        tail_chart=chart,
        quotient_chart=quotient,
    )


def p9666_line_omega2_record(
    spec: P9666LineOmega2Spec,
) -> dict[str, object]:
    """Replay one declared line recurrence symbolically and through QPA."""

    exact = p9666_exact_flat_chart(
        homogeneous_signature=spec.homogeneous_signature,
        expected_minimal_relation_counts=spec.minimal_relation_counts,
        expected_tail_slot_count=spec.tail_slot_count,
        expected_flat_parameter_count=spec.flat_parameter_count,
    )
    line = gf2_boolean_line_module_omega2(
        chart=exact.quotient_chart,
        forward_arrow_scalars=spec.forward_arrow_scalars,
    )
    blocks = line.coordinate_rank_blocks
    reductions = {
        name: gf2_boolean_unit_reduce(getattr(blocks, name))
        for name in ("C", "D", "T")
    }
    unit_ranks = tuple(
        reductions[name].unit_rank for name in ("C", "D", "T")
    )
    residual_rank_caps = tuple(
        min(
            len(reductions[name].residual_rows),
            len(reductions[name].residual_columns),
        )
        for name in ("C", "D", "T")
    )
    sample_pairing_ranks = tuple(
        gf2_boolean_matrix_rank_at(blocks.T, assignment)
        - gf2_boolean_matrix_rank_at(blocks.C, assignment)
        - gf2_boolean_matrix_rank_at(blocks.D, assignment)
        for assignment in spec.sample_assignments
    )
    if (
        line.first_projective_cover.audit.kernel_dimension_vector
        != spec.expected_omega1_dimension
        or line.omega1_top.top_dimension_vector
        != spec.expected_omega1_top
        or line.second_projective_cover.audit.kernel_dimension_vector
        != spec.expected_omega2_dimension
        or unit_ranks != spec.expected_unit_ranks
        or residual_rank_caps != spec.expected_residual_rank_caps
        or sample_pairing_ranks
        != spec.expected_sample_pairing_ranks
    ):
        raise RuntimeError(
            f"the orbit-{spec.orbit_index} symbolic line recurrence changed"
        )
    qpa_samples = []
    for assignment, expected_pairing_rank in zip(
        spec.sample_assignments,
        spec.expected_sample_pairing_ranks,
        strict=True,
    ):
        tail_bits = sum(
            gf2_boolean_evaluate(expression, assignment) << slot_index
            for slot_index, expression in enumerate(
                exact.tail_chart.tail_expressions
            )
        )
        quotient = gf2_multi_filtered_bipartite_qpa_quotient(
            exact.minimal_relations,
            exact.slots,
            tail_bits,
            P9666_ARROW_COUNTS,
        )
        matrices = [
            (f"x{arrow}", [[1]])
            for arrow, scalar in enumerate(spec.forward_arrow_scalars)
            if scalar
        ]
        module = quotient.module_from_integer_matrices([1, 1], matrices)
        omega1 = module.first_syzygy()
        omega2 = omega1.first_syzygy()
        trace = (
            tuple(map(int, omega1.dimension_vector)),
            tuple(map(int, omega2.dimension_vector)),
        )
        pairing = gf2_qpa_composition_pairing(module, omega2)
        direct_summand = bool(module.is_direct_summand_of(omega2))
        if (
            int(quotient.dimension()) != 36
            or trace
            != (
                spec.expected_omega1_dimension,
                spec.expected_omega2_dimension,
            )
            or pairing.rank != expected_pairing_rank
            or not direct_summand
        ):
            raise RuntimeError(
                f"QPA disagrees with orbit {spec.orbit_index}"
            )
        qpa_samples.append(
            {
                "homogeneous_orbit": spec.orbit_index,
                "assignment": assignment,
                "tail_bits": tail_bits,
                "quotient_dimension": int(quotient.dimension()),
                "syzygy_dimension_vectors": [
                    list(vector) for vector in trace
                ],
                "composition_pairing": pairing.to_dict(),
                "direct_summand": direct_summand,
            }
        )
    first = exact.first_nonlinear_chart
    return {
        "profile": {
            "dimension": 36,
            "cartan_matrix": [[8, 9], [9, 10]],
            "arrow_counts": list(P9666_ARROW_COUNTS),
            "quotient_layers": [
                list(layer) for layer in P9666_QUOTIENT_LAYERS
            ],
            "homogeneous_orbit": spec.orbit_index,
            "minimal_relation_counts": [
                list(row) for row in spec.minimal_relation_counts
            ],
            "raw_tail_slot_count": len(exact.slots),
            "raw_tail_assignment_count": 1 << len(exact.slots),
            "flat_parameter_count": exact.tail_chart.parameter_count,
            "flat_tail_assignment_count": (
                1 << exact.tail_chart.parameter_count
            ),
        },
        "flat_chart": {
            "first_nonlinear_degree": first.nonlinear_degree,
            "linear_stages": [
                stage.to_dict() for stage in first.linear_stages
            ],
            "nonlinear_stage": first.nonlinear_stage.to_dict(),
            "nonlinear_core": first.core.to_dict(include_states=False),
            "graph_parameter_count": (
                exact.tail_graph_chart.parameter_count
            ),
            "higher_loci": [
                locus.to_dict(include_assignments=False)
                for locus in exact.higher_flat_loci
            ],
            "final_parameter_count": exact.tail_chart.parameter_count,
        },
        "symbolic_quotient": {
            "dimension": len(exact.quotient_chart.basis),
            "relation_echelon_audit": (
                exact.quotient_chart.audit.to_dict()
            ),
        },
        "recurrence": {
            "forward_arrow_scalars": list(spec.forward_arrow_scalars),
            "first_projective_cover": (
                line.first_projective_cover.audit.to_dict()
            ),
            "omega1_top": line.omega1_top.to_dict(),
            "second_projective_cover": (
                line.second_projective_cover.audit.to_dict()
            ),
            "normalized_forward_arrow_index": (
                line.normalized_forward_arrow_index
            ),
            "kernel_forward_combinations": [
                list(combination)
                for combination in line.kernel_forward_combinations
            ],
            "coordinate_rank_blocks": {
                name: {
                    "unit_rank": reduction.unit_rank,
                    "residual_rank_upper_bound": residual_rank_caps[index],
                    "residual_summary": reduction.summary(),
                    "residual_rows": reduction.serialized_rows(),
                }
                for index, (name, reduction) in enumerate(
                    reductions.items()
                )
            },
            "sample_pairing_ranks": list(sample_pairing_ranks),
        },
        "qpa_oracle_samples": qpa_samples,
    }
