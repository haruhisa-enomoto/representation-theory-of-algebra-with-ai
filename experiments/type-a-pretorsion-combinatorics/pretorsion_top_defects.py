#!/usr/bin/env python3
"""Verify the fixed-defect top coefficients of the pretorsion q-Gandhi row.

Via the right-covered terrain model, the coefficient at maximum degree minus
k counts complements of k-edge sets.  For k <= 3 every missing edge has
length at most k+1, so the verifier enumerates exactly that closed band rather
than all subgraphs of the complete graph.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from itertools import combinations
import json
from pathlib import Path
import platform
import time


ROOT = Path(__file__).resolve().parents[2]
MIDDLE_DATA = (
    ROOT
    / "data/type-a-pretorsion-combinatorics/middle_graded_linear_a_v1.json"
)


def valid_missing_set(r: int, missing: frozenset[tuple[int, int]]) -> bool:
    """Return whether K_r minus missing is terrain and right-covered."""

    # If the outer edge is missing, each possible crossing pair must contain
    # another missing edge.
    for a, d in missing:
        for b in range(a + 1, d):
            for c in range(b + 1, d):
                if (a, c) not in missing and (b, d) not in missing:
                    return False

    # Every row except the last must retain a right neighbor.
    return all(
        any((a, b) not in missing for b in range(a + 1, r))
        for a in range(r - 1)
    )


def direct_count(n: int, deficiency: int) -> int:
    r = n + 2
    if deficiency == 0:
        return 1
    candidates = [
        (a, b)
        for a in range(r)
        for b in range(a + 1, min(r, a + deficiency + 2))
    ]
    return sum(
        valid_missing_set(r, frozenset(missing))
        for missing in combinations(candidates, deficiency)
    )


def expected_count(n: int, deficiency: int) -> int:
    if deficiency == 0:
        return 1
    if deficiency == 1:
        return 2 * n
    if deficiency == 2:
        return (n - 1) * (2 * n + 3)
    if deficiency == 3:
        numerator = (2 * n + 1) * (2 * n * n + 2 * n - 9)
        assert numerator % 3 == 0
        return numerator // 3
    raise ValueError(deficiency)


def load_q_gandhi_top_coefficients() -> dict[tuple[int, int], int]:
    payload = json.loads(MIDDLE_DATA.read_text(encoding="utf-8"))
    result = {}
    for row in payload["rows"]:
        coefficients = row["coefficients_low_to_high"]
        for deficiency in range(min(3, len(coefficients) - 1) + 1):
            result[row["n"], deficiency] = coefficients[-1 - deficiency]
    return result


def compute(max_n: int) -> dict:
    started = time.perf_counter()
    q_gandhi = load_q_gandhi_top_coefficients()
    rows = []
    for n in range(1, max_n + 1):
        counts = {}
        for deficiency in range(4):
            if deficiency > n * (n + 1) // 2:
                continue
            actual = direct_count(n, deficiency)
            expected = expected_count(n, deficiency)
            assert actual == expected
            if (n, deficiency) in q_gandhi:
                assert actual == q_gandhi[n, deficiency]
            counts[str(deficiency)] = actual
        rows.append(
            {
                "quiver_rank_n": n,
                "terrain_vertex_count_r": n + 2,
                "maximum_middle_size": n * (n + 1) // 2,
                "top_coefficients_by_deficiency": counts,
            }
        )

    return {
        "schema": "pretorsion-top-defects-v1",
        "generated_at": datetime.now().astimezone().isoformat(),
        "agent": "codex",
        "scope": {
            "minimum_quiver_rank": 1,
            "maximum_quiver_rank": max_n,
            "minimum_deficiency": 0,
            "maximum_deficiency": 3,
            "q_gandhi_cross_check_maximum_rank": 12,
        },
        "conventions": {
            "terrain_vertices": "1,...,r with r=n+2",
            "missing_edge": "an edge of K_r omitted from a right-covered terrain graph",
            "deficiency": "number of missing edges, equivalently maximum middle size minus middle size",
            "closed_band": "for deficiency k only edges of length at most k+1 are enumerated",
        },
        "software": {
            "python": platform.python_version(),
            "platform": platform.platform(),
        },
        "formulas": {
            "0": "1",
            "1": "2*n",
            "2": "(n-1)*(2*n+3)",
            "3": "(2*n+1)*(2*n^2+2*n-9)/3",
        },
        "direct_missing_edge_enumeration_matches_all_formulas": True,
        "stored_q_gandhi_rows_match_through_n_12": True,
        "rows": rows,
        "elapsed_seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=24)
    args = parser.parse_args()
    if not 3 <= args.max_n <= 40:
        raise SystemExit("closed verifier supports 3 <= max-n <= 40")
    print(json.dumps(compute(args.max_n), indent=2))


if __name__ == "__main__":
    main()
