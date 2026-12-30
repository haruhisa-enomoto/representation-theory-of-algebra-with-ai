#!/usr/bin/env python3
"""Apply the gldim-three Betti-capacity filter to all dimension-19 profiles."""

from __future__ import annotations

import json
import platform
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import gldim_three_betti_screen  # noqa: E402


SOURCE = (
    ROOT
    / "data"
    / "cartan-determinant-counterexample"
    / "rank-two-dimension19-profile-audit.json"
)
REPOSITORY_CARTAN = ((4, 3), (7, 5))


def pair_key(key: str) -> tuple[int, int]:
    return tuple(int(value) for value in key.split(","))  # type: ignore[return-value]


def tensor_saturation_refinement(screen, layers):
    """Refine a Betti-capacity non-exclusion by forced source-1 saturation."""

    if not screen.not_excluded:
        return {
            "applies": False,
            "reason": "profile was already excluded by Betti capacity",
        }
    assert screen.arrow_counts[1] == 2
    assert screen.off_diagonal_slack[1] == 0

    degree_two_zero, degree_two_one = layers[1]
    degree_three_zero = layers[2][0]
    if (degree_two_zero, degree_two_one) == (3, 3):
        return {
            "applies": True,
            "status": "excluded_by_saturated_cubic_tensor_dimension",
            "forced_source_1_cubic_intersection_dimension": 6,
            "reason": (
                "V tensor E = F tensor V would force "
                "V tensor L(E) <= F, but dim L(E) >= 2 and dim F = 3"
            ),
        }

    assert degree_two_zero == 2
    assert degree_two_one in (2, 3)
    refined_degree_three_upper = degree_two_one - degree_three_zero
    later_upper = sum(
        term.upper_bounds[0] for term in screen.capacity_terms[1:]
    )
    refined_total = refined_degree_three_upper + later_upper
    required = screen.required_b2_off_diagonal[0]
    assert refined_total < required
    return {
        "applies": True,
        "status": "excluded_by_saturated_quadratic_factor_capacity",
        "forced_quadratic_form": (
            "E=ku tensor V and V tensor ku <= F in quotient-dual notation"
        ),
        "refined_degree_3_source_0_relation_upper_bound": (
            refined_degree_three_upper
        ),
        "unchanged_degree_at_least_5_source_0_relation_upper_bound": (
            later_upper
        ),
        "refined_total_b2_01_upper_bound": refined_total,
        "required_b2_01_lower_bound": required,
        "deficit": required - refined_total,
    }


def main() -> None:
    source = json.loads(SOURCE.read_text())
    assert tuple(map(tuple, source["repository_cartan"])) == REPOSITORY_CARTAN

    rows = []
    betti_statuses = Counter()
    final_statuses = Counter()
    betti_not_excluded = defaultdict(list)
    for arrow_pair_key in sorted(source["profiles"], key=pair_key):
        for profile in source["profiles"][arrow_pair_key]:
            layers = tuple(map(tuple, profile["layers"]))
            screen = gldim_three_betti_screen(REPOSITORY_CARTAN, layers)
            m, n = screen.arrow_counts
            coarse_upper = (4 * m - 7, 4 * n - 3)
            coarse_passes = all(
                coarse_upper[index]
                >= screen.required_b2_off_diagonal[index]
                for index in (0, 1)
            )
            if not coarse_passes:
                status = "excluded_by_coarse_betti_capacity"
            elif not screen.not_excluded:
                status = "excluded_by_profile_betti_capacity"
            else:
                status = "not_excluded_by_betti_capacity"
                betti_not_excluded[arrow_pair_key].append(
                    profile["profile_index"]
                )
            betti_statuses[status] += 1
            refinement = tensor_saturation_refinement(screen, layers)
            final_status = (
                refinement["status"] if refinement["applies"] else status
            )
            final_statuses[final_status] += 1
            rows.append(
                {
                    "arrow_pair": list(screen.arrow_counts),
                    "profile_index": profile["profile_index"],
                    "layers": profile["layers"],
                    "coarse_graded_relation_upper_bounds": list(coarse_upper),
                    "coarse_passes": coarse_passes,
                    "required_b2_off_diagonal": list(
                        screen.required_b2_off_diagonal
                    ),
                    "graded_odd_relation_upper_bounds": list(
                        screen.graded_odd_relation_upper_bounds
                    ),
                    "off_diagonal_slack": list(screen.off_diagonal_slack),
                    "capacity_terms": [
                        term.to_dict() for term in screen.capacity_terms
                    ],
                    "gldim3_would_force_source_1_capacity_saturation": (
                        screen.not_excluded
                        and screen.off_diagonal_slack[1] == 0
                    ),
                    "betti_capacity_status": status,
                    "tensor_saturation_refinement": refinement,
                    "final_status": final_status,
                }
            )

    assert len(rows) == 100
    assert betti_statuses == Counter(
        {
            "excluded_by_coarse_betti_capacity": 88,
            "excluded_by_profile_betti_capacity": 4,
            "not_excluded_by_betti_capacity": 8,
        }
    )
    assert final_statuses == Counter(
        {
            "excluded_by_coarse_betti_capacity": 88,
            "excluded_by_profile_betti_capacity": 4,
            "excluded_by_saturated_cubic_tensor_dimension": 2,
            "excluded_by_saturated_quadratic_factor_capacity": 6,
        }
    )
    assert dict(betti_not_excluded) == {
        "5,2": [1, 2, 3, 4, 7],
        "6,2": [1, 2, 5],
    }
    assert all(
        row["gldim3_would_force_source_1_capacity_saturation"]
        for row in rows
        if row["betti_capacity_status"]
        == "not_excluded_by_betti_capacity"
    )

    print(
        json.dumps(
            {
                "run": {
                    "date": datetime.now().astimezone().isoformat(),
                    "command": (
                        "uv run python experiments/"
                        "cartan-determinant-counterexample/"
                        "rank-two-dimension19-gldim3-betti-filter.py "
                        "> data/cartan-determinant-counterexample/"
                        "rank-two-dimension19-gldim3-betti-filter.json"
                    ),
                    "python": platform.python_version(),
                },
                "source_profile_audit": str(SOURCE.relative_to(ROOT)),
                "hypotheses": {
                    "algebra": (
                        "finite-dimensional split basic algebra with an "
                        "admissible presentation"
                    ),
                    "quiver": (
                        "loopless bipartite quiver on two vertices, with "
                        "arrow_pair=[m,n] for m arrows 0->1 and n arrows 1->0"
                    ),
                    "repository_cartan_convention": (
                        "rows are terminal simples; columns are projective "
                        "sources"
                    ),
                    "betti_convention": (
                        "left-simple resolution rows; projective-type "
                        "columns; paths and arrow_pair are source-indexed"
                    ),
                },
                "theory": {
                    "repository_cartan": REPOSITORY_CARTAN,
                    "projective_row_composition_matrix": ((4, 7), (3, 5)),
                    "inverse_transpose_cartan": ((-5, 7), (3, -4)),
                    "euler_identity": (
                        "(I-B1+B2-B3) C^T = I when gldim <= 3"
                    ),
                    "b1": "[[0,m],[n,0]]",
                    "forced_lower_bounds": (
                        "B2_01 >= m+7 and B2_10 >= n+3"
                    ),
                    "coarse_upper_bounds": (
                        "B2_01 <= 4m-7 and B2_10 <= 4n-3"
                    ),
                    "profile_upper_bound": (
                        "sum over even e of "
                        "(m or n)*min(h_e0,h_e1)-h_(e+1,i), with h_9=0"
                    ),
                    "decision_scope": (
                        "failure proves gldim>3; passage means only that this "
                        "necessary Betti-capacity test does not obstruct "
                        "gldim<=3"
                    ),
                    "saturation_refinement": (
                        "the eight Betti-capacity non-exclusions would have "
                        "B2_10=5, forcing every source-1 odd relation "
                        "capacity to be attained; the cubic equality either "
                        "has impossible (3,3) tensor dimensions or forces "
                        "E=ku tensor V and V tensor ku <= F, which gives the "
                        "recorded refined source-0 cubic capacity"
                    ),
                    "final_decision": (
                        "all 100 necessary profiles force gldim>3"
                    ),
                },
                "counts": {
                    "total_profiles": len(rows),
                    "betti_capacity_stage": dict(
                        sorted(betti_statuses.items())
                    ),
                    "after_tensor_saturation": dict(
                        sorted(final_statuses.items())
                    ),
                    "not_excluded_after_tensor_saturation": 0,
                },
                "betti_capacity_not_excluded_profile_indices": dict(
                    betti_not_excluded
                ),
                "all_betti_not_excluded_profiles_would_force_source_1_capacity_saturation": (
                    True
                ),
                "gldim3_not_excluded_profile_indices": {},
                "profiles": rows,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
