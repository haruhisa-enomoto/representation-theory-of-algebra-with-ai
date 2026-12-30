"""Recover the exact homogeneous stabilizer of P9666 orbit 69."""

from __future__ import annotations

import json
from pathlib import Path
import time

from lib.cartan_rank_two.flag_orbits import (
    GF2BipartiteFlagOrbit,
    _compact_generators,
    gf2_bipartite_arrow_change_order,
    gf2_generated_bipartite_group_elements,
    gf2_initial_bipartite_flag_orbit,
    gf2_transform_bipartite_layer,
)

from fixture import ARROWS, SIGNATURE


ROOT = Path(__file__).resolve().parents[3]
OUTPUT_DIR = (
    ROOT / "data/cartan-determinant-counterexample/p9666-orbit69-recurrence"
)
OUTPUT = OUTPUT_DIR / "stabilizer.json"


def _preserves_mx1(element) -> bool:
    """Test ell(x0)=0, ell(x1)=1 under a column-encoded arrow change."""

    x_block = element[0]
    return not (x_block[0] & 2) and bool(x_block[1] & 2)


def main() -> None:
    started = time.perf_counter()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    initial = gf2_initial_bipartite_flag_orbit(ARROWS)
    group = gf2_generated_bipartite_group_elements(
        initial.stabilizer_generators,
        ARROWS,
    )
    group_order = gf2_bipartite_arrow_change_order(ARROWS)
    if len(group) != group_order:
        raise RuntimeError("the generated arrow-change group is incomplete")
    candidates = tuple(group)
    stage_counts = []
    for degree, layer in enumerate(SIGNATURE[1:], start=2):
        candidates = tuple(
            element
            for element in candidates
            if gf2_transform_bipartite_layer(layer, element, degree) == layer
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
        element for element in candidates if _preserves_mx1(element)
    )
    if len(module_preserving) != stabilizer_order:
        raise RuntimeError("the full homogeneous stabilizer moves M_x1")
    output = {
        "schema": "p9666-orbit69-homogeneous-stabilizer-v1",
        "orbit": 69,
        "group_order": group_order,
        "raw_weight": orbit.raw_weight,
        "stabilizer_order": stabilizer_order,
        "stabilizer_generator_count": len(generators),
        "stabilizer_generators": [
            [list(block) for block in generator] for generator in generators
        ],
        "coordinate_module": "M_x1",
        "coordinate_module_preserving_order": len(module_preserving),
        "all_stabilizer_elements_preserve_coordinate_module": True,
        "stage_counts": stage_counts,
        "seconds": time.perf_counter() - started,
    }
    OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
