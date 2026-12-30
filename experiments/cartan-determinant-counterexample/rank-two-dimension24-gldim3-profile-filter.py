#!/usr/bin/env python3
"""Exact dimension-24 rank-two profile and gldim-three filter."""

from __future__ import annotations

import json
import platform
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    canonical_cartan,
    claim14_arrow_pairs,
    gldim_three_betti_screen,
    gldim_three_coarse_betti_screen,
    gldim_three_overlap_product_screen,
    necessary_bipartite_layer_profiles,
    rank_two_cartans,
)


REPOSITORY_CARTAN = ((5, 6), (6, 7))
NORMALIZED_ARROW_PAIRS = (
    (3, 3),
    (4, 3),
    (5, 3),
    (4, 4),
    (5, 4),
    (5, 5),
)
EXPECTED_PROFILE_COUNTS = {
    "3,3": 161,
    "4,3": 81,
    "5,3": 23,
    "4,4": 51,
    "5,4": 22,
    "5,5": 14,
}
EXPECTED_PAIRWISE_RADICAL_CAPS = {
    "3,3": 9,
    "4,3": 8,
    "5,3": 6,
    "4,4": 7,
    "5,4": 6,
    "5,5": 5,
}


def pair_key(pair: tuple[int, int]) -> str:
    return ",".join(map(str, pair))


def cubic_intersection_lower_bounds(layers, overlap_screen):
    """Return the raw cubic overlaps forced by a hypothetical G<=3."""

    later_relation_capacities = tuple(
        sum(term.upper_bounds[source] for term in overlap_screen.capacity_terms[1:])
        for source in (0, 1)
    )
    cubic_layer = layers[2]
    lower_bounds = tuple(
        overlap_screen.required_b2_off_diagonal[source]
        - later_relation_capacities[source]
        + cubic_layer[source]
        for source in (0, 1)
    )
    return lower_bounds, later_relation_capacities


def contraction_rank_upper_bound(
    *,
    quadratic_dimension: int,
    opposite_quadratic_dimension: int,
    arrow_dimension: int,
    cubic_intersection_lower_bound: int,
) -> int:
    """Bound a contraction rank from one large cubic intersection.

    If ``E`` has the first quadratic dimension, ``F`` has the opposite
    dimension, the repeated arrow space has dimension ``q``, and

        dim((E tensor k^q) intersect (k^q tensor F)) >= k,

    then a rank-``r`` contraction of ``E`` has quotient image at least
    ``q*r-dim(F)``.  The full quotient map has rank at most
    ``q*dim(E)-k``.
    """

    numerator = (
        quadratic_dimension * arrow_dimension
        - cubic_intersection_lower_bound
        + opposite_quadratic_dimension
    )
    if numerator < 0:
        return -1
    return min(
        quadratic_dimension,
        numerator // arrow_dimension,
    )


def residual_contraction_record(arrow_pair, layers, overlap_screen):
    """Certify the structural contradiction for one numerical residual."""

    quadratic_dimension, opposite_quadratic_dimension = layers[1]
    lower_bounds, later_capacities = cubic_intersection_lower_bounds(
        layers,
        overlap_screen,
    )
    rank_bounds = tuple(
        contraction_rank_upper_bound(
            quadratic_dimension=quadratic_dimension,
            opposite_quadratic_dimension=opposite_quadratic_dimension,
            arrow_dimension=arrow_pair[source],
            cubic_intersection_lower_bound=lower_bounds[source],
        )
        for source in (0, 1)
    )

    if all(bound <= 1 for bound in rank_bounds):
        assert quadratic_dimension >= 2
        status = "excluded_by_two_sided_rank_one_contractions"
        conclusion = (
            "Both contraction spaces of E have upper rank one. "
            "The rank-one matrix-space dichotomy forces E to have both "
            "a common left factor and a common right factor, so dim(E)<=1."
        )
        rectangle_bound = None
    else:
        assert quadratic_dimension == 4
        assert all(bound <= 2 for bound in rank_bounds)
        rectangle_bound = 2 * opposite_quadratic_dimension
        assert rectangle_bound < lower_bounds[0]
        status = "excluded_by_two_sided_rank_two_compression"
        conclusion = (
            "The two-sided upper-rank-two lemma forces "
            "E=A tensor B with dim(A)=dim(B)=2.  Hence the source-zero "
            "cubic intersection has dimension at most 2*dim(F), below "
            "its required lower bound."
        )

    return {
        "status": status,
        "degree_two_dimensions": list(layers[1]),
        "cubic_intersection_lower_bounds": list(lower_bounds),
        "later_odd_relation_capacities": list(later_capacities),
        "left_and_right_contraction_rank_upper_bounds": list(rank_bounds),
        "rectangle_cubic_upper_bound": rectangle_bound,
        "conclusion": conclusion,
    }


def main() -> None:
    labeled_cartans = rank_two_cartans(total_dimension=24)
    cartan_orbits = {canonical_cartan(cartan) for cartan in labeled_cartans}
    assert len(labeled_cartans) == 6
    assert cartan_orbits == {
        ((1, 4), (4, 15)),
        ((2, 5), (5, 12)),
        REPOSITORY_CARTAN,
    }

    frontier_rows = []
    profile_orbit = None
    for cartan in sorted(cartan_orbits):
        arrow_pairs = claim14_arrow_pairs(cartan)
        pair_rows = []
        coarse_survivors = []
        for pair in arrow_pairs:
            screen = gldim_three_coarse_betti_screen(cartan, pair)
            pair_rows.append(
                {
                    "arrow_pair": list(pair),
                    "screen": screen.to_dict(),
                }
            )
            if screen.not_excluded:
                coarse_survivors.append(pair)
        frontier_rows.append(
            {
                "cartan": [list(row) for row in cartan],
                "claim14_arrow_pairs": pair_rows,
                "coarse_survivors": [list(pair) for pair in coarse_survivors],
            }
        )
        if coarse_survivors:
            assert cartan == REPOSITORY_CARTAN
            profile_orbit = cartan
            assert set(coarse_survivors) == {
                (m, n) for m in (3, 4, 5) for n in (3, 4, 5)
            }

    assert profile_orbit == REPOSITORY_CARTAN
    normalized_survivors = tuple(
        sorted(
            {
                tuple(sorted(pair, reverse=True))
                for pair in ((m, n) for m in (3, 4, 5) for n in (3, 4, 5))
            },
            key=lambda pair: (pair[1], pair[0]),
        )
    )
    assert normalized_survivors == NORMALIZED_ARROW_PAIRS

    rows = []
    counts = Counter()
    pair_counts = {}
    pairwise_radical_caps = {}
    for arrow_pair in NORMALIZED_ARROW_PAIRS:
        profiles = necessary_bipartite_layer_profiles(
            diagonal_radical_dimensions=(4, 6),
            off_diagonal_dimensions=(6, 6),
            arrow_counts=arrow_pair,
            radical_cap=9,
            required_nonzero_degrees=(4,),
        )
        key = pair_key(arrow_pair)
        pair_counts[key] = Counter()
        pairwise_radical_caps[key] = (
            max(
                degree
                for profile in profiles
                for degree, layer in enumerate(profile.layers, start=1)
                if any(layer)
            )
            + 1
        )

        for profile_index, profile in enumerate(profiles, start=1):
            layers = profile.layers
            base = gldim_three_betti_screen(
                REPOSITORY_CARTAN,
                layers,
            )
            overlap = gldim_three_overlap_product_screen(
                REPOSITORY_CARTAN,
                layers,
            )
            if not base.not_excluded:
                status = "excluded_by_graded_deletion_capacity"
                contraction = None
            elif not overlap.not_excluded:
                status = "excluded_by_overlap_product_capacity"
                contraction = None
            else:
                contraction = residual_contraction_record(
                    arrow_pair,
                    layers,
                    overlap,
                )
                status = contraction["status"]

            counts[status] += 1
            pair_counts[key][status] += 1
            rows.append(
                {
                    "arrow_pair": list(arrow_pair),
                    "profile_index": profile_index,
                    "layers": [list(layer) for layer in layers],
                    "required_b2_off_diagonal": list(base.required_b2_off_diagonal),
                    "graded_deletion_upper_bounds": list(
                        base.graded_odd_relation_upper_bounds
                    ),
                    "overlap_product_upper_bounds": list(
                        overlap.graded_odd_relation_upper_bounds
                    ),
                    "contraction_certificate": contraction,
                    "status": status,
                }
            )

    assert {
        key: sum(status_counts.values()) for key, status_counts in pair_counts.items()
    } == EXPECTED_PROFILE_COUNTS
    assert pairwise_radical_caps == EXPECTED_PAIRWISE_RADICAL_CAPS
    assert len(rows) == 352
    assert counts == Counter(
        {
            "excluded_by_graded_deletion_capacity": 84,
            "excluded_by_overlap_product_capacity": 170,
            "excluded_by_two_sided_rank_one_contractions": 86,
            "excluded_by_two_sided_rank_two_compression": 12,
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
                        "rank-two-dimension24-gldim3-profile-filter.py "
                        "> data/cartan-determinant-counterexample/"
                        "rank-two-dimension24-gldim3-profile-filter.json"
                    ),
                    "python": platform.python_version(),
                },
                "hypotheses": {
                    "algebra": (
                        "finite-dimensional split basic algebra with two "
                        "simples and an admissible loopless bipartite "
                        "presentation"
                    ),
                    "repository_cartan_convention": (
                        "rows are terminal simples and columns are projective sources"
                    ),
                    "betti_convention": (
                        "left-simple resolution rows and projective-type columns"
                    ),
                    "global_dimension_box": "gldim <= 3",
                    "field_scope": "arbitrary field",
                },
                "cartan_frontier": {
                    "labeled_matrix_count": len(labeled_cartans),
                    "orbit_count": len(cartan_orbits),
                    "orbits": frontier_rows,
                    "profile_orbit": [list(row) for row in REPOSITORY_CARTAN],
                    "inverse_transpose": [[-7, 6], [6, -5]],
                },
                "normalized_arrow_pairs": [
                    list(pair) for pair in NORMALIZED_ARROW_PAIRS
                ],
                "uniform_radical_cap": 9,
                "pairwise_radical_caps": pairwise_radical_caps,
                "profile_counts": EXPECTED_PROFILE_COUNTS,
                "pairwise_exclusion_counts": {
                    key: dict(sorted(status_counts.items()))
                    for key, status_counts in pair_counts.items()
                },
                "total_profile_count": len(rows),
                "exclusion_counts": dict(sorted(counts.items())),
                "not_excluded_profile_count": 0,
                "theory": {
                    "euler_lower_bound": ("B2_01 >= m+6 and B2_10 >= n+6"),
                    "overlap_product_lemma": (
                        "dim((E tensor C) intersect (A tensor F)) <= dim(E) dim(F)"
                    ),
                    "cubic_lower_bound": (
                        "K3_i >= required_B2_i minus all later odd "
                        "relation capacities plus h3_i"
                    ),
                    "contraction_bound": (
                        "if dim(E)=a, dim(F)=f, dim(arrows)=q, and "
                        "dim(K3)>=k, every contraction of E has rank at "
                        "most floor((a*q-k+f)/q)"
                    ),
                    "rank_two_input": (
                        "after base-changing E,F and their intersections "
                        "and rederiving the contraction bounds over an "
                        "algebraic closure, the classification of reduced "
                        "upper-rank-two matrix spaces forces a "
                        "four-dimensional E with two-sided contraction "
                        "rank at most two to be a 2-by-2 tensor rectangle"
                    ),
                    "decision": (
                        "all 352 necessary profiles force gldim > 3; "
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
