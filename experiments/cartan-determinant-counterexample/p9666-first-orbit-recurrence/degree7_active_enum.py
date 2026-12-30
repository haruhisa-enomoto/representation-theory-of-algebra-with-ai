#!/usr/bin/env python3
"""Enumerate the 16-dimensional active P9666 degree-seven rank core."""

from __future__ import annotations

from collections import Counter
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
from lib.cartan_rank_two.gf2 import gf2_linear_map_kernel  # noqa: E402


CORRECTION = (
    ROOT / "experiments/cartan-determinant-counterexample/"
    "verify-p9666-filtered-minimality-correction.py"
)
STAGE_SCRIPT = Path(__file__).with_name("stagewise_linear_flat.py")
OUTPUT_DIR = (
    ROOT / "data/cartan-determinant-counterexample/p9666-first-orbit-recurrence"
)
STAGE_RESULT = OUTPUT_DIR / "stagewise_linear_flat.json"


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    started = time.perf_counter()
    correction = _load("p9666_correction", CORRECTION)
    stage_module = _load("p9666_stagewise", STAGE_SCRIPT)
    degree6_basis = tuple(json.loads(STAGE_RESULT.read_text())["candidate_basis"])
    slots = correction._slots()
    degree7_directions = tuple(
        1 << index for index, slot in enumerate(slots) if slot.target_degree == 7
    )
    input_basis = (*degree7_directions, *degree6_basis)
    templates = filtered_ideal_row_templates(
        correction.ARROWS,
        correction.MINIMAL_RELATION_LAYERS,
        slots,
        7,
    )
    prepared = gf2_prepare_filtered_rank(
        templates,
        coordinate_blocks=tuple(_block_offsets(correction.ARROWS, 7)[0].values()),
    )
    transformed = stage_module._transform_templates(
        prepared.variable_templates,
        input_basis,
    )
    effect_mask = 0
    ambient_mask = 0
    for base, effects in transformed:
        ambient_mask |= base
        for _parameter, effect in effects:
            effect_mask |= effect
            ambient_mask |= effect
    stable_mask = ambient_mask ^ effect_mask
    stable_rows = tuple(base & stable_mask for base, _effects in transformed)
    stable_basis, stable_combinations = _canonical_basis_with_coefficients(stable_rows)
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
            raise RuntimeError("a degree-seven row left the stable chart")
        chart_base, chart_effects = _combine_affine_rows(
            chart_templates,
            coordinates,
        )
        by_parameter: dict[int, int] = {}
        for parameter, effect in (*effects, *chart_effects):
            by_parameter[parameter] = by_parameter.get(parameter, 0) ^ effect
        residual_base = base ^ chart_base
        checked_effects = tuple(
            (parameter, effect)
            for parameter, effect in sorted(by_parameter.items())
            if effect
        )
        if residual_base or checked_effects:
            residual_rows.append((residual_base, checked_effects))

    stride = max(
        value.bit_length()
        for base, effects in residual_rows
        for value in (base, *(effect for _parameter, effect in effects))
    )
    row_mask = (1 << stride) - 1
    packed_base = 0
    parameter_columns = [0] * len(input_basis)
    for row_index, (base, effects) in enumerate(residual_rows):
        shift = row_index * stride
        packed_base |= base << shift
        for parameter, effect in effects:
            parameter_columns[parameter] |= effect << shift
    image_basis, active_parameter_combinations = _canonical_basis_with_coefficients(
        parameter_columns
    )
    parameter_kernel = gf2_linear_map_kernel(parameter_columns)
    active_tail_basis = tuple(
        _binary_linear_combination(input_basis, coefficients)
        for coefficients in active_parameter_combinations
    )
    inactive_tail_basis = _reduced_binary_span(
        _binary_linear_combination(input_basis, coefficients)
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

    distribution = Counter()
    flat_active_states = []
    for state in range(1 << len(image_basis)):
        rank = residual_rank(state)
        distribution[rank] += 1
        if rank == 10:
            flat_active_states.append(state)
    flat_span = _reduced_binary_span(flat_active_states)
    flat_active_state_set = set(flat_active_states)
    flat_is_linear = len(flat_active_states) == 1 << len(flat_span) and all(
        state in flat_active_state_set
        for state in (
            _binary_linear_combination(flat_span, coefficients)
            for coefficients in range(1 << len(flat_span))
        )
    )
    output = {
        "schema": "p9666-degree7-active-rank-enumeration-v1",
        "input_parameter_dimension": len(input_basis),
        "stable_rank": len(stable_basis),
        "residual_base_rank": residual_rank(0),
        "residual_row_count": len(residual_rows),
        "active_parameter_dimension": len(image_basis),
        "inactive_parameter_dimension": len(parameter_kernel),
        "rank_distribution": dict(sorted(distribution.items())),
        "flat_active_state_count": len(flat_active_states),
        "flat_active_span_dimension": len(flat_span),
        "flat_active_set_is_linear": flat_is_linear,
        "degree7_flat_tail_prefix_count": (
            len(flat_active_states) << len(parameter_kernel)
        ),
        "active_tail_basis": list(active_tail_basis),
        "inactive_tail_basis": list(inactive_tail_basis),
        "flat_active_states": flat_active_states,
        "seconds": time.perf_counter() - started,
    }
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIR / "degree7_active_enum.json"
    path.write_text(json.dumps(output, indent=2) + "\n")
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
