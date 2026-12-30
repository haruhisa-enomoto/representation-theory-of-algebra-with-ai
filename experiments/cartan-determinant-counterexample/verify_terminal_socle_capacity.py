#!/usr/bin/env python3
"""Replay the D29/G6 terminal projective-socle capacity audit."""

from __future__ import annotations

import argparse
import importlib.metadata
import json
import platform
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_campaign.census import RankTwoProfile  # noqa: E402
from lib.cartan_campaign.route1 import (  # noqa: E402
    ROUTE1_SCHEMA,
    screen_profile_route1,
)
from lib.cartan_campaign.runner import _route1_closure_is_valid  # noqa: E402
from lib.cartan_search.finite_pd import Z3FiltrationSolver  # noqa: E402


EXPECTED_CLOSED = (
    "D29-S019-(4,2)-P106",
    "D29-S019-(4,2)-P175",
    "D29-S019-(4,2)-P200",
    "D29-S019-(4,2)-P209",
    "D29-S022-(5,2)-P66",
    "D29-S043-(4,2)-P421",
    "D29-S043-(4,2)-P689",
    "D29-S043-(4,2)-P792",
    "D29-S047-(5,2)-P563",
)


def _arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        default=Path(
            "data/cartan-determinant-counterexample/"
            "terminal-socle-d29-g6-20260729/baseline-119.json"
        ),
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(
            "data/cartan-determinant-counterexample/"
            "terminal-socle-d29-g6-20260729/production-replay.json"
        ),
    )
    return parser.parse_args()


def main() -> None:
    arguments = _arguments()
    baseline = json.loads(arguments.input.read_text())
    profiles = tuple(
        RankTwoProfile.from_dict(row["profile"])
        for row in baseline["survivors"]
    )
    if len(profiles) != 119 or len({profile.id for profile in profiles}) != 119:
        raise RuntimeError("the baseline must contain 119 distinct profiles")

    solver = Z3FiltrationSolver()
    started = time.perf_counter()
    route_rows = tuple(
        screen_profile_route1(
            profile,
            global_dimension_bound=6,
            audit_prescreen=True,
            z3_solver=solver,
        )
        for profile in profiles
    )
    closed = tuple(
        profile.id
        for profile, route1 in zip(profiles, route_rows, strict=True)
        if route1["decision"] == "closed"
    )
    if closed != EXPECTED_CLOSED:
        raise RuntimeError(
            f"expected closures {EXPECTED_CLOSED}, obtained {closed}"
        )
    if any(route1["schema"] != ROUTE1_SCHEMA for route1 in route_rows):
        raise RuntimeError("a replay row has the wrong Route-1 schema")
    if any(
        not _route1_closure_is_valid(
            route1,
            profile,
            global_dimension_bound=6,
        )
        for profile, route1 in zip(profiles, route_rows, strict=True)
        if route1["decision"] == "closed"
    ):
        raise RuntimeError("a closure failed maintained artifact validation")

    output = {
        "scope": {
            "algebra_dimension": 29,
            "global_dimension_bound": 6,
            "field_of_profile_campaign": "GF(2)",
            "terminal_theorem_field_scope": "any field",
            "profile_filter": "min(arrow_counts)<=2",
            "input_profiles": len(profiles),
        },
        "software": {
            "python": platform.python_version(),
            "z3-solver": importlib.metadata.version("z3-solver"),
            "swiglpk": importlib.metadata.version("swiglpk"),
            "route1_schema": ROUTE1_SCHEMA,
        },
        "deterministic": True,
        "seconds": time.perf_counter() - started,
        "survivor_count": sum(
            route1["decision"] == "survives" for route1 in route_rows
        ),
        "closed_count": len(closed),
        "closed_profiles": list(closed),
        "cross_check_calls": sum(
            int(route1.get("cross_check_calls", 0))
            for route1 in route_rows
        ),
        "rows": [
            {
                "profile": profile.to_dict(),
                "decision": route1["decision"],
                "surviving_terminal_tuples": route1[
                    "surviving_terminal_tuples"
                ],
                "route1": route1 if route1["decision"] == "closed" else None,
            }
            for profile, route1 in zip(profiles, route_rows, strict=True)
        ],
    }
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_text(
        json.dumps(output, indent=2, sort_keys=True) + "\n"
    )
    print(
        f"verified {len(profiles)} profiles: "
        f"{output['closed_count']} closed, "
        f"{output['survivor_count']} survive"
    )


if __name__ == "__main__":
    main()
