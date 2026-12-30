#!/usr/bin/env python3
"""Certify degree-seven arrow lifts on the four P9666 degree-eight tail bits."""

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
    _elementary_lift_arrow_images,
    filtered_ideal_action_components,
    filtered_ideal_class_space,
    filtered_ideal_permutation,
)
from lib.cartan_rank_two.flags import (  # noqa: E402
    bipartite_words,
    gf2_primal_representatives_dual_to,
)


HERE = Path(__file__).resolve().parent
CORRECTION = (
    ROOT / "experiments/cartan-determinant-counterexample/"
    "verify-p9666-filtered-minimality-correction.py"
)
SIGNATURE_SOURCE = HERE / "fixture.py"
OUTPUT_DIR = (
    ROOT / "data/cartan-determinant-counterexample/p9666-first-orbit-recurrence"
)


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    started = time.perf_counter()
    correction = _load("p9666_d7_correction", CORRECTION)
    source = _load("p9666_d7_signature", SIGNATURE_SOURCE)
    slots = correction._slots()
    degree8_slots = tuple(
        index for index, slot in enumerate(slots) if slot.target_degree == 8
    )
    if len(degree8_slots) != 4:
        raise RuntimeError("the degree-eight tail fiber changed")
    tails = tuple(
        sum(((state >> local) & 1) << slot for local, slot in enumerate(degree8_slots))
        for state in range(16)
    )
    state_of_tail = {tail: state for state, tail in enumerate(tails)}
    space = filtered_ideal_class_space(
        correction.ARROWS,
        correction.MINIMAL_RELATION_LAYERS,
        slots,
        tails,
        max_degree=8,
        expected_quotient_dimension=36,
    )
    if space.class_count != 16 or any(
        len(group) != 1 for group in space.equality_classes
    ):
        raise RuntimeError("the four-bit degree-eight fiber is not injective")

    generators = []
    rows = []
    for start in (0, 1):
        representatives = gf2_primal_representatives_dual_to(
            source.SIGNATURE[6][start],
            len(bipartite_words(correction.ARROWS, start, 7)),
        )
        for arrow_index in range(correction.ARROWS[start]):
            for quotient_index, lift_bits in enumerate(representatives):
                name = f"d7-s{start}-a{arrow_index}-q{quotient_index}"
                images = _elementary_lift_arrow_images(
                    correction.ARROWS,
                    start=start,
                    arrow_index=arrow_index,
                    degree=7,
                    lift_bits=lift_bits,
                )
                permutation = filtered_ideal_permutation(space, images)
                state_permutation = tuple(
                    state_of_tail[space.equality_classes[target][0]]
                    for target in permutation
                )
                translation = state_permutation[0]
                is_translation = all(
                    target == source_state ^ translation
                    for source_state, target in enumerate(state_permutation)
                )
                if not is_translation:
                    raise RuntimeError(f"{name} is not a fiber translation")
                rows.append(
                    {
                        "name": name,
                        "translation": translation,
                        "translation_support": [
                            index for index in range(4) if translation >> index & 1
                        ],
                    }
                )
                generators.append(images)

    components = filtered_ideal_action_components(space, generators)
    translations = tuple(row["translation"] for row in rows)
    pivots = {}
    for value in translations:
        while value:
            pivot = value.bit_length() - 1
            if pivot in pivots:
                value ^= pivots[pivot]
            else:
                pivots[pivot] = value
                break
    output = {
        "schema": "p9666-degree8-d7-arrow-lift-fiber-v1",
        "scope": {
            "field": "GF(2)",
            "max_degree": 8,
            "lower_tail": 0,
            "degree8_tail_slot_indices": list(degree8_slots),
            "fiber_size": len(tails),
            "quotient_dimension": 36,
        },
        "ideal_class_count": space.class_count,
        "generator_count": len(rows),
        "generators": rows,
        "translation_rank": len(pivots),
        "orbit_count": len(components),
        "orbit_size_distribution": {
            str(size): count
            for size, count in sorted(
                Counter(len(component) for component in components).items()
            )
        },
        "uniformity_reason": (
            "A degree-seven arrow correction first changes a quadratic "
            "relation in degree eight. Replacing an arrow in any tail term "
            "of degree at least four, or in a relation of degree at least "
            "three, lands above the degree-eight truncation. Hence the "
            "four-bit translation is independent of every lower tail."
        ),
        "seconds": time.perf_counter() - started,
    }
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIR / "degree8_d7_lift_fiber.json"
    path.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
