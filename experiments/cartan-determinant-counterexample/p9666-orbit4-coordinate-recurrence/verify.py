#!/usr/bin/env python3
"""Certify ``M_x0 | Omega^4(M_x0)`` on every flat P9666 orbit-4 tail."""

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
    "p9666-orbit4-coordinate-recurrence"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_campaign.known import (  # noqa: E402
    P9666_ORBIT4_HOMOGENEOUS_SIGNATURE,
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
    (0, 3),
    (0, 0),
    (0, 0),
    (0, 0),
    (0, 1),
    (1, 0),
    (0, 0),
)
WORK_LIMITS = GF2FlatChartWorkLimits(
    maximum_active_dimension=22,
    maximum_active_assignments=1 << 22,
    maximum_graph_projection_trials=500_000,
)
MODULE_DIMENSIONS = (1, 1)
MODULE_ARROWS = {
    (0, 0): [[GF2_BOOLEAN_ONE]],
    (0, 1): [[GF2_BOOLEAN_ZERO]],
    (1, 0): [[GF2_BOOLEAN_ZERO]],
    (1, 1): [[GF2_BOOLEAN_ZERO]],
    (1, 2): [[GF2_BOOLEAN_ZERO]],
    (1, 3): [[GF2_BOOLEAN_ZERO]],
}
EXPECTED_SYZYGY_DIMENSIONS = (
    (7, 8),
    (18, 20),
    (32, 36),
    (76, 85),
)
EXPECTED_TOP_MULTIPLICITIES = (
    (2, 1),
    (4, 2),
    (9, 4),
)
EXPECTED_UNIT_RANKS = {"C": 58, "D": 67, "T": 133}
EXPECTED_RESIDUAL_RANK_CAPS = {"C": 4, "D": 2, "T": 0}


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


def _flat_chart():
    minimal = gf2_minimal_bipartite_relation_layers(
        P9666_ORBIT4_HOMOGENEOUS_SIGNATURE,
        ARROWS,
    )
    slots = gf2_same_parity_tail_slots(
        P9666_ORBIT4_HOMOGENEOUS_SIGNATURE,
        minimal,
        ARROWS,
    )
    if (
        tuple((len(left), len(right)) for left, right in minimal)
        != MINIMAL_RELATION_COUNTS
        or len(slots) != 49
    ):
        raise RuntimeError("the orbit-4 literal fixture changed")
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
        raise RuntimeError("orbit 4 lost its degree-seven nonlinear core")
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
            raise RuntimeError("orbit 4 has no complete flat tail")
        chart = restricted
    if chart.parameter_count != 21:
        raise RuntimeError("the orbit-4 final flat chart changed")
    return minimal, slots, first, family, higher_loci, chart


def _symbolic_recurrence(quotient) -> dict[str, object]:
    first = gf2_boolean_cyclic_module_projective_cover(
        chart=quotient,
        module_dimensions=MODULE_DIMENSIONS,
        module_arrows=MODULE_ARROWS,
        generator_vertex=0,
        generator_row=(1,),
    )
    covers = [first.audit.to_dict()]
    top_audits = []
    current_dimensions = first.audit.kernel_dimension_vector
    current_arrows = first.omega1_arrow_matrices
    for expected_dimensions, expected_top in zip(
        EXPECTED_SYZYGY_DIMENSIONS[1:],
        EXPECTED_TOP_MULTIPLICITIES,
        strict=True,
    ):
        top = gf2_boolean_constant_top_generators(
            arrow_counts=ARROWS,
            module_dimensions=current_dimensions,
            module_arrows=current_arrows,
        )
        if top.top_dimension_vector != expected_top:
            raise RuntimeError("an orbit-4 syzygy top multiplicity changed")
        cover = gf2_boolean_module_projective_cover(
            chart=quotient,
            module_dimensions=current_dimensions,
            module_arrows=current_arrows,
            generators_by_vertex={
                vertex: top.generator_rows_by_vertex[vertex]
                for vertex in (0, 1)
            },
        )
        if cover.audit.kernel_dimension_vector != expected_dimensions:
            raise RuntimeError("an orbit-4 syzygy dimension changed")
        top_audits.append(top.to_dict())
        covers.append(cover.audit.to_dict())
        current_dimensions = cover.audit.kernel_dimension_vector
        current_arrows = cover.kernel_arrow_matrices
    if tuple(
        tuple(audit["kernel_dimension_vector"]) for audit in covers
    ) != EXPECTED_SYZYGY_DIMENSIONS:
        raise RuntimeError("the orbit-4 syzygy trace changed")

    blocks = gf2_boolean_coordinate_rank_blocks(
        normalized_forward_arrow=current_arrows[(0, 0)],
        kernel_forward_arrows=(current_arrows[(0, 1)],),
        backward_arrows=tuple(current_arrows[(1, arrow)] for arrow in range(4)),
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
    if (
        unit_ranks != EXPECTED_UNIT_RANKS
        or residual_rank_caps != EXPECTED_RESIDUAL_RANK_CAPS
    ):
        raise RuntimeError("the orbit-4 coordinate-rank reduction changed")
    pairing_rank_lower_bound = (
        unit_ranks["T"]
        - unit_ranks["C"]
        - residual_rank_caps["C"]
        - unit_ranks["D"]
        - residual_rank_caps["D"]
    )
    if reductions["T"].residual_rows or pairing_rank_lower_bound != 2:
        raise RuntimeError("the orbit-4 recurrence lower bound changed")
    return {
        "module": {
            "dimension_vector": list(MODULE_DIMENSIONS),
            "arrow_scalars": {
                "x0": 1,
                "x1": 0,
                "y0": 0,
                "y1": 0,
                "y2": 0,
                "y3": 0,
            },
        },
        "syzygy_depth": 4,
        "syzygy_dimension_vectors": [
            list(vector) for vector in EXPECTED_SYZYGY_DIMENSIONS
        ],
        "top_audits": top_audits,
        "cover_audits": covers,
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
        "conclusion": (
            "M_x0 is a direct summand of Omega^4(M_x0) on every flat tail"
        ),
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
        [1, 1],
        [("x0", [[1]])],
    )
    target = module
    trace = []
    for depth in range(1, 5):
        target = target.first_syzygy()
        trace.append(tuple(int(value) for value in target.dimension_vector))
    if tuple(trace) != EXPECTED_SYZYGY_DIMENSIONS:
        raise RuntimeError("QPA disagrees with the symbolic syzygy trace")
    hom_dimensions = _composition_pairing_rank(module, target)
    if hom_dimensions[2] < 2:
        raise RuntimeError("QPA disagrees with the symbolic recurrence bound")
    return {
        "assignment": assignment,
        "tail_bits": tail_bits,
        "quotient_dimension": int(quotient.dimension()),
        "syzygy_dimension_vectors": [list(vector) for vector in trace],
        "hom_from_dimension": hom_dimensions[0],
        "hom_to_dimension": hom_dimensions[1],
        "composition_pairing_rank": hom_dimensions[2],
        "direct_summand": bool(module.is_direct_summand_of(target)),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()
    started = time.perf_counter()
    print("constructing exact orbit-4 flat chart", flush=True)
    minimal, slots, first, family, higher_loci, chart = _flat_chart()
    quotient = gf2_boolean_filtered_quotient_chart(
        arrow_counts=ARROWS,
        minimal_relations=minimal,
        slots=slots,
        tail_expressions=chart.tail_expressions,
        max_degree=9,
    )
    if len(quotient.basis) != 36:
        raise RuntimeError("the orbit-4 quotient dimension changed")
    print("constructing four exact symbolic projective covers", flush=True)
    recurrence = _symbolic_recurrence(quotient)
    print("checking two fibers independently with QPA", flush=True)
    qpa_samples = [
        _qpa_sample(minimal, slots, chart, assignment)
        for assignment in (0, (1 << chart.parameter_count) - 1)
    ]
    if not all(sample["direct_summand"] for sample in qpa_samples):
        raise RuntimeError("a QPA oracle sample rejected the recurrence")
    certificate = {
        "schema": "p9666-orbit4-coordinate-omega4-recurrence-v1",
        "status": "verified-computationally",
        "field": "GF(2)",
        "module_side": "right",
        "path_multiplication": "left-to-right",
        "profile": {
            "dimension": 36,
            "cartan_matrix": [[8, 9], [9, 10]],
            "arrow_counts": list(ARROWS),
            "quotient_layers": [list(layer) for layer in LAYERS],
            "homogeneous_orbit": 4,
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
        "software": _software(),
        "runtime_seconds": time.perf_counter() - started,
    }
    args.output_dir.mkdir(parents=True, exist_ok=True)
    output = args.output_dir / "certificate.json"
    output.write_text(json.dumps(certificate, indent=2) + "\n", encoding="utf-8")
    print(
        {
            "output": str(output),
            "flat_tails": 1 << chart.parameter_count,
            "pairing_rank_lower_bound": recurrence[
                "pairing_rank_lower_bound"
            ],
            "qpa_pairing_ranks": [
                sample["composition_pairing_rank"] for sample in qpa_samples
            ],
            "runtime_seconds": certificate["runtime_seconds"],
        },
        flush=True,
    )


if __name__ == "__main__":
    main()
