#!/usr/bin/env python3
"""Try exact stagewise linear flat-tail charts for the first P9666 orbit."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import sys
import time


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two.filtered_tail_action import (  # noqa: E402
    _canonical_basis_with_coefficients,
    _combine_affine_rows,
    _coordinates_in_reduced_basis,
)
from lib.cartan_rank_two.filtered_tail_rank import (  # noqa: E402
    _binary_linear_combination,
    _block_offsets,
    _reduced_binary_span,
    filtered_ideal_row_templates,
    gf2_prepare_filtered_rank,
)
from lib.cartan_rank_two.gf2 import gf2_nullspace  # noqa: E402


CORRECTION = (
    ROOT / "experiments/cartan-determinant-counterexample/"
    "verify-p9666-filtered-minimality-correction.py"
)
OUTPUT_DIR = (
    ROOT / "data/cartan-determinant-counterexample/p9666-first-orbit-recurrence"
)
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


def _correction_module():
    spec = importlib.util.spec_from_file_location("p9666_correction", CORRECTION)
    if spec is None or spec.loader is None:
        raise RuntimeError("could not load the P9666 correction verifier")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _transform_templates(templates, parameter_basis):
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


def _linear_flat_kernel(templates, expected_rank, parameter_count):
    effect_mask = 0
    for _base, effects in templates:
        for _parameter, effect in effects:
            effect_mask |= effect
    ambient_mask = 0
    for base, effects in templates:
        ambient_mask |= base
        for _parameter, effect in effects:
            ambient_mask |= effect
    stable_mask = ambient_mask ^ effect_mask
    stable_rows = tuple(base & stable_mask for base, _effects in templates)
    stable_basis, combinations = _canonical_basis_with_coefficients(stable_rows)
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
        active_parameter_rank = len(_reduced_binary_span(packed_parameter_columns))
        return None, {
            "fixed_projection_rank": len(stable_basis),
            "expected_residual_rank": expected_rank,
            "residual_base_rank": len(
                _reduced_binary_span(
                    (packed_base >> (row * stride)) & ((1 << stride) - 1)
                    for row in range(residual_row_count)
                )
            ),
            "residual_nonzero_row_count": residual_row_count,
            "residual_active_coordinate_count": residual_support.bit_count(),
            "residual_active_parameter_rank": active_parameter_rank,
        }
    chart_templates = tuple(
        _combine_affine_rows(templates, coefficients) for coefficients in combinations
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
        raise RuntimeError("the homogeneous tail left a purported flat chart")
    linear_equations = tuple(
        equation & ((1 << parameter_count) - 1)
        for equation in reduced
        if equation & ((1 << parameter_count) - 1)
    )
    kernel = gf2_nullspace(linear_equations, parameter_count)
    return kernel, {
        "fixed_projection_rank": len(stable_basis),
        "expected_residual_rank": expected_rank,
        "raw_equation_count": len(equations),
        "equation_rank": len(linear_equations),
        "nonzero_constant_coordinates": nonzero_constants,
        "output_parameter_dimension": len(kernel),
    }


def _in_span(value: int, basis: tuple[int, ...]) -> bool:
    for row in _reduced_binary_span(basis):
        if value >> (row.bit_length() - 1) & 1:
            value ^= row
    return value == 0


def main() -> None:
    started = time.perf_counter()
    correction = _correction_module()
    slots = correction._slots()
    candidate_basis: tuple[int, ...] = ()
    stages = []
    for degree in range(4, 10):
        stage_started = time.perf_counter()
        new_directions = tuple(
            1 << index
            for index, slot in enumerate(slots)
            if slot.target_degree == degree
        )
        input_basis = (*new_directions, *candidate_basis)
        row_templates = filtered_ideal_row_templates(
            correction.ARROWS,
            correction.MINIMAL_RELATION_LAYERS,
            slots,
            degree,
        )
        prepared = gf2_prepare_filtered_rank(
            row_templates,
            coordinate_blocks=tuple(
                _block_offsets(correction.ARROWS, degree)[0].values()
            ),
        )
        expected_quotient_dimension = 2 + sum(sum(layer) for layer in LAYERS[:degree])
        ambient = _block_offsets(correction.ARROWS, degree)[1]
        expected_residual_rank = (
            2
            + sum(correction.ARROWS)
            + ambient
            - expected_quotient_dimension
            - prepared.fixed_rank
        )
        transformed = _transform_templates(
            prepared.variable_templates,
            input_basis,
        )
        kernel, stage = _linear_flat_kernel(
            transformed,
            expected_residual_rank,
            len(input_basis),
        )
        stage.update(
            {
                "degree": degree,
                "new_coordinate_count": len(new_directions),
                "input_parameter_dimension": len(input_basis),
                "prepared_fixed_rank": prepared.fixed_rank,
                "prepared_variable_template_count": len(prepared.variable_templates),
                "seconds": time.perf_counter() - stage_started,
            }
        )
        stages.append(stage)
        print(stage, flush=True)
        if kernel is None:
            break
        candidate_basis = _reduced_binary_span(
            _binary_linear_combination(input_basis, coefficients)
            for coefficients in kernel
        )

    output = {
        "schema": "p9666-stagewise-linear-flat-tail-attempt-v1",
        "completed_through_degree": stages[-1]["degree"],
        "all_stages_linear": len(stages) == 6
        and all(
            stage["fixed_projection_rank"] == stage["expected_residual_rank"]
            for stage in stages
        ),
        "final_flat_parameter_dimension": len(candidate_basis),
        "final_flat_tail_count": 1 << len(candidate_basis),
        "candidate_basis": list(candidate_basis),
        "explicit_tail_in_final_span": _in_span(
            correction.TAIL,
            candidate_basis,
        ),
        "stages": stages,
        "seconds": time.perf_counter() - started,
    }
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIR / "stagewise_linear_flat.json"
    path.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
