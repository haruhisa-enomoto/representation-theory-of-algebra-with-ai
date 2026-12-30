#!/usr/bin/env python3
"""Certify the orbit-25 uniform and orbit-26 stratified P9666 recurrences."""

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
    "p9666-orbits25-26-recurrence"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_campaign.known import (  # noqa: E402
    P9666_ORBIT25_HOMOGENEOUS_SIGNATURE,
    P9666_ORBIT26_HOMOGENEOUS_SIGNATURE,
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
    GF2_BOOLEAN_ONE,
    GF2_BOOLEAN_ZERO,
    gf2_boolean_add,
    gf2_boolean_brick_constant_split_atlas,
    gf2_boolean_constant_top_generators,
    gf2_boolean_coordinate_rank_blocks,
    gf2_boolean_cyclic_module_projective_cover,
    gf2_boolean_evaluate,
    gf2_boolean_filtered_flat_rank_locus,
    gf2_boolean_filtered_quotient_chart,
    gf2_boolean_matrix_rank_at,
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
ORBIT_SPECS = {
    25: {
        "signature": P9666_ORBIT25_HOMOGENEOUS_SIGNATURE,
        "final_parameter_count": 21,
    },
    26: {
        "signature": P9666_ORBIT26_HOMOGENEOUS_SIGNATURE,
        "final_parameter_count": 22,
    },
}
ORBIT25_C = frozenset(
    (
        256,
        8200,
        10240,
        16392,
        18432,
        278528,
        286720,
        565248,
        573440,
    )
)
P = frozenset((8, 64, 128, 256, 540672, 2162688))
Q = frozenset((1, 512))
BRICK_DIMENSIONS = (2, 2)
BRICK_ARROWS = {
    (0, 0): ((0, 0), (0, 1)),
    (0, 1): ((1, 0), (0, 0)),
    (1, 0): ((0, 1), (0, 0)),
    (1, 1): ((0, 0), (0, 0)),
    (1, 2): ((0, 0), (0, 0)),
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


def _flat_chart(orbit_index: int):
    spec = ORBIT_SPECS[orbit_index]
    signature = spec["signature"]
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    slots = gf2_same_parity_tail_slots(signature, minimal, ARROWS)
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
        raise RuntimeError(f"the orbit-{orbit_index} literal fixture changed")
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
        raise RuntimeError(
            f"orbit {orbit_index} lost its degree-seven nonlinear core"
        )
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
            raise RuntimeError(
                f"orbit {orbit_index} has no complete flat tail"
            )
        chart = restricted
    if chart.parameter_count != spec["final_parameter_count"]:
        raise RuntimeError(
            f"the orbit-{orbit_index} final flat chart changed"
        )
    return minimal, slots, first, family, higher_loci, chart


def _coordinate_module(quotient, name: str):
    scalars = {"M_x0": (1, 0), "M_x1": (0, 1)}[name]
    module_arrows = {
        (0, arrow): [
            [GF2_BOOLEAN_ONE if scalars[arrow] else GF2_BOOLEAN_ZERO]
        ]
        for arrow in range(ARROWS[0])
    }
    module_arrows.update(
        {
            (1, arrow): [[GF2_BOOLEAN_ZERO]]
            for arrow in range(ARROWS[1])
        }
    )
    first = gf2_boolean_cyclic_module_projective_cover(
        chart=quotient,
        module_dimensions=(1, 1),
        module_arrows=module_arrows,
        generator_vertex=0,
        generator_row=(1,),
    )
    top = gf2_boolean_constant_top_generators(
        arrow_counts=ARROWS,
        module_dimensions=first.audit.kernel_dimension_vector,
        module_arrows=first.omega1_arrow_matrices,
    )
    second = gf2_boolean_module_projective_cover(
        chart=quotient,
        module_dimensions=first.audit.kernel_dimension_vector,
        module_arrows=first.omega1_arrow_matrices,
        generators_by_vertex={
            vertex: top.generator_rows_by_vertex[vertex]
            for vertex in (0, 1)
        },
    )
    normalized = 0 if name == "M_x0" else 1
    blocks = gf2_boolean_coordinate_rank_blocks(
        normalized_forward_arrow=second.kernel_arrow_matrices[
            (0, normalized)
        ],
        kernel_forward_arrows=(
            second.kernel_arrow_matrices[(0, 1 - normalized)],
        ),
        backward_arrows=tuple(
            second.kernel_arrow_matrices[(1, arrow)]
            for arrow in range(ARROWS[1])
        ),
    )
    reductions = {
        block: gf2_boolean_unit_reduce(getattr(blocks, block))
        for block in ("C", "D", "T")
    }
    return {
        "name": name,
        "first": first,
        "top": top,
        "second": second,
        "blocks": blocks,
        "reductions": reductions,
    }


def _residual_entries(reduction):
    return [
        polynomial
        for row in reduction.residual_rows
        for _column, polynomial in row
    ]


def _coordinate_record(data) -> dict[str, object]:
    reductions = data["reductions"]
    return {
        "module": data["name"],
        "first_projective_cover": data["first"].audit.to_dict(),
        "omega1_top": data["top"].to_dict(),
        "second_projective_cover": data["second"].audit.to_dict(),
        "coordinate_rank_blocks": {
            name: {
                "unit_rank": reduction.unit_rank,
                "residual_rank_upper_bound": min(
                    len(reduction.residual_rows),
                    len(reduction.residual_columns),
                ),
                "residual_rows": reduction.serialized_rows(),
                "residual_summary": reduction.summary(),
            }
            for name, reduction in reductions.items()
        },
    }


def _orbit25_recurrence(quotient) -> dict[str, object]:
    data = _coordinate_module(quotient, "M_x1")
    reductions = data["reductions"]
    lower_bound = (
        reductions["T"].unit_rank
        - reductions["C"].unit_rank
        - 1
        - reductions["D"].unit_rank
    )
    sample_ranks = tuple(
        gf2_boolean_matrix_rank_at(data["blocks"].T, assignment)
        - gf2_boolean_matrix_rank_at(data["blocks"].C, assignment)
        - gf2_boolean_matrix_rank_at(data["blocks"].D, assignment)
        for assignment in (0, 1 << 8)
    )
    if (
        data["first"].audit.kernel_dimension_vector != (7, 8)
        or data["top"].top_dimension_vector != (1, 1)
        or data["second"].audit.kernel_dimension_vector != (10, 11)
        or tuple(
            reductions[name].unit_rank for name in ("C", "D", "T")
        )
        != (7, 8, 17)
        or _residual_entries(reductions["C"]) != [ORBIT25_C]
        or reductions["D"].residual_rows
        or reductions["T"].residual_rows
        or lower_bound != 1
        or sample_ranks != (2, 1)
    ):
        raise RuntimeError("the orbit-25 coordinate recurrence changed")
    return {
        **_coordinate_record(data),
        "pairing_rank_lower_bound": lower_bound,
        "sample_pairing_ranks": list(sample_ranks),
        "recurrence": "M_x1 is a direct summand of Omega^2(M_x1)",
    }


def _hostile_substitution():
    remaining = tuple(index for index in range(22) if index not in (0, 3))
    new_index = {old: new for new, old in enumerate(remaining)}
    substitution = [
        _variable(new_index[old]) if old in new_index else GF2_BOOLEAN_ZERO
        for old in range(22)
    ]
    substitution[0] = gf2_boolean_add(
        GF2_BOOLEAN_ONE,
        substitution[9],
    )
    substitution[3] = GF2_BOOLEAN_ONE
    for term in (
        substitution[6],
        substitution[7],
        substitution[8],
        gf2_boolean_multiply(substitution[14], substitution[19]),
        gf2_boolean_multiply(substitution[16], substitution[21]),
    ):
        substitution[3] = gf2_boolean_add(substitution[3], term)
    result = tuple(substitution)
    if (
        gf2_boolean_substitute(P, result) != GF2_BOOLEAN_ONE
        or gf2_boolean_substitute(Q, result) != GF2_BOOLEAN_ONE
    ):
        raise RuntimeError("the orbit-26 hostile substitution changed")
    return result


def _orbit26_brick(chart, minimal, slots) -> dict[str, object]:
    substitution = _hostile_substitution()
    restricted = GF2BooleanTailChart(
        tail_expressions=tuple(
            gf2_boolean_substitute(expression, substitution)
            for expression in chart.tail_expressions
        ),
        parameter_count=20,
    )
    quotient = gf2_boolean_filtered_quotient_chart(
        arrow_counts=ARROWS,
        minimal_relations=minimal,
        slots=slots,
        tail_expressions=restricted.tail_expressions,
        max_degree=9,
    )
    module_arrows = {
        key: _constant_matrix(matrix) for key, matrix in BRICK_ARROWS.items()
    }
    top = gf2_boolean_constant_top_generators(
        arrow_counts=ARROWS,
        module_dimensions=BRICK_DIMENSIONS,
        module_arrows=module_arrows,
    )
    first = gf2_boolean_module_projective_cover(
        chart=quotient,
        module_dimensions=BRICK_DIMENSIONS,
        module_arrows=module_arrows,
        generators_by_vertex={
            vertex: top.generator_rows_by_vertex[vertex]
            for vertex in (0, 1)
        },
    )
    omega1_top = gf2_boolean_constant_top_generators(
        arrow_counts=ARROWS,
        module_dimensions=first.audit.kernel_dimension_vector,
        module_arrows=first.kernel_arrow_matrices,
    )
    second = gf2_boolean_module_projective_cover(
        chart=quotient,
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
        len(quotient.basis) != 36
        or top.top_dimension_vector != (1, 0)
        or first.audit.kernel_dimension_vector != (6, 7)
        or omega1_top.top_dimension_vector != (1, 1)
        or second.audit.projective_dimension_vector != (17, 19)
        or second.audit.kernel_dimension_vector != (11, 12)
        or len(atlas.active_variables) != 18
        or atlas.inactive_parameter_count != 2
        or len(atlas.pairs) != 51
        or atlas.covered_full_point_count != 1 << 20
    ):
        raise RuntimeError("the orbit-26 brick splitting atlas changed")
    return {
        "stratum": "p=1,q=1",
        "stratum_parameter_count": 20,
        "stratum_tail_count": 1 << 20,
        "module": {
            "name": "B_26",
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
        "module_top": top.to_dict(),
        "first_projective_cover": first.audit.to_dict(),
        "omega1_top": omega1_top.to_dict(),
        "second_projective_cover": second.audit.to_dict(),
        "constant_split_atlas": atlas.to_dict(include_pairs=True),
        "recurrence": "B_26 is a direct summand of Omega^2(B_26)",
    }


def _orbit26_recurrence(quotient, chart, minimal, slots) -> dict[str, object]:
    x0 = _coordinate_module(quotient, "M_x0")
    x1 = _coordinate_module(quotient, "M_x1")
    r0 = x0["reductions"]
    r1 = x1["reductions"]
    if (
        tuple(r0[name].unit_rank for name in ("C", "D", "T"))
        != (15, 17, 33)
        or r0["C"].residual_rows
        or _residual_entries(r0["D"]) != [P]
        or r0["T"].residual_rows
        or tuple(r1[name].unit_rank for name in ("C", "D", "T"))
        != (8, 8, 18)
        or _residual_entries(r1["C"]) != [P]
        or _residual_entries(r1["D"]) != [Q]
        or r1["T"].residual_rows
    ):
        raise RuntimeError("the orbit-26 coordinate formulas changed")
    x0_pairing = (
        gf2_boolean_matrix_rank_at(x0["blocks"].T, 0)
        - gf2_boolean_matrix_rank_at(x0["blocks"].C, 0)
        - gf2_boolean_matrix_rank_at(x0["blocks"].D, 0)
    )
    x1_pairing = (
        gf2_boolean_matrix_rank_at(x1["blocks"].T, 1 << 3)
        - gf2_boolean_matrix_rank_at(x1["blocks"].C, 1 << 3)
        - gf2_boolean_matrix_rank_at(x1["blocks"].D, 1 << 3)
    )
    if x0_pairing != 1 or x1_pairing != 1:
        raise RuntimeError("the orbit-26 recurrence strata changed")
    return {
        "stratifying_polynomials": {
            "p": sorted(P),
            "p_anf": "z3+z6+z7+z8+z14*z19+z16*z21",
            "q": sorted(Q),
            "q_anf": "z0+z9",
        },
        "M_x0": {
            **_coordinate_record(x0),
            "recurrence_stratum": "p=0",
            "pairing_rank": 1,
            "covered_flat_tail_count": 1 << 21,
        },
        "M_x1": {
            **_coordinate_record(x1),
            "recurrence_stratum": "p=1,q=0",
            "pairing_rank": 1,
            "covered_flat_tail_count": 1 << 20,
        },
        "B_26": _orbit26_brick(chart, minimal, slots),
        "stratified_cover": {
            "strata": [
                {
                    "equations": ["p=0"],
                    "tail_count": 1 << 21,
                    "module": "M_x0",
                    "syzygy_depth": 2,
                },
                {
                    "equations": ["p=1", "q=0"],
                    "tail_count": 1 << 20,
                    "module": "M_x1",
                    "syzygy_depth": 2,
                },
                {
                    "equations": ["p=1", "q=1"],
                    "tail_count": 1 << 20,
                    "module": "B_26",
                    "syzygy_depth": 2,
                },
            ],
            "covered_flat_tail_count": 1 << 22,
        },
    }


def _qpa_sample(
    *,
    orbit_index: int,
    minimal,
    slots,
    chart,
    assignment: int,
    name: str,
    dimensions: tuple[int, int],
    arrow_matrices: dict[str, tuple[tuple[int, ...], ...]],
    expected_trace: tuple[tuple[int, int], ...],
    expected_pairing_rank: int | None = None,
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
    target = module
    trace = []
    for _expected in expected_trace:
        target = target.first_syzygy()
        trace.append(tuple(map(int, target.dimension_vector)))
    pairing = _composition_pairing_rank(module, target)
    direct_summand = bool(module.is_direct_summand_of(target))
    if (
        int(quotient.dimension()) != 36
        or tuple(trace) != expected_trace
        or (
            expected_pairing_rank is not None
            and pairing[2] != expected_pairing_rank
        )
        or pairing[2] < 1
        or not direct_summand
    ):
        raise RuntimeError(
            f"the orbit-{orbit_index} {name} QPA oracle changed"
        )
    return {
        "homogeneous_orbit": orbit_index,
        "module": name,
        "assignment": assignment,
        "tail_bits": tail_bits,
        "quotient_dimension": int(quotient.dimension()),
        "syzygy_dimension_vectors": [list(vector) for vector in trace],
        "hom_dimensions_and_pairing_rank": list(pairing),
        "direct_summand": direct_summand,
    }


def _base_record(orbit_index, minimal, slots, first, family, loci, chart):
    return {
        "profile": {
            "dimension": 36,
            "cartan_matrix": [[8, 9], [9, 10]],
            "arrow_counts": list(ARROWS),
            "quotient_layers": [list(layer) for layer in LAYERS],
            "homogeneous_orbit": orbit_index,
            "minimal_relation_counts": [
                list(row) for row in MINIMAL_RELATION_COUNTS
            ],
            "raw_tail_slot_count": len(slots),
            "raw_tail_assignment_count": 1 << len(slots),
            "flat_parameter_count": chart.parameter_count,
            "flat_tail_assignment_count": 1 << chart.parameter_count,
        },
        "flat_chart": {
            "first_nonlinear_degree": first.nonlinear_degree,
            "linear_stages": [
                stage.to_dict() for stage in first.linear_stages
            ],
            "nonlinear_stage": first.nonlinear_stage.to_dict(),
            "nonlinear_core": first.core.to_dict(include_states=False),
            "graph_parameter_count": family.parameter_count,
            "higher_loci": [
                locus.to_dict(include_assignments=False) for locus in loci
            ],
            "final_parameter_count": chart.parameter_count,
        },
    }


def _one(orbit_index: int) -> dict[str, object]:
    started = time.perf_counter()
    print(f"orbit {orbit_index}: constructing exact flat chart", flush=True)
    minimal, slots, first, family, loci, chart = _flat_chart(orbit_index)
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
        raise RuntimeError(
            f"the orbit-{orbit_index} symbolic quotient changed"
        )
    if orbit_index == 25:
        recurrence = _orbit25_recurrence(quotient)
        qpa_samples = [
            _qpa_sample(
                orbit_index=25,
                minimal=minimal,
                slots=slots,
                chart=chart,
                assignment=assignment,
                name="M_x1",
                dimensions=(1, 1),
                arrow_matrices={"x1": ((1,),)},
                expected_trace=((7, 8), (10, 11)),
                expected_pairing_rank=rank,
            )
            for assignment, rank in ((0, 2), (1 << 8, 1))
        ]
    else:
        recurrence = _orbit26_recurrence(
            quotient,
            chart,
            minimal,
            slots,
        )
        qpa_samples = [
            _qpa_sample(
                orbit_index=26,
                minimal=minimal,
                slots=slots,
                chart=chart,
                assignment=0,
                name="M_x0",
                dimensions=(1, 1),
                arrow_matrices={"x0": ((1,),)},
                expected_trace=((7, 8), (18, 20)),
                expected_pairing_rank=1,
            ),
            _qpa_sample(
                orbit_index=26,
                minimal=minimal,
                slots=slots,
                chart=chart,
                assignment=1 << 3,
                name="M_x1",
                dimensions=(1, 1),
                arrow_matrices={"x1": ((1,),)},
                expected_trace=((7, 8), (10, 11)),
                expected_pairing_rank=1,
            ),
            _qpa_sample(
                orbit_index=26,
                minimal=minimal,
                slots=slots,
                chart=chart,
                assignment=(1 << 0) | (1 << 3),
                name="B_26",
                dimensions=BRICK_DIMENSIONS,
                arrow_matrices={
                    "x0": BRICK_ARROWS[(0, 0)],
                    "x1": BRICK_ARROWS[(0, 1)],
                    "y0": BRICK_ARROWS[(1, 0)],
                },
                expected_trace=((6, 7), (11, 12)),
            ),
        ]
    record = _base_record(
        orbit_index,
        minimal,
        slots,
        first,
        family,
        loci,
        chart,
    )
    record.update(
        {
            "symbolic_quotient": {
                "dimension": len(quotient.basis),
                "relation_echelon_audit": quotient.audit.to_dict(),
            },
            "recurrence": recurrence,
            "qpa_oracle_samples": qpa_samples,
            "runtime_seconds": time.perf_counter() - started,
        }
    )
    return record


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()
    started = time.perf_counter()
    records = [_one(orbit_index) for orbit_index in (25, 26)]
    certificate = {
        "schema": "p9666-orbits25-26-recurrence-v1",
        "status": "verified-computationally",
        "field": "GF(2)",
        "module_side": "right",
        "path_multiplication": "left-to-right",
        "orbits": records,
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
        "conclusion": {
            "every_flat_tail_is_recurrence_closed": True,
            "every_flat_algebra_has_infinite_global_dimension": True,
            "homogeneous_orbits_closed": [25, 26],
        },
        "verification_program": str(Path(__file__).resolve()),
        "exact_command": (
            "uv run python "
            "experiments/cartan-determinant-counterexample/"
            "p9666-orbits25-26-recurrence/verify.py"
        ),
        "runtime_seconds": time.perf_counter() - started,
    }
    if (
        [record["profile"]["flat_tail_assignment_count"] for record in records]
        != [1 << 21, 1 << 22]
        or [len(record["qpa_oracle_samples"]) for record in records]
        != [2, 3]
        or records[1]["recurrence"]["B_26"]["constant_split_atlas"][
            "atlas_pair_count"
        ]
        != 51
    ):
        raise RuntimeError("the orbit-25/26 certificate changed")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    output = args.output_dir / "certificate.json"
    output.write_text(
        json.dumps(certificate, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        {
            "output": str(output),
            "orbits": [
                {
                    "orbit": record["profile"]["homogeneous_orbit"],
                    "flat_tails": record["profile"][
                        "flat_tail_assignment_count"
                    ],
                    "qpa_pairing_ranks": [
                        sample["hom_dimensions_and_pairing_rank"][2]
                        for sample in record["qpa_oracle_samples"]
                    ],
                }
                for record in records
            ],
            "runtime_seconds": certificate["runtime_seconds"],
        },
        flush=True,
    )


if __name__ == "__main__":
    main()
