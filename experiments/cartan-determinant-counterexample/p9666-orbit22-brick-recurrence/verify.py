#!/usr/bin/env python3
"""Certify a depth-two brick recurrence on every flat P9666 orbit-22 tail."""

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
    "p9666-orbit22-brick-recurrence"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_campaign.known import (  # noqa: E402
    P9666_ORBIT22_HOMOGENEOUS_SIGNATURE,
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
    gf2_boolean_brick_constant_split_atlas,
    gf2_boolean_cyclic_module_projective_cover,
    gf2_boolean_evaluate,
    gf2_boolean_filtered_flat_rank_locus,
    gf2_boolean_filtered_quotient_chart,
    gf2_boolean_module_projective_cover,
    gf2_boolean_restrict_tail_chart,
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
    (0, 2),
    (0, 0),
    (0, 0),
    (0, 0),
    (0, 1),
    (1, 0),
    (0, 0),
)
TAIL_SLOT_HISTOGRAM = {
    4: 18,
    5: 4,
    6: 18,
    7: 2,
    8: 4,
}
WORK_LIMITS = GF2FlatChartWorkLimits(
    maximum_active_dimension=22,
    maximum_active_assignments=1 << 22,
    maximum_graph_projection_trials=500_000,
)
MODULE_DIMENSIONS = (2, 2)
MODULE_GENERATOR = (1, 1)
MODULE_ARROWS = {
    (0, 0): ((0, 0), (1, 0)),
    (0, 1): ((0, 1), (0, 0)),
    (1, 0): ((0, 0), (0, 1)),
    (1, 1): ((0, 0), (0, 0)),
    (1, 2): ((0, 0), (0, 0)),
    (1, 3): ((0, 0), (0, 0)),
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
            composition = _matrices(embedding.compose(retraction).vertex_matrices)
            if composition == zero:
                scalar = 0
            elif composition == identity:
                scalar = 1
            else:
                raise RuntimeError("a QPA composition is nonscalar")
            encoded |= scalar << index
        rows.append(encoded)
    return len(forward), len(backward), len(gf2_canonical_basis(rows))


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


def _constant_matrix(rows) -> GF2BooleanMatrix:
    return [
        [GF2_BOOLEAN_ONE if entry else GF2_BOOLEAN_ZERO for entry in row]
        for row in rows
    ]


def _flat_chart():
    minimal = gf2_minimal_bipartite_relation_layers(
        P9666_ORBIT22_HOMOGENEOUS_SIGNATURE,
        ARROWS,
    )
    slots = gf2_same_parity_tail_slots(
        P9666_ORBIT22_HOMOGENEOUS_SIGNATURE,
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
        or len(slots) != 46
        or histogram != TAIL_SLOT_HISTOGRAM
    ):
        raise RuntimeError("the orbit-22 literal fixture changed")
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
        raise RuntimeError("orbit 22 lost its degree-seven flat core")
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
            raise RuntimeError("orbit 22 has no complete flat tail")
        chart = restricted
    if chart.parameter_count != 23:
        raise RuntimeError("the orbit-22 final flat chart changed")
    return minimal, slots, first, family, higher_loci, chart


def _radical_rows(arrows, endpoint: int):
    return [
        row
        for start in (1 - endpoint,)
        for arrow in range(ARROWS[start])
        for row in arrows[(start, arrow)]
    ]


def _standard_row(dimension: int, coordinate: int):
    return tuple(int(index == coordinate) for index in range(dimension))


def _uniform_top_coordinate(arrows, endpoint: int, dimension: int) -> int:
    radical = _radical_rows(arrows, endpoint)
    for coordinate in range(dimension):
        candidate = [
            GF2_BOOLEAN_ONE if index == coordinate else GF2_BOOLEAN_ZERO
            for index in range(dimension)
        ]
        reduction = gf2_boolean_unit_reduce([*radical, candidate])
        if reduction.unit_rank == dimension and not reduction.residual_rows:
            return coordinate
    raise RuntimeError(f"Omega(M) has no uniform top coordinate at v{endpoint}")


def _recurrence_record(quotient, parameter_count: int) -> dict[str, object]:
    module_arrows = {
        key: _constant_matrix(matrix) for key, matrix in MODULE_ARROWS.items()
    }
    first = gf2_boolean_cyclic_module_projective_cover(
        chart=quotient,
        module_dimensions=MODULE_DIMENSIONS,
        module_arrows=module_arrows,
        generator_vertex=0,
        generator_row=MODULE_GENERATOR,
    )
    omega1_dimensions = first.audit.kernel_dimension_vector
    radical_reductions = tuple(
        gf2_boolean_unit_reduce(
            _radical_rows(first.omega1_arrow_matrices, endpoint)
        )
        for endpoint in (0, 1)
    )
    top_coordinates = tuple(
        _uniform_top_coordinate(
            first.omega1_arrow_matrices,
            endpoint,
            omega1_dimensions[endpoint],
        )
        for endpoint in (0, 1)
    )
    second = gf2_boolean_module_projective_cover(
        chart=quotient,
        module_dimensions=omega1_dimensions,
        module_arrows=first.omega1_arrow_matrices,
        generators_by_vertex={
            endpoint: (
                _standard_row(
                    omega1_dimensions[endpoint],
                    top_coordinates[endpoint],
                ),
            )
            for endpoint in (0, 1)
        },
    )
    atlas = gf2_boolean_brick_constant_split_atlas(
        arrow_counts=ARROWS,
        parameter_count=parameter_count,
        module_dimensions=MODULE_DIMENSIONS,
        module_arrows=module_arrows,
        target_dimensions=second.audit.kernel_dimension_vector,
        target_arrows=second.kernel_arrow_matrices,
    )
    if (
        first.audit.projective_dimension_vector != (8, 9)
        or first.audit.kernel_dimension_vector != (6, 7)
        or tuple(
            reduction.unit_rank for reduction in radical_reductions
        )
        != (5, 6)
        or any(reduction.residual_rows for reduction in radical_reductions)
        or top_coordinates != (1, 2)
        or second.audit.generator_multiplicity_vector != (1, 1)
        or second.audit.projective_dimension_vector != (17, 19)
        or second.audit.kernel_dimension_vector != (11, 12)
        or atlas.active_variables
        != (1, 2, 4, 5, 6, 7, 8, 11, 12, 14, 15, 16, 17, 18, 19, 20, 21, 22)
        or len(atlas.pairs) != 288
        or atlas.covered_full_point_count != 1 << parameter_count
    ):
        raise RuntimeError("the orbit-22 brick recurrence changed")
    return {
        "module": {
            "name": "M_22",
            "dimension_vector": list(MODULE_DIMENSIONS),
            "arrow_matrices": {
                f"{'x' if start == 0 else 'y'}{arrow}": [
                    list(row) for row in MODULE_ARROWS[(start, arrow)]
                ]
                for start in (0, 1)
                for arrow in range(ARROWS[start])
            },
            "cyclic_generator_at_v0": list(MODULE_GENERATOR),
            "endomorphism_ring": "GF(2)",
        },
        "first_projective_cover": first.audit.to_dict(),
        "omega1_radical_unit_ranks": [
            reduction.unit_rank for reduction in radical_reductions
        ],
        "omega1_top_generator_coordinates": list(top_coordinates),
        "second_projective_cover": second.audit.to_dict(),
        "constant_split_atlas": atlas.to_dict(include_pairs=True),
        "recurrence": "M_22 is a direct summand of Omega^2(M_22)",
    }


def _qpa_sample(minimal, slots, chart, assignment: int) -> dict[str, object]:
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
        list(MODULE_DIMENSIONS),
        [
            (
                f"{'x' if start == 0 else 'y'}{arrow}",
                [list(row) for row in MODULE_ARROWS[(start, arrow)]],
            )
            for start in (0, 1)
            for arrow in range(ARROWS[start])
        ],
    )
    endomorphisms = module.hom_basis_to(module)
    if endomorphisms is None:
        raise RuntimeError("QPA rejected the endomorphism calculation")
    cover0 = module.projective_cover()
    omega1 = cover0.kernel()
    cover1 = omega1.projective_cover()
    omega2 = cover1.kernel()
    pairing = _composition_pairing_rank(module, omega2)
    record = {
        "final_assignment": assignment,
        "tail_bits": tail_bits,
        "quotient_dimension": int(quotient.dimension()),
        "module_dimension_vector": list(map(int, module.dimension_vector)),
        "endomorphism_dimension": len(endomorphisms),
        "projective_cover_dimension_vector": list(
            map(int, cover0.source.dimension_vector)
        ),
        "syzygy_dimension_trace": [
            list(map(int, omega1.dimension_vector)),
            list(map(int, omega2.dimension_vector)),
        ],
        "hom_dimensions_and_pairing_rank": list(pairing),
    }
    if (
        record["quotient_dimension"] != 36
        or record["module_dimension_vector"] != [2, 2]
        or record["endomorphism_dimension"] != 1
        or record["projective_cover_dimension_vector"] != [8, 9]
        or record["syzygy_dimension_trace"] != [[6, 7], [11, 12]]
        or pairing[2] < 1
    ):
        raise RuntimeError(f"an orbit-22 QPA oracle changed: {record!r}")
    return record


def _source(minimal, slots) -> dict[str, object]:
    return {
        "profile": "D36-S042-(2,4)-P9666",
        "homogeneous_orbit_index": 22,
        "homogeneous_signature": [
            [list(component) for component in layer]
            for layer in P9666_ORBIT22_HOMOGENEOUS_SIGNATURE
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
    """Recompute and return the exact orbit-22 recurrence certificate."""

    started = time.perf_counter()
    print("orbit 22: exact flat chart and brick recurrence", flush=True)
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
        raise RuntimeError("the orbit-22 symbolic quotient changed")
    recurrence = _recurrence_record(quotient, chart.parameter_count)
    qpa_samples = [
        _qpa_sample(minimal, slots, chart, assignment)
        for assignment in (0, 258)
    ]
    output = {
        "schema": "p9666-orbit22-brick-recurrence-v1",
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
        "recurrence": recurrence,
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
            "p9666-orbit22-brick-recurrence/verify.py"
        ),
        "verification_seconds": time.perf_counter() - started,
    }
    atlas = output["recurrence"]["constant_split_atlas"]
    if (
        output["flat_chart"]["flat_tail_count"] != 1 << 23
        or atlas["covered_full_point_count"] != 1 << 23
        or atlas["atlas_pair_count"] != len(atlas["pairs"])
        or len(output["qpa_oracle_samples"]) != 2
        or not output["conclusion"]["homogeneous_orbit_closed"]
    ):
        raise RuntimeError("the orbit-22 certificate changed")
    return output


def verify(output_dir: Path) -> Path:
    """Recompute the certificate and write it to ``output_dir``."""

    output = produce_record()
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "certificate.json"
    path.write_text(
        json.dumps(output, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    atlas = output["recurrence"]["constant_split_atlas"]
    print(
        {
            "output": str(path),
            "flat_tails": output["flat_chart"]["flat_tail_count"],
            "atlas_pairs": atlas["atlas_pair_count"],
            "active_parameters": atlas["active_parameter_count"],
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
