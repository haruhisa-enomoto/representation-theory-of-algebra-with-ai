#!/usr/bin/env python3
"""Audit and classify the dimension-18 rank-two radical-layer profiles."""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    necessary_bipartite_layer_profiles,
)


REPOSITORY_CARTAN = ((3, 2), (8, 5))
FRONTIER_LABELS = tuple((1, arrows) for arrows in range(3, 8))

QUINTIC_OVERLAP_FAILURES = {
    (
        (3, 1),
        (1, 3),
        (3, 1),
        (1, 1),
        (2, 0),
        (0, 0),
    ),
    (
        (4, 1),
        (1, 3),
        (2, 1),
        (1, 1),
        (2, 0),
        (0, 0),
    ),
}

DIRECT_QUARTIC_SPLITS = {
    (
        (4, 1),
        (1, 3),
        (3, 1),
        (1, 1),
        (1, 0),
        (0, 0),
    ),
    (
        (4, 1),
        (1, 4),
        (4, 1),
        (1, 0),
        (0, 0),
        (0, 0),
    ),
}

GRADED_PROFILES = {
    (
        (3, 1),
        (2, 3),
        (5, 1),
        (0, 1),
        (0, 0),
        (0, 0),
    ),
    (
        (4, 1),
        (2, 3),
        (4, 1),
        (0, 1),
        (0, 0),
        (0, 0),
    ),
}


def state_orbit(
    cartan: tuple[int, int, int, int],
    arrows: tuple[int, int],
):
    """Return opposite and simultaneous vertex-swap transforms."""

    a, b, c, d = cartan
    x, y = arrows
    return (
        ((a, b, c, d), (x, y)),
        ((a, c, b, d), (y, x)),
        ((d, c, b, a), (y, x)),
        ((d, b, c, a), (x, y)),
    )


def allowed_arrow_pairs(
    cartan: tuple[int, int, int, int],
) -> tuple[tuple[int, int], ...]:
    """Apply all eight second-syzygy inequalities from claim 14."""

    a, b, c, d = cartan
    answer = []
    for x in range(1, b):
        for y in range(1, c):
            if (
                y * b >= a
                and y * d >= c + 1
                and x * a >= b + 1
                and x * c >= d
                and x * c >= a
                and x * d >= b + 1
                and y * a >= c + 1
                and y * b >= d
            ):
                answer.append((x, y))
    return tuple(answer)


def dimension_eighteen_frontier():
    """Enumerate the determinant-minus-one arithmetic frontier."""

    answer: dict[
        tuple[int, int, int, int],
        set[tuple[int, int]],
    ] = {}
    dimension = 18
    for a in range(2, dimension):
        for b in range(2, dimension):
            for c in range(2, dimension):
                d = dimension - a - b - c
                if d < 2 or max(a, d) < 3 or b * c != a * d + 1:
                    continue
                for arrows in allowed_arrow_pairs((a, b, c, d)):
                    canonical_cartan, canonical_arrows = min(
                        state_orbit((a, b, c, d), arrows)
                    )
                    answer.setdefault(
                        canonical_cartan,
                        set(),
                    ).add(canonical_arrows)
    return answer


def direct_layers(
    layers: tuple[tuple[int, int], ...],
) -> tuple[tuple[int, int], ...]:
    """Convert the frontier's off-diagonal indexing to direct path starts."""

    return tuple(
        pair[::-1] if degree % 2 else pair
        for degree, pair in enumerate(layers, start=1)
    )


def repository_cartan(
    layers: tuple[tuple[int, int], ...],
) -> tuple[tuple[int, int], tuple[int, int]]:
    """Recover the rows-targets/columns-sources Cartan matrix."""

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


def profiles_for(
    frontier_label: tuple[int, int],
) -> tuple[tuple[tuple[int, int], ...], ...]:
    profiles = necessary_bipartite_layer_profiles(
        diagonal_radical_dimensions=(2, 4),
        off_diagonal_dimensions=(2, 8),
        arrow_counts=frontier_label,
        radical_cap=7,
        required_nonzero_degrees=(4,),
    )
    return tuple(direct_layers(profile.layers) for profile in profiles)


def weak_compositions(total: int, parts: int):
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in weak_compositions(total - first, parts - 1):
            yield (first, *tail)


def independently_enumerated_profiles(
    direct_arrow_count: int,
) -> tuple[tuple[tuple[int, int], ...], ...]:
    """Enumerate the same budgets and all product-splitting inequalities."""

    profiles = []
    for even_zero, even_one, odd_zero, odd_one in itertools.product(
        tuple(weak_compositions(2, 3)),
        tuple(weak_compositions(4, 3)),
        tuple(weak_compositions(8 - direct_arrow_count, 2)),
        tuple(weak_compositions(1, 2)),
    ):
        mutable = [[0, 0] for _ in range(6)]
        mutable[0][:] = (direct_arrow_count, 1)
        for index, degree in enumerate((2, 4, 6)):
            mutable[degree - 1][:] = (
                even_zero[index],
                even_one[index],
            )
        for index, degree in enumerate((3, 5)):
            mutable[degree - 1][:] = (
                odd_zero[index],
                odd_one[index],
            )
        layers = tuple(tuple(pair) for pair in mutable)
        if not any(layers[3]):
            continue
        if any(
            layers[degree - 1][start]
            > layers[left_degree - 1][start]
            * layers[degree - left_degree - 1][(start + left_degree) % 2]
            for degree in range(2, 7)
            for start in (0, 1)
            for left_degree in range(1, degree)
        ):
            continue
        profiles.append(layers)
    return tuple(sorted(profiles, key=lambda value: value[1:]))


def classification(
    layers: tuple[tuple[int, int], ...],
) -> str:
    arrows = layers[0][0]
    degree_two = layers[1]
    degree_three = layers[2]
    if degree_three[0] > degree_two[0] * degree_two[1]:
        return "cubic_tensor_capacity_impossible"
    if layers in QUINTIC_OVERLAP_FAILURES:
        return "quintic_line_overlap_impossible"
    if arrows - degree_two[1] >= 2:
        return "direct_unique_arrow_quadratic_split"
    if arrows - degree_two[0] >= 4:
        return "opposite_unique_arrow_quadratic_split"
    if layers in DIRECT_QUARTIC_SPLITS:
        return "direct_unique_arrow_quartic_split"
    if layers in GRADED_PROFILES:
        return "positive_grading"
    raise AssertionError(f"unclassified profile: {layers}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    frontier = dimension_eighteen_frontier()
    assert frontier == {
        (3, 2, 8, 5): set(FRONTIER_LABELS),
    }

    rows = []
    profile_counts = {}
    category_counts: Counter[str] = Counter()
    for frontier_label in FRONTIER_LABELS:
        arrows = frontier_label[1]
        profiles = profiles_for(frontier_label)
        assert profiles == independently_enumerated_profiles(arrows)
        assert all(
            profile[0] == (arrows, 1)
            and repository_cartan(profile) == REPOSITORY_CARTAN
            for profile in profiles
        )
        profile_counts[str(arrows)] = len(profiles)
        for profile in profiles:
            category = classification(profile)
            category_counts[category] += 1
            rows.append(
                {
                    "direct_arrows": [arrows, 1],
                    "layers_degrees_1_through_6": [list(pair) for pair in profile],
                    "quadratic_relation_dimensions": [
                        arrows - profile[1][0],
                        arrows - profile[1][1],
                    ],
                    "closure_category": category,
                }
            )

    assert profile_counts == {
        "3": 4,
        "4": 9,
        "5": 7,
        "6": 6,
        "7": 3,
    }
    assert category_counts == {
        "cubic_tensor_capacity_impossible": 6,
        "quintic_line_overlap_impossible": 2,
        "direct_unique_arrow_quadratic_split": 16,
        "opposite_unique_arrow_quadratic_split": 1,
        "direct_unique_arrow_quartic_split": 2,
        "positive_grading": 2,
    }
    assert len(rows) == 29

    result = {
        "metadata": {
            "scope": (
                "dimension 18, split-basic rank two, repository Cartan "
                "[[3,2],[8,5]], all necessary direct arrow pairs and "
                "radical-layer profiles under J^4 nonzero"
            ),
            "method": (
                "maintained profile enumerator plus independent budget "
                "enumeration; exact classification by tensor capacity, "
                "line overlap, unique-arrow syzygy splitting, or grading"
            ),
            "command": " ".join(sys.argv),
        },
        "repository_cartan": [list(row) for row in REPOSITORY_CARTAN],
        "arithmetic_frontier": [
            {
                "cartan": [
                    [cartan[0], cartan[1]],
                    [cartan[2], cartan[3]],
                ],
                "frontier_labels": [list(label) for label in sorted(labels)],
            }
            for cartan, labels in sorted(frontier.items())
        ],
        "frontier_labels": [list(label) for label in FRONTIER_LABELS],
        "direct_arrow_pairs": [[arrows, 1] for arrows in range(3, 8)],
        "radical_cap": 7,
        "profile_counts": profile_counts,
        "category_counts": dict(sorted(category_counts.items())),
        "total_profile_count": len(rows),
        "profiles": rows,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                "profile_counts": profile_counts,
                "category_counts": dict(sorted(category_counts.items())),
                "total_profile_count": len(rows),
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
