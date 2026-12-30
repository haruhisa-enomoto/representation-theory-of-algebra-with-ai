#!/usr/bin/env python3
"""Certify binary coordinate recurrences for P9666 orbits 17 through 21."""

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
    "p9666-orbits17-21-coordinate-recurrence"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_campaign.known import (  # noqa: E402
    P9666_ORBIT17_HOMOGENEOUS_SIGNATURE,
    P9666_ORBIT18_HOMOGENEOUS_SIGNATURE,
    P9666_ORBIT19_HOMOGENEOUS_SIGNATURE,
    P9666_ORBIT20_HOMOGENEOUS_SIGNATURE,
    P9666_ORBIT21_HOMOGENEOUS_SIGNATURE,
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
    gf2_boolean_coordinate_module_omega2_presentation,
    gf2_boolean_coordinate_rank_blocks,
    gf2_boolean_evaluate,
    gf2_boolean_filtered_flat_rank_locus,
    gf2_boolean_filtered_quotient_chart,
    gf2_boolean_matrix_rank_at,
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
    17: P9666_ORBIT17_HOMOGENEOUS_SIGNATURE,
    18: P9666_ORBIT18_HOMOGENEOUS_SIGNATURE,
    19: P9666_ORBIT19_HOMOGENEOUS_SIGNATURE,
    20: P9666_ORBIT20_HOMOGENEOUS_SIGNATURE,
    21: P9666_ORBIT21_HOMOGENEOUS_SIGNATURE,
}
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
EXPECTED_FIRST_CORE = {
    17: {
        "active_parameter_dimension": 17,
        "inactive_parameter_dimension": 11,
        "flat_active_state_count": 256,
        "flat_prefix_count": 1 << 19,
        "final_parameter_count": 21,
    },
    18: {
        "active_parameter_dimension": 16,
        "inactive_parameter_dimension": 12,
        "flat_active_state_count": 256,
        "flat_prefix_count": 1 << 20,
        "final_parameter_count": 23,
    },
    19: {
        "active_parameter_dimension": 17,
        "inactive_parameter_dimension": 11,
        "flat_active_state_count": 256,
        "flat_prefix_count": 1 << 19,
        "final_parameter_count": 21,
    },
    20: {
        "active_parameter_dimension": 16,
        "inactive_parameter_dimension": 12,
        "flat_active_state_count": 256,
        "flat_prefix_count": 1 << 20,
        "final_parameter_count": 23,
    },
    21: {
        "active_parameter_dimension": 17,
        "inactive_parameter_dimension": 11,
        "flat_active_state_count": 256,
        "flat_prefix_count": 1 << 19,
        "final_parameter_count": 21,
    },
}
EXPECTED_BLOCKS = {
    17: {
        "unit_ranks": (6, 7, 16),
        "residuals": {
            "C": [
                {
                    "row": 0,
                    "entries": {
                        "10": [512, 8193, 8224, 286720, 1089536],
                    },
                }
            ],
            "D": [],
            "T": [],
        },
        "residual_rank_caps": {"C": 1, "D": 0, "T": 0},
        "pairing_rank_lower_bound": 2,
        "sample_assignments": (0, 1 << 9),
        "sample_pairing_ranks": {2, 3},
    },
    18: {
        "unit_ranks": (7, 7, 17),
        "residuals": {
            "C": [
                {
                    "row": 0,
                    "entries": {
                        "20": [1, 256, 1081344, 2228224],
                    },
                }
            ],
            "D": [
                {"row": 0, "entries": {"8": [2, 512]}},
                {"row": 1, "entries": {"8": [1024]}},
            ],
            "T": [],
        },
        "residual_rank_caps": {"C": 1, "D": 1, "T": 0},
        "pairing_rank_lower_bound": 1,
        "sample_assignments": (0, 3),
        "sample_pairing_ranks": {1, 3},
    },
    19: {
        "unit_ranks": (6, 7, 16),
        "residuals": {
            "C": [
                {
                    "row": 0,
                    "entries": {
                        "10": [1024, 8256, 8448, 270336, 565248],
                    },
                }
            ],
            "D": [],
            "T": [],
        },
        "residual_rank_caps": {"C": 1, "D": 0, "T": 0},
        "pairing_rank_lower_bound": 2,
        "sample_assignments": (0, 1 << 10),
        "sample_pairing_ranks": {2, 3},
    },
    20: {
        "unit_ranks": (7, 7, 17),
        "residuals": {
            "C": [
                {
                    "row": 0,
                    "entries": {
                        "20": [64, 128, 256, 1081344, 2228224],
                    },
                }
            ],
            "D": [
                {"row": 0, "entries": {"8": [2, 512]}},
                {"row": 1, "entries": {"8": [1024]}},
            ],
            "T": [],
        },
        "residual_rank_caps": {"C": 1, "D": 1, "T": 0},
        "pairing_rank_lower_bound": 1,
        "sample_assignments": (0, (1 << 1) | (1 << 6)),
        "sample_pairing_ranks": {1, 3},
    },
    21: {
        "unit_ranks": (6, 7, 16),
        "residuals": {
            "C": [
                {
                    "row": 0,
                    "entries": {
                        "10": [512, 8208],
                    },
                }
            ],
            "D": [],
            "T": [],
        },
        "residual_rank_caps": {"C": 1, "D": 0, "T": 0},
        "pairing_rank_lower_bound": 2,
        "sample_assignments": (0, 1 << 9),
        "sample_pairing_ranks": {2, 3},
    },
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
        or len(slots) != 46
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


def _coordinate_record(
    *,
    orbit_index: int,
    quotient,
    minimal,
) -> tuple[dict[str, object], object]:
    presentation = gf2_boolean_coordinate_module_omega2_presentation(
        chart=quotient,
        minimal_relations=minimal,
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
    expected = EXPECTED_BLOCKS[orbit_index]
    unit_ranks = tuple(
        reductions[name].unit_rank for name in ("C", "D", "T")
    )
    residuals = {
        name: reductions[name].serialized_rows() for name in ("C", "D", "T")
    }
    if (
        unit_ranks != expected["unit_ranks"]
        or residuals != expected["residuals"]
        or presentation.audit.kernel_dimension_vector != (10, 11)
    ):
        raise RuntimeError(f"the orbit-{orbit_index} coordinate blocks changed")
    unit_excess = unit_ranks[2] - unit_ranks[0] - unit_ranks[1]
    caps = expected["residual_rank_caps"]
    lower_bound = unit_excess - caps["C"] - caps["D"]
    if lower_bound != expected["pairing_rank_lower_bound"] or lower_bound <= 0:
        raise RuntimeError(f"the orbit-{orbit_index} rank lower bound changed")
    return (
        {
            "module": "M_x1",
            "module_dimension_vector": [1, 1],
            "omega2_dimension_vector": list(
                presentation.audit.kernel_dimension_vector
            ),
            "rank_blocks": {
                name: {
                    "unit_rank": reductions[name].unit_rank,
                    "residual_rows": reductions[name].serialized_rows(),
                    "residual_rank_upper_bound": caps[name],
                }
                for name in ("C", "D", "T")
            },
            "unit_rank_excess": unit_excess,
            "pairing_rank_lower_bound": lower_bound,
            "recurrence": "M_x1 is a direct summand of Omega^2(M_x1)",
        },
        blocks,
    )


def _qpa_sample(
    *,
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
        raise RuntimeError("QPA rejected the endomorphism calculation")
    cover0 = module.projective_cover()
    omega1 = cover0.kernel()
    cover1 = omega1.projective_cover()
    omega2 = cover1.kernel()
    pairing = list(_composition_pairing_rank(module, omega2))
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
        "syzygy_dimension_trace": [
            list(map(int, omega1.dimension_vector)),
            list(map(int, omega2.dimension_vector)),
        ],
        "hom_dimensions_and_pairing_rank": pairing,
    }
    if (
        record["quotient_dimension"] != 36
        or record["module_dimension_vector"] != [1, 1]
        or record["endomorphism_dimension"] != 1
        or record["projective_cover_dimension_vector"] != [8, 9]
        or record["syzygy_dimension_trace"] != [[7, 8], [10, 11]]
        or len(pairing) != 3
        or pairing[2] != expected_pairing_rank
    ):
        raise RuntimeError(
            f"an orbit-{orbit_index} QPA oracle changed: {record!r}"
        )
    return record


def _one(orbit_index: int) -> dict[str, object]:
    minimal, slots, first, family, higher_loci, chart = _flat_chart(orbit_index)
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
        raise RuntimeError(f"the orbit-{orbit_index} quotient chart changed")
    recurrence, blocks = _coordinate_record(
        orbit_index=orbit_index,
        quotient=quotient,
        minimal=minimal,
    )
    expected = EXPECTED_BLOCKS[orbit_index]
    sample_ranks = []
    qpa_samples = []
    for assignment in expected["sample_assignments"]:
        pairing_rank = (
            gf2_boolean_matrix_rank_at(blocks.T, assignment)
            - gf2_boolean_matrix_rank_at(blocks.C, assignment)
            - gf2_boolean_matrix_rank_at(blocks.D, assignment)
        )
        sample_ranks.append(pairing_rank)
        qpa_samples.append(
            _qpa_sample(
                orbit_index=orbit_index,
                minimal=minimal,
                slots=slots,
                chart=chart,
                assignment=assignment,
                expected_pairing_rank=pairing_rank,
            )
        )
    if set(sample_ranks) != expected["sample_pairing_ranks"]:
        raise RuntimeError(f"the orbit-{orbit_index} sample strata changed")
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
    records = {
        record["source"]["homogeneous_orbit_index"]: record
        for record in output["orbits"]
    }
    if (
        output["schema"] != "p9666-orbits17-21-coordinate-recurrence-v1"
        or output["status"] != "verified-computationally"
        or set(records) != {17, 18, 19, 20, 21}
        or records[17]["flat_chart"]["flat_tail_count"] != 1 << 21
        or records[18]["flat_chart"]["flat_tail_count"] != 1 << 23
        or records[19]["flat_chart"]["flat_tail_count"] != 1 << 21
        or records[20]["flat_chart"]["flat_tail_count"] != 1 << 23
        or records[21]["flat_chart"]["flat_tail_count"] != 1 << 21
        or records[17]["recurrence"]["pairing_rank_lower_bound"] != 2
        or records[18]["recurrence"]["pairing_rank_lower_bound"] != 1
        or records[19]["recurrence"]["pairing_rank_lower_bound"] != 2
        or records[20]["recurrence"]["pairing_rank_lower_bound"] != 1
        or records[21]["recurrence"]["pairing_rank_lower_bound"] != 2
        or any(len(records[index]["qpa_oracle_samples"]) != 2 for index in records)
        or not all(
            record["conclusion"]["homogeneous_orbit_closed"]
            for record in records.values()
        )
    ):
        raise RuntimeError("the P9666 orbit-17/21 certificate changed")


def produce_record() -> dict[str, object]:
    """Recompute and return both exact recurrence certificates."""

    started = time.perf_counter()
    records = []
    for orbit_index in (17, 18, 19, 20, 21):
        print(f"orbit {orbit_index}: exact flat chart and recurrence", flush=True)
        records.append(_one(orbit_index))
    output = {
        "schema": "p9666-orbits17-21-coordinate-recurrence-v1",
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
            "p9666-orbits17-21-coordinate-recurrence/verify.py"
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
                    "pairing_rank_lower_bound": record["recurrence"][
                        "pairing_rank_lower_bound"
                    ],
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
