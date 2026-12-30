#!/usr/bin/env python3
"""Filtered-arrow gauge for five short direct-(3,1) cells over GF(2)."""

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
DATA = ROOT / "data" / "cartan-determinant-counterexample"
HOMOGENEOUS_DATA = DATA / "rank-two-dimension19-3x1-homogeneous-gf2.json"
GRADINGS_DATA = DATA / "rank-two-dimension19-3x1-six-profile-gradings-gf2.json"
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_canonical_basis,
    gf2_minimal_bipartite_relation_layers,
    gf2_primal_representatives_dual_to,
    gf2_span,
)


ARROWS = (3, 1)
DEFAULT_PROFILE_INDICES = (9, 11, 13, 17, 22)


def dot(left: int, right: int) -> int:
    return (left & right).bit_count() & 1


def substitute_arrow(
    relation: int,
    *,
    relation_start: int,
    relation_degree: int,
    arrow_start: int,
    arrow_index: int,
    lift: int,
    lift_degree: int,
) -> int:
    old_words = bipartite_words(ARROWS, relation_start, relation_degree)
    lift_words = bipartite_words(ARROWS, arrow_start, lift_degree)
    target_degree = relation_degree + lift_degree - 1
    target_words = bipartite_words(ARROWS, relation_start, target_degree)
    target_index = {word: index for index, word in enumerate(target_words)}
    answer = 0
    for relation_word_index, word in enumerate(old_words):
        if not relation >> relation_word_index & 1:
            continue
        vertex = relation_start
        for position, local_arrow in enumerate(word):
            if vertex == arrow_start and local_arrow == arrow_index:
                for lift_word_index, lift_word in enumerate(lift_words):
                    if lift >> lift_word_index & 1:
                        changed = (
                            word[:position] + lift_word + word[position + 1 :]
                        )
                        answer ^= 1 << target_index[changed]
            vertex = 1 - vertex
    return answer


def tail_slots(signature, minimal):
    slots = []
    for degree in range(2, len(signature) + 1):
        for start in (0, 1):
            for relation_index, relation in enumerate(minimal[degree - 1][start]):
                for target_degree in range(degree + 2, len(signature) + 1, 2):
                    dual = signature[target_degree - 1][start]
                    primal = gf2_primal_representatives_dual_to(
                        dual,
                        len(bipartite_words(ARROWS, start, target_degree)),
                    )
                    assert all(
                        dot(covector, representative) == (i == j)
                        for i, covector in enumerate(dual)
                        for j, representative in enumerate(primal)
                    )
                    for target_index, representative in enumerate(primal):
                        slots.append(
                            {
                                "degree": degree,
                                "start": start,
                                "relation_index": relation_index,
                                "relation": relation,
                                "target_degree": target_degree,
                                "target_index": target_index,
                                "target_representative": representative,
                            }
                        )
    return slots


def gauge_for_orbit(profile_index, orbit, grading_rows):
    signature = tuple(
        (
            tuple(layer["h0_basis"]),
            tuple(layer["h1_basis"]),
        )
        for layer in orbit["signature"]
    )
    assert len(signature) <= 5
    signature = (*signature, ((), ()))
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    slots = tail_slots(signature, minimal)
    assert len(slots) == orbit["tail_coordinate_count"]

    columns = []
    parameters = []
    for lift_degree in range(3, len(signature) + 1, 2):
        for arrow_start in (0, 1):
            quotient_lifts = gf2_primal_representatives_dual_to(
                signature[lift_degree - 1][arrow_start],
                len(bipartite_words(ARROWS, arrow_start, lift_degree)),
            )
            for arrow_index in range(ARROWS[arrow_start]):
                for lift_index, lift in enumerate(quotient_lifts):
                    column = 0
                    for slot_index, slot in enumerate(slots):
                        if (
                            slot["target_degree"]
                            != slot["degree"] + lift_degree - 1
                        ):
                            continue
                        variation = substitute_arrow(
                            slot["relation"],
                            relation_start=slot["start"],
                            relation_degree=slot["degree"],
                            arrow_start=arrow_start,
                            arrow_index=arrow_index,
                            lift=lift,
                            lift_degree=lift_degree,
                        )
                        dual = signature[slot["target_degree"] - 1][slot["start"]]
                        if dot(dual[slot["target_index"]], variation):
                            column |= 1 << slot_index
                    columns.append(column)
                    parameters.append(
                        {
                            "lift_degree": lift_degree,
                            "arrow_start": arrow_start,
                            "arrow_index": arrow_index,
                            "lift_index": lift_index,
                            "lift_representative": lift,
                            "tail_delta": column,
                        }
                    )

    gauge_basis = gf2_canonical_basis(columns)
    translations = gf2_span(gauge_basis)
    by_tail = {row["tail_bits"]: row["category"] for row in grading_rows}
    assert len(by_tail) == 1 << len(slots)
    cosets = {}
    for tail_bits, category in by_tail.items():
        representative = min(tail_bits ^ translation for translation in translations)
        cosets.setdefault(representative, []).append((tail_bits, category))
    category_counts = Counter()
    exclusive_assignment_counts = Counter()
    coset_category_counts = Counter()
    uncovered_representatives = []
    for representative, members in sorted(cosets.items()):
        categories = {category for _tail_bits, category in members}
        covered = bool(categories & {"positive_weight", "saorin_guard_only"})
        category_counts["covered_cosets" if covered else "uncovered_cosets"] += 1
        category_counts[
            "covered_assignments" if covered else "uncovered_assignments"
        ] += len(members)
        coset_category = (
            "positive_weight"
            if "positive_weight" in categories
            else "saorin_guard_only"
            if "saorin_guard_only" in categories
            else "residual"
        )
        coset_category_counts[coset_category] += 1
        for _tail_bits, category in members:
            exclusive_assignment_counts[
                category
                if category != "neither"
                else "arrow_gauge_only"
                if covered
                else "residual"
            ] += 1
        if not covered:
            uncovered_representatives.append(representative)
    return {
        "profile_index": profile_index,
        "graded_orbit_index": orbit["graded_orbit_index"],
        "tail_coordinate_count": len(slots),
        "arrow_lift_parameter_count": len(parameters),
        "nonzero_arrow_lift_parameters": [
            parameter for parameter in parameters if parameter["tail_delta"]
        ],
        "gauge_basis": list(gauge_basis),
        "gauge_rank": len(gauge_basis),
        "tail_coset_count": len(cosets),
        "coverage_counts": dict(sorted(category_counts.items())),
        "exclusive_assignment_counts": dict(
            sorted(exclusive_assignment_counts.items())
        ),
        "coset_category_counts": dict(sorted(coset_category_counts.items())),
        "uncovered_coset_representatives": uncovered_representatives,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--profiles",
        default=",".join(str(value) for value in DEFAULT_PROFILE_INDICES),
        help="comma-separated short profile indices",
    )
    parser.add_argument(
        "--gradings",
        type=Path,
        default=GRADINGS_DATA,
        help="grading JSON input",
    )
    args = parser.parse_args()
    profile_indices = tuple(int(value) for value in args.profiles.split(","))
    started = time.monotonic()
    homogeneous = json.loads(
        HOMOGENEOUS_DATA.read_text(encoding="utf-8")
    )
    gradings = json.loads(
        args.gradings.read_text(encoding="utf-8")
    )
    profile_lookup = {
        profile["profile_index"]: profile for profile in homogeneous["profiles"]
    }
    grading_lookup = {}
    for row in gradings["rows"]:
        grading_lookup.setdefault(
            (row["profile_index"], row["graded_orbit_index"]),
            [],
        ).append(row)

    rows = []
    for profile_index in profile_indices:
        profile = profile_lookup[profile_index]
        assert profile["enumerated_through_degree"] <= 5
        for orbit in profile["orbit_representatives"]:
            key = (profile_index, orbit["graded_orbit_index"])
            rows.append(
                gauge_for_orbit(
                    profile_index,
                    orbit,
                    grading_lookup[key],
                )
            )

    profile_counts = {}
    residual_labels = []
    for row in rows:
        residual_labels.extend(
            {
                "profile_index": row["profile_index"],
                "graded_orbit_index": row["graded_orbit_index"],
                "canonical_tail_bits": representative,
            }
            for representative in row["uncovered_coset_representatives"]
        )

    for profile_index in profile_indices:
        selected = [row for row in rows if row["profile_index"] == profile_index]
        profile_counts[str(profile_index)] = {
            "graded_orbit_count": len(selected),
            "tail_assignment_count": sum(
                1 << row["tail_coordinate_count"] for row in selected
            ),
            "covered_assignments": sum(
                row["coverage_counts"].get("covered_assignments", 0)
                for row in selected
            ),
            "uncovered_assignments": sum(
                row["coverage_counts"].get("uncovered_assignments", 0)
                for row in selected
            ),
            "tail_coset_count": sum(row["tail_coset_count"] for row in selected),
            "uncovered_coset_count": sum(
                row["coverage_counts"].get("uncovered_cosets", 0)
                for row in selected
            ),
            "exclusive_assignment_counts": dict(
                sorted(
                    sum(
                        (
                            Counter(row["exclusive_assignment_counts"])
                            for row in selected
                        ),
                        Counter(),
                    ).items()
                )
            ),
            "coset_category_counts": dict(
                sorted(
                    sum(
                        (
                            Counter(row["coset_category_counts"])
                            for row in selected
                        ),
                        Counter(),
                    ).items()
                )
            ),
        }
    print(
        json.dumps(
            {
                "run": {
                    "date": datetime.now().astimezone().isoformat(),
                    "command": (
                        "uv run python experiments/"
                        "cartan-determinant-counterexample/"
                        "rank-two-dimension19-3x1-five-short-arrow-gauge-gf2.py "
                        "> data/cartan-determinant-counterexample/"
                        "rank-two-dimension19-3x1-five-short-arrow-gauge-gf2.json"
                    ),
                    "python": platform.python_version(),
                    "homogeneous_input": str(HOMOGENEOUS_DATA.relative_to(ROOT)),
                    "gradings_input": str(args.gradings),
                },
                "field": "GF(2)",
                "direct_arrows": list(ARROWS),
                "profile_indices": list(profile_indices),
                "source_gradings": str(args.gradings),
                "scope_reason": (
                    "small grading cells with last nonzero layer at degree at "
                    "most five, so cubic arrow lifts act linearly on every "
                    "projected tail coordinate and all quadratic terms land "
                    "in the first zero quotient layer"
                ),
                "profile_counts": profile_counts,
                "residual_labels": residual_labels,
                "rows": rows,
                "elapsed_seconds": time.monotonic() - started,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
