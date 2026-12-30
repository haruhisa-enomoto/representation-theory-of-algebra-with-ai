#!/usr/bin/env python3
"""Certify the orbit-55 depth-two/depth-three split on its full flat chart.

The complete flat family is represented over

    GF(2)[z0,...,z21] / (zi^2-zi).

For the coordinate module M_x0, constant-unit reduction proves that the
Omega^2 coordinate-rank blocks depend only on z7.  The z7=0 stratum closes at
depth two.  On z7=1 this script constructs the actual projective cover of
Omega^2 and proves, over all remaining Boolean parameters at once, that the
coordinate-module pairing at Omega^3 has rank one.
"""

from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import sys
import time


ROOT = Path(__file__).resolve().parents[3]
DEFAULT_OUTPUT_DIR = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "p9666-orbit55-mixed-recurrence"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two.symbolic_recurrence import (  # noqa: E402
    GF2_BOOLEAN_ONE as ONE,
    GF2_BOOLEAN_ZERO as ZERO,
    GF2BooleanFilteredQuotientChart,
    GF2BooleanKernelBasis,
    GF2BooleanMatrix,
    GF2BooleanPolynomial as Poly,
    GF2BooleanUnitReduction,
    gf2_boolean_add as add,
    gf2_boolean_coordinate_rank_blocks,
    gf2_boolean_filtered_quotient_chart,
    gf2_boolean_left_kernel_basis,
    gf2_boolean_matrix_multiply as matrix_multiply,
    gf2_boolean_matrix_rank_at as binary_rank_at,
    gf2_boolean_matrix_specialize as specialize_matrix,
    gf2_boolean_restrict_left_kernel_action,
    gf2_boolean_unit_reduce,
    gf2_boolean_unit_row_basis,
    gf2_boolean_zero_matrix as zero_matrix,
)

from fixture import (  # noqa: E402
    ARROWS,
    MINIMAL_RELATION_LAYERS,
    slots,
)


ARROW_NAMES = (("x0", "x1"), ("y0", "y1", "y2", "y3"))
MAX_DEGREE = 9
PARAMETER_COUNT = 22
INVARIANT_PARAMETER = 7
INVARIANT_DIRECTION = 67_371_008


def _read_json(output_dir: Path, name: str) -> dict[str, object]:
    return json.loads((output_dir / name).read_text())


def flat_tail_expressions(
    output_dir: Path,
) -> tuple[tuple[Poly, ...], dict[str, object]]:
    """Reconstruct the exact 22-parameter flat chart from the degree-7 phase."""

    degree7 = _read_json(output_dir, "degree7_flat_chart.json")
    if degree7.get("schema") != "p9666-orbit55-degree7-flat-chart-v1":
        raise RuntimeError("the orbit-55 degree-seven certificate changed")
    active_tail_basis = tuple(
        int(value) for value in degree7["active_tail_basis"]
    )
    inactive_tail_basis = tuple(
        int(value) for value in degree7["inactive_tail_basis"]
    )
    graph = degree7["flat_active_graph_chart"]
    input_coordinates = tuple(
        int(value) for value in graph["parameter_coordinates"]
    )
    input_position = {
        coordinate: index
        for index, coordinate in enumerate(input_coordinates)
    }
    inactive_count = len(inactive_tail_basis)
    graph_count = len(input_coordinates)
    checked_slots = tuple(slots())
    top_indices = tuple(
        index
        for index, slot in enumerate(checked_slots)
        if slot.target_degree == 8
    )
    top_parameter = {
        slot_index: inactive_count + graph_count + position
        for position, slot_index in enumerate(top_indices)
    }
    parameter_count = inactive_count + graph_count + len(top_indices)
    if parameter_count != PARAMETER_COUNT:
        raise RuntimeError("the orbit-55 flat-chart dimension changed")

    active_expressions: list[Poly] = []
    formulas = graph["omitted_coordinate_anf_supports"]
    for coordinate in range(len(active_tail_basis)):
        if coordinate in input_position:
            active_expressions.append(
                frozenset(
                    (1 << (inactive_count + input_position[coordinate]),)
                )
            )
            continue
        active_expressions.append(
            frozenset(
                sum(
                    1 << (inactive_count + variable)
                    for variable in range(graph_count)
                    if monomial >> variable & 1
                )
                for monomial in formulas[str(coordinate)]
            )
        )

    expressions: list[Poly] = []
    for slot_index in range(len(checked_slots)):
        polynomial = ZERO
        for parameter, direction in enumerate(inactive_tail_basis):
            if direction >> slot_index & 1:
                polynomial = add(
                    polynomial,
                    frozenset((1 << parameter,)),
                )
        for coordinate, direction in enumerate(active_tail_basis):
            if direction >> slot_index & 1:
                polynomial = add(
                    polynomial,
                    active_expressions[coordinate],
                )
        parameter = top_parameter.get(slot_index)
        if parameter is not None:
            polynomial = add(
                polynomial,
                frozenset((1 << parameter,)),
            )
        expressions.append(polynomial)

    invariant_direction = inactive_tail_basis[INVARIANT_PARAMETER]
    if invariant_direction != INVARIANT_DIRECTION:
        raise RuntimeError("the orbit-55 invariant direction changed")
    return tuple(expressions), {
        "parameter_count": parameter_count,
        "point_count": 1 << parameter_count,
        "invariant": {
            "parameter": f"z{INVARIANT_PARAMETER}",
            "tail_direction": invariant_direction,
            "tail_slot_indices": [
                index
                for index in range(len(checked_slots))
                if invariant_direction >> index & 1
            ],
            "zero_stratum_point_count": 1 << (parameter_count - 1),
            "one_stratum_point_count": 1 << (parameter_count - 1),
        },
    }


def build_presentation_matrices(
    chart: GF2BooleanFilteredQuotientChart,
) -> dict[str, GF2BooleanMatrix]:
    """Write A -> e0A with generators g=x0*y2 and u=x1."""

    arrows = {
        ARROW_NAMES[start][index]: matrix
        for (start, index), matrix in chart.right_arrow_matrices().items()
    }
    presentation = chart.declared_right_projective_map(
        target_start=0,
        prefixes_by_source_start={
            0: (0, 2),  # g=x0*y2
            1: (1,),  # u=x1
        },
    )
    if (
        len(arrows["x0"]),
        len(arrows["y0"]),
    ) != (17, 19):
        raise RuntimeError("the regular module dimension vector changed")
    if (
        len(presentation[0][0]),
        len(presentation[1][0]),
    ) != (8, 9):
        raise RuntimeError("the e0 projective dimension vector changed")
    return {
        **arrows,
        "F0": presentation[0],
        "F1": presentation[1],
    }


def kernel_arrows(
    source_arrows: dict[str, GF2BooleanMatrix],
    maps: dict[int, GF2BooleanMatrix],
) -> tuple[
    dict[str, GF2BooleanMatrix],
    GF2BooleanKernelBasis,
    GF2BooleanKernelBasis,
]:
    """Restrict source arrow actions to the displayed map's left kernel."""

    kernel0 = gf2_boolean_left_kernel_basis(maps[0])
    kernel1 = gf2_boolean_left_kernel_basis(maps[1])
    arrows: dict[str, GF2BooleanMatrix] = {}
    for name in ARROW_NAMES[0]:
        arrows[name] = gf2_boolean_restrict_left_kernel_action(
            kernel0,
            source_arrows[name],
            kernel1,
        )
    for name in ARROW_NAMES[1]:
        arrows[name] = gf2_boolean_restrict_left_kernel_action(
            kernel1,
            source_arrows[name],
            kernel0,
        )
    return arrows, kernel0, kernel1


def coordinate_blocks(
    arrows: dict[str, GF2BooleanMatrix],
):
    """Build the three coordinate-module rank blocks for M_x0."""

    return gf2_boolean_coordinate_rank_blocks(
        normalized_forward_arrow=arrows["x0"],
        kernel_forward_arrows=(arrows["x1"],),
        backward_arrows=tuple(
            arrows[f"y{index}"] for index in range(4)
        ),
    )


def minimal_presentation_audit(
    *,
    chart: GF2BooleanFilteredQuotientChart,
    kernel0: GF2BooleanKernelBasis,
    kernel1: GF2BooleanKernelBasis,
) -> dict[str, object]:
    """Certify the displayed minimal presentation of Omega(M_x0)."""

    endpoint_basis = {
        endpoint: tuple(
            row
            for row in chart.basis
            if (row[0] + row[1]) % 2 == endpoint
        )
        for endpoint in (0, 1)
    }
    source_top_coordinates: dict[int, int] = {}
    for endpoint in (0, 1):
        positions = [
            position
            for position, (start, degree, _word) in enumerate(
                endpoint_basis[endpoint]
            )
            if start == endpoint and degree == 0
        ]
        if len(positions) != 1:
            raise RuntimeError("a regular-projective top coordinate changed")
        source_top_coordinates[endpoint] = positions[0]

    kernels = (kernel0, kernel1)
    kernel_inside_radical = all(
        not row[source_top_coordinates[endpoint]]
        for endpoint in (0, 1)
        for row in kernels[endpoint].rows
    )
    if not kernel_inside_radical:
        raise RuntimeError("the displayed presentation stopped being minimal")

    module_arrow_scalars = ((1, 0), (0, 0, 0, 0))

    def path_value(start: int, word: tuple[int, ...]) -> int:
        value = 1
        endpoint = start
        for arrow in word:
            value &= module_arrow_scalars[endpoint][arrow]
            endpoint = 1 - endpoint
        return value

    generator_paths = ((0, (0, 2)), (0, (1,)))
    images_annihilate_module = all(
        path_value(start, word) == 0
        for start, word in generator_paths
    )
    if not images_annihilate_module:
        raise RuntimeError("a presentation generator no longer annihilates M_x0")

    source_dimension = tuple(
        len(endpoint_basis[endpoint]) for endpoint in (0, 1)
    )
    kernel_dimension = (len(kernel0.rows), len(kernel1.rows))
    image_rank = tuple(
        source_dimension[endpoint] - kernel_dimension[endpoint]
        for endpoint in (0, 1)
    )
    target_projective_dimension = (8, 9)
    module_dimension = (1, 1)
    omega1_dimension = tuple(
        target_projective_dimension[endpoint] - module_dimension[endpoint]
        for endpoint in (0, 1)
    )
    if image_rank != omega1_dimension:
        raise RuntimeError("the displayed presentation no longer fills Omega(M_x0)")
    return {
        "P0_dimension_vector": list(target_projective_dimension),
        "module_dimension_vector": list(module_dimension),
        "P0_to_module_surjective": True,
        "omega1_dimension_vector": list(omega1_dimension),
        "presentation_source_dimension_vector": list(source_dimension),
        "presentation_map_rank_vector": list(image_rank),
        "generator_images_annihilate_module": images_annihilate_module,
        "source_top_coordinates": {
            str(endpoint): source_top_coordinates[endpoint]
            for endpoint in (0, 1)
        },
        "kernel_inside_source_radical": kernel_inside_radical,
        "is_minimal_projective_presentation": True,
    }


def reduction_record(
    reduction: GF2BooleanUnitReduction,
) -> dict[str, object]:
    return {
        "unit_pivots": reduction.unit_rank,
        "summary": reduction.summary(),
        "rows": reduction.serialized_rows(),
        "columns": list(reduction.residual_columns),
    }


def top_data(
    arrows: dict[str, GF2BooleanMatrix],
    *,
    require_generators: bool,
) -> tuple[dict[int, list[list[Poly]]], dict[str, object]]:
    """Compute the top using an exact constant-unit radical row basis."""

    radical0 = [
        row
        for name in ARROW_NAMES[1]
        for row in arrows[name]
    ]
    radical1 = [
        row
        for name in ARROW_NAMES[0]
        for row in arrows[name]
    ]
    basis0 = gf2_boolean_unit_row_basis(radical0)
    basis1 = gf2_boolean_unit_row_basis(radical1)
    pivots0 = {column for column, _row in basis0}
    pivots1 = {column for column, _row in basis1}
    dimension0 = len(arrows["x0"])
    dimension1 = len(arrows["y0"])
    free0 = tuple(
        column for column in range(dimension0) if column not in pivots0
    )
    free1 = tuple(
        column for column in range(dimension1) if column not in pivots1
    )
    generators: dict[int, list[list[Poly]]] = {0: [], 1: []}
    if require_generators:
        for endpoint, free, dimension in (
            (0, free0, dimension0),
            (1, free1, dimension1),
        ):
            for column in free:
                row = [ZERO] * dimension
                row[column] = ONE
                generators[endpoint].append(row)
    return generators, {
        "radical_rank_vector": [len(basis0), len(basis1)],
        "top_dimension_vector": [len(free0), len(free1)],
        "top_generator_coordinates": {
            "0": list(free0),
            "1": list(free1),
        },
    }


def act_row(
    row: list[Poly],
    word: tuple[int, ...],
    arrows: dict[str, GF2BooleanMatrix],
    start: int,
) -> list[Poly]:
    answer = [row]
    endpoint = start
    for arrow_index in word:
        answer = matrix_multiply(
            answer,
            arrows[ARROW_NAMES[endpoint][arrow_index]],
        )
        endpoint = 1 - endpoint
    return answer[0]


def build_omega2_cover(
    *,
    chart: GF2BooleanFilteredQuotientChart,
    omega2_arrows: dict[str, GF2BooleanMatrix],
    generators: dict[int, list[list[Poly]]],
) -> tuple[
    dict[str, GF2BooleanMatrix],
    dict[int, GF2BooleanMatrix],
    dict[int, tuple[tuple[int, int, int, tuple[int, ...]], ...]],
]:
    """Build the declared cover 2e0A + e1A -> Omega^2 on z7=1."""

    summands = ((0, 0), (0, 1), (1, 0))
    projective_basis = {
        endpoint: tuple(
            (summand, start, degree, word)
            for summand, (start, _copy) in enumerate(summands)
            for basis_start, degree, word in chart.basis
            if basis_start == start and (start + degree) % 2 == endpoint
        )
        for endpoint in (0, 1)
    }
    positions = {
        endpoint: {
            row: position
            for position, row in enumerate(projective_basis[endpoint])
        }
        for endpoint in (0, 1)
    }
    source_arrows: dict[str, GF2BooleanMatrix] = {}
    for start, names in enumerate(ARROW_NAMES):
        for arrow_index, name in enumerate(names):
            matrix = zero_matrix(
                len(projective_basis[start]),
                len(projective_basis[1 - start]),
            )
            for row_index, (
                summand,
                path_start,
                _degree,
                word,
            ) in enumerate(projective_basis[start]):
                reduced = chart.reduce_path(
                    path_start,
                    (*word, arrow_index),
                )
                for basis_index, coefficient in reduced.items():
                    target_start, target_degree, target_word = chart.basis[
                        basis_index
                    ]
                    target = (
                        summand,
                        target_start,
                        target_degree,
                        target_word,
                    )
                    column = positions[1 - start].get(target)
                    if column is None:
                        raise RuntimeError("a cover arrow left its summand")
                    matrix[row_index][column] = coefficient
            source_arrows[name] = specialize_matrix(
                matrix,
                {INVARIANT_PARAMETER: True},
            )

    copy_position = {0: 0, 1: 0}
    chosen_generators: dict[int, list[Poly]] = {}
    for summand, (start, _copy) in enumerate(summands):
        chosen_generators[summand] = generators[start][
            copy_position[start]
        ]
        copy_position[start] += 1
    omega2_dimensions = {
        0: len(omega2_arrows["x0"]),
        1: len(omega2_arrows["y0"]),
    }
    maps: dict[int, GF2BooleanMatrix] = {}
    for endpoint in (0, 1):
        matrix = zero_matrix(
            len(projective_basis[endpoint]),
            omega2_dimensions[endpoint],
        )
        for row_index, (
            summand,
            start,
            _degree,
            word,
        ) in enumerate(projective_basis[endpoint]):
            matrix[row_index] = act_row(
                chosen_generators[summand],
                word,
                omega2_arrows,
                start,
            )
        maps[endpoint] = matrix

    for start, names in enumerate(ARROW_NAMES):
        for name in names:
            left = matrix_multiply(
                source_arrows[name],
                maps[1 - start],
            )
            right = matrix_multiply(
                maps[start],
                omega2_arrows[name],
            )
            if left != right:
                raise RuntimeError(f"the Omega^2 cover is incompatible with {name}")
    return source_arrows, maps, projective_basis


def kernel_filtration_degrees(
    kernel: GF2BooleanKernelBasis,
    source_degrees: tuple[int, ...],
) -> tuple[int, ...]:
    degrees = []
    for row, free_column in zip(
        kernel.rows,
        kernel.free_columns,
        strict=True,
    ):
        support = [
            column for column, entry in enumerate(row) if entry
        ]
        if not support:
            raise RuntimeError("a kernel basis row vanished")
        degree = source_degrees[free_column]
        if min(source_degrees[column] for column in support) != degree:
            raise RuntimeError("a kernel basis row is not filtration triangular")
        if any(
            source_degrees[column] == degree
            and row[column] not in (ZERO, ONE)
            for column in support
        ):
            raise RuntimeError(
                "a kernel leading vector depends on a tail parameter"
            )
        degrees.append(degree)
    return tuple(degrees)


def symbol_matrix(
    matrix: GF2BooleanMatrix,
    source_degrees: tuple[int, ...],
    target_degrees: tuple[int, ...],
) -> GF2BooleanMatrix:
    symbol = zero_matrix(len(matrix), len(matrix[0]))
    for row, source_degree in enumerate(source_degrees):
        for column, target_degree in enumerate(target_degrees):
            entry = matrix[row][column]
            if not entry:
                continue
            if target_degree < source_degree:
                raise RuntimeError("a differential lowers the filtration")
            if target_degree == source_degree:
                if entry not in (ZERO, ONE):
                    raise RuntimeError(
                        "a differential symbol depends on a tail parameter"
                    )
                symbol[row][column] = entry
    return symbol


def filtered_prefix_audit(
    *,
    chart: GF2BooleanFilteredQuotientChart,
    presentation: dict[str, GF2BooleanMatrix],
    omega2_kernels: tuple[GF2BooleanKernelBasis, GF2BooleanKernelBasis],
    generators: dict[int, list[list[Poly]]],
    cover_maps: dict[int, GF2BooleanMatrix],
    projective_basis: dict[
        int,
        tuple[tuple[int, int, int, tuple[int, ...]], ...],
    ],
) -> dict[str, object]:
    """Show why a fixed associated-graded exactness theorem cannot be used."""

    specialized_kernels = tuple(
        GF2BooleanKernelBasis(
            rows=tuple(
                tuple(row)
                for row in specialize_matrix(
                    kernel.matrix(),
                    {INVARIANT_PARAMETER: True},
                )
            ),
            pivot_columns=kernel.pivot_columns,
            free_columns=kernel.free_columns,
        )
        for kernel in omega2_kernels
    )
    p1_basis = {
        endpoint: tuple(
            row
            for row in chart.basis
            if (row[0] + row[1]) % 2 == endpoint
        )
        for endpoint in (0, 1)
    }
    p0_basis = {
        endpoint: tuple(
            row
            for row in chart.basis
            if row[0] == 0 and (row[0] + row[1]) % 2 == endpoint
        )
        for endpoint in (0, 1)
    }
    p1_degrees = {
        endpoint: tuple(
            degree + (2 if start == 0 else 1)
            for start, degree, _word in p1_basis[endpoint]
        )
        for endpoint in (0, 1)
    }
    p0_degrees = {
        endpoint: tuple(
            degree for _start, degree, _word in p0_basis[endpoint]
        )
        for endpoint in (0, 1)
    }
    omega2_degrees = {
        endpoint: kernel_filtration_degrees(
            specialized_kernels[endpoint],
            p1_degrees[endpoint],
        )
        for endpoint in (0, 1)
    }
    if (len(generators[0]), len(generators[1])) != (2, 1):
        raise RuntimeError("the depth-three projective cover changed")
    generator_coordinates = {
        endpoint: tuple(
            next(
                column
                for column, entry in enumerate(row)
                if entry
            )
            for row in generators[endpoint]
        )
        for endpoint in (0, 1)
    }
    generator_shifts = (
        omega2_degrees[0][
            next(index for index, value in enumerate(generators[0][0]) if value)
        ],
        omega2_degrees[0][
            next(index for index, value in enumerate(generators[0][1]) if value)
        ],
        omega2_degrees[1][
            next(index for index, value in enumerate(generators[1][0]) if value)
        ],
    )
    if generator_coordinates != {0: (0, 1), 1: (0,)}:
        raise RuntimeError("the selected top-generator rows changed")
    p2_degrees = {
        endpoint: tuple(
            generator_shifts[summand] + degree
            for summand, _start, degree, _word in projective_basis[endpoint]
        )
        for endpoint in (0, 1)
    }

    ranks: dict[int, dict[str, int]] = {}
    for endpoint in (0, 1):
        d1 = specialize_matrix(
            presentation[f"F{endpoint}"],
            {INVARIANT_PARAMETER: True},
        )
        d2 = matrix_multiply(
            cover_maps[endpoint],
            specialized_kernels[endpoint].matrix(),
        )
        d1_symbol = symbol_matrix(
            d1,
            p1_degrees[endpoint],
            p0_degrees[endpoint],
        )
        d2_symbol = symbol_matrix(
            d2,
            p2_degrees[endpoint],
            p1_degrees[endpoint],
        )
        if any(
            entry
            for row in matrix_multiply(d2_symbol, d1_symbol)
            for entry in row
        ):
            raise RuntimeError("the symbol sequence stopped being a complex")
        ranks[endpoint] = {
            "d1_symbol_rank": binary_rank_at(d1_symbol, 0),
            "d2_symbol_rank": binary_rank_at(d2_symbol, 0),
            "middle_dimension": len(p1_basis[endpoint]),
        }
        ranks[endpoint]["symbol_homology_dimension"] = (
            ranks[endpoint]["middle_dimension"]
            - ranks[endpoint]["d1_symbol_rank"]
            - ranks[endpoint]["d2_symbol_rank"]
        )
    return {
        "omega2_basis_filtration_degrees": {
            str(endpoint): list(omega2_degrees[endpoint])
            for endpoint in (0, 1)
        },
        "depth3_projective_generator_shifts": list(generator_shifts),
        "symbol_exactness_by_vertex": {
            str(endpoint): ranks[endpoint] for endpoint in (0, 1)
        },
        "all_symbol_entries_constant": True,
        "symbol_complex_exact_at_P1": all(
            row["symbol_homology_dimension"] == 0
            for row in ranks.values()
        ),
    }


def _assert_exact_certificate(output: dict[str, object]) -> None:
    expected_relation_audit = {
        "relation_multiple_count": 157_271,
        "selected_basis_row_count": 37_412,
        "dependent_row_count": 119_859,
        "nontrivial_dependent_tail_residual_count": 9_218,
        "all_dependent_tail_residuals_reduce_to_zero": True,
    }
    expected_residuals = {
        "C": (
            7,
            [9, 40],
            [
                {"row": 0, "entries": {"40": [128]}},
                {"row": 1, "entries": {"9": [128]}},
            ],
        ),
        "D": (
            8,
            [9],
            [
                {"row": 0, "entries": {"9": [128]}},
                {"row": 1, "entries": {"9": [128]}},
            ],
        ),
        "T": (
            17,
            [9],
            [{"row": 0, "entries": {"9": [128]}}],
        ),
    }
    if (
        output["flat_chart"]["parameter_count"] != PARAMETER_COUNT
        or output["flat_chart"]["invariant"]["tail_slot_indices"] != [18, 26]
        or output["quotient"]["dimension"] != 36
        or output["quotient"]["layer_dimensions"]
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
        or output["quotient"]["relation_echelon_audit"]
        != expected_relation_audit
        or output["presentation"]["minimality_audit"]
        != {
            "P0_dimension_vector": [8, 9],
            "module_dimension_vector": [1, 1],
            "P0_to_module_surjective": True,
            "omega1_dimension_vector": [7, 8],
            "presentation_source_dimension_vector": [17, 19],
            "presentation_map_rank_vector": [7, 8],
            "generator_images_annihilate_module": True,
            "source_top_coordinates": {"0": 0, "1": 0},
            "kernel_inside_source_radical": True,
            "is_minimal_projective_presentation": True,
        }
        or output["omega2"]["dimension_vector"] != [10, 11]
        or output["omega2"]["homogeneous_top"]["top_dimension_vector"]
        != [4, 1]
        or output["omega2"]["stratum_rank_formulas"]
        != {
            "z7=0": {
                "C": 7,
                "D": 8,
                "T": 17,
                "pairing_rank": 2,
            },
            "z7=1": {
                "C": 9,
                "D": 9,
                "T": 18,
                "pairing_rank": 0,
            },
        }
    ):
        raise RuntimeError("the orbit-55 symbolic depth certificate changed")
    for name, (unit_rank, columns, rows) in expected_residuals.items():
        reduction = output["omega2"]["rank_blocks"][name]
        if (
            reduction["unit_pivots"] != unit_rank
            or reduction["columns"] != columns
            or reduction["rows"] != rows
        ):
            raise RuntimeError(f"the orbit-55 {name} residual changed")

    bad = output["bad_stratum"]
    expected_symbols = {
        "0": {
            "d1_symbol_rank": 7,
            "d2_symbol_rank": 8,
            "middle_dimension": 17,
            "symbol_homology_dimension": 2,
        },
        "1": {
            "d1_symbol_rank": 8,
            "d2_symbol_rank": 9,
            "middle_dimension": 19,
            "symbol_homology_dimension": 2,
        },
    }
    if (
        bad["omega2_top"]["top_dimension_vector"] != [2, 1]
        or bad["omega2_top"]["top_generator_coordinates"]
        != {"0": [0, 1], "1": [0]}
        or bad["cover_dimension_vector"] != [25, 28]
        or bad["cover_map_rank_vector"] != [10, 11]
        or bad["omega3"]["dimension_vector"] != [15, 17]
        or bad["omega3"]["rank_formula"]
        != {"C": 12, "D": 13, "T": 26, "pairing_rank": 1}
        or any(
            bad["omega3"]["rank_blocks"][name]["rows"]
            or bad["omega3"]["rank_blocks"][name]["columns"]
            for name in ("C", "D", "T")
        )
        or bad["filtered_prefix"]["depth3_projective_generator_shifts"]
        != [2, 2, 3]
        or bad["filtered_prefix"]["symbol_exactness_by_vertex"]
        != expected_symbols
        or bad["filtered_prefix"]["symbol_complex_exact_at_P1"] is not False
    ):
        raise RuntimeError("the orbit-55 z7=1 depth-three certificate changed")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
    )
    args = parser.parse_args()
    started = time.perf_counter()

    tail_expressions, flat_chart = flat_tail_expressions(args.output_dir)
    chart = gf2_boolean_filtered_quotient_chart(
        arrow_counts=ARROWS,
        minimal_relations=MINIMAL_RELATION_LAYERS,
        slots=slots(),
        tail_expressions=tail_expressions,
        max_degree=MAX_DEGREE,
    )
    layer_counts = Counter(
        degree for _start, degree, _word in chart.basis
    )
    presentation = build_presentation_matrices(chart)
    regular_arrows = {
        name: presentation[name]
        for names in ARROW_NAMES
        for name in names
    }
    omega2_arrows, kernel0, kernel1 = kernel_arrows(
        regular_arrows,
        {0: presentation["F0"], 1: presentation["F1"]},
    )
    if (len(kernel0.rows), len(kernel1.rows)) != (10, 11):
        raise RuntimeError("the Omega^2 dimension vector changed")
    presentation_audit = minimal_presentation_audit(
        chart=chart,
        kernel0=kernel0,
        kernel1=kernel1,
    )
    omega2_blocks = coordinate_blocks(omega2_arrows)
    omega2_reductions = {
        "C": gf2_boolean_unit_reduce(omega2_blocks.C),
        "D": gf2_boolean_unit_reduce(omega2_blocks.D),
        "T": gf2_boolean_unit_reduce(omega2_blocks.T),
    }

    all_zero = {index: False for index in range(PARAMETER_COUNT)}
    homogeneous_arrows = {
        name: specialize_matrix(matrix, all_zero)
        for name, matrix in omega2_arrows.items()
    }
    _unused, homogeneous_top = top_data(
        homogeneous_arrows,
        require_generators=False,
    )
    bad_omega2_arrows = {
        name: specialize_matrix(
            matrix,
            {INVARIANT_PARAMETER: True},
        )
        for name, matrix in omega2_arrows.items()
    }
    generators, bad_top = top_data(
        bad_omega2_arrows,
        require_generators=True,
    )
    source_arrows, cover_maps, projective_basis = build_omega2_cover(
        chart=chart,
        omega2_arrows=bad_omega2_arrows,
        generators=generators,
    )
    omega3_arrows, kernel20, kernel21 = kernel_arrows(
        source_arrows,
        cover_maps,
    )
    omega3_blocks = coordinate_blocks(omega3_arrows)
    omega3_reductions = {
        "C": gf2_boolean_unit_reduce(omega3_blocks.C),
        "D": gf2_boolean_unit_reduce(omega3_blocks.D),
        "T": gf2_boolean_unit_reduce(omega3_blocks.T),
    }
    filtration = filtered_prefix_audit(
        chart=chart,
        presentation=presentation,
        omega2_kernels=(kernel0, kernel1),
        generators=generators,
        cover_maps=cover_maps,
        projective_basis=projective_basis,
    )

    output = {
        "schema": "p9666-orbit55-symbolic-depth-recurrence-v1",
        "field": "GF(2)",
        "module": "M_x0",
        "path_multiplication": "left-to-right",
        "module_side": "right",
        "flat_chart": flat_chart,
        "quotient": {
            "dimension": len(chart.basis),
            "layer_dimensions": {
                str(degree): layer_counts[degree]
                for degree in range(MAX_DEGREE + 1)
            },
            "relation_echelon_audit": chart.audit.to_dict(),
        },
        "presentation": {
            "source": "e0A<2> + e1A<1>",
            "target": "e0A",
            "generator_images": {
                "e0": "x0*y2",
                "e1": "x1",
            },
            "F_shapes": [
                [len(presentation["F0"]), len(presentation["F0"][0])],
                [len(presentation["F1"]), len(presentation["F1"][0])],
            ],
            "minimality_audit": presentation_audit,
        },
        "omega2": {
            "dimension_vector": [len(kernel0.rows), len(kernel1.rows)],
            "homogeneous_top": homogeneous_top,
            "kernel_basis": {
                "F0_pivot_columns": list(kernel0.pivot_columns),
                "F0_free_columns": list(kernel0.free_columns),
                "F1_pivot_columns": list(kernel1.pivot_columns),
                "F1_free_columns": list(kernel1.free_columns),
            },
            "rank_blocks": {
                name: reduction_record(reduction)
                for name, reduction in omega2_reductions.items()
            },
            "reduced_forms": {
                "C": "I_7 + diag(z7,z7)",
                "D": "I_8 + column(z7,z7)",
                "T": "I_17 + [z7]",
            },
            "stratum_rank_formulas": {
                "z7=0": {
                    "C": 7,
                    "D": 8,
                    "T": 17,
                    "pairing_rank": 2,
                },
                "z7=1": {
                    "C": 9,
                    "D": 9,
                    "T": 18,
                    "pairing_rank": 0,
                },
            },
            "sample_ranks": [
                {
                    "assignment": assignment,
                    "z7": assignment >> INVARIANT_PARAMETER & 1,
                    "C": binary_rank_at(omega2_blocks.C, assignment),
                    "D": binary_rank_at(omega2_blocks.D, assignment),
                    "T": binary_rank_at(omega2_blocks.T, assignment),
                }
                for assignment in (
                    0,
                    1 << INVARIANT_PARAMETER,
                    (1 << PARAMETER_COUNT) - 1,
                )
            ],
        },
        "bad_stratum": {
            "condition": "z7=1",
            "omega2_top": bad_top,
            "cover": "2e0A + e1A -> Omega^2(M_x0)",
            "cover_dimension_vector": [
                len(projective_basis[0]),
                len(projective_basis[1]),
            ],
            "cover_map_rank_vector": [
                len(projective_basis[0]) - len(kernel20.rows),
                len(projective_basis[1]) - len(kernel21.rows),
            ],
            "filtered_prefix": filtration,
            "omega3": {
                "dimension_vector": [
                    len(kernel20.rows),
                    len(kernel21.rows),
                ],
                "kernel_basis": {
                    "F2_0_pivot_columns": list(kernel20.pivot_columns),
                    "F2_0_free_columns": list(kernel20.free_columns),
                    "F2_1_pivot_columns": list(kernel21.pivot_columns),
                    "F2_1_free_columns": list(kernel21.free_columns),
                },
                "rank_blocks": {
                    name: reduction_record(reduction)
                    for name, reduction in omega3_reductions.items()
                },
                "reduced_forms": {
                    "C": "I_12",
                    "D": "I_13",
                    "T": "I_26",
                },
                "rank_formula": {
                    "C": 12,
                    "D": 13,
                    "T": 26,
                    "pairing_rank": 1,
                },
                "sample_ranks": [
                    {
                        "assignment": assignment,
                        "C": binary_rank_at(omega3_blocks.C, assignment),
                        "D": binary_rank_at(omega3_blocks.D, assignment),
                        "T": binary_rank_at(omega3_blocks.T, assignment),
                    }
                    for assignment in (
                        0,
                        1,
                        1 << 8,
                        (1 << PARAMETER_COUNT) - 1,
                    )
                ],
            },
        },
        "fixed_symbol_obstruction": {
            "homogeneous_omega2_top_dimension_vector": (
                homogeneous_top["top_dimension_vector"]
            ),
            "z7_one_omega2_top_dimension_vector": (
                bad_top["top_dimension_vector"]
            ),
            "top_jumps": True,
            "fixed_common_symbol_prefix_applies": False,
            "replacement": (
                "direct Boolean constant-unit depth-three certificate"
            ),
        },
        "conclusion": (
            "On z7=0, M_x0 is a direct summand of Omega^2(M_x0). "
            "On z7=1, M_x0 is a direct summand of Omega^3(M_x0)."
        ),
    }
    _assert_exact_certificate(output)
    output["seconds"] = time.perf_counter() - started
    args.output_dir.mkdir(parents=True, exist_ok=True)
    destination = args.output_dir / "symbolic_depth.json"
    destination.write_text(
        json.dumps(output, indent=2, sort_keys=True) + "\n"
    )
    print(json.dumps(output, sort_keys=True))


if __name__ == "__main__":
    main()
