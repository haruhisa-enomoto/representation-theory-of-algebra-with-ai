#!/usr/bin/env python3
"""Certify a three-stratum depth-two recurrence cover of P9666 orbit 9."""

from __future__ import annotations

import argparse
from importlib import metadata
import json
from pathlib import Path
import platform
import sys
import time
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
DEFAULT_OUTPUT_DIR = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "p9666-orbit9-stratified-recurrence"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_campaign.known import (  # noqa: E402
    P9666_ORBIT9_HOMOGENEOUS_SIGNATURE,
)
from lib.cartan_rank_two.filtered_tail_charts import (  # noqa: E402
    GF2FlatChartWorkLimits,
    gf2_first_nonlinear_flat_chart,
)
from lib.cartan_rank_two.filtered_tail_rank import (  # noqa: E402
    gf2_same_parity_tail_slots,
)
from lib.cartan_rank_two.flags import (  # noqa: E402
    gf2_minimal_bipartite_relation_layers,
)
from lib.cartan_rank_two.gf2 import gf2_canonical_basis  # noqa: E402
from lib.cartan_rank_two.qpa import (  # noqa: E402
    gf2_multi_filtered_bipartite_qpa_quotient,
)
from lib.cartan_rank_two.symbolic_recurrence import (  # noqa: E402
    GF2BooleanMatrix,
    GF2BooleanTailChart,
    GF2BooleanUnitReduction,
    GF2_BOOLEAN_ONE,
    GF2_BOOLEAN_ZERO,
    gf2_boolean_add,
    gf2_boolean_brick_constant_split_atlas,
    gf2_boolean_constant_top_generators,
    gf2_boolean_coordinate_module_omega2_presentation,
    gf2_boolean_coordinate_rank_blocks,
    gf2_boolean_cyclic_module_projective_cover,
    gf2_boolean_evaluate,
    gf2_boolean_filtered_flat_rank_locus,
    gf2_boolean_filtered_quotient_chart,
    gf2_boolean_module_projective_cover,
    gf2_boolean_multiply,
    gf2_boolean_restrict_tail_chart,
    gf2_boolean_substitute,
    gf2_boolean_tail_graph_chart,
    gf2_boolean_unit_reduce,
)


ARROWS = (2, 4)
LAYERS = (
    (2, 4),
    (3, 4),
    (3, 2),
    (2, 2),
    (2, 2),
    (2, 2),
    (2, 1),
    (0, 1),
)
MINIMAL_RELATION_COUNTS = (
    (0, 0),
    (5, 4),
    (0, 1),
    (0, 0),
    (0, 0),
    (0, 0),
    (0, 1),
    (1, 0),
    (0, 0),
)
TAIL_SLOT_HISTOGRAM = {4: 18, 5: 2, 6: 18, 7: 1, 8: 4}
WORK_LIMITS = GF2FlatChartWorkLimits(
    maximum_active_dimension=22,
    maximum_active_assignments=1 << 22,
    maximum_graph_projection_trials=500_000,
)
P = frozenset((8, 128, 256, 278528, 2228224))
Q = frozenset((4, 64))
BRICK_DIMENSIONS = (2, 2)
BRICK_ARROWS = {
    (0, 0): ((1, 0), (0, 0)),
    (0, 1): ((0, 0), (0, 1)),
    (1, 0): ((0, 0), (0, 0)),
    (1, 1): ((0, 0), (0, 0)),
    (1, 2): ((0, 1), (0, 0)),
    (1, 3): ((0, 0), (0, 0)),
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


def _bit(value: Any) -> int:
    representative = value.representative
    if representative not in (0, 1):
        raise RuntimeError(f"unexpected GF(2) scalar {value!r}")
    return int(representative)


def _matrices(value: Any) -> list[list[list[int]]]:
    return [[[_bit(entry) for entry in row] for row in matrix] for matrix in value]


def _composition_pairing_rank(
    module: Any,
    target: Any,
) -> tuple[int, int, int]:
    forward = module.hom_basis_to(target)
    backward = target.hom_basis_to(module)
    if forward is None or backward is None:
        raise RuntimeError("QPA rejected a Hom calculation")
    identity = _matrices(module.identity().vertex_matrices)
    zero = _matrices(module.identity().zero().vertex_matrices)
    rows = []
    for embedding in forward:
        encoded = 0
        for index, retraction in enumerate(backward):
            composition = _matrices(
                embedding.compose(retraction).vertex_matrices
            )
            if composition == zero:
                scalar = 0
            elif composition == identity:
                scalar = 1
            else:
                raise RuntimeError("a QPA composition is nonscalar")
            encoded |= scalar << index
        rows.append(encoded)
    return len(forward), len(backward), len(gf2_canonical_basis(rows))


def _constant_matrix(rows) -> GF2BooleanMatrix:
    return [
        [GF2_BOOLEAN_ONE if entry else GF2_BOOLEAN_ZERO for entry in row]
        for row in rows
    ]


def _variable(index: int):
    return frozenset((1 << index,))


def _flat_chart():
    minimal = gf2_minimal_bipartite_relation_layers(
        P9666_ORBIT9_HOMOGENEOUS_SIGNATURE,
        ARROWS,
    )
    slots = gf2_same_parity_tail_slots(
        P9666_ORBIT9_HOMOGENEOUS_SIGNATURE,
        minimal,
        ARROWS,
    )
    histogram = {
        degree: sum(slot.target_degree == degree for slot in slots)
        for degree in range(4, 9)
    }
    if (
        tuple((len(left), len(right)) for left, right in minimal)
        != MINIMAL_RELATION_COUNTS
        or len(slots) != 43
        or histogram != TAIL_SLOT_HISTOGRAM
    ):
        raise RuntimeError("the orbit-9 literal fixture changed")
    first = gf2_first_nonlinear_flat_chart(
        arrows=ARROWS,
        quotient_layers=LAYERS,
        minimal_relations=minimal,
        slots=slots,
        first_degree=4,
        last_degree=7,
        limits=WORK_LIMITS,
    )
    if first is None or first.nonlinear_degree != 7:
        raise RuntimeError("orbit 9 lost its degree-seven nonlinear core")
    family = gf2_boolean_tail_graph_chart(
        slots=slots,
        active_tail_basis=first.core.active_tail_basis,
        inactive_tail_basis=first.core.inactive_tail_basis,
        flat_active_states=first.core.flat_active_states,
        graph_input_dimension=8,
        free_target_degrees=(8,),
        limits=WORK_LIMITS,
    )
    chart = GF2BooleanTailChart(
        tail_expressions=family.tail_expressions,
        parameter_count=family.parameter_count,
    )
    higher_loci = []
    for degree in (8, 9):
        locus = gf2_boolean_filtered_flat_rank_locus(
            arrow_counts=ARROWS,
            minimal_relations=minimal,
            slots=slots,
            tail_expressions=chart.tail_expressions,
            parameter_count=chart.parameter_count,
            degree=degree,
            expected_quotient_dimension=36,
            limits=WORK_LIMITS,
        )
        higher_loci.append(locus)
        restricted = gf2_boolean_restrict_tail_chart(
            chart,
            locus,
            maximum_projection_trials=(
                WORK_LIMITS.maximum_graph_projection_trials
            ),
        )
        if restricted is None:
            raise RuntimeError("orbit 9 has no complete flat tail")
        chart = restricted
    if chart.parameter_count != 22:
        raise RuntimeError("the orbit-9 final flat chart changed")
    return minimal, slots, first, family, higher_loci, chart


def _single_residual(reduction: GF2BooleanUnitReduction):
    entries = [
        polynomial
        for row in reduction.residual_rows
        for _column, polynomial in row
    ]
    if len(reduction.residual_rows) != 1 or len(entries) != 1:
        raise RuntimeError("a declared scalar residual block changed")
    return entries[0]


def _coordinate_recurrences(quotient, minimal) -> dict[str, object]:
    x1_presentation = gf2_boolean_coordinate_module_omega2_presentation(
        chart=quotient,
        minimal_relations=minimal,
        forward_arrow_scalars=(0, 1),
        backward_arrow_scalars=(0, 0, 0, 0),
    )
    x1_blocks = gf2_boolean_coordinate_rank_blocks(
        normalized_forward_arrow=x1_presentation.omega2_arrow_matrices[
            (0, 1)
        ],
        kernel_forward_arrows=(
            x1_presentation.omega2_arrow_matrices[(0, 0)],
        ),
        backward_arrows=tuple(
            x1_presentation.omega2_arrow_matrices[(1, arrow)]
            for arrow in range(4)
        ),
    )
    x1_reductions = {
        name: gf2_boolean_unit_reduce(getattr(x1_blocks, name))
        for name in ("C", "D", "T")
    }
    if (
        x1_presentation.audit.omega1_dimension_vector != (7, 8)
        or x1_presentation.audit.kernel_dimension_vector != (10, 11)
        or tuple(
            x1_reductions[name].unit_rank for name in ("C", "D", "T")
        )
        != (8, 9, 18)
        or x1_reductions["C"].residual_rows
        or _single_residual(x1_reductions["D"]) != P
        or x1_reductions["T"].residual_rows
    ):
        raise RuntimeError("the orbit-9 M_x1 rank formula changed")

    x0_arrows = {
        (0, 0): [[GF2_BOOLEAN_ONE]],
        (0, 1): [[GF2_BOOLEAN_ZERO]],
        **{
            (1, arrow): [[GF2_BOOLEAN_ZERO]]
            for arrow in range(ARROWS[1])
        },
    }
    x0_first = gf2_boolean_cyclic_module_projective_cover(
        chart=quotient,
        module_dimensions=(1, 1),
        module_arrows=x0_arrows,
        generator_vertex=0,
        generator_row=(1,),
    )
    x0_top = gf2_boolean_constant_top_generators(
        arrow_counts=ARROWS,
        module_dimensions=x0_first.audit.kernel_dimension_vector,
        module_arrows=x0_first.omega1_arrow_matrices,
    )
    x0_second = gf2_boolean_module_projective_cover(
        chart=quotient,
        module_dimensions=x0_first.audit.kernel_dimension_vector,
        module_arrows=x0_first.omega1_arrow_matrices,
        generators_by_vertex={
            vertex: x0_top.generator_rows_by_vertex[vertex]
            for vertex in (0, 1)
        },
    )
    x0_blocks = gf2_boolean_coordinate_rank_blocks(
        normalized_forward_arrow=x0_second.kernel_arrow_matrices[(0, 0)],
        kernel_forward_arrows=(
            x0_second.kernel_arrow_matrices[(0, 1)],
        ),
        backward_arrows=tuple(
            x0_second.kernel_arrow_matrices[(1, arrow)]
            for arrow in range(4)
        ),
    )
    x0_reductions = {
        name: gf2_boolean_unit_reduce(getattr(x0_blocks, name))
        for name in ("C", "D", "T")
    }
    if (
        x0_first.audit.kernel_dimension_vector != (7, 8)
        or x0_top.top_dimension_vector != (2, 1)
        or x0_second.audit.kernel_dimension_vector != (18, 20)
        or tuple(
            x0_reductions[name].unit_rank for name in ("C", "D", "T")
        )
        != (15, 16, 33)
        or _single_residual(x0_reductions["C"]) != P
        or _single_residual(x0_reductions["D"]) != Q
        or x0_reductions["T"].residual_rows
    ):
        raise RuntimeError("the orbit-9 M_x0 rank formula changed")
    return {
        "stratifying_polynomials": {
            "p": sorted(P),
            "p_anf": "z3+z7+z8+z14*z18+z17*z21",
            "q": sorted(Q),
            "q_anf": "z2+z6",
        },
        "M_x1": {
            "presentation": x1_presentation.audit.to_dict(),
            "rank_blocks": {
                name: {
                    "unit_rank": reduction.unit_rank,
                    "residual_rows": reduction.serialized_rows(),
                }
                for name, reduction in x1_reductions.items()
            },
            "pairing_rank_formula": "1-p",
            "recurrence_stratum": "p=0",
            "covered_flat_tail_count": 1 << 21,
        },
        "M_x0": {
            "first_projective_cover": x0_first.audit.to_dict(),
            "omega1_top": x0_top.to_dict(),
            "second_projective_cover": x0_second.audit.to_dict(),
            "rank_blocks": {
                name: {
                    "unit_rank": reduction.unit_rank,
                    "residual_rows": reduction.serialized_rows(),
                }
                for name, reduction in x0_reductions.items()
            },
            "pairing_rank_formula": "2-p-q",
            "recurrence_stratum": "p=1,q=0",
            "covered_flat_tail_count": 1 << 20,
        },
    }


def _final_stratum_substitution():
    remaining = tuple(index for index in range(22) if index not in (2, 3))
    new_index = {old: new for new, old in enumerate(remaining)}
    substitution = [
        _variable(new_index[old]) if old in new_index else GF2_BOOLEAN_ZERO
        for old in range(22)
    ]
    substitution[2] = gf2_boolean_add(
        GF2_BOOLEAN_ONE,
        substitution[6],
    )
    substitution[3] = GF2_BOOLEAN_ONE
    for term in (
        substitution[7],
        substitution[8],
        gf2_boolean_multiply(substitution[14], substitution[18]),
        gf2_boolean_multiply(substitution[17], substitution[21]),
    ):
        substitution[3] = gf2_boolean_add(substitution[3], term)
    result = tuple(substitution)
    if (
        gf2_boolean_substitute(P, result) != GF2_BOOLEAN_ONE
        or gf2_boolean_substitute(Q, result) != GF2_BOOLEAN_ONE
    ):
        raise RuntimeError("the orbit-9 p=q=1 substitution changed")
    return result


def _brick_recurrence(
    *,
    chart,
    minimal,
    slots,
) -> dict[str, object]:
    substitution = _final_stratum_substitution()
    restricted_tail_chart = GF2BooleanTailChart(
        tail_expressions=tuple(
            gf2_boolean_substitute(expression, substitution)
            for expression in chart.tail_expressions
        ),
        parameter_count=20,
    )
    restricted_quotient = gf2_boolean_filtered_quotient_chart(
        arrow_counts=ARROWS,
        minimal_relations=minimal,
        slots=slots,
        tail_expressions=restricted_tail_chart.tail_expressions,
        max_degree=9,
    )
    if (
        len(restricted_quotient.basis) != 36
        or not restricted_quotient.audit.all_dependent_tail_residuals_reduce_to_zero
    ):
        raise RuntimeError("the orbit-9 p=q=1 quotient chart changed")
    module_arrows = {
        key: _constant_matrix(matrix) for key, matrix in BRICK_ARROWS.items()
    }
    module_top = gf2_boolean_constant_top_generators(
        arrow_counts=ARROWS,
        module_dimensions=BRICK_DIMENSIONS,
        module_arrows=module_arrows,
    )
    first = gf2_boolean_module_projective_cover(
        chart=restricted_quotient,
        module_dimensions=BRICK_DIMENSIONS,
        module_arrows=module_arrows,
        generators_by_vertex={
            vertex: module_top.generator_rows_by_vertex[vertex]
            for vertex in (0, 1)
        },
    )
    omega1_top = gf2_boolean_constant_top_generators(
        arrow_counts=ARROWS,
        module_dimensions=first.audit.kernel_dimension_vector,
        module_arrows=first.kernel_arrow_matrices,
    )
    second = gf2_boolean_module_projective_cover(
        chart=restricted_quotient,
        module_dimensions=first.audit.kernel_dimension_vector,
        module_arrows=first.kernel_arrow_matrices,
        generators_by_vertex={
            vertex: omega1_top.generator_rows_by_vertex[vertex]
            for vertex in (0, 1)
        },
    )
    atlas = gf2_boolean_brick_constant_split_atlas(
        arrow_counts=ARROWS,
        parameter_count=20,
        module_dimensions=BRICK_DIMENSIONS,
        module_arrows=module_arrows,
        target_dimensions=second.audit.kernel_dimension_vector,
        target_arrows=second.kernel_arrow_matrices,
    )
    if (
        module_top.top_dimension_vector != (1, 0)
        or first.audit.projective_dimension_vector != (8, 9)
        or first.audit.kernel_dimension_vector != (6, 7)
        or omega1_top.top_dimension_vector != (2, 1)
        or second.audit.projective_dimension_vector != (25, 28)
        or second.audit.kernel_dimension_vector != (19, 21)
        or atlas.active_variables != tuple(range(20))
        or len(atlas.pairs) != 136
        or atlas.covered_full_point_count != 1 << 20
    ):
        raise RuntimeError("the orbit-9 brick splitting atlas changed")
    return {
        "stratum": "p=1,q=1",
        "stratum_parameter_count": 20,
        "stratum_tail_count": 1 << 20,
        "module": {
            "name": "B_9",
            "dimension_vector": list(BRICK_DIMENSIONS),
            "arrow_matrices": {
                f"{'x' if start == 0 else 'y'}{arrow}": [
                    list(row) for row in BRICK_ARROWS[(start, arrow)]
                ]
                for start in (0, 1)
                for arrow in range(ARROWS[start])
            },
            "endomorphism_ring": "GF(2)",
        },
        "module_top": module_top.to_dict(),
        "first_projective_cover": first.audit.to_dict(),
        "omega1_top": omega1_top.to_dict(),
        "second_projective_cover": second.audit.to_dict(),
        "constant_split_atlas": atlas.to_dict(include_pairs=True),
        "recurrence": "B_9 is a direct summand of Omega^2(B_9)",
    }


def _qpa_sample(
    *,
    minimal,
    slots,
    chart,
    assignment: int,
    name: str,
    dimensions: tuple[int, int],
    arrow_matrices: dict[str, tuple[tuple[int, ...], ...]],
    expected_trace: tuple[tuple[int, int], tuple[int, int]],
) -> dict[str, object]:
    tail_bits = sum(
        gf2_boolean_evaluate(expression, assignment) << slot_index
        for slot_index, expression in enumerate(chart.tail_expressions)
    )
    quotient = gf2_multi_filtered_bipartite_qpa_quotient(
        minimal,
        slots,
        tail_bits,
        ARROWS,
    )
    module = quotient.module_from_integer_matrices(
        list(dimensions),
        [
            (arrow, [list(row) for row in matrix])
            for arrow, matrix in arrow_matrices.items()
        ],
    )
    endomorphisms = module.hom_basis_to(module)
    if endomorphisms is None:
        raise RuntimeError("QPA rejected the endomorphism calculation")
    omega1 = module.first_syzygy()
    omega2 = omega1.first_syzygy()
    trace = (
        tuple(map(int, omega1.dimension_vector)),
        tuple(map(int, omega2.dimension_vector)),
    )
    pairing = _composition_pairing_rank(module, omega2)
    direct_summand = bool(module.is_direct_summand_of(omega2))
    if (
        int(quotient.dimension()) != 36
        or len(endomorphisms) != 1
        or trace != expected_trace
        or pairing[2] < 1
        or not direct_summand
    ):
        raise RuntimeError(f"the orbit-9 {name} QPA oracle changed")
    return {
        "module": name,
        "final_assignment": assignment,
        "tail_bits": tail_bits,
        "quotient_dimension": int(quotient.dimension()),
        "endomorphism_dimension": len(endomorphisms),
        "syzygy_dimension_trace": [list(vector) for vector in trace],
        "hom_dimensions_and_pairing_rank": list(pairing),
        "direct_summand": direct_summand,
    }


def _qpa_samples(minimal, slots, chart) -> list[dict[str, object]]:
    one = ((1,),)
    zero_2 = ((0, 0), (0, 0))
    return [
        _qpa_sample(
            minimal=minimal,
            slots=slots,
            chart=chart,
            assignment=0,
            name="M_x1",
            dimensions=(1, 1),
            arrow_matrices={"x1": one},
            expected_trace=((7, 8), (10, 11)),
        ),
        _qpa_sample(
            minimal=minimal,
            slots=slots,
            chart=chart,
            assignment=1 << 3,
            name="M_x0",
            dimensions=(1, 1),
            arrow_matrices={"x0": one},
            expected_trace=((7, 8), (18, 20)),
        ),
        _qpa_sample(
            minimal=minimal,
            slots=slots,
            chart=chart,
            assignment=(1 << 2) | (1 << 3),
            name="B_9",
            dimensions=BRICK_DIMENSIONS,
            arrow_matrices={
                "x0": BRICK_ARROWS[(0, 0)],
                "x1": BRICK_ARROWS[(0, 1)],
                "y0": zero_2,
                "y1": zero_2,
                "y2": BRICK_ARROWS[(1, 2)],
                "y3": zero_2,
            },
            expected_trace=((6, 7), (19, 21)),
        ),
    ]


def _source(minimal, slots) -> dict[str, object]:
    return {
        "profile": "D36-S042-(2,4)-P9666",
        "homogeneous_orbit_index": 9,
        "homogeneous_signature": [
            [list(component) for component in layer]
            for layer in P9666_ORBIT9_HOMOGENEOUS_SIGNATURE
        ],
        "field": "GF(2)",
        "arrows": list(ARROWS),
        "quotient_layer_dimensions": [list(layer) for layer in LAYERS],
        "minimal_relation_counts": [
            [len(layer[0]), len(layer[1])] for layer in minimal
        ],
        "tail_slot_count": len(slots),
        "raw_tail_assignment_count": 1 << len(slots),
        "tail_slot_target_degree_histogram": {
            str(degree): count for degree, count in TAIL_SLOT_HISTOGRAM.items()
        },
        "module_side": "right",
        "path_multiplication": "left-to-right",
    }


def produce_record() -> dict[str, object]:
    """Recompute and return the exact orbit-9 recurrence certificate."""

    started = time.perf_counter()
    print("orbit 9: constructing exact flat chart", flush=True)
    minimal, slots, first, family, higher_loci, chart = _flat_chart()
    quotient = gf2_boolean_filtered_quotient_chart(
        arrow_counts=ARROWS,
        minimal_relations=minimal,
        slots=slots,
        tail_expressions=chart.tail_expressions,
        max_degree=9,
    )
    if (
        len(quotient.basis) != 36
        or not quotient.audit.all_dependent_tail_residuals_reduce_to_zero
    ):
        raise RuntimeError("the orbit-9 symbolic quotient changed")
    print("orbit 9: reducing the two coordinate-module strata", flush=True)
    coordinate = _coordinate_recurrences(quotient, minimal)
    print("orbit 9: covering the residual brick stratum", flush=True)
    brick = _brick_recurrence(
        chart=chart,
        minimal=minimal,
        slots=slots,
    )
    print("orbit 9: checking one QPA oracle in each stratum", flush=True)
    qpa_samples = _qpa_samples(minimal, slots, chart)
    record = {
        "schema": "p9666-orbit9-stratified-omega2-recurrence-v1",
        "status": "verified-computationally",
        "source": _source(minimal, slots),
        "flat_chart": {
            "linear_stages": [stage.to_dict() for stage in first.linear_stages],
            "nonlinear_stage": first.nonlinear_stage.to_dict(),
            "degree7": first.core.to_dict(include_states=False),
            "graph": {
                "ambient_dimension": family.active_graph.ambient_dimension,
                "input_dimension": family.active_graph.input_dimension,
                "input_coordinates": list(family.active_graph.input_coordinates),
                "maximum_anf_degree": family.active_graph.maximum_anf_degree,
                "projection_trials": family.active_graph.projection_trials,
            },
            "higher_flat_rank_loci": [
                locus.to_dict(include_assignments=False)
                for locus in higher_loci
            ],
            "final_parameter_count": chart.parameter_count,
            "flat_tail_count": 1 << chart.parameter_count,
        },
        "quotient": {
            "dimension": len(quotient.basis),
            "relation_echelon_audit": quotient.audit.to_dict(),
        },
        "coordinate_recurrences": coordinate,
        "residual_brick_recurrence": brick,
        "stratified_cover": {
            "strata": [
                {
                    "equations": ["p=0"],
                    "tail_count": 1 << 21,
                    "module": "M_x1",
                    "syzygy_depth": 2,
                },
                {
                    "equations": ["p=1", "q=0"],
                    "tail_count": 1 << 20,
                    "module": "M_x0",
                    "syzygy_depth": 2,
                },
                {
                    "equations": ["p=1", "q=1"],
                    "tail_count": 1 << 20,
                    "module": "B_9",
                    "syzygy_depth": 2,
                },
            ],
            "covered_flat_tail_count": 1 << 22,
        },
        "qpa_oracle_samples": qpa_samples,
        "conclusion": {
            "every_flat_tail_is_recurrence_closed": True,
            "every_flat_algebra_has_infinite_global_dimension": True,
            "homogeneous_orbit_closed": True,
        },
        "software": _software(),
        "work_limits": {
            "maximum_active_dimension": WORK_LIMITS.maximum_active_dimension,
            "maximum_active_assignments": (
                WORK_LIMITS.maximum_active_assignments
            ),
            "maximum_graph_projection_trials": (
                WORK_LIMITS.maximum_graph_projection_trials
            ),
            "limits_are_completion_safe": True,
            "limit_miss_is_not_a_closure": True,
        },
        "verification_program": str(Path(__file__).resolve()),
        "exact_command": (
            "uv run python "
            "experiments/cartan-determinant-counterexample/"
            "p9666-orbit9-stratified-recurrence/verify.py"
        ),
        "verification_seconds": time.perf_counter() - started,
    }
    atlas = record["residual_brick_recurrence"]["constant_split_atlas"]
    stratum_total = sum(
        stratum["tail_count"]
        for stratum in record["stratified_cover"]["strata"]
    )
    if (
        record["flat_chart"]["flat_tail_count"] != 1 << 22
        or stratum_total != 1 << 22
        or atlas["atlas_pair_count"] != len(atlas["pairs"])
        or atlas["covered_full_point_count"] != 1 << 20
        or len(qpa_samples) != 3
        or not record["conclusion"]["homogeneous_orbit_closed"]
    ):
        raise RuntimeError("the orbit-9 certificate changed")
    return record


def verify(output_dir: Path) -> Path:
    """Recompute the certificate and write it to ``output_dir``."""

    output = produce_record()
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "certificate.json"
    path.write_text(
        json.dumps(output, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    atlas = output["residual_brick_recurrence"]["constant_split_atlas"]
    print(
        {
            "output": str(path),
            "flat_tails": output["flat_chart"]["flat_tail_count"],
            "brick_stratum_tails": atlas["covered_full_point_count"],
            "atlas_pairs": atlas["atlas_pair_count"],
            "qpa_samples": len(output["qpa_oracle_samples"]),
            "seconds": output["verification_seconds"],
        },
        flush=True,
    )
    return path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()
    verify(args.output_dir)


if __name__ == "__main__":
    main()
