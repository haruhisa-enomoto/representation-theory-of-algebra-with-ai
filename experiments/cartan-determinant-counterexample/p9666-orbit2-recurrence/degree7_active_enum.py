#!/usr/bin/env python3
"""Enumerate the exact orbit-2 degree-seven active rank core."""

from __future__ import annotations

import argparse
from collections import Counter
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

from _shared import (  # noqa: E402
    add_output_dir_argument,
    read_json,
    transform_templates,
    write_json,
)
from fixture import (  # noqa: E402
    ARROWS,
    LAYERS,
    MINIMAL_RELATION_LAYERS,
    source_block,
    slots,
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    add_output_dir_argument(parser)
    args = parser.parse_args()
    started = time.perf_counter()
    stagewise = read_json(args.output_dir, "stagewise_linear_flat.json")
    degree6_basis = tuple(stagewise["degree6_candidate_basis"])
    all_slots = slots()
    degree7_directions = tuple(
        1 << index
        for index, slot in enumerate(all_slots)
        if slot.target_degree == 7
    )
    input_basis = (*degree7_directions, *degree6_basis)
    templates = filtered_ideal_row_templates(
        ARROWS,
        MINIMAL_RELATION_LAYERS,
        all_slots,
        7,
    )
    prepared = gf2_prepare_filtered_rank(
        templates,
        coordinate_blocks=tuple(_block_offsets(ARROWS, 7)[0].values()),
    )
    transformed = transform_templates(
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
    stable_rows = tuple(
        base & stable_mask for base, _effects in transformed
    )
    stable_basis, stable_combinations = _canonical_basis_with_coefficients(
        stable_rows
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
        for value in (
            base,
            *(effect for _parameter, effect in effects),
        )
    )
    row_mask = (1 << stride) - 1
    packed_base = 0
    parameter_columns = [0] * len(input_basis)
    for row_index, (base, effects) in enumerate(residual_rows):
        shift = row_index * stride
        packed_base |= base << shift
        for parameter, effect in effects:
            parameter_columns[parameter] |= effect << shift
    image_basis, active_combinations = _canonical_basis_with_coefficients(
        parameter_columns
    )
    parameter_kernel = gf2_linear_map_kernel(parameter_columns)
    active_tail_basis = tuple(
        _binary_linear_combination(input_basis, coefficients)
        for coefficients in active_combinations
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

    ambient = _block_offsets(ARROWS, 7)[1]
    expected_quotient_dimension = 2 + sum(
        sum(layer) for layer in LAYERS[:7]
    )
    expected_prepared_rank = (
        2
        + sum(ARROWS)
        + ambient
        - expected_quotient_dimension
        - prepared.fixed_rank
    )
    target_rank = expected_prepared_rank - len(stable_basis)
    distribution = Counter()
    flat_active_states = []
    for state in range(1 << len(image_basis)):
        rank = residual_rank(state)
        distribution[rank] += 1
        if rank == target_rank:
            flat_active_states.append(state)
    flat_span = _reduced_binary_span(flat_active_states)
    output = {
        "schema": "p9666-orbit2-degree7-active-rank-v1",
        "source": source_block(),
        "input_parameter_dimension": len(input_basis),
        "stable_rank": len(stable_basis),
        "expected_prepared_rank": expected_prepared_rank,
        "target_residual_rank": target_rank,
        "residual_base_rank": residual_rank(0),
        "residual_row_count": len(residual_rows),
        "active_parameter_dimension": len(image_basis),
        "inactive_parameter_dimension": len(parameter_kernel),
        "rank_distribution": {
            str(rank): count
            for rank, count in sorted(distribution.items())
        },
        "flat_active_state_count": len(flat_active_states),
        "flat_active_span_dimension": len(flat_span),
        "flat_active_set_is_linear": (
            len(flat_active_states) == 1 << len(flat_span)
        ),
        "degree7_flat_tail_prefix_count": (
            len(flat_active_states) << len(parameter_kernel)
        ),
        "active_tail_basis": list(active_tail_basis),
        "inactive_tail_basis": list(inactive_tail_basis),
        "flat_active_states": flat_active_states,
        "seconds": time.perf_counter() - started,
    }
    path = write_json(args.output_dir, "degree7_active_enum.json", output)
    print(path)


if __name__ == "__main__":
    main()
