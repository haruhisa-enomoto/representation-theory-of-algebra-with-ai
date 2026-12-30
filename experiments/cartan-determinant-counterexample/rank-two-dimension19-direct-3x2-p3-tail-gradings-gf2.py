#!/usr/bin/env python3
"""Exact positive-weight and Saorin-guard screen for P3 tails over GF(2)."""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from functools import lru_cache
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    equation_rref,
    gf2_minimal_bipartite_relation_layers,
    gf2_primal_representatives_dual_to,
    positive_integral_weight,
    saorin_guard_sequence,
)


ARROWS = (3, 2)
ARROW_COUNT = sum(ARROWS)
PROFILE_INDEX = 3


def arrow_count_vector(start: int, word: tuple[int, ...]) -> tuple[int, ...]:
    counts = [0] * ARROW_COUNT
    vertex = start
    for index in word:
        coordinate = index if vertex == 0 else ARROWS[0] + index
        counts[coordinate] += 1
        vertex = 1 - vertex
    return tuple(counts)


@lru_cache(maxsize=None)
def relation_support(start: int, degree: int, bits: int) -> tuple:
    return tuple(
        sorted(
            arrow_count_vector(start, word)
            for index, word in enumerate(bipartite_words(ARROWS, start, degree))
            if bits >> index & 1
        )
    )


def tail_slots(signature: tuple, minimal: tuple) -> tuple[dict, ...]:
    slots = []
    for start in (0, 1):
        target_basis = gf2_primal_representatives_dual_to(
            signature[3][start],
            len(bipartite_words(ARROWS, start, 4)),
        )
        for relation_index, _relation in enumerate(minimal[1][start]):
            for target_index, target in enumerate(target_basis):
                slots.append(
                    {
                        "degree": 2,
                        "start": start,
                        "relation_index": relation_index,
                        "target_degree": 4,
                        "target_index": target_index,
                        "target_representative": target,
                    }
                )
    if len(slots) != 12:
        raise RuntimeError("P3 must have twelve quadratic-to-quartic slots")
    return tuple(slots)


@lru_cache(maxsize=None)
def classify_support(
    support_pattern: tuple,
) -> tuple[str, tuple[int, ...] | None]:
    rref = equation_rref(support_pattern, ARROW_COUNT)
    weight = positive_integral_weight(rref, ARROW_COUNT)
    guard = (
        None
        if weight is not None
        else saorin_guard_sequence(support_pattern, ARROW_COUNT)
    )
    category = (
        "positive_weight"
        if weight is not None
        else "saorin_guard_only"
        if guard is not None
        else "neither"
    )
    return category, weight


def classify_orbit(orbit_index: int, serialized: list[dict]) -> dict[str, object]:
    signature = tuple(
        (
            tuple(layer["h0_basis"]),
            tuple(layer["h1_basis"]),
        )
        for layer in serialized
    )
    if len(signature) != 4:
        raise ValueError("P3 must have four nonzero homogeneous layers")
    signature = (*signature, ((), ()))
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    slots = tail_slots(signature, minimal)
    rows = []
    categories = Counter()
    for tail_bits in range(1 << len(slots)):
        additions: dict[tuple[int, int, int], list[tuple[int, int]]] = {}
        for slot_index, slot in enumerate(slots):
            if tail_bits >> slot_index & 1:
                key = (
                    slot["degree"],
                    slot["start"],
                    slot["relation_index"],
                )
                additions.setdefault(key, []).append(
                    (
                        slot["target_degree"],
                        slot["target_representative"],
                    )
                )
        support_pattern = []
        for degree in range(2, len(signature) + 1):
            for start in (0, 1):
                for relation_index, leading_bits in enumerate(
                    minimal[degree - 1][start]
                ):
                    support = list(relation_support(start, degree, leading_bits))
                    for target_degree, target_bits in additions.get(
                        (degree, start, relation_index),
                        (),
                    ):
                        support.extend(
                            relation_support(start, target_degree, target_bits)
                        )
                    if len(support) >= 2:
                        support_pattern.append(tuple(sorted(support)))
        canonical_support = tuple(sorted(support_pattern))
        category, weight = classify_support(canonical_support)
        categories[category] += 1
        rows.append(
            {
                "tail_bits": tail_bits,
                "category": category,
                "positive_integral_weight": (
                    list(weight) if weight is not None else None
                ),
            }
        )
    return {
        "profile_index": PROFILE_INDEX,
        "graded_orbit_index": orbit_index,
        "tail_coordinate_count": len(slots),
        "tail_assignment_count": len(rows),
        "category_counts": dict(sorted(categories.items())),
        "assignments": rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--orbits", required=True, type=Path)
    parser.add_argument("--limit-orbits", type=int)
    args = parser.parse_args()
    started = time.monotonic()
    source = json.loads(args.orbits.read_text(encoding="utf-8"))
    profile = source["profiles"][0]
    if profile["profile_index"] != PROFILE_INDEX:
        raise ValueError("orbit input is not direct-(3,2) P3")
    representatives = profile["terminal_orbit_representatives"]
    if args.limit_orbits is not None:
        if not 1 <= args.limit_orbits <= len(representatives):
            raise ValueError("--limit-orbits lies outside the orbit list")
        representatives = representatives[: args.limit_orbits]
    orbit_rows = [
        classify_orbit(orbit_index, orbit["signature"])
        for orbit_index, orbit in enumerate(representatives, start=1)
    ]
    categories = sum(
        (Counter(row["category_counts"]) for row in orbit_rows),
        Counter(),
    )
    print(
        json.dumps(
            {
                "field": "GF(2)",
                "direct_arrows": list(ARROWS),
                "profile_index": PROFILE_INDEX,
                "graded_orbit_count": len(orbit_rows),
                "complete_four_orbit_scope": len(orbit_rows) == 4,
                "tail_assignment_count": sum(
                    row["tail_assignment_count"] for row in orbit_rows
                ),
                "category_counts": dict(sorted(categories.items())),
                "orbit_summaries": [
                    {
                        key: value
                        for key, value in row.items()
                        if key != "assignments"
                    }
                    for row in orbit_rows
                ],
                "orbits": orbit_rows,
                "classification_cache": {
                    "support_patterns": classify_support.cache_info().currsize,
                    "relation_supports": relation_support.cache_info().currsize,
                },
                "elapsed_seconds": time.monotonic() - started,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
