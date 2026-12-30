#!/usr/bin/env python3
"""Reproduce the exact orbit-24 coordinate detector through Omega^3."""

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
    ROOT / "data/cartan-determinant-counterexample/p9666-orbit24-controlled-depth"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two.filtered_tail_charts import (  # noqa: E402
    GF2FlatChartWorkLimits,
    gf2_first_nonlinear_flat_chart,
)
from lib.cartan_rank_two.flags import bipartite_words  # noqa: E402
from lib.cartan_rank_two.gf2 import gf2_canonical_basis  # noqa: E402
from lib.cartan_rank_two.qpa import (  # noqa: E402
    gf2_multi_filtered_bipartite_qpa_quotient,
)
from lib.cartan_rank_two.symbolic_recurrence import (  # noqa: E402
    GF2_BOOLEAN_ONE,
    GF2_BOOLEAN_ZERO,
    GF2BooleanFilteredQuotientChart,
    GF2BooleanMatrix,
    GF2BooleanPolynomial,
    gf2_boolean_add,
    gf2_boolean_coordinate_rank_blocks,
    gf2_boolean_evaluate,
    gf2_boolean_filtered_flat_rank_locus,
    gf2_boolean_filtered_quotient_chart,
    gf2_boolean_left_kernel_basis,
    gf2_boolean_matrix_multiply,
    gf2_boolean_restrict_left_kernel_action,
    gf2_boolean_substitute,
    gf2_boolean_tail_graph_chart,
    gf2_boolean_unit_reduce,
    gf2_boolean_unit_row_basis,
    gf2_boolean_zero_matrix,
)

import fixture  # noqa: E402


MAX_DEGREE = 9
FULL_FLAT_PARAMETER_COUNT = 22
STRATUM_PARAMETER_COUNT = 21
FULL_FLAT_ORIGINAL_PARAMETERS = tuple(range(1, 23))
STRATUM_ORIGINAL_PARAMETERS = tuple(
    parameter for parameter in FULL_FLAT_ORIGINAL_PARAMETERS if parameter != 7
)
Q_STRATUM_ORIGINAL_PARAMETERS = tuple(
    parameter for parameter in STRATUM_ORIGINAL_PARAMETERS if parameter != 1
)
X0_TOP_STRATUM_ORIGINAL_PARAMETERS = tuple(
    parameter for parameter in STRATUM_ORIGINAL_PARAMETERS if parameter not in (12, 13)
)
MODULES = {
    "M_x1": (0, 1),
    "M_x0": (1, 0),
    "M_x0_plus_x1": (1, 1),
}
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
                raise RuntimeError("a composition left End(M_ell)=GF(2)")
            encoded |= value << index
        rows.append(encoded)
    return (
        len(forward),
        len(backward),
        len(gf2_canonical_basis(rows)),
    )


def _residual_rank(
    reduction,
    assignment: int,
) -> int:
    rows = []
    for row in reduction.residual_rows:
        rows.append(
            sum(
                gf2_boolean_evaluate(polynomial, assignment) << column
                for column, polynomial in row
            )
        )
    return len(gf2_canonical_basis(rows))


def _pairing_distribution(
    reductions: dict[str, object],
    parameter_count: int,
) -> dict[str, int]:
    active_mask = 0
    for reduction in reductions.values():
        for row in reduction.residual_rows:
            for _column, polynomial in row:
                for monomial in polynomial:
                    active_mask |= monomial
    active = tuple(
        parameter
        for parameter in range(parameter_count)
        if active_mask >> parameter & 1
    )
    counts: dict[int, int] = {}
    for compressed in range(1 << len(active)):
        assignment = sum(
            ((compressed >> position) & 1) << parameter
            for position, parameter in enumerate(active)
        )
        ranks = {
            name: reduction.unit_rank + _residual_rank(reduction, assignment)
            for name, reduction in reductions.items()
        }
        pairing = ranks["T"] - ranks["C"] - ranks["D"]
        counts[pairing] = counts.get(pairing, 0) + 1
    multiplier = 1 << (parameter_count - len(active))
    return {str(rank): count * multiplier for rank, count in sorted(counts.items())}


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


def _reduction_record(
    reduction,
    original_parameters: tuple[int, ...],
) -> dict[str, object]:
    return {
        "unit_rank": reduction.unit_rank,
        "summary": reduction.summary(),
        "residual_rows": reduction.serialized_rows(),
        "residual_rows_in_original_chart_labels": [
            {
                "row": row_index,
                "entries": {
                    str(column): _polynomial_label(
                        polynomial,
                        original_parameters,
                    )
                    for column, polynomial in row
                },
            }
            for row_index, row in enumerate(reduction.residual_rows)
        ],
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


def _matrix_add(
    left: GF2BooleanMatrix,
    right: GF2BooleanMatrix,
) -> GF2BooleanMatrix:
    if len(left) != len(right) or any(
        len(left_row) != len(right_row)
        for left_row, right_row in zip(left, right, strict=True)
    ):
        raise ValueError("incompatible Boolean matrices")
    return [
        [
            gf2_boolean_add(left_entry, right_entry)
            for left_entry, right_entry in zip(
                left_row,
                right_row,
                strict=True,
            )
        ]
        for left_row, right_row in zip(left, right, strict=True)
    ]


def _toggle(
    row: list[GF2BooleanPolynomial],
    column: int,
    value: GF2BooleanPolynomial,
) -> None:
    row[column] = gf2_boolean_add(row[column], value)


def _coordinate_projective_presentation(
    chart: GF2BooleanFilteredQuotientChart,
    *,
    minimal,
    forward_arrow_scalars: tuple[int, int],
) -> dict[str, object]:
    """Construct Claim 60 for any nonzero functional on the two arrows."""

    normalized = next(
        index for index, scalar in enumerate(forward_arrow_scalars) if scalar
    )
    if forward_arrow_scalars == (1, 0):
        kernel_vector = (0, 1)
    elif forward_arrow_scalars == (0, 1):
        kernel_vector = (1, 0)
    elif forward_arrow_scalars == (1, 1):
        kernel_vector = (1, 1)
    else:
        raise ValueError("the forward functional must be nonzero over GF(2)")

    words = bipartite_words(chart.arrow_counts, 0, 2)
    word_position = {word: index for index, word in enumerate(words)}
    relations = gf2_canonical_basis(minimal[1][0])
    u_multiples = tuple(
        sum(
            1 << word_position[(arrow, backward)]
            for arrow, coefficient in enumerate(kernel_vector)
            if coefficient
        )
        for backward in range(chart.arrow_counts[1])
    )
    relation_and_multiples = list(gf2_canonical_basis((*relations, *u_multiples)))
    initial_rank = len(relation_and_multiples)
    complement_words = []
    for index, word in enumerate(words):
        enlarged = gf2_canonical_basis((*relation_and_multiples, 1 << index))
        if len(enlarged) == len(relation_and_multiples):
            continue
        relation_and_multiples = list(enlarged)
        complement_words.append(word)
    quotient_dimension = len(words) - len(relations)
    multiple_dimension = initial_rank - len(relations)
    complement_dimension = quotient_dimension - multiple_dimension
    if len(complement_words) != complement_dimension:
        raise RuntimeError("the quadratic complement basis is incomplete")

    summands = tuple(
        [(0, (word,)) for word in complement_words]
        + [
            (
                1,
                tuple(
                    (arrow,)
                    for arrow, coefficient in enumerate(kernel_vector)
                    if coefficient
                ),
            )
        ]
    )

    by_endpoint = {
        endpoint: tuple(
            index
            for index, (start, degree, _word) in enumerate(chart.basis)
            if (start + degree) % 2 == endpoint
        )
        for endpoint in (0, 1)
    }
    projective_basis = {
        endpoint: tuple(
            (summand, basis_index)
            for summand, (start, _terms) in enumerate(summands)
            for basis_index in by_endpoint[endpoint]
            if chart.basis[basis_index][0] == start
        )
        for endpoint in (0, 1)
    }
    projective_position = {
        endpoint: {
            row: position for position, row in enumerate(projective_basis[endpoint])
        }
        for endpoint in (0, 1)
    }
    target_by_endpoint = {
        endpoint: tuple(
            index for index in by_endpoint[endpoint] if chart.basis[index][0] == 0
        )
        for endpoint in (0, 1)
    }
    target_position = {
        endpoint: {
            basis_index: position
            for position, basis_index in enumerate(target_by_endpoint[endpoint])
        }
        for endpoint in (0, 1)
    }
    presentation = {}
    for endpoint in (0, 1):
        matrix = gf2_boolean_zero_matrix(
            len(projective_basis[endpoint]),
            len(target_by_endpoint[endpoint]),
        )
        for row, (summand, basis_index) in enumerate(projective_basis[endpoint]):
            _path_start, _degree, word = chart.basis[basis_index]
            for prefix in summands[summand][1]:
                reduced = chart.reduce_path(0, (*prefix, *word))
                for target_index, coefficient in reduced.items():
                    column = target_position[endpoint].get(target_index)
                    if column is None:
                        raise RuntimeError("a linear generator left e0A")
                    _toggle(matrix[row], column, coefficient)
        presentation[endpoint] = matrix

    source_arrows = {}
    for start in (0, 1):
        for arrow in range(chart.arrow_counts[start]):
            matrix = gf2_boolean_zero_matrix(
                len(projective_basis[start]),
                len(projective_basis[1 - start]),
            )
            for row, (summand, basis_index) in enumerate(projective_basis[start]):
                path_start, _degree, word = chart.basis[basis_index]
                reduced = chart.reduce_path(
                    path_start,
                    (*word, arrow),
                )
                for target_index, coefficient in reduced.items():
                    column = projective_position[1 - start].get((summand, target_index))
                    if column is None:
                        raise RuntimeError("a projective-source arrow left its summand")
                    _toggle(matrix[row], column, coefficient)
            source_arrows[(start, arrow)] = matrix

    kernels = (
        gf2_boolean_left_kernel_basis(presentation[0]),
        gf2_boolean_left_kernel_basis(presentation[1]),
    )
    omega2_arrows = {}
    for arrow in range(chart.arrow_counts[0]):
        omega2_arrows[(0, arrow)] = gf2_boolean_restrict_left_kernel_action(
            kernels[0],
            source_arrows[(0, arrow)],
            kernels[1],
        )
    for arrow in range(chart.arrow_counts[1]):
        omega2_arrows[(1, arrow)] = gf2_boolean_restrict_left_kernel_action(
            kernels[1],
            source_arrows[(1, arrow)],
            kernels[0],
        )

    source_top_coordinates = {
        endpoint: tuple(
            position
            for position, (_summand, basis_index) in enumerate(
                projective_basis[endpoint]
            )
            if chart.basis[basis_index][1] == 0
        )
        for endpoint in (0, 1)
    }
    if any(
        row[position]
        for endpoint in (0, 1)
        for row in kernels[endpoint].rows
        for position in source_top_coordinates[endpoint]
    ):
        raise RuntimeError("the Claim-60 kernel left the source radical")
    source_dimensions = tuple(len(presentation[endpoint]) for endpoint in (0, 1))
    kernel_dimensions = tuple(len(kernels[endpoint].rows) for endpoint in (0, 1))
    image_ranks = tuple(
        source_dimensions[endpoint] - kernel_dimensions[endpoint] for endpoint in (0, 1)
    )
    target_dimensions = tuple(len(target_by_endpoint[endpoint]) for endpoint in (0, 1))
    omega1_dimensions = tuple(target_dimensions[endpoint] - 1 for endpoint in (0, 1))
    if image_ranks != omega1_dimensions:
        raise RuntimeError("the Claim-60 presentation does not cover Omega1")
    return {
        "source_arrows": source_arrows,
        "omega2_arrows": omega2_arrows,
        "kernels": kernels,
        "audit": {
            "kernel_forward_vector": list(kernel_vector),
            "normalized_forward_arrow_index": normalized,
            "quadratic_generator_words": [list(word) for word in complement_words],
            "quadratic_quotient_dimension": quotient_dimension,
            "kernel_arrow_multiple_dimension": multiple_dimension,
            "quadratic_complement_dimension": complement_dimension,
            "target_projective_dimension_vector": list(target_dimensions),
            "omega1_dimension_vector": list(omega1_dimensions),
            "presentation_source_dimension_vector": list(source_dimensions),
            "presentation_map_rank_vector": list(image_ranks),
            "kernel_dimension_vector": list(kernel_dimensions),
            "kernel_inside_source_radical": True,
            "is_minimal_projective_presentation_of_omega1": True,
        },
    }


def _coordinate_data(
    *,
    module: str,
    chart: GF2BooleanFilteredQuotientChart,
    minimal,
) -> dict[str, object]:
    scalars = MODULES[module]
    presentation = _coordinate_projective_presentation(
        chart,
        minimal=minimal,
        forward_arrow_scalars=scalars,
    )
    arrows = presentation["omega2_arrows"]
    normalized_index = presentation["audit"]["normalized_forward_arrow_index"]
    normalized = arrows[(0, normalized_index)]
    kernel_vector = presentation["audit"]["kernel_forward_vector"]
    kernel_forward = (
        _matrix_add(
            *(
                arrows[(0, index)]
                for index, coefficient in enumerate(kernel_vector)
                if coefficient
            )
        )
        if sum(kernel_vector) == 2
        else next(
            arrows[(0, index)]
            for index, coefficient in enumerate(kernel_vector)
            if coefficient
        ),
    )
    presentation_audit = presentation["audit"]
    blocks = gf2_boolean_coordinate_rank_blocks(
        normalized_forward_arrow=normalized,
        kernel_forward_arrows=kernel_forward,
        backward_arrows=tuple(arrows[(1, index)] for index in range(4)),
    )
    reductions = {
        name: gf2_boolean_unit_reduce(getattr(blocks, name)) for name in ("C", "D", "T")
    }
    radical_matrices = {
        0: [row for index in range(4) for row in arrows[(1, index)]],
        1: [row for index in range(2) for row in arrows[(0, index)]],
    }
    radical_reductions = {
        endpoint: gf2_boolean_unit_reduce(matrix)
        for endpoint, matrix in radical_matrices.items()
    }
    constant_top = all(
        not reduction.residual_rows for reduction in radical_reductions.values()
    )
    top_generators = None
    if constant_top:
        radical_bases = {
            endpoint: gf2_boolean_unit_row_basis(matrix)
            for endpoint, matrix in radical_matrices.items()
        }
        top_generators = {
            str(endpoint): [
                column
                for column in range(len(arrows[(endpoint, 0)]))
                if column not in {pivot for pivot, _row in radical_bases[endpoint]}
            ]
            for endpoint in (0, 1)
        }
    distribution = _pairing_distribution(
        reductions,
        STRATUM_PARAMETER_COUNT,
    )
    return {
        "module": module,
        "forward_arrow_scalars": list(scalars),
        "presentation": presentation_audit,
        "omega2_dimension_vector": [
            len(arrows[(0, 0)]),
            len(arrows[(1, 0)]),
        ],
        "rank_blocks": {
            name: _reduction_record(
                reduction,
                STRATUM_ORIGINAL_PARAMETERS,
            )
            for name, reduction in reductions.items()
        },
        "pairing_rank_distribution": distribution,
        "pairing_rank_lower_bound": min(map(int, distribution)),
        "omega2_top": {
            "constant_over_stratum": constant_top,
            "dimension_vector": (
                [
                    len(arrows[(endpoint, 0)]) - radical_reductions[endpoint].unit_rank
                    for endpoint in (0, 1)
                ]
                if constant_top
                else None
            ),
            "generator_coordinates": top_generators,
            "radical_rank_reductions": {
                str(endpoint): _reduction_record(
                    radical_reductions[endpoint],
                    STRATUM_ORIGINAL_PARAMETERS,
                )
                for endpoint in (0, 1)
            },
        },
    }


def _act_row(
    row: list[GF2BooleanPolynomial],
    word: tuple[int, ...],
    arrows: dict[tuple[int, int], GF2BooleanMatrix],
    *,
    start: int,
) -> list[GF2BooleanPolynomial]:
    answer = [row]
    endpoint = start
    for arrow in word:
        answer = gf2_boolean_matrix_multiply(
            answer,
            arrows[(endpoint, arrow)],
        )
        endpoint = 1 - endpoint
    return answer[0]


def _matrix_substitute(
    matrix: GF2BooleanMatrix,
    substitution: tuple[GF2BooleanPolynomial, ...],
) -> GF2BooleanMatrix:
    return [
        [gf2_boolean_substitute(entry, substitution) for entry in row] for row in matrix
    ]


def _q_stratum_substitution(
    value: int,
) -> tuple[GF2BooleanPolynomial, ...]:
    if value not in (0, 1):
        raise ValueError("q must be binary")
    new_position = {
        parameter: index
        for index, parameter in enumerate(Q_STRATUM_ORIGINAL_PARAMETERS)
    }
    substitution = []
    for parameter in STRATUM_ORIGINAL_PARAMETERS:
        if parameter == 1:
            terms = {1 << new_position[10]}
            if value:
                terms.add(0)
            substitution.append(frozenset(terms))
        else:
            substitution.append(frozenset((1 << new_position[parameter],)))
    return tuple(substitution)


def _x0_top_stratum_substitution(
    z12: int,
    z13: int,
) -> tuple[GF2BooleanPolynomial, ...]:
    if z12 not in (0, 1) or z13 not in (0, 1):
        raise ValueError("top-stratum values must be binary")
    fixed = {12: z12, 13: z13}
    new_position = {
        parameter: index
        for index, parameter in enumerate(X0_TOP_STRATUM_ORIGINAL_PARAMETERS)
    }
    return tuple(
        (GF2_BOOLEAN_ONE if fixed[parameter] else GF2_BOOLEAN_ZERO)
        if parameter in fixed
        else frozenset((1 << new_position[parameter],))
        for parameter in STRATUM_ORIGINAL_PARAMETERS
    )


def _constant_module_top(
    arrows: dict[tuple[int, int], GF2BooleanMatrix],
) -> tuple[
    dict[int, list[list[GF2BooleanPolynomial]]],
    dict[str, object],
]:
    radical_matrices = {
        0: [row for index in range(4) for row in arrows[(1, index)]],
        1: [row for index in range(2) for row in arrows[(0, index)]],
    }
    radical_bases = {
        endpoint: gf2_boolean_unit_row_basis(matrix)
        for endpoint, matrix in radical_matrices.items()
    }
    free_coordinates = {
        endpoint: tuple(
            column
            for column in range(len(arrows[(endpoint, 0)]))
            if column not in {pivot for pivot, _row in radical_bases[endpoint]}
        )
        for endpoint in (0, 1)
    }
    generators = {0: [], 1: []}
    for endpoint in (0, 1):
        for coordinate in free_coordinates[endpoint]:
            generators[endpoint].append(
                [
                    (GF2_BOOLEAN_ONE if column == coordinate else GF2_BOOLEAN_ZERO)
                    for column in range(len(arrows[(endpoint, 0)]))
                ]
            )
    return generators, {
        "radical_rank_vector": [len(radical_bases[endpoint]) for endpoint in (0, 1)],
        "dimension_vector": [len(free_coordinates[endpoint]) for endpoint in (0, 1)],
        "generator_coordinates": {
            str(endpoint): list(free_coordinates[endpoint]) for endpoint in (0, 1)
        },
        "constant_unit_basis_over_complete_stratum": True,
    }


def _module_projective_cover_kernel(
    *,
    chart: GF2BooleanFilteredQuotientChart,
    module_arrows: dict[tuple[int, int], GF2BooleanMatrix],
    generators: dict[int, list[list[GF2BooleanPolynomial]]],
    algebra_substitution: tuple[GF2BooleanPolynomial, ...] | None,
) -> tuple[dict[tuple[int, int], GF2BooleanMatrix], dict[str, object]]:
    summands = tuple(
        endpoint for endpoint in (0, 1) for _generator in generators[endpoint]
    )
    chosen_generators = tuple(
        generator for endpoint in (0, 1) for generator in generators[endpoint]
    )
    projective_basis = {
        endpoint: tuple(
            (summand, basis_index)
            for summand, start in enumerate(summands)
            for basis_index, (basis_start, degree, _word) in enumerate(chart.basis)
            if basis_start == start and (start + degree) % 2 == endpoint
        )
        for endpoint in (0, 1)
    }
    projective_position = {
        endpoint: {
            row: position for position, row in enumerate(projective_basis[endpoint])
        }
        for endpoint in (0, 1)
    }
    source_arrows = {}
    for start in (0, 1):
        for arrow in range(chart.arrow_counts[start]):
            matrix = gf2_boolean_zero_matrix(
                len(projective_basis[start]),
                len(projective_basis[1 - start]),
            )
            for row, (summand, basis_index) in enumerate(projective_basis[start]):
                path_start, _degree, word = chart.basis[basis_index]
                reduced = chart.reduce_path(
                    path_start,
                    (*word, arrow),
                )
                for target_index, coefficient in reduced.items():
                    column = projective_position[1 - start].get((summand, target_index))
                    if column is None:
                        raise RuntimeError("a projective-cover arrow left its summand")
                    if algebra_substitution is not None:
                        coefficient = gf2_boolean_substitute(
                            coefficient,
                            algebra_substitution,
                        )
                    _toggle(matrix[row], column, coefficient)
            source_arrows[(start, arrow)] = matrix

    cover_maps = {}
    for endpoint in (0, 1):
        cover_maps[endpoint] = [
            _act_row(
                chosen_generators[summand],
                chart.basis[basis_index][2],
                module_arrows,
                start=summands[summand],
            )
            for summand, basis_index in projective_basis[endpoint]
        ]
    for start in (0, 1):
        for arrow in range(chart.arrow_counts[start]):
            if gf2_boolean_matrix_multiply(
                source_arrows[(start, arrow)],
                cover_maps[1 - start],
            ) != gf2_boolean_matrix_multiply(
                cover_maps[start],
                module_arrows[(start, arrow)],
            ):
                raise RuntimeError("the declared cover is not a module map")

    kernels = (
        gf2_boolean_left_kernel_basis(cover_maps[0]),
        gf2_boolean_left_kernel_basis(cover_maps[1]),
    )
    source_dimensions = tuple(len(projective_basis[endpoint]) for endpoint in (0, 1))
    target_dimensions = tuple(len(module_arrows[(endpoint, 0)]) for endpoint in (0, 1))
    kernel_dimensions = tuple(len(kernels[endpoint].rows) for endpoint in (0, 1))
    image_ranks = tuple(
        source_dimensions[endpoint] - kernel_dimensions[endpoint] for endpoint in (0, 1)
    )
    if image_ranks != target_dimensions:
        raise RuntimeError("the declared cover is not surjective")
    top_coordinates = {
        endpoint: tuple(
            position
            for position, (_summand, basis_index) in enumerate(
                projective_basis[endpoint]
            )
            if chart.basis[basis_index][1] == 0
        )
        for endpoint in (0, 1)
    }
    if any(
        row[position]
        for endpoint in (0, 1)
        for row in kernels[endpoint].rows
        for position in top_coordinates[endpoint]
    ):
        raise RuntimeError("the declared cover is not minimal")

    kernel_arrows = {}
    for start in (0, 1):
        for arrow in range(chart.arrow_counts[start]):
            kernel_arrows[(start, arrow)] = gf2_boolean_restrict_left_kernel_action(
                kernels[start],
                source_arrows[(start, arrow)],
                kernels[1 - start],
            )
    return kernel_arrows, {
        "source_projective_multiplicities": [
            len(generators[0]),
            len(generators[1]),
        ],
        "source_dimension_vector": list(source_dimensions),
        "map_rank_vector": list(image_ranks),
        "target_dimension_vector": list(target_dimensions),
        "kernel_dimension_vector": list(kernel_dimensions),
        "kernel_inside_source_radical": True,
        "is_minimal_and_surjective": True,
    }


def _sum_coordinate_depth3(
    *,
    chart: GF2BooleanFilteredQuotientChart,
    minimal,
) -> dict[str, object]:
    """Build the actual Omega2 cover of M_(x0+x1) and its Omega3."""

    coordinate = _coordinate_projective_presentation(
        chart,
        minimal=minimal,
        forward_arrow_scalars=(1, 1),
    )
    omega2 = coordinate["omega2_arrows"]
    generators, top_audit = _constant_module_top(omega2)
    if top_audit["generator_coordinates"] != {"0": [0], "1": []}:
        raise RuntimeError("the M_(x0+x1) Omega2 top changed")
    omega3, cover_audit = _module_projective_cover_kernel(
        chart=chart,
        module_arrows=omega2,
        generators=generators,
        algebra_substitution=None,
    )
    blocks = gf2_boolean_coordinate_rank_blocks(
        normalized_forward_arrow=omega3[(0, 0)],
        kernel_forward_arrows=(_matrix_add(omega3[(0, 0)], omega3[(0, 1)]),),
        backward_arrows=tuple(omega3[(1, index)] for index in range(4)),
    )
    reductions = {
        name: gf2_boolean_unit_reduce(getattr(blocks, name)) for name in ("C", "D", "T")
    }
    return {
        "module": "M_x0_plus_x1",
        "omega2_top": top_audit,
        "omega2_projective_cover": cover_audit,
        "omega3": {
            "dimension_vector": cover_audit["kernel_dimension_vector"],
            "rank_blocks": {
                name: _reduction_record(
                    reduction,
                    STRATUM_ORIGINAL_PARAMETERS,
                )
                for name, reduction in reductions.items()
            },
            "pairing_rank_distribution": _pairing_distribution(
                reductions,
                STRATUM_PARAMETER_COUNT,
            ),
        },
    }


def _mx1_depth3(
    *,
    chart: GF2BooleanFilteredQuotientChart,
    minimal,
) -> dict[str, object]:
    coordinate = _coordinate_projective_presentation(
        chart,
        minimal=minimal,
        forward_arrow_scalars=(0, 1),
    )
    records = []
    for q_value in (0, 1):
        substitution = _q_stratum_substitution(q_value)
        omega2 = {
            key: _matrix_substitute(matrix, substitution)
            for key, matrix in coordinate["omega2_arrows"].items()
        }
        generators, top_audit = _constant_module_top(omega2)
        omega3, cover_audit = _module_projective_cover_kernel(
            chart=chart,
            module_arrows=omega2,
            generators=generators,
            algebra_substitution=substitution,
        )
        blocks = gf2_boolean_coordinate_rank_blocks(
            normalized_forward_arrow=omega3[(0, 1)],
            kernel_forward_arrows=(omega3[(0, 0)],),
            backward_arrows=tuple(omega3[(1, index)] for index in range(4)),
        )
        reductions = {
            name: gf2_boolean_unit_reduce(getattr(blocks, name))
            for name in ("C", "D", "T")
        }
        records.append(
            {
                "q_value": q_value,
                "equation": f"z1+z10={q_value}",
                "parameter_count": len(Q_STRATUM_ORIGINAL_PARAMETERS),
                "tail_count": 1 << len(Q_STRATUM_ORIGINAL_PARAMETERS),
                "omega2_top": top_audit,
                "omega2_projective_cover": cover_audit,
                "omega3": {
                    "dimension_vector": cover_audit["kernel_dimension_vector"],
                    "rank_blocks": {
                        name: _reduction_record(
                            reduction,
                            Q_STRATUM_ORIGINAL_PARAMETERS,
                        )
                        for name, reduction in reductions.items()
                    },
                    "pairing_rank_distribution": (
                        _pairing_distribution(
                            reductions,
                            len(Q_STRATUM_ORIGINAL_PARAMETERS),
                        )
                    ),
                },
            }
        )
    return {
        "module": "M_x1",
        "stratifying_function": "q=z1+z10",
        "strata": records,
    }


def _mx0_depth3(
    *,
    chart: GF2BooleanFilteredQuotientChart,
    minimal,
) -> dict[str, object]:
    coordinate = _coordinate_projective_presentation(
        chart,
        minimal=minimal,
        forward_arrow_scalars=(1, 0),
    )
    records = []
    for z12 in (0, 1):
        for z13 in (0, 1):
            substitution = _x0_top_stratum_substitution(z12, z13)
            omega2 = {
                key: _matrix_substitute(matrix, substitution)
                for key, matrix in coordinate["omega2_arrows"].items()
            }
            generators, top_audit = _constant_module_top(omega2)
            omega3, cover_audit = _module_projective_cover_kernel(
                chart=chart,
                module_arrows=omega2,
                generators=generators,
                algebra_substitution=substitution,
            )
            blocks = gf2_boolean_coordinate_rank_blocks(
                normalized_forward_arrow=omega3[(0, 0)],
                kernel_forward_arrows=(omega3[(0, 1)],),
                backward_arrows=tuple(omega3[(1, index)] for index in range(4)),
            )
            reductions = {
                name: gf2_boolean_unit_reduce(getattr(blocks, name))
                for name in ("C", "D", "T")
            }
            records.append(
                {
                    "z12": z12,
                    "z13": z13,
                    "equations": [
                        f"z12={z12}",
                        f"z13={z13}",
                    ],
                    "parameter_count": len(X0_TOP_STRATUM_ORIGINAL_PARAMETERS),
                    "tail_count": 1 << len(X0_TOP_STRATUM_ORIGINAL_PARAMETERS),
                    "omega2_top": top_audit,
                    "omega2_projective_cover": cover_audit,
                    "omega3": {
                        "dimension_vector": cover_audit["kernel_dimension_vector"],
                        "rank_blocks": {
                            name: _reduction_record(
                                reduction,
                                X0_TOP_STRATUM_ORIGINAL_PARAMETERS,
                            )
                            for name, reduction in reductions.items()
                        },
                        "pairing_rank_distribution": (
                            _pairing_distribution(
                                reductions,
                                len(X0_TOP_STRATUM_ORIGINAL_PARAMETERS),
                            )
                        ),
                    },
                }
            )
    return {
        "module": "M_x0",
        "stratifying_coordinates": ["z12", "z13"],
        "strata": records,
    }


def _qpa_depth_sample(
    *,
    minimal,
    slots,
    tail_expressions: tuple[GF2BooleanPolynomial, ...],
    module: str,
    assignment: int,
    expected_omega2: tuple[int, int],
    expected_omega3: tuple[int, int],
) -> dict[str, object]:
    tail_bits = sum(
        gf2_boolean_evaluate(expression, assignment) << slot_index
        for slot_index, expression in enumerate(tail_expressions)
    )
    quotient = gf2_multi_filtered_bipartite_qpa_quotient(
        minimal,
        slots,
        tail_bits,
        fixture.ARROWS,
    )
    forward = MODULES[module]
    coordinate = quotient.module_from_integer_matrices(
        [1, 1],
        [
            ("x0", [[forward[0]]]),
            ("x1", [[forward[1]]]),
            ("y0", [[0]]),
            ("y1", [[0]]),
            ("y2", [[0]]),
            ("y3", [[0]]),
        ],
    )
    omega1 = coordinate.projective_cover().kernel()
    omega2 = omega1.projective_cover().kernel()
    omega3 = omega2.projective_cover().kernel()
    omega2_pairing = _composition_pairing_rank(
        coordinate,
        omega2,
    )
    omega3_pairing = _composition_pairing_rank(
        coordinate,
        omega3,
    )
    omega2_dimension = tuple(int(value) for value in omega2.dimension_vector)
    omega3_dimension = tuple(int(value) for value in omega3.dimension_vector)
    if (
        int(quotient.dimension()) != 36
        or omega2_dimension != expected_omega2
        or omega3_dimension != expected_omega3
        or omega2_pairing[2] != 0
        or omega3_pairing[2] != 0
    ):
        raise RuntimeError("a QPA depth-three oracle sample changed")
    return {
        "module": module,
        "stratum_assignment": assignment,
        "tail_bits": tail_bits,
        "quotient_dimension": int(quotient.dimension()),
        "omega1_dimension_vector": [int(value) for value in omega1.dimension_vector],
        "omega2_dimension_vector": list(omega2_dimension),
        "omega3_dimension_vector": list(omega3_dimension),
        "omega2_hom_dimensions_and_pairing_rank": list(omega2_pairing),
        "omega3_hom_dimensions_and_pairing_rank": list(omega3_pairing),
    }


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


def _stratum_tail_expressions(family):
    if family.parameter_count != fixture.INITIAL_PARAMETER_COUNT:
        raise RuntimeError("the orbit-24 initial chart changed")
    flat_surviving = FULL_FLAT_ORIGINAL_PARAMETERS
    flat_position = {parameter: index for index, parameter in enumerate(flat_surviving)}
    flat_substitution = (
        GF2_BOOLEAN_ZERO,
        *(frozenset((1 << flat_position[parameter],)) for parameter in flat_surviving),
    )
    if (
        flat_surviving != FULL_FLAT_ORIGINAL_PARAMETERS
        or len(flat_substitution) != family.parameter_count
    ):
        raise RuntimeError("the orbit-24 full flat chart changed")
    flat_expressions = tuple(
        gf2_boolean_substitute(expression, flat_substitution)
        for expression in family.tail_expressions
    )

    stratum_position = {
        parameter: index for index, parameter in enumerate(STRATUM_ORIGINAL_PARAMETERS)
    }
    p_one_substitution = []
    for parameter in FULL_FLAT_ORIGINAL_PARAMETERS:
        if parameter == 7:
            p_one_substitution.append(
                frozenset(
                    (
                        0,
                        1 << stratum_position[9],
                        ((1 << stratum_position[11]) | (1 << stratum_position[16])),
                        ((1 << stratum_position[13]) | (1 << stratum_position[18])),
                    )
                )
            )
        else:
            p_one_substitution.append(frozenset((1 << stratum_position[parameter],)))
    expressions = tuple(
        gf2_boolean_substitute(expression, p_one_substitution)
        for expression in flat_expressions
    )
    return expressions, {
        "initial_parameter_count": family.parameter_count,
        "full_flat_equation": "z0=0",
        "full_flat_surviving_original_parameters": list(flat_surviving),
        "full_flat_parameter_count": len(flat_surviving),
        "full_flat_tail_count": 1 << len(flat_surviving),
        "controlled_depth_residual_equation": ("z7+z9+z11*z16+z13*z18=1"),
        "residual_surviving_original_parameters": list(STRATUM_ORIGINAL_PARAMETERS),
        "residual_parameter_count": len(STRATUM_ORIGINAL_PARAMETERS),
        "residual_tail_count": 1 << len(STRATUM_ORIGINAL_PARAMETERS),
    }


def _assert_output(output: dict[str, object]) -> None:
    flat = output["flat_chart"]
    degree7 = flat["degree7"]
    graph = flat["graph"]
    quotient = output["quotient"]
    if (
        output["schema"] != "p9666-orbit24-p1-coordinate-depth3-v1"
        or output["status"] != "verified-computationally"
        or output["source"] != fixture.source_block()
        or [stage["degree"] for stage in flat["linear_stages"]] != [4, 5, 6]
        or [stage["output_parameter_dimension"] for stage in flat["linear_stages"]]
        != [18, 10, 26]
        or flat["nonlinear_stage"]["degree"] != 7
        or degree7["active_parameter_dimension"] != 16
        or degree7["inactive_parameter_dimension"] != 11
        or degree7["residual_row_count"] != 19
        or degree7["rank_distribution"]
        != {str(rank): count for rank, count in EXPECTED_DEGREE7_DISTRIBUTION}
        or degree7["flat_active_state_count"] != 256
        or degree7["flat_prefix_count"] != 1 << 19
        or graph["input_coordinates"] != [0, 1, 2, 3, 4, 5, 10, 12]
        or graph["maximum_anf_degree"] != 2
        or graph["projection_trials"] != 32
        or flat["parameterization"]["controlled_depth_residual_equation"]
        != "z7+z9+z11*z16+z13*z18=1"
        or [
            locus["flat_full_assignment_count"]
            for locus in flat["higher_flat_rank_loci"]
        ]
        != [1 << 22, 1 << 22]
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
    ):
        raise RuntimeError("the orbit-24 structural certificate changed")

    modules = {record["module"]: record for record in output["modules"]}
    if {
        name: record["pairing_rank_distribution"] for name, record in modules.items()
    } != {name: {"0": 1 << 21} for name in MODULES}:
        raise RuntimeError("the exact Omega2 residual changed")

    small = output["controlled_depth3"]
    if (
        small["omega2_top"]["dimension_vector"] != [1, 0]
        or small["omega2_projective_cover"]["kernel_dimension_vector"] != [6, 7]
        or small["omega3"]["pairing_rank_distribution"] != {"0": 1 << 21}
    ):
        raise RuntimeError("the small coordinate depth-three result changed")

    mx1 = output["controlled_depth3_M_x1"]["strata"]
    if [
        (
            row["q_value"],
            row["omega2_top"]["dimension_vector"],
            row["omega3"]["dimension_vector"],
            row["omega3"]["pairing_rank_distribution"],
        )
        for row in mx1
    ] != [
        (0, [4, 1], [31, 35], {"0": 1 << 20}),
        (1, [3, 1], [23, 26], {"0": 1 << 20}),
    ]:
        raise RuntimeError("the M_x1 depth-three result changed")

    mx0 = output["controlled_depth3_M_x0"]["strata"]
    if any(
        row["omega2_top"]["dimension_vector"] != [3, 2]
        or row["omega3"]["dimension_vector"] != [24, 27]
        or row["omega3"]["pairing_rank_distribution"] != {"0": 1 << 19}
        for row in mx0
    ):
        raise RuntimeError("the M_x0 depth-three result changed")
    if len(output["qpa_oracle_samples"]) != 7:
        raise RuntimeError("the QPA oracle coverage changed")
    expected_qpa = (
        ("M_x0_plus_x1", 0, 268_435_456, [2, 2], [6, 7]),
        ("M_x1", 0, 268_435_456, [10, 11], [31, 35]),
        (
            "M_x1",
            (1 << 0) | (1 << 20),
            584_383_987_712,
            [10, 11],
            [23, 26],
        ),
        ("M_x0", 0, 268_435_456, [18, 20], [24, 27]),
        ("M_x0", 1 << 11, 268_435_968, [18, 20], [24, 27]),
        (
            "M_x0",
            1 << 10,
            2_199_291_692_032,
            [18, 20],
            [24, 27],
        ),
        (
            "M_x0",
            (1 << 10) | (1 << 11),
            2_199_291_692_544,
            [18, 20],
            [24, 27],
        ),
    )
    observed_qpa = tuple(
        (
            row["module"],
            row["stratum_assignment"],
            row["tail_bits"],
            row["omega2_dimension_vector"],
            row["omega3_dimension_vector"],
        )
        for row in output["qpa_oracle_samples"]
    )
    if observed_qpa != expected_qpa or any(
        row["omega2_hom_dimensions_and_pairing_rank"][2] != 0
        or row["omega3_hom_dimensions_and_pairing_rank"][2] != 0
        for row in output["qpa_oracle_samples"]
    ):
        raise RuntimeError("the QPA depth-three oracle changed")


def produce_record() -> dict[str, object]:
    """Recompute and return the exact controlled-depth certificate."""

    started = time.perf_counter()
    minimal = fixture.MINIMAL_RELATION_LAYERS
    slots = fixture.slots()
    print("orbit 24: exact first nonlinear chart", flush=True)
    first = gf2_first_nonlinear_flat_chart(
        arrows=fixture.ARROWS,
        quotient_layers=fixture.LAYERS,
        minimal_relations=minimal,
        slots=slots,
        first_degree=4,
        last_degree=7,
        limits=WORK_LIMITS,
    )
    if first is None or first.nonlinear_degree != 7:
        raise RuntimeError("orbit 24 did not reach its degree-seven core")
    family = gf2_boolean_tail_graph_chart(
        slots=slots,
        active_tail_basis=first.core.active_tail_basis,
        inactive_tail_basis=first.core.inactive_tail_basis,
        flat_active_states=first.core.flat_active_states,
        graph_input_dimension=8,
        free_target_degrees=(8,),
        limits=WORK_LIMITS,
    )
    higher_loci = []
    for degree in (8, 9):
        print(f"orbit 24: exact degree-{degree} flat locus", flush=True)
        locus = gf2_boolean_filtered_flat_rank_locus(
            arrow_counts=fixture.ARROWS,
            minimal_relations=minimal,
            slots=slots,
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

    tail_expressions, parameterization = _stratum_tail_expressions(family)
    print("orbit 24 p=1: complete symbolic quotient", flush=True)
    chart = gf2_boolean_filtered_quotient_chart(
        arrow_counts=fixture.ARROWS,
        minimal_relations=minimal,
        slots=slots,
        tail_expressions=tail_expressions,
        max_degree=MAX_DEGREE,
    )
    modules = []
    for module in MODULES:
        print(f"orbit 24 p=1: exact Omega2 screen for {module}", flush=True)
        modules.append(
            _coordinate_data(
                module=module,
                chart=chart,
                minimal=minimal,
            )
        )
    print(
        "orbit 24 p=1: exact Omega3 screen for M_x0_plus_x1",
        flush=True,
    )
    depth3 = _sum_coordinate_depth3(
        chart=chart,
        minimal=minimal,
    )
    print(
        "orbit 24 p=1: exact two-stratum Omega3 screen for M_x1",
        flush=True,
    )
    mx1_depth3 = _mx1_depth3(
        chart=chart,
        minimal=minimal,
    )
    print(
        "orbit 24 p=1: exact four-stratum Omega3 screen for M_x0",
        flush=True,
    )
    mx0_depth3 = _mx0_depth3(
        chart=chart,
        minimal=minimal,
    )
    print("orbit 24 p=1: targeted QPA depth-three oracles", flush=True)
    qpa_samples = [
        _qpa_depth_sample(
            minimal=minimal,
            slots=slots,
            tail_expressions=tail_expressions,
            module="M_x0_plus_x1",
            assignment=0,
            expected_omega2=(2, 2),
            expected_omega3=(6, 7),
        ),
        _qpa_depth_sample(
            minimal=minimal,
            slots=slots,
            tail_expressions=tail_expressions,
            module="M_x1",
            assignment=0,
            expected_omega2=(10, 11),
            expected_omega3=(31, 35),
        ),
        _qpa_depth_sample(
            minimal=minimal,
            slots=slots,
            tail_expressions=tail_expressions,
            module="M_x1",
            assignment=(1 << 0) | (1 << 20),
            expected_omega2=(10, 11),
            expected_omega3=(23, 26),
        ),
        *[
            _qpa_depth_sample(
                minimal=minimal,
                slots=slots,
                tail_expressions=tail_expressions,
                module="M_x0",
                assignment=(z12 << 10) | (z13 << 11),
                expected_omega2=(18, 20),
                expected_omega3=(24, 27),
            )
            for z12 in (0, 1)
            for z13 in (0, 1)
        ],
    ]
    layer_counts = {
        degree: sum(
            basis_degree == degree for _start, basis_degree, _word in chart.basis
        )
        for degree in range(MAX_DEGREE + 1)
    }
    output = {
        "schema": "p9666-orbit24-p1-coordinate-depth3-v1",
        "status": "verified-computationally",
        "field": "GF(2)",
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
            "degree7": first.core.to_dict(include_states=False),
            "graph": {
                "ambient_dimension": (family.active_graph.ambient_dimension),
                "input_dimension": family.active_graph.input_dimension,
                "input_coordinates": list(family.active_graph.input_coordinates),
                "maximum_anf_degree": (family.active_graph.maximum_anf_degree),
                "projection_trials": (family.active_graph.projection_trials),
            },
            "initial_parameter_count": family.parameter_count,
            "higher_flat_rank_loci": [
                locus.to_dict(include_assignments=False) for locus in higher_loci
            ],
            "parameterization": parameterization,
        },
        "stratum": {
            "full_flat_parameter_count": FULL_FLAT_PARAMETER_COUNT,
            "equation": "z7+z9+z11*z16+z13*z18=1",
            "parameter_count": STRATUM_PARAMETER_COUNT,
            "tail_count": 1 << STRATUM_PARAMETER_COUNT,
            "surviving_original_parameters": list(STRATUM_ORIGINAL_PARAMETERS),
        },
        "quotient": {
            "dimension": len(chart.basis),
            "layer_dimensions": {
                str(degree): layer_counts[degree] for degree in range(MAX_DEGREE + 1)
            },
            "relation_echelon_audit": chart.audit.to_dict(),
        },
        "modules": modules,
        "controlled_depth3": depth3,
        "controlled_depth3_M_x1": mx1_depth3,
        "controlled_depth3_M_x0": mx0_depth3,
        "qpa_oracle_samples": qpa_samples,
        "all_coordinate_modules_fail_to_recur_at_omega2": all(
            module["pairing_rank_lower_bound"] == 0
            and set(module["pairing_rank_distribution"]) == {"0"}
            for module in modules
        ),
        "conclusion": {
            "exact_residual_equation_in_full_flat_chart": ("z7+z9+z11*z16+z13*z18=1"),
            "residual_tail_count": 1 << 21,
            "all_three_nonzero_coordinate_modules_have_zero_pairing_at_omega2": (True),
            "all_three_nonzero_coordinate_modules_have_zero_pairing_at_omega3": (True),
            "coordinate_module_recurrence_detector_vanishes_through_omega3": (True),
            "family_closed_by_this_computation": False,
            "infinite_global_dimension_decided_on_residual": False,
            "finite_global_dimension_established_on_residual": False,
        },
        "software": _software(),
        "verification_program": str(Path(__file__).resolve()),
        "exact_command": (
            "uv run python "
            "experiments/cartan-determinant-counterexample/"
            "p9666-orbit24-controlled-depth/verify.py"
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
            "modules": [
                {
                    "module": module["module"],
                    "pairing": module["pairing_rank_distribution"],
                    "blocks": {
                        name: (
                            block["unit_rank"],
                            block["residual_rows_in_original_chart_labels"],
                        )
                        for name, block in module["rank_blocks"].items()
                    },
                }
                for module in output["modules"]
            ],
            "seconds": output["verification_seconds"],
        }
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
