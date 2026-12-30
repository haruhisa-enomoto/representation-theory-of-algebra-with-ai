#!/usr/bin/env python3
"""Replay gap-forced backward saturation on the exact D29/G6 residual."""

from __future__ import annotations

import argparse
import json
import platform
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_campaign.census import RankTwoProfile  # noqa: E402
from lib.cartan_campaign.route1 import ROUTE1_SCHEMA  # noqa: E402
from lib.cartan_rank_two import (  # noqa: E402
    rank_two_backward_saturation_certificate,
)


EXPECTED_CLOSED = (
    "D29-S039-(3,2)-P43",
    "D29-S039-(3,2)-P227",
    "D29-S039-(3,2)-P278",
    "D29-S039-(3,2)-P593",
    "D29-S043-(4,2)-P45",
    "D29-S043-(4,2)-P212",
    "D29-S043-(4,2)-P414",
    "D29-S043-(4,2)-P539",
    "D29-S043-(4,2)-P686",
)


def _arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        default=Path(
            "data/cartan-determinant-counterexample/"
            "terminal-socle-d29-g6-20260729/production-replay.json"
        ),
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(
            "data/cartan-determinant-counterexample/"
            "backward-saturation-gap-d29-g6-20260729/"
            "audit-110-to-101.json"
        ),
    )
    return parser.parse_args()


def main() -> None:
    arguments = _arguments()
    prior = json.loads(arguments.input.read_text())
    profiles = tuple(
        RankTwoProfile.from_dict(row["profile"])
        for row in prior["rows"]
        if row["decision"] == "survives"
    )
    if len(profiles) != 110 or len({profile.id for profile in profiles}) != 110:
        raise RuntimeError("the input must contain 110 distinct survivors")

    certificates = tuple(
        rank_two_backward_saturation_certificate(profile.layers)
        for profile in profiles
    )
    closed = tuple(
        profile.id
        for profile, certificate in zip(profiles, certificates, strict=True)
        if certificate.closes_profile
    )
    if closed != EXPECTED_CLOSED:
        raise RuntimeError(
            f"expected closures {EXPECTED_CLOSED}, obtained {closed}"
        )

    output = {
        "scope": {
            "algebra_dimension": 29,
            "global_dimension_bound": 6,
            "field_of_profile_campaign": "GF(2)",
            "theorem_field_scope": "any field",
            "profile_filter": "min(arrow_counts)<=2",
            "input_profiles": len(profiles),
        },
        "software": {
            "python": platform.python_version(),
            "route1_schema": ROUTE1_SCHEMA,
            "certificate_api": (
                "rank_two_backward_saturation_certificate"
            ),
        },
        "deterministic": True,
        "closed_count": len(closed),
        "survivor_count": len(profiles) - len(closed),
        "closed_profiles": list(closed),
        "rows": [
            {
                "profile": profile.to_dict(),
                "decision": (
                    "closed" if certificate.closes_profile else "survives"
                ),
                "certificate": (
                    certificate.to_dict()
                    if certificate.closes_profile
                    else None
                ),
            }
            for profile, certificate in zip(
                profiles,
                certificates,
                strict=True,
            )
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
