"""Shared exact helpers for the P9666 orbit-2 recurrence suite."""

from __future__ import annotations

import argparse
from collections import Counter
import itertools
import json
import os
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
DEFAULT_OUTPUT_DIR = (
    ROOT / "data/cartan-determinant-counterexample/p9666-orbit2-recurrence"
)


def add_output_dir_argument(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(
            os.environ.get(
                "P9666_ORBIT2_OUTPUT_DIR",
                str(DEFAULT_OUTPUT_DIR),
            )
        ),
        help=(
            "phase-output directory; defaults to "
            "data/cartan-determinant-counterexample/p9666-orbit2-recurrence"
        ),
    )


def read_json(output_dir: Path, name: str) -> dict[str, Any]:
    return json.loads((output_dir / name).read_text(encoding="utf-8"))


def write_json(output_dir: Path, name: str, value: dict[str, Any]) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / name
    path.write_text(
        json.dumps(value, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return path


def linear_combination(basis: tuple[int, ...], coefficients: int) -> int:
    answer = 0
    while coefficients:
        bit = coefficients & -coefficients
        answer ^= basis[bit.bit_length() - 1]
        coefficients ^= bit
    return answer


def transform_templates(templates, parameter_basis):
    answer = []
    for base, effects in templates:
        by_slot: dict[int, int] = {}
        for slot, effect in effects:
            by_slot[slot] = by_slot.get(slot, 0) ^ effect
        parameter_effects = []
        for parameter, tail_direction in enumerate(parameter_basis):
            effect = 0
            remaining = tail_direction
            while remaining:
                bit = remaining & -remaining
                effect ^= by_slot.get(bit.bit_length() - 1, 0)
                remaining ^= bit
            if effect:
                parameter_effects.append((parameter, effect))
        answer.append((base, tuple(parameter_effects)))
    return tuple(answer)


def linear_flat_kernel(templates, expected_rank, parameter_count):
    from lib.cartan_rank_two.filtered_tail_action import (
        _canonical_basis_with_coefficients,
        _combine_affine_rows,
        _coordinates_in_reduced_basis,
    )
    from lib.cartan_rank_two.filtered_tail_rank import _reduced_binary_span
    from lib.cartan_rank_two.gf2 import gf2_nullspace

    effect_mask = 0
    ambient_mask = 0
    for base, effects in templates:
        ambient_mask |= base
        for _parameter, effect in effects:
            effect_mask |= effect
            ambient_mask |= effect
    stable_mask = ambient_mask ^ effect_mask
    stable_rows = tuple(base & stable_mask for base, _effects in templates)
    stable_basis, combinations = _canonical_basis_with_coefficients(
        stable_rows
    )
    if len(stable_basis) != expected_rank:
        chart_templates = tuple(
            _combine_affine_rows(templates, coefficients)
            for coefficients in combinations
        )
        packed_parameter_columns = [0] * parameter_count
        packed_base = 0
        residual_row_count = 0
        residual_support = 0
        stride = max(
            (
                value.bit_length()
                for base, effects in templates
                for value in (
                    base,
                    *(effect for _parameter, effect in effects),
                )
            ),
            default=0,
        )
        for (base, effects), stable_row in zip(
            templates,
            stable_rows,
            strict=True,
        ):
            coordinates = _coordinates_in_reduced_basis(
                stable_row,
                stable_basis,
            )
            if coordinates is None:
                raise RuntimeError("a stable row left its deficient chart")
            chart_base, chart_effects = _combine_affine_rows(
                chart_templates,
                coordinates,
            )
            residual_base = base ^ chart_base
            residual_by_parameter: dict[int, int] = {}
            for parameter, effect in (*effects, *chart_effects):
                residual_by_parameter[parameter] = (
                    residual_by_parameter.get(parameter, 0) ^ effect
                )
            active = residual_base
            for effect in residual_by_parameter.values():
                active |= effect
            if not active:
                continue
            shift = residual_row_count * stride
            packed_base |= residual_base << shift
            residual_support |= active
            for parameter, effect in residual_by_parameter.items():
                packed_parameter_columns[parameter] |= effect << shift
            residual_row_count += 1
        return None, {
            "fixed_projection_rank": len(stable_basis),
            "expected_residual_rank": expected_rank,
            "residual_base_rank": len(
                _reduced_binary_span(
                    (packed_base >> (row * stride))
                    & ((1 << stride) - 1)
                    for row in range(residual_row_count)
                )
            ),
            "residual_nonzero_row_count": residual_row_count,
            "residual_active_coordinate_count": residual_support.bit_count(),
            "residual_active_parameter_rank": len(
                _reduced_binary_span(packed_parameter_columns)
            ),
        }

    chart_templates = tuple(
        _combine_affine_rows(templates, coefficients)
        for coefficients in combinations
    )
    equations = []
    nonzero_constants = 0
    for (base, effects), stable_row in zip(
        templates,
        stable_rows,
        strict=True,
    ):
        coordinates = _coordinates_in_reduced_basis(
            stable_row,
            stable_basis,
        )
        if coordinates is None:
            raise RuntimeError("a stable row left its fixed chart")
        chart_base, chart_effects = _combine_affine_rows(
            chart_templates,
            coordinates,
        )
        residual_base = base ^ chart_base
        residual_by_parameter: dict[int, int] = {}
        for parameter, effect in (*effects, *chart_effects):
            residual_by_parameter[parameter] = (
                residual_by_parameter.get(parameter, 0) ^ effect
            )
        nonzero_constants += residual_base.bit_count()
        active = residual_base
        for effect in residual_by_parameter.values():
            active |= effect
        while active:
            bit = active & -active
            equation = 0
            for parameter, effect in residual_by_parameter.items():
                if effect & bit:
                    equation |= 1 << parameter
            if residual_base & bit:
                equation |= 1 << parameter_count
            equations.append(equation)
            active ^= bit
    reduced = _reduced_binary_span(equations)
    if any(equation >> parameter_count & 1 for equation in reduced):
        raise RuntimeError("the homogeneous tail left a flat chart")
    linear_equations = tuple(
        equation & ((1 << parameter_count) - 1)
        for equation in reduced
        if equation & ((1 << parameter_count) - 1)
    )
    return gf2_nullspace(linear_equations, parameter_count), {
        "fixed_projection_rank": len(stable_basis),
        "expected_residual_rank": expected_rank,
        "raw_equation_count": len(equations),
        "equation_rank": len(linear_equations),
        "nonzero_constant_coordinates": nonzero_constants,
        "output_parameter_dimension": (
            parameter_count - len(linear_equations)
        ),
    }


def mobius(values: list[int], dimension: int) -> list[int]:
    coefficients = list(values)
    for coordinate in range(dimension):
        bit = 1 << coordinate
        for mask in range(1 << dimension):
            if mask & bit:
                coefficients[mask] ^= coefficients[mask ^ bit]
    return coefficients


def project(value: int, coordinates: tuple[int, ...]) -> int:
    return sum(
        ((value >> coordinate) & 1) << index
        for index, coordinate in enumerate(coordinates)
    )


def graph_chart(
    states: tuple[int, ...],
    ambient_dimension: int,
    input_dimension: int,
) -> dict[str, Any]:
    if len(states) != 1 << input_dimension:
        raise ValueError("the state count does not match the graph dimension")
    input_coordinates = next(
        (
            coordinates
            for coordinates in itertools.combinations(
                range(ambient_dimension),
                input_dimension,
            )
            if len({project(state, coordinates) for state in states})
            == len(states)
        ),
        None,
    )
    if input_coordinates is None:
        raise RuntimeError("no coordinate graph chart exists")
    output_coordinates = tuple(
        coordinate
        for coordinate in range(ambient_dimension)
        if coordinate not in input_coordinates
    )
    state_by_input = {
        project(state, input_coordinates): state for state in states
    }
    coordinate_anfs = {}
    maximum_degree = 0
    for output_coordinate in output_coordinates:
        truth = [
            (state_by_input[value] >> output_coordinate) & 1
            for value in range(1 << input_dimension)
        ]
        anf = mobius(truth, input_dimension)
        monomials = [
            mask for mask, coefficient in enumerate(anf) if coefficient
        ]
        degree = max(
            (mask.bit_count() for mask in monomials),
            default=0,
        )
        maximum_degree = max(maximum_degree, degree)
        coordinate_anfs[str(output_coordinate)] = {
            "monomial_masks": monomials,
            "monomial_supports": [
                [
                    index
                    for index in range(input_dimension)
                    if mask >> index & 1
                ]
                for mask in monomials
            ],
            "degree": degree,
        }
    reconstructed = set()
    for value in range(1 << input_dimension):
        state = sum(
            ((value >> index) & 1) << coordinate
            for index, coordinate in enumerate(input_coordinates)
        )
        for output_coordinate in output_coordinates:
            bit = 0
            for mask in coordinate_anfs[str(output_coordinate)][
                "monomial_masks"
            ]:
                bit ^= (value & mask) == mask
            state |= int(bit) << output_coordinate
        reconstructed.add(state)
    if reconstructed != set(states):
        raise RuntimeError("the ANF graph failed exact reconstruction")
    return {
        "input_coordinates": list(input_coordinates),
        "output_coordinates": list(output_coordinates),
        "maximum_anf_degree": maximum_degree,
        "coordinate_anfs": coordinate_anfs,
        f"all_{len(states)}_states_reconstructed": True,
    }


def toggle(mapping: dict[int, int], monomial: int, value: int) -> None:
    mapping[monomial] = mapping.get(monomial, 0) ^ value
    if not mapping[monomial]:
        del mapping[monomial]


def combine_polynomial_rows(templates, coefficients: int):
    base = 0
    effects: dict[int, int] = {}
    while coefficients:
        bit = coefficients & -coefficients
        row_base, row_effects = templates[bit.bit_length() - 1]
        base ^= row_base
        for monomial, effect in row_effects.items():
            toggle(effects, monomial, effect)
        coefficients ^= bit
    return base, effects


def symbolic_residual_core(
    *,
    degree: int,
    tail_expressions: tuple[tuple[int, ...], ...],
    parameter_count: int,
) -> dict[str, Any]:
    from lib.cartan_rank_two.filtered_tail_action import (
        _canonical_basis_with_coefficients,
        _coordinates_in_reduced_basis,
    )
    from lib.cartan_rank_two.filtered_tail_rank import (
        _block_offsets,
        _reduced_binary_span,
        filtered_ideal_row_templates,
        gf2_prepare_filtered_rank,
    )

    from fixture import ARROWS, MINIMAL_RELATION_LAYERS, slots

    templates = filtered_ideal_row_templates(
        ARROWS,
        MINIMAL_RELATION_LAYERS,
        slots(),
        degree,
    )
    prepared = gf2_prepare_filtered_rank(
        templates,
        coordinate_blocks=tuple(_block_offsets(ARROWS, degree)[0].values()),
    )
    polynomial_templates = []
    for base, effects in prepared.variable_templates:
        polynomial_effects: dict[int, int] = {}
        for slot_index, effect in effects:
            for monomial in tail_expressions[slot_index]:
                toggle(polynomial_effects, monomial, effect)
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
        base & stable_mask for base, _effects in polynomial_templates
    )
    stable_basis, combinations = _canonical_basis_with_coefficients(
        stable_rows
    )
    chart_templates = tuple(
        combine_polynomial_rows(polynomial_templates, coefficients)
        for coefficients in combinations
    )

    residual_rows = []
    active_parameter_mask = 0
    active_monomials = set()
    residual_coordinate_mask = 0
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
            raise RuntimeError("a symbolic row left the stable chart")
        chart_base, chart_effects = combine_polynomial_rows(
            chart_templates,
            coordinates,
        )
        residual_base = base ^ chart_base
        residual_effects = dict(effects)
        for monomial, effect in chart_effects.items():
            toggle(residual_effects, monomial, effect)
        active = residual_base
        for monomial, effect in residual_effects.items():
            active |= effect
            active_parameter_mask |= monomial
            active_monomials.add(monomial)
        residual_coordinate_mask |= active
        if active:
            residual_rows.append((residual_base, residual_effects))

    active_parameters = tuple(
        index
        for index in range(parameter_count)
        if active_parameter_mask >> index & 1
    )
    compressed_position = {
        parameter: index
        for index, parameter in enumerate(active_parameters)
    }
    compressed_rows = []
    for base, effects in residual_rows:
        compressed_effects = {}
        for monomial, effect in effects.items():
            compressed = sum(
                1 << compressed_position[parameter]
                for parameter in active_parameters
                if monomial >> parameter & 1
            )
            toggle(compressed_effects, compressed, effect)
        compressed_rows.append((base, compressed_effects))

    def evaluate_rank(assignment: int) -> int:
        rows = []
        for base, effects in compressed_rows:
            row = base
            for monomial, effect in effects.items():
                if assignment & monomial == monomial:
                    row ^= effect
            rows.append(row)
        return len(_reduced_binary_span(rows))

    ambient = _block_offsets(ARROWS, degree)[1]
    expected_ideal_rank = 2 + sum(ARROWS) + ambient - 36
    expected_prepared_rank = expected_ideal_rank - prepared.fixed_rank
    target_rank = expected_prepared_rank - len(stable_basis)
    distribution = Counter()
    flat_assignments = []
    for assignment in range(1 << len(active_parameters)):
        rank = evaluate_rank(assignment)
        distribution[rank] += 1
        if rank == target_rank:
            flat_assignments.append(assignment)
    flat_span = _reduced_binary_span(flat_assignments)
    return {
        "degree": degree,
        "parameter_count": parameter_count,
        "stable_rank": len(stable_basis),
        "prepared_fixed_rank": prepared.fixed_rank,
        "expected_residual_rank": expected_prepared_rank,
        "target_residual_core_rank": target_rank,
        "residual_base_rank": evaluate_rank(0),
        "residual_row_count": len(residual_rows),
        "residual_active_coordinate_count": (
            residual_coordinate_mask.bit_count()
        ),
        "active_parameter_count": len(active_parameters),
        "active_parameters": list(active_parameters),
        "active_monomial_count": len(active_monomials),
        "maximum_monomial_degree": max(
            (monomial.bit_count() for monomial in active_monomials),
            default=0,
        ),
        "inactive_parameter_count": (
            parameter_count - len(active_parameters)
        ),
        "rank_distribution": {
            str(rank): count
            for rank, count in sorted(distribution.items())
        },
        "flat_active_assignment_count": len(flat_assignments),
        "flat_active_span_dimension": len(flat_span),
        "flat_active_set_is_linear": (
            len(flat_assignments) == 1 << len(flat_span)
        ),
        "flat_active_assignments": flat_assignments,
        "flat_tail_count": (
            len(flat_assignments)
            << (parameter_count - len(active_parameters))
        ),
    }


def degree7_tail_expressions(
    degree7: dict[str, Any],
    graph: dict[str, Any],
) -> tuple[tuple[tuple[int, ...], ...], int, dict[str, Any]]:
    from fixture import slots

    active_basis = tuple(degree7["active_tail_basis"])
    inactive_basis = tuple(degree7["inactive_tail_basis"])
    input_coordinates = tuple(graph["input_coordinates"])
    input_position = {
        coordinate: index
        for index, coordinate in enumerate(input_coordinates)
    }
    inactive_count = len(inactive_basis)
    graph_dimension = len(input_coordinates)
    active_state_expressions: list[tuple[int, ...]] = []
    for coordinate in range(len(active_basis)):
        if coordinate in input_position:
            active_state_expressions.append(
                (
                    1
                    << (
                        inactive_count
                        + input_position[coordinate]
                    ),
                )
            )
        else:
            active_state_expressions.append(
                tuple(
                    sum(
                        1 << (inactive_count + input_index)
                        for input_index in support
                    )
                    for support in graph["coordinate_anfs"][
                        str(coordinate)
                    ]["monomial_supports"]
                )
            )
    all_slots = slots()
    degree8_indices = [
        index
        for index, slot in enumerate(all_slots)
        if slot.target_degree == 8
    ]
    degree8_start = inactive_count + graph_dimension
    degree8_parameter = {
        slot_index: degree8_start + position
        for position, slot_index in enumerate(degree8_indices)
    }
    parameter_count = degree8_start + len(degree8_indices)
    tail_expressions = []
    for slot_index in range(len(all_slots)):
        monomials: set[int] = set()
        for parameter, direction in enumerate(inactive_basis):
            if direction >> slot_index & 1:
                monomials.symmetric_difference_update((1 << parameter,))
        for active_coordinate, direction in enumerate(active_basis):
            if direction >> slot_index & 1:
                monomials.symmetric_difference_update(
                    active_state_expressions[active_coordinate]
                )
        if slot_index in degree8_parameter:
            monomials.symmetric_difference_update(
                (1 << degree8_parameter[slot_index],)
            )
        tail_expressions.append(tuple(sorted(monomials)))
    return tuple(tail_expressions), parameter_count, {
        "inactive_parameter_count": inactive_count,
        "degree7_graph_parameter_count": graph_dimension,
        "degree8_parameter_count": len(degree8_indices),
        "degree8_tail_slot_indices": degree8_indices,
    }


def flat_parameterization(
    core: dict[str, Any],
) -> dict[str, Any]:
    parameter_count = int(core["parameter_count"])
    active_parameters = tuple(core["active_parameters"])
    flat_assignments = tuple(core["flat_active_assignments"])
    input_dimension = (len(flat_assignments)).bit_length() - 1
    if 1 << input_dimension != len(flat_assignments):
        raise RuntimeError("the flat active count is not a power of two")
    chart = graph_chart(
        flat_assignments,
        len(active_parameters),
        input_dimension,
    )
    compressed_inputs = tuple(chart["input_coordinates"])
    input_parameters = tuple(
        active_parameters[index] for index in compressed_inputs
    )
    inactive_parameters = tuple(
        parameter
        for parameter in range(parameter_count)
        if parameter not in active_parameters
    )
    # Preserve the natural phase order: surviving lower-fiber variables,
    # graph inputs, then later (degree-eight) tail variables.  This gives the
    # reduced chart the semantic layout 10 + 8 + 4 instead of moving the top
    # fiber in front of the degree-seven graph merely because it is inactive
    # in the degree-eight residual core.
    split = min(input_parameters, default=parameter_count)
    leading_inactive = tuple(
        parameter for parameter in inactive_parameters if parameter < split
    )
    trailing_inactive = tuple(
        parameter for parameter in inactive_parameters if parameter >= split
    )
    final_original_parameter_order = (
        *leading_inactive,
        *input_parameters,
        *trailing_inactive,
    )
    final_position = {
        parameter: index
        for index, parameter in enumerate(final_original_parameter_order)
    }
    final_parameter_count = len(final_original_parameter_order)
    expressions: list[tuple[int, ...] | None] = [None] * parameter_count
    for parameter in (*inactive_parameters, *input_parameters):
        expressions[parameter] = (1 << final_position[parameter],)
    compressed_input_position = {
        coordinate: index
        for index, coordinate in enumerate(compressed_inputs)
    }
    output_formulas = {}
    for compressed_coordinate in chart["output_coordinates"]:
        parameter = active_parameters[compressed_coordinate]
        row = chart["coordinate_anfs"][str(compressed_coordinate)]
        translated = tuple(
            sum(
                1 << final_position[input_parameters[
                    compressed_input_position[input_coordinate]
                ]]
                for input_coordinate in compressed_inputs
                if monomial >> compressed_input_position[input_coordinate] & 1
            )
            for monomial in row["monomial_masks"]
        )
        expressions[parameter] = translated
        output_formulas[str(parameter)] = {
            **row,
            "compressed_active_coordinate": compressed_coordinate,
        }
    if any(expression is None for expression in expressions):
        raise RuntimeError("an original parameter was not parameterized")
    return {
        "inactive_original_parameters": list(inactive_parameters),
        "graph_input_original_parameters": list(input_parameters),
        "graph_output_original_parameters": [
            active_parameters[index]
            for index in chart["output_coordinates"]
        ],
        "final_original_parameter_order": list(
            final_original_parameter_order
        ),
        "graph_output_formulas": output_formulas,
        "original_parameter_expressions": [
            list(expression or ()) for expression in expressions
        ],
        "final_parameter_count": final_parameter_count,
        "compressed_flat_graph": chart,
    }


def multiply_polynomials(
    left: tuple[int, ...],
    right: tuple[int, ...],
) -> tuple[int, ...]:
    result: set[int] = set()
    for left_monomial in left:
        for right_monomial in right:
            monomial = left_monomial | right_monomial
            if monomial in result:
                result.remove(monomial)
            else:
                result.add(monomial)
    return tuple(sorted(result))


def substitute_polynomial(
    polynomial: tuple[int, ...],
    parameter_expressions: tuple[tuple[int, ...], ...],
) -> tuple[int, ...]:
    answer: set[int] = set()
    for monomial in polynomial:
        term = (0,)
        remaining = monomial
        while remaining and term:
            bit = remaining & -remaining
            term = multiply_polynomials(
                term,
                parameter_expressions[bit.bit_length() - 1],
            )
            remaining ^= bit
        for value in term:
            if value in answer:
                answer.remove(value)
            else:
                answer.add(value)
    return tuple(sorted(answer))


def substitute_tail_expressions(
    tail_expressions: tuple[tuple[int, ...], ...],
    parameter_expressions: tuple[tuple[int, ...], ...],
) -> tuple[tuple[int, ...], ...]:
    return tuple(
        substitute_polynomial(polynomial, parameter_expressions)
        for polynomial in tail_expressions
    )
