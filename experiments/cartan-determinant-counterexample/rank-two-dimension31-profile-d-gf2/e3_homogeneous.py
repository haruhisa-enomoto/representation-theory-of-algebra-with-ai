#!/usr/bin/env python3
"""Exact profile-D homogeneous flags for cubic tensors of e-rank three."""

from __future__ import annotations

import argparse
import collections
import json
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    GF2BipartiteCubicLineContext,
    gf2_apply_linear_map,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_canonical_basis,
    gf2_is_subspace,
    gf2_minimal_bipartite_relation_layers,
    gf2_standard_basis,
    gf2_subspaces_containing,
    gf2_tensor_subspace,
)
from lib.cartan_rank_two.gf2 import (  # noqa: E402
    gf2_invertible_column_matrices,
)


CONTEXT = GF2BipartiteCubicLineContext((2, 4))
X = gf2_standard_basis(2)
A = (1,)
IDENTITY_V = gf2_standard_basis(4)


def fixed_pair_stabilizers(
    q_values: set[int],
) -> dict[int, tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]]:
    """Find all stabilizers using a shared fast pass through the 40,320 group."""

    answer: dict[
        int,
        list[tuple[tuple[int, ...], tuple[int, ...]]],
    ] = {q: [] for q in q_values}
    gu_values = tuple(
        gu
        for gu in gf2_invertible_column_matrices(2)
        if gf2_apply_linear_map(gu, 1) == 1
    )
    if len(gu_values) != 2:
        raise RuntimeError("unexpected stabilizer of a in GL(2,2)")

    for gu in gu_values:
        for gv in gf2_invertible_column_matrices(4):
            columns = CONTEXT.action_columns(gu, gv, 1, 3)
            # Applying only to the live q values is faster than rebuilding
            # this action independently for every cubic orbit.
            for q in q_values:
                if gf2_apply_linear_map(columns, q) == q:
                    answer[q].append((gu, gv))
    return {q: tuple(rows) for q, rows in answer.items()}


def gaussian_binomial(n: int, k: int) -> int:
    if not 0 <= k <= n:
        return 0
    numerator = 1
    denominator = 1
    for index in range(k):
        numerator *= (1 << (n - index)) - 1
        denominator *= (1 << (k - index)) - 1
    return numerator // denominator


def forced_p(q: int) -> tuple[int, ...]:
    e_support, f_support = CONTEXT.q_supports(q)
    return gf2_canonical_basis(
        (
            *gf2_tensor_subspace(A, f_support, 8),
            *gf2_tensor_subspace(e_support, X, 2),
        )
    )


def signature(
    q: int,
    e_space: tuple[int, ...],
    f_space: tuple[int, ...],
    p_space: tuple[int, ...],
) -> tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]:
    w0 = gf2_tensor_subspace(A, (q,), 32)
    w1 = gf2_tensor_subspace((q,), X, 2)
    w5 = gf2_tensor_subspace(w0, X, 2)
    return (
        CONTEXT.h1,
        (e_space, f_space),
        (p_space, (q,)),
        (w0, w1),
        (w5, ()),
    )


def enumerate_flags(q: int) -> tuple[
    int,
    int,
    list[tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]],
    collections.Counter[int],
]:
    e_support, f_support = CONTEXT.q_supports(q)
    forced = forced_p(q)
    e_spaces = gf2_subspaces_containing(
        CONTEXT.full_quadratic,
        e_support,
        4,
    )
    f_spaces = gf2_subspaces_containing(
        CONTEXT.full_quadratic,
        f_support,
        6,
    )
    flags = []
    universal_dimensions: collections.Counter[int] = collections.Counter()
    for e_space in e_spaces:
        for f_space in f_spaces:
            universal = CONTEXT.universal_start0_cubic_basis(e_space, f_space)
            if not gf2_is_subspace(forced, universal):
                continue
            universal_dimensions[len(universal)] += 1
            flags.extend(
                (e_space, f_space, p_space)
                for p_space in gf2_subspaces_containing(
                    universal,
                    forced,
                    7,
                )
            )
    return (
        len(e_spaces),
        len(f_spaces),
        flags,
        universal_dimensions,
    )


def orbit_and_tail_data(
    q: int,
    flags: list[tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]],
    stabilizer: tuple[tuple[tuple[int, ...], tuple[int, ...]], ...],
) -> dict[str, object]:
    full_signature_by_flag = {
        flag: signature(q, *flag) for flag in flags
    }
    flag_set = set(flags)
    actions = tuple(
        tuple(
            (
                CONTEXT.action_columns(gu, gv, 0, degree),
                CONTEXT.action_columns(gu, gv, 1, degree),
            )
            for degree in range(1, 6)
        )
        for gu, gv in stabilizer
    )
    unseen = set(flags)
    representatives = []
    orbit_sizes: collections.Counter[int] = collections.Counter()
    tail_distribution: collections.Counter[
        tuple[tuple[tuple[int, int], ...], int, int, int]
    ] = collections.Counter()
    while unseen:
        seed = min(unseen)
        orbit = set()
        for degree_actions in actions:
            transformed = CONTEXT.transform_signature(
                full_signature_by_flag[seed],
                degree_actions,
            )
            key = (
                transformed[1][0],
                transformed[1][1],
                transformed[2][0],
            )
            if key not in flag_set:
                raise RuntimeError("stabilizer left the homogeneous flag set")
            orbit.add(key)
        unseen.difference_update(orbit)
        representatives.append(seed)
        orbit_sizes[len(orbit)] += 1

        sig = full_signature_by_flag[seed]
        minimal = gf2_minimal_bipartite_relation_layers(sig[:3], (2, 4))
        slots = gf2_bipartite_tail_slots(sig, minimal, (2, 4))
        gauge = gf2_bipartite_arrow_lift_gauge_basis(
            sig,
            (2, 4),
            slots,
        )
        tail_distribution[
            (
                tuple((len(left), len(right)) for left, right in minimal),
                len(slots),
                len(gauge),
                len(slots) - len(gauge),
            )
        ] += 1

    return {
        "q_stabilizer_order": len(stabilizer),
        "homogeneous_flag_orbits": len(representatives),
        "flag_orbit_size_distribution": {
            str(size): count for size, count in sorted(orbit_sizes.items())
        },
        "tail_distribution_on_orbit_representatives": [
            {
                "minimal_relation_counts": [list(pair) for pair in key[0]],
                "tail_slots": key[1],
                "arrow_lift_gauge_rank": key[2],
                "tail_quotient_dimension": key[3],
                "count": count,
            }
            for key, count in sorted(tail_distribution.items())
        ],
        "tail_gauge_classes_upper": sum(
            count * (1 << key[3])
            for key, count in tail_distribution.items()
        ),
        "representatives": [
            {
                "e_space": list(e_space),
                "f_space": list(f_space),
                "p_space": list(p_space),
            }
            for e_space, f_space, p_space in representatives
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--cubic",
        type=Path,
        required=True,
        help="complete profile-D cubic-orbit census",
    )
    parser.add_argument(
        "--output",
        type=Path,
        required=True,
        help="output path for the e-rank-three homogeneous flags",
    )
    args = parser.parse_args()

    started = time.perf_counter()
    cubic = json.loads(args.cubic.read_text())
    selected = [
        row for row in cubic["representatives"] if row["e_rank"] == 3
    ]
    rows = []
    live_flags: dict[
        int,
        list[tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]],
    ] = {}
    for row in selected:
        q = row["q"]
        e_count, f_count, flags, universal_dimensions = enumerate_flags(q)
        if flags:
            live_flags[q] = flags
        rows.append(
            {
                "q": q,
                "cubic_orbit_size": row["orbit_size"],
                "f_rank": row["f_rank"],
                "e_a_rank": row["e_a_rank"],
                "intersection_rank": row["intersection_rank"],
                "forced_p_rank": row["forced_p_rank"],
                "raw_e_choices": e_count,
                "raw_f_choices": f_count,
                "raw_quadratic_pairs": e_count * f_count,
                "capacity_valid_pairs": sum(
                    universal_dimensions.values()
                ),
                "universal_dimension_distribution": {
                    str(dimension): count
                    for dimension, count in sorted(
                        universal_dimensions.items()
                    )
                },
                "homogeneous_flags_before_stabilizer": len(flags),
            }
        )

    stabilizers = fixed_pair_stabilizers(set(live_flags))
    cubic_by_q = {row["q"]: row for row in selected}
    for row in rows:
        q = row["q"]
        if q not in live_flags:
            row.update(
                {
                    "q_stabilizer_order": (
                        40320 // cubic_by_q[q]["orbit_size"]
                    ),
                    "homogeneous_flag_orbits": 0,
                    "flag_orbit_size_distribution": {},
                    "tail_distribution_on_orbit_representatives": [],
                    "tail_gauge_classes_upper": 0,
                    "representatives": [],
                }
            )
            continue
        expected_stabilizer = 40320 // cubic_by_q[q]["orbit_size"]
        if len(stabilizers[q]) != expected_stabilizer:
            raise RuntimeError("stabilizer order disagrees with cubic orbit")
        row.update(
            orbit_and_tail_data(q, live_flags[q], stabilizers[q])
        )

    result = {
        "schema": "rank2-d31-profile-d-e3-flags-v1",
        "status": "verified-computationally",
        "field": "GF(2)",
        "profile": {
            "cartan": [[6, 5], [11, 9]],
            "arrows": [2, 4],
            "layers": [[2, 4], [4, 6], [7, 1], [1, 2], [2, 0]],
            "fixed_a": 1,
        },
        "scope": {
            "cubic_condition": "e_rank=3",
            "cubic_orbits": len(rows),
            "raw_quadratic_pairs": sum(
                row["raw_quadratic_pairs"] for row in rows
            ),
            "capacity_live_cubic_orbits": sum(
                row["homogeneous_flags_before_stabilizer"] > 0
                for row in rows
            ),
            "capacity_valid_pairs": sum(
                row["capacity_valid_pairs"] for row in rows
            ),
            "homogeneous_flags_before_stabilizer": sum(
                row["homogeneous_flags_before_stabilizer"] for row in rows
            ),
            "homogeneous_flag_orbits": sum(
                row["homogeneous_flag_orbits"] for row in rows
            ),
            "tail_gauge_classes_upper": sum(
                row["tail_gauge_classes_upper"] for row in rows
            ),
        },
        "rows": rows,
        "runtime_seconds": time.perf_counter() - started,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                "schema": result["schema"],
                "field": result["field"],
                "profile": result["profile"],
                "scope": result["scope"],
                "runtime_seconds": result["runtime_seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
