#!/usr/bin/env python3
"""Certify complete binary recurrence closures for P9666 orbits 43 and 44."""

from __future__ import annotations

import argparse
from collections import Counter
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
    "p9666-orbits43-44-recurrence"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_campaign.known import (  # noqa: E402
    P9666_ORBIT43_HOMOGENEOUS_SIGNATURE,
    P9666_ORBIT44_HOMOGENEOUS_SIGNATURE,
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
    GF2_BOOLEAN_ONE,
    GF2_BOOLEAN_ZERO,
    GF2BooleanMatrix,
    GF2BooleanPolynomial,
    GF2BooleanTailChart,
    gf2_boolean_brick_split_pairing,
    gf2_boolean_coordinate_module_omega2_presentation,
    gf2_boolean_coordinate_rank_blocks,
    gf2_boolean_cyclic_module_projective_cover,
    gf2_boolean_evaluate,
    gf2_boolean_filtered_flat_rank_locus,
    gf2_boolean_filtered_quotient_chart,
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
SIGNATURES = {
    43: P9666_ORBIT43_HOMOGENEOUS_SIGNATURE,
    44: P9666_ORBIT44_HOMOGENEOUS_SIGNATURE,
}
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
TAIL_SLOT_HISTOGRAM = {
    4: 18,
    5: 2,
    6: 18,
    7: 1,
    8: 4,
}
MAX_DEGREE = 9
WORK_LIMITS = GF2FlatChartWorkLimits(
    maximum_active_dimension=22,
    maximum_active_assignments=1 << 22,
    maximum_graph_projection_trials=500_000,
)
EXPECTED_FIRST_CORE = {
    43: {
        "active_parameter_dimension": 16,
        "inactive_parameter_dimension": 11,
        "flat_active_state_count": 256,
        "flat_prefix_count": 1 << 19,
        "final_parameter_count": 23,
    },
    44: {
        "active_parameter_dimension": 17,
        "inactive_parameter_dimension": 10,
        "flat_active_state_count": 256,
        "flat_prefix_count": 1 << 18,
        "final_parameter_count": 21,
    },
}
EXPECTED_RELATION_AUDIT = {
    "relation_multiple_count": 161_200,
    "selected_basis_row_count": 37_412,
    "dependent_row_count": 123_788,
    "nontrivial_dependent_tail_residual_count": 9_776,
    "all_dependent_tail_residuals_reduce_to_zero": True,
}

THIN_DIMENSIONS = (2, 2)
THIN_GENERATOR = (0, 1)
THIN_ARROWS = {
    (0, 0): ((0, 1), (0, 0)),
    (0, 1): ((0, 1), (1, 0)),
    (1, 0): ((0, 0), (0, 0)),
    (1, 1): ((1, 0), (0, 0)),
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
    return (
        len(forward),
        len(backward),
        len(gf2_canonical_basis(rows)),
    )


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
        [
            GF2_BOOLEAN_ONE if entry else GF2_BOOLEAN_ZERO
            for entry in row
        ]
        for row in rows
    ]


def _source(orbit_index: int, minimal, slots) -> dict[str, object]:
    signature = SIGNATURES[orbit_index]
    return {
        "profile": "D36-S042-(2,4)-P9666",
        "homogeneous_orbit_index": orbit_index,
        "homogeneous_signature": [
            [list(component) for component in layer] for layer in signature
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


def _flat_chart(orbit_index: int):
    signature = SIGNATURES[orbit_index]
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    slots = gf2_same_parity_tail_slots(signature, minimal, ARROWS)
    if (
        tuple((len(left), len(right)) for left, right in minimal)
        != MINIMAL_RELATION_COUNTS
        or len(slots) != 43
        or {
            degree: sum(slot.target_degree == degree for slot in slots)
            for degree in range(4, 9)
        }
        != TAIL_SLOT_HISTOGRAM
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
        raise RuntimeError(f"orbit {orbit_index} lost its degree-seven core")
    expected = EXPECTED_FIRST_CORE[orbit_index]
    core = first.core
    if (
        core.active_parameter_dimension
        != expected["active_parameter_dimension"]
        or core.inactive_parameter_dimension
        != expected["inactive_parameter_dimension"]
        or len(core.flat_active_states)
        != expected["flat_active_state_count"]
        or (
            len(core.flat_active_states)
            << core.inactive_parameter_dimension
        )
        != expected["flat_prefix_count"]
    ):
        raise RuntimeError(f"the orbit-{orbit_index} degree-seven core changed")
    family = gf2_boolean_tail_graph_chart(
        slots=slots,
        active_tail_basis=core.active_tail_basis,
        inactive_tail_basis=core.inactive_tail_basis,
        flat_active_states=core.flat_active_states,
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
            raise RuntimeError(f"orbit {orbit_index} has no complete flat tail")
        chart = restricted
    if chart.parameter_count != expected["final_parameter_count"]:
        raise RuntimeError(f"the orbit-{orbit_index} final flat chart changed")
    return minimal, slots, first, family, higher_loci, chart


def _thin_record(quotient) -> dict[str, object]:
    module_arrows = {
        key: _constant_matrix(matrix) for key, matrix in THIN_ARROWS.items()
    }
    cover = gf2_boolean_cyclic_module_projective_cover(
        chart=quotient,
        module_dimensions=THIN_DIMENSIONS,
        module_arrows=module_arrows,
        generator_vertex=0,
        generator_row=THIN_GENERATOR,
    )
    split = gf2_boolean_brick_split_pairing(
        arrow_counts=ARROWS,
        module_dimensions=THIN_DIMENSIONS,
        module_arrows=module_arrows,
        target_dimensions=cover.audit.kernel_dimension_vector,
        target_arrows=cover.omega1_arrow_matrices,
    )
    if (
        cover.audit.projective_dimension_vector != (8, 9)
        or cover.audit.kernel_dimension_vector != (6, 7)
        or (len(split.forward.maps), len(split.backward.maps)) != (3, 2)
        or split.reduction.unit_rank != 1
        or split.reduction.residual_rows
    ):
        raise RuntimeError("the orbit-43 thin recurrence changed")
    return {
        "module": {
            "name": "M_thin",
            "dimension_vector": list(THIN_DIMENSIONS),
            "arrow_matrices": {
                "x0": [list(row) for row in THIN_ARROWS[(0, 0)]],
                "x1": [list(row) for row in THIN_ARROWS[(0, 1)]],
                "y0": [list(row) for row in THIN_ARROWS[(1, 0)]],
                "y1": [list(row) for row in THIN_ARROWS[(1, 1)]],
                "y2": [list(row) for row in THIN_ARROWS[(1, 2)]],
                "y3": [list(row) for row in THIN_ARROWS[(1, 3)]],
            },
            "cyclic_generator": list(THIN_GENERATOR),
            "endomorphism_ring": "GF(2)",
        },
        "projective_cover": cover.audit.to_dict(),
        "hom_dimensions": [
            len(split.forward.maps),
            len(split.backward.maps),
        ],
        "composition_pairing": [
            [
                sorted(entry)
                for entry in row
            ]
            for row in split.pairing
        ],
        "split_pairing_unit_rank": split.reduction.unit_rank,
        "split_pairing_residual": split.reduction.serialized_rows(),
        "recurrence": "M_thin is a direct summand of Omega(M_thin)",
    }


def _residual_polynomial(reduction) -> GF2BooleanPolynomial:
    if (
        len(reduction.residual_rows) != 1
        or len(reduction.residual_rows[0]) != 1
    ):
        raise RuntimeError("the orbit-44 residual block changed shape")
    return reduction.residual_rows[0][0][1]


def _coordinate_record(quotient, parameter_count: int) -> dict[str, object]:
    presentation = gf2_boolean_coordinate_module_omega2_presentation(
        chart=quotient,
        minimal_relations=gf2_minimal_bipartite_relation_layers(
            SIGNATURES[44],
            ARROWS,
        ),
        forward_arrow_scalars=(0, 1),
        backward_arrow_scalars=(0, 0, 0, 0),
    )
    blocks = gf2_boolean_coordinate_rank_blocks(
        normalized_forward_arrow=presentation.omega2_arrow_matrices[(0, 1)],
        kernel_forward_arrows=(
            presentation.omega2_arrow_matrices[(0, 0)],
        ),
        backward_arrows=tuple(
            presentation.omega2_arrow_matrices[(1, arrow)]
            for arrow in range(4)
        ),
    )
    reductions = {
        name: gf2_boolean_unit_reduce(getattr(blocks, name))
        for name in ("C", "D", "T")
    }
    if (
        reductions["C"].unit_rank != 6
        or reductions["D"].unit_rank != 8
        or reductions["T"].unit_rank != 16
        or reductions["D"].residual_rows
        or reductions["T"].residual_rows
    ):
        raise RuntimeError("the orbit-44 coordinate block reduction changed")
    residual = _residual_polynomial(reductions["C"])
    distribution = Counter(
        2 - gf2_boolean_evaluate(residual, assignment)
        for assignment in range(1 << parameter_count)
    )
    if distribution != Counter({1: 1 << 20, 2: 1 << 20}):
        raise RuntimeError("the orbit-44 pairing distribution changed")
    return {
        "module": "M_x1",
        "module_dimension_vector": [1, 1],
        "omega2_dimension_vector": list(
            presentation.audit.kernel_dimension_vector
        ),
        "rank_blocks": {
            name: {
                "unit_rank": reduction.unit_rank,
                "residual_rows": reduction.serialized_rows(),
            }
            for name, reduction in reductions.items()
        },
        "residual_polynomial_monomial_masks": sorted(residual),
        "pairing_rank_formula": "2-c",
        "pairing_rank_distribution": {
            str(rank): count for rank, count in sorted(distribution.items())
        },
        "pairing_rank_lower_bound": 1,
        "recurrence": "M_x1 is a direct summand of Omega^2(M_x1)",
    }


def _qpa_module(quotient, orbit_index: int):
    if orbit_index == 43:
        return quotient.module_from_integer_matrices(
            list(THIN_DIMENSIONS),
            [
                ("x0", [list(row) for row in THIN_ARROWS[(0, 0)]]),
                ("x1", [list(row) for row in THIN_ARROWS[(0, 1)]]),
                ("y0", [list(row) for row in THIN_ARROWS[(1, 0)]]),
                ("y1", [list(row) for row in THIN_ARROWS[(1, 1)]]),
                ("y2", [list(row) for row in THIN_ARROWS[(1, 2)]]),
                ("y3", [list(row) for row in THIN_ARROWS[(1, 3)]]),
            ],
        )
    return quotient.module_from_integer_matrices(
        [1, 1],
        [
            ("x0", [[0]]),
            ("x1", [[1]]),
            ("y0", [[0]]),
            ("y1", [[0]]),
            ("y2", [[0]]),
            ("y3", [[0]]),
        ],
    )


def _qpa_sample(
    *,
    orbit_index: int,
    minimal,
    slots,
    chart,
    assignment: int,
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
    module = _qpa_module(quotient, orbit_index)
    endomorphisms = module.hom_basis_to(module)
    if endomorphisms is None:
        raise RuntimeError("QPA rejected the endomorphism calculation")
    cover0 = module.projective_cover()
    omega1 = cover0.kernel()
    if orbit_index == 43:
        target = omega1
        trace = [list(map(int, omega1.dimension_vector))]
        expected = {
            "module": [2, 2],
            "cover": [8, 9],
            "trace": [[6, 7]],
            "hom": [3, 2, 1],
            "pairing_rank": 1,
        }
    else:
        cover1 = omega1.projective_cover()
        omega2 = cover1.kernel()
        target = omega2
        trace = [
            list(map(int, omega1.dimension_vector)),
            list(map(int, omega2.dimension_vector)),
        ]
        expected_rank = 2 if assignment == 0 else 1
        expected = {
            "module": [1, 1],
            "cover": [8, 9],
            "trace": [[7, 8], [10, 11]],
            "hom": None,
            "pairing_rank": expected_rank,
        }
    pairing = list(_composition_pairing_rank(module, target))
    record = {
        "orbit_index": orbit_index,
        "final_assignment": assignment,
        "tail_bits": tail_bits,
        "quotient_dimension": int(quotient.dimension()),
        "module_dimension_vector": list(map(int, module.dimension_vector)),
        "endomorphism_dimension": len(endomorphisms),
        "projective_cover_dimension_vector": list(
            map(int, cover0.source.dimension_vector)
        ),
        "syzygy_dimension_trace": trace,
        "hom_dimensions_and_pairing_rank": pairing,
    }
    if (
        record["quotient_dimension"] != 36
        or record["module_dimension_vector"] != expected["module"]
        or record["endomorphism_dimension"] != 1
        or record["projective_cover_dimension_vector"] != expected["cover"]
        or record["syzygy_dimension_trace"] != expected["trace"]
        or (
            expected["hom"] is not None
            and pairing != expected["hom"]
        )
        or len(pairing) != 3
        or pairing[2] != expected["pairing_rank"]
    ):
        raise RuntimeError(
            f"an orbit-{orbit_index} QPA oracle changed: "
            f"record={record!r}, expected={expected!r}"
        )
    return record


def _one(orbit_index: int) -> dict[str, object]:
    minimal, slots, first, family, higher_loci, chart = _flat_chart(orbit_index)
    quotient = gf2_boolean_filtered_quotient_chart(
        arrow_counts=ARROWS,
        minimal_relations=minimal,
        slots=slots,
        tail_expressions=chart.tail_expressions,
        max_degree=MAX_DEGREE,
    )
    if len(quotient.basis) != 36 or quotient.audit.to_dict() != EXPECTED_RELATION_AUDIT:
        raise RuntimeError(f"the orbit-{orbit_index} symbolic quotient changed")
    recurrence = (
        _thin_record(quotient)
        if orbit_index == 43
        else _coordinate_record(quotient, chart.parameter_count)
    )
    sample_assignments = (
        (0, (1 << chart.parameter_count) - 1)
        if orbit_index == 43
        else (0, 1 << 10)
    )
    qpa_samples = [
        _qpa_sample(
            orbit_index=orbit_index,
            minimal=minimal,
            slots=slots,
            chart=chart,
            assignment=assignment,
        )
        for assignment in sample_assignments
    ]
    return {
        "source": _source(orbit_index, minimal, slots),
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
    }


def _assert_output(output: dict[str, object]) -> None:
    records = {record["source"]["homogeneous_orbit_index"]: record for record in output["orbits"]}
    if (
        output["schema"] != "p9666-orbits43-44-recurrence-v1"
        or output["status"] != "verified-computationally"
        or set(records) != {43, 44}
        or records[43]["flat_chart"]["flat_tail_count"] != 1 << 23
        or records[44]["flat_chart"]["flat_tail_count"] != 1 << 21
        or records[43]["recurrence"]["split_pairing_unit_rank"] != 1
        or records[43]["recurrence"]["split_pairing_residual"]
        or records[44]["recurrence"]["pairing_rank_lower_bound"] != 1
        or len(records[43]["qpa_oracle_samples"]) != 2
        or len(records[44]["qpa_oracle_samples"]) != 2
        or not all(
            record["conclusion"]["homogeneous_orbit_closed"]
            for record in records.values()
        )
    ):
        raise RuntimeError("the P9666 orbit-43/44 certificate changed")


def produce_record() -> dict[str, object]:
    """Recompute and return both exact recurrence certificates."""

    started = time.perf_counter()
    records = []
    for orbit_index in (43, 44):
        print(f"orbit {orbit_index}: exact flat chart and recurrence", flush=True)
        records.append(_one(orbit_index))
    output = {
        "schema": "p9666-orbits43-44-recurrence-v1",
        "status": "verified-computationally",
        "field": "GF(2)",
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
        "verification_program": str(Path(__file__).resolve()),
        "exact_command": (
            "uv run python "
            "experiments/cartan-determinant-counterexample/"
            "p9666-orbits43-44-recurrence/verify.py"
        ),
        "verification_seconds": time.perf_counter() - started,
    }
    _assert_output(output)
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
    print(
        {
            "output": str(path),
            "orbits": [
                {
                    "orbit": record["source"]["homogeneous_orbit_index"],
                    "flat_tails": record["flat_chart"]["flat_tail_count"],
                    "recurrence": record["recurrence"]["recurrence"],
                }
                for record in output["orbits"]
            ],
            "qpa_samples": sum(
                len(record["qpa_oracle_samples"])
                for record in output["orbits"]
            ),
            "seconds": output["verification_seconds"],
        },
        flush=True,
    )
    return path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
    )
    args = parser.parse_args()
    verify(args.output_dir)


if __name__ == "__main__":
    main()
