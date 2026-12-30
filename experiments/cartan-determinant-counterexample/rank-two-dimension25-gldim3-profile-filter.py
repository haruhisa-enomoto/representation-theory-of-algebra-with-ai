#!/usr/bin/env python3
"""Exact dimension-25 rank-two profile and gldim-three filter."""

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
    gldim_three_cubic_intersection_forcing,
    gldim_three_overlap_product_screen,
    necessary_bipartite_layer_profiles,
    overlap_quotient_contraction_rank_upper_bound,
    rank_two_cartans,
)


CARTAN_ONE = ((5, 2), (13, 5))
CARTAN_TWO = ((5, 4), (9, 7))
PROFILE_CASES = (
    {
        "cartan": CARTAN_ONE,
        "even_budgets": (4, 4),
        "odd_budgets": (13, 2),
        "pairs": tuple((m, 1) for m in range(7, 13)),
    },
    {
        "cartan": CARTAN_TWO,
        "even_budgets": (4, 6),
        "odd_budgets": (9, 4),
        "pairs": tuple((m, n) for m in range(5, 9) for n in range(2, 4)),
    },
)
EXPECTED_PROFILE_COUNTS = {
    "5,2;13,5|7,1": 24,
    "5,2;13,5|8,1": 20,
    "5,2;13,5|9,1": 17,
    "5,2;13,5|10,1": 13,
    "5,2;13,5|11,1": 9,
    "5,2;13,5|12,1": 3,
    "5,4;9,7|5,2": 105,
    "5,4;9,7|5,3": 33,
    "5,4;9,7|6,2": 75,
    "5,4;9,7|6,3": 28,
    "5,4;9,7|7,2": 38,
    "5,4;9,7|7,3": 20,
    "5,4;9,7|8,2": 12,
    "5,4;9,7|8,3": 11,
}


def pair_key(
    cartan: tuple[tuple[int, int], tuple[int, int]],
    pair: tuple[int, int],
) -> str:
    """Return the stable compact key used in the output tables."""

    return (
        f"{cartan[0][0]},{cartan[0][1]};"
        f"{cartan[1][0]},{cartan[1][1]}|"
        f"{pair[0]},{pair[1]}"
    )


def radical_cap(
    cartan: tuple[tuple[int, int], tuple[int, int]],
    pair: tuple[int, int],
) -> int:
    """Return an exhaustive nilpotence cap from the higher odd budget."""

    if cartan == CARTAN_ONE or pair[1] == 3:
        return 6
    assert cartan == CARTAN_TWO and pair[1] == 2
    return 8


def residual_contraction_record(
    cartan: tuple[tuple[int, int], tuple[int, int]],
    arrow_pair: tuple[int, int],
    layers: tuple[tuple[int, int], ...],
) -> dict[str, object]:
    """Certify the structural contradiction for one numerical residual."""

    forcing = gldim_three_cubic_intersection_forcing(
        cartan,
        layers,
    )
    a, f = layers[1]
    rank_bounds = tuple(
        overlap_quotient_contraction_rank_upper_bound(
            quadratic_dimension=a,
            opposite_quadratic_dimension=f,
            arrow_dimension=arrow_pair[source],
            cubic_intersection_lower_bound=forcing.lower_bounds[source],
        )
        for source in (0, 1)
    )
    common = {
        "degree_two_dimensions": list(layers[1]),
        "cubic_intersection_forcing": forcing.to_dict(),
        "left_and_right_contraction_rank_upper_bounds": list(rank_bounds),
    }

    if (
        arrow_pair[1] == 2
        and (a, f) == (4, 5)
        and forcing.lower_bounds == (18, 8)
        and all(bound <= 2 for bound in rank_bounds)
    ):
        assert 2 * f < forcing.lower_bounds[0]
        return {
            **common,
            "status": "excluded_by_two_sided_rank_two_rectangle",
            "conclusion": (
                "Two-sided upper-rank-two compression forces the "
                "four-dimensional first quadratic layer to be a 2-by-2 "
                "tensor rectangle, giving dim(K0)<=2*dim(F)=10<18."
            ),
        }

    if (
        arrow_pair[1] == 3
        and (a, f) == (3, 6)
        and forcing.lower_bounds == (18, 8)
        and forcing.later_odd_relation_upper_bounds == (0, 0)
    ):
        assert rank_bounds[0] <= 1
        assert a * f == forcing.lower_bounds[0]
        return {
            **common,
            "status": "excluded_by_full_product_rank_one_factor",
            "conclusion": (
                "The first cubic overlap reaches the product bound 18. "
                "Upper rank one gives E=U0 tensor kv, and equality then "
                "gives F=kv tensor F0.  The opposite cubic overlap has "
                "dimension at most dim(U0)=3<8."
            ),
        }

    if (
        arrow_pair[1] == 3
        and (a, f) == (4, 5)
        and forcing.lower_bounds == (18, 8)
        and forcing.later_odd_relation_upper_bounds == (0, 0)
    ):
        assert rank_bounds[0] <= 2
        return {
            **common,
            "status": "excluded_by_asymmetric_rank_two_compression",
            "conclusion": (
                "The left evaluation space has upper rank at most two.  Its "
                "reduced classification gives either middle support at "
                "most two, where the two cubic lower bounds force a "
                "2-by-2 rectangle and dim(K0)=10, or an R(1,1) space, "
                "where projection through its fixed line gives "
                "dim(K0)<=15.  Both contradict dim(K0)>=18."
            ),
        }

    return {
        **common,
        "status": "not_excluded",
        "conclusion": "No implemented structural certificate applies.",
    }


def main() -> None:
    labeled_cartans = rank_two_cartans(total_dimension=25)
    cartan_orbits = sorted({canonical_cartan(cartan) for cartan in labeled_cartans})
    assert len(labeled_cartans) == 18
    assert cartan_orbits == [
        ((1, 1), (12, 11)),
        ((2, 1), (15, 7)),
        ((3, 1), (16, 5)),
        CARTAN_ONE,
        CARTAN_TWO,
    ]

    expected_survivors = {
        CARTAN_ONE: tuple((m, 1) for m in range(7, 13)),
        CARTAN_TWO: tuple((m, n) for m in range(5, 9) for n in range(2, 4)),
    }
    frontier_rows = []
    for cartan in cartan_orbits:
        arrow_pairs = claim14_arrow_pairs(cartan)
        pair_rows = []
        survivors = []
        for pair in arrow_pairs:
            screen = gldim_three_coarse_betti_screen(cartan, pair)
            pair_rows.append(
                {
                    "arrow_pair": list(pair),
                    "screen": screen.to_dict(),
                }
            )
            if screen.not_excluded:
                survivors.append(pair)
        assert tuple(survivors) == expected_survivors.get(cartan, ())
        frontier_rows.append(
            {
                "cartan": [list(row) for row in cartan],
                "claim14_arrow_pairs": pair_rows,
                "coarse_survivors": [list(pair) for pair in survivors],
            }
        )

    rows = []
    counts = Counter()
    pair_counts = {}
    profile_counts = {}
    observed_maximum_degrees = {}
    for case in PROFILE_CASES:
        cartan = case["cartan"]
        even_budgets = case["even_budgets"]
        odd_budgets = case["odd_budgets"]
        for pair in case["pairs"]:
            cap = radical_cap(cartan, pair)
            profiles = necessary_bipartite_layer_profiles(
                diagonal_radical_dimensions=even_budgets,
                off_diagonal_dimensions=odd_budgets,
                arrow_counts=pair,
                radical_cap=cap,
                required_nonzero_degrees=(4,),
            )
            key = pair_key(cartan, pair)
            profile_counts[key] = len(profiles)
            pair_counts[key] = Counter()
            observed_maximum_degrees[key] = max(
                degree
                for profile in profiles
                for degree, layer in enumerate(
                    profile.layers,
                    start=1,
                )
                if any(layer)
            )

            for profile_index, profile in enumerate(profiles, start=1):
                layers = profile.layers
                base = gldim_three_betti_screen(cartan, layers)
                overlap = gldim_three_overlap_product_screen(
                    cartan,
                    layers,
                )
                contraction = None
                if not base.not_excluded:
                    status = "excluded_by_graded_deletion_capacity"
                elif not overlap.not_excluded:
                    status = "excluded_by_overlap_product_capacity"
                else:
                    contraction = residual_contraction_record(
                        cartan,
                        pair,
                        layers,
                    )
                    status = contraction["status"]

                counts[status] += 1
                pair_counts[key][status] += 1
                rows.append(
                    {
                        "cartan": [list(row) for row in cartan],
                        "arrow_pair": list(pair),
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

    assert profile_counts == EXPECTED_PROFILE_COUNTS
    assert len(rows) == 408
    assert counts == Counter(
        {
            "excluded_by_graded_deletion_capacity": 141,
            "excluded_by_overlap_product_capacity": 256,
            "excluded_by_two_sided_rank_two_rectangle": 4,
            "excluded_by_full_product_rank_one_factor": 3,
            "excluded_by_asymmetric_rank_two_compression": 4,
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
                        "rank-two-dimension25-gldim3-profile-filter.py "
                        "> data/cartan-determinant-counterexample/"
                        "rank-two-dimension25-gldim3-profile-filter.json"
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
                    "profile_orbits": [
                        [list(row) for row in CARTAN_ONE],
                        [list(row) for row in CARTAN_TWO],
                    ],
                    "inverse_transposes": {
                        "5,2;13,5": [[-5, 13], [2, -5]],
                        "5,4;9,7": [[-7, 9], [4, -5]],
                    },
                },
                "radical_caps": {
                    "5,2;13,5": 6,
                    "5,4;9,7|second_arrow_2": 8,
                    "5,4;9,7|second_arrow_3": 6,
                    "justification": (
                        "A nonzero even layer of degree 6 forces positive "
                        "higher odd layers in degrees 3 and 5 at both "
                        "sources.  Their source-one budget is only one "
                        "for the first orbit and for second arrow count "
                        "three.  With second arrow count two, a nonzero "
                        "degree-8 layer would force degrees 3,5,7 at both "
                        "sources, exceeding its source-one budget two."
                    ),
                },
                "profile_counts": profile_counts,
                "observed_maximum_nonzero_degrees": (observed_maximum_degrees),
                "pairwise_exclusion_counts": {
                    key: dict(sorted(status_counts.items()))
                    for key, status_counts in pair_counts.items()
                },
                "total_profile_count": len(rows),
                "exclusion_counts": dict(sorted(counts.items())),
                "not_excluded_profile_count": 0,
                "theory": {
                    "euler_lower_bounds": {
                        "5,2;13,5": "B2_01>=m+13 and B2_10>=n+2",
                        "5,4;9,7": "B2_01>=m+9 and B2_10>=n+4",
                    },
                    "overlap_product_lemma": (
                        "dim((E tensor C) intersect (A tensor F)) <=dim(E) dim(F)"
                    ),
                    "cubic_forcing": (
                        "subtract every later odd-relation capacity from "
                        "the Euler requirement and restore the cubic "
                        "radical layer"
                    ),
                    "contraction_bound": (
                        "if dim(E)=a, dim(F)=f, dim(arrows)=q, and "
                        "dim(K3)>=k, every corresponding contraction of "
                        "E has rank at most floor((a*q-k+f)/q)"
                    ),
                    "structural_residuals": (
                        "four two-sided rank-two rectangles, three "
                        "full-product rank-one factorizations, and four "
                        "asymmetric upper-rank-two compressions"
                    ),
                    "scalar_extension": (
                        "intersections are base-changed and contraction "
                        "inequalities are rederived for all covectors "
                        "before using the reduced upper-rank-two "
                        "classification over an algebraic closure"
                    ),
                    "decision": (
                        "all 408 necessary profiles force gldim>3; no "
                        "infinite-global-dimension conclusion is made"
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
