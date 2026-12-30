#!/usr/bin/env python3
"""Verify the exact coordinate-module recurrence cover of P9666 orbit 3."""

from __future__ import annotations

import argparse
from importlib import metadata
import json
from pathlib import Path
import platform
import sys
import time


ROOT = Path(__file__).resolve().parents[3]
DEFAULT_OUTPUT_DIR = (
    ROOT / "data/cartan-determinant-counterexample/p9666-orbit3-recurrence"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two.filtered_tail_charts import (  # noqa: E402
    GF2FlatChartWorkLimits,
    gf2_first_nonlinear_flat_chart,
)
from lib.cartan_rank_two.qpa import (  # noqa: E402
    gf2_multi_filtered_bipartite_qpa_quotient,
)
from lib.cartan_rank_two.symbolic_recurrence import (  # noqa: E402
    GF2_BOOLEAN_ONE,
    GF2BooleanPolynomial,
    gf2_boolean_coordinate_rank_blocks,
    gf2_boolean_evaluate,
    gf2_boolean_filtered_flat_rank_locus,
    gf2_boolean_filtered_quotient_chart,
    gf2_boolean_graph_chart,
    gf2_boolean_substitute,
    gf2_boolean_tail_graph_chart,
    gf2_boolean_unit_reduce,
)

import fixture  # noqa: E402
import recurrence  # noqa: E402


LIMITS = GF2FlatChartWorkLimits(
    maximum_active_dimension=20,
    maximum_active_assignments=1 << 20,
    maximum_graph_projection_trials=300_000,
)
FINAL_PARAMETER_COUNT = 23
RESIDUAL_PARAMETER = 8
FINAL_PARAMETERS = tuple(range(FINAL_PARAMETER_COUNT))
RESIDUAL_PARAMETERS = tuple(
    parameter
    for parameter in range(FINAL_PARAMETER_COUNT)
    if parameter != RESIDUAL_PARAMETER
)
EXPECTED_RELATION_AUDIT = {
    "relation_multiple_count": 169_058,
    "selected_basis_row_count": 37_412,
    "dependent_row_count": 131_646,
    "nontrivial_dependent_tail_residual_count": 10_182,
    "all_dependent_tail_residuals_reduce_to_zero": True,
}
EXPECTED_DEGREE7_DISTRIBUTION = (
    (10, 256),
    (11, 1_792),
    (12, 13_568),
    (13, 49_920),
)
EXPECTED_FIRST_GRAPH_INPUTS = (0, 1, 2, 3, 4, 5, 12, 14)
EXPECTED_DEGREE8_ACTIVE = (
    0,
    1,
    6,
    13,
    14,
    15,
    16,
    17,
    18,
    19,
    20,
)
EXPECTED_DEGREE8_DISTRIBUTION = ((18, 512), (19, 1_536))
EXPECTED_SECOND_GRAPH_INPUTS = (0, 3, 4, 5, 6, 7, 8, 9, 10)
EXPECTED_DEGREE9_ACTIVE = (15, 16, 17, 18, 19, 20, 21, 22)
EXPECTED_DEGREE9_DISTRIBUTION = ((18, 256),)
MODULES = {
    "M_x0": (1, 0),
    "M_x1": (0, 1),
    "M_x0_plus_x1": (1, 1),
}


def _software() -> dict[str, str]:
    try:
        qpa_version = metadata.version("qpa-rust")
    except metadata.PackageNotFoundError:
        qpa_version = "importable-unversioned"
    return {
        "python": platform.python_version(),
        "qpa_engine": "qpa Python binding; source-faithful Rust port",
        "qpa_package": qpa_version,
    }


def _compact_final_chart():
    minimal = fixture.MINIMAL_RELATION_LAYERS
    slots = fixture.slots()
    first = gf2_first_nonlinear_flat_chart(
        arrows=fixture.ARROWS,
        quotient_layers=fixture.LAYERS,
        minimal_relations=minimal,
        slots=slots,
        first_degree=4,
        last_degree=7,
        limits=LIMITS,
    )
    if (
        first is None
        or first.nonlinear_degree != 7
        or tuple(first.core.rank_distribution) != EXPECTED_DEGREE7_DISTRIBUTION
        or first.core.active_parameter_dimension != 16
        or first.core.inactive_parameter_dimension != 13
        or len(first.core.flat_active_states) != 256
    ):
        raise RuntimeError("orbit 3 did not reach degree seven")
    family = gf2_boolean_tail_graph_chart(
        slots=slots,
        active_tail_basis=first.core.active_tail_basis,
        inactive_tail_basis=first.core.inactive_tail_basis,
        flat_active_states=first.core.flat_active_states,
        graph_input_dimension=8,
        free_target_degrees=(8,),
        limits=LIMITS,
    )
    if (
        family.parameter_count != fixture.INITIAL_FLAT_PARAMETER_COUNT
        or family.active_graph.input_coordinates != EXPECTED_FIRST_GRAPH_INPUTS
        or family.active_graph.maximum_anf_degree != 2
        or family.active_graph.projection_trials != 41
    ):
        raise RuntimeError("the first orbit-3 graph chart changed")
    degree8 = gf2_boolean_filtered_flat_rank_locus(
        arrow_counts=fixture.ARROWS,
        minimal_relations=minimal,
        slots=slots,
        tail_expressions=family.tail_expressions,
        parameter_count=family.parameter_count,
        degree=8,
        expected_quotient_dimension=36,
        limits=LIMITS,
    )
    active = degree8.active_parameters
    if (
        active != EXPECTED_DEGREE8_ACTIVE
        or len(degree8.flat_active_assignments) != 512
        or degree8.flat_full_assignment_count != 1 << 23
        or tuple(degree8.rank_distribution) != EXPECTED_DEGREE8_DISTRIBUTION
    ):
        raise RuntimeError("the orbit-3 degree-eight locus changed")
    graph = gf2_boolean_graph_chart(
        degree8.flat_active_assignments,
        len(active),
        9,
        maximum_projection_trials=(LIMITS.maximum_graph_projection_trials),
    )
    if (
        graph.input_coordinates != EXPECTED_SECOND_GRAPH_INPUTS
        or graph.maximum_anf_degree != 2
        or graph.projection_trials != 45
    ):
        raise RuntimeError("the compact orbit-3 graph chart changed")
    active_position = {parameter: index for index, parameter in enumerate(active)}
    inactive = tuple(
        parameter
        for parameter in range(family.parameter_count)
        if parameter not in active_position
    )
    inactive_position = {parameter: index for index, parameter in enumerate(inactive)}
    shifted_graph = tuple(
        gf2_boolean_substitute(
            expression,
            tuple(
                frozenset((1 << (len(inactive) + variable),))
                for variable in range(graph.input_dimension)
            ),
        )
        for expression in graph.coordinate_expressions
    )
    substitution = tuple(
        shifted_graph[active_position[parameter]]
        if parameter in active_position
        else frozenset((1 << inactive_position[parameter],))
        for parameter in range(family.parameter_count)
    )
    final_expressions = tuple(
        gf2_boolean_substitute(expression, substitution)
        for expression in family.tail_expressions
    )
    if len(inactive) + graph.input_dimension != FINAL_PARAMETER_COUNT:
        raise RuntimeError("the compact final chart changed")
    degree9 = gf2_boolean_filtered_flat_rank_locus(
        arrow_counts=fixture.ARROWS,
        minimal_relations=minimal,
        slots=slots,
        tail_expressions=final_expressions,
        parameter_count=FINAL_PARAMETER_COUNT,
        degree=9,
        expected_quotient_dimension=36,
        limits=LIMITS,
    )
    if (
        degree9.active_parameters != EXPECTED_DEGREE9_ACTIVE
        or tuple(degree9.rank_distribution) != EXPECTED_DEGREE9_DISTRIBUTION
        or len(degree9.flat_active_assignments) != 256
        or degree9.flat_full_assignment_count != 1 << FINAL_PARAMETER_COUNT
    ):
        raise RuntimeError("the orbit-3 degree-nine locus changed")
    return {
        "minimal": minimal,
        "slots": slots,
        "first": first,
        "family": family,
        "degree8": degree8,
        "higher_graph": graph,
        "degree9": degree9,
        "inactive_parameters": inactive,
        "final_expressions": final_expressions,
    }


def _z8_one_substitution() -> tuple[GF2BooleanPolynomial, ...]:
    """Restrict the compact 23-parameter chart to z8=1."""

    position = {parameter: index for index, parameter in enumerate(RESIDUAL_PARAMETERS)}
    return tuple(
        GF2_BOOLEAN_ONE
        if parameter == RESIDUAL_PARAMETER
        else frozenset((1 << position[parameter],))
        for parameter in range(FINAL_PARAMETER_COUNT)
    )


def _substitute_expressions(
    expressions: tuple[GF2BooleanPolynomial, ...],
    substitution: tuple[GF2BooleanPolynomial, ...],
) -> tuple[GF2BooleanPolynomial, ...]:
    return tuple(
        gf2_boolean_substitute(expression, substitution) for expression in expressions
    )


def _qpa_sample(
    *,
    minimal,
    slots,
    tail_expressions,
    module_name: str,
    forward_arrow_scalars: tuple[int, int],
    assignment: int,
) -> dict[str, object]:
    tail_bits = sum(
        gf2_boolean_evaluate(expression, assignment) << slot_index
        for slot_index, expression in enumerate(tail_expressions)
    )
    quotient = gf2_multi_filtered_bipartite_qpa_quotient(
        minimal,
        slots,
        tail_bits,
        fixture.ARROWS,
    )
    module = quotient.module_from_integer_matrices(
        [1, 1],
        [
            ("x0", [[forward_arrow_scalars[0]]]),
            ("x1", [[forward_arrow_scalars[1]]]),
            ("y0", [[0]]),
            ("y1", [[0]]),
            ("y2", [[0]]),
            ("y3", [[0]]),
        ],
    )
    omega1 = module.projective_cover().kernel()
    omega2 = omega1.projective_cover().kernel()
    omega3 = omega2.projective_cover().kernel()
    pair2 = recurrence.composition_pairing_rank(module, omega2)
    pair3 = recurrence.composition_pairing_rank(module, omega3)
    return {
        "module": module_name,
        "assignment": assignment,
        "tail_bits": tail_bits,
        "quotient_dimension": int(quotient.dimension()),
        "omega1_dimension_vector": [int(value) for value in omega1.dimension_vector],
        "omega2_dimension_vector": [int(value) for value in omega2.dimension_vector],
        "omega3_dimension_vector": [int(value) for value in omega3.dimension_vector],
        "omega2_hom_dimensions_and_pairing_rank": list(pair2),
        "omega3_hom_dimensions_and_pairing_rank": list(pair3),
    }


def _coordinate_rank_reductions(
    arrows,
    scalars: tuple[int, int],
) -> dict[str, object]:
    if scalars == (1, 0):
        normalized = arrows[(0, 0)]
        kernel_forward = (arrows[(0, 1)],)
    elif scalars == (0, 1):
        normalized = arrows[(0, 1)]
        kernel_forward = (arrows[(0, 0)],)
    elif scalars == (1, 1):
        normalized = arrows[(0, 0)]
        kernel_forward = (
            recurrence.matrix_add(
                arrows[(0, 0)],
                arrows[(0, 1)],
            ),
        )
    else:
        raise ValueError("only nonzero GF(2) coordinates are supported")
    blocks = gf2_boolean_coordinate_rank_blocks(
        normalized_forward_arrow=normalized,
        kernel_forward_arrows=kernel_forward,
        backward_arrows=tuple(arrows[(1, index)] for index in range(4)),
    )
    return {
        name: gf2_boolean_unit_reduce(getattr(blocks, name)) for name in ("C", "D", "T")
    }


def _coordinate_omega2(
    *,
    chart,
    minimal,
    scalars: tuple[int, int],
    parameter_labels: tuple[int, ...],
    substitution: tuple[GF2BooleanPolynomial, ...] | None = None,
    coordinate: dict[str, object] | None = None,
) -> dict[str, object]:
    if coordinate is None:
        coordinate = recurrence.coordinate_projective_presentation(
            chart,
            minimal=minimal,
            forward_arrow_scalars=scalars,
        )
    raw_arrows = coordinate["omega2_arrows"]
    arrows = (
        {
            key: recurrence.matrix_substitute(matrix, substitution)
            for key, matrix in raw_arrows.items()
        }
        if substitution is not None
        else raw_arrows
    )
    reductions = _coordinate_rank_reductions(
        arrows,
        scalars,
    )
    radical_matrices = {
        0: [row for index in range(4) for row in arrows[(1, index)]],
        1: [row for index in range(2) for row in arrows[(0, index)]],
    }
    radical_reductions = {
        endpoint: gf2_boolean_unit_reduce(matrix)
        for endpoint, matrix in radical_matrices.items()
    }
    constant_top = all(
        not reduction.residual_rows for reduction in radical_reductions.values()
    )
    top = None
    if constant_top:
        _generators, top = recurrence.constant_module_top(arrows)
    return {
        "coordinate": coordinate,
        "arrows": arrows,
        "reductions": reductions,
        "summary": {
            "dimension_vector": [
                *coordinate["audit"]["kernel_dimension_vector"],
            ],
            "pairing_rank_distribution": (
                recurrence.pairing_distribution(
                    reductions,
                    len(parameter_labels),
                )
            ),
            "rank_blocks": {
                name: recurrence.reduction_record(
                    reduction,
                    parameter_labels,
                )
                for name, reduction in reductions.items()
            },
            "top": (
                top
                if top is not None
                else {
                    "constant_unit_basis_over_complete_stratum": False,
                    "radical_rank_blocks": {
                        str(endpoint): recurrence.reduction_record(
                            reduction,
                            parameter_labels,
                        )
                        for endpoint, reduction in (radical_reductions.items())
                    },
                }
            ),
        },
    }


F_ONE_ORIGINAL_PARAMETERS = tuple(
    parameter for parameter in RESIDUAL_PARAMETERS if parameter != 0
)


def _f_one_substitution() -> tuple[GF2BooleanPolynomial, ...]:
    """Solve f=z0+z9+z15*z19+z18*z22=1 for z0."""

    new_position = {
        parameter: position
        for position, parameter in enumerate(F_ONE_ORIGINAL_PARAMETERS)
    }

    def variable(parameter: int) -> int:
        return 1 << new_position[parameter]

    solved_z0 = frozenset(
        (
            0,
            variable(9),
            variable(15) | variable(19),
            variable(18) | variable(22),
        )
    )
    return tuple(
        solved_z0 if parameter == 0 else frozenset((variable(parameter),))
        for parameter in RESIDUAL_PARAMETERS
    )


def _coordinate_depth3_on_f_one(
    *,
    chart,
    module: dict[str, object],
    scalars: tuple[int, int],
) -> dict[str, object]:
    substitution = _f_one_substitution()
    omega2 = {
        key: recurrence.matrix_substitute(matrix, substitution)
        for key, matrix in module["arrows"].items()
    }
    generators, top = recurrence.constant_module_top(omega2)
    full_substitution = tuple(
        gf2_boolean_substitute(expression, substitution)
        for expression in _z8_one_substitution()
    )
    omega3, cover = recurrence.module_projective_cover_kernel(
        chart=chart,
        module_arrows=omega2,
        generators=generators,
        algebra_substitution=full_substitution,
    )
    reductions = _coordinate_rank_reductions(
        omega3,
        scalars,
    )
    return {
        "equation": ("f=z0+z9+z15*z19+z18*z22=1"),
        "parameter_count": len(F_ONE_ORIGINAL_PARAMETERS),
        "tail_count": 1 << len(F_ONE_ORIGINAL_PARAMETERS),
        "omega2_top": top,
        "omega2_projective_cover": cover,
        "omega3": {
            "dimension_vector": cover["kernel_dimension_vector"],
            "rank_blocks": {
                name: recurrence.reduction_record(
                    reduction,
                    F_ONE_ORIGINAL_PARAMETERS,
                )
                for name, reduction in reductions.items()
            },
            "pairing_rank_distribution": (
                recurrence.pairing_distribution(
                    reductions,
                    len(F_ONE_ORIGINAL_PARAMETERS),
                )
            ),
        },
    }


def _depth3_record(
    *,
    chart,
    omega2,
    scalars: tuple[int, int],
    algebra_substitution: tuple[GF2BooleanPolynomial, ...],
    parameter_labels: tuple[int, ...],
) -> dict[str, object]:
    generators, top = recurrence.constant_module_top(omega2)
    omega3, cover = recurrence.module_projective_cover_kernel(
        chart=chart,
        module_arrows=omega2,
        generators=generators,
        algebra_substitution=algebra_substitution,
    )
    reductions = _coordinate_rank_reductions(omega3, scalars)
    return {
        "omega2_top": top,
        "omega2_projective_cover": cover,
        "omega3": {
            "dimension_vector": cover["kernel_dimension_vector"],
            "rank_blocks": {
                name: recurrence.reduction_record(
                    reduction,
                    parameter_labels,
                )
                for name, reduction in reductions.items()
            },
            "pairing_rank_distribution": (
                recurrence.pairing_distribution(
                    reductions,
                    len(parameter_labels),
                )
            ),
        },
    }


def produce_record() -> dict[str, object]:
    """Run the exact chart, module, and QPA calculations."""

    started = time.perf_counter()
    compact = _compact_final_chart()
    minimal = compact["minimal"]
    slots = compact["slots"]
    final_expressions = compact["final_expressions"]

    print("orbit 3: complete 23-parameter symbolic quotient", flush=True)
    chart = gf2_boolean_filtered_quotient_chart(
        arrow_counts=fixture.ARROWS,
        minimal_relations=minimal,
        slots=slots,
        tail_expressions=final_expressions,
        max_degree=9,
    )
    presentations = {
        name: recurrence.coordinate_projective_presentation(
            chart,
            minimal=minimal,
            forward_arrow_scalars=scalars,
        )
        for name, scalars in MODULES.items()
    }
    full_mx1 = _coordinate_omega2(
        chart=chart,
        minimal=minimal,
        scalars=MODULES["M_x1"],
        parameter_labels=FINAL_PARAMETERS,
        coordinate=presentations["M_x1"],
    )

    z8_one = _z8_one_substitution()
    coordinate_modules = {
        name: _coordinate_omega2(
            chart=chart,
            minimal=minimal,
            scalars=scalars,
            parameter_labels=RESIDUAL_PARAMETERS,
            substitution=z8_one,
            coordinate=presentations[name],
        )
        for name, scalars in MODULES.items()
    }
    print("orbit 3: z8=1 coordinate Omega2 detectors", flush=True)
    for name, module in coordinate_modules.items():
        print(
            name,
            module["summary"]["pairing_rank_distribution"],
            flush=True,
        )

    print("orbit 3: f=1 actual coordinate Omega3 detectors", flush=True)
    f_one_depth3 = {
        name: _coordinate_depth3_on_f_one(
            chart=chart,
            module=coordinate_modules[name],
            scalars=MODULES[name],
        )
        for name in ("M_x0", "M_x0_plus_x1")
    }
    mx1_depth3 = _depth3_record(
        chart=chart,
        omega2=coordinate_modules["M_x1"]["arrows"],
        scalars=MODULES["M_x1"],
        algebra_substitution=z8_one,
        parameter_labels=RESIDUAL_PARAMETERS,
    )

    print("orbit 3: representative QPA oracle fibers", flush=True)
    qpa = [
        _qpa_sample(
            minimal=minimal,
            slots=slots,
            tail_expressions=final_expressions,
            module_name=module_name,
            forward_arrow_scalars=scalars,
            assignment=assignment,
        )
        for module_name, scalars, assignment in (
            ("M_x1", MODULES["M_x1"], 0),
            ("M_x1", MODULES["M_x1"], 1 << 8),
            ("M_x0", MODULES["M_x0"], 1 << 8),
            ("M_x0", MODULES["M_x0"], (1 << 8) | 1),
            (
                "M_x0",
                MODULES["M_x0"],
                (1 << 8) | 1 | (1 << 11),
            ),
            (
                "M_x0_plus_x1",
                MODULES["M_x0_plus_x1"],
                (1 << 8) | 1,
            ),
        )
    ]

    first = compact["first"]
    output = {
        "schema": "p9666-orbit3-coordinate-recurrence-v1",
        "status": "verified-computationally",
        "source": fixture.source_block(),
        "software": _software(),
        "work_limits": {
            "maximum_active_dimension": LIMITS.maximum_active_dimension,
            "maximum_active_assignments": (LIMITS.maximum_active_assignments),
            "maximum_graph_projection_trials": (LIMITS.maximum_graph_projection_trials),
            "completion_policy": (
                "limits raise; no incomplete result is treated as closure"
            ),
        },
        "compact_flat_chart": {
            "linear_stages": [stage.to_dict() for stage in first.linear_stages],
            "nonlinear_stage": first.nonlinear_stage.to_dict(),
            "nonlinear_core": first.core.to_dict(include_states=False),
            "first_graph": {
                "input_coordinates": list(
                    compact["family"].active_graph.input_coordinates
                ),
                "maximum_anf_degree": (
                    compact["family"].active_graph.maximum_anf_degree
                ),
                "projection_trials": (compact["family"].active_graph.projection_trials),
                "output_parameter_count": (compact["family"].parameter_count),
            },
            "degree8": compact["degree8"].to_dict(include_assignments=False),
            "inactive_initial_parameters": list(compact["inactive_parameters"]),
            "second_graph": {
                "input_coordinates": list(compact["higher_graph"].input_coordinates),
                "maximum_anf_degree": (compact["higher_graph"].maximum_anf_degree),
                "projection_trials": (compact["higher_graph"].projection_trials),
            },
            "degree9": compact["degree9"].to_dict(include_assignments=False),
            "final_parameter_count": FINAL_PARAMETER_COUNT,
            "flat_tail_count": 1 << FINAL_PARAMETER_COUNT,
        },
        "quotient": {
            "dimension": len(chart.basis),
            "relation_echelon_audit": chart.audit.to_dict(),
        },
        "full_chart_M_x1_omega2": full_mx1["summary"],
        "z8_one_coordinate_module_omega2": {
            name: module["summary"] for name, module in coordinate_modules.items()
        },
        "z8_one_M_x1_depth3": mx1_depth3,
        "z8_one_f_one_coordinate_module_depth3": f_one_depth3,
        "recurrence_cover": {
            "total_tail_count": 1 << FINAL_PARAMETER_COUNT,
            "covered_tail_count": 1 << FINAL_PARAMETER_COUNT,
            "strata": [
                {
                    "equations": ["z8=0"],
                    "tail_count": 1 << 22,
                    "module": "M_x1",
                    "syzygy_depth": 2,
                    "pairing_rank": 1,
                },
                {
                    "equations": [
                        "z8=1",
                        "f=z0+z9+z15*z19+z18*z22=0",
                    ],
                    "tail_count": 1 << 21,
                    "module": "M_x0",
                    "syzygy_depth": 2,
                    "pairing_rank": 1,
                },
                {
                    "equations": [
                        "z8=1",
                        "f=z0+z9+z15*z19+z18*z22=1",
                    ],
                    "tail_count": 1 << 21,
                    "module": "M_x0",
                    "syzygy_depth": 3,
                    "pairing_rank": 1,
                    "independent_detector": {
                        "module": "M_x0_plus_x1",
                        "syzygy_depth": 3,
                        "pairing_rank": 1,
                    },
                },
            ],
        },
        "qpa_oracle_samples": qpa,
        "verification_seconds": time.perf_counter() - started,
    }
    _assert_output(output)
    return output


def _block_signature(record: dict[str, object]) -> tuple[int, list]:
    return (
        record["unit_rank"],
        record["residual_rows_in_original_chart_labels"],
    )


def _residual_labels(record: dict[str, object]) -> list[str]:
    return [
        polynomial
        for row in record["residual_rows_in_original_chart_labels"]
        for polynomial in row["entries"].values()
    ]


def _assert_output(output: dict[str, object]) -> None:
    """Fail loudly if any load-bearing exact result changes."""

    if (
        output["source"]["homogeneous_orbit_index"] != 3
        or output["source"]["tail_slot_count"] != 49
        or output["compact_flat_chart"]["final_parameter_count"] != 23
        or output["compact_flat_chart"]["flat_tail_count"] != 1 << 23
        or output["quotient"]["dimension"] != 36
        or output["quotient"]["relation_echelon_audit"] != EXPECTED_RELATION_AUDIT
        or output["compact_flat_chart"]["degree9"]["degree"] != 9
        or output["compact_flat_chart"]["degree9"]["flat_full_assignment_count"]
        != 1 << 23
    ):
        raise RuntimeError("the orbit-3 fixture or flat chart changed")

    full = output["full_chart_M_x1_omega2"]
    full_blocks = full["rank_blocks"]
    if (
        full["dimension_vector"] != [10, 11]
        or full["pairing_rank_distribution"] != {"0": 1 << 22, "1": 1 << 22}
        or _block_signature(full_blocks["C"]) != (8, [])
        or full_blocks["D"]["unit_rank"] != 9
        or _residual_labels(full_blocks["D"]) != ["z8"]
        or _block_signature(full_blocks["T"]) != (18, [])
    ):
        raise RuntimeError("the z8 Claim-60 screen changed")

    omega2 = output["z8_one_coordinate_module_omega2"]
    f_label = "z0+z9+z15*z19+z18*z22"
    x0_blocks = omega2["M_x0"]["rank_blocks"]
    if (
        omega2["M_x0"]["dimension_vector"] != [18, 20]
        or omega2["M_x0"]["pairing_rank_distribution"] != {"0": 1 << 21, "1": 1 << 21}
        or x0_blocks["C"]["unit_rank"] != 15
        or _residual_labels(x0_blocks["C"]) != [f_label]
        or _block_signature(x0_blocks["D"]) != (17, [])
        or _block_signature(x0_blocks["T"]) != (33, [])
        or omega2["M_x1"]["dimension_vector"] != [10, 11]
        or omega2["M_x1"]["pairing_rank_distribution"] != {"0": 1 << 22}
        or omega2["M_x0_plus_x1"]["dimension_vector"] != [2, 2]
        or omega2["M_x0_plus_x1"]["pairing_rank_distribution"] != {"0": 1 << 22}
    ):
        raise RuntimeError("the z8=1 Omega2 coordinate screen changed")

    f_one = output["z8_one_f_one_coordinate_module_depth3"]
    f_one_x0_blocks = f_one["M_x0"]["omega3"]["rank_blocks"]
    f_one_sum_blocks = f_one["M_x0_plus_x1"]["omega3"]["rank_blocks"]
    if (
        f_one["M_x0"]["omega2_top"]["dimension_vector"] != [3, 2]
        or f_one["M_x0"]["omega3"]["dimension_vector"] != [24, 27]
        or f_one["M_x0"]["omega3"]["pairing_rank_distribution"] != {"1": 1 << 21}
        or _block_signature(f_one_x0_blocks["C"]) != (20, [])
        or f_one_x0_blocks["D"]["unit_rank"] != 21
        or _residual_labels(f_one_x0_blocks["D"]) != ["z11"]
        or f_one_x0_blocks["T"]["unit_rank"] != 42
        or _residual_labels(f_one_x0_blocks["T"]) != ["z11"]
        or f_one["M_x0_plus_x1"]["omega2_top"]["dimension_vector"] != [2, 0]
        or f_one["M_x0_plus_x1"]["omega3"]["dimension_vector"] != [14, 16]
        or f_one["M_x0_plus_x1"]["omega3"]["pairing_rank_distribution"]
        != {"1": 1 << 21}
        or _block_signature(f_one_sum_blocks["C"]) != (12, [])
        or _block_signature(f_one_sum_blocks["D"]) != (13, [])
        or _block_signature(f_one_sum_blocks["T"]) != (26, [])
    ):
        raise RuntimeError("the f=1 Omega3 recurrence changed")

    if (
        output["z8_one_M_x1_depth3"]["omega2_top"]["dimension_vector"] != [3, 1]
        or output["z8_one_M_x1_depth3"]["omega3"]["dimension_vector"] != [23, 26]
        or output["z8_one_M_x1_depth3"]["omega3"]["pairing_rank_distribution"]
        != {"0": 3 << 20, "1": 1 << 20}
    ):
        raise RuntimeError("the M_x1 depth-three audit changed")

    samples = {
        (row["module"], row["assignment"]): row for row in output["qpa_oracle_samples"]
    }
    if any(row["quotient_dimension"] != 36 for row in samples.values()):
        raise RuntimeError("a QPA oracle quotient changed dimension")
    if (
        samples[("M_x1", 0)]["omega2_dimension_vector"] != [10, 11]
        or samples[("M_x1", 0)]["omega2_hom_dimensions_and_pairing_rank"] != [2, 2, 1]
        or samples[("M_x1", 1 << 8)]["omega3_dimension_vector"] != [23, 26]
        or samples[("M_x1", 1 << 8)]["omega3_hom_dimensions_and_pairing_rank"]
        != [4, 5, 1]
        or samples[("M_x0", 1 << 8)]["omega2_dimension_vector"] != [18, 20]
        or samples[("M_x0", 1 << 8)]["omega2_hom_dimensions_and_pairing_rank"]
        != [3, 3, 1]
    ):
        raise RuntimeError("a depth-two QPA recurrence sample failed")
    for assignment in (
        (1 << 8) | 1,
        (1 << 8) | 1 | (1 << 11),
    ):
        sample = samples[("M_x0", assignment)]
        if (
            sample["omega3_dimension_vector"] != [24, 27]
            or sample["omega3_hom_dimensions_and_pairing_rank"][2] != 1
        ):
            raise RuntimeError("an M_x0 depth-three QPA sample failed")
    sample = samples[("M_x0_plus_x1", (1 << 8) | 1)]
    if (
        sample["omega3_dimension_vector"] != [14, 16]
        or sample["omega3_hom_dimensions_and_pairing_rank"][2] != 1
    ):
        raise RuntimeError("the sum-module QPA sample failed")
    cover = output["recurrence_cover"]
    if cover["covered_tail_count"] != cover["total_tail_count"]:
        raise RuntimeError("the three recurrence strata do not cover the chart")


def verify(output_dir: Path) -> Path:
    """Write and return the exact machine-readable certificate."""

    output = produce_record()
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "certificate.json"
    target.write_text(json.dumps(output, indent=2, sort_keys=True) + "\n")
    return target


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
    )
    args = parser.parse_args()
    target = verify(args.output_dir)
    record = json.loads(target.read_text())
    print(
        {
            "certificate": str(target),
            "covered_tail_count": record["recurrence_cover"]["covered_tail_count"],
            "verification_seconds": record["verification_seconds"],
        }
    )


if __name__ == "__main__":
    main()
