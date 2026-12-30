"""Exact GF(2) pre-flatness raw-tail zero-pattern upper envelope."""

from __future__ import annotations

from collections import defaultdict
from typing import Any

import fixture
from incidence import MAX_DEGREE, structural_matching

from lib.cartan_rank_two.filtered_tail_rank import (
    _block_offsets,
    filtered_ideal_row_templates,
)
from lib.cartan_rank_two.flags import bipartite_words
from lib.cartan_rank_two.symbolic_recurrence import (
    GF2_BOOLEAN_ONE,
    GF2_BOOLEAN_ZERO,
    GF2BooleanFilteredQuotientChart,
    GF2BooleanKernelBasis,
    GF2BooleanRelationEchelonAudit,
    _embedded_block,
    _matrix_shape,
    _toggle,
    _transpose,
    _xor_sparse,
    gf2_boolean_add,
    gf2_boolean_coordinate_rank_blocks,
    gf2_boolean_degree,
    gf2_boolean_matrix_multiply,
    gf2_boolean_multiply,
    gf2_boolean_unit_reduce,
    gf2_boolean_zero_matrix,
    gf2_quadratic_monomial_complement,
)


def _formal_chart(*, minimal, slots) -> GF2BooleanFilteredQuotientChart:
    """Build the universal raw-tail rewrite chart, omitting flatness checks."""

    expressions = tuple(frozenset((1 << index,)) for index in range(len(slots)))
    offsets, _ambient = _block_offsets(fixture.ARROWS, MAX_DEGREE)
    templates = filtered_ideal_row_templates(
        fixture.ARROWS,
        minimal,
        slots,
        MAX_DEGREE,
    )
    by_degree: dict[
        int,
        list[tuple[int, tuple[tuple[int, int], ...]]],
    ] = defaultdict(list)
    for base, effects in templates:
        degree, _start = _embedded_block(base, offsets)
        by_degree[degree].append((base, effects))

    echelon = {}
    pivot_columns = {}
    dependent_tail_residual_count = 0
    dependent_row_count = 0
    for degree in range(2, MAX_DEGREE + 1):
        pivots = {}
        for base, effects in by_degree[degree]:
            tails = {}
            for slot_index, effect in effects:
                coefficient = expressions[slot_index]
                remaining = effect
                while remaining:
                    bit = remaining & -remaining
                    _toggle(
                        tails,
                        bit.bit_length() - 1,
                        coefficient,
                    )
                    remaining ^= bit
            value = base
            while value:
                pivot = value.bit_length() - 1
                previous = pivots.get(pivot)
                if previous is None:
                    pivots[pivot] = (value, tails)
                    break
                value ^= previous[0]
                _xor_sparse(tails, previous[1])
            if not value:
                dependent_row_count += 1
                if tails:
                    dependent_tail_residual_count += 1
        rows = tuple((pivot, *pivots[pivot]) for pivot in sorted(pivots, reverse=True))
        echelon[degree] = rows
        pivot_columns[degree] = tuple(pivot for pivot, _base, _tails in rows)

    pivot_sets = {degree: set(columns) for degree, columns in pivot_columns.items()}
    basis = [(0, 0, ()), (1, 0, ())]
    for start in (0, 1):
        for word in bipartite_words(fixture.ARROWS, start, 1):
            basis.append((start, 1, word))
    for degree in range(2, MAX_DEGREE + 1):
        for start in (0, 1):
            offset, _width = offsets[(degree, start)]
            for word_index, word in enumerate(
                bipartite_words(fixture.ARROWS, start, degree)
            ):
                if offset + word_index not in pivot_sets[degree]:
                    basis.append((start, degree, word))
    basis_tuple = tuple(basis)
    audit = GF2BooleanRelationEchelonAudit(
        relation_multiple_count=len(templates),
        selected_basis_row_count=sum(map(len, echelon.values())),
        dependent_row_count=dependent_row_count,
        nontrivial_dependent_tail_residual_count=(dependent_tail_residual_count),
        all_dependent_tail_residuals_reduce_to_zero=False,
    )
    return GF2BooleanFilteredQuotientChart(
        arrow_counts=fixture.ARROWS,
        max_degree=MAX_DEGREE,
        basis=basis_tuple,
        audit=audit,
        _echelon=echelon,
        _quotient_index={entry: index for index, entry in enumerate(basis_tuple)},
    )


def _formal_kernel(
    matrix,
) -> tuple[GF2BooleanKernelBasis, int]:
    """Use homogeneous unit pivots and retain unapplied flatness equations."""

    row_count, _column_count = _matrix_shape(matrix)
    equations = [
        {column: entry for column, entry in enumerate(row) if entry}
        for row in _transpose(matrix)
    ]
    pivot_rows = []
    while True:
        choice = next(
            (
                (row_index, column)
                for row_index, row in enumerate(equations)
                for column, entry in row.items()
                if entry == GF2_BOOLEAN_ONE
            ),
            None,
        )
        if choice is None:
            break
        pivot_row_index, pivot_column = choice
        pivot_row = equations.pop(pivot_row_index)
        for row in equations:
            coefficient = row.get(pivot_column, GF2_BOOLEAN_ZERO)
            if coefficient:
                for column, entry in pivot_row.items():
                    _toggle(
                        row,
                        column,
                        gf2_boolean_multiply(coefficient, entry),
                    )
        for _old_column, old_row in pivot_rows:
            coefficient = old_row.get(
                pivot_column,
                GF2_BOOLEAN_ZERO,
            )
            if coefficient:
                for column, entry in pivot_row.items():
                    _toggle(
                        old_row,
                        column,
                        gf2_boolean_multiply(coefficient, entry),
                    )
        pivot_rows.append((pivot_column, pivot_row))
    pivot_columns = tuple(column for column, _row in pivot_rows)
    if len(set(pivot_columns)) != len(pivot_columns):
        raise RuntimeError("a presentation pivot column was repeated")
    pivot_set = set(pivot_columns)
    free_columns = tuple(
        column for column in range(row_count) if column not in pivot_set
    )
    basis = gf2_boolean_zero_matrix(
        len(free_columns),
        row_count,
    )
    for basis_row, free_column in enumerate(free_columns):
        basis[basis_row][free_column] = GF2_BOOLEAN_ONE
        for pivot_column, equation in pivot_rows:
            basis[basis_row][pivot_column] = equation.get(
                free_column,
                GF2_BOOLEAN_ZERO,
            )
    kernel = GF2BooleanKernelBasis(
        rows=tuple(tuple(row) for row in basis),
        pivot_columns=pivot_columns,
        free_columns=free_columns,
    )
    residual_count = sum(
        bool(entry)
        for row in gf2_boolean_matrix_multiply(
            kernel.matrix(),
            matrix,
        )
        for entry in row
    )
    return kernel, residual_count


def _structural_rank(rows) -> tuple[int, list[dict[str, int]]]:
    column_labels = sorted({column for row in rows for column, _entry in row})
    column_position = {
        column: position for position, column in enumerate(column_labels)
    }
    adjacency = [[column_position[column] for column, _entry in row] for row in rows]
    rank, target_match = structural_matching(adjacency)
    return (
        rank,
        [
            {
                "residual_row": source,
                "original_column": column_labels[target],
            }
            for target, source in sorted(target_match.items())
        ],
    )


def formal_support_incidence(
    *,
    record: dict[str, Any],
    minimal,
    slots,
) -> dict[str, Any]:
    """Propagate independent raw slots and bound every flat specialization."""

    chart = _formal_chart(minimal=minimal, slots=slots)
    if len(chart.basis) != 36:
        raise RuntimeError("the formal P9666 quotient basis size changed")
    complement = gf2_quadratic_monomial_complement(
        arrow_counts=fixture.ARROWS,
        minimal_relations=minimal,
        target_start=0,
        annihilating_arrow_index=0,
    )
    prefixes = {0: complement.complement_word, 1: (0,)}
    regular = chart.right_arrow_matrices()
    presentation = chart.declared_right_projective_map(
        target_start=0,
        prefixes_by_source_start=prefixes,
    )
    kernels_and_equations = tuple(
        _formal_kernel(presentation[endpoint]) for endpoint in (0, 1)
    )
    kernels = tuple(row[0] for row in kernels_and_equations)
    arrows = {}
    preservation_residual_counts = {}
    for start in (0, 1):
        for arrow_index in range(fixture.ARROWS[start]):
            product = gf2_boolean_matrix_multiply(
                kernels[start].matrix(),
                regular[(start, arrow_index)],
            )
            restricted = [
                [row[column] for column in kernels[1 - start].free_columns]
                for row in product
            ]
            arrows[(start, arrow_index)] = restricted
            reconstructed = gf2_boolean_matrix_multiply(
                restricted,
                kernels[1 - start].matrix(),
            )
            preservation_residual_counts[f"{start},{arrow_index}"] = sum(
                bool(gf2_boolean_add(left, right))
                for left_row, right_row in zip(
                    product,
                    reconstructed,
                    strict=True,
                )
                for left, right in zip(
                    left_row,
                    right_row,
                    strict=True,
                )
            )
    blocks = gf2_boolean_coordinate_rank_blocks(
        normalized_forward_arrow=arrows[(0, 1)],
        kernel_forward_arrows=(arrows[(0, 0)],),
        backward_arrows=tuple(arrows[(1, index)] for index in range(fixture.ARROWS[1])),
    )
    reductions = {
        name: gf2_boolean_unit_reduce(matrix)
        for name, matrix in (
            ("C", blocks.C),
            ("D", blocks.D),
            ("T", blocks.T),
        )
    }
    result_blocks = {}
    for name, reduction in reductions.items():
        entries = [entry for row in reduction.residual_rows for _column, entry in row]
        structural_rank, matching = _structural_rank(reduction.residual_rows)
        result_blocks[name] = {
            "unit_rank": reduction.unit_rank,
            "residual_nonzero_rows": len(reduction.residual_rows),
            "residual_nonzero_columns": len(reduction.residual_columns),
            "residual_nonzero_entries": len(entries),
            "residual_structural_rank_upper_bound": structural_rank,
            "residual_structural_matching": matching,
            "distinct_residual_polynomials": len(set(entries)),
            "maximum_polynomial_anf_degree": max(
                (gf2_boolean_degree(entry) for entry in entries),
                default=-1,
            ),
            "maximum_polynomial_monomial_count": max(
                (len(entry) for entry in entries),
                default=0,
            ),
            "residual_rows": reduction.serialized_rows(),
        }
    expected = record["coordinate_rank_formula"]
    for name, key in (
        ("C", "rank_A"),
        ("D", "rank_B"),
        ("T", "rank_block"),
    ):
        if result_blocks[name]["unit_rank"] != int(expected[key]):
            raise RuntimeError(f"formal {name} unit rank changed")
    excess = fixture.homogeneous_excess(record)
    c_cap = result_blocks["C"]["residual_structural_rank_upper_bound"]
    d_cap = result_blocks["D"]["residual_structural_rank_upper_bound"]
    return {
        "raw_tail_model": (
            "one independent Boolean variable per same-parity tail slot; "
            "dependent flatness residuals deliberately not imposed"
        ),
        "generic_raw_assignment_need_not_define_an_algebra": True,
        "every_flat_specialization_is_covered": True,
        "raw_dependent_relation_residual_count": (
            chart.audit.nontrivial_dependent_tail_residual_count
        ),
        "presentation_residual_equation_counts": [
            row[1] for row in kernels_and_equations
        ],
        "formal_arrow_preservation_residual_counts": (preservation_residual_counts),
        "blocks": result_blocks,
        "homogeneous_excess": excess,
        "support_rank_caps": {"C": c_cap, "D": d_cap},
        "support_only_pairing_rank_lower_bound": (excess - c_cap - d_cap),
        "closes_from_formal_support_alone": (excess - c_cap - d_cap >= 1),
    }
