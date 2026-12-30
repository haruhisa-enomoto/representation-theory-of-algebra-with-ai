"""Local exact module helpers for the orbit-3 recurrence certificate."""

from __future__ import annotations

from typing import Any

from lib.cartan_rank_two.flags import bipartite_words
from lib.cartan_rank_two.gf2 import gf2_canonical_basis
from lib.cartan_rank_two.symbolic_recurrence import (
    GF2_BOOLEAN_ONE,
    GF2_BOOLEAN_ZERO,
    GF2BooleanFilteredQuotientChart,
    GF2BooleanMatrix,
    GF2BooleanPolynomial,
    gf2_boolean_add,
    gf2_boolean_evaluate,
    gf2_boolean_left_kernel_basis,
    gf2_boolean_matrix_multiply,
    gf2_boolean_restrict_left_kernel_action,
    gf2_boolean_substitute,
    gf2_boolean_unit_row_basis,
    gf2_boolean_zero_matrix,
)


def _bit(value: Any) -> int:
    representative = value.representative
    if representative not in (0, 1):
        raise RuntimeError(f"unexpected GF(2) scalar {value!r}")
    return int(representative)


def matrices(value: Any) -> list[list[list[int]]]:
    """Convert QPA GF(2) matrices to ordinary integer matrices."""

    return [[[_bit(entry) for entry in row] for row in matrix] for matrix in value]


def composition_pairing_rank(
    module: Any,
    target: Any,
) -> tuple[int, int, int]:
    """Return both Hom dimensions and the composition-pairing rank."""

    forward = module.hom_basis_to(target)
    backward = target.hom_basis_to(module)
    if forward is None or backward is None:
        raise RuntimeError("QPA rejected a Hom calculation")
    identity = matrices(module.identity().vertex_matrices)
    zero = matrices(module.identity().zero().vertex_matrices)
    rows = []
    for embedding in forward:
        encoded = 0
        for index, retraction in enumerate(backward):
            composition = matrices(embedding.compose(retraction).vertex_matrices)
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


def _residual_rank(reduction: Any, assignment: int) -> int:
    rows = []
    for row in reduction.residual_rows:
        rows.append(
            sum(
                gf2_boolean_evaluate(polynomial, assignment) << column
                for column, polynomial in row
            )
        )
    return len(gf2_canonical_basis(rows))


def pairing_distribution(
    reductions: dict[str, Any],
    parameter_count: int,
) -> dict[str, int]:
    """Exhaust the active Boolean variables of a C/D/T rank formula."""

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


def polynomial_label(
    polynomial: GF2BooleanPolynomial,
    original_parameters: tuple[int, ...],
) -> str:
    """Render a Boolean polynomial using the enclosing chart labels."""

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


def reduction_record(
    reduction: Any,
    original_parameters: tuple[int, ...],
) -> dict[str, object]:
    """Return a compact exact record of a symbolic unit reduction."""

    return {
        "unit_rank": reduction.unit_rank,
        "summary": reduction.summary(),
        "residual_rows": reduction.serialized_rows(),
        "residual_rows_in_original_chart_labels": [
            {
                "row": row_index,
                "entries": {
                    str(column): polynomial_label(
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


def matrix_add(
    left: GF2BooleanMatrix,
    right: GF2BooleanMatrix,
) -> GF2BooleanMatrix:
    """Add two Boolean-polynomial matrices."""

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


def coordinate_projective_presentation(
    chart: GF2BooleanFilteredQuotientChart,
    *,
    minimal: Any,
    forward_arrow_scalars: tuple[int, int],
) -> dict[str, object]:
    """Construct the Claim-60 presentation for a nonzero coordinate module."""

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


def act_row(
    row: list[GF2BooleanPolynomial],
    word: tuple[int, ...],
    arrows: dict[tuple[int, int], GF2BooleanMatrix],
    *,
    start: int,
) -> list[GF2BooleanPolynomial]:
    """Act on one module row by a path word."""

    answer = [row]
    endpoint = start
    for arrow in word:
        answer = gf2_boolean_matrix_multiply(
            answer,
            arrows[(endpoint, arrow)],
        )
        endpoint = 1 - endpoint
    return answer[0]


def matrix_substitute(
    matrix: GF2BooleanMatrix,
    substitution: tuple[GF2BooleanPolynomial, ...],
) -> GF2BooleanMatrix:
    """Apply a Boolean chart substitution entrywise."""

    return [
        [gf2_boolean_substitute(entry, substitution) for entry in row] for row in matrix
    ]


def constant_module_top(
    arrows: dict[tuple[int, int], GF2BooleanMatrix],
) -> tuple[
    dict[int, list[list[GF2BooleanPolynomial]]],
    dict[str, object],
]:
    """Return a constant unit-basis top and its coordinate generators."""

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


def module_projective_cover_kernel(
    *,
    chart: GF2BooleanFilteredQuotientChart,
    module_arrows: dict[tuple[int, int], GF2BooleanMatrix],
    generators: dict[int, list[list[GF2BooleanPolynomial]]],
    algebra_substitution: tuple[GF2BooleanPolynomial, ...] | None,
) -> tuple[dict[tuple[int, int], GF2BooleanMatrix], dict[str, object]]:
    """Construct the actual minimal projective cover and its kernel."""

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
            act_row(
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
        "source_dimension_vector": list(
            len(projective_basis[endpoint]) for endpoint in (0, 1)
        ),
        "map_rank_vector": list(image_ranks),
        "target_dimension_vector": list(target_dimensions),
        "kernel_dimension_vector": list(kernel_dimensions),
        "kernel_inside_source_radical": True,
        "is_minimal_and_surjective": True,
    }
