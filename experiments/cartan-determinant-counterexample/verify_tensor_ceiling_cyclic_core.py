#!/usr/bin/env python3
"""Verify the tensor-ceiling cyclic-core screen on the D29/G6 residual.

Repository indexing is ``layers[d - 1][s] = h_d(s)``.  Orient a profile so
that the second arrow space has dimension two.  If the oriented quadratic
boundary has dimension at most three and

    h_3 = h_4 = (2, 2),

then the quartic layer is the full two-state cyclic core.  A run of full
``(2,2)`` children reproduces this core.  This verifier independently applies
the complete proper-child transition table at the first later proper child,
then compares the result with the maintained certificate.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import platform
from typing import Iterable

from lib.cartan_rank_two.commutators import (
    rank_two_tensor_ceiling_cyclic_core_certificate,
)


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUT = (
    ROOT / "data/cartan-determinant-counterexample/"
    "backward-saturation-gap-d29-g6-20260729/audit-110-to-101.json"
)
DEFAULT_OUTPUT = (
    ROOT / "data/cartan-determinant-counterexample/"
    "tensor-ceiling-cyclic-core-d29-g6.json"
)

PRIOR_CLOSURES = {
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
EXPECTED_STRATUM = {
    "D29-S043-(4,2)-P211",
    "D29-S047-(5,2)-P161",
    "D29-S047-(5,2)-P388",
    "D29-S051-(6,2)-P233",
}
EXPECTED_CLOSURES = {
    "D29-S043-(4,2)-P211",
    "D29-S047-(5,2)-P161",
    "D29-S051-(6,2)-P233",
}
EXPECTED_SHARP_SURVIVOR = "D29-S047-(5,2)-P388"


def _display_path(path: Path) -> str:
    resolved = path.resolve()
    try:
        return str(resolved.relative_to(ROOT))
    except ValueError:
        return str(resolved)


def _load_profiles(path: Path) -> list[dict[str, object]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if payload["survivor_count"] != 101:
        raise AssertionError("input is not the exact 101-profile D29/G6 residual")
    all_profiles = [
        row["profile"] for row in payload["rows"] if row["decision"] == "survives"
    ]
    all_ids = [str(profile["id"]) for profile in all_profiles]
    if len(all_profiles) != 101 or len(set(all_ids)) != 101:
        raise AssertionError("input profile scope or uniqueness changed")
    if not PRIOR_CLOSURES.issubset(all_ids):
        raise AssertionError("an established cyclic-defect closure is missing")
    profiles = [
        profile for profile in all_profiles if profile["id"] not in PRIOR_CLOSURES
    ]
    ids = [str(profile["id"]) for profile in profiles]
    if len(profiles) != 92 or len(set(ids)) != 92:
        raise AssertionError("post-cyclic-defect residual is not exactly 92")
    return profiles


def _orientation_rows(
    profile: dict[str, object],
) -> list[tuple[int, list[tuple[int, int]]]]:
    layers_value = profile["layers"]
    if not isinstance(layers_value, list):
        raise TypeError("profile layers must be a JSON list")
    layers = [tuple(int(value) for value in layer) for layer in layers_value]
    rows = []
    for two_dimensional_arrow_source in (0, 1):
        if layers[0][two_dimensional_arrow_source] != 2:
            continue
        oriented = (
            layers
            if two_dimensional_arrow_source == 1
            else [tuple(reversed(layer)) for layer in layers]
        )
        if (
            len(oriented) >= 4
            and oriented[1][0] <= 3
            and oriented[2] == (2, 2)
            and oriented[3] == (2, 2)
        ):
            rows.append((two_dimensional_arrow_source, oriented))
    return rows


def _independent_orientation_decision(
    oriented: list[tuple[int, int]],
) -> tuple[bool, str]:
    first_proper_index = next(
        (index for index in range(4, len(oriented)) if oriented[index] != (2, 2)),
        None,
    )
    if first_proper_index is None:
        return False, "no recorded proper child"

    child = oriented[first_proper_index]
    if any(value > 2 for value in child):
        return True, "proper child exceeds the two-state core"

    next_layer = (
        oriented[first_proper_index + 1]
        if first_proper_index + 1 < len(oriented)
        else None
    )
    following_layer = (
        oriented[first_proper_index + 2]
        if first_proper_index + 2 < len(oriented)
        else None
    )
    if 0 in child:
        if next_layer is not None and next_layer != (0, 0):
            return True, "one zero side forces the next pair to vanish"
        return False, "zero-side transition is feasible"
    if child == (1, 1):
        if next_layer is not None and sum(next_layer) > 1:
            return True, "(1,1) forces next total at most one"
        if following_layer is not None and following_layer != (0, 0):
            return True, "(1,1) forces vanishing two degrees later"
        return False, "(1,1) transition is feasible"
    if child in {(2, 1), (1, 2)}:
        if next_layer is not None and any(value > 1 for value in next_layer):
            return True, "mixed proper child forces next at most (1,1)"
        if next_layer == (1, 1) and following_layer is not None:
            bound = (1, 0) if child == (2, 1) else (0, 1)
            if any(
                value > upper
                for value, upper in zip(
                    following_layer,
                    bound,
                    strict=True,
                )
            ):
                return True, "mixed-(1,1) relay exceeds its oriented bound"
        return False, "mixed proper-child transition is feasible"
    raise AssertionError(f"unexpected proper child {child}")


def _audit_profiles(
    profiles: Iterable[dict[str, object]],
) -> dict[str, object]:
    profiles = list(profiles)
    stratum_ids = set()
    independent_closed_ids = set()
    decisions = []
    for profile in profiles:
        profile_id = str(profile["id"])
        orientation_rows = _orientation_rows(profile)
        if orientation_rows:
            stratum_ids.add(profile_id)
        orientation_decisions = []
        for source, oriented in orientation_rows:
            closes, reason = _independent_orientation_decision(oriented)
            orientation_decisions.append(
                {
                    "two_dimensional_arrow_source": source,
                    "oriented_layers": [list(layer) for layer in oriented],
                    "closes_profile": closes,
                    "reason": reason,
                }
            )
            if closes:
                independent_closed_ids.add(profile_id)
        if orientation_decisions:
            decisions.append(
                {
                    "profile": profile_id,
                    "orientations": orientation_decisions,
                }
            )

    if stratum_ids != EXPECTED_STRATUM:
        raise AssertionError(f"cyclic-core stratum changed: {sorted(stratum_ids)}")
    if independent_closed_ids != EXPECTED_CLOSURES:
        raise AssertionError(
            "independent transition table produced unexpected closures: "
            f"{sorted(independent_closed_ids)}"
        )
    if EXPECTED_SHARP_SURVIVOR in independent_closed_ids:
        raise AssertionError("the sharp mixed relay survivor was closed")

    integrated_closed_ids = {
        str(profile["id"])
        for profile in profiles
        if rank_two_tensor_ceiling_cyclic_core_certificate(
            profile["layers"]
        ).closes_profile
    }
    if integrated_closed_ids != independent_closed_ids:
        raise AssertionError(
            "maintained certificate disagrees with the independent table: "
            f"{sorted(integrated_closed_ids)}"
        )

    return {
        "input_profiles": len(profiles),
        "cyclic_core_stratum_count": len(stratum_ids),
        "cyclic_core_stratum_ids": sorted(stratum_ids),
        "new_closure_count": len(independent_closed_ids),
        "new_closure_ids": sorted(independent_closed_ids),
        "sharp_survivor_id": EXPECTED_SHARP_SURVIVOR,
        "remaining_count": len(profiles) - len(independent_closed_ids),
        "decisions": decisions,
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
            "input_residual": "exact post-cyclic-defect 92-profile residual",
        },
        "theorem_scope": "characteristic-free",
        "qpa_used": False,
        "deterministic": True,
        "python": platform.python_version(),
        "indexing": {
            "profile_layer": "layers[d-1][s] = h_d(s)",
            "standard_orientation": ("the two-dimensional arrow space is source 1"),
            "core_prefix": "h_3=h_4=(2,2), with h_2(0)<=3",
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
