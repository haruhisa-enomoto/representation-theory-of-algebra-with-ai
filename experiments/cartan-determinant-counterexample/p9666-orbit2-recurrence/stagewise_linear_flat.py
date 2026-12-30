#!/usr/bin/env python3
"""Derive the exact linear flat-tail chart through degree six."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys
import time


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two.filtered_tail_rank import (  # noqa: E402
    _binary_linear_combination,
    _block_offsets,
    _reduced_binary_span,
    filtered_ideal_row_templates,
    gf2_prepare_filtered_rank,
)

from _shared import (  # noqa: E402
    add_output_dir_argument,
    linear_flat_kernel,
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
    all_slots = slots()
    candidate_basis: tuple[int, ...] = ()
    stages = []
    for degree in range(4, 10):
        stage_started = time.perf_counter()
        new_directions = tuple(
            1 << index
            for index, slot in enumerate(all_slots)
            if slot.target_degree == degree
        )
        input_basis = (*new_directions, *candidate_basis)
        row_templates = filtered_ideal_row_templates(
            ARROWS,
            MINIMAL_RELATION_LAYERS,
            all_slots,
            degree,
        )
        prepared = gf2_prepare_filtered_rank(
            row_templates,
            coordinate_blocks=tuple(
                _block_offsets(ARROWS, degree)[0].values()
            ),
        )
        expected_quotient_dimension = (
            2 + sum(sum(layer) for layer in LAYERS[:degree])
        )
        ambient = _block_offsets(ARROWS, degree)[1]
        expected_residual_rank = (
            2
            + sum(ARROWS)
            + ambient
            - expected_quotient_dimension
            - prepared.fixed_rank
        )
        transformed = transform_templates(
            prepared.variable_templates,
            input_basis,
        )
        kernel, stage = linear_flat_kernel(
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
                "prepared_variable_template_count": len(
                    prepared.variable_templates
                ),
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
    if stages[-1]["degree"] != 7:
        raise RuntimeError("the orbit-2 linear chart no longer stops at degree 7")
    output = {
        "schema": "p9666-orbit2-stagewise-linear-flat-v1",
        "source": source_block(),
        "completed_through_degree": 7,
        "last_linear_degree": 6,
        "degree6_parameter_dimension": len(candidate_basis),
        "degree6_candidate_basis": list(candidate_basis),
        "stages": stages,
        "seconds": time.perf_counter() - started,
    }
    path = write_json(
        args.output_dir,
        "stagewise_linear_flat.json",
        output,
    )
    print(path)


if __name__ == "__main__":
    main()
