#!/usr/bin/env python3
"""Exact dimension-20 rank-two profile and gldim-three filter."""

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

from lib.cartan_rank_two import (  # noqa: E402
    gldim_three_betti_screen,
    gldim_three_overlap_product_screen,
    necessary_bipartite_layer_profiles,
)


REPOSITORY_CARTAN = ((4, 5), (5, 6))
NORMALIZED_ARROW_PAIRS = (
    (2, 2),
    (3, 2),
    (4, 2),
    (3, 3),
    (4, 3),
    (4, 4),
)
EXPECTED_PROFILE_COUNTS = {
    "2,2": 51,
    "3,2": 31,
    "4,2": 9,
    "3,3": 23,
    "4,3": 10,
    "4,4": 7,
}


def determinant(cartan):
    return cartan[0][0] * cartan[1][1] - cartan[0][1] * cartan[1][0]


def transpose(cartan):
    return tuple(zip(*cartan))


def swap_vertices(cartan):
    return (
        (cartan[1][1], cartan[1][0]),
        (cartan[0][1], cartan[0][0]),
    )


def canonical_cartan(cartan):
    transforms = {
        cartan,
        transpose(cartan),
        swap_vertices(cartan),
        transpose(swap_vertices(cartan)),
    }
    return min(transforms)


def dimension_twenty_cartans():
    labeled = set()
    for a in range(2, 21):
        for b in range(2, 21):
            for c in range(2, 21):
                d = 20 - a - b - c
                if d < 2 or max(a, d) < 3:
                    continue
                cartan = ((a, b), (c, d))
                if determinant(cartan) == -1:
                    labeled.add(cartan)
    orbits = {canonical_cartan(cartan) for cartan in labeled}
    return labeled, orbits


def allowed_direct_arrow_pairs(cartan):
    """Apply Claim 14's eight left/right second-syzygy inequalities."""

    (a, b), (c, d) = cartan
    pairs = []
    for m in range(1, c):
        for n in range(1, b):
            if (
                m * b >= a
                and m * d >= c + 1
                and n * a >= b + 1
                and n * c >= d
                and n * c >= a
                and n * d >= b + 1
                and m * a >= c + 1
                and m * b >= d
            ):
                pairs.append((m, n))
    return tuple(pairs)


def weak_compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in weak_compositions(total - first, parts - 1):
            yield (first, *tail)


def independently_enumerated_profiles(arrow_pair):
    """Repeat the layer enumeration without the maintained helper."""

    m, n = arrow_pair
    profiles = []
    for even_zero, even_one, odd_zero, odd_one in itertools.product(
        tuple(weak_compositions(3, 4)),
        tuple(weak_compositions(5, 4)),
        tuple(weak_compositions(5 - m, 3)),
        tuple(weak_compositions(5 - n, 3)),
    ):
        mutable = [[0, 0] for _ in range(8)]
        mutable[0][:] = arrow_pair
        for index, degree in enumerate((2, 4, 6, 8)):
            mutable[degree - 1][:] = (
                even_zero[index],
                even_one[index],
            )
        for index, degree in enumerate((3, 5, 7)):
            mutable[degree - 1][:] = (
                odd_zero[index],
                odd_one[index],
            )
        layers = tuple(tuple(pair) for pair in mutable)
        if not any(layers[3]):
            continue
        if any(
            layers[degree - 1][source]
            > layers[left_degree - 1][source]
            * layers[degree - left_degree - 1][
                (source + left_degree) % 2
            ]
            for degree in range(2, 9)
            for source in (0, 1)
            for left_degree in range(1, degree)
        ):
            continue
        profiles.append(layers)
    return tuple(sorted(profiles, key=lambda layers: layers[1:]))


def profiles_for(arrow_pair):
    profiles = necessary_bipartite_layer_profiles(
        diagonal_radical_dimensions=(3, 5),
        off_diagonal_dimensions=(5, 5),
        arrow_counts=arrow_pair,
        radical_cap=9,
        required_nonzero_degrees=(4,),
    )
    maintained = tuple(profile.layers for profile in profiles)
    assert maintained == independently_enumerated_profiles(arrow_pair)
    return maintained


def coarse_bounds(arrow_pair):
    m, n = arrow_pair
    # min(C_00,C_11)=4 and C_10=C_01=5.
    return (4 * m - 5, 4 * n - 5)


def final_cubic_rigidity_record(layers, base_screen):
    """Record the field-independent terminal tensor contradiction."""

    assert layers == (
        (4, 4),
        (3, 4),
        (1, 1),
        (0, 1),
        (0, 0),
        (0, 0),
        (0, 0),
        (0, 0),
    )
    assert base_screen.required_b2_off_diagonal == (9, 9)
    assert all(
        term.upper_bounds == (0, 0)
        for term in base_screen.capacity_terms[1:]
    )
    intersection_lower_bounds = tuple(
        base_screen.required_b2_off_diagonal[source] + layers[2][source]
        for source in (0, 1)
    )
    assert intersection_lower_bounds == (10, 10)
    return {
        "status": "excluded_by_two_sided_cubic_rigidity",
        "degree_two_layer_dimensions": list(layers[1]),
        "cubic_layer_dimensions": list(layers[2]),
        "cubic_deletion_intersection_lower_bounds": list(
            intersection_lower_bounds
        ),
        "rigidity_conclusion_from_first_intersection": (
            "E=U0 tensor kv and F=kv tensor U; the first intersection "
            "has dimension 12"
        ),
        "contradictory_opposite_intersection_dimension": 3,
    }


def main() -> None:
    labeled_cartans, cartan_orbits = dimension_twenty_cartans()
    assert labeled_cartans == {
        ((4, 5), (5, 6)),
        ((6, 5), (5, 4)),
    }
    assert cartan_orbits == {REPOSITORY_CARTAN}
    ordered_arrows = allowed_direct_arrow_pairs(REPOSITORY_CARTAN)
    assert set(ordered_arrows) == set(itertools.product((2, 3, 4), repeat=2))
    normalized_arrows = tuple(
        sorted(
            {tuple(sorted(pair, reverse=True)) for pair in ordered_arrows},
            key=lambda pair: (pair[1], pair[0]),
        )
    )
    assert normalized_arrows == NORMALIZED_ARROW_PAIRS

    rows = []
    counts = Counter()
    profile_counts = {}
    pairwise_radical_caps = {}
    for arrow_pair in NORMALIZED_ARROW_PAIRS:
        profiles = profiles_for(arrow_pair)
        pair_key = ",".join(map(str, arrow_pair))
        profile_counts[pair_key] = len(profiles)
        maximal_nonzero_degree = max(
            degree
            for layers in profiles
            for degree, layer in enumerate(layers, start=1)
            if any(layer)
        )
        pairwise_radical_caps[pair_key] = maximal_nonzero_degree + 1

        for profile_index, layers in enumerate(profiles, start=1):
            base = gldim_three_betti_screen(REPOSITORY_CARTAN, layers)
            overlap = gldim_three_overlap_product_screen(
                REPOSITORY_CARTAN,
                layers,
            )
            coarse = coarse_bounds(arrow_pair)
            coarse_passes = all(
                coarse[source] >= base.required_b2_off_diagonal[source]
                for source in (0, 1)
            )
            if not coarse_passes:
                status = "excluded_by_coarse_betti_capacity"
                terminal = None
            elif not base.not_excluded:
                status = "excluded_by_profile_deletion_capacity"
                terminal = None
            elif not overlap.not_excluded:
                status = "excluded_by_overlap_product_capacity"
                terminal = None
            else:
                terminal = final_cubic_rigidity_record(layers, base)
                status = terminal["status"]
            counts[status] += 1
            rows.append(
                {
                    "arrow_pair": list(arrow_pair),
                    "profile_index": profile_index,
                    "layers": [list(layer) for layer in layers],
                    "required_b2_off_diagonal": list(
                        base.required_b2_off_diagonal
                    ),
                    "coarse_relation_upper_bounds": list(coarse),
                    "profile_deletion_upper_bounds": list(
                        base.graded_odd_relation_upper_bounds
                    ),
                    "overlap_product_upper_bounds": list(
                        overlap.graded_odd_relation_upper_bounds
                    ),
                    "overlap_product_terms": [
                        term.to_dict() for term in overlap.capacity_terms
                    ],
                    "terminal_cubic_rigidity": terminal,
                    "status": status,
                }
            )

    assert profile_counts == EXPECTED_PROFILE_COUNTS
    assert sum(profile_counts.values()) == 131
    assert pairwise_radical_caps == {
        "2,2": 9,
        "3,2": 8,
        "4,2": 6,
        "3,3": 7,
        "4,3": 6,
        "4,4": 5,
    }
    assert counts == Counter(
        {
            "excluded_by_coarse_betti_capacity": 124,
            "excluded_by_profile_deletion_capacity": 2,
            "excluded_by_overlap_product_capacity": 4,
            "excluded_by_two_sided_cubic_rigidity": 1,
        }
    )

    print(
        json.dumps(
            {
                "run": {
                    "date": datetime.now().astimezone().isoformat(),
                    "command": (
                        "uv run python experiments/"
                        "cartan-determinant-counterexample/"
                        "rank-two-dimension20-gldim3-profile-filter.py "
                        "> data/cartan-determinant-counterexample/"
                        "rank-two-dimension20-gldim3-profile-filter.json"
                    ),
                    "python": platform.python_version(),
                },
                "hypotheses": {
                    "algebra": (
                        "finite-dimensional split basic algebra with two "
                        "simples and an admissible presentation"
                    ),
                    "repository_cartan_convention": (
                        "rows are terminal simples and columns are "
                        "projective sources"
                    ),
                    "betti_convention": (
                        "left-simple resolution rows and projective-type "
                        "columns"
                    ),
                    "global_dimension_box": "gldim <= 3",
                    "field_scope": "arbitrary field",
                },
                "cartan_frontier": {
                    "labeled_matrices": [
                        [list(row) for row in cartan]
                        for cartan in sorted(labeled_cartans)
                    ],
                    "canonical_matrix": [
                        list(row) for row in REPOSITORY_CARTAN
                    ],
                    "inverse_transpose": [[-6, 5], [5, -4]],
                },
                "normalized_arrow_pairs": [
                    list(pair) for pair in NORMALIZED_ARROW_PAIRS
                ],
                "uniform_radical_cap": 9,
                "pairwise_radical_caps": pairwise_radical_caps,
                "profile_counts": profile_counts,
                "total_profile_count": len(rows),
                "exclusion_counts": dict(sorted(counts.items())),
                "not_excluded_profile_count": 0,
                "theory": {
                    "euler_lower_bound": (
                        "B2_01 >= m+5 and B2_10 >= n+5"
                    ),
                    "coarse_upper_bound": (
                        "B2_01 <= 4m-5 and B2_10 <= 4n-5"
                    ),
                    "overlap_product_lemma": (
                        "dim((E tensor C) intersect (A tensor F)) "
                        "<= dim(E) dim(F)"
                    ),
                    "terminal_rigidity": (
                        "for dim(E,F,Z)=(3,4,4), an overlap of dimension "
                        "at least 10 forces E=E0 tensor ky and "
                        "F=ky tensor Z, so its dimension is 12"
                    ),
                    "decision": (
                        "all 131 necessary profiles force gldim > 3; "
                        "no infinite-global-dimension conclusion is made"
                    ),
                },
                "profiles": rows,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
