#!/usr/bin/env python3
"""Certify a fixed brick recurrence on every binary P9666 orbit-24 tail."""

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
    "p9666-orbit24-thin-recurrence"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_campaign.known import (  # noqa: E402
    P9666_ORBIT24_HOMOGENEOUS_SIGNATURE,
)
from lib.cartan_rank_two.filtered_tail_charts import (  # noqa: E402
    GF2FlatChartWorkLimits,
    gf2_first_nonlinear_flat_chart,
)
from lib.cartan_rank_two.filtered_tail_rank import (  # noqa: E402
    gf2_same_parity_tail_slots,
)
from lib.cartan_rank_two.flags import (  # noqa: E402
    bipartite_words,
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
    gf2_boolean_brick_split_pairing,
    gf2_boolean_evaluate,
    gf2_boolean_filtered_flat_rank_locus,
    gf2_boolean_filtered_quotient_chart,
    gf2_boolean_left_kernel_basis,
    gf2_boolean_matrix_multiply,
    gf2_boolean_restrict_left_kernel_action,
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
SIGNATURE = P9666_ORBIT24_HOMOGENEOUS_SIGNATURE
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
MINIMAL_RELATIONS = gf2_minimal_bipartite_relation_layers(
    SIGNATURE,
    ARROWS,
)
SLOTS = gf2_same_parity_tail_slots(
    SIGNATURE,
    MINIMAL_RELATIONS,
    ARROWS,
)
TAIL_SLOT_HISTOGRAM = {
    4: 18,
    5: 2,
    6: 18,
    7: 1,
    8: 4,
}
MAX_DEGREE = 9
FULL_FLAT_ORIGINAL_PARAMETERS = tuple(range(1, 23))
STRATUM_ORIGINAL_PARAMETERS = tuple(
    parameter for parameter in FULL_FLAT_ORIGINAL_PARAMETERS if parameter != 7
)
WORK_LIMITS = GF2FlatChartWorkLimits(
    maximum_active_dimension=20,
    maximum_active_assignments=1 << 20,
    maximum_graph_projection_trials=300_000,
)
EXPECTED_RELATION_AUDIT = {
    "relation_multiple_count": 161_200,
    "selected_basis_row_count": 37_412,
    "dependent_row_count": 123_788,
    "nontrivial_dependent_tail_residual_count": 9_776,
    "all_dependent_tail_residuals_reduce_to_zero": True,
}
EXPECTED_DEGREE7_DISTRIBUTION = (
    (10, 256),
    (11, 4_352),
    (12, 16_896),
    (13, 44_032),
)
EXPECTED_HIGHER_ACTIVE_PARAMETERS = (
    0,
    11,
    12,
    13,
    14,
    15,
    16,
    17,
    18,
)
EXPECTED_HIGHER_DISTRIBUTION = ((18, 256), (19, 256))

MODULE_DIMENSIONS = (2, 2)
MODULE_ARROWS = {
    (0, 0): ((0, 1), (0, 1)),
    (0, 1): ((1, 0), (0, 0)),
    (1, 0): ((0, 1), (0, 0)),
    (1, 1): ((0, 0), (0, 0)),
    (1, 2): ((0, 0), (0, 0)),
    (1, 3): ((0, 0), (0, 0)),
}
TOP_GENERATOR = (1, 0)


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
                raise RuntimeError("a QPA composition is nonscalar on the brick")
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


def _source() -> dict[str, object]:
    return {
        "profile": "D36-S042-(2,4)-P9666",
        "homogeneous_orbit_index": 24,
        "homogeneous_signature": [
            [list(component) for component in layer] for layer in SIGNATURE
        ],
        "field": "GF(2)",
        "arrows": list(ARROWS),
        "quotient_layer_dimensions": [list(layer) for layer in LAYERS],
        "minimal_relation_counts": [
            list(layer) for layer in MINIMAL_RELATION_COUNTS
        ],
        "tail_slot_count": len(SLOTS),
        "raw_tail_assignment_count": 1 << len(SLOTS),
        "tail_slot_target_degree_histogram": {
            str(degree): count for degree, count in TAIL_SLOT_HISTOGRAM.items()
        },
        "module_side": "right",
        "path_multiplication": "left-to-right",
    }


def _polynomial(value: int) -> GF2BooleanPolynomial:
    return GF2_BOOLEAN_ONE if value else GF2_BOOLEAN_ZERO


def _constant_matrix(rows: tuple[tuple[int, ...], ...]) -> GF2BooleanMatrix:
    return [[_polynomial(value) for value in row] for row in rows]


def _row_times_constant(
    row: tuple[int, ...],
    matrix: tuple[tuple[int, ...], ...],
) -> tuple[int, ...]:
    return tuple(
        sum(row[middle] * matrix[middle][column] for middle in range(len(row)))
        % 2
        for column in range(len(matrix[0]))
    )


def _module_path_value(word: tuple[int, ...]) -> tuple[int, ...]:
    row = TOP_GENERATOR
    endpoint = 0
    for arrow in word:
        row = _row_times_constant(row, MODULE_ARROWS[(endpoint, arrow)])
        endpoint = 1 - endpoint
    return row


def _constant_path_matrix(
    start: int,
    word: tuple[int, ...],
) -> GF2BooleanMatrix:
    answer = [
        [
            GF2_BOOLEAN_ONE if row == column else GF2_BOOLEAN_ZERO
            for column in range(MODULE_DIMENSIONS[start])
        ]
        for row in range(MODULE_DIMENSIONS[start])
    ]
    endpoint = start
    for arrow in word:
        answer = gf2_boolean_matrix_multiply(
            answer,
            _constant_matrix(MODULE_ARROWS[(endpoint, arrow)]),
        )
        endpoint = 1 - endpoint
    return answer


def _submatrix(
    matrix: GF2BooleanMatrix,
    rows: tuple[int, ...],
    columns: tuple[int, ...],
) -> GF2BooleanMatrix:
    return [[matrix[row][column] for column in columns] for row in rows]


def _polynomial_label(
    polynomial: GF2BooleanPolynomial,
    original_parameters: tuple[int, ...],
) -> str:
    terms = []
    for monomial in sorted(polynomial):
        if monomial == 0:
            terms.append("1")
            continue
        terms.append(
            "*".join(
                f"z{original_parameters[parameter]}"
                for parameter in range(len(original_parameters))
                if monomial >> parameter & 1
            )
        )
    return "+".join(terms) if terms else "0"


def _assert_higher_locus(locus: Any) -> None:
    expected_flat = tuple(
        assignment
        for assignment in range(1 << len(EXPECTED_HIGHER_ACTIVE_PARAMETERS))
        if not (assignment & 1)
    )
    if (
        locus.active_parameters != EXPECTED_HIGHER_ACTIVE_PARAMETERS
        or locus.rank_distribution != EXPECTED_HIGHER_DISTRIBUTION
        or locus.stable_rank != 116
        or locus.target_residual_rank != 18
        or locus.flat_active_assignments != expected_flat
        or locus.flat_full_assignment_count != 1 << 22
    ):
        raise RuntimeError("the orbit-24 higher flat locus changed")


def _full_flat_family() -> tuple[Any, tuple[GF2BooleanPolynomial, ...], list[Any]]:
    first = gf2_first_nonlinear_flat_chart(
        arrows=ARROWS,
        quotient_layers=LAYERS,
        minimal_relations=MINIMAL_RELATIONS,
        slots=SLOTS,
        first_degree=4,
        last_degree=7,
        limits=WORK_LIMITS,
    )
    if first is None or first.nonlinear_degree != 7:
        raise RuntimeError("orbit 24 did not reach its degree-seven core")
    family = gf2_boolean_tail_graph_chart(
        slots=SLOTS,
        active_tail_basis=first.core.active_tail_basis,
        inactive_tail_basis=first.core.inactive_tail_basis,
        flat_active_states=first.core.flat_active_states,
        graph_input_dimension=8,
        free_target_degrees=(8,),
        limits=WORK_LIMITS,
    )
    higher_loci = []
    for degree in (8, 9):
        locus = gf2_boolean_filtered_flat_rank_locus(
            arrow_counts=ARROWS,
            minimal_relations=MINIMAL_RELATIONS,
            slots=SLOTS,
            tail_expressions=family.tail_expressions,
            parameter_count=family.parameter_count,
            degree=degree,
            expected_quotient_dimension=36,
            limits=WORK_LIMITS,
        )
        _assert_higher_locus(locus)
        higher_loci.append(locus)
    if (
        higher_loci[0].active_parameters != higher_loci[1].active_parameters
        or higher_loci[0].flat_active_assignments
        != higher_loci[1].flat_active_assignments
    ):
        raise RuntimeError("the degree-eight and degree-nine loci differ")

    flat_position = {
        parameter: index
        for index, parameter in enumerate(FULL_FLAT_ORIGINAL_PARAMETERS)
    }
    flat_substitution = (
        GF2_BOOLEAN_ZERO,
        *(
            frozenset((1 << flat_position[parameter],))
            for parameter in FULL_FLAT_ORIGINAL_PARAMETERS
        ),
    )
    if family.parameter_count != 23 or len(flat_substitution) != 23:
        raise RuntimeError("the full orbit-24 flat chart changed")
    flat_expressions = tuple(
        gf2_boolean_substitute(expression, flat_substitution)
        for expression in family.tail_expressions
    )
    return first, flat_expressions, higher_loci


def _stratum_tail_expressions(
    flat_expressions: tuple[GF2BooleanPolynomial, ...],
    p_value: int,
) -> tuple[GF2BooleanPolynomial, ...]:
    positions = {
        parameter: index
        for index, parameter in enumerate(STRATUM_ORIGINAL_PARAMETERS)
    }
    substitution = []
    for parameter in FULL_FLAT_ORIGINAL_PARAMETERS:
        if parameter == 7:
            monomials = {
                1 << positions[9],
                (1 << positions[11]) | (1 << positions[16]),
                (1 << positions[13]) | (1 << positions[18]),
            }
            if p_value:
                monomials.add(0)
            substitution.append(frozenset(monomials))
        else:
            substitution.append(frozenset((1 << positions[parameter],)))
    return tuple(
        gf2_boolean_substitute(expression, substitution)
        for expression in flat_expressions
    )


def _symbolic_stratum(
    *,
    flat_expressions: tuple[GF2BooleanPolynomial, ...],
    p_value: int,
) -> tuple[dict[str, object], tuple[GF2BooleanPolynomial, ...]]:
    tail_expressions = _stratum_tail_expressions(flat_expressions, p_value)
    chart = gf2_boolean_filtered_quotient_chart(
        arrow_counts=ARROWS,
        minimal_relations=MINIMAL_RELATIONS,
        slots=SLOTS,
        tail_expressions=tail_expressions,
        max_degree=MAX_DEGREE,
    )
    if len(chart.basis) != 36 or chart.audit.to_dict() != EXPECTED_RELATION_AUDIT:
        raise RuntimeError("the orbit-24 symbolic quotient changed")

    by_endpoint = {
        endpoint: tuple(
            index
            for index, (start, degree, _word) in enumerate(chart.basis)
            if (start + degree) % 2 == endpoint
        )
        for endpoint in (0, 1)
    }
    p0_positions = {
        endpoint: tuple(
            position
            for position, basis_index in enumerate(by_endpoint[endpoint])
            if chart.basis[basis_index][0] == 0
        )
        for endpoint in (0, 1)
    }
    p0_basis = {
        endpoint: tuple(
            chart.basis[by_endpoint[endpoint][position]]
            for position in p0_positions[endpoint]
        )
        for endpoint in (0, 1)
    }
    p0_dimensions = tuple(len(p0_basis[endpoint]) for endpoint in (0, 1))
    if p0_dimensions != (8, 9):
        raise RuntimeError("the vertex-zero projective changed dimension")

    cover = {
        endpoint: [
            [_polynomial(value) for value in _module_path_value(word)]
            for _start, _degree, word in p0_basis[endpoint]
        ]
        for endpoint in (0, 1)
    }
    cover_reductions = {
        endpoint: gf2_boolean_unit_reduce(cover[endpoint])
        for endpoint in (0, 1)
    }
    if any(
        reduction.unit_rank != 2 or reduction.residual_rows
        for reduction in cover_reductions.values()
    ):
        raise RuntimeError("the declared projective map is not uniformly surjective")
    cover_kernels = tuple(
        gf2_boolean_left_kernel_basis(cover[endpoint]) for endpoint in (0, 1)
    )
    kernel_dimensions = tuple(len(kernel.rows) for kernel in cover_kernels)
    if kernel_dimensions != (6, 7):
        raise RuntimeError("the first syzygy changed dimension")
    top_coordinate = p0_basis[0].index((0, 0, ()))
    if any(row[top_coordinate] for row in cover_kernels[0].rows):
        raise RuntimeError("the projective-cover kernel meets the projective top")

    regular = chart.right_arrow_matrices()
    p0_arrows = {
        (start, arrow): _submatrix(
            regular[(start, arrow)],
            p0_positions[start],
            p0_positions[1 - start],
        )
        for start in (0, 1)
        for arrow in range(ARROWS[start])
    }
    module_arrows = {
        key: _constant_matrix(value) for key, value in MODULE_ARROWS.items()
    }
    for start in (0, 1):
        for arrow in range(ARROWS[start]):
            if gf2_boolean_matrix_multiply(
                p0_arrows[(start, arrow)],
                cover[1 - start],
            ) != gf2_boolean_matrix_multiply(
                cover[start],
                module_arrows[(start, arrow)],
            ):
                raise RuntimeError("the declared projective cover is not a module map")

    kernel_arrows = {
        (start, arrow): gf2_boolean_restrict_left_kernel_action(
            cover_kernels[start],
            p0_arrows[(start, arrow)],
            cover_kernels[1 - start],
        )
        for start in (0, 1)
        for arrow in range(ARROWS[start])
    }
    split = gf2_boolean_brick_split_pairing(
        arrow_counts=ARROWS,
        module_dimensions=MODULE_DIMENSIONS,
        module_arrows=module_arrows,
        target_dimensions=kernel_dimensions,
        target_arrows=kernel_arrows,
    )
    expected_hom = (3, 2) if p_value == 0 else (2, 2)
    if (
        (len(split.forward.maps), len(split.backward.maps)) != expected_hom
        or split.reduction.unit_rank != 1
        or split.reduction.residual_rows
    ):
        raise RuntimeError("the orbit-24 brick split pairing changed")

    layer_dimensions = {
        str(degree): sum(
            basis_degree == degree for _start, basis_degree, _word in chart.basis
        )
        for degree in range(MAX_DEGREE + 1)
    }
    return (
        {
            "equation": (
                "p=z7+z9+z11*z16+z13*z18="
                f"{p_value}"
            ),
            "parameter_count": len(STRATUM_ORIGINAL_PARAMETERS),
            "tail_count": 1 << len(STRATUM_ORIGINAL_PARAMETERS),
            "surviving_original_parameters": list(STRATUM_ORIGINAL_PARAMETERS),
            "quotient_dimension": len(chart.basis),
            "quotient_layer_dimensions": layer_dimensions,
            "relation_echelon_audit": chart.audit.to_dict(),
            "projective_cover": {
                "source": "e0A",
                "dimension_vector": list(p0_dimensions),
                "generator": list(TOP_GENERATOR),
                "surjective": True,
                "kernel_inside_radical": True,
            },
            "module_dimension_vector": list(MODULE_DIMENSIONS),
            "module_is_brick": len(split.endomorphisms.maps) == 1,
            "omega1_dimension_vector": list(kernel_dimensions),
            "hom_dimensions": [
                len(split.forward.maps),
                len(split.backward.maps),
            ],
            "composition_pairing": [
                [
                    _polynomial_label(entry, STRATUM_ORIGINAL_PARAMETERS)
                    for entry in row
                ]
                for row in split.pairing
            ],
            "split_pairing_unit_rank": split.reduction.unit_rank,
            "split_pairing_residual": split.reduction.serialized_rows(),
        },
        tail_expressions,
    )


def _qpa_sample(
    *,
    p_value: int,
    tail_expressions: tuple[GF2BooleanPolynomial, ...],
    assignment: int,
) -> dict[str, object]:
    tail_bits = sum(
        gf2_boolean_evaluate(expression, assignment) << slot_index
        for slot_index, expression in enumerate(tail_expressions)
    )
    quotient = gf2_multi_filtered_bipartite_qpa_quotient(
        MINIMAL_RELATIONS,
        SLOTS,
        tail_bits,
        ARROWS,
    )
    module = quotient.module_from_integer_matrices(
        list(MODULE_DIMENSIONS),
        [
            ("x0", [list(row) for row in MODULE_ARROWS[(0, 0)]]),
            ("x1", [list(row) for row in MODULE_ARROWS[(0, 1)]]),
            ("y0", [list(row) for row in MODULE_ARROWS[(1, 0)]]),
            ("y1", [list(row) for row in MODULE_ARROWS[(1, 1)]]),
            ("y2", [list(row) for row in MODULE_ARROWS[(1, 2)]]),
            ("y3", [list(row) for row in MODULE_ARROWS[(1, 3)]]),
        ],
    )
    endomorphisms = module.hom_basis_to(module)
    if endomorphisms is None:
        raise RuntimeError("QPA rejected the brick endomorphism calculation")
    cover = module.projective_cover()
    omega1 = cover.kernel()
    pairing = _composition_pairing_rank(module, omega1)
    record = {
        "p_value": p_value,
        "stratum_assignment": assignment,
        "tail_bits": tail_bits,
        "quotient_dimension": int(quotient.dimension()),
        "module_dimension_vector": [int(value) for value in module.dimension_vector],
        "endomorphism_dimension": len(endomorphisms),
        "projective_cover_dimension_vector": [
            int(value) for value in cover.source.dimension_vector
        ],
        "omega1_dimension_vector": [
            int(value) for value in omega1.dimension_vector
        ],
        "hom_dimensions_and_pairing_rank": list(pairing),
    }
    expected_hom = [3, 2] if p_value == 0 else [2, 2]
    if (
        record["quotient_dimension"] != 36
        or record["module_dimension_vector"] != [2, 2]
        or record["endomorphism_dimension"] != 1
        or record["projective_cover_dimension_vector"] != [8, 9]
        or record["omega1_dimension_vector"] != [6, 7]
        or record["hom_dimensions_and_pairing_rank"] != [*expected_hom, 1]
    ):
        raise RuntimeError("an orbit-24 QPA oracle sample changed")
    return record


def _assert_static_fixture() -> None:
    if (
        tuple(
            (len(left), len(right))
            for left, right in MINIMAL_RELATIONS
        )
        != MINIMAL_RELATION_COUNTS
        or len(SLOTS) != 43
        or {
            degree: sum(slot.target_degree == degree for slot in SLOTS)
            for degree in range(4, 9)
        }
        != TAIL_SLOT_HISTOGRAM
    ):
        raise RuntimeError("the orbit-24 literal fixture changed")
    if any(
        entry
        for start in (0, 1)
        for word in bipartite_words(ARROWS, start, 4)
        for row in _constant_path_matrix(start, word)
        for entry in row
    ):
        raise RuntimeError("the declared brick has a nonzero length-four path")


def _assert_output(output: dict[str, object]) -> None:
    strata = output["strata"]
    if (
        output["schema"] != "p9666-orbit24-thin-omega1-recurrence-v1"
        or output["status"] != "verified-computationally"
        or output["source"] != _source()
        or output["full_flat_tail_count"] != 1 << 22
        or len(strata) != 2
        or sum(stratum["tail_count"] for stratum in strata) != 1 << 22
        or [stratum["hom_dimensions"] for stratum in strata]
        != [[3, 2], [2, 2]]
        or any(stratum["split_pairing_unit_rank"] != 1 for stratum in strata)
        or any(stratum["split_pairing_residual"] for stratum in strata)
        or len(output["qpa_oracle_samples"]) != 4
        or any(
            sample["hom_dimensions_and_pairing_rank"][-1] != 1
            for sample in output["qpa_oracle_samples"]
        )
        or not output["conclusion"]["every_flat_tail_is_recurrence_closed"]
    ):
        raise RuntimeError("the orbit-24 recurrence certificate changed")


def produce_record() -> dict[str, object]:
    """Recompute and return the complete orbit-24 recurrence certificate."""

    started = time.perf_counter()
    _assert_static_fixture()
    print("orbit 24: exact full flat family", flush=True)
    first, flat_expressions, higher_loci = _full_flat_family()
    strata = []
    expressions_by_p = {}
    for p_value in (0, 1):
        print(f"orbit 24 p={p_value}: symbolic brick recurrence", flush=True)
        stratum, expressions = _symbolic_stratum(
            flat_expressions=flat_expressions,
            p_value=p_value,
        )
        strata.append(stratum)
        expressions_by_p[p_value] = expressions

    print("orbit 24: targeted QPA recurrence oracles", flush=True)
    sample_assignments = (0, (1 << len(STRATUM_ORIGINAL_PARAMETERS)) - 1)
    qpa_samples = [
        _qpa_sample(
            p_value=p_value,
            tail_expressions=expressions_by_p[p_value],
            assignment=assignment,
        )
        for p_value in (0, 1)
        for assignment in sample_assignments
    ]
    output = {
        "schema": "p9666-orbit24-thin-omega1-recurrence-v1",
        "status": "verified-computationally",
        "field": "GF(2)",
        "source": _source(),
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
        "flat_chart": {
            "linear_stages": [stage.to_dict() for stage in first.linear_stages],
            "nonlinear_stage": first.nonlinear_stage.to_dict(),
            "degree7": first.core.to_dict(include_states=False),
            "higher_flat_rank_loci": [
                locus.to_dict(include_assignments=False)
                for locus in higher_loci
            ],
            "full_flat_equation": "z0=0",
            "full_flat_parameter_count": 22,
        },
        "full_flat_tail_count": 1 << 22,
        "partition_polynomial": "p=z7+z9+z11*z16+z13*z18",
        "module": {
            "name": "M_thin",
            "dimension_vector": list(MODULE_DIMENSIONS),
            "arrow_matrices": {
                "x0": [list(row) for row in MODULE_ARROWS[(0, 0)]],
                "x1": [list(row) for row in MODULE_ARROWS[(0, 1)]],
                "y0": [list(row) for row in MODULE_ARROWS[(1, 0)]],
                "y1": [list(row) for row in MODULE_ARROWS[(1, 1)]],
                "y2": [list(row) for row in MODULE_ARROWS[(1, 2)]],
                "y3": [list(row) for row in MODULE_ARROWS[(1, 3)]],
            },
            "cyclic_generator": list(TOP_GENERATOR),
            "all_length_four_paths_act_as_zero": True,
            "endomorphism_ring": "GF(2)",
        },
        "strata": strata,
        "qpa_oracle_samples": qpa_samples,
        "conclusion": {
            "every_flat_tail_is_recurrence_closed": True,
            "recurrence": "M_thin is a direct summand of Omega(M_thin)",
            "every_flat_algebra_has_infinite_global_dimension": True,
            "homogeneous_orbit_closed": True,
        },
        "software": _software(),
        "verification_program": str(Path(__file__).resolve()),
        "exact_command": (
            "uv run python "
            "experiments/cartan-determinant-counterexample/"
            "p9666-orbit24-thin-recurrence/verify.py"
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
            "flat_tail_count": output["full_flat_tail_count"],
            "strata": [
                {
                    "equation": stratum["equation"],
                    "hom_dimensions": stratum["hom_dimensions"],
                    "pairing_unit_rank": stratum["split_pairing_unit_rank"],
                }
                for stratum in output["strata"]
            ],
            "qpa_samples": len(output["qpa_oracle_samples"]),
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
