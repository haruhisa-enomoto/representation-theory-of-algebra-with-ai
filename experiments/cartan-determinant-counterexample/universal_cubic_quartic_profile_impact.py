#!/usr/bin/env python3
"""Measure the profile impact of the universal cubic-child product bound."""

# ruff: noqa: E402

from __future__ import annotations

import argparse
import collections
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_campaign.census import RankTwoProfile
from lib.cartan_rank_two.commutators import (
    rank_two_all_degree_line_child_certificate,
    rank_two_all_degree_tensor_saturation_gap_certificate,
    rank_two_backward_saturation_certificate,
    rank_two_cubic_overlap_dimension_certificate,
    rank_two_cubic_quartic_contraction_certificate,
    rank_two_nonsaturated_quartic_transition_certificate,
    rank_two_opposite_cubic_line_quartic_certificate,
    rank_two_opposite_cubic_line_saturation_certificate,
    rank_two_quadratic_cubic_transversality_certificate,
    rank_two_quadratic_hh0_profile_certificate,
    rank_two_saturated_quartic_hh0_certificate,
    rank_two_three_by_two_quartic_capacity_certificate,
    rank_two_unique_arrow_hh0_propagation_certificate,
)
from lib.cartan_rank_two.frontier import rank_two_cartan_determinant
from lib.cartan_rank_two.gldim_four import (
    bipartite_projective_loewy_lengths,
    opposite_bipartite_layers,
    rank_two_degree_one_simple_free_certificate,
)
from lib.cartan_rank_two.profile_exclusions import (
    rank_two_p3109_global_dimension_five_certificate,
    rank_two_p3208_global_dimension_five_certificate,
)


def universal_violation(profile: RankTwoProfile) -> bool:
    """Return whether the quartic total exceeds the cubic product."""
    cubic = profile.layers[2] if len(profile.layers) > 2 else (0, 0)
    quartic = profile.layers[3] if len(profile.layers) > 3 else (0, 0)
    return sum(quartic) > cubic[0] * cubic[1]


def current_prefix_closure(
    profile: RankTwoProfile,
    *,
    global_dimension_bound: int,
) -> str | None:
    """Replay production through the cubic-overlap screen."""
    for name, certificate in (
        (
            "p3109",
            rank_two_p3109_global_dimension_five_certificate(
                profile.cartan,
                profile.arrows,
                profile.layers,
            ),
        ),
        (
            "p3208",
            rank_two_p3208_global_dimension_five_certificate(
                profile.cartan,
                profile.arrows,
                profile.layers,
            ),
        ),
    ):
        if (
            certificate is not None
            and certificate.closes_global_dimension_at_most_five
            and global_dimension_bound
            < certificate.minimum_finite_global_dimension
        ):
            return name

    left_loewy = bipartite_projective_loewy_lengths(profile.layers)
    right_loewy = bipartite_projective_loewy_lengths(
        opposite_bipartite_layers(profile.layers)
    )
    if len(set(left_loewy)) == 2 and len(set(right_loewy)) == 2:
        degree_one = rank_two_degree_one_simple_free_certificate(
            profile.cartan,
            profile.layers,
        )
        if degree_one.closes_profile:
            return "degree-one-simple-free"

    quadratic_hh0 = rank_two_quadratic_hh0_profile_certificate(
        profile.layers
    )
    if quadratic_hh0.closes_profile:
        return "quadratic-hh0"

    unique_arrow = rank_two_unique_arrow_hh0_propagation_certificate(
        profile.layers
    )
    if (
        rank_two_cartan_determinant(profile.cartan) == -1
        and unique_arrow.closes_determinant_minus_one_profile
    ):
        return "unique-arrow-hh0"

    quadratic_cubic = rank_two_quadratic_cubic_transversality_certificate(
        profile.layers,
        generalized=True,
    )
    if quadratic_cubic.closes_profile:
        return "quadratic-cubic-transversality"

    cubic_overlap = rank_two_cubic_overlap_dimension_certificate(
        profile.layers
    )
    if cubic_overlap.closes_profile:
        return "cubic-overlap-dimension"
    return None


def current_postprefix_closure(profile: RankTwoProfile) -> str | None:
    """Replay the old cheap structural screens after cubic overlap."""
    cubic_quartic = rank_two_cubic_quartic_contraction_certificate(
        profile.layers
    )
    if cubic_quartic.violating_quartic_sources:
        return "cubic-quartic-component"

    opposite_line = rank_two_opposite_cubic_line_quartic_certificate(
        profile.layers
    )
    if opposite_line.violating_quartic_sources:
        return "opposite-cubic-line-component"

    ordered = (
        (
            "opposite-cubic-line-saturation",
            rank_two_opposite_cubic_line_saturation_certificate(
                profile.layers
            ),
        ),
        (
            "three-by-two-quartic-capacity",
            rank_two_three_by_two_quartic_capacity_certificate(
                profile.layers
            ),
        ),
        (
            "saturated-quartic-hh0",
            rank_two_saturated_quartic_hh0_certificate(profile.layers),
        ),
        (
            "nonsaturated-quartic-transition",
            rank_two_nonsaturated_quartic_transition_certificate(
                profile.layers
            ),
        ),
        (
            "all-degree-line-child",
            rank_two_all_degree_line_child_certificate(profile.layers),
        ),
        (
            "all-degree-tensor-saturation-gap",
            rank_two_all_degree_tensor_saturation_gap_certificate(
                profile.layers
            ),
        ),
        (
            "backward-tensor-saturation",
            rank_two_backward_saturation_certificate(profile.layers),
        ),
    )
    for name, certificate in ordered:
        if certificate.closes_profile:
            return name
    return None


def result_row(
    profile: RankTwoProfile,
    results_dir: Path | None,
) -> dict[str, object] | None:
    """Read one existing profile artifact, if available."""
    if results_dir is None:
        return None
    artifact_name = "".join(
        character.lower() if character.isalnum() else "-"
        for character in profile.id
    ).strip("-")
    path = results_dir / f"{artifact_name}.json"
    if not path.is_file():
        return None
    row = json.loads(path.read_text())
    return row if isinstance(row, dict) else None


def result_category(row: dict[str, object]) -> str:
    """Return a compact existing-outcome category."""
    route1 = row.get("route1")
    if isinstance(route1, dict):
        kind = route1.get("closure_kind")
        if kind is not None:
            return f"route1:{kind}"
        if route1.get("decision") == "closed":
            return "route1:solver-or-untyped"
        if route1.get("decision") == "survives":
            return "route1:survives"
    return f"top:{row.get('closed_by', row.get('outcome', 'unknown'))}"


def analyze(
    census_path: Path,
    results_dir: Path | None,
    *,
    global_dimension_bound: int,
) -> dict[str, object]:
    """Return exact marginal and downstream counts for one census."""
    census = json.loads(census_path.read_text())
    profiles = tuple(
        RankTwoProfile.from_dict(row) for row in census["profiles"]
    )
    raw = 0
    marginal = 0
    prefix_reasons: collections.Counter[str] = collections.Counter()
    postprefix_reasons: collections.Counter[str] = collections.Counter()
    result_categories: collections.Counter[str] = collections.Counter()
    result_count = 0
    solver_calls = 0
    cross_checks = 0
    route1_seconds = 0.0

    for profile in profiles:
        if not universal_violation(profile):
            continue
        raw += 1
        prefix = current_prefix_closure(
            profile,
            global_dimension_bound=global_dimension_bound,
        )
        if prefix is not None:
            prefix_reasons[prefix] += 1
            continue
        marginal += 1
        postprefix = current_postprefix_closure(profile)
        postprefix_reasons[
            postprefix or "survives-cheap-structural-screens"
        ] += 1
        if postprefix is not None:
            continue

        row = result_row(profile, results_dir)
        if row is None:
            continue
        result_count += 1
        result_categories[result_category(row)] += 1
        route1 = row.get("route1")
        if isinstance(route1, dict):
            solver_calls += int(route1.get("solver_calls", 0))
            cross_checks += int(route1.get("cross_check_calls", 0))
            route1_seconds += float(route1.get("seconds", 0.0))

    return {
        "dimension": census["dimension"],
        "global_dimension_bound": global_dimension_bound,
        "profiles": len(profiles),
        "universal_violations_if_run_first": raw,
        "already_closed_through_cubic_overlap_prefix": raw - marginal,
        "prefix_closure_reasons": dict(sorted(prefix_reasons.items())),
        "closures_at_cubic_quartic_insertion": marginal,
        "postprefix_fate_without_universal_total": dict(
            sorted(postprefix_reasons.items())
        ),
        "available_existing_deep_results": result_count,
        "existing_deep_outcomes": dict(sorted(result_categories.items())),
        "existing_deep_route1_work": {
            "solver_calls": solver_calls,
            "cross_check_calls": cross_checks,
            "seconds": route1_seconds,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("census", type=Path)
    parser.add_argument("--results-dir", type=Path)
    parser.add_argument("--global-dimension-bound", type=int, default=5)
    args = parser.parse_args()
    print(
        json.dumps(
            analyze(
                args.census,
                args.results_dir,
                global_dimension_bound=args.global_dimension_bound,
            ),
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
