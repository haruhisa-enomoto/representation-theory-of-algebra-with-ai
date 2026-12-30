#!/usr/bin/env python3
"""Grading/guard triage for six dimension-19 direct-(3,1) profiles."""

from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from collections import Counter
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HOMOGENEOUS_DATA = (
    ROOT
    / "data"
    / "cartan-determinant-counterexample"
    / "rank-two-dimension19-3x1-homogeneous-gf2.json"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    equation_rref,
    gf2_minimal_bipartite_relation_layers,
    gf2_primal_representatives_dual_to,
    positive_integral_weight,
    saorin_guard_sequence,
)


ARROWS = (3, 1)
ARROW_COUNT = sum(ARROWS)
MAX_PROJECTED_ASSIGNMENTS = 256


def arrow_count_vector(start: int, word: tuple[int, ...]) -> tuple[int, ...]:
    counts = [0] * ARROW_COUNT
    vertex = start
    for index in word:
        coordinate = index if vertex == 0 else ARROWS[0] + index
        counts[coordinate] += 1
        vertex = 1 - vertex
    return tuple(counts)


def relation_support(
    start: int,
    degree: int,
    bits: int,
) -> tuple[tuple[int, ...], ...]:
    return tuple(
        sorted(
            arrow_count_vector(start, word)
            for index, word in enumerate(bipartite_words(ARROWS, start, degree))
            if bits >> index & 1
        )
    )


def classify_orbit(profile_index, orbit):
    signature = tuple(
        (
            tuple(layer["h0_basis"]),
            tuple(layer["h1_basis"]),
        )
        for layer in orbit["signature"]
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
    assert len(tail_slots) == orbit["tail_coordinate_count"]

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
                "graded_orbit_index": orbit["graded_orbit_index"],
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
        "graded_orbit_index": orbit["graded_orbit_index"],
        "tail_coordinate_count": len(tail_slots),
        "tail_assignment_count": 1 << len(tail_slots),
        "category_counts": dict(sorted(categories.items())),
        "rows": rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--profiles",
        default="9,10,11,13,17,22",
        help="comma-separated profile indices",
    )
    args = parser.parse_args()
    started = time.monotonic()
    homogeneous = json.loads(
        HOMOGENEOUS_DATA.read_text(encoding="utf-8")
    )
    explicit = (
        None
        if args.profiles is None
        else {int(value) for value in args.profiles.split(",")}
    )
    selected_profiles = tuple(
        profile
        for profile in homogeneous["profiles"]
        if profile["realized_over_gf2"]
        and (
            (
                explicit is None
                and profile[
                    "projected_tail_assignment_count_before_filtered_gauge"
                ]
                <= MAX_PROJECTED_ASSIGNMENTS
            )
            or (explicit is not None and profile["profile_index"] in explicit)
        )
    )
    if explicit is None:
        assert {profile["profile_index"] for profile in selected_profiles} == {
            1,
            3,
            7,
            11,
            12,
            13,
            18,
        }
    elif {profile["profile_index"] for profile in selected_profiles} != explicit:
        raise ValueError("selection includes an empty or unknown profile")
    orbit_rows = [
        classify_orbit(profile["profile_index"], orbit)
        for profile in selected_profiles
        for orbit in profile["orbit_representatives"]
    ]
    rows = [row for orbit in orbit_rows for row in orbit["rows"]]
    profile_counts = {}
    for profile in selected_profiles:
        profile_index = profile["profile_index"]
        selected = [row for row in rows if row["profile_index"] == profile_index]
        profile_counts[str(profile_index)] = {
            "assignment_count": len(selected),
            "category_counts": dict(
                sorted(Counter(row["category"] for row in selected).items())
            ),
        }
        assert len(selected) == profile[
            "projected_tail_assignment_count_before_filtered_gauge"
        ]
    print(
        json.dumps(
            {
                "run": {
                    "date": datetime.now().astimezone().isoformat(),
                    "command": (
                        "uv run python experiments/"
                        "cartan-determinant-counterexample/"
                        "rank-two-dimension19-3x1-six-profile-gradings-gf2.py "
                        "> data/cartan-determinant-counterexample/"
                        "rank-two-dimension19-3x1-six-profile-gradings-gf2.json"
                    ),
                    "python": platform.python_version(),
                    "homogeneous_input": str(HOMOGENEOUS_DATA.relative_to(ROOT)),
                },
                "field": "GF(2)",
                "direct_arrows": list(ARROWS),
                "selection_rule": (
                    "explicit profile indices"
                    if explicit is not None
                    else (
                        "realized profiles with at most "
                        f"{MAX_PROJECTED_ASSIGNMENTS} projected tail assignments"
                    )
                ),
                "selected_profile_indices": [
                    profile["profile_index"] for profile in selected_profiles
                ],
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
