#!/usr/bin/env python3
"""Verify the all-degree transverse line collapse on the D29/G6 residual.

Repository indexing is ``layers[d - 1][s] = h_d(s)``.  For every degree
``n >= 3`` whose layer has dimensions ``(r, 1)`` in either orientation, the
all-degree transverse line collapse gives

    h_(n+1)(0) + h_(n+1)(1) <= r,

because finite global dimension forces the degree-two quotient-dual pair to
be transverse (``c_1 <= B_0 = 0`` through Claims 45 and 53) and a violating
line parent would be fully periodic, contradicting transversality at its
adjacent slices.  This verifier independently applies the inequality to the
exact 89-profile post-cyclic-defect post-tensor-ceiling residual and checks
the maintained certificate on every profile.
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
    "all-degree-transverse-line-collapse-d29-g6.json"
)

CYCLIC_DEFECT_CLOSURES = {
    "D29-S039-(3,2)-P434",
    "D29-S039-(3,2)-P447",
    "D29-S039-(3,2)-P461",
    "D29-S039-(3,2)-P612",
    "D29-S039-(3,2)-P662",
    "D29-S039-(3,2)-P672",
    "D29-S043-(4,2)-P748",
    "D29-S043-(4,2)-P799",
    "D29-S043-(4,2)-P801",
}
TENSOR_CEILING_CLOSURES = {
    "D29-S043-(4,2)-P211",
    "D29-S047-(5,2)-P161",
    "D29-S051-(6,2)-P233",
}
EXPECTED_CLOSURES = {
    "D29-S019-(4,2)-P83",
    "D29-S039-(3,2)-P242",
    "D29-S039-(3,2)-P245",
    "D29-S039-(3,2)-P277",
    "D29-S043-(4,2)-P233",
    "D29-S043-(4,2)-P277",
    "D29-S043-(4,2)-P301",
    "D29-S043-(4,2)-P304",
    "D29-S043-(4,2)-P412",
    "D29-S043-(4,2)-P426",
    "D29-S043-(4,2)-P439",
    "D29-S043-(4,2)-P558",
    "D29-S043-(4,2)-P591",
    "D29-S043-(4,2)-P608",
    "D29-S043-(4,2)-P618",
    "D29-S043-(4,2)-P684",
    "D29-S043-(4,2)-P698",
    "D29-S043-(4,2)-P706",
    "D29-S043-(4,2)-P715",
    "D29-S047-(5,2)-P211",
    "D29-S047-(5,2)-P279",
    "D29-S047-(5,2)-P292",
    "D29-S047-(5,2)-P301",
    "D29-S047-(5,2)-P416",
    "D29-S047-(5,2)-P426",
    "D29-S047-(5,2)-P482",
    "D29-S047-(5,2)-P490",
    "D29-S047-(5,2)-P499",
    "D29-S047-(5,2)-P570",
    "D29-S051-(6,2)-P285",
    "D29-S051-(6,2)-P294",
    "D29-S051-(6,2)-P347",
}


def _display_path(path: Path) -> str:
    resolved = path.resolve()
    try:
        return str(resolved.relative_to(ROOT))
    except ValueError:
        return str(resolved)


def _events(profile: dict[str, object]) -> list[dict[str, object]]:
    layers = profile["layers"]
    if not isinstance(layers, list):
        raise TypeError("profile layers must be a JSON list")
    events = []
    for degree in range(3, len(layers) + 1):
        layer = layers[degree - 1]
        if min(layer) != 1:
            continue
        nonline_dimension = max(layer)
        next_layer = layers[degree] if degree < len(layers) else [0, 0]
        child_total = int(next_layer[0]) + int(next_layer[1])
        events.append(
            {
                "profile": profile["id"],
                "line_degree": degree,
                "line_layer": layer,
                "next_degree": degree + 1,
                "next_layer": next_layer,
                "nonline_parent_dimension": nonline_dimension,
                "old_total_bound": nonline_dimension + 1,
                "new_total_bound": nonline_dimension,
                "next_total": child_total,
                "old_bound_equality": (
                    child_total == nonline_dimension + 1
                ),
                "closes_profile": child_total > nonline_dimension,
            }
        )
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
    established = CYCLIC_DEFECT_CLOSURES | TENSOR_CEILING_CLOSURES
    if not established.issubset(all_ids):
        raise AssertionError("an established closure is missing from the input")
    profiles = [
        profile
        for profile in all_profiles
        if profile["id"] not in established
    ]
    if len(profiles) != 89:
        raise AssertionError("post-established residual is not 89 profiles")
    return profiles


def _audit_profiles(
    profiles: Iterable[dict[str, object]],
) -> dict[str, object]:
    profiles = list(profiles)
    events = [event for profile in profiles for event in _events(profile)]
    closures = [event for event in events if event["closes_profile"]]
    closed_ids = {str(event["profile"]) for event in closures}
    if closed_ids != EXPECTED_CLOSURES:
        raise AssertionError(
            "independent formula produced unexpected closures: "
            f"{sorted(closed_ids)}"
        )
    equalities = [event for event in events if event["old_bound_equality"]]
    closure_events_by_degree: dict[int, int] = {}
    for event in closures:
        degree = int(event["line_degree"])
        closure_events_by_degree[degree] = (
            closure_events_by_degree.get(degree, 0) + 1
        )

    integrated_closed_ids = set()
    for profile in profiles:
        layers = profile["layers"]
        if not isinstance(layers, list):
            raise TypeError("profile layers must be a list")
        certificate = rank_two_all_degree_line_child_certificate(layers)
        legacy = rank_two_all_degree_line_child_certificate(
            layers,
            include_transverse_collapse=False,
        )
        if legacy.closes_profile:
            raise AssertionError(
                f"{profile['id']} unexpectedly fails a pre-collapse screen"
            )
        if certificate.closes_profile:
            if not certificate.violating_bound_coordinates:
                raise AssertionError(
                    f"{profile['id']} closes outside the one-step stage"
                )
            integrated_closed_ids.add(str(profile["id"]))
    if integrated_closed_ids != EXPECTED_CLOSURES:
        raise AssertionError(
            "maintained certificate disagrees with the independent formula: "
            f"{sorted(integrated_closed_ids)}"
        )

    return {
        "input_profiles": len(profiles),
        "line_transition_events": len(events),
        "old_bound_equality_events": len(equalities),
        "new_closure_count": len(closed_ids),
        "remaining_count": len(profiles) - len(closed_ids),
        "closure_events_by_line_degree": {
            str(degree): count
            for degree, count in sorted(closure_events_by_degree.items())
        },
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
            "input_residual": (
                "exact 89-profile residual after the odd-line, even-line, "
                "and tensor-ceiling closures"
            ),
        },
        "theorem_scope": "characteristic-free",
        "qpa_used": False,
        "deterministic": True,
        "python": platform.python_version(),
        "indexing": {
            "profile_layer": "layers[d-1][s] = h_d(s)",
            "line_parent": "layers[n-1] = (r,1), up to orientation, n>=3",
            "next_layer": "layers[n] = (u,v)",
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
