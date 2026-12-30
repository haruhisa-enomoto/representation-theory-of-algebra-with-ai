#!/usr/bin/env python3
"""Close the complete Claim-171 D25 P2 filtered stratum over GF(2)."""

from __future__ import annotations

import collections
import itertools
import json
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two.d24_multitail import (  # noqa: E402
    MultiTailSlot,
    row_templates,
    truncated_dimension,
)
from lib.cartan_rank_two.d25_filtered_cover import (  # noqa: E402
    P2_PROFILE,
    run_profile,
)


def argument_path(flag: str) -> Path | None:
    try:
        index = sys.argv.index(flag)
    except ValueError:
        return None
    try:
        return Path(sys.argv[index + 1])
    except IndexError as error:
        raise ValueError(f"{flag} requires a path") from error


def load_profile(cost_path: Path):
    cost = json.loads(cost_path.read_text())
    try:
        return next(
            row
            for row in cost["profiles"]
            if row["label"] == P2_PROFILE.label
        )
    except StopIteration as error:
        raise RuntimeError("cost artifact does not contain P2") from error


def extension_masks(indices):
    return tuple(
        sum(
            ((choice >> position) & 1) << slot_index
            for position, slot_index in enumerate(indices)
        )
        for choice in range(1 << len(indices))
    )


def staged_terminal_flat(profile):
    source_orbit = profile["orbits"][0]
    minimal = tuple(
        (tuple(row[0]), tuple(row[1]))
        for row in source_orbit["minimal_relation_layers"]
    )
    slots = tuple(
        MultiTailSlot(**row)
        for row in source_orbit["full_multi_jump"]["tail_slots"]
    )
    if len(slots) != P2_PROFILE.tail_bits:
        raise RuntimeError("P2 complete tail cover changed")

    candidates = (0,)
    stages = []
    for degree in range(4, P2_PROFILE.radical_zero_degree + 1):
        started = time.perf_counter()
        indices = tuple(
            index
            for index, slot in enumerate(slots)
            if slot.target_degree == degree
        )
        masks = extension_masks(indices)
        templates = row_templates(minimal, slots, degree)
        expected = 2 + sum(
            sum(layer)
            for layer in P2_PROFILE.layers[
                : min(degree, len(P2_PROFILE.layers))
            ]
        )
        distribution = collections.Counter()
        survivors = []
        for base, mask in itertools.product(candidates, masks):
            tail = base | mask
            dimension = truncated_dimension(
                templates,
                tail,
                degree,
            )
            distribution[dimension] += 1
            if dimension == expected:
                survivors.append(tail)
            elif dimension > expected:
                raise RuntimeError(
                    "a filtered quotient exceeded its homogeneous prefix"
                )
        stages.append(
            {
                "degree": degree,
                "new_tail_slot_indices": list(indices),
                "new_tail_bit_count": len(indices),
                "input_branch_count": len(candidates) * len(masks),
                "expected_prefix_dimension": expected,
                "truncated_dimension_distribution": {
                    str(key): value
                    for key, value in sorted(distribution.items())
                },
                "survivor_count": len(survivors),
                "ideal_row_template_count": len(templates),
                "seconds": time.perf_counter() - started,
            }
        )
        candidates = tuple(survivors)
    if len(candidates) != 256:
        raise RuntimeError(
            f"P2 terminal-flat count changed: {len(candidates)}"
        )
    evidence = {
        "raw_tail_assignments": P2_PROFILE.raw_tails,
        "terminal_flat_tails": list(candidates),
        "stages": stages,
    }
    return candidates, evidence


def main() -> None:
    cost_path = argument_path("--cost")
    if cost_path is None:
        raise ValueError("--cost is required")
    terminal_tails, staged_validity = staged_terminal_flat(
        load_profile(cost_path)
    )
    run_profile(
        P2_PROFILE,
        terminal_tails=terminal_tails,
        staged_validity=staged_validity,
    )


if __name__ == "__main__":
    main()
