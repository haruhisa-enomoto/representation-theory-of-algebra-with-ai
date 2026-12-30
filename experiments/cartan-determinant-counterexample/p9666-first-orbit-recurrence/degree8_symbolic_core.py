#!/usr/bin/env python3
"""Compress the P9666 degree-eight flatness test after the degree-seven ANF chart."""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
import sys
import time
from collections import Counter


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two.filtered_tail_action import (  # noqa: E402
    _canonical_basis_with_coefficients,
    _coordinates_in_reduced_basis,
)
from lib.cartan_rank_two.filtered_tail_rank import (  # noqa: E402
    _block_offsets,
    _reduced_binary_span,
    filtered_ideal_row_templates,
    gf2_prepare_filtered_rank,
)


CORRECTION = (
    ROOT / "experiments/cartan-determinant-counterexample/"
    "verify-p9666-filtered-minimality-correction.py"
)
OUTPUT_DIR = (
    ROOT / "data/cartan-determinant-counterexample/p9666-first-orbit-recurrence"
)
ENUM = OUTPUT_DIR / "degree7_active_enum.json"
GRAPH = OUTPUT_DIR / "degree7_graph.json"
PARAMETER_COUNT = 26


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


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


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--degree", type=int, choices=(8, 9), default=8)
    args = parser.parse_args()
    degree = args.degree
    fixed_zero_parameters = (1, 9) if degree == 9 else ()
    fixed_zero_mask = sum(1 << parameter for parameter in fixed_zero_parameters)
    started = time.perf_counter()
    correction = _load("p9666_correction", CORRECTION)
    enum = json.loads(ENUM.read_text())
    graph = json.loads(GRAPH.read_text())
    active_tail_basis = tuple(enum["active_tail_basis"])
    inactive_tail_basis = tuple(enum["inactive_tail_basis"])
    if len(active_tail_basis) != 16 or len(inactive_tail_basis) != 14:
        raise RuntimeError("the degree-seven tail bases changed")
    input_coordinates = tuple(graph["input_coordinates"])
    input_position = {
        coordinate: index for index, coordinate in enumerate(input_coordinates)
    }
    active_state_expressions: list[tuple[int, ...]] = []
    for coordinate in range(16):
        if coordinate in input_position:
            active_state_expressions.append((1 << (14 + input_position[coordinate]),))
        else:
            monomials = graph["coordinate_anfs"][str(coordinate)]["monomial_supports"]
            active_state_expressions.append(
                tuple(
                    sum(1 << (14 + input_index) for input_index in support)
                    for support in monomials
                )
            )

    slots = correction._slots()
    tail_expressions: list[tuple[int, ...]] = []
    degree8_indices = [
        index for index, slot in enumerate(slots) if slot.target_degree == 8
    ]
    degree8_parameter = {
        slot_index: 22 + position for position, slot_index in enumerate(degree8_indices)
    }
    if len(degree8_indices) != 4:
        raise RuntimeError("the P9666 degree-eight coordinate count changed")
    for slot_index in range(len(slots)):
        monomials: set[int] = set()
        for parameter, direction in enumerate(inactive_tail_basis):
            if direction >> slot_index & 1:
                monomial = 1 << parameter
                monomials.symmetric_difference_update((monomial,))
        for active_coordinate, direction in enumerate(active_tail_basis):
            if direction >> slot_index & 1:
                monomials.symmetric_difference_update(
                    active_state_expressions[active_coordinate]
                )
        if slot_index in degree8_parameter:
            monomials.symmetric_difference_update((1 << degree8_parameter[slot_index],))
        tail_expressions.append(
            tuple(
                sorted(
                    monomial for monomial in monomials if not monomial & fixed_zero_mask
                )
            )
        )

    templates = filtered_ideal_row_templates(
        correction.ARROWS,
        correction.MINIMAL_RELATION_LAYERS,
        slots,
        degree,
    )
    prepared = gf2_prepare_filtered_rank(
        templates,
        coordinate_blocks=tuple(_block_offsets(correction.ARROWS, degree)[0].values()),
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
    stable_rows = tuple(base & stable_mask for base, _effects in polynomial_templates)
    stable_basis, stable_combinations = _canonical_basis_with_coefficients(stable_rows)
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
            raise RuntimeError("a degree-eight row left the stable chart")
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
        index for index in range(PARAMETER_COUNT) if active_parameter_mask >> index & 1
    )
    compressed_position = {
        parameter: index for index, parameter in enumerate(active_parameters)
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

    def evaluate_rank(assignment: int) -> int:
        rows = []
        for base, effects in compressed_rows:
            row = base
            for monomial, effect in effects.items():
                if assignment & monomial == monomial:
                    row ^= effect
            rows.append(row)
        return len(_reduced_binary_span(rows))

    base_rank = evaluate_rank(0)
    rank_distribution = Counter()
    flat_assignments = []
    ambient = _block_offsets(correction.ARROWS, degree)[1]
    expected_ideal_rank = 2 + sum(correction.ARROWS) + ambient - 36
    expected_prepared_rank = expected_ideal_rank - prepared.fixed_rank
    target_rank = expected_prepared_rank - len(stable_basis)
    for assignment in range(1 << len(active_parameters)):
        rank = evaluate_rank(assignment)
        rank_distribution[rank] += 1
        if rank == target_rank:
            flat_assignments.append(assignment)
    flat_span = _reduced_binary_span(flat_assignments)
    output = {
        "schema": f"p9666-degree{degree}-symbolic-residual-core-v1",
        "degree": degree,
        "parameter_count": PARAMETER_COUNT,
        "fixed_zero_parameters": list(fixed_zero_parameters),
        "free_parameter_count": (PARAMETER_COUNT - len(fixed_zero_parameters)),
        "stable_rank": len(stable_basis),
        "expected_residual_rank": expected_prepared_rank,
        "residual_base_rank": base_rank,
        "residual_row_count": len(residual_rows),
        "residual_active_coordinate_count": residual_coordinate_mask.bit_count(),
        "active_parameter_count": len(active_parameters),
        "active_parameters": list(active_parameters),
        "active_monomial_count": len(active_monomials),
        "maximum_monomial_degree": max(
            (monomial.bit_count() for monomial in active_monomials),
            default=0,
        ),
        "inactive_free_parameter_count": (
            PARAMETER_COUNT - len(fixed_zero_parameters) - len(active_parameters)
        ),
        "target_residual_core_rank": target_rank,
        "rank_distribution": dict(sorted(rank_distribution.items())),
        "flat_active_assignment_count": len(flat_assignments),
        "flat_active_span_dimension": len(flat_span),
        "flat_active_set_is_linear": (len(flat_assignments) == 1 << len(flat_span)),
        f"degree{degree}_flat_tail_count": (
            len(flat_assignments)
            << (PARAMETER_COUNT - len(fixed_zero_parameters) - len(active_parameters))
        ),
        "flat_active_assignments": flat_assignments,
        "seconds": time.perf_counter() - started,
    }
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIR / f"degree{degree}_symbolic_core.json"
    path.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
