#!/usr/bin/env python3
"""Exact structural and GF(2) cubic-type census for the D31 survivors."""

from __future__ import annotations

import argparse
import collections
import json
import sys
import time
from collections import deque
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    GF2BipartiteCubicLineContext,
    gf2_apply_linear_map,
    gf2_canonical_basis,
    gf2_span,
    gf2_standard_basis,
    gf2_subspaces,
    gf2_tensor_subspace,
)


CONTEXT = GF2BipartiteCubicLineContext((2, 4))
U = gf2_standard_basis(2)
V_SMALL_SUBSPACES = tuple(
    space
    for dimension in (1, 2)
    for space in gf2_subspaces(4, dimension)
)
EXPECTED_CENSUS = {
    "outer_rank_at_most_two_q": 242_175,
    "capacity_passing_q": 675,
    "capacity_passing_q_orbits": 2,
}
EXPECTED_ORBITS = ((1, 45), (2, 630))


def gaussian_binomial(n: int, k: int) -> int:
    if not 0 <= k <= n:
        return 0
    numerator = 1
    denominator = 1
    for index in range(k):
        numerator *= (1 << (n - index)) - 1
        denominator *= (1 << (k - index)) - 1
    return numerator // denominator


def candidate_q() -> set[int]:
    """Return all nonzero q with both outer contraction ranks at most two."""

    answer: set[int] = set()
    for left in V_SMALL_SUBSPACES:
        left_middle = gf2_tensor_subspace(left, U, 2)
        for right in V_SMALL_SUBSPACES:
            ambient = gf2_tensor_subspace(left_middle, right, 4)
            answer.update(gf2_span(ambient))
    answer.discard(0)
    return answer


def forced_p(q: int) -> tuple[int, int, int]:
    e_space, f_space = CONTEXT.q_supports(q)
    u_f = gf2_tensor_subspace(U, f_space, 8)
    e_u = gf2_tensor_subspace(e_space, U, 2)
    forced = gf2_canonical_basis((*u_f, *e_u))
    return len(e_space), len(f_space), len(forced)


def q_orbits(candidates: set[int]) -> tuple[tuple[int, int], ...]:
    remaining = set(candidates)
    records = []
    columns = CONTEXT.q_generator_columns
    while remaining:
        seed = min(remaining)
        orbit = {seed}
        queue = deque((seed,))
        while queue:
            current = queue.popleft()
            for action in columns:
                image = gf2_apply_linear_map(action, current)
                if image not in candidates:
                    raise RuntimeError("the candidate-q set is not invariant")
                if image not in orbit:
                    orbit.add(image)
                    queue.append(image)
        records.append((seed, len(orbit)))
        remaining.difference_update(orbit)
    return tuple(records)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    started = time.perf_counter()
    generated = candidate_q()
    generated_seconds = time.perf_counter() - started
    forced_distribution: collections.Counter[tuple[int, int, int]] = (
        collections.Counter()
    )
    capacity = set()
    for q in generated:
        triple = forced_p(q)
        forced_distribution[triple] += 1
        if triple[2] <= 5:
            capacity.add(q)
    filtered_seconds = time.perf_counter() - started - generated_seconds

    orbit_started = time.perf_counter()
    orbits = q_orbits(capacity)
    orbit_seconds = time.perf_counter() - orbit_started
    orbit_sizes = collections.Counter(size for _seed, size in orbits)

    raw_quadratic_pair_upper = 0
    representative_rows = []
    for q, size in orbits:
        e_rank, f_rank, p_rank = forced_p(q)
        e_choices = gaussian_binomial(8 - e_rank, 3 - e_rank)
        f_choices = gaussian_binomial(8 - f_rank, 6 - f_rank)
        pair_count = e_choices * f_choices
        raw_quadratic_pair_upper += pair_count
        representative_rows.append(
            {
                "q": q,
                "orbit_size": size,
                "e_rank": e_rank,
                "f_rank": f_rank,
                "forced_p_rank": p_rank,
                "raw_e_choices": e_choices,
                "raw_f_choices": f_choices,
                "raw_e_f_pairs": pair_count,
            }
        )

    result = {
        "schema": "rank2-d31-profile-c-cubic-types-gf2-v1",
        "status": "verified-computationally",
        "profile_c_model": {
            "arrows": [2, 4],
            "layers": [[2, 4], [3, 6], [5, 1], [2, 2], [4, 0]],
            "cubic_line_ambient_dimension": 32,
            "arrow_change_group_order": CONTEXT.group_order,
            "outer_rank_at_most_two_q": len(generated),
            "forced_p_rank_distribution": {
                f"{e},{f},{p}": count
                for (e, f, p), count in sorted(
                    forced_distribution.items()
                )
            },
            "capacity_passing_q": len(capacity),
            "capacity_passing_q_orbits": len(orbits),
            "q_orbit_size_distribution": {
                str(size): count
                for size, count in sorted(orbit_sizes.items())
            },
            "raw_e_f_pairs_over_q_orbit_representatives_upper": (
                raw_quadratic_pair_upper
            ),
            "q_orbits": representative_rows,
        },
        "runtime_seconds": {
            "candidate_generation": generated_seconds,
            "forced_capacity_filter": filtered_seconds,
            "orbit_enumeration": orbit_seconds,
            "total": time.perf_counter() - started,
        },
    }
    observed = {
        key: result["profile_c_model"][key] for key in EXPECTED_CENSUS
    }
    if observed != EXPECTED_CENSUS or orbits != EXPECTED_ORBITS:
        raise RuntimeError("the exact profile-C cubic-type census changed")
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                "profile_c_model": {
                    key: value
                    for key, value in result["profile_c_model"].items()
                    if key != "q_orbits"
                },
                "runtime_seconds": result["runtime_seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
