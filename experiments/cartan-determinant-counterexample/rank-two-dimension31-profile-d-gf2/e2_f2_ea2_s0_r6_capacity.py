#!/usr/bin/env python3
"""Exact homogeneous-capacity census for one D31 profile-D cubic type."""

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
    gf2_canonical_basis,
    gf2_is_subspace,
    gf2_standard_basis,
    gf2_subspaces_containing,
    gf2_tensor_subspace,
)


CONTEXT = GF2BipartiteCubicLineContext((2, 4))
X = gf2_standard_basis(2)
A = (1,)
INVARIANTS = (2, 2, 2, 0, 6)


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
    if len(selected) != 1:
        raise RuntimeError("the expected single cubic orbit changed")
    cubic_row = selected[0]
    q = int(cubic_row["q"])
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
    universal_dimensions: collections.Counter[int] = collections.Counter()
    extension_fibers: collections.Counter[int] = collections.Counter()
    containing_rows = []
    homogeneous_flags = 0
    for e_space in e_spaces:
        for f_space in f_spaces:
            universal = CONTEXT.universal_start0_cubic_basis(e_space, f_space)
            if not gf2_is_subspace(forced, universal):
                continue
            universal_dimensions[len(universal)] += 1
            p_spaces = gf2_subspaces_containing(universal, forced, 7)
            extension_fibers[len(p_spaces)] += 1
            homogeneous_flags += len(p_spaces)
            containing_rows.append(
                {
                    "e_space": list(e_space),
                    "f_space": list(f_space),
                    "universal_space": list(universal),
                    "universal_dimension": len(universal),
                    "seven_plane_extensions": len(p_spaces),
                    "p_spaces": [list(space) for space in p_spaces],
                }
            )

    counts = {
        "cubic_orbits": 1,
        "raw_e_choices": len(e_spaces),
        "raw_f_choices": len(f_spaces),
        "raw_quadratic_pairs": len(e_spaces) * len(f_spaces),
        "pairs_whose_universal_space_contains_forced": len(containing_rows),
        "universal_dimension_distribution": {
            str(dimension): count
            for dimension, count in sorted(universal_dimensions.items())
        },
        "seven_plane_extension_count_distribution": {
            str(size): count
            for size, count in sorted(extension_fibers.items())
        },
        "capacity_valid_pairs": sum(
            row["seven_plane_extensions"] > 0 for row in containing_rows
        ),
        "homogeneous_flags": homogeneous_flags,
        "tail_classes": 0,
    }
    if counts != {
        "cubic_orbits": 1,
        "raw_e_choices": 651,
        "raw_f_choices": 651,
        "raw_quadratic_pairs": 423801,
        "pairs_whose_universal_space_contains_forced": 1,
        "universal_dimension_distribution": {"6": 1},
        "seven_plane_extension_count_distribution": {"0": 1},
        "capacity_valid_pairs": 0,
        "homogeneous_flags": 0,
        "tail_classes": 0,
    }:
        raise RuntimeError("homogeneous-capacity census changed")

    result = {
        "schema": "rank2-d31-profile-d-e2-f2-ea2-s0-r6-capacity-v1",
        "status": "verified-computationally",
        "invariant_stratum": list(INVARIANTS),
        "field": "GF(2)",
        "profile": {
            "cartan": [[6, 5], [11, 9]],
            "arrows": [2, 4],
            "layers": [[2, 4], [4, 6], [7, 1], [1, 2], [2, 0]],
            "fixed_a": 1,
        },
        "cubic_invariants": {
            "e_rank": 2,
            "f_rank": 2,
            "e_a_rank": 2,
            "intersection_rank": 0,
            "forced_p_rank": 6,
        },
        "cubic_representative": {
            "q": q,
            "orbit_size": int(cubic_row["orbit_size"]),
            "e_support": list(e_support),
            "f_support": list(f_support),
            "forced_p_space": list(forced),
        },
        "counts": counts,
        "pairs_containing_forced": containing_rows,
        "conclusion": (
            "No compatible seven-dimensional start-zero cubic quotient-dual "
            "space exists, so the complete homogeneous and filtered "
            "presentation box is empty."
        ),
        "runtime_seconds": time.perf_counter() - started,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result["counts"], indent=2))
    print(json.dumps({"runtime_seconds": result["runtime_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
