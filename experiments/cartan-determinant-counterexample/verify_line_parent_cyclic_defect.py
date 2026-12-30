#!/usr/bin/env python3
"""Verify the line-parent cyclic-defect screen on the exact D29/G6 residual.

Repository indexing is ``layers[d - 1][s] = h_d(s)``.  For ``m >= 1`` the
theorem reads the consecutive layers

    layers[2*m - 1] = (dim A, dim C),
    layers[2*m]     = (dim E, dim F),
    layers[2*m + 1] = (u, v).

If ``min(dim E, dim F) = 1`` and ``r = max(dim E, dim F)``, finite global
dimension forces

    u + v <= r + min(1, B_(m-1)),

where Claim 45 gives the cumulative cyclic-trace budget

    B_(m-1) = sum_{j < m}
        (2*N**j - h_(2j)(0) - h_(2j)(1) - nu_j(N))

and ``N=h_1(0)h_1(1)``.  This verifier independently evaluates that formula
and checks the maintained profile certificate on every row.
"""

from __future__ import annotations

import argparse
import collections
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
    "line-parent-cyclic-defect-d29-g6.json"
)

EXPECTED_CLOSURES = {
    "D29-S039-(3,2)-P434",
    "D29-S039-(3,2)-P461",
    "D29-S039-(3,2)-P662",
    "D29-S039-(3,2)-P672",
    "D29-S043-(4,2)-P799",
}
EXPECTED_EQUALITY_EVENTS_BY_NEXT_DEGREE = {6: 35, 8: 2}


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
    while 2 * m + 1 < len(layers):
        previous_even = layers[2 * m - 1]
        line_parent = layers[2 * m]
        next_even = layers[2 * m + 1]
        if min(line_parent) == 1:
            nonline_dimension = max(line_parent)
            budget = _budget(layers, arrow_product, m)
            if budget < 0:
                raise AssertionError(
                    f"{profile['id']} has a negative prior cyclic budget"
                )
            old_bound = nonline_dimension + 1
            new_bound = nonline_dimension + min(1, budget)
            next_total = sum(next_even)
            events.append(
                {
                    "profile": profile["id"],
                    "m": m,
                    "previous_even_degree": 2 * m,
                    "previous_even_layer": previous_even,
                    "line_parent_degree": 2 * m + 1,
                    "line_parent_layer": line_parent,
                    "next_even_degree": 2 * m + 2,
                    "next_even_layer": next_even,
                    "arrow_product": arrow_product,
                    "nonline_parent_dimension": nonline_dimension,
                    "cyclic_trace_budget": budget,
                    "old_total_bound": old_bound,
                    "new_total_bound": new_bound,
                    "next_even_total": next_total,
                    "old_bound_equality": next_total == old_bound,
                    "closes_profile": next_total > new_bound,
                }
            )
        m += 1
    return events


def _load_profiles(path: Path) -> list[dict[str, object]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if payload["survivor_count"] != 101:
        raise AssertionError("input is not the exact 101-profile D29/G6 residual")
    profiles = [
        row["profile"]
        for row in payload["rows"]
        if row["decision"] == "survives"
    ]
    ids = [str(profile["id"]) for profile in profiles]
    if len(profiles) != 101 or len(set(ids)) != 101:
        raise AssertionError("input profile scope or uniqueness changed")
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

    equality_degrees = dict(
        sorted(
            collections.Counter(
                int(event["next_even_degree"]) for event in equalities
            ).items()
        )
    )
    if equality_degrees != EXPECTED_EQUALITY_EVENTS_BY_NEXT_DEGREE:
        raise AssertionError(
            f"old-bound equality census changed to {equality_degrees}"
        )
    if len({str(event["profile"]) for event in equalities}) != 36:
        raise AssertionError("old-bound equality profile census changed")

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
            integrated_closed_ids.add(str(profile["id"]))
    if integrated_closed_ids != EXPECTED_CLOSURES:
        raise AssertionError(
            "maintained certificate disagrees with the independent formula: "
            f"{sorted(integrated_closed_ids)}"
        )

    return {
        "input_profiles": len(profiles),
        "old_bound_equality_events": len(equalities),
        "old_bound_equality_profiles": len(
            {str(event["profile"]) for event in equalities}
        ),
        "old_bound_equality_events_by_next_degree": {
            str(degree): count
            for degree, count in equality_degrees.items()
        },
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
            "input_residual": "complete current one/two-arrow residual",
        },
        "theorem_scope": "characteristic-free",
        "qpa_used": False,
        "deterministic": True,
        "python": platform.python_version(),
        "indexing": {
            "profile_layer": "layers[d-1][s] = h_d(s)",
            "previous_even": "layers[2m-1] = (dim A, dim C)",
            "line_parent": "layers[2m] = (dim E, dim F)",
            "next_even": "layers[2m+1] = (u,v)",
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
