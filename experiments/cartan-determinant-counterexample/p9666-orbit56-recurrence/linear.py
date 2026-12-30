"""Small exact affine-chart helpers shared by the orbit-56 verifier."""

from __future__ import annotations

from lib.cartan_rank_two.filtered_tail_action import (
    _canonical_basis_with_coefficients,
    _combine_affine_rows,
    _coordinates_in_reduced_basis,
)
from lib.cartan_rank_two.filtered_tail_rank import _reduced_binary_span
from lib.cartan_rank_two.gf2 import gf2_nullspace


def transform_templates(templates, parameter_basis):
    """Rewrite tail-slot effects in a supplied parameter basis."""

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
    """Return the parameter kernel when fixed pivots make flatness linear."""

    effect_mask = 0
    ambient_mask = 0
    for base, effects in templates:
        ambient_mask |= base
        for _parameter, effect in effects:
            effect_mask |= effect
            ambient_mask |= effect
    stable_mask = ambient_mask ^ effect_mask
    stable_rows = tuple(base & stable_mask for base, _effects in templates)
    stable_basis, combinations = _canonical_basis_with_coefficients(stable_rows)
    if len(stable_basis) != expected_rank:
        return None, {
            "fixed_projection_rank": len(stable_basis),
            "expected_residual_rank": expected_rank,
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
        raise RuntimeError("the homogeneous point left a proposed flat chart")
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
