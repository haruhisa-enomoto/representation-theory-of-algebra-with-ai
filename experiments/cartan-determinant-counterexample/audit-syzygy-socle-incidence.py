"""Audit the optional all-degree syzygy-socle Route-1 inequalities."""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

from tqdm import tqdm


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_campaign.census import RankTwoProfile, census_dimension  # noqa: E402
from lib.cartan_campaign.models import CampaignLimits  # noqa: E402
from lib.cartan_campaign.route1 import screen_profile_route1  # noqa: E402
from lib.cartan_search.finite_pd import (  # noqa: E402
    ExactRationalLPThenZ3FiltrationSolver,
)


def _profile_outcome(result: dict[str, object]) -> str:
    return str(result.get("closure_kind", result["decision"]))


def _profiles_from_input(path: Path) -> tuple[RankTwoProfile, ...]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    rows = payload.get("survivors", payload.get("profiles"))
    if not isinstance(rows, list):
        raise ValueError("input must contain a 'survivors' or 'profiles' list")
    return tuple(
        RankTwoProfile.from_dict(
            row.get("profile", row) if isinstance(row, dict) else row
        )
        for row in rows
    )


def _new_closure(
    profile: RankTwoProfile,
    result: dict[str, object],
) -> dict[str, object]:
    return {
        "profile": profile.to_dict(),
        "terminal_tuple_count": result["terminal_tuple_count"],
        "surviving_terminal_tuples": result["surviving_terminal_tuples"],
        "coupled_rows": result["coupled_rows"],
        "cross_check_calls": result["cross_check_calls"],
        "infeasibility_cross_check_counts": result[
            "infeasibility_cross_check_counts"
        ],
        "syzygy_socle_incidence": result["syzygy_socle_incidence"],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--dimension", type=int)
    source.add_argument("--input", type=Path)
    parser.add_argument("--global-dimension", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    if args.dimension is not None:
        census = census_dimension(args.dimension, limits=CampaignLimits())
        if not census["complete"]:
            raise AssertionError("uncapped census is unexpectedly incomplete")
        profiles = tuple(
            RankTwoProfile.from_dict(row) for row in census["profiles"]
        )
        source_description = {
            "kind": "complete-uncapped-census",
            "dimension": args.dimension,
        }
    else:
        profiles = _profiles_from_input(args.input)
        source_description = {
            "kind": "saved-profile-list",
            "path": str(args.input),
        }

    solver = ExactRationalLPThenZ3FiltrationSolver()
    baseline_outcomes: Counter[str] = Counter()
    baseline_survivors = []
    for profile in tqdm(
        profiles,
        desc="baseline Route 1",
        unit="profile",
        dynamic_ncols=True,
    ):
        result = screen_profile_route1(
            profile,
            global_dimension_bound=args.global_dimension,
            z3_solver=solver,
        )
        baseline_outcomes[_profile_outcome(result)] += 1
        if result["decision"] == "survives":
            baseline_survivors.append(profile)

    strengthened_decisions: Counter[str] = Counter()
    new_closures = []
    for profile in tqdm(
        baseline_survivors,
        desc="incidence residual",
        unit="profile",
        dynamic_ncols=True,
    ):
        result = screen_profile_route1(
            profile,
            global_dimension_bound=args.global_dimension,
            allow_syzygy_socle_incidence_closure=True,
            z3_solver=solver,
        )
        strengthened_decisions[str(result["decision"])] += 1
        if result["decision"] == "closed":
            new_closures.append(_new_closure(profile, result))

    payload = {
        "schema": "rank-two-syzygy-socle-incidence-audit-v1",
        "field": "arbitrary (profile inequalities); GF(2) campaign census",
        "rank": 2,
        "determinant": -1,
        "global_dimension_bound": args.global_dimension,
        "source": source_description,
        "profile_count": len(profiles),
        "baseline_outcomes": dict(sorted(baseline_outcomes.items())),
        "baseline_survivor_count": len(baseline_survivors),
        "strengthened_audited_profile_count": len(baseline_survivors),
        "strengthened_decisions": dict(sorted(strengthened_decisions.items())),
        "new_closure_count": len(new_closures),
        "new_closures": new_closures,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                key: value
                for key, value in payload.items()
                if key != "new_closures"
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
