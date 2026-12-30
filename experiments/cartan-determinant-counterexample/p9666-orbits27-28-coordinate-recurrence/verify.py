#!/usr/bin/env python3
"""Certify ``M_x1 | Omega^2(M_x1)`` on P9666 orbits 27--28."""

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
    "p9666-orbits27-28-coordinate-recurrence"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_campaign.known import (  # noqa: E402
    P9666_ORBIT27_HOMOGENEOUS_SIGNATURE,
    P9666_ORBIT28_HOMOGENEOUS_SIGNATURE,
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
    GF2BooleanTailChart,
    GF2_BOOLEAN_ONE,
    GF2_BOOLEAN_ZERO,
    gf2_boolean_constant_top_generators,
    gf2_boolean_coordinate_rank_blocks,
    gf2_boolean_cyclic_module_projective_cover,
    gf2_boolean_evaluate,
    gf2_boolean_filtered_flat_rank_locus,
    gf2_boolean_filtered_quotient_chart,
    gf2_boolean_matrix_rank_at,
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
TAIL_SLOT_HISTOGRAM = {4: 18, 5: 4, 6: 18, 7: 2, 8: 4}
WORK_LIMITS = GF2FlatChartWorkLimits(
    maximum_active_dimension=22,
    maximum_active_assignments=1 << 22,
    maximum_graph_projection_trials=500_000,
)
ORBIT_SPECS = {
    27: {
        "signature": P9666_ORBIT27_HOMOGENEOUS_SIGNATURE,
        "final_parameter_count": 21,
        "unit_ranks": {"C": 7, "D": 8, "T": 17},
        "residual_rank_caps": {"C": 0, "D": 0, "T": 0},
        "sample_assignments": (0, 1),
        "sample_pairing_ranks": (2, 2),
    },
    28: {
        "signature": P9666_ORBIT28_HOMOGENEOUS_SIGNATURE,
        "final_parameter_count": 22,
        "unit_ranks": {"C": 8, "D": 8, "T": 18},
        "residual_rank_caps": {"C": 0, "D": 1, "T": 0},
        "D_residual": (
            ((4, frozenset((2, 256))),),
            ((4, frozenset((512,))),),
        ),
        "sample_assignments": (0, 2),
        "sample_pairing_ranks": (2, 1),
    },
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


def _flat_chart(orbit_index: int):
    spec = ORBIT_SPECS[orbit_index]
    minimal = gf2_minimal_bipartite_relation_layers(
        spec["signature"],
        ARROWS,
    )
    slots = gf2_same_parity_tail_slots(
        spec["signature"],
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


def _coordinate_recurrence(orbit_index: int, quotient):
    spec = ORBIT_SPECS[orbit_index]
    module_arrows = {
        (0, 0): [[GF2_BOOLEAN_ZERO]],
        (0, 1): [[GF2_BOOLEAN_ONE]],
        **{
            (1, arrow): [[GF2_BOOLEAN_ZERO]]
            for arrow in range(ARROWS[1])
        },
    }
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
    blocks = gf2_boolean_coordinate_rank_blocks(
        normalized_forward_arrow=second.kernel_arrow_matrices[(0, 1)],
        kernel_forward_arrows=(
            second.kernel_arrow_matrices[(0, 0)],
        ),
        backward_arrows=tuple(
            second.kernel_arrow_matrices[(1, arrow)]
            for arrow in range(ARROWS[1])
        ),
    )
    reductions = {
        name: gf2_boolean_unit_reduce(getattr(blocks, name))
        for name in ("C", "D", "T")
    }
    unit_ranks = {
        name: reduction.unit_rank for name, reduction in reductions.items()
    }
    residual_rank_caps = {
        name: min(
            len(reduction.residual_rows),
            len(reduction.residual_columns),
        )
        for name, reduction in reductions.items()
    }
    pairing_rank_lower_bound = (
        unit_ranks["T"]
        - unit_ranks["C"]
        - residual_rank_caps["C"]
        - unit_ranks["D"]
        - residual_rank_caps["D"]
    )
    sample_pairing_ranks = tuple(
        gf2_boolean_matrix_rank_at(blocks.T, assignment)
        - gf2_boolean_matrix_rank_at(blocks.C, assignment)
        - gf2_boolean_matrix_rank_at(blocks.D, assignment)
        for assignment in spec["sample_assignments"]
    )
    if (
        first.audit.kernel_dimension_vector != (7, 8)
        or top.top_dimension_vector != (1, 1)
        or second.audit.kernel_dimension_vector != (10, 11)
        or unit_ranks != spec["unit_ranks"]
        or residual_rank_caps != spec["residual_rank_caps"]
        or pairing_rank_lower_bound < 1
        or sample_pairing_ranks != spec["sample_pairing_ranks"]
        or reductions["C"].residual_rows
        or reductions["T"].residual_rows
    ):
        raise RuntimeError(
            f"the orbit-{orbit_index} coordinate recurrence changed"
        )
    if orbit_index == 27 and reductions["D"].residual_rows:
        raise RuntimeError("orbit 27 acquired an unexpected residual block")
    if (
        orbit_index == 28
        and tuple(reductions["D"].residual_rows) != spec["D_residual"]
    ):
        raise RuntimeError("orbit 28's one-column residual changed")
    return {
        "module": {
            "dimension_vector": [1, 1],
            "arrow_scalars": {
                "x0": 0,
                "x1": 1,
                "y0": 0,
                "y1": 0,
                "y2": 0,
                "y3": 0,
            },
        },
        "first_projective_cover": first.audit.to_dict(),
        "omega1_top": top.to_dict(),
        "second_projective_cover": second.audit.to_dict(),
        "syzygy_depth": 2,
        "coordinate_rank_blocks": {
            name: {
                "unit_rank": reduction.unit_rank,
                "residual_rank_upper_bound": residual_rank_caps[name],
                "residual_summary": reduction.summary(),
                "residual_rows": reduction.serialized_rows(),
            }
            for name, reduction in reductions.items()
        },
        "unit_rank_excess": (
            unit_ranks["T"] - unit_ranks["C"] - unit_ranks["D"]
        ),
        "pairing_rank_lower_bound": pairing_rank_lower_bound,
        "sample_pairing_ranks": list(sample_pairing_ranks),
        "recurrence": "M_x1 is a direct summand of Omega^2(M_x1)",
    }


def _qpa_sample(
    orbit_index: int,
    minimal,
    slots,
    chart,
    assignment: int,
    expected_pairing_rank: int,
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
        [1, 1],
        [("x1", [[1]])],
    )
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
        or trace != ((7, 8), (10, 11))
        or pairing[2] != expected_pairing_rank
        or not direct_summand
    ):
        raise RuntimeError(
            f"QPA disagrees with the orbit-{orbit_index} recurrence"
        )
    return {
        "homogeneous_orbit": orbit_index,
        "assignment": assignment,
        "tail_bits": tail_bits,
        "quotient_dimension": int(quotient.dimension()),
        "syzygy_dimension_vectors": [list(vector) for vector in trace],
        "hom_from_dimension": pairing[0],
        "hom_to_dimension": pairing[1],
        "composition_pairing_rank": pairing[2],
        "direct_summand": direct_summand,
    }


def _one(orbit_index: int) -> dict[str, object]:
    spec = ORBIT_SPECS[orbit_index]
    started = time.perf_counter()
    print(f"orbit {orbit_index}: constructing exact flat chart", flush=True)
    minimal, slots, first, family, higher_loci, chart = _flat_chart(
        orbit_index
    )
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
    recurrence = _coordinate_recurrence(orbit_index, quotient)
    print(f"orbit {orbit_index}: checking two QPA rank strata", flush=True)
    qpa_samples = [
        _qpa_sample(
            orbit_index,
            minimal,
            slots,
            chart,
            assignment,
            expected_pairing_rank,
        )
        for assignment, expected_pairing_rank in zip(
            spec["sample_assignments"],
            spec["sample_pairing_ranks"],
            strict=True,
        )
    ]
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
                locus.to_dict(include_assignments=False)
                for locus in higher_loci
            ],
            "final_parameter_count": chart.parameter_count,
        },
        "symbolic_quotient": {
            "dimension": len(quotient.basis),
            "relation_echelon_audit": quotient.audit.to_dict(),
        },
        "recurrence": recurrence,
        "qpa_oracle_samples": qpa_samples,
        "runtime_seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()
    started = time.perf_counter()
    records = [_one(orbit_index) for orbit_index in sorted(ORBIT_SPECS)]
    certificate = {
        "schema": "p9666-orbits27-28-coordinate-omega2-recurrence-v1",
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
            "homogeneous_orbits_closed": [27, 28],
        },
        "verification_program": str(Path(__file__).resolve()),
        "exact_command": (
            "uv run python "
            "experiments/cartan-determinant-counterexample/"
            "p9666-orbits27-28-coordinate-recurrence/verify.py"
        ),
        "runtime_seconds": time.perf_counter() - started,
    }
    if (
        [record["profile"]["flat_tail_assignment_count"] for record in records]
        != [1 << 21, 1 << 22]
        or [
            record["recurrence"]["pairing_rank_lower_bound"]
            for record in records
        ]
        != [2, 1]
        or any(
            len(record["qpa_oracle_samples"]) != 2 for record in records
        )
    ):
        raise RuntimeError("the consolidated orbit-27--28 certificate changed")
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
                    "pairing_rank_lower_bound": record["recurrence"][
                        "pairing_rank_lower_bound"
                    ],
                    "qpa_pairing_ranks": [
                        sample["composition_pairing_rank"]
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
