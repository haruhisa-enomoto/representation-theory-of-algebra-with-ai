#!/usr/bin/env python3
"""Stabilizer orbits and tail sizes for a profile-D capacity box."""

from __future__ import annotations

import argparse
import collections
import json
import shlex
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
    gf2_minimal_bipartite_relation_layers,
    gf2_standard_basis,
    gf2_subspaces_containing,
    gf2_tensor_subspace,
)
from lib.cartan_rank_two.gf2 import (  # noqa: E402
    gf2_invertible_column_matrices,
)


HERE = Path(__file__).resolve().parent
DATA = ROOT / "data/cartan-determinant-counterexample"
CONTEXT = GF2BipartiteCubicLineContext((2, 4))
ARROWS = (2, 4)
X = gf2_standard_basis(2)
A = (1,)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--capacity",
        type=Path,
        default=(
            DATA
            / "rank-two-dimension31-profile-d-e2-f1-ea1-s0-r5-gf2-"
            "capacity.json"
        ),
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=(
            DATA
            / "rank-two-dimension31-profile-d-e2-f1-ea1-s0-r5-gf2-"
            "homogeneous.json"
        ),
    )
    return parser.parse_args()


def signature(q, e_space, f_space, p_space):
    w0 = gf2_tensor_subspace(A, (q,), 32)
    return (
        CONTEXT.h1,
        (e_space, f_space),
        (p_space, (q,)),
        (w0, gf2_tensor_subspace((q,), X, 2)),
        (gf2_tensor_subspace(w0, X, 2), ()),
    )


def fixed_pair_stabilizers(q_values):
    answer = {q: [] for q in q_values}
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


def orbit_data(q, flags, stabilizer):
    signature_by_flag = {flag: signature(q, *flag) for flag in flags}
    flag_set = set(flags)
    if len(flag_set) != len(flags):
        raise RuntimeError("capacity output contains duplicate flags")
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
    orbit_sizes = collections.Counter()
    tail_distribution = collections.Counter()
    while unseen:
        seed = min(unseen)
        orbit = set()
        for degree_actions in actions:
            transformed = CONTEXT.transform_signature(
                signature_by_flag[seed],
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

        sig = signature_by_flag[seed]
        minimal = gf2_minimal_bipartite_relation_layers(sig[:3], ARROWS)
        slots = gf2_bipartite_tail_slots(sig, minimal, ARROWS)
        gauge = gf2_bipartite_arrow_lift_gauge_basis(sig, ARROWS, slots)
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
    args = parse_args()
    started = time.perf_counter()
    capacity = json.loads(args.capacity.read_text())
    capacity_schema = str(capacity["schema"])
    if not capacity_schema.endswith("-capacity-v1"):
        raise RuntimeError("capacity input has an incompatible schema")
    output_schema = (
        capacity_schema.removesuffix("-capacity-v1") + "-homogeneous-v1"
    )
    q_values = {int(row["q"]) for row in capacity["rows"]}
    stabilizers = fixed_pair_stabilizers(q_values)
    rows = []
    for capacity_row in capacity["rows"]:
        q = int(capacity_row["q"])
        forced = tuple(int(value) for value in capacity_row["forced_p_space"])
        flags = [
            (
                tuple(int(value) for value in pair["e_space"]),
                tuple(int(value) for value in pair["f_space"]),
                tuple(int(value) for value in p_space),
            )
            for pair in capacity_row["capacity_valid_rows"]
            for p_space in gf2_subspaces_containing(
                tuple(int(value) for value in pair["universal_space"]),
                forced,
                7,
            )
        ]
        if len(flags) != int(capacity_row["homogeneous_flags"]):
            raise RuntimeError("capacity flag count changed")
        expected_stabilizer = 40320 // int(
            capacity_row["cubic_orbit_size"]
        )
        if len(stabilizers[q]) != expected_stabilizer:
            raise RuntimeError("stabilizer order disagrees with cubic orbit")
        rows.append(
            {
                "q": q,
                "cubic_orbit_size": int(capacity_row["cubic_orbit_size"]),
                "raw_quadratic_pairs": int(
                    capacity_row["raw_quadratic_pairs"]
                ),
                "pairs_containing_forced": int(
                    capacity_row[
                        "pairs_whose_universal_space_contains_forced"
                    ]
                ),
                "capacity_valid_pairs": int(
                    capacity_row["capacity_valid_pairs"]
                ),
                "homogeneous_flags_before_stabilizer": len(flags),
                **orbit_data(q, flags, stabilizers[q]),
            }
        )

    scope = {
        "cubic_orbits": len(rows),
        "raw_quadratic_pairs": sum(
            int(row["raw_quadratic_pairs"]) for row in rows
        ),
        "pairs_containing_forced": sum(
            int(row["pairs_containing_forced"]) for row in rows
        ),
        "capacity_valid_pairs": sum(
            int(row["capacity_valid_pairs"]) for row in rows
        ),
        "homogeneous_flags_before_stabilizer": sum(
            int(row["homogeneous_flags_before_stabilizer"]) for row in rows
        ),
        "homogeneous_flag_orbits": sum(
            int(row["homogeneous_flag_orbits"]) for row in rows
        ),
        "tail_gauge_classes_upper": sum(
            int(row["tail_gauge_classes_upper"]) for row in rows
        ),
    }
    result = {
        "schema": output_schema,
        "status": "verified-computationally",
        "invariant_stratum": capacity["invariant_stratum"],
        "field": "GF(2)",
        "profile": capacity["profile"],
        "cubic_invariants": capacity["cubic_invariants"],
        "scope": scope,
        "rows": rows,
        "runtime_seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(scope, indent=2))
    print(json.dumps({"runtime_seconds": result["runtime_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
