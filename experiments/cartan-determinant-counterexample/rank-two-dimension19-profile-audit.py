#!/usr/bin/env python3
"""Exact arithmetic and first structural triage for the dimension-19 frontier."""

from __future__ import annotations

import itertools
import json
import platform
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import necessary_bipartite_layer_profiles  # noqa: E402


REPOSITORY_CARTAN = ((4, 3), (7, 5))
FRONTIER_LABELS = tuple(
    (backward, forward) for backward in (1, 2) for forward in range(2, 7)
)
DIRECT_2_BY_1_CATEGORIES = {
    1: "tensor_overlap_impossible",
    2: "tensor_overlap_impossible",
    3: "filtration_top_split",
    4: "relation_top_split",
    5: "relation_top_split",
    6: "split_or_positive_grading",
    7: "relation_top_split",
}


def direct_layers(layers: tuple[tuple[int, int], ...]):
    return tuple(
        pair[::-1] if degree % 2 else pair
        for degree, pair in enumerate(layers, start=1)
    )


def repository_cartan(layers: tuple[tuple[int, int], ...]):
    source_rows = [[1, 0], [0, 1]]
    for degree, pair in enumerate(layers, start=1):
        if degree % 2:
            source_rows[0][1] += pair[0]
            source_rows[1][0] += pair[1]
        else:
            source_rows[0][0] += pair[0]
            source_rows[1][1] += pair[1]
    return tuple(
        tuple(source_rows[source][target] for source in range(2)) for target in range(2)
    )


def weak_compositions(total: int, parts: int):
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in weak_compositions(total - first, parts - 1):
            yield (first, *tail)


def independently_enumerated_profiles(forward: int, backward: int):
    profiles = []
    for even_zero, even_one, odd_zero, odd_one in itertools.product(
        tuple(weak_compositions(3, 4)),
        tuple(weak_compositions(4, 4)),
        tuple(weak_compositions(7 - forward, 3)),
        tuple(weak_compositions(3 - backward, 3)),
    ):
        mutable = [[0, 0] for _ in range(8)]
        mutable[0][:] = (forward, backward)
        for index, degree in enumerate((2, 4, 6, 8)):
            mutable[degree - 1][:] = (even_zero[index], even_one[index])
        for index, degree in enumerate((3, 5, 7)):
            mutable[degree - 1][:] = (odd_zero[index], odd_one[index])
        layers = tuple(tuple(pair) for pair in mutable)
        if not any(layers[3]):
            continue
        valid = True
        for degree in range(2, 9):
            for start in (0, 1):
                for left_degree in range(1, degree):
                    middle = (start + left_degree) % 2
                    if (
                        layers[degree - 1][start]
                        > layers[left_degree - 1][start]
                        * layers[degree - left_degree - 1][middle]
                    ):
                        valid = False
        if valid:
            profiles.append(layers)
    return tuple(sorted(profiles, key=lambda layers: layers[1:]))


def profiles_for(frontier_label: tuple[int, int]):
    profiles = necessary_bipartite_layer_profiles(
        diagonal_radical_dimensions=(3, 4),
        off_diagonal_dimensions=(3, 7),
        arrow_counts=frontier_label,
        radical_cap=9,
        required_nonzero_degrees=(4,),
    )
    return tuple(direct_layers(profile.layers) for profile in profiles)


def raw_path_dimension(
    forward: int,
    backward: int,
    degree: int,
    start: int,
) -> int:
    answer = 1
    vertex = start
    for _ in range(degree):
        answer *= forward if vertex == 0 else backward
        vertex = 1 - vertex
    return answer


def certainly_tail_free(
    layers: tuple[tuple[int, int], ...],
    forward: int,
    backward: int,
) -> bool:
    """Sufficient test: no relation-leading layer has a later parallel layer."""

    for start in (0, 1):
        for degree in range(2, 9):
            if (
                raw_path_dimension(forward, backward, degree, start)
                <= layers[degree - 1][start]
            ):
                continue
            if any(layers[later - 1][start] for later in range(degree + 2, 9, 2)):
                return False
    return True


def first_category(
    layers: tuple[tuple[int, int], ...],
    profile_index: int,
) -> str:
    forward, backward = layers[0]
    if (forward, backward) == (2, 1):
        return DIRECT_2_BY_1_CATEGORIES[profile_index]

    degree_two = layers[1]
    degree_three = layers[2]
    if backward == 1:
        u, v = degree_two
        p, q = degree_three
        if p > u * v or q > min(u, v):
            return "tensor_capacity_impossible"
        if forward - v >= 2:
            return "quadratic_split"
        if forward - u >= 3:
            return "opposite_quadratic_split"
    if certainly_tail_free(layers, forward, backward):
        return "positive_grading"
    return "structural_residual"


def main() -> None:
    records = {}
    category_total = Counter()
    for frontier_label in FRONTIER_LABELS:
        backward, forward = frontier_label
        direct = profiles_for(frontier_label)
        independent = independently_enumerated_profiles(forward, backward)
        assert set(direct) == set(independent)
        assert all(repository_cartan(layers) == REPOSITORY_CARTAN for layers in direct)

        rows = []
        for profile_index, layers in enumerate(direct, start=1):
            category = first_category(layers, profile_index)
            category_total[category] += 1
            rows.append(
                {
                    "profile_index": profile_index,
                    "layers": [list(pair) for pair in layers],
                    "quadratic_relation_dimensions": [
                        forward * backward - layers[1][0],
                        forward * backward - layers[1][1],
                    ],
                    "first_structural_category": category,
                }
            )
        records[f"{forward},{backward}"] = rows

    profile_counts = {key: len(rows) for key, rows in records.items()}
    assert profile_counts == {
        "2,1": 7,
        "3,1": 23,
        "4,1": 19,
        "5,1": 12,
        "6,1": 4,
        "2,2": 5,
        "3,2": 9,
        "4,2": 9,
        "5,2": 7,
        "6,2": 5,
    }
    assert sum(profile_counts.values()) == 100
    assert category_total == Counter(
        {
            "structural_residual": 63,
            "quadratic_split": 25,
            "relation_top_split": 3,
            "tensor_overlap_impossible": 2,
            "filtration_top_split": 1,
            "split_or_positive_grading": 1,
            "tensor_capacity_impossible": 2,
            "opposite_quadratic_split": 2,
            "positive_grading": 1,
        }
    )

    print(
        json.dumps(
            {
                "run": {
                    "date": datetime.now().astimezone().isoformat(),
                    "command": (
                        "uv run python "
                        "experiments/cartan-determinant-counterexample/"
                        "rank-two-dimension19-profile-audit.py "
                        "> data/cartan-determinant-counterexample/"
                        "rank-two-dimension19-profile-audit.json"
                    ),
                    "python": platform.python_version(),
                },
                "repository_cartan": REPOSITORY_CARTAN,
                "frontier_labels": FRONTIER_LABELS,
                "direct_arrow_pairs": [
                    [forward, backward] for backward, forward in FRONTIER_LABELS
                ],
                "radical_cap": 9,
                "profile_counts": profile_counts,
                "category_totals": dict(sorted(category_total.items())),
                "profiles": records,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
