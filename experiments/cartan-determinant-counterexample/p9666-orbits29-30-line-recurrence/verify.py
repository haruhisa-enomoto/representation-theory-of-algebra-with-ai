#!/usr/bin/env python3
"""Certify the ``x0+x1`` line recurrence on P9666 orbits 29--30."""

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
    "p9666-orbits29-30-line-recurrence"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_campaign.known import (  # noqa: E402
    P9666_ORBIT29_HOMOGENEOUS_SIGNATURE,
    P9666_ORBIT30_HOMOGENEOUS_SIGNATURE,
)
from lib.cartan_campaign.p9666 import (  # noqa: E402
    P9666_ARROW_COUNTS,
    P9666_FLAT_CHART_WORK_LIMITS,
    P9666_QUOTIENT_LAYERS,
    p9666_exact_flat_chart,
)
from lib.cartan_rank_two.gf2 import gf2_canonical_basis  # noqa: E402
from lib.cartan_rank_two.qpa import (  # noqa: E402
    gf2_multi_filtered_bipartite_qpa_quotient,
)
from lib.cartan_rank_two.symbolic_recurrence import (  # noqa: E402
    gf2_boolean_evaluate,
    gf2_boolean_line_module_omega2,
    gf2_boolean_matrix_rank_at,
    gf2_boolean_unit_reduce,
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
ORBIT_SPECS = {
    29: {
        "signature": P9666_ORBIT29_HOMOGENEOUS_SIGNATURE,
        "sample_assignments": (0, 1),
    },
    30: {
        "signature": P9666_ORBIT30_HOMOGENEOUS_SIGNATURE,
        "sample_assignments": (0, 1),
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


def _coordinate_recurrence(quotient, sample_assignments):
    line = gf2_boolean_line_module_omega2(
        chart=quotient,
        forward_arrow_scalars=(1, 1),
    )
    blocks = line.coordinate_rank_blocks
    reductions = {
        name: gf2_boolean_unit_reduce(getattr(blocks, name))
        for name in ("C", "D", "T")
    }
    ranks = {
        name: reduction.unit_rank for name, reduction in reductions.items()
    }
    sample_pairing_ranks = tuple(
        gf2_boolean_matrix_rank_at(blocks.T, assignment)
        - gf2_boolean_matrix_rank_at(blocks.C, assignment)
        - gf2_boolean_matrix_rank_at(blocks.D, assignment)
        for assignment in sample_assignments
    )
    if (
        line.first_projective_cover.audit.kernel_dimension_vector != (7, 8)
        or line.omega1_top.top_dimension_vector != (0, 1)
        or line.second_projective_cover.audit.kernel_dimension_vector != (2, 2)
        or line.normalized_forward_arrow_index != 0
        or line.kernel_forward_combinations != ((1, 1),)
        or ranks != {"C": 1, "D": 1, "T": 3}
        or any(reduction.residual_rows for reduction in reductions.values())
        or sample_pairing_ranks != (1, 1)
    ):
        raise RuntimeError("the x0+x1 line recurrence changed")
    return {
        "module": {
            "name": "M_(x0+x1)",
            "dimension_vector": [1, 1],
            "arrow_scalars": {
                "x0": 1,
                "x1": 1,
                "y0": 0,
                "y1": 0,
                "y2": 0,
                "y3": 0,
            },
        },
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
                "residual_rank_upper_bound": min(
                    len(reduction.residual_rows),
                    len(reduction.residual_columns),
                ),
                "residual_summary": reduction.summary(),
                "residual_rows": reduction.serialized_rows(),
            }
            for name, reduction in reductions.items()
        },
        "pairing_rank": 1,
        "sample_pairing_ranks": list(sample_pairing_ranks),
        "recurrence": (
            "M_(x0+x1) is a direct summand of Omega^2(M_(x0+x1))"
        ),
    }


def _qpa_sample(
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
        P9666_ARROW_COUNTS,
    )
    module = quotient.module_from_integer_matrices(
        [1, 1],
        [("x0", [[1]]), ("x1", [[1]])],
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
        or trace != ((7, 8), (2, 2))
        or pairing[2] != 1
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
    exact = p9666_exact_flat_chart(
        homogeneous_signature=spec["signature"],
        expected_minimal_relation_counts=MINIMAL_RELATION_COUNTS,
        expected_tail_slot_count=43,
        expected_flat_parameter_count=21,
    )
    histogram = {
        degree: sum(
            slot.target_degree == degree for slot in exact.slots
        )
        for degree in range(4, 9)
    }
    if histogram != TAIL_SLOT_HISTOGRAM:
        raise RuntimeError(
            f"the orbit-{orbit_index} tail histogram changed"
        )
    recurrence = _coordinate_recurrence(
        exact.quotient_chart,
        spec["sample_assignments"],
    )
    print(f"orbit {orbit_index}: checking two QPA fibers", flush=True)
    qpa_samples = [
        _qpa_sample(
            orbit_index,
            exact.minimal_relations,
            exact.slots,
            exact.tail_chart,
            assignment,
        )
        for assignment in spec["sample_assignments"]
    ]
    return {
        "profile": {
            "dimension": 36,
            "cartan_matrix": [[8, 9], [9, 10]],
            "arrow_counts": list(P9666_ARROW_COUNTS),
            "quotient_layers": [
                list(layer) for layer in P9666_QUOTIENT_LAYERS
            ],
            "homogeneous_orbit": orbit_index,
            "minimal_relation_counts": [
                list(row) for row in MINIMAL_RELATION_COUNTS
            ],
            "raw_tail_slot_count": len(exact.slots),
            "raw_tail_assignment_count": 1 << len(exact.slots),
            "flat_parameter_count": exact.tail_chart.parameter_count,
            "flat_tail_assignment_count": (
                1 << exact.tail_chart.parameter_count
            ),
        },
        "flat_chart": {
            "first_nonlinear_degree": (
                exact.first_nonlinear_chart.nonlinear_degree
            ),
            "linear_stages": [
                stage.to_dict()
                for stage in exact.first_nonlinear_chart.linear_stages
            ],
            "nonlinear_stage": (
                exact.first_nonlinear_chart.nonlinear_stage.to_dict()
            ),
            "nonlinear_core": (
                exact.first_nonlinear_chart.core.to_dict(
                    include_states=False
                )
            ),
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
        "schema": "p9666-orbits29-30-line-omega2-recurrence-v1",
        "status": "verified-computationally",
        "field": "GF(2)",
        "module_side": "right",
        "path_multiplication": "left-to-right",
        "orbits": records,
        "software": _software(),
        "work_limits": {
            "maximum_active_dimension": (
                P9666_FLAT_CHART_WORK_LIMITS.maximum_active_dimension
            ),
            "maximum_active_assignments": (
                P9666_FLAT_CHART_WORK_LIMITS.maximum_active_assignments
            ),
            "maximum_graph_projection_trials": (
                P9666_FLAT_CHART_WORK_LIMITS.maximum_graph_projection_trials
            ),
            "limits_are_completion_safe": True,
            "limit_miss_is_not_a_closure": True,
        },
        "conclusion": {
            "every_flat_tail_is_recurrence_closed": True,
            "every_flat_algebra_has_infinite_global_dimension": True,
            "homogeneous_orbits_closed": [29, 30],
        },
        "verification_program": str(Path(__file__).resolve()),
        "exact_command": (
            "uv run python "
            "experiments/cartan-determinant-counterexample/"
            "p9666-orbits29-30-line-recurrence/verify.py"
        ),
        "runtime_seconds": time.perf_counter() - started,
    }
    if (
        [record["profile"]["flat_tail_assignment_count"] for record in records]
        != [1 << 21, 1 << 21]
        or any(
            record["recurrence"]["pairing_rank"] != 1
            for record in records
        )
        or any(
            len(record["qpa_oracle_samples"]) != 2 for record in records
        )
    ):
        raise RuntimeError("the consolidated orbit-29--30 certificate changed")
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
                    "pairing_rank": record["recurrence"]["pairing_rank"],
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
