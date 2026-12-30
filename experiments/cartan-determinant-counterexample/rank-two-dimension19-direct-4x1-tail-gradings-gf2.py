#!/usr/bin/env python3
"""Exact support-level grading triage for P12/P13 projected tail boxes."""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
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


ARROWS = (4, 1)
ARROW_COUNT = sum(ARROWS)
def arrow_count_vector(start: int, word: tuple[int, ...]) -> tuple[int, ...]:
    counts = [0] * ARROW_COUNT
    vertex = start
    for index in word:
        coordinate = index if vertex == 0 else ARROWS[0] + index
        counts[coordinate] += 1
        vertex = 1 - vertex
    return tuple(counts)


def relation_support(start: int, degree: int, bits: int):
    return tuple(
        sorted(
            arrow_count_vector(start, word)
            for index, word in enumerate(bipartite_words(ARROWS, start, degree))
            if bits >> index & 1
        )
    )


def classify_orbit(profile_index, orbit_index, serialized):
    signature = tuple(
        (
            tuple(layer["h0_basis"]),
            tuple(layer["h1_basis"]),
        )
        for layer in serialized
    )
    signature = (*signature, ((), ()))
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    tail_slots = []
    for degree in range(2, len(signature) + 1):
        for start in (0, 1):
            for relation_index, _relation in enumerate(minimal[degree - 1][start]):
                for target_degree in range(degree + 2, len(signature) + 1, 2):
                    target_basis = gf2_primal_representatives_dual_to(
                        signature[target_degree - 1][start],
                        len(bipartite_words(ARROWS, start, target_degree)),
                    )
                    for target in target_basis:
                        tail_slots.append(
                            (
                                degree,
                                start,
                                relation_index,
                                target_degree,
                                target,
                            )
                        )

    rows = []
    categories = Counter()
    for tail_bits in range(1 << len(tail_slots)):
        additions = {}
        for slot_index, slot in enumerate(tail_slots):
            if tail_bits >> slot_index & 1:
                additions.setdefault(slot[:3], []).append((slot[3], slot[4]))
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
        support_pattern = tuple(sorted(support_pattern))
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
        categories[category] += 1
        rows.append(
            {
                "profile_index": profile_index,
                "graded_orbit_index": orbit_index,
                "tail_coordinate_count": len(tail_slots),
                "tail_bits": tail_bits,
                "category": category,
                "positive_integral_weight": (
                    list(weight) if weight is not None else None
                ),
                "support_pattern": [
                    [list(vector) for vector in support]
                    for support in support_pattern
                ],
            }
        )
    return {
        "profile_index": profile_index,
        "graded_orbit_index": orbit_index,
        "tail_coordinate_count": len(tail_slots),
        "tail_assignment_count": 1 << len(tail_slots),
        "category_counts": dict(sorted(categories.items())),
        "rows": rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--orbits-12", required=True, type=Path)
    parser.add_argument("--orbits-13", required=True, type=Path)
    args = parser.parse_args()
    profile_files = {
        12: args.orbits_12,
        13: args.orbits_13,
    }
    started = time.monotonic()
    orbit_rows = []
    for profile_index, filename in profile_files.items():
        source = json.loads(filename.read_text(encoding="utf-8"))
        for orbit_index, serialized in enumerate(
            source["orbit_representatives"],
            start=1,
        ):
            orbit_rows.append(
                classify_orbit(profile_index, orbit_index, serialized)
            )
    rows = [row for orbit in orbit_rows for row in orbit["rows"]]
    profile_counts = {}
    for profile_index in profile_files:
        selected = [row for row in rows if row["profile_index"] == profile_index]
        profile_counts[str(profile_index)] = {
            "assignment_count": len(selected),
            "category_counts": dict(
                sorted(Counter(row["category"] for row in selected).items())
            ),
        }
    assert {
        profile_index: row["assignment_count"]
        for profile_index, row in profile_counts.items()
    } == {"12": 3200, "13": 696}
    print(
        json.dumps(
            {
                "field": "GF(2)",
                "direct_arrows": list(ARROWS),
                "profile_indices": list(profile_files),
                "profile_counts": profile_counts,
                "orbit_summaries": [
                    {key: value for key, value in orbit.items() if key != "rows"}
                    for orbit in orbit_rows
                ],
                "rows": rows,
                "elapsed_seconds": time.monotonic() - started,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
