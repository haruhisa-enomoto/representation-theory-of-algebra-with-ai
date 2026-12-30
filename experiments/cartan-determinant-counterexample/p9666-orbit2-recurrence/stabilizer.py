#!/usr/bin/env python3
"""Recover the exact homogeneous stabilizer of P9666 orbit 2."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys
import time


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two.flag_orbits import (  # noqa: E402
    GF2BipartiteFlagOrbit,
    _compact_generators,
    gf2_bipartite_arrow_change_order,
    gf2_generated_bipartite_group_elements,
    gf2_initial_bipartite_flag_orbit,
    gf2_transform_bipartite_layer,
)

from _shared import add_output_dir_argument, write_json  # noqa: E402
from fixture import (  # noqa: E402
    ARROWS,
    RAW_WEIGHT,
    SIGNATURE,
    STABILIZER_GENERATORS,
    STABILIZER_ORDER,
    source_block,
)


def preserves_mx1(element) -> bool:
    """Test ell(x0)=0, ell(x1)=1 for a column-encoded arrow change."""

    x_block = element[0]
    return not (x_block[0] & 2) and bool(x_block[1] & 2)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    add_output_dir_argument(parser)
    args = parser.parse_args()
    started = time.perf_counter()
    initial = gf2_initial_bipartite_flag_orbit(ARROWS)
    group = gf2_generated_bipartite_group_elements(
        initial.stabilizer_generators,
        ARROWS,
    )
    group_order = gf2_bipartite_arrow_change_order(ARROWS)
    if len(group) != group_order:
        raise RuntimeError("the exhaustive arrow-change group is incomplete")
    candidates = tuple(group)
    stage_counts = []
    for degree, layer in enumerate(SIGNATURE[1:], start=2):
        candidates = tuple(
            element
            for element in candidates
            if gf2_transform_bipartite_layer(
                layer,
                element,
                degree,
            )
            == layer
        )
        stage_counts.append(
            {
                "degree": degree,
                "stabilizer_candidate_count": len(candidates),
            }
        )
    stabilizer_order = len(candidates)
    generators = _compact_generators(
        candidates,
        ARROWS,
        stabilizer_order,
    )
    orbit = GF2BipartiteFlagOrbit(
        signature=SIGNATURE,
        raw_weight=group_order // stabilizer_order,
        stabilizer_order=stabilizer_order,
        stabilizer_generators=generators,
    )
    module_preserving = tuple(
        element for element in candidates if preserves_mx1(element)
    )
    expected_generators = tuple(STABILIZER_GENERATORS)
    if (
        orbit.raw_weight != RAW_WEIGHT
        or stabilizer_order != STABILIZER_ORDER
        or tuple(generators) != expected_generators
        or len(module_preserving) != stabilizer_order
    ):
        raise RuntimeError("the orbit-2 homogeneous stabilizer changed")
    output = {
        "schema": "p9666-orbit2-homogeneous-stabilizer-v1",
        "source": source_block(),
        "group_order": group_order,
        "raw_weight": orbit.raw_weight,
        "stabilizer_order": stabilizer_order,
        "stabilizer_generator_count": len(generators),
        "stabilizer_generators": [
            [list(block) for block in generator]
            for generator in generators
        ],
        "coordinate_module": "M_x1",
        "coordinate_module_definition": {
            "dimension_vector": [1, 1],
            "x0": 0,
            "x1": 1,
            "y0": 0,
            "y1": 0,
            "y2": 0,
            "y3": 0,
        },
        "coordinate_module_preserving_order": len(module_preserving),
        "all_stabilizer_elements_preserve_coordinate_module": True,
        "stage_counts": stage_counts,
        "seconds": time.perf_counter() - started,
    }
    path = write_json(args.output_dir, "stabilizer.json", output)
    print(path)


if __name__ == "__main__":
    main()
