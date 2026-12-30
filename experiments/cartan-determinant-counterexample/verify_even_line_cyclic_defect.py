#!/usr/bin/env python3
"""Verify the even line-parent cyclic-defect screen on the D29/G6 residual.

Repository indexing is ``layers[d - 1][s] = h_d(s)``.  If the degree-``2m``
layer has dimensions ``(r, 1)`` in either orientation, the theorem gives

    h_(2m+1)(0) + h_(2m+1)(1) <= r + min(1, B_(m-1)),

where Claim 45 bounds the relevant common cyclic line by

    B_(m-1) = sum_{j < m}
        (2*N**j - h_(2j)(0) - h_(2j)(1) - nu_j(N))

and ``N=h_1(0)h_1(1)``.  This verifier independently evaluates the formula
after the established odd-line closures and checks the maintained certificate
on every residual profile.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import platform
from typing import Iterable

from lib.cartan_rank_two.commutators import (
    rank_two_all_degree_line_child_certificate,
)


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUT = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "backward-saturation-gap-d29-g6-20260729/audit-110-to-101.json"
)
DEFAULT_OUTPUT = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "even-line-cyclic-defect-d29-g6.json"
)

ODD_LINE_CLOSURES = {
    "D29-S039-(3,2)-P434",
    "D29-S039-(3,2)-P461",
    "D29-S039-(3,2)-P662",
    "D29-S039-(3,2)-P672",
    "D29-S043-(4,2)-P799",
}
EXPECTED_CLOSURES = {
    "D29-S039-(3,2)-P447",
    "D29-S039-(3,2)-P612",
    "D29-S043-(4,2)-P748",
    "D29-S043-(4,2)-P801",
}


def _display_path(path: Path) -> str:
    resolved = path.resolve()
    try:
        return str(resolved.relative_to(ROOT))
    except ValueError:
        return str(resolved)


def _totient(value: int) -> int:
    answer = value
    remainder = value
    prime = 2
    while prime * prime <= remainder:
        if remainder % prime == 0:
            while remainder % prime == 0:
                remainder //= prime
            answer -= answer // prime
        prime += 1
    if remainder > 1:
        answer -= answer // remainder
    return answer


def _necklace_dimension(length: int, alphabet_size: int) -> int:
    numerator = sum(
        _totient(divisor) * alphabet_size ** (length // divisor)
        for divisor in range(1, length + 1)
        if length % divisor == 0
    )
    quotient, remainder = divmod(numerator, length)
    if remainder:
        raise AssertionError("necklace dimension was not integral")
    return quotient


def _budget(layers: list[list[int]], arrow_product: int, m: int) -> int:
    return sum(
        2 * arrow_product**degree
        - sum(layers[2 * degree - 1])
        - _necklace_dimension(degree, arrow_product)
        for degree in range(1, m)
    )


def _events(profile: dict[str, object]) -> list[dict[str, object]]:
    layers = profile["layers"]
    arrows = profile["arrows"]
    if not isinstance(layers, list) or not isinstance(arrows, list):
        raise TypeError("profile layers and arrows must be JSON lists")

    arrow_product = int(arrows[0]) * int(arrows[1])
    events = []
    m = 1
    while 2 * m < len(layers):
        even_parent = layers[2 * m - 1]
        odd_child = layers[2 * m]
        if min(even_parent) == 1:
            nonline_dimension = max(even_parent)
            budget = _budget(layers, arrow_product, m)
            if budget < 0:
                raise AssertionError(
                    f"{profile['id']} has a negative prior cyclic budget"
                )
            old_bound = nonline_dimension + 1
            new_bound = nonline_dimension + min(1, budget)
            child_total = sum(odd_child)
            events.append(
                {
                    "profile": profile["id"],
                    "m": m,
                    "even_parent_degree": 2 * m,
                    "even_parent_layer": even_parent,
                    "odd_child_degree": 2 * m + 1,
                    "odd_child_layer": odd_child,
                    "arrow_product": arrow_product,
                    "nonline_parent_dimension": nonline_dimension,
                    "cyclic_trace_budget": budget,
                    "old_total_bound": old_bound,
                    "new_total_bound": new_bound,
                    "odd_child_total": child_total,
                    "old_bound_equality": child_total == old_bound,
                    "closes_profile": child_total > new_bound,
                }
            )
        m += 1
    return events


def _load_profiles(path: Path) -> list[dict[str, object]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if payload["survivor_count"] != 101:
        raise AssertionError("input is not the exact 101-profile D29/G6 residual")
    all_profiles = [
        row["profile"]
        for row in payload["rows"]
        if row["decision"] == "survives"
    ]
    all_ids = [str(profile["id"]) for profile in all_profiles]
    if len(all_profiles) != 101 or len(set(all_ids)) != 101:
        raise AssertionError("input profile scope or uniqueness changed")
    if not ODD_LINE_CLOSURES.issubset(all_ids):
        raise AssertionError("an established odd-line closure is missing")
    profiles = [
        profile
        for profile in all_profiles
        if profile["id"] not in ODD_LINE_CLOSURES
    ]
    ids = [str(profile["id"]) for profile in profiles]
    if len(profiles) != 96 or len(set(ids)) != 96:
        raise AssertionError("post-odd-line profile scope or uniqueness changed")
    return profiles


def _audit_profiles(
    profiles: Iterable[dict[str, object]],
) -> dict[str, object]:
    profiles = list(profiles)
    events = [event for profile in profiles for event in _events(profile)]
    equalities = [event for event in events if event["old_bound_equality"]]
    closures = [event for event in events if event["closes_profile"]]
    closed_ids = {str(event["profile"]) for event in closures}
    if closed_ids != EXPECTED_CLOSURES or len(closures) != len(closed_ids):
        raise AssertionError(
            "independent formula produced unexpected closures: "
            f"{sorted(closed_ids)}"
        )
    if any(
        event["m"] != 2 or event["cyclic_trace_budget"] != 0
        for event in closures
    ):
        raise AssertionError("a closure left the exact m=2, B_1=0 stratum")
    if len(equalities) != 24:
        raise AssertionError(
            f"old-bound equality event census changed to {len(equalities)}"
        )
    equality_profiles = {str(event["profile"]) for event in equalities}
    if len(equality_profiles) != 19:
        raise AssertionError(
            "old-bound equality profile census changed to "
            f"{len(equality_profiles)}"
        )

    integrated_closed_ids = set()
    for profile in profiles:
        layers = profile["layers"]
        if not isinstance(layers, list):
            raise TypeError("profile layers must be a list")
        # Pin the certificate to its 2026-07-29 behavior: the later
        # all-degree transverse line collapse closes many of these
        # profiles at the one-step stage and would mask this comparison.
        certificate = rank_two_all_degree_line_child_certificate(
            layers,
            include_transverse_collapse=False,
        )
        if certificate.violating_bound_coordinates:
            raise AssertionError(
                f"{profile['id']} unexpectedly fails the older one-step screen"
            )
        if certificate.two_step_violating_parent_coordinates:
            raise AssertionError(
                f"{profile['id']} unexpectedly fails the older two-step screen"
            )
        if certificate.odd_line_cyclic_defect_violating_coordinates:
            raise AssertionError(
                f"{profile['id']} was not removed by the odd-line screen"
            )
        if certificate.even_line_cyclic_defect_violating_coordinates:
            integrated_closed_ids.add(str(profile["id"]))
    if integrated_closed_ids != EXPECTED_CLOSURES:
        raise AssertionError(
            "maintained certificate disagrees with the independent formula: "
            f"{sorted(integrated_closed_ids)}"
        )

    return {
        "input_profiles": len(profiles),
        "old_bound_equality_events": len(equalities),
        "old_bound_equality_profiles": len(equality_profiles),
        "new_closure_count": len(closed_ids),
        "remaining_count": len(profiles) - len(closed_ids),
        "new_closure_ids": sorted(closed_ids),
        "closure_certificates": closures,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    arguments = parser.parse_args()

    audit = _audit_profiles(_load_profiles(arguments.input))
    result = {
        "scope": {
            "field_label": "GF(2)",
            "rank": 2,
            "determinant": -1,
            "algebra_dimension": 29,
            "global_dimension_bound": 6,
            "input": _display_path(arguments.input),
            "input_residual": "exact post-odd-line 96-profile residual",
        },
        "theorem_scope": "characteristic-free",
        "qpa_used": False,
        "deterministic": True,
        "python": platform.python_version(),
        "indexing": {
            "profile_layer": "layers[d-1][s] = h_d(s)",
            "even_parent": "layers[2m-1] = (r,1), up to orientation",
            "odd_child": "layers[2m] = (u,v)",
            "arrow_product": "N = arrows[0]*arrows[1]",
        },
        "audit": audit,
    }
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        f"D29/G6 exact residual: {audit['input_profiles']} -> "
        f"{audit['remaining_count']} "
        f"({audit['new_closure_count']} new closures)"
    )
    print(f"wrote {arguments.output}")


if __name__ == "__main__":
    main()
