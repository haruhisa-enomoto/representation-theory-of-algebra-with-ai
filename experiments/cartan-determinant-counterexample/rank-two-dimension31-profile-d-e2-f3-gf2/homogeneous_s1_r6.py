#!/usr/bin/env python3
"""Exact homogeneous flags in profile-D stratum (2,3,1,1,6)."""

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
ARROWS = (2, 4)
X = gf2_standard_basis(2)
A = (1,)
INVARIANTS = (2, 3, 1, 1, 6)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--cubic",
        type=Path,
        required=True,
    )
    parser.add_argument(
        "--output",
        type=Path,
        required=True,
    )
    return parser.parse_args()


def signature(
    q: int,
    e_space: tuple[int, ...],
    f_space: tuple[int, ...],
    p_space: tuple[int, ...],
) -> tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]:
    w0 = gf2_tensor_subspace(A, (q,), 32)
    return (
        CONTEXT.h1,
        (e_space, f_space),
        (p_space, (q,)),
        (w0, gf2_tensor_subspace((q,), X, 2)),
        (gf2_tensor_subspace(w0, X, 2), ()),
    )


def fixed_pair_stabilizers(
    q_values: set[int],
) -> dict[int, tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]]:
    """Return stabilizers in Stab_GL(X)(a) x GL(Y)."""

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
            q_columns = CONTEXT.action_columns(gu, gv, 1, 3)
            for q in q_values:
                if gf2_apply_linear_map(q_columns, q) == q:
                    answer[q].append((tuple(gu), tuple(gv)))
    return {q: tuple(rows) for q, rows in answer.items()}


def enumerate_flags(
    q: int,
) -> tuple[
    int,
    int,
    int,
    list[tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]],
    collections.Counter[int],
]:
    e_support, f_support = CONTEXT.q_supports(q)
    forced = gf2_canonical_basis(
        (
            *gf2_tensor_subspace(A, f_support, 8),
            *gf2_tensor_subspace(e_support, X, 2),
        )
    )
    if len(forced) != 6:
        raise RuntimeError("forced cubic space is not six-dimensional")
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
    capacity_valid_pairs = 0
    for e_space in e_spaces:
        for f_space in f_spaces:
            universal = CONTEXT.universal_start0_cubic_basis(e_space, f_space)
            if not gf2_is_subspace(forced, universal):
                continue
            universal_dimensions[len(universal)] += 1
            p_spaces = gf2_subspaces_containing(universal, forced, 7)
            if p_spaces:
                capacity_valid_pairs += 1
                flags.extend(
                    (e_space, f_space, p_space) for p_space in p_spaces
                )
    return (
        len(e_spaces),
        len(f_spaces),
        capacity_valid_pairs,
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
        minimal = gf2_minimal_bipartite_relation_layers(sig[:3], ARROWS)
        slots = gf2_bipartite_tail_slots(sig, minimal, ARROWS)
        gauge = gf2_bipartite_arrow_lift_gauge_basis(sig, ARROWS, slots)
        key = (
            tuple((len(left), len(right)) for left, right in minimal),
            len(slots),
            len(gauge),
            len(slots) - len(gauge),
        )
        tail_distribution[key] += 1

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
    args = parse_args()
    started = time.perf_counter()
    cubic = json.loads(args.cubic.read_text())
    selected = [
        row
        for row in cubic["representatives"]
        if (
            row["e_rank"],
            row["f_rank"],
            row["e_a_rank"],
            row["intersection_rank"],
            row["forced_p_rank"],
        )
        == INVARIANTS
    ]
    if len(selected) != 5:
        raise RuntimeError("the expected five cubic orbits changed")

    rows = []
    flags_by_q: dict[
        int,
        list[tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]],
    ] = {}
    for cubic_row in selected:
        q = int(cubic_row["q"])
        (
            e_count,
            f_count,
            capacity_pairs,
            flags,
            universal_dimensions,
        ) = enumerate_flags(q)
        flags_by_q[q] = flags
        rows.append(
            {
                "q": q,
                "cubic_orbit_size": int(cubic_row["orbit_size"]),
                "raw_e_choices": e_count,
                "raw_f_choices": f_count,
                "raw_quadratic_pairs": e_count * f_count,
                "pairs_containing_forced_by_universal_dimension": {
                    str(dimension): count
                    for dimension, count in sorted(
                        universal_dimensions.items()
                    )
                },
                "capacity_valid_pairs": capacity_pairs,
                "homogeneous_flags_before_stabilizer": len(flags),
            }
        )
        print(
            json.dumps(
                {
                    "q": q,
                    "capacity_valid_pairs": capacity_pairs,
                    "homogeneous_flags_before_stabilizer": len(flags),
                }
            ),
            flush=True,
        )

    stabilizers = fixed_pair_stabilizers(set(flags_by_q))
    cubic_by_q = {int(row["q"]): row for row in selected}
    for row in rows:
        q = int(row["q"])
        expected_stabilizer = 40320 // int(cubic_by_q[q]["orbit_size"])
        if len(stabilizers[q]) != expected_stabilizer:
            raise RuntimeError("stabilizer order disagrees with cubic orbit")
        row.update(orbit_and_tail_data(q, flags_by_q[q], stabilizers[q]))

    result = {
        "schema": "rank2-d31-profile-d-e2-f3-s1-r6-homogeneous-v1",
        "status": "verified-computationally",
        "invariant_stratum": list(INVARIANTS),
        "field": "GF(2)",
        "profile": {
            "cartan": [[6, 5], [11, 9]],
            "arrows": list(ARROWS),
            "layers": [[2, 4], [4, 6], [7, 1], [1, 2], [2, 0]],
            "fixed_a": 1,
        },
        "cubic_invariants": {
            "e_rank": 2,
            "f_rank": 3,
            "e_a_rank": 1,
            "intersection_rank": 1,
            "forced_p_rank": 6,
        },
        "scope": {
            "cubic_orbits": len(rows),
            "raw_quadratic_pairs": sum(
                int(row["raw_quadratic_pairs"]) for row in rows
            ),
            "capacity_valid_pairs": sum(
                int(row["capacity_valid_pairs"]) for row in rows
            ),
            "homogeneous_flags_before_stabilizer": sum(
                int(row["homogeneous_flags_before_stabilizer"])
                for row in rows
            ),
            "homogeneous_flag_orbits": sum(
                int(row["homogeneous_flag_orbits"]) for row in rows
            ),
            "tail_gauge_classes_upper": sum(
                int(row["tail_gauge_classes_upper"]) for row in rows
            ),
        },
        "rows": rows,
        "runtime_seconds": time.perf_counter() - started,
    }
    if result["scope"]["raw_quadratic_pairs"] != 504525:
        raise RuntimeError("raw quadratic-pair count changed")
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result["scope"], indent=2))
    print(json.dumps({"runtime_seconds": result["runtime_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
