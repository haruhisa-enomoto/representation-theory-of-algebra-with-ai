#!/usr/bin/env python3
"""Reproduce the exact P9666 orbit-73 recurrence certificate.

The program derives the first nonlinear flat chart, extends it by the free
degree-eight tail coordinates, and performs one complete symbolic quotient
audit through degree nine.  It then derives the actual minimal presentation of
``Omega(M_x1)``, restricts the regular action to ``Omega^2(M_x1)``, and checks
the coordinate-pairing rank on the whole ``2^21`` flat family.  A homogeneous
QPA calculation is retained as an independent oracle.
"""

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
    ROOT / "data/cartan-determinant-counterexample/p9666-orbit73-recurrence"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_campaign.known import (  # noqa: E402
    P9666_ORBIT73_HOMOGENEOUS_SIGNATURE,
)
from lib.cartan_rank_two.filtered_tail_charts import (  # noqa: E402
    GF2FlatChartWorkLimits,
    gf2_first_nonlinear_flat_chart,
)
from lib.cartan_rank_two.gf2 import gf2_canonical_basis  # noqa: E402
from lib.cartan_rank_two.qpa import (  # noqa: E402
    gf2_multi_filtered_bipartite_qpa_quotient,
)
from lib.cartan_rank_two.symbolic_recurrence import (  # noqa: E402
    GF2BooleanUnitReduction,
    gf2_boolean_coordinate_module_omega2_presentation,
    gf2_boolean_coordinate_rank_blocks,
    gf2_boolean_filtered_quotient_chart,
    gf2_boolean_tail_graph_chart,
    gf2_boolean_unit_reduce,
)

import fixture  # noqa: E402


MAX_DEGREE = 9
GRAPH_PARAMETER_COUNT = 8
WORK_LIMITS = GF2FlatChartWorkLimits(
    maximum_active_dimension=17,
    maximum_active_assignments=1 << 17,
    maximum_graph_projection_trials=30_000,
)
EXPECTED_RELATION_AUDIT = {
    "relation_multiple_count": 157_271,
    "selected_basis_row_count": 37_412,
    "dependent_row_count": 119_859,
    "nontrivial_dependent_tail_residual_count": 9_747,
    "all_dependent_tail_residuals_reduce_to_zero": True,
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
                value = 0
            elif composition == identity:
                value = 1
            else:
                raise RuntimeError("a composition left End(M_x1)=GF(2)")
            encoded |= value << index
        rows.append(encoded)
    return len(forward), len(backward), len(gf2_canonical_basis(rows))


def _qpa_oracle() -> dict[str, object]:
    quotient = gf2_multi_filtered_bipartite_qpa_quotient(
        fixture.MINIMAL_RELATION_LAYERS,
        (),
        0,
        fixture.ARROWS,
    )
    module = quotient.module_from_integer_matrices(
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
    endomorphisms = module.hom_basis_to(module)
    if endomorphisms is None:
        raise RuntimeError("QPA rejected End(M_x1)")
    cover0 = module.projective_cover()
    omega1 = cover0.kernel()
    cover1 = omega1.projective_cover()
    omega2 = cover1.kernel()
    hom_forward, hom_backward, pairing_rank = _composition_pairing_rank(
        module,
        omega2,
    )
    if (
        int(quotient.dimension()) != 36
        or [int(value) for value in module.dimension_vector] != [1, 1]
        or len(endomorphisms) != 1
        or [int(value) for value in cover0.source.dimension_vector] != [8, 9]
        or [int(value) for value in omega1.dimension_vector] != [7, 8]
        or [int(value) for value in cover1.source.dimension_vector] != [17, 19]
        or [int(value) for value in omega2.dimension_vector] != [10, 11]
        or (hom_forward, hom_backward) != (2, 2)
        or pairing_rank != 1
    ):
        raise RuntimeError("the orbit-73 homogeneous QPA oracle changed")
    return {
        "quotient_dimension": 36,
        "module_dimension_vector": [1, 1],
        "endomorphism_dimension": 1,
        "P0_dimension_vector": [8, 9],
        "omega1_dimension_vector": [7, 8],
        "P1_dimension_vector": [17, 19],
        "omega2_dimension_vector": [10, 11],
        "hom_dimensions": [hom_forward, hom_backward],
        "composition_pairing_rank": pairing_rank,
    }


def _reduction_record(
    reduction: GF2BooleanUnitReduction,
) -> dict[str, object]:
    return {
        "unit_rank": reduction.unit_rank,
        "summary": reduction.summary(),
        "residual_rows": reduction.serialized_rows(),
        "residual_columns": list(reduction.residual_columns),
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


def _assert_exact_record(record: dict[str, object]) -> None:
    flat = record["flat_chart"]
    core = flat["degree7"]
    graph = flat["graph"]
    quotient = record["quotient"]
    presentation = record["presentation"]
    omega2 = record["omega2"]
    if (
        record["source"] != fixture.source_block()
        or [stage.get("output_parameter_dimension") for stage in flat["linear_stages"]]
        != [18, 8, 26]
        or [stage["degree"] for stage in flat["linear_stages"]] != [4, 5, 6]
        or flat["nonlinear_stage"]["degree"] != 7
        or flat["nonlinear_stage"].get("output_parameter_dimension") is not None
        or core["active_parameter_dimension"] != 17
        or core["inactive_parameter_dimension"] != 9
        or core["flat_active_state_count"] != 256
        or core["rank_distribution"]
        != {
            "10": 256,
            "11": 6_656,
            "12": 38_656,
            "13": 85_504,
        }
        or graph["input_dimension"] != 8
        or graph["input_coordinates"] != [0, 1, 2, 3, 4, 5, 10, 13]
        or graph["maximum_anf_degree"] != 2
        or graph["projection_trials"] != 37
        or flat["flat_parameter_count"] != 21
        or flat["flat_tail_count"] != 1 << 21
        or quotient["dimension"] != 36
        or quotient["layer_dimensions"]
        != {
            "0": 2,
            "1": 6,
            "2": 7,
            "3": 5,
            "4": 4,
            "5": 4,
            "6": 4,
            "7": 3,
            "8": 1,
            "9": 0,
        }
        or quotient["relation_echelon_audit"] != EXPECTED_RELATION_AUDIT
        or presentation["quadratic_generator_word"] != [1, 1]
        or presentation["quadratic_generator_word_index"] != 5
        or presentation["presentation_map_rank_vector"] != [7, 8]
        or presentation["kernel_dimension_vector"] != [10, 11]
        or not presentation["is_minimal_projective_presentation_of_omega1"]
        or omega2["dimension_vector"] != [10, 11]
        or omega2["coordinate_rank_blocks"]
        != {
            "C": {
                "unit_rank": 8,
                "summary": {
                    "nonzero_rows": 0,
                    "nonzero_columns": 0,
                    "nonzero_entries": 0,
                    "distinct_nonzero_entries": 0,
                    "maximum_entry_anf_degree": -1,
                    "maximum_entry_monomial_count": 0,
                },
                "residual_rows": [],
                "residual_columns": [],
            },
            "D": {
                "unit_rank": 9,
                "summary": {
                    "nonzero_rows": 0,
                    "nonzero_columns": 0,
                    "nonzero_entries": 0,
                    "distinct_nonzero_entries": 0,
                    "maximum_entry_anf_degree": -1,
                    "maximum_entry_monomial_count": 0,
                },
                "residual_rows": [],
                "residual_columns": [],
            },
            "T": {
                "unit_rank": 18,
                "summary": {
                    "nonzero_rows": 0,
                    "nonzero_columns": 0,
                    "nonzero_entries": 0,
                    "distinct_nonzero_entries": 0,
                    "maximum_entry_anf_degree": -1,
                    "maximum_entry_monomial_count": 0,
                },
                "residual_rows": [],
                "residual_columns": [],
            },
        }
        or omega2["pairing_rank"] != 1
        or record["qpa_homogeneous_oracle"]["composition_pairing_rank"] != 1
        or record["conclusion"]
        != {
            "flat_tail_count": 1 << 21,
            "pairing_rank": 1,
            "M_x1_is_a_direct_summand_of_omega2_M_x1": True,
            "all_algebras_in_the_family_have_infinite_global_dimension": True,
        }
    ):
        raise RuntimeError("the orbit-73 recurrence certificate changed")


def produce_record() -> dict[str, object]:
    started = time.perf_counter()
    if fixture.SIGNATURE != P9666_ORBIT73_HOMOGENEOUS_SIGNATURE:
        raise RuntimeError("the maintained and production fingerprints differ")
    print("orbit 73: deriving exact degree-7 flat graph", flush=True)
    first = gf2_first_nonlinear_flat_chart(
        arrows=fixture.ARROWS,
        quotient_layers=fixture.LAYERS,
        minimal_relations=fixture.MINIMAL_RELATION_LAYERS,
        slots=fixture.slots(),
        first_degree=4,
        last_degree=7,
        limits=WORK_LIMITS,
    )
    if first is None or first.nonlinear_degree != 7:
        raise RuntimeError("orbit 73 did not reach its degree-seven core")
    family = gf2_boolean_tail_graph_chart(
        slots=fixture.slots(),
        active_tail_basis=first.core.active_tail_basis,
        inactive_tail_basis=first.core.inactive_tail_basis,
        flat_active_states=first.core.flat_active_states,
        graph_input_dimension=GRAPH_PARAMETER_COUNT,
        free_target_degrees=(8,),
        limits=WORK_LIMITS,
    )
    if family.parameter_count != fixture.FLAT_PARAMETER_COUNT:
        raise RuntimeError("the orbit-73 flat-chart dimension changed")

    print("orbit 73: building one complete degree-9 quotient chart", flush=True)
    chart = gf2_boolean_filtered_quotient_chart(
        arrow_counts=fixture.ARROWS,
        minimal_relations=fixture.MINIMAL_RELATION_LAYERS,
        slots=fixture.slots(),
        tail_expressions=family.tail_expressions,
        max_degree=MAX_DEGREE,
    )
    layer_counts = Counter(degree for _start, degree, _word in chart.basis)

    print("orbit 73: deriving and checking the actual presentation", flush=True)
    coordinate = gf2_boolean_coordinate_module_omega2_presentation(
        chart=chart,
        minimal_relations=fixture.MINIMAL_RELATION_LAYERS,
        forward_arrow_scalars=(0, 1),
        backward_arrow_scalars=(0, 0, 0, 0),
    )
    omega2_arrows = coordinate.omega2_arrow_matrices
    blocks = gf2_boolean_coordinate_rank_blocks(
        normalized_forward_arrow=omega2_arrows[
            (0, coordinate.normalized_forward_arrow_index)
        ],
        kernel_forward_arrows=tuple(
            omega2_arrows[(0, index)]
            for index in coordinate.kernel_forward_arrow_indices
        ),
        backward_arrows=tuple(
            omega2_arrows[(1, index)] for index in range(fixture.ARROWS[1])
        ),
    )
    reductions = {
        name: gf2_boolean_unit_reduce(matrix)
        for name, matrix in (
            ("C", blocks.C),
            ("D", blocks.D),
            ("T", blocks.T),
        )
    }
    if any(reduction.residual_rows for reduction in reductions.values()):
        raise RuntimeError("orbit 73 retained a coordinate-rank residual")
    pairing_rank = (
        reductions["T"].unit_rank
        - reductions["C"].unit_rank
        - reductions["D"].unit_rank
    )
    if pairing_rank <= 0:
        raise RuntimeError("the orbit-73 coordinate pairing vanished")

    print("orbit 73: running the independent homogeneous QPA oracle", flush=True)
    qpa_oracle = _qpa_oracle()
    presentation = {
        **coordinate.audit.to_dict(),
        "presentation_generator_prefixes": ["x1*y1", "x0"],
        "quadratic_quotient_dimension": (
            coordinate.quadratic_complement.quotient_dimension
        ),
        "annihilating_arrow_multiple_dimension": (
            coordinate.quadratic_complement.annihilating_arrow_multiple_dimension
        ),
        "quadratic_complement_dimension": (
            coordinate.quadratic_complement.complement_dimension
        ),
        "quadratic_generator_word": list(
            coordinate.quadratic_complement.complement_word
        ),
        "quadratic_generator_word_index": (
            coordinate.quadratic_complement.complement_word_index
        ),
    }
    record = {
        "schema": "p9666-orbit73-syzygy-recurrence-v1",
        "status": "verified-computationally",
        "source": fixture.source_block(),
        "work_limits": {
            "maximum_active_dimension": (WORK_LIMITS.maximum_active_dimension),
            "maximum_active_assignments": (WORK_LIMITS.maximum_active_assignments),
            "maximum_graph_projection_trials": (
                WORK_LIMITS.maximum_graph_projection_trials
            ),
            "limits_are_completion_safe": True,
            "limit_miss_is_not_a_closure": True,
        },
        "flat_chart": {
            "linear_stages": [stage.to_dict() for stage in first.linear_stages],
            "nonlinear_stage": first.nonlinear_stage.to_dict(),
            "last_linear_basis_dimension": (first.last_linear_basis_dimension),
            "degree7": first.core.to_dict(include_states=False),
            "graph": {
                "ambient_dimension": (family.active_graph.ambient_dimension),
                "input_dimension": family.active_graph.input_dimension,
                "input_coordinates": list(family.active_graph.input_coordinates),
                "maximum_anf_degree": (family.active_graph.maximum_anf_degree),
                "projection_trials": (family.active_graph.projection_trials),
            },
            "inactive_degree7_parameter_count": (family.inactive_parameter_count),
            "degree7_graph_parameter_count": (family.graph_parameter_count),
            "degree8_free_parameter_count": (family.free_tail_parameter_count),
            "raw_tail_assignment_count": 1 << len(fixture.slots()),
            "flat_parameter_count": family.parameter_count,
            "flat_tail_count": 1 << family.parameter_count,
            "higher_flatness_audit": (
                "one complete Boolean quotient identity through degree nine"
            ),
        },
        "quotient": {
            "dimension": len(chart.basis),
            "layer_dimensions": {
                str(degree): layer_counts[degree] for degree in range(MAX_DEGREE + 1)
            },
            "relation_echelon_audit": chart.audit.to_dict(),
        },
        "presentation": presentation,
        "omega2": {
            "dimension_vector": [
                len(coordinate.kernels[0].rows),
                len(coordinate.kernels[1].rows),
            ],
            "coordinate_rank_blocks": {
                name: _reduction_record(reduction)
                for name, reduction in reductions.items()
            },
            "pairing_rank": pairing_rank,
        },
        "qpa_homogeneous_oracle": qpa_oracle,
        "software": _software(),
        "verification_program": str(Path(__file__).resolve()),
        "exact_command": (
            "uv run python "
            "experiments/cartan-determinant-counterexample/"
            "p9666-orbit73-recurrence/verify.py"
        ),
        "conclusion": {
            "flat_tail_count": 1 << family.parameter_count,
            "pairing_rank": pairing_rank,
            "M_x1_is_a_direct_summand_of_omega2_M_x1": True,
            "all_algebras_in_the_family_have_infinite_global_dimension": True,
        },
        "verification_seconds": time.perf_counter() - started,
    }
    _assert_exact_record(record)
    return record


def verify(output_dir: Path) -> Path:
    record = produce_record()
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "certificate.json"
    path.write_text(
        json.dumps(record, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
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
    path = verify(args.output_dir)
    print(path)


if __name__ == "__main__":
    main()
