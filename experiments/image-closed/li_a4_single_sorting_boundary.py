#!/usr/bin/env python3
"""Certify the two non-equioriented A4 single-sorting languages.

The alternating orientation is matched exactly to an explicit right-angled
Coxeter sorting word.  For the one-turn orientation this script records the
complete three-circuit language and the small feasible/nonfeasible pattern
used by the general Coxeter obstruction proof.

Run from the repository root:

    bash tools/uv-run python \
      experiments/image-closed/li_a4_single_sorting_boundary.py
"""

from __future__ import annotations

import json
import os
import sys
from collections import Counter
from pathlib import Path

from subcat.coxeter_sorting import (
    right_angled_generators,
    rooted_circuits,
    sorted_supports,
    transport_supports,
)


def find_repo_root(start: Path) -> Path:
    for candidate in (start, *start.parents):
        if (candidate / "pyproject.toml").exists() and (candidate / "AGENTS.md").exists():
            return candidate
    raise RuntimeError("repository root not found")


REPO_ROOT = find_repo_root(Path(os.environ.get("PWD", ".")))
SOURCE = REPO_ROOT / "data/image-closed/li_small_census.json"
DATA_OUT = REPO_ROOT / "data/image-closed/li_a4_single_sorting_boundary.json"
RESULTS_OUT = REPO_ROOT / "results/image-closed/li_a4_single_sorting_boundary.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/image-closed/li_a4_single_sorting_boundary.py"
)
RUN_DATE = "2026-07-20"
INTERVALS = tuple(
    (left, right)
    for left in range(1, 5)
    for right in range(left, 5)
)


def name(index: int) -> str:
    left, right = INTERVALS[index]
    return f"[{left},{right}]"


def target_feasible(case: str) -> frozenset[int]:
    payload = json.loads(SOURCE.read_text())
    row = next(item for item in payload["reports"] if item["case"] == case)
    full = (1 << row["n_ind"]) - 1
    return frozenset(full ^ closed for closed in row["closed_masks"])


def rank_profile(feasible: frozenset[int]) -> list[int]:
    counts = Counter(mask.bit_count() for mask in feasible)
    return [counts[rank] for rank in range(11)]


def circuit_rows(feasible: frozenset[int]) -> list[dict]:
    return [
        {
            "root_index": root,
            "root": name(root),
            "stem_indices": [index for index in range(10) if stem >> index & 1],
            "stem": [name(index) for index in range(10) if stem >> index & 1],
        }
        for stem, root in rooted_circuits(feasible, 10)
    ]


def family_from_circuits(circuits: tuple[tuple[int, int], ...]) -> frozenset[int]:
    return frozenset(
        support
        for support in range(1 << 10)
        if all(not support >> root & 1 or support & stem for stem, root in circuits)
    )


def mask(labels: str) -> int:
    indices = {
        "A": 4,  # [2,2]
        "B": 6,  # [2,4]
        "p": 1,  # [1,2]
        "q": 5,  # [2,3]
        "u": 3,  # [1,4]
        "v": 8,  # [3,4]
    }
    return sum(1 << indices[label] for label in labels)


def one_turn_certificate() -> dict:
    feasible = target_feasible("A4_sink3")
    circuits = rooted_circuits(feasible, 10)
    expected = (
        ((1 << 1) | (1 << 5), 4),
        ((1 << 1) | (1 << 6), 4),
        ((1 << 3) | (1 << 5) | (1 << 8), 6),
    )
    assert circuits == expected
    assert feasible == family_from_circuits(circuits)
    positive = ("Ap", "Bu", "Bq", "Bv", "ABq")
    negative = ("Aq", "AB", "Bp", "ABu", "ABv")
    assert all(mask(word) in feasible for word in positive)
    assert all(mask(word) not in feasible for word in negative)
    assert rank_profile(feasible)[1] == 8
    return {
        "case": "A4_sink3",
        "orientation_representative": "LLR",
        "feasible_count": len(feasible),
        "rank_profile": rank_profile(feasible),
        "rooted_circuits": circuit_rows(feasible),
        "logical_language": [
            "A implies p or q",
            "A implies p or B",
            "B implies u or q or v",
        ],
        "notation": {
            "A": "[2,2]",
            "B": "[2,4]",
            "p": "[1,2]",
            "q": "[2,3]",
            "u": "[1,4]",
            "v": "[3,4]",
        },
        "obstruction_pattern": {
            "feasible": list(positive),
            "infeasible": list(negative),
            "feasible_singletons": 8,
            "word_length": 10,
            "possible_generator_multiplicities": ["3+1^7", "2+2+1^6"],
        },
        "conclusion": "not isomorphic to an Armstrong sorting antimatroid for any Coxeter system",
        "proof_location": "the accompanying permanent theorem note",
    }


def alternating_certificate() -> dict:
    target = target_feasible("A4_zigzag")
    circuits = rooted_circuits(target, 10)
    expected = (
        ((1 << 1) | (1 << 2) | (1 << 6) | (1 << 8), 3),
        ((1 << 2) | (1 << 6), 5),
    )
    assert circuits == expected
    assert target == family_from_circuits(circuits)

    # x,y,p,q,r,s,a,b = 0,...,7.
    word = (0, 1, 2, 3, 4, 1, 5, 0, 6, 7)
    labels = ("x", "y", "p", "q", "r", "y", "s", "x", "a", "b")
    noncommuting = {
        (0, 2),
        (0, 3),
        (0, 4),
        (0, 5),
        (1, 3),
        (1, 4),
    }
    position_to_target = (0, 4, 1, 2, 6, 5, 8, 3, 7, 9)
    generators = right_angled_generators(8, noncommuting)
    sorting_feasible = sorted_supports(word, generators)
    transported = transport_supports(sorting_feasible, position_to_target)
    assert (1 << 10) - 1 in sorting_feasible
    assert transported == target
    return {
        "case": "A4_zigzag",
        "orientation_representative": "LRL",
        "feasible_count": len(target),
        "rank_profile": rank_profile(target),
        "rooted_circuits": circuit_rows(target),
        "coxeter_system": {
            "kind": "right-angled, infinite",
            "generators": ["x", "y", "p", "q", "r", "s", "a", "b"],
            "noncommuting_pairs": [
                ["x", "p"],
                ["x", "q"],
                ["x", "r"],
                ["x", "s"],
                ["y", "q"],
                ["y", "r"],
            ],
            "all_other_distinct_pairs_commute": True,
        },
        "sorting_word": list(labels),
        "position_to_interval": [name(index) for index in position_to_target],
        "exact_subwords_checked": 1 << 10,
        "sorting_feasible_count": len(sorting_feasible),
        "symmetric_difference_with_target": len(transported ^ target),
        "conclusion": "exact Armstrong sorting realization",
        "finite_coxeter_realization": False,
        "finite_obstruction": (
            "the four feasible pairs at root [1,4] force four distinct "
            "noncommuting Coxeter-diagram neighbors"
        ),
    }


def markdown(payload: dict) -> str:
    one_turn = payload["one_turn"]
    alternating = payload["alternating"]
    lines = [
        "# The non-equioriented A4 single-sorting boundary",
        "",
        f"Date: {RUN_DATE}.",
        "",
        "The two symmetry classes behave differently. The alternating orientation is",
        "an exact sorting order for an infinite right-angled Coxeter system; the",
        "one-turn orientation is not a sorting order for any Coxeter system.",
        "The alternating model cannot occur in a finite Coxeter system: its four",
        "feasible root-singleton pairs force a Coxeter-diagram vertex of degree four.",
        "",
        "| orientation | image-feasible sets | rooted circuits | single sorting? |",
        "|---|---:|---:|---|",
        f"| `{one_turn['orientation_representative']}` | {one_turn['feasible_count']} | "
        f"{len(one_turn['rooted_circuits'])} | no |",
        f"| `{alternating['orientation_representative']}` | {alternating['feasible_count']} | "
        f"{len(alternating['rooted_circuits'])} | yes, infinite RACG |",
        "",
        "## Alternating construction",
        "",
        "The word is",
        "",
        f"`{' '.join(alternating['sorting_word'])}`.",
        "",
        "Its noncommuting pairs are "
        f"`{', '.join('-'.join(pair) for pair in alternating['coxeter_system']['noncommuting_pairs'])}`; all other",
        "distinct pairs commute. The exact geometric-representation audit checks all",
        f"{alternating['exact_subwords_checked']} supports and finds symmetric difference "
        f"{alternating['symmetric_difference_with_target']}.",
        "",
        "## One-turn obstruction data",
        "",
        "With `A=[2,2]`, `B=[2,4]`, `p=[1,2]`, `q=[2,3]`, `u=[1,4]`, and",
        "`v=[3,4]`, feasibility is exactly",
        "",
        "`A => (p or q) and (p or B); B => (u or q or v)`.",
        "",
        "The permanent note proves from Armstrong recognition and Coxeter gluing that",
        "no reduced word can have this language. The JSON records the ten local sets",
        "used in that proof.",
        "",
        "## Reproduction",
        "",
        "```bash",
        payload["command"],
        "```",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    payload = {
        "schema": "image_closed_a4_single_sorting_boundary_v1",
        "date": RUN_DATE,
        "command": COMMAND,
        "interval_order": [name(index) for index in range(10)],
        "source_census": str(SOURCE.relative_to(REPO_ROOT)),
        "one_turn": one_turn_certificate(),
        "alternating": alternating_certificate(),
    }
    print(json.dumps(payload, indent=2))
    if "--no-write" not in sys.argv:
        DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n")
        RESULTS_OUT.write_text(markdown(payload))
        print(f"wrote {DATA_OUT}")
        print(f"wrote {RESULTS_OUT}")


if __name__ == "__main__":
    main()
