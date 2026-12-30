#!/usr/bin/env python3
"""Verify the reduced defect-history model for stable Newton coefficients.

For fixed q-defect k, a reversed q-Gandhi history has a zero-state prefix
followed by a bounded positive-state suffix.  In stable rank n=k-1+L, every
binomial choice in the suffix and every late prefix slot contains a common
L-element free label set plus a bounded buffer.  The Newton coefficient
a[k,j] counts histories on j free labels in which every label is used.

The implementation counts these surjective reduced histories by ordinary
inclusion-exclusion on the free labels.  The mathematical model itself is
positive; inclusion-exclusion is only the efficient counting algorithm.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from functools import lru_cache
import json
from math import comb
from pathlib import Path
import platform
import time


ROOT = Path(__file__).resolve().parents[2]
STABILITY_DATA = (
    ROOT
    / "data/type-a-pretorsion-combinatorics/pretorsion_top_stability_v1.json"
)


def weak_composition_count(slots: int, total: int) -> int:
    if total == 0:
        return 1
    if slots == 0:
        return 0
    return comb(slots + total - 1, total)


@lru_cache(maxsize=None)
def zero_prefix_row(defect: int) -> tuple[int, ...]:
    """Coefficients of product_(i=1)^(defect-1)(1+z+...+z^i)."""

    row = [1] + [0] * defect
    for bound in range(1, defect):
        out = [0] * (defect + 1)
        for old, value in enumerate(row):
            for increment in range(min(bound, defect - old) + 1):
                out[old + increment] += value
        row = out
    return tuple(row)


def suffix_skeletons(defect: int):
    """Yield all nondecreasing positive-state suffixes of total defect <= k."""

    yield ()

    def extend(
        items: tuple[tuple[int, int], ...],
        state: int,
        total: int,
    ):
        if items:
            yield items
        remaining = defect - total
        for new_state in range(max(1, state), remaining + 1):
            for increment in range(new_state, remaining + 1):
                yield from extend(
                    items + ((new_state, increment),),
                    new_state,
                    total + increment,
                )

    yield from extend((), 0, 0)


def histories_using_available_labels(
    defect: int,
    skeleton: tuple[tuple[int, int], ...],
    available_labels: int,
) -> int:
    """Count skeleton decorations using only the given free-label set."""

    length = len(skeleton)
    suffix_defect = sum(increment for _state, increment in skeleton)
    prefix_defect = defect - suffix_defect
    prefix_buffer = suffix_defect - length

    if prefix_defect == 0:
        result = 1
    else:
        result = sum(
            early_count
            * weak_composition_count(
                available_labels + prefix_buffer,
                prefix_defect - early_defect,
            )
            for early_defect, early_count in enumerate(
                zero_prefix_row(prefix_defect)
            )
        )

    old_state = 0
    for step, (state, increment) in enumerate(skeleton, start=1):
        rise = state - old_state
        transition_buffer = (
            defect - 1 - length + step - increment + rise
        )
        assert transition_buffer >= 0
        result *= comb(available_labels + transition_buffer, rise)
        old_state = state
    return result


def reduced_history_count(defect: int, free_labels: int) -> int:
    """Count reduced histories in which every free label is used."""

    return sum(
        sum(
            (-1) ** (free_labels - available)
            * comb(free_labels, available)
            * histories_using_available_labels(defect, skeleton, available)
            for available in range(free_labels + 1)
        )
        for skeleton in suffix_skeletons(defect)
    )


def compute(max_k: int) -> dict:
    started = time.perf_counter()
    stability = json.loads(STABILITY_DATA.read_text(encoding="utf-8"))
    expected = {
        row["deficiency_k"]: row["coefficients_low_to_high_j"]
        for row in stability["newton_rows"]
    }

    rows = []
    for defect in range(1, max_k + 1):
        counts = [
            reduced_history_count(defect, free_labels)
            for free_labels in range(defect + 1)
        ]
        assert counts == expected[defect]
        assert counts[-1] == 2**defect
        if defect >= 2:
            assert counts[-2] == 7 * (defect - 1) * 2 ** (defect - 2)
            assert (
                32 * counts[-3]
                == 2**defect * (defect - 2) * (49 * defect - 27)
            )
        if defect >= 3:
            assert (
                384 * counts[-4]
                == 2**defect
                * (7 * defect - 11)
                * (49 * defect * defect - 151 * defect + 36)
            )
        rows.append(
            {
                "deficiency_k": defect,
                "suffix_skeleton_count": sum(
                    1 for _ in suffix_skeletons(defect)
                ),
                "reduced_counts_by_free_label_count_j": counts,
                "top_coefficient_binary_subsets": counts[-1],
                "first_subdiagonal": counts[-2] if defect >= 2 else None,
            }
        )

    return {
        "schema": "pretorsion-reduced-defect-histories-v1",
        "generated_at": datetime.now().astimezone().isoformat(),
        "agent": "codex",
        "method": "finite positive reduced-history model, counted by inclusion-exclusion on used free labels",
        "scope": {
            "minimum_deficiency": 1,
            "maximum_deficiency": max_k,
        },
        "software": {
            "python": platform.python_version(),
            "platform": platform.platform(),
        },
        "assertions": {
            "reduced_history_rows_equal_stored_newton_rows": True,
            "a_k_k_equals_2_to_k": True,
            "a_k_k_minus_1_equals_7_k_minus_1_2_to_k_minus_2": True,
            "fixed_codimension_2_formula_matches_in_scope": True,
            "fixed_codimension_3_formula_matches_in_scope": True,
        },
        "rows": rows,
        "elapsed_seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-k", type=int, default=10)
    args = parser.parse_args()
    if not 2 <= args.max_k <= 12:
        raise SystemExit("use 2 <= max-k <= 12")
    print(json.dumps(compute(args.max_k), indent=2))


if __name__ == "__main__":
    main()
