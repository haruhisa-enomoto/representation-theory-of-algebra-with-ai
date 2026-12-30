#!/usr/bin/env python3
"""Certify orbit-55 flatness in degrees eight and nine symbolically."""

from __future__ import annotations

from collections import Counter
import json
from pathlib import Path
import time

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


ROOT = Path(__file__).resolve().parents[3]
OUTPUT_DIR = (
    ROOT
    / "data/cartan-determinant-counterexample/p9666-orbit55-mixed-recurrence"
)
DEGREE7 = OUTPUT_DIR / "degree7_flat_chart.json"
OUTPUT = OUTPUT_DIR / "degree89_flatness.json"


def _toggle(mapping: dict[int, int], monomial: int, value: int) -> None:
    mapping[monomial] = mapping.get(monomial, 0) ^ value
    if not mapping[monomial]:
        del mapping[monomial]


def _combine_rows(templates, coefficients: int):
    base = 0
    effects: dict[int, int] = {}
    while coefficients:
        bit = coefficients & -coefficients
        row_base, row_effects = templates[bit.bit_length() - 1]
        base ^= row_base
        for monomial, effect in row_effects.items():
            _toggle(effects, monomial, effect)
        coefficients ^= bit
    return base, effects


def _rank_core(
    *,
    degree: int,
    tail_expressions: tuple[tuple[int, ...], ...],
    parameter_count: int,
):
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
                _toggle(polynomial_effects, monomial, effect)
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
    stable_basis, stable_combinations = (
        _canonical_basis_with_coefficients(stable_rows)
    )
    chart_templates = tuple(
        _combine_rows(polynomial_templates, coefficients)
        for coefficients in stable_combinations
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
            raise RuntimeError(f"a degree-{degree} row left its stable chart")
        chart_base, chart_effects = _combine_rows(
            chart_templates,
            coordinates,
        )
        residual_base = base ^ chart_base
        residual_effects = dict(effects)
        for monomial, effect in chart_effects.items():
            _toggle(residual_effects, monomial, effect)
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
            _toggle(compressed_effects, compressed, effect)
        compressed_rows.append((base, compressed_effects))
    compressed_rows = tuple(compressed_rows)

    ambient = _block_offsets(ARROWS, degree)[1]
    expected_ideal_rank = 2 + sum(ARROWS) + ambient - 36
    expected_prepared_rank = expected_ideal_rank - prepared.fixed_rank
    target_rank = expected_prepared_rank - len(stable_basis)

    def evaluate_rank(assignment: int) -> int:
        rows = []
        for base, effects in compressed_rows:
            row = base
            for monomial, effect in effects.items():
                if assignment & monomial == monomial:
                    row ^= effect
            rows.append(row)
        return len(_reduced_binary_span(rows))

    if len(active_parameters) != 8:
        raise RuntimeError(
            f"degree-{degree} residual core has "
            f"{len(active_parameters)} rather than 8 parameters"
        )
    distribution: Counter[int] = Counter()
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
        "expected_residual_rank": expected_prepared_rank,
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
        "target_residual_core_rank": target_rank,
        "rank_distribution": dict(sorted(distribution.items())),
        "flat_active_assignment_count": len(flat_assignments),
        "flat_active_span_dimension": len(flat_span),
        "flat_active_set_is_linear": (
            len(flat_assignments) == 1 << len(flat_span)
        ),
        "flat_active_assignments": flat_assignments,
        "flat_full_parameter_count": (
            len(flat_assignments)
            << (parameter_count - len(active_parameters))
        ),
    }


def main() -> None:
    started = time.perf_counter()
    degree7 = json.loads(DEGREE7.read_text())
    active_tail_basis = tuple(degree7["active_tail_basis"])
    inactive_tail_basis = tuple(degree7["inactive_tail_basis"])
    graph = degree7["flat_active_graph_chart"]
    input_coordinates = tuple(graph["parameter_coordinates"])
    input_position = {
        coordinate: index
        for index, coordinate in enumerate(input_coordinates)
    }
    inactive_count = len(inactive_tail_basis)
    graph_count = len(input_coordinates)
    tail_slots = slots()
    top_indices = tuple(
        index
        for index, slot in enumerate(tail_slots)
        if slot.target_degree == 8
    )
    if (inactive_count, graph_count, len(top_indices)) != (10, 8, 4):
        raise RuntimeError("the orbit-55 chart dimensions changed")
    top_parameter = {
        slot_index: inactive_count + graph_count + position
        for position, slot_index in enumerate(top_indices)
    }
    parameter_count = inactive_count + graph_count + len(top_indices)

    active_state_expressions: list[tuple[int, ...]] = []
    coordinate_formulas = graph["omitted_coordinate_anf_supports"]
    for coordinate in range(len(active_tail_basis)):
        if coordinate in input_position:
            active_state_expressions.append(
                (1 << (inactive_count + input_position[coordinate]),)
            )
        else:
            active_state_expressions.append(
                tuple(
                    sum(
                        1 << (inactive_count + variable)
                        for variable in range(graph_count)
                        if monomial >> variable & 1
                    )
                    for monomial in coordinate_formulas[str(coordinate)]
                )
            )

    tail_expressions: list[tuple[int, ...]] = []
    for slot_index in range(len(tail_slots)):
        monomials: set[int] = set()
        for parameter, direction in enumerate(inactive_tail_basis):
            if direction >> slot_index & 1:
                monomials.symmetric_difference_update((1 << parameter,))
        for active_coordinate, direction in enumerate(active_tail_basis):
            if direction >> slot_index & 1:
                monomials.symmetric_difference_update(
                    active_state_expressions[active_coordinate]
                )
        if slot_index in top_parameter:
            monomials.symmetric_difference_update(
                (1 << top_parameter[slot_index],)
            )
        tail_expressions.append(tuple(sorted(monomials)))

    cores = [
        _rank_core(
            degree=degree,
            tail_expressions=tuple(tail_expressions),
            parameter_count=parameter_count,
        )
        for degree in (8, 9)
    ]
    if any(
        core["rank_distribution"] != {18: 256}
        or core["flat_full_parameter_count"] != 1 << 22
        for core in cores
    ):
        raise RuntimeError("degree-eight or degree-nine flatness changed")
    output = {
        "schema": "p9666-orbit55-degree89-flatness-v1",
        "orbit": 55,
        "parameterization": {
            "parameter_count": parameter_count,
            "inactive_degree7_kernel_parameters": inactive_count,
            "degree7_graph_parameters": graph_count,
            "degree8_top_parameters": len(top_indices),
            "degree8_tail_slot_indices": list(top_indices),
        },
        "cores": cores,
        "seconds": time.perf_counter() - started,
    }
    OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
