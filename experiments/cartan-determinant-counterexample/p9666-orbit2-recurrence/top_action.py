#!/usr/bin/env python3
"""Certify degree-seven arrow lifts on the four degree-eight tail bits."""

from __future__ import annotations

import argparse
from collections import Counter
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
from lib.cartan_rank_two.filtered_tail_rank import (  # noqa: E402
    _reduced_binary_span,
)
from lib.cartan_rank_two.flags import (  # noqa: E402
    bipartite_words,
    gf2_primal_representatives_dual_to,
)

from _shared import add_output_dir_argument, write_json  # noqa: E402
from fixture import (  # noqa: E402
    ARROWS,
    MINIMAL_RELATION_LAYERS,
    SIGNATURE,
    source_block,
    slots,
)


def linear_complement(
    subspace: tuple[int, ...],
    ambient_dimension: int,
) -> tuple[int, ...]:
    basis = _reduced_binary_span(subspace)
    complement = []
    for coordinate in range(ambient_dimension):
        candidate = 1 << coordinate
        enlarged = _reduced_binary_span((*basis, candidate))
        if len(enlarged) > len(basis):
            complement.append(candidate)
            basis = enlarged
    return tuple(complement)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    add_output_dir_argument(parser)
    args = parser.parse_args()
    started = time.perf_counter()
    all_slots = slots()
    degree8_slots = tuple(
        index
        for index, slot in enumerate(all_slots)
        if slot.target_degree == 8
    )
    tails = tuple(
        sum(
            ((state >> local) & 1) << slot
            for local, slot in enumerate(degree8_slots)
        )
        for state in range(1 << len(degree8_slots))
    )
    state_of_tail = {tail: state for state, tail in enumerate(tails)}
    space = filtered_ideal_class_space(
        ARROWS,
        MINIMAL_RELATION_LAYERS,
        all_slots,
        tails,
        max_degree=8,
        expected_quotient_dimension=36,
    )
    if space.class_count != len(tails) or any(
        len(group) != 1 for group in space.equality_classes
    ):
        raise RuntimeError("the degree-eight top fiber is not injective")

    rows = []
    generators = []
    for start in (0, 1):
        representatives = gf2_primal_representatives_dual_to(
            SIGNATURE[6][start],
            len(bipartite_words(ARROWS, start, 7)),
        )
        for arrow_index in range(ARROWS[start]):
            for quotient_index, lift_bits in enumerate(representatives):
                name = (
                    f"d7-s{start}-a{arrow_index}-q{quotient_index}"
                )
                arrow_images = _elementary_lift_arrow_images(
                    ARROWS,
                    start=start,
                    arrow_index=arrow_index,
                    degree=7,
                    lift_bits=lift_bits,
                )
                permutation = filtered_ideal_permutation(
                    space,
                    arrow_images,
                )
                state_permutation = tuple(
                    state_of_tail[space.equality_classes[target][0]]
                    for target in permutation
                )
                translation = state_permutation[0]
                if any(
                    target != source ^ translation
                    for source, target in enumerate(state_permutation)
                ):
                    raise RuntimeError(f"{name} is not a translation")
                rows.append(
                    {
                        "name": name,
                        "translation": translation,
                        "translation_support": [
                            index
                            for index in range(len(degree8_slots))
                            if translation >> index & 1
                        ],
                    }
                )
                generators.append(arrow_images)
    components = filtered_ideal_action_components(space, generators)
    translation_basis = _reduced_binary_span(
        row["translation"] for row in rows
    )
    complement = linear_complement(
        translation_basis,
        len(degree8_slots),
    )
    output = {
        "schema": "p9666-orbit2-degree8-d7-arrow-action-v1",
        "source": source_block(),
        "scope": {
            "field": "GF(2)",
            "lower_tail": 0,
            "degree8_tail_slot_indices": list(degree8_slots),
            "fiber_size": len(tails),
            "quotient_dimension": 36,
        },
        "ideal_class_count": space.class_count,
        "all_ideal_classes_are_singletons": True,
        "generator_count": len(rows),
        "generators": rows,
        "translations": [row["translation"] for row in rows],
        "translation_rank": len(translation_basis),
        "translation_basis": list(translation_basis),
        "complement_dimension": len(complement),
        "complement_basis": list(complement),
        "orbit_count": len(components),
        "orbit_size_distribution": {
            str(size): count
            for size, count in sorted(
                Counter(len(component) for component in components).items()
            )
        },
        "lower_tail_independence": {
            "arrow_lift_degree": 7,
            "path_degree_increase": 6,
            "degree8_tail_terms_start_in_degree": 8,
            "lower_tail_target_degrees": [4, 6, 7],
            "loewy_cutoff_degree": 9,
            "conclusion": (
                "Substituting a degree-seven arrow correction into any lower "
                "tail term lands above the degree-eight truncation, so these "
                "translations are uniform over the lower flat chart."
            ),
        },
        "seconds": time.perf_counter() - started,
    }
    path = write_json(args.output_dir, "top_action.json", output)
    print(path)


if __name__ == "__main__":
    main()
