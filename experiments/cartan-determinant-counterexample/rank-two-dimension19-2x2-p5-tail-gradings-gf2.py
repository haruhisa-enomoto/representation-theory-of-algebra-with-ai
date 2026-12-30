#!/usr/bin/env python3
"""Support-level grading triage for dimension-19 direct-(2,2) profile P5."""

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
    / "rank-two-dimension19-2x2-p5-homogeneous-gf2.json"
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


ARROWS = (2, 2)
ARROW_COUNT = 4


def arrow_count_vector(start: int, word: tuple[int, ...]) -> tuple[int, ...]:
    counts = [0] * ARROW_COUNT
    vertex = start
    for index in word:
        coordinate = index if vertex == 0 else 2 + index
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


def serialize_weight(weight):
    return list(weight) if weight is not None else None


def classify_orbit(profile_label, orbit_index, serialized, *, run_guards: bool):
    signature = tuple(
        (
            tuple(layer["h0_basis"]),
            tuple(layer["h1_basis"]),
        )
        for layer in serialized
    )
    # Add the first zero quotient layer so that all homogeneous relations
    # needed to truncate the algebra participate in the weight equations.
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

        pattern = []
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
                        pattern.append(tuple(sorted(support)))
        support_pattern = tuple(sorted(pattern))
        rref = equation_rref(support_pattern, ARROW_COUNT)
        weight = positive_integral_weight(rref, ARROW_COUNT)
        guard = (
            None
            if weight is not None or not run_guards
            else saorin_guard_sequence(
                support_pattern,
                ARROW_COUNT,
            )
        )
        category = (
            "positive_weight"
            if weight is not None
            else "saorin_guard_only"
            if guard is not None
            else "neither"
            if run_guards
            else "guard_unchecked"
        )
        categories[category] += 1
        rows.append(
            {
                "profile": profile_label,
                "graded_orbit_index": orbit_index,
                "tail_coordinate_count": len(tail_slots),
                "tail_bits": tail_bits,
                "category": category,
                "positive_integral_weight": serialize_weight(weight),
                "support_pattern": [
                    [list(vector) for vector in support] for support in support_pattern
                ],
            }
        )

    return {
        "profile": profile_label,
        "graded_orbit_index": orbit_index,
        "tail_coordinate_count": len(tail_slots),
        "tail_assignment_count": 1 << len(tail_slots),
        "category_counts": dict(sorted(categories.items())),
        "rows": rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", choices=("P5",), default="P5")
    parser.add_argument("--orbit", type=int)
    parser.add_argument("--skip-guards", action="store_true")
    args = parser.parse_args()
    started = time.monotonic()
    homogeneous = json.loads(
        HOMOGENEOUS_DATA.read_text(encoding="utf-8")
    )
    orbit_rows = []
    for profile in homogeneous["profiles"]:
        if args.profile is not None and profile["profile"] != args.profile:
            continue
        for orbit_index, serialized in enumerate(
            profile["orbit_representatives"],
            start=1,
        ):
            if args.orbit is not None and orbit_index != args.orbit:
                continue
            orbit_rows.append(
                classify_orbit(
                    profile["profile"],
                    orbit_index,
                    serialized,
                    run_guards=not args.skip_guards,
                )
            )
    rows = [row for orbit in orbit_rows for row in orbit["rows"]]
    profile_counts = {}
    selected_labels = ("P5",)
    for label in selected_labels:
        selected = [row for row in rows if row["profile"] == label]
        profile_counts[label] = {
            "assignment_count": len(selected),
            "category_counts": dict(
                sorted(Counter(row["category"] for row in selected).items())
            ),
        }
    if args.orbit is None:
        assert profile_counts["P5"]["assignment_count"] == 78
    print(
        json.dumps(
            {
                "run": {
                    "date": datetime.now().astimezone().isoformat(),
                    "command": (
                        "uv run python experiments/"
                        "cartan-determinant-counterexample/"
                        "rank-two-dimension19-2x2-p5-tail-gradings-gf2.py "
                        "> data/cartan-determinant-counterexample/"
                        "rank-two-dimension19-2x2-p5-tail-gradings-gf2.json"
                    ),
                    "python": platform.python_version(),
                    "homogeneous_input": str(HOMOGENEOUS_DATA.relative_to(ROOT)),
                },
                "field": "GF(2)",
                "direct_arrows": list(ARROWS),
                "profiles": list(selected_labels),
                "graded_orbit_filter": args.orbit,
                "guards_run": not args.skip_guards,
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
