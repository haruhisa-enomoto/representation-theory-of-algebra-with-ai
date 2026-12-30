#!/usr/bin/env python3
"""Symbolic ambient-rank proof on the complete P9666 orbit-2 flat chart.

This constructs the fixed presentation

    e_0 A<2> + e_1 A<1> -> e_0 A,   (b_0,b_1) |-> x1*y0*b_0+x0*b_1,

directly in a filtration-compatible path basis.  All matrix entries are
Boolean ANFs in the 22 exact flat-chart parameters.  Constant unit pivots
then reduce Claim 57's ambient C and D blocks.
"""

from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import sys
import time


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two.symbolic_recurrence import (  # noqa: E402
    GF2_BOOLEAN_ZERO as ZERO,
    GF2BooleanFilteredQuotientChart,
    GF2BooleanPolynomial as Poly,
    gf2_boolean_add as add,
    gf2_boolean_degree as poly_degree,
    gf2_boolean_filtered_quotient_chart,
    gf2_boolean_left_kernel_basis,
    gf2_boolean_matrix_horizontal as horizontal,
    gf2_boolean_matrix_multiply as matrix_multiply,
    gf2_boolean_matrix_rank_at as binary_rank_at,
    gf2_boolean_multiply as multiply,
    gf2_boolean_restrict_left_kernel_action,
    gf2_boolean_unit_reduce,
    gf2_boolean_zero_matrix as zero_matrix,
)

import _shared  # noqa: E402
import fixture  # noqa: E402


def flat_tail_expressions(output_dir: Path) -> tuple[tuple[Poly, ...], int]:
    degree7 = _shared.read_json(output_dir, "degree7_active_enum.json")
    graph = _shared.read_json(output_dir, "degree7_graph.json")
    degree8 = _shared.read_json(output_dir, "degree8_symbolic_core.json")
    source = fixture.source_block()
    if any(
        row.get("source") != source
        for row in (degree7, graph, degree8)
    ):
        raise RuntimeError("a flat-chart phase is not bound to orbit 2")
    expressions, parameter_count, _layout = _shared.degree7_tail_expressions(
        degree7,
        graph,
    )
    if parameter_count != degree8["core"]["parameter_count"]:
        raise RuntimeError("the degree-eight chart parameter count changed")
    substitution = tuple(
        tuple(row)
        for row in degree8["flat_parameterization"][
            "original_parameter_expressions"
        ]
    )
    expressions = _shared.substitute_tail_expressions(
        expressions,
        substitution,
    )
    final_count = int(
        degree8["flat_parameterization"]["final_parameter_count"]
    )
    if final_count != 22:
        raise RuntimeError("the complete orbit-2 flat chart is not 22-dimensional")
    return tuple(frozenset(row) for row in expressions), final_count


def build_presentation_matrices(
    chart: GF2BooleanFilteredQuotientChart,
) -> dict[str, list[list[Poly]]]:
    names = (("x0", "x1"), ("y0", "y1", "y2", "y3"))
    arrow_matrices = {
        names[start][index]: matrix
        for (start, index), matrix in chart.right_arrow_matrices().items()
    }
    f_by_endpoint = chart.declared_right_projective_map(
        target_start=0,
        prefixes_by_source_start={
            0: (1, 0),  # g=x1*y0
            1: (0,),  # u=x0
        },
    )
    if (
        len(arrow_matrices["x0"]),
        len(arrow_matrices["y0"]),
    ) != (17, 19):
        raise RuntimeError("the regular module dimension vector changed")
    if (
        len(f_by_endpoint[0][0]),
        len(f_by_endpoint[1][0]),
    ) != (8, 9):
        raise RuntimeError("the e0 projective dimension vector changed")
    return {
        **arrow_matrices,
        "F0": f_by_endpoint[0],
        "F1": f_by_endpoint[1],
    }


def ambient_blocks(
    matrices: dict[str, list[list[Poly]]],
) -> tuple[list[list[Poly]], list[list[Poly]], list[list[Poly]]]:
    x = matrices["x1"]
    u = matrices["x0"]
    ys = [matrices[f"y{index}"] for index in range(4)]
    f0 = matrices["F0"]
    f1 = matrices["F1"]
    xy = [matrix_multiply(x, y) for y in ys]
    yx = [matrix_multiply(y, x) for y in ys]
    c_hat = horizontal(f0, u, *xy)

    d_hat = zero_matrix(93, 63)
    # Top U*c+F0*q block.
    for row in range(17):
        d_hat[row][:19] = u[row]
        d_hat[row][19:27] = f0[row]
    # Four Y_j*X*c+F1*r_j blocks.
    for index, product in enumerate(yx):
        row_start = 17 + 19 * index
        column_start = 27 + 9 * index
        for row in range(19):
            d_hat[row_start + row][:19] = product[row]
            d_hat[row_start + row][column_start : column_start + 9] = (
                f1[row]
            )

    x_hat = zero_matrix(17, 63)
    for row in range(17):
        x_hat[row][:19] = x[row]
    t_hat = zero_matrix(110, 158)
    for row in range(17):
        t_hat[row][:95] = c_hat[row]
        t_hat[row][95:] = x_hat[row]
    for row in range(93):
        t_hat[17 + row][95:] = d_hat[row]
    return c_hat, d_hat, t_hat


def ordinary_blocks(
    matrices: dict[str, list[list[Poly]]],
) -> tuple[
    list[list[Poly]],
    list[list[Poly]],
    list[list[Poly]],
    dict[str, object],
]:
    kernel0 = gf2_boolean_left_kernel_basis(matrices["F0"])
    kernel1 = gf2_boolean_left_kernel_basis(matrices["F1"])
    if (len(kernel0.rows), len(kernel1.rows)) != (10, 11):
        raise RuntimeError("the second syzygy dimension vector changed")
    arrows = {}
    for name in ("x0", "x1"):
        arrows[name] = gf2_boolean_restrict_left_kernel_action(
            kernel0,
            matrices[name],
            kernel1,
        )
    for name in ("y0", "y1", "y2", "y3"):
        arrows[name] = gf2_boolean_restrict_left_kernel_action(
            kernel1,
            matrices[name],
            kernel0,
        )
    x = arrows["x1"]
    u = arrows["x0"]
    ys = [arrows[f"y{index}"] for index in range(4)]
    xy = [matrix_multiply(x, y) for y in ys]
    yx = [matrix_multiply(y, x) for y in ys]
    c_matrix = horizontal(u, *xy)
    d_matrix = [*u, *(row for product in yx for row in product)]
    x_hat = horizontal(x)
    t_matrix = zero_matrix(64, 62)
    for row in range(10):
        t_matrix[row][:51] = c_matrix[row]
        t_matrix[row][51:] = x_hat[row]
    for row in range(54):
        t_matrix[10 + row][51:] = d_matrix[row]
    return c_matrix, d_matrix, t_matrix, {
        "omega2_dimension_vector": [len(kernel0.rows), len(kernel1.rows)],
        "F0_pivot_columns": list(kernel0.pivot_columns),
        "F0_free_columns": list(kernel0.free_columns),
        "F1_pivot_columns": list(kernel1.pivot_columns),
        "F1_free_columns": list(kernel1.free_columns),
    }


def all_two_minors_zero(
    rows: list[dict[int, Poly]],
    columns: tuple[int, ...],
) -> tuple[bool, int, int, int]:
    checked = 0
    nonzero = 0
    maximum_monomials = 0
    for first_row in range(len(rows)):
        for second_row in range(first_row + 1, len(rows)):
            candidate_columns = tuple(
                sorted(set(rows[first_row]) | set(rows[second_row]))
            )
            for first_position, first_column in enumerate(candidate_columns):
                if first_column not in columns:
                    continue
                for second_column in candidate_columns[first_position + 1 :]:
                    if second_column not in columns:
                        continue
                    minor = add(
                        multiply(
                            rows[first_row].get(first_column, ZERO),
                            rows[second_row].get(second_column, ZERO),
                        ),
                        multiply(
                            rows[first_row].get(second_column, ZERO),
                            rows[second_row].get(first_column, ZERO),
                        ),
                    )
                    checked += 1
                    maximum_monomials = max(maximum_monomials, len(minor))
                    nonzero += bool(minor)
    return nonzero == 0, checked, nonzero, maximum_monomials


def assert_orbit2_rank_one_residual(
    rows: list[dict[int, Poly]],
    columns: tuple[int, ...],
) -> None:
    expected_entries = {frozenset((2, 128)), frozenset((256,))}
    entries = [entry for row in rows for entry in row.values()]
    if (
        len(rows) != 2
        or len(columns) != 1
        or len(entries) != 2
        or set(entries) != expected_entries
    ):
        raise RuntimeError("the orbit-2 D residual formula changed")


def relation_checks(
    matrices: dict[str, list[list[Poly]]],
) -> dict[str, object]:
    f0, f1 = matrices["F0"], matrices["F1"]
    arrow_names = ("x0", "x1", "y0", "y1", "y2", "y3")
    failures = [name for name in arrow_names if not matrices[name]]
    return {
        "all_six_regular_arrow_matrices_nonempty": not failures,
        "empty_arrow_matrices": failures,
        "F_shapes": [
            [len(f0), len(f0[0])],
            [len(f1), len(f1[0])],
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=_shared.DEFAULT_OUTPUT_DIR,
    )
    args = parser.parse_args()
    started = time.perf_counter()
    tail_expressions, parameter_count = flat_tail_expressions(args.output_dir)
    degree9 = _shared.read_json(args.output_dir, "degree9_symbolic_core.json")
    if (
        degree9.get("source") != fixture.source_block()
        or degree9["core"]["flat_tail_count"] != 1 << parameter_count
        or degree9["core"]["rank_distribution"] != {"18": 256}
    ):
        raise RuntimeError("degree nine imposes a further flatness condition")
    max_degree = 9
    chart = gf2_boolean_filtered_quotient_chart(
        arrow_counts=fixture.ARROWS,
        minimal_relations=fixture.MINIMAL_RELATION_LAYERS,
        slots=fixture.slots(),
        tail_expressions=tail_expressions,
        max_degree=max_degree,
    )
    basis = chart.basis
    layer_counts = Counter(degree for _start, degree, _word in basis)
    if len(basis) != 36:
        raise RuntimeError(f"the symbolic quotient basis has size {len(basis)}")
    matrices = build_presentation_matrices(chart)
    c_hat, d_hat, t_hat = ambient_blocks(matrices)
    c_matrix, d_matrix, t_matrix, omega2 = ordinary_blocks(matrices)
    homogeneous_ranks = {
        "C_hat": binary_rank_at(c_hat, 0),
        "D_hat": binary_rank_at(d_hat, 0),
        "T_hat": binary_rank_at(t_hat, 0),
        "C": binary_rank_at(c_matrix, 0),
        "D": binary_rank_at(d_matrix, 0),
        "T": binary_rank_at(t_matrix, 0),
        "F0": binary_rank_at(matrices["F0"], 0),
        "F1": binary_rank_at(matrices["F1"], 0),
    }
    c_reduction = gf2_boolean_unit_reduce(c_hat)
    d_reduction = gf2_boolean_unit_reduce(d_hat)
    t_reduction = gf2_boolean_unit_reduce(t_hat)
    ordinary_c_reduction = gf2_boolean_unit_reduce(c_matrix)
    ordinary_d_reduction = gf2_boolean_unit_reduce(d_matrix)
    ordinary_t_reduction = gf2_boolean_unit_reduce(t_matrix)
    d_residual = d_reduction.row_dicts()
    d_columns = d_reduction.residual_columns
    ordinary_d_residual = ordinary_d_reduction.row_dicts()
    ordinary_d_columns = ordinary_d_reduction.residual_columns
    d_minors = all_two_minors_zero(d_residual, d_columns)
    ordinary_d_minors = all_two_minors_zero(
        ordinary_d_residual,
        ordinary_d_columns,
    )
    assert_orbit2_rank_one_residual(d_residual, d_columns)
    assert_orbit2_rank_one_residual(
        ordinary_d_residual,
        ordinary_d_columns,
    )
    sample_assignments = (
        0,
        1,
        2,
        3,
        (1 << parameter_count) - 1,
        0x155555 & ((1 << parameter_count) - 1),
        0x2AAAAA & ((1 << parameter_count) - 1),
    )
    sample_ranks = [
        {
            "assignment": assignment,
            "C_hat": binary_rank_at(c_hat, assignment),
            "D_hat": binary_rank_at(d_hat, assignment),
            "T_hat": binary_rank_at(t_hat, assignment),
            "C": binary_rank_at(c_matrix, assignment),
            "D": binary_rank_at(d_matrix, assignment),
            "T": binary_rank_at(t_matrix, assignment),
            "excess": (
                binary_rank_at(t_hat, assignment)
                - binary_rank_at(c_hat, assignment)
                - binary_rank_at(d_hat, assignment)
            ),
        }
        for assignment in sample_assignments
    ]
    output = {
        "schema": "p9666-orbit2-symbolic-ambient-residual-rank-v1",
        "source": fixture.source_block(),
        "field": "GF(2)",
        "flat_chart_parameter_count": parameter_count,
        "flat_chart_point_count": 1 << parameter_count,
        "degree9_flat_tail_count": degree9["core"]["flat_tail_count"],
        "degree9_imposes_no_further_condition": True,
        "tail_coordinate_count": len(tail_expressions),
        "tail_expression_nonzero_count": sum(
            bool(poly) for poly in tail_expressions
        ),
        "tail_expression_maximum_anf_degree": max(
            poly_degree(poly) for poly in tail_expressions
        ),
        "quotient_basis_dimension": len(basis),
        "relation_echelon_audit": chart.audit.to_dict(),
        "quotient_layer_dimensions": {
            str(degree): layer_counts[degree]
            for degree in range(max_degree + 1)
        },
        "presentation_checks": relation_checks(matrices),
        "omega2_construction": omega2,
        "homogeneous_ranks": homogeneous_ranks,
        "C_hat_unit_pivots": c_reduction.unit_rank,
        "C_hat_residual": c_reduction.summary(),
        "C_hat_residual_is_zero": not c_reduction.residual_rows,
        "D_hat_unit_pivots": d_reduction.unit_rank,
        "D_hat_residual": d_reduction.summary(),
        "D_hat_residual_entries": d_reduction.serialized_rows(),
        "D_hat_all_two_minors_zero": d_minors[0],
        "D_hat_two_minors_checked": d_minors[1],
        "D_hat_nonzero_two_minors": d_minors[2],
        "D_hat_maximum_minor_monomial_count": d_minors[3],
        "T_hat_unit_pivots": t_reduction.unit_rank,
        "T_hat_residual": t_reduction.summary(),
        "T_hat_residual_is_zero": not t_reduction.residual_rows,
        "ordinary_C_unit_pivots": ordinary_c_reduction.unit_rank,
        "ordinary_C_residual": ordinary_c_reduction.summary(),
        "ordinary_C_residual_is_zero": not ordinary_c_reduction.residual_rows,
        "ordinary_D_unit_pivots": ordinary_d_reduction.unit_rank,
        "ordinary_D_residual": ordinary_d_reduction.summary(),
        "ordinary_D_residual_entries": (
            ordinary_d_reduction.serialized_rows()
        ),
        "ordinary_D_residual_formula": {
            "parameter_names": [
                f"z{index}" for index in range(parameter_count)
            ],
            "nonzero_column_entries": ["z1+z7", "z8"],
            "rank_8_condition": ["z1+z7=0", "z8=0"],
            "rank_8_tail_count": 1 << 20,
            "rank_9_tail_count": 3 << 20,
        },
        "ordinary_D_all_two_minors_zero": ordinary_d_minors[0],
        "ordinary_D_two_minors_checked": ordinary_d_minors[1],
        "ordinary_D_nonzero_two_minors": ordinary_d_minors[2],
        "ordinary_T_unit_pivots": ordinary_t_reduction.unit_rank,
        "ordinary_T_residual": ordinary_t_reduction.summary(),
        "ordinary_T_residual_is_zero": not ordinary_t_reduction.residual_rows,
        "sample_ambient_ranks": sample_ranks,
        "conclusion": {
            "ambient_C_hat_rank": (
                c_reduction.unit_rank
                if not c_reduction.residual_rows
                else None
            ),
            "ambient_D_hat_rank_upper_bound": (
                d_reduction.unit_rank + 1 if d_minors[0] else None
            ),
            "ambient_T_hat_rank": (
                t_reduction.unit_rank
                if not t_reduction.residual_rows
                else None
            ),
            "ambient_pairing_excess_lower_bound": (
                t_reduction.unit_rank
                - c_reduction.unit_rank
                - (d_reduction.unit_rank + 1)
                if (
                    not c_reduction.residual_rows
                    and d_minors[0]
                    and not t_reduction.residual_rows
                )
                else None
            ),
            "ordinary_C_rank": (
                ordinary_c_reduction.unit_rank
                if not ordinary_c_reduction.residual_rows
                else None
            ),
            "ordinary_D_rank_upper_bound": (
                ordinary_d_reduction.unit_rank + 1
                if ordinary_d_minors[0]
                else None
            ),
            "ordinary_T_rank": (
                ordinary_t_reduction.unit_rank
                if not ordinary_t_reduction.residual_rows
                else None
            ),
            "ordinary_rank_distribution": {
                "8,8,18": 1 << 20,
                "8,9,18": 3 << 20,
            },
            "composition_pairing_rank_distribution": {
                "2": 1 << 20,
                "1": 3 << 20,
            },
        },
        "seconds": time.perf_counter() - started,
    }
    output_path = args.output_dir / "symbolic_ambient_residual_rank.json"
    output_path.write_text(
        json.dumps(output, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
