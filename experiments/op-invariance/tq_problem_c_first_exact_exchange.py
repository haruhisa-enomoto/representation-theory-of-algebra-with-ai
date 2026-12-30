"""First exact aggregate Problem-C exchange.

For the two-chain core shape (2,3)|(), the coupled b-choices 3 and 5 are
the smallest recorded cells for which no vertex relabeling explains
reversal invariance.  This artifact runs every all-fail trajectory with
exact integer arithmetic and repeated-state detection.  Every non-exiting
trajectory in these two cells either dies or enters a period-two cycle, so
there is no iteration cutoff.

It then computes the minimal shadow-antichain profile of every core
occupancy.  The profile multisets differ only in occupancies 3 and 4, and
their signed differences are respectively

    (f_3-f_2)(1-f_5) = 0       for b=3,
    (f_4-f_5)(1-f_3) = 0       for b=5,

because 3 triangle 2 is contained in 5 and 4 triangle 5 is contained in 3.
Thus the exact door-count functions agree for all doors and occupancies.

Run from the repository root:

    uv run python \
      experiments/op-invariance/tq_problem_c_first_exact_exchange.py

Outputs:

    data/op-invariance/tq_problem_c_first_exact_exchange.json
    results/op-invariance/tq_problem_c_first_exact_exchange.md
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
    "tq_problem_c_first_exact_exchange.json"
)
RESULT_OUT = ROOT / "results" / "op-invariance" / (
    "tq_problem_c_first_exact_exchange.md"
)

def side_data(model, bmask):
    arrows = selected_orbit_arrows(model, bmask)
    statuses = Counter()
    profiles = defaultdict(Counter)
    maximum_terminal_step = 0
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
            maximum_terminal_step = max(maximum_terminal_step, step)
            if period:
                periods.add(period)
            if outcome != "exit":
                shadows.append(shadow)
        profiles[deleted.bit_count()][minimal_shadow_profile(shadows)] += 1
    return {
        "trajectory_count": trajectory_count,
        "statuses": dict(sorted(statuses.items())),
        "maximum_terminal_or_repeat_step": maximum_terminal_step,
        "cycle_periods": sorted(periods),
        "profiles": profiles,
    }


def signed_difference(left, right):
    difference = left.copy()
    difference.subtract(right)
    return Counter(
        {profile: coefficient for profile, coefficient in difference.items()
         if coefficient}
    )


def profile_value(profile, door):
    return int(all(shadow & door for shadow in profile))


def profile_key(profile):
    return ",".join(str(shadow) for shadow in profile) or "empty"


def counter_json(counter):
    return {
        profile_key(profile): coefficient
        for profile, coefficient in sorted(counter.items())
    }


def main():
    model = build_model((2, 3), ())
    reverse = rev_model(model)
    assert model["ncw"] == 5
    assert model["Z"] == [1, 3, 4]
    expected = {
        3: {
            3: Counter({(3,): 1, (2, 5): 1, (2,): -1, (3, 5): -1}),
            4: Counter({(3,): 1, (2, 5): 1, (2,): -1, (3, 5): -1}),
        },
        5: {
            3: Counter({(4,): 1, (3, 5): 1, (5,): -1, (3, 4): -1}),
            4: Counter({(4,): 1, (3, 5): 1, (5,): -1, (3, 4): -1}),
        },
    }
    exchange = {
        3: {
            "formula": "(f_3-f_2)(1-f_5)",
            "A": 3,
            "B": 2,
            "C": 5,
        },
        5: {
            "formula": "(f_4-f_5)(1-f_3)",
            "A": 4,
            "B": 5,
            "C": 3,
        },
    }

    cells = {}
    for bmask in (3, 5):
        left = side_data(model, bmask)
        right = side_data(reverse, bmask)
        assert left["trajectory_count"] == right["trajectory_count"] == 48
        assert left["cycle_periods"] in ([], [2])
        assert right["cycle_periods"] in ([], [2])
        differences = {}
        door_differences = {}
        for occupancy in range(model["ncw"] + 1):
            difference = signed_difference(
                left["profiles"][occupancy], right["profiles"][occupancy]
            )
            assert difference == expected[bmask].get(occupancy, Counter())
            differences[str(occupancy)] = counter_json(difference)
            values = [
                sum(
                    coefficient * profile_value(profile, door)
                    for profile, coefficient in difference.items()
                )
                for door in range(1 << len(model["Z"]))
            ]
            assert values == [0] * (1 << len(model["Z"]))
            door_differences[str(occupancy)] = values

        relation = exchange[bmask]
        assert (relation["A"] ^ relation["B"]) & ~relation["C"] == 0
        cells[str(bmask)] = {
            "selected_orbits": [
                i for i in range(len(model["borbs"])) if bmask >> i & 1
            ],
            "forward": {
                key: value
                for key, value in left.items()
                if key != "profiles"
            },
            "reverse": {
                key: value
                for key, value in right.items()
                if key != "profiles"
            },
            "profile_counters_forward": {
                str(s): counter_json(left["profiles"][s])
                for s in range(model["ncw"] + 1)
            },
            "profile_counters_reverse": {
                str(s): counter_json(right["profiles"][s])
                for s in range(model["ncw"] + 1)
            },
            "signed_profile_differences": differences,
            "door_count_differences": door_differences,
            "exchange": relation,
        }

    payload = {
        "scope": {
            "core_shape": {"chains": [2, 3], "cycles": []},
            "core_vertices": model["ncw"],
            "door_indices": len(model["Z"]),
            "door_mask_order": model["Z"],
            "b_masks": [3, 5],
            "all_core_occupancies": 1 << model["ncw"],
            "arithmetic": "exact integers",
            "termination": "death, projective exit, or exact repeated state",
        },
        "tau": {str(key): value for key, value in model["tau"].items()},
        "b_orbits": model["borbs"],
        "cells": cells,
        "verdict": "EXACT DOOR IDENTITIES VERIFIED FOR BOTH CELLS",
    }
    DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n")

    lines = [
        "# First exact aggregate Problem-C exchange",
        "",
        "Core shape `(2,3)|()`, coupled b-masks `3` and `5`.",
        "All `48` source/occupancy trajectories per orientation and cell were",
        "resolved exactly: every run exits, dies, or reaches an exact",
        "period-two state. There is no iteration cutoff.",
        "",
        "| b-mask | forward outcomes | reverse outcomes | max step | exchange |",
        "|---:|---|---|---:|---|",
    ]
    for bmask in (3, 5):
        cell = cells[str(bmask)]
        left = cell["forward"]
        right = cell["reverse"]
        lines.append(
            f"| {bmask} | `{left['statuses']}` | `{right['statuses']}` | "
            f"{max(left['maximum_terminal_or_repeat_step'], right['maximum_terminal_or_repeat_step'])} | "
            f"`{cell['exchange']['formula']}=0` |"
        )
    lines += [
        "",
        "For each cell the profile counters agree at occupancies",
        "`s=0,1,2,5`. At each of `s=3,4`, their signed difference is the",
        "displayed exchange. Exhaustive evaluation at all eight doors gives",
        "zero in every case.",
        "",
        "Verdict: **EXACT DOOR IDENTITIES VERIFIED FOR BOTH CELLS**.",
    ]
    RESULT_OUT.write_text("\n".join(lines) + "\n")
    print(payload["verdict"])


if __name__ == "__main__":
    main()
