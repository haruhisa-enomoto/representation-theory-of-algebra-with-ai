#!/usr/bin/env python3
"""Certify recurrence on the complete filtered families of P9666 orbits 13/14.

For each literal homogeneous signature this program reconstructs the exact
flat-tail chart from the filtered ideal-rank conditions through degree nine.
It then constructs the declared minimal presentation of ``Omega(M_x1)``,
restricts the regular arrow actions to ``Omega^2(M_x1)``, and unit-reduces
Claim 57's three coordinate-rank blocks over the full Boolean parameter ring.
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
    "p9666-orbit13-14-recurrence"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two.filtered_tail_action import (  # noqa: E402
    _canonical_basis_with_coefficients,
    _combine_affine_rows,
    _coordinates_in_reduced_basis,
)
from lib.cartan_rank_two.filtered_tail_charts import (  # noqa: E402
    gf2_linear_flat_kernel,
    gf2_transform_tail_templates,
)
from lib.cartan_rank_two.filtered_tail_rank import (  # noqa: E402
    _binary_linear_combination,
    _block_offsets,
    _reduced_binary_span,
    filtered_ideal_row_templates,
    gf2_prepare_filtered_rank,
)
from lib.cartan_rank_two.gf2 import gf2_linear_map_kernel  # noqa: E402
from lib.cartan_rank_two.symbolic_recurrence import (  # noqa: E402
    GF2_BOOLEAN_ZERO as ZERO,
    GF2BooleanFilteredQuotientChart,
    GF2BooleanKernelBasis,
    GF2BooleanMatrix,
    GF2BooleanPolynomial as Poly,
    GF2BooleanUnitReduction,
    gf2_boolean_add as add,
    gf2_boolean_coordinate_rank_blocks,
    gf2_boolean_degree,
    gf2_boolean_evaluate,
    gf2_boolean_filtered_quotient_chart,
    gf2_boolean_graph_chart,
    gf2_boolean_left_kernel_basis,
    gf2_boolean_restrict_left_kernel_action,
    gf2_boolean_substitute,
    gf2_boolean_unit_reduce,
)

import fixture  # noqa: E402


ARROW_NAMES = (("x0", "x1"), ("y0", "y1", "y2", "y3"))
MAX_DEGREE = 9
GRAPH_PARAMETER_COUNT = 8
EXPECTED_RELATION_AUDIT = {
    "relation_multiple_count": 169_058,
    "selected_basis_row_count": 37_412,
    "dependent_row_count": 131_646,
    "nontrivial_dependent_tail_residual_count": 10_223,
    "all_dependent_tail_residuals_reduce_to_zero": True,
}


def _toggle_effect(
    mapping: dict[int, int],
    monomial: int,
    effect: int,
) -> None:
    value = mapping.get(monomial, 0) ^ effect
    if value:
        mapping[monomial] = value
    else:
        mapping.pop(monomial, None)


def _combine_polynomial_rows(templates, coefficients: int):
    base = 0
    effects: dict[int, int] = {}
    while coefficients:
        bit = coefficients & -coefficients
        row_base, row_effects = templates[bit.bit_length() - 1]
        base ^= row_base
        for monomial, effect in row_effects.items():
            _toggle_effect(effects, monomial, effect)
        coefficients ^= bit
    return base, effects


def _nonlinear_core(
    transformed,
    *,
    input_basis: tuple[int, ...],
    target_rank: int,
) -> dict[str, object]:
    """Exhaust the first nonlinear fixed-rank core exactly."""

    effect_mask = 0
    ambient_mask = 0
    for base, effects in transformed:
        ambient_mask |= base
        for _parameter, effect in effects:
            effect_mask |= effect
            ambient_mask |= effect
    stable_mask = ambient_mask ^ effect_mask
    stable_rows = tuple(base & stable_mask for base, _ in transformed)
    stable_basis, combinations = _canonical_basis_with_coefficients(
        stable_rows
    )
    chart_templates = tuple(
        _combine_affine_rows(transformed, coefficients)
        for coefficients in combinations
    )
    residual_rows = []
    for (base, effects), stable_row in zip(
        transformed,
        stable_rows,
        strict=True,
    ):
        coordinates = _coordinates_in_reduced_basis(
            stable_row,
            stable_basis,
        )
        if coordinates is None:
            raise RuntimeError("a degree-seven row left the stable chart")
        chart_base, chart_effects = _combine_affine_rows(
            chart_templates,
            coordinates,
        )
        by_parameter: dict[int, int] = {}
        for parameter, effect in (*effects, *chart_effects):
            by_parameter[parameter] = (
                by_parameter.get(parameter, 0) ^ effect
            )
        residual_base = base ^ chart_base
        checked = tuple(
            (parameter, effect)
            for parameter, effect in sorted(by_parameter.items())
            if effect
        )
        if residual_base or checked:
            residual_rows.append((residual_base, checked))

    stride = max(
        value.bit_length()
        for base, effects in residual_rows
        for value in (base, *(effect for _, effect in effects))
    )
    row_mask = (1 << stride) - 1
    packed_base = 0
    columns = [0] * len(input_basis)
    for row_index, (base, effects) in enumerate(residual_rows):
        shift = row_index * stride
        packed_base |= base << shift
        for parameter, effect in effects:
            columns[parameter] |= effect << shift
    image_basis, active_combinations = _canonical_basis_with_coefficients(
        columns
    )
    parameter_kernel = gf2_linear_map_kernel(columns)
    active_tail_basis = tuple(
        _binary_linear_combination(input_basis, coefficients)
        for coefficients in active_combinations
    )
    inactive_tail_basis = _reduced_binary_span(
        _binary_linear_combination(input_basis, coefficients)
        for coefficients in parameter_kernel
    )
    target_residual_rank = target_rank - len(stable_basis)

    def residual_rank(state: int) -> int:
        packed = packed_base ^ _binary_linear_combination(
            image_basis,
            state,
        )
        return len(
            _reduced_binary_span(
                (packed >> (row * stride)) & row_mask
                for row in range(len(residual_rows))
            )
        )

    distribution: Counter[int] = Counter()
    flat_states = []
    for state in range(1 << len(image_basis)):
        rank = residual_rank(state)
        distribution[rank] += 1
        if rank == target_residual_rank:
            flat_states.append(state)
    return {
        "stable_rank": len(stable_basis),
        "target_residual_rank": target_residual_rank,
        "residual_base_rank": residual_rank(0),
        "residual_row_count": len(residual_rows),
        "active_parameter_dimension": len(image_basis),
        "inactive_parameter_dimension": len(parameter_kernel),
        "active_tail_basis": active_tail_basis,
        "inactive_tail_basis": inactive_tail_basis,
        "rank_distribution": dict(sorted(distribution.items())),
        "flat_active_states": tuple(flat_states),
    }


def _first_flat_core(orbit: int) -> tuple[dict[str, object], list[dict[str, int]]]:
    """Run the linear degree-four-to-six chart and nonlinear degree seven."""

    checked_slots = fixture.slots(orbit)
    minimal = fixture.MINIMAL_RELATION_LAYERS[orbit]
    basis: tuple[int, ...] = ()
    stages: list[dict[str, int]] = []
    nonlinear = None
    for degree in range(4, 8):
        new = tuple(
            1 << index
            for index, slot in enumerate(checked_slots)
            if slot.target_degree == degree
        )
        input_basis = (*new, *basis)
        templates = filtered_ideal_row_templates(
            fixture.ARROWS,
            minimal,
            checked_slots,
            degree,
        )
        prepared = gf2_prepare_filtered_rank(
            templates,
            coordinate_blocks=tuple(
                _block_offsets(fixture.ARROWS, degree)[0].values()
            ),
        )
        expected_quotient_dimension = (
            2 + sum(sum(layer) for layer in fixture.LAYERS[:degree])
        )
        ambient = _block_offsets(fixture.ARROWS, degree)[1]
        expected_rank = (
            2
            + sum(fixture.ARROWS)
            + ambient
            - expected_quotient_dimension
            - prepared.fixed_rank
        )
        transformed = gf2_transform_tail_templates(
            prepared.variable_templates,
            input_basis,
        )
        kernel, raw_stage = gf2_linear_flat_kernel(
            transformed,
            expected_rank,
            len(input_basis),
        )
        stage = {
            "degree": degree,
            "new_coordinate_count": len(new),
            "input_parameter_dimension": len(input_basis),
            **raw_stage,
        }
        stages.append(stage)
        if kernel is None:
            if degree != 7:
                raise RuntimeError(
                    f"orbit {orbit} became nonlinear before degree seven"
                )
            nonlinear = _nonlinear_core(
                transformed,
                input_basis=input_basis,
                target_rank=expected_rank,
            )
            break
        basis = _reduced_binary_span(
            _binary_linear_combination(input_basis, coefficients)
            for coefficients in kernel
        )
    if nonlinear is None:
        raise RuntimeError(f"orbit {orbit} has no degree-seven rank core")
    expected_dimensions = {
        13: (17, 12),
        14: (16, 13),
    }[orbit]
    if (
        len(nonlinear["flat_active_states"]) != 256
        or (
            nonlinear["active_parameter_dimension"],
            nonlinear["inactive_parameter_dimension"],
        )
        != expected_dimensions
    ):
        raise RuntimeError(f"orbit {orbit} degree-seven core changed")
    return nonlinear, stages


def _initial_tail_expressions(
    orbit: int,
    nonlinear: dict[str, object],
) -> tuple[
    tuple[Poly, ...],
    int,
    dict[str, object],
]:
    """Parametrize the degree-seven flat locus and add degree-eight tails."""

    checked_slots = fixture.slots(orbit)
    active_basis = tuple(nonlinear["active_tail_basis"])
    inactive_basis = tuple(nonlinear["inactive_tail_basis"])
    graph = gf2_boolean_graph_chart(
        nonlinear["flat_active_states"],
        int(nonlinear["active_parameter_dimension"]),
        GRAPH_PARAMETER_COUNT,
    )
    inactive_count = len(inactive_basis)
    shifted_variables = tuple(
        frozenset((1 << (inactive_count + variable),))
        for variable in range(GRAPH_PARAMETER_COUNT)
    )
    active_expressions = tuple(
        gf2_boolean_substitute(expression, shifted_variables)
        for expression in graph.coordinate_expressions
    )
    top_indices = tuple(
        index
        for index, slot in enumerate(checked_slots)
        if slot.target_degree == 8
    )
    top_parameter = {
        slot_index: inactive_count + GRAPH_PARAMETER_COUNT + position
        for position, slot_index in enumerate(top_indices)
    }
    parameter_count = (
        inactive_count + GRAPH_PARAMETER_COUNT + len(top_indices)
    )

    expressions = []
    for slot_index in range(len(checked_slots)):
        polynomial = ZERO
        for parameter, direction in enumerate(inactive_basis):
            if direction >> slot_index & 1:
                polynomial = add(
                    polynomial,
                    frozenset((1 << parameter,)),
                )
        for coordinate, direction in enumerate(active_basis):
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
    return tuple(expressions), parameter_count, {
        "input_coordinates": list(graph.input_coordinates),
        "maximum_anf_degree": graph.maximum_anf_degree,
        "inactive_degree7_parameter_count": inactive_count,
        "degree7_graph_parameter_count": GRAPH_PARAMETER_COUNT,
        "degree8_top_parameter_count": len(top_indices),
    }


def _rank_core(
    *,
    degree: int,
    orbit: int,
    tail_expressions: tuple[Poly, ...],
    parameter_count: int,
) -> dict[str, object]:
    """Exhaust one polynomial fixed-rank core after graph substitution."""

    templates = filtered_ideal_row_templates(
        fixture.ARROWS,
        fixture.MINIMAL_RELATION_LAYERS[orbit],
        fixture.slots(orbit),
        degree,
    )
    prepared = gf2_prepare_filtered_rank(
        templates,
        coordinate_blocks=tuple(
            _block_offsets(fixture.ARROWS, degree)[0].values()
        ),
    )
    polynomial_templates = []
    for base, effects in prepared.variable_templates:
        polynomial_effects: dict[int, int] = {}
        for slot_index, effect in effects:
            for monomial in tail_expressions[slot_index]:
                _toggle_effect(polynomial_effects, monomial, effect)
        polynomial_templates.append((base, polynomial_effects))
    polynomial_templates = tuple(polynomial_templates)

    effect_mask = 0
    ambient_mask = 0
    for base, effects in polynomial_templates:
        ambient_mask |= base
        for effect in effects.values():
            effect_mask |= effect
            ambient_mask |= effect
    stable_mask = ambient_mask ^ effect_mask
    stable_rows = tuple(
        base & stable_mask for base, _ in polynomial_templates
    )
    stable_basis, combinations = _canonical_basis_with_coefficients(
        stable_rows
    )
    chart_templates = tuple(
        _combine_polynomial_rows(polynomial_templates, coefficients)
        for coefficients in combinations
    )
    residual_rows = []
    active_parameter_mask = 0
    active_monomials = set()
    for (base, effects), stable_row in zip(
        polynomial_templates,
        stable_rows,
        strict=True,
    ):
        coordinates = _coordinates_in_reduced_basis(
            stable_row,
            stable_basis,
        )
        if coordinates is None:
            raise RuntimeError(f"degree {degree} left its stable chart")
        chart_base, chart_effects = _combine_polynomial_rows(
            chart_templates,
            coordinates,
        )
        residual_base = base ^ chart_base
        residual_effects = dict(effects)
        for monomial, effect in chart_effects.items():
            _toggle_effect(residual_effects, monomial, effect)
        active = residual_base
        for monomial, effect in residual_effects.items():
            active |= effect
            active_parameter_mask |= monomial
            active_monomials.add(monomial)
        if active:
            residual_rows.append((residual_base, residual_effects))

    active_parameters = tuple(
        parameter
        for parameter in range(parameter_count)
        if active_parameter_mask >> parameter & 1
    )
    compressed_position = {
        parameter: position
        for position, parameter in enumerate(active_parameters)
    }
    compressed_rows = []
    for base, effects in residual_rows:
        compressed_effects: dict[int, int] = {}
        for monomial, effect in effects.items():
            compressed = sum(
                1 << compressed_position[parameter]
                for parameter in active_parameters
                if monomial >> parameter & 1
            )
            _toggle_effect(compressed_effects, compressed, effect)
        compressed_rows.append((base, compressed_effects))
    ambient = _block_offsets(fixture.ARROWS, degree)[1]
    target_rank = (
        2 + sum(fixture.ARROWS) + ambient - 36 - prepared.fixed_rank
    ) - len(stable_basis)

    def residual_rank(assignment: int) -> int:
        rows = []
        for base, effects in compressed_rows:
            row = base
            for monomial, effect in effects.items():
                if assignment & monomial == monomial:
                    row ^= effect
            rows.append(row)
        return len(_reduced_binary_span(rows))

    distribution: Counter[int] = Counter()
    flat = []
    for assignment in range(1 << len(active_parameters)):
        rank = residual_rank(assignment)
        distribution[rank] += 1
        if rank == target_rank:
            flat.append(assignment)
    return {
        "degree": degree,
        "parameter_count": parameter_count,
        "active_parameters": active_parameters,
        "active_monomial_count": len(active_monomials),
        "maximum_monomial_degree": max(
            (monomial.bit_count() for monomial in active_monomials),
            default=0,
        ),
        "stable_rank": len(stable_basis),
        "target_residual_rank": target_rank,
        "rank_distribution": dict(sorted(distribution.items())),
        "flat_active_assignments": tuple(flat),
    }


def _final_tail_expressions(
    orbit: int,
    initial: tuple[Poly, ...],
    parameter_count: int,
) -> tuple[tuple[Poly, ...], tuple[int, ...]]:
    """Impose the exact final coordinate equations and compress variables."""

    forced = set(fixture.FORCED_ZERO_PARAMETERS[orbit])
    surviving = tuple(
        parameter
        for parameter in range(parameter_count)
        if parameter not in forced
    )
    position = {
        parameter: compressed
        for compressed, parameter in enumerate(surviving)
    }
    substitution = tuple(
        ZERO
        if parameter in forced
        else frozenset((1 << position[parameter],))
        for parameter in range(parameter_count)
    )
    return (
        tuple(
            gf2_boolean_substitute(expression, substitution)
            for expression in initial
        ),
        surviving,
    )


def _build_presentation_matrices(
    chart: GF2BooleanFilteredQuotientChart,
) -> dict[str, GF2BooleanMatrix]:
    arrows = {
        ARROW_NAMES[start][index]: matrix
        for (start, index), matrix in chart.right_arrow_matrices().items()
    }
    presentation = chart.declared_right_projective_map(
        target_start=0,
        prefixes_by_source_start={
            0: (1, 0),  # x1*y0
            1: (0,),  # x0
        },
    )
    if (len(arrows["x0"]), len(arrows["y0"])) != (17, 19):
        raise RuntimeError("the regular-module dimension vector changed")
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


def _omega2_arrows(
    matrices: dict[str, GF2BooleanMatrix],
) -> tuple[
    dict[str, GF2BooleanMatrix],
    tuple[GF2BooleanKernelBasis, GF2BooleanKernelBasis],
]:
    kernel0 = gf2_boolean_left_kernel_basis(matrices["F0"])
    kernel1 = gf2_boolean_left_kernel_basis(matrices["F1"])
    if (len(kernel0.rows), len(kernel1.rows)) != (10, 11):
        raise RuntimeError("the second-syzygy dimension vector changed")
    arrows: dict[str, GF2BooleanMatrix] = {}
    for name in ARROW_NAMES[0]:
        arrows[name] = gf2_boolean_restrict_left_kernel_action(
            kernel0,
            matrices[name],
            kernel1,
        )
    for name in ARROW_NAMES[1]:
        arrows[name] = gf2_boolean_restrict_left_kernel_action(
            kernel1,
            matrices[name],
            kernel0,
        )
    return arrows, (kernel0, kernel1)


def _minimality_audit(
    *,
    chart: GF2BooleanFilteredQuotientChart,
    kernels: tuple[GF2BooleanKernelBasis, GF2BooleanKernelBasis],
) -> dict[str, object]:
    """Certify the declared map is the projective cover of Omega(M_x1)."""

    endpoint_basis = {
        endpoint: tuple(
            row
            for row in chart.basis
            if (row[0] + row[1]) % 2 == endpoint
        )
        for endpoint in (0, 1)
    }
    source_top_coordinates = {
        endpoint: next(
            position
            for position, (start, degree, _word) in enumerate(
                endpoint_basis[endpoint]
            )
            if start == endpoint and degree == 0
        )
        for endpoint in (0, 1)
    }
    kernel_inside_radical = all(
        not row[source_top_coordinates[endpoint]]
        for endpoint in (0, 1)
        for row in kernels[endpoint].rows
    )

    module_arrow_scalars = ((0, 1), (0, 0, 0, 0))

    def path_value(start: int, word: tuple[int, ...]) -> int:
        value = 1
        endpoint = start
        for arrow in word:
            value &= module_arrow_scalars[endpoint][arrow]
            endpoint = 1 - endpoint
        return value

    generator_paths = ((0, (1, 0)), (0, (0,)))
    generator_images_annihilate = all(
        path_value(start, word) == 0 for start, word in generator_paths
    )
    source_dimension = tuple(
        len(endpoint_basis[endpoint]) for endpoint in (0, 1)
    )
    image_rank = tuple(
        source_dimension[endpoint] - len(kernels[endpoint].rows)
        for endpoint in (0, 1)
    )
    target_dimension = (8, 9)
    module_dimension = (1, 1)
    omega1_dimension = tuple(
        target_dimension[endpoint] - module_dimension[endpoint]
        for endpoint in (0, 1)
    )
    if (
        source_dimension != (17, 19)
        or image_rank != omega1_dimension
        or not generator_images_annihilate
        or not kernel_inside_radical
    ):
        raise RuntimeError("the orbit-13/14 presentation is not minimal")
    return {
        "P0_dimension_vector": list(target_dimension),
        "module_dimension_vector": list(module_dimension),
        "P0_to_module_surjective": True,
        "P0_to_module_is_projective_cover": True,
        "omega1_dimension_vector": list(omega1_dimension),
        "presentation_source": "e0A + e1A",
        "presentation_generator_prefixes": ["x1*y0", "x0"],
        "presentation_source_dimension_vector": list(source_dimension),
        "presentation_map_rank_vector": list(image_rank),
        "generator_images_annihilate_module": generator_images_annihilate,
        "kernel_dimension_vector": [
            len(kernels[0].rows),
            len(kernels[1].rows),
        ],
        "source_top_coordinates": {
            str(endpoint): source_top_coordinates[endpoint]
            for endpoint in (0, 1)
        },
        "kernel_inside_source_radical": kernel_inside_radical,
        "is_minimal_projective_presentation_of_omega1": True,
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


def _reduction_from_record(
    record: dict[str, object],
) -> GF2BooleanUnitReduction:
    """Reconstruct an exact reduction from its machine-output form."""

    return GF2BooleanUnitReduction(
        unit_rank=int(record["unit_rank"]),
        residual_rows=tuple(
            tuple(
                (
                    int(column),
                    frozenset(int(monomial) for monomial in polynomial),
                )
                for column, polynomial in row["entries"].items()
            )
            for row in record["residual_rows"]
        ),
        residual_columns=tuple(
            int(column) for column in record["residual_columns"]
        ),
    )


def _reduction_rank_at(
    reduction: GF2BooleanUnitReduction,
    assignment: int,
) -> int:
    rows = []
    for row in reduction.residual_rows:
        value = sum(
            gf2_boolean_evaluate(polynomial, assignment) << column
            for column, polynomial in row
        )
        rows.append(value)
    return reduction.unit_rank + len(_reduced_binary_span(rows))


def _pairing_rank_distribution(
    reductions: dict[str, GF2BooleanUnitReduction],
    parameter_count: int,
) -> dict[str, object]:
    """Enumerate only residual-active variables, then scale free variables."""

    active_mask = 0
    for reduction in reductions.values():
        for row in reduction.residual_rows:
            for _column, polynomial in row:
                for monomial in polynomial:
                    active_mask |= monomial
    active_parameters = tuple(
        parameter
        for parameter in range(parameter_count)
        if active_mask >> parameter & 1
    )
    local_distribution: Counter[int] = Counter()
    for local_assignment in range(1 << len(active_parameters)):
        assignment = sum(
            ((local_assignment >> position) & 1) << parameter
            for position, parameter in enumerate(active_parameters)
        )
        pairing_rank = (
            _reduction_rank_at(reductions["T"], assignment)
            - _reduction_rank_at(reductions["C"], assignment)
            - _reduction_rank_at(reductions["D"], assignment)
        )
        local_distribution[pairing_rank] += 1
    free_parameter_count = parameter_count - len(active_parameters)
    scale = 1 << free_parameter_count
    return {
        "active_parameters": list(active_parameters),
        "active_assignment_count": 1 << len(active_parameters),
        "free_parameter_count": free_parameter_count,
        "free_assignment_scale": scale,
        "active_distribution": {
            str(rank): count
            for rank, count in sorted(local_distribution.items())
        },
        "full_flat_chart_distribution": {
            str(rank): count * scale
            for rank, count in sorted(local_distribution.items())
        },
    }


def _assert_exact_record(record: dict[str, object]) -> None:
    orbit = int(record["source"]["homogeneous_orbit_index"])
    expected_linear_dimensions = [18, 14, 26]
    if (
        record["source"] != fixture.source_block(orbit)
        or [
            stage.get("output_parameter_dimension")
            for stage in record["flat_chart"]["linear_stages"][:3]
        ]
        != expected_linear_dimensions
        or record["flat_chart"]["flat_parameter_count"]
        != fixture.FLAT_PARAMETER_COUNTS[orbit]
        or record["flat_chart"]["raw_tail_assignment_count"] != 1 << 49
        or record["flat_chart"]["flat_tail_count"]
        != 1 << fixture.FLAT_PARAMETER_COUNTS[orbit]
        or record["quotient"]["dimension"] != 36
        or record["quotient"]["layer_dimensions"]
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
        or record["quotient"]["relation_echelon_audit"]
        != EXPECTED_RELATION_AUDIT
        or record["presentation"]["presentation_map_rank_vector"]
        != [7, 8]
        or record["presentation"]["kernel_dimension_vector"]
        != [10, 11]
        or not record["presentation"][
            "is_minimal_projective_presentation_of_omega1"
        ]
        or record["omega2"]["dimension_vector"] != [10, 11]
    ):
        raise RuntimeError(f"the orbit-{orbit} structural certificate changed")

    reductions = record["omega2"]["rank_blocks"]
    reconstructed = {
        name: _reduction_from_record(reductions[name])
        for name in ("C", "D", "T")
    }
    derived_distribution = _pairing_rank_distribution(
        reconstructed,
        int(record["flat_chart"]["flat_parameter_count"]),
    )
    if (
        record["omega2"]["pairing_rank_distribution_derivation"]
        != derived_distribution
    ):
        raise RuntimeError(
            f"the orbit-{orbit} pairing distribution was not reproduced"
        )
    if orbit == 13:
        expected = {
            "C": {
                "unit_rank": 6,
                "residual_rows": [
                    {"row": 0, "entries": {"10": [528, 131072]}}
                ],
                "residual_columns": [10],
            },
            "D": {
                "unit_rank": 7,
                "residual_rows": [],
                "residual_columns": [],
            },
            "T": {
                "unit_rank": 16,
                "residual_rows": [],
                "residual_columns": [],
            },
        }
        conclusion = {
            "C_rank": "6 + (z4*z9 + z17)",
            "D_rank": "7",
            "T_rank": "16",
            "pairing_rank": "3 - (z4*z9 + z17)",
            "pairing_rank_lower_bound": 2,
            "pairing_rank_distribution": {
                "2": 1 << 20,
                "3": 1 << 20,
            },
        }
    else:
        expected = {
            "C": {
                "unit_rank": 7,
                "residual_rows": [
                    {
                        "row": 0,
                        "entries": {
                            "20": [2, 256, 135168, 278528],
                        },
                    }
                ],
                "residual_columns": [20],
            },
            "D": {
                "unit_rank": 7,
                "residual_rows": [
                    {"row": 0, "entries": {"8": [4, 512]}},
                    {"row": 1, "entries": {"8": [1024]}},
                    {"row": 2, "entries": {"8": [2048]}},
                ],
                "residual_columns": [8],
            },
            "T": {
                "unit_rank": 17,
                "residual_rows": [],
                "residual_columns": [],
            },
        }
        conclusion = {
            "C_rank": "7 + (z1 + z8 + z12*z17 + z14*z18)",
            "D_rank": "7 + rank(column(z2+z9,z10,z11))",
            "T_rank": "17",
            "pairing_rank_lower_bound": 1,
            "pairing_rank_distribution": {
                "1": 7 << 20,
                "2": 1 << 23,
                "3": 1 << 20,
            },
        }
    for name, values in expected.items():
        for key, value in values.items():
            if reductions[name][key] != value:
                raise RuntimeError(
                    f"the orbit-{orbit} {name} {key} changed"
                )
    if record["conclusion"] != conclusion:
        raise RuntimeError(f"the orbit-{orbit} conclusion changed")
    if (
        conclusion["pairing_rank_distribution"]
        != derived_distribution["full_flat_chart_distribution"]
    ):
        raise RuntimeError(
            f"the orbit-{orbit} pairing distribution formula changed"
        )


def produce_record(orbit: int) -> dict[str, object]:
    started = time.perf_counter()
    nonlinear, linear_stages = _first_flat_core(orbit)
    print(
        f"orbit {orbit}: degree-7 core "
        f"{nonlinear['active_parameter_dimension']} active / "
        f"{nonlinear['inactive_parameter_dimension']} inactive",
        flush=True,
    )
    initial, initial_parameter_count, graph = _initial_tail_expressions(
        orbit,
        nonlinear,
    )
    final_cores = []
    forced = fixture.FORCED_ZERO_PARAMETERS[orbit]
    for degree in (8, 9):
        core = _rank_core(
            degree=degree,
            orbit=orbit,
            tail_expressions=initial,
            parameter_count=initial_parameter_count,
        )
        active = tuple(core["active_parameters"])
        forced_positions = tuple(
            active.index(parameter) for parameter in forced
        )
        expected_flat = tuple(
            assignment
            for assignment in range(1 << len(active))
            if not any(
                assignment >> position & 1
                for position in forced_positions
            )
        )
        if core["flat_active_assignments"] != expected_flat:
            raise RuntimeError(
                f"orbit {orbit} degree-{degree} flat locus is not the "
                "declared coordinate subspace"
            )
        final_cores.append(core)
        print(
            f"orbit {orbit}: degree-{degree} exact active core "
            f"{len(active)} variables / {len(expected_flat)} flat",
            flush=True,
        )
    expressions, surviving = _final_tail_expressions(
        orbit,
        initial,
        initial_parameter_count,
    )
    if len(surviving) != fixture.FLAT_PARAMETER_COUNTS[orbit]:
        raise RuntimeError(f"orbit {orbit} flat-chart dimension changed")

    print(f"orbit {orbit}: building exact Boolean quotient chart", flush=True)
    chart = gf2_boolean_filtered_quotient_chart(
        arrow_counts=fixture.ARROWS,
        minimal_relations=fixture.MINIMAL_RELATION_LAYERS[orbit],
        slots=fixture.slots(orbit),
        tail_expressions=expressions,
        max_degree=MAX_DEGREE,
    )
    matrices = _build_presentation_matrices(chart)
    arrows, kernels = _omega2_arrows(matrices)
    minimality = _minimality_audit(chart=chart, kernels=kernels)
    blocks = gf2_boolean_coordinate_rank_blocks(
        normalized_forward_arrow=arrows["x1"],
        kernel_forward_arrows=(arrows["x0"],),
        backward_arrows=tuple(
            arrows[f"y{index}"] for index in range(4)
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
    pairing_distribution = _pairing_rank_distribution(
        reductions,
        len(surviving),
    )
    layer_counts = Counter(
        degree for _start, degree, _word in chart.basis
    )
    if orbit == 13:
        conclusion = {
            "C_rank": "6 + (z4*z9 + z17)",
            "D_rank": "7",
            "T_rank": "16",
            "pairing_rank": "3 - (z4*z9 + z17)",
            "pairing_rank_lower_bound": 2,
            "pairing_rank_distribution": pairing_distribution[
                "full_flat_chart_distribution"
            ],
        }
    else:
        conclusion = {
            "C_rank": "7 + (z1 + z8 + z12*z17 + z14*z18)",
            "D_rank": "7 + rank(column(z2+z9,z10,z11))",
            "T_rank": "17",
            "pairing_rank_lower_bound": 1,
            "pairing_rank_distribution": pairing_distribution[
                "full_flat_chart_distribution"
            ],
        }
    record = {
        "source": fixture.source_block(orbit),
        "flat_chart": {
            "linear_stages": linear_stages,
            "degree7": {
                "stable_rank": nonlinear["stable_rank"],
                "target_residual_rank": nonlinear[
                    "target_residual_rank"
                ],
                "residual_base_rank": nonlinear["residual_base_rank"],
                "residual_row_count": nonlinear["residual_row_count"],
                "active_parameter_dimension": nonlinear[
                    "active_parameter_dimension"
                ],
                "inactive_parameter_dimension": nonlinear[
                    "inactive_parameter_dimension"
                ],
                "rank_distribution": {
                    str(rank): count
                    for rank, count in nonlinear[
                        "rank_distribution"
                    ].items()
                },
                "flat_active_state_count": len(
                    nonlinear["flat_active_states"]
                ),
                **graph,
            },
            "initial_parameter_count": initial_parameter_count,
            "forced_zero_original_parameters": list(forced),
            "surviving_original_parameters": list(surviving),
            "raw_tail_assignment_count": 1 << len(fixture.slots(orbit)),
            "flat_parameter_count": len(surviving),
            "flat_tail_count": 1 << len(surviving),
            "tail_expression_maximum_anf_degree": max(
                gf2_boolean_degree(expression)
                for expression in expressions
            ),
            "final_cores": [
                {
                    "degree": core["degree"],
                    "active_parameters": list(core["active_parameters"]),
                    "active_monomial_count": core[
                        "active_monomial_count"
                    ],
                    "maximum_monomial_degree": core[
                        "maximum_monomial_degree"
                    ],
                    "stable_rank": core["stable_rank"],
                    "target_residual_rank": core[
                        "target_residual_rank"
                    ],
                    "rank_distribution": {
                        str(rank): count
                        for rank, count in core[
                            "rank_distribution"
                        ].items()
                    },
                    "flat_active_assignment_count": len(
                        core["flat_active_assignments"]
                    ),
                }
                for core in final_cores
            ],
        },
        "quotient": {
            "dimension": len(chart.basis),
            "layer_dimensions": {
                str(degree): layer_counts[degree]
                for degree in range(MAX_DEGREE + 1)
            },
            "relation_echelon_audit": chart.audit.to_dict(),
        },
        "presentation": minimality,
        "omega2": {
            "dimension_vector": [
                len(kernels[0].rows),
                len(kernels[1].rows),
            ],
            "F0_pivot_columns": list(kernels[0].pivot_columns),
            "F0_free_columns": list(kernels[0].free_columns),
            "F1_pivot_columns": list(kernels[1].pivot_columns),
            "F1_free_columns": list(kernels[1].free_columns),
            "rank_blocks": {
                name: _reduction_record(reduction)
                for name, reduction in reductions.items()
            },
            "pairing_rank_distribution_derivation": pairing_distribution,
        },
        "conclusion": conclusion,
        "seconds": time.perf_counter() - started,
    }
    _assert_exact_record(record)
    return record


def write_output(output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    records = []
    for orbit in sorted(fixture.SIGNATURES):
        record = produce_record(orbit)
        records.append(record)
        print(
            f"orbit {orbit}: pairing-rank lower bound "
            f"{record['conclusion']['pairing_rank_lower_bound']} "
            f"({record['seconds']:.2f}s)",
            flush=True,
        )
    output = {
        "schema": "p9666-orbit13-14-symbolic-recurrence-v1",
        "status": "verified-computationally",
        "records": records,
        "conclusion": {
            "orbits": [13, 14],
            "all_flat_tails_have_positive_coordinate_pairing": True,
            "all_algebras_in_both_families_have_infinite_global_dimension": (
                True
            ),
        },
    }
    path = output_dir / "symbolic_rank.json"
    path.write_text(
        json.dumps(output, indent=2, sort_keys=True) + "\n",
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
    path = write_output(args.output_dir)
    print(path)


if __name__ == "__main__":
    main()
