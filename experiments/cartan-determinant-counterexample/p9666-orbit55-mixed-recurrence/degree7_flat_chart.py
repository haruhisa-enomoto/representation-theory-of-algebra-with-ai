#!/usr/bin/env python3
"""Exhaust the exact degree-seven flatness core of P9666 orbit 55."""

from __future__ import annotations

from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import time

from lib.cartan_rank_two.filtered_tail_action import (
    _canonical_basis_with_coefficients,
    _combine_affine_rows,
    _coordinates_in_reduced_basis,
)
from lib.cartan_rank_two.filtered_tail_charts import (
    gf2_linear_flat_kernel,
    gf2_transform_tail_templates,
)
from lib.cartan_rank_two.filtered_tail_rank import (
    _binary_linear_combination,
    _block_offsets,
    _reduced_binary_span,
    filtered_ideal_row_templates,
    gf2_prepare_filtered_rank,
)
from lib.cartan_rank_two.gf2 import gf2_linear_map_kernel

from fixture import ARROWS, LAYERS, MINIMAL_RELATION_LAYERS, slots


ROOT = Path(__file__).resolve().parents[3]
OUTPUT_DIR = (
    ROOT
    / "data/cartan-determinant-counterexample/p9666-orbit55-mixed-recurrence"
)
OUTPUT = OUTPUT_DIR / "degree7_flat_chart.json"


def main() -> None:
    started = time.perf_counter()
    tail_slots = slots()
    candidate_basis: tuple[int, ...] = ()
    linear_stages = []
    for degree in range(4, 7):
        new_directions = tuple(
            1 << index
            for index, slot in enumerate(tail_slots)
            if slot.target_degree == degree
        )
        input_basis = (*new_directions, *candidate_basis)
        templates = filtered_ideal_row_templates(
            ARROWS,
            MINIMAL_RELATION_LAYERS,
            tail_slots,
            degree,
        )
        prepared = gf2_prepare_filtered_rank(
            templates,
            coordinate_blocks=tuple(
                _block_offsets(ARROWS, degree)[0].values()
            ),
        )
        expected_quotient_dimension = 2 + sum(
            sum(layer) for layer in LAYERS[:degree]
        )
        ambient = _block_offsets(ARROWS, degree)[1]
        expected_residual_rank = (
            2
            + sum(ARROWS)
            + ambient
            - expected_quotient_dimension
            - prepared.fixed_rank
        )
        transformed = gf2_transform_tail_templates(
            prepared.variable_templates,
            input_basis,
        )
        kernel, stage = gf2_linear_flat_kernel(
            transformed,
            expected_residual_rank,
            len(input_basis),
        )
        if kernel is None:
            raise RuntimeError(
                f"flatness stopped being linear before degree seven: {stage}"
            )
        candidate_basis = _reduced_binary_span(
            _binary_linear_combination(input_basis, coefficients)
            for coefficients in kernel
        )
        linear_stages.append(
            {
                "degree": degree,
                "input_parameter_dimension": len(input_basis),
                "output_parameter_dimension": len(candidate_basis),
                "equation_rank": int(stage["equation_rank"]),
            }
        )

    templates = filtered_ideal_row_templates(
        ARROWS,
        MINIMAL_RELATION_LAYERS,
        tail_slots,
        7,
    )
    prepared = gf2_prepare_filtered_rank(
        templates,
        coordinate_blocks=tuple(_block_offsets(ARROWS, 7)[0].values()),
    )
    transformed = gf2_transform_tail_templates(
        prepared.variable_templates,
        candidate_basis,
    )
    effect_mask = 0
    ambient_mask = 0
    for base, effects in transformed:
        ambient_mask |= base
        for _parameter, effect in effects:
            effect_mask |= effect
            ambient_mask |= effect
    stable_mask = ambient_mask ^ effect_mask
    stable_rows = tuple(
        base & stable_mask for base, _effects in transformed
    )
    stable_basis, stable_combinations = (
        _canonical_basis_with_coefficients(stable_rows)
    )
    chart_templates = tuple(
        _combine_affine_rows(transformed, coefficients)
        for coefficients in stable_combinations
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
            raise RuntimeError("a row left the fixed degree-seven chart")
        chart_base, chart_effects = _combine_affine_rows(
            chart_templates,
            coordinates,
        )
        effects_by_parameter: dict[int, int] = {}
        for parameter, effect in (*effects, *chart_effects):
            effects_by_parameter[parameter] = (
                effects_by_parameter.get(parameter, 0) ^ effect
            )
        residual_base = base ^ chart_base
        checked_effects = tuple(
            (parameter, effect)
            for parameter, effect in sorted(effects_by_parameter.items())
            if effect
        )
        if residual_base or checked_effects:
            residual_rows.append((residual_base, checked_effects))

    stride = max(
        value.bit_length()
        for base, effects in residual_rows
        for value in (
            base,
            *(effect for _parameter, effect in effects),
        )
    )
    row_mask = (1 << stride) - 1
    packed_base = 0
    parameter_columns = [0] * len(candidate_basis)
    for row_index, (base, effects) in enumerate(residual_rows):
        shift = row_index * stride
        packed_base |= base << shift
        for parameter, effect in effects:
            parameter_columns[parameter] |= effect << shift
    image_basis, active_parameter_combinations = (
        _canonical_basis_with_coefficients(parameter_columns)
    )
    parameter_kernel = gf2_linear_map_kernel(parameter_columns)
    active_tail_basis = tuple(
        _binary_linear_combination(candidate_basis, coefficients)
        for coefficients in active_parameter_combinations
    )
    inactive_tail_basis = _reduced_binary_span(
        _binary_linear_combination(candidate_basis, coefficients)
        for coefficients in parameter_kernel
    )

    def residual_rank(active_state: int) -> int:
        packed = packed_base ^ _binary_linear_combination(
            image_basis,
            active_state,
        )
        return len(
            _reduced_binary_span(
                (packed >> (row * stride)) & row_mask
                for row in range(len(residual_rows))
            )
        )

    distribution: Counter[int] = Counter()
    flat_active_states = []
    for active_state in range(1 << len(image_basis)):
        rank = residual_rank(active_state)
        distribution[rank] += 1
        if rank == 10:
            flat_active_states.append(active_state)
    flat_span = _reduced_binary_span(flat_active_states)
    flat_set = set(flat_active_states)
    flat_is_linear = (
        len(flat_active_states) == 1 << len(flat_span)
        and all(
            _binary_linear_combination(flat_span, coefficients)
            in flat_set
            for coefficients in range(1 << len(flat_span))
        )
    )

    chart = None
    chart_dimension = len(flat_active_states).bit_length() - 1
    if len(flat_active_states) == 1 << chart_dimension:
        for coordinate_set in combinations(
            range(len(image_basis)),
            chart_dimension,
        ):
            projected = tuple(
                sum(
                    ((state >> coordinate) & 1) << chart_coordinate
                    for chart_coordinate, coordinate in enumerate(
                        coordinate_set
                    )
                )
                for state in flat_active_states
            )
            if len(set(projected)) != len(flat_active_states):
                continue
            inverse = [0] * len(flat_active_states)
            for state, projection in zip(
                flat_active_states,
                projected,
                strict=True,
            ):
                inverse[projection] = state
            coordinate_formulas = {}
            for coordinate in range(len(image_basis)):
                if coordinate in coordinate_set:
                    continue
                coefficients = [
                    (inverse[parameter] >> coordinate) & 1
                    for parameter in range(len(inverse))
                ]
                for variable in range(chart_dimension):
                    for monomial in range(len(coefficients)):
                        if monomial & (1 << variable):
                            coefficients[monomial] ^= coefficients[
                                monomial ^ (1 << variable)
                            ]
                coordinate_formulas[str(coordinate)] = [
                    monomial
                    for monomial, coefficient in enumerate(coefficients)
                    if coefficient
                ]
            chart = {
                "parameter_coordinates": list(coordinate_set),
                "omitted_coordinate_anf_supports": coordinate_formulas,
                "maximal_anf_degree": max(
                    (
                        monomial.bit_count()
                        for support in coordinate_formulas.values()
                        for monomial in support
                    ),
                    default=0,
                ),
            }
            break
    output = {
        "schema": "p9666-orbit55-degree7-flat-chart-v1",
        "orbit": 55,
        "tail_slot_count": len(tail_slots),
        "linear_stages": linear_stages,
        "degree7_input_parameter_dimension": len(candidate_basis),
        "stable_rank": len(stable_basis),
        "residual_base_rank": residual_rank(0),
        "residual_row_count": len(residual_rows),
        "active_parameter_dimension": len(image_basis),
        "inactive_parameter_dimension": len(parameter_kernel),
        "rank_distribution": dict(sorted(distribution.items())),
        "flat_active_state_count": len(flat_active_states),
        "flat_active_span_dimension": len(flat_span),
        "flat_active_set_is_linear": flat_is_linear,
        "flat_active_graph_chart": chart,
        "degree7_flat_tail_prefix_count": (
            len(flat_active_states) << len(parameter_kernel)
        ),
        "active_tail_basis": list(active_tail_basis),
        "inactive_tail_basis": list(inactive_tail_basis),
        "flat_active_states": flat_active_states,
        "seconds": time.perf_counter() - started,
    }
    expected = {
        "active_parameter_dimension": 16,
        "inactive_parameter_dimension": 10,
        "flat_active_state_count": 256,
        "degree7_flat_tail_prefix_count": 1 << 18,
    }
    if any(output[key] != value for key, value in expected.items()):
        raise RuntimeError("the degree-seven flat chart changed")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                key: value
                for key, value in output.items()
                if key
                not in {
                    "active_tail_basis",
                    "inactive_tail_basis",
                    "flat_active_states",
                }
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
