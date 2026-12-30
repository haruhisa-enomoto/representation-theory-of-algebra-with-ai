"""Two all-length coupled Problem-C families by silent-top extension.

For the two-chain shape (2,L)|(), let

    O0 = {(0,3),(1,4),(2,0),(3,1)},
    O1 = {(0,4),(1,5),(3,0),(4,1)}  (truncated when L=3),
    F  = {(0,2),(1,3),(2,1)}.

This artifact verifies the exact finite bases for the coupled families
O0 union O1 and O0 union F.  It also checks the one-step polynomial
factorization after the selected arrows have become disjoint from the top
of the long chain.  A separate mathematical argument shows that every
further extension multiplies both orientations by

    1 + x [the new singleton door is open].

All base trajectories use exact integer arithmetic and repeated-state
detection; there is no iteration cutoff.

Run from the repository root:

    uv run python \
      experiments/op-invariance/tq_problem_c_silent_top_families.py

Outputs:

    data/op-invariance/tq_problem_c_silent_top_families.json
    results/op-invariance/tq_problem_c_silent_top_families.md
"""
from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

from subcat.tq_exact_allfail import (
    exact_allfail_until_repeat,
    minimal_shadow_profile,
    selected_orbit_arrows,
)

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments" / "op-invariance"))

from tq_core_allfail_engine import rev_model
from tq_core_reduction_theorem import build_model

DATA_OUT = ROOT / "data" / "op-invariance" / (
    "tq_problem_c_silent_top_families.json"
)
RESULT_OUT = ROOT / "results" / "op-invariance" / (
    "tq_problem_c_silent_top_families.md"
)

O0 = frozenset({(0, 3), (1, 4), (2, 0), (3, 1)})
O1_FULL = frozenset({(0, 4), (1, 5), (3, 0), (4, 1)})
FOOT = frozenset({(0, 2), (1, 3), (2, 1)})


def orbit_index(model, orbit):
    matches = [
        index
        for index, candidate in enumerate(model["borbs"])
        if frozenset(candidate) == orbit
    ]
    assert len(matches) == 1
    return matches[0]


def family_mask(model, family):
    first = orbit_index(model, O0)
    if family == "near":
        second_orbit = O1_FULL & frozenset(
            (start, end)
            for start, end in O1_FULL
            if start < model["ncw"] and end < model["ncw"]
        )
    elif family == "foot":
        second_orbit = FOOT
    else:
        raise ValueError(family)
    second = orbit_index(model, second_orbit)
    return (1 << first) | (1 << second)


def side_profiles(model, bmask):
    arrows = selected_orbit_arrows(model, bmask)
    profiles = defaultdict(Counter)
    statuses = Counter()
    max_step = 0
    periods = set()
    trajectory_count = 0
    for deleted in range(1 << model["ncw"]):
        shadows = []
        for source in model["Z"]:
            if not (deleted >> source & 1):
                continue
            outcome, shadow, step, period = exact_allfail_until_repeat(
                model, arrows, deleted, source
            )
            trajectory_count += 1
            statuses[outcome] += 1
            max_step = max(max_step, step)
            if period:
                periods.add(period)
            if outcome != "exit":
                shadows.append(shadow)
        profiles[deleted.bit_count()][minimal_shadow_profile(shadows)] += 1
    return {
        "profiles": profiles,
        "statuses": dict(sorted(statuses.items())),
        "max_step": max_step,
        "periods": sorted(periods),
        "trajectory_count": trajectory_count,
    }


def door_counts(side, nz, ncw):
    counts = [[0] * (1 << nz) for _ in range(ncw + 1)]
    for occupancy in range(ncw + 1):
        for profile, multiplicity in side["profiles"][occupancy].items():
            for door in range(1 << nz):
                if all(shadow & door for shadow in profile):
                    counts[occupancy][door] += multiplicity
    return counts


def signed_profile_summary(left, right, ncw):
    out = {}
    for occupancy in range(ncw + 1):
        difference = left["profiles"][occupancy].copy()
        difference.subtract(right["profiles"][occupancy])
        difference = {
            ",".join(map(str, profile)) or "empty": coefficient
            for profile, coefficient in sorted(difference.items())
            if coefficient
        }
        if difference:
            out[str(occupancy)] = difference
    return out


def exact_cell(length, family):
    model = build_model((2, length), ())
    reverse = rev_model(model)
    bmask = family_mask(model, family)
    forward = side_profiles(model, bmask)
    backward = side_profiles(reverse, bmask)
    forward_counts = door_counts(forward, len(model["Z"]), model["ncw"])
    backward_counts = door_counts(backward, len(model["Z"]), model["ncw"])
    assert forward_counts == backward_counts
    return {
        "length": length,
        "family": family,
        "bmask": bmask,
        "selected_orbits": [
            index
            for index in range(len(model["borbs"]))
            if bmask >> index & 1
        ],
        "arrows": selected_orbit_arrows(model, bmask),
        "forward": {
            key: value for key, value in forward.items() if key != "profiles"
        },
        "reverse": {
            key: value for key, value in backward.items() if key != "profiles"
        },
        "signed_profile_difference": signed_profile_summary(
            forward, backward, model["ncw"]
        ),
        "door_counts": forward_counts,
    }


def verify_extension(family, base_length):
    old_model = build_model((2, base_length), ())
    new_model = build_model((2, base_length + 1), ())
    old_mask = family_mask(old_model, family)
    new_mask = family_mask(new_model, family)
    old_arrows = selected_orbit_arrows(old_model, old_mask)
    new_arrows = selected_orbit_arrows(new_model, new_mask)
    assert sorted(old_arrows) == sorted(new_arrows)
    old_top = old_model["ncw"] - 1
    assert all(old_top not in arrow for arrow in old_arrows)

    checks = 0
    orientation_rows = {}
    for orientation in ("forward", "reverse"):
        old_side_model = (
            old_model if orientation == "forward" else rev_model(old_model)
        )
        new_side_model = (
            new_model if orientation == "forward" else rev_model(new_model)
        )
        old_side = side_profiles(old_side_model, old_mask)
        new_side = side_profiles(new_side_model, new_mask)
        old_counts = door_counts(
            old_side, len(old_model["Z"]), old_model["ncw"]
        )
        new_counts = door_counts(
            new_side, len(new_model["Z"]), new_model["ncw"]
        )
        for door in range(1 << len(new_model["Z"])):
            old_door = door & ((1 << len(old_model["Z"])) - 1)
            new_door_open = door >> len(old_model["Z"]) & 1
            for occupancy in range(new_model["ncw"] + 1):
                expected = (
                    old_counts[occupancy][old_door]
                    if occupancy < len(old_counts)
                    else 0
                )
                if new_door_open and occupancy:
                    expected += old_counts[occupancy - 1][old_door]
                assert new_counts[occupancy][door] == expected
                checks += 1
        orientation_rows[orientation] = {
            "old_statuses": old_side["statuses"],
            "new_statuses": new_side["statuses"],
        }
    return {
        "family": family,
        "base_length": base_length,
        "extended_length": base_length + 1,
        "coefficient_door_checks": checks,
        "factor": "1+x*[new singleton door is open]",
        "orientations": orientation_rows,
    }


def main():
    base_specs = [
        ("near", 3),
        ("near", 4),
        ("near", 5),
        ("foot", 3),
        ("foot", 4),
    ]
    cells = [exact_cell(length, family) for family, length in base_specs]
    extensions = [
        verify_extension("near", 5),
        verify_extension("foot", 4),
    ]
    payload = {
        "families": {
            "near": {
                "selected_arrows": "O0 union O1",
                "all_lengths": "L>=3",
                "stable_silent_top_from": 5,
            },
            "foot": {
                "selected_arrows": "O0 union F",
                "all_lengths": "L>=3",
                "stable_silent_top_from": 4,
            },
        },
        "orbits": {
            "O0": sorted(O0),
            "O1_full": sorted(O1_FULL),
            "F": sorted(FOOT),
        },
        "exact_base_cells": cells,
        "extension_checks": extensions,
        "verdict": "EXACT BASES AND SILENT-TOP FACTORIZATIONS VERIFIED",
    }
    DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n")

    lines = [
        "# Two all-length coupled Problem-C families",
        "",
        "Exact finite bases and the silent-top extension factor were verified",
        "for the `(2,L)|()` families `O0 union O1` and `O0 union F`.",
        "Every base trajectory uses exact integer arithmetic and terminal or",
        "repeated-state detection; there is no iteration cutoff.",
        "",
        "| family | L | b-mask | trajectories/orientation | max step | periods |",
        "|---|---:|---:|---:|---:|---|",
    ]
    for cell in cells:
        lines.append(
            f"| {cell['family']} | {cell['length']} | {cell['bmask']} | "
            f"{cell['forward']['trajectory_count']} | "
            f"{max(cell['forward']['max_step'], cell['reverse']['max_step'])} | "
            f"`{sorted(set(cell['forward']['periods']) | set(cell['reverse']['periods']))}` |"
        )
    lines += [
        "",
        "Once the old top is arrow-isolated, extending the long chain",
        "multiplies both orientation polynomials by",
        "`1+x*[new singleton door is open]`. The artifact checked the full",
        "coefficient/door factorization at the first stable extension in",
        "both orientations.",
        "",
        "Together with the silent-top lemma, these bases prove the exact",
        "Problem-C door identity for both families at every `L>=3`.",
    ]
    RESULT_OUT.write_text("\n".join(lines) + "\n")
    print(payload["verdict"])


if __name__ == "__main__":
    main()
