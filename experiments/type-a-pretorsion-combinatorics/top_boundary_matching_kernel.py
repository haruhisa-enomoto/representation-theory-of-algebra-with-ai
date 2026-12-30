#!/usr/bin/env python3
"""Exact top-boundary perfect-matching kernel through rank seven.

For a boundary-full rank-r set on 2r cuts, the intervals are canonically a
perfect matching of those cuts.  This script enumerates those matchings
directly, tests image closure by the source/sink-cover criterion, verifies the
linear Catalan count, and compares the alternating count with avoidance of
binary rooted circuits.

Run from the repository root:

    bash tools/uv-run python \
      experiments/type-a-pretorsion-combinatorics/top_boundary_matching_kernel.py
"""

from __future__ import annotations

import json
import platform
from collections import defaultdict
from itertools import combinations
from math import comb
from pathlib import Path

from subcat.type_a_image_closure import (
    interval_modules,
    requirement_support,
    root_requirements,
)


REPO = Path(__file__).resolve().parents[2]
DATA = REPO / "data/type-a-pretorsion-combinatorics/top_boundary_matching_kernel_v1.json"
RESULTS = REPO / "results/type-a-pretorsion-combinatorics/top_boundary_matching_kernel_v1.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/type-a-pretorsion-combinatorics/"
    "top_boundary_matching_kernel.py"
)

Matching = tuple[tuple[int, int], ...]


def perfect_matchings(points: tuple[int, ...]) -> list[Matching]:
    if not points:
        return [()]
    first = points[0]
    out: list[Matching] = []
    for index in range(1, len(points)):
        second = points[index]
        remaining = points[1:index] + points[index + 1 :]
        out.extend(
            ((first, second),) + tail for tail in perfect_matchings(remaining)
        )
    return out


def double_factorial_odd(r: int) -> int:
    value = 1
    for factor in range(1, 2 * r, 2):
        value *= factor
    return value


def word_cover_masks(
    word: str, modules: tuple[tuple[int, int], ...]
) -> tuple[list[int], list[list[int]]]:
    requirements: list[int] = []
    supports: list[list[int]] = []
    for root in modules:
        universe = root_requirements(root, word)
        bit = {item: 1 << index for index, item in enumerate(sorted(universe))}
        requirements.append((1 << len(universe)) - 1)
        supports.append(
            [
                sum(bit[item] for item in requirement_support(module, root, word))
                for module in modules
            ]
        )
    return requirements, supports


def is_nonclosed(
    chosen: tuple[int, ...], requirements: list[int], supports: list[list[int]]
) -> bool:
    chosen_set = set(chosen)
    for root, universe in enumerate(requirements):
        if root in chosen_set:
            continue
        covered = 0
        for premise in chosen:
            covered |= supports[root][premise]
        if covered == universe:
            return True
    return False


def contains_bad_binary_circuit(matching: Matching, word: str) -> bool:
    """Apply Claim 58 to the intervals represented by two matching edges."""
    for (a, b), (c, d) in combinations(matching, 2):
        if c < a:
            a, b, c, d = c, d, a, b
        if a < c < b < d and word[c - 1] == word[b - 1]:
            return True
    return False


def binary_safe_transfer_counts(max_rank: int) -> list[int]:
    """Opener-parity transfer for matchings avoiding bad binary circuits."""
    states: dict[str, int] = {"": 1}
    out: list[int] = []
    for position in range(1, 2 * max_rank + 1):
        parity = str(position % 2)
        next_states: dict[str, int] = defaultdict(int)
        for open_word, multiplicity in states.items():
            # The current position is a new left endpoint.
            next_states[open_word + parity] += multiplicity

            # Or it closes an opener after which no still-open position has
            # the current parity.  This is exactly binary-circuit safety.
            for index in range(len(open_word)):
                if parity not in open_word[index + 1 :]:
                    next_states[
                        open_word[:index] + open_word[index + 1 :]
                    ] += multiplicity
        states = next_states
        if position % 2 == 0:
            out.append(states.get("", 0))
    return out


def rank_record(r: int) -> dict:
    cut_count = 2 * r
    n = cut_count + 1
    matchings = perfect_matchings(tuple(range(1, cut_count + 1)))
    assert len(matchings) == double_factorial_odd(r)

    modules = interval_modules(n)
    module_index = {module: index for index, module in enumerate(modules)}
    chosen_by_matching = [
        tuple(module_index[(left + 1, right)] for left, right in matching)
        for matching in matchings
    ]

    orientation_records = {}
    actual_by_name: dict[str, list[bool]] = {}
    words = {"linear": "L" * cut_count, "bipartite": "LR" * r}
    for name, word in words.items():
        requirements, supports = word_cover_masks(word, modules)
        nonclosed = [
            is_nonclosed(chosen, requirements, supports)
            for chosen in chosen_by_matching
        ]
        actual_by_name[name] = nonclosed
        closed_count = len(matchings) - sum(nonclosed)
        orientation_records[name] = {
            "word": word,
            "image_closed_matchings": closed_count,
            "nonclosed_matchings": sum(nonclosed),
        }

    catalan = comb(2 * r, r) // (r + 1)
    assert orientation_records["linear"]["image_closed_matchings"] == catalan

    bip_word = words["bipartite"]
    binary_unsafe = [
        contains_bad_binary_circuit(matching, bip_word) for matching in matchings
    ]
    assert all(
        not unsafe or nonclosed
        for unsafe, nonclosed in zip(
            binary_unsafe, actual_by_name["bipartite"], strict=True
        )
    )
    higher_circuit_witnesses = [
        [[left, right] for left, right in matching]
        for matching, unsafe, nonclosed in zip(
            matchings,
            binary_unsafe,
            actual_by_name["bipartite"],
            strict=True,
        )
        if nonclosed and not unsafe
    ]
    bip_requirements, bip_supports = word_cover_masks(bip_word, modules)
    ternary_detected = 0
    higher_than_ternary = 0
    for chosen, unsafe, nonclosed in zip(
        chosen_by_matching,
        binary_unsafe,
        actual_by_name["bipartite"],
        strict=True,
    ):
        if unsafe or not nonclosed:
            continue
        has_ternary_circuit = any(
            is_nonclosed(subset, bip_requirements, bip_supports)
            for subset in combinations(chosen, 3)
        )
        ternary_detected += int(has_ternary_circuit)
        higher_than_ternary += int(not has_ternary_circuit)

    return {
        "rank": r,
        "cuts": cut_count,
        "perfect_matchings": len(matchings),
        "catalan": catalan,
        "orientations": orientation_records,
        "bipartite_binary_circuit_safe_matchings": len(matchings)
        - sum(binary_unsafe),
        "bipartite_nonclosed_without_bad_binary_circuit": len(
            higher_circuit_witnesses
        ),
        "bipartite_correction_detected_by_ternary_circuit": ternary_detected,
        "bipartite_nonclosed_without_binary_or_ternary_circuit": (
            higher_than_ternary
        ),
        "higher_circuit_witnesses": higher_circuit_witnesses
        if r <= 5
        else [],
    }


def render(records: list[dict]) -> str:
    lines = [
        "# Top-boundary perfect-matching kernel through rank seven",
        "",
        "Exact source/sink-cover computation on every perfect matching of",
        "`[2r]`; no sampling is used.",
        "",
        "| r | matchings | linear closed | bipartite closed | binary-safe | ternary correction | >3 correction |",
        "|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for record in records:
        lines.append(
            "| {rank} | {perfect_matchings} | {linear} | {bipartite} | "
            "{binary} | {ternary} | {higher} |".format(
                rank=record["rank"],
                perfect_matchings=record["perfect_matchings"],
                linear=record["orientations"]["linear"][
                    "image_closed_matchings"
                ],
                bipartite=record["orientations"]["bipartite"][
                    "image_closed_matchings"
                ],
                binary=record["bipartite_binary_circuit_safe_matchings"],
                ternary=record[
                    "bipartite_correction_detected_by_ternary_circuit"
                ],
                higher=record[
                    "bipartite_nonclosed_without_binary_or_ternary_circuit"
                ],
            )
        )
    lines.extend(
        [
            "",
            "The linear column equals the Catalan number `C_r` in every row.",
            "The ternary column counts bipartite nonclosure missed by Claim 58's",
            "binary crossing criterion but detected by a three-premise subset.",
            "The final column checks whether any remaining matching first fails",
            "at circuit size at least four.",
            "",
            "Command:",
            "",
            f"`{COMMAND}`",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    records = [rank_record(r) for r in range(1, 8)]
    transfer_counts = binary_safe_transfer_counts(len(records))
    assert transfer_counts == [
        record["bipartite_binary_circuit_safe_matchings"] for record in records
    ]
    payload = {
        "name": "top_boundary_matching_kernel_v1",
        "date": "2026-08-12",
        "command": COMMAND,
        "python": platform.python_version(),
        "scope": "every perfect matching of [2r] for 1<=r<=7",
        "method": "Claim 49 exact source/sink-cover criterion",
        "binary_safe_transfer_counts": transfer_counts,
        "records": records,
    }
    DATA.parent.mkdir(parents=True, exist_ok=True)
    RESULTS.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    RESULTS.write_text(render(records), encoding="utf-8")
    print(f"wrote {DATA}")
    print(f"wrote {RESULTS}")


if __name__ == "__main__":
    main()
