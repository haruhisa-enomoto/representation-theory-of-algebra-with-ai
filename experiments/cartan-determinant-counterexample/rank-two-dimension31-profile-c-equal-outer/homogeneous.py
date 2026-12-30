#!/usr/bin/env python3
"""Exact homogeneous census for the D31 profile-C equal-outer GF(2) box."""

from __future__ import annotations

import argparse
import collections
import importlib.util
import json
import sys
import time
from collections import deque
from pathlib import Path


ROOT = next(
    candidate
    for candidate in Path(__file__).resolve().parents
    if (candidate / "pyproject.toml").is_file()
    and (candidate / "lib/cartan_rank_two").is_dir()
)
sys.path.insert(0, str(ROOT))

SPEC = importlib.util.spec_from_file_location(
    "d31_independent_box",
    ROOT
    / "experiments"
    / "cartan-determinant-counterexample"
    / "rank-two-dimension31-profile-c-independent-outer"
    / "homogeneous.py",
)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("could not load the shared D31 census helpers")
SHARED = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = SHARED
SPEC.loader.exec_module(SHARED)

from lib.cartan_rank_two import (  # noqa: E402
    gf2_apply_linear_map,
    gf2_canonical_basis,
    gf2_image_basis,
    gf2_invertible_column_matrices,
    gf2_is_subspace,
    gf2_standard_basis,
    gf2_tensor_subspace,
)


ARROWS = (2, 4)
Q = 1
CONTEXT = SHARED.CONTEXT
U = SHARED.U


def group_elements() -> tuple[SHARED.GroupElement, ...]:
    """Enumerate the full stabilizer of q=b tensor u tensor b."""

    x_matrices = tuple(
        columns
        for columns in gf2_invertible_column_matrices(2)
        if columns[0] == 1
    )
    y_matrices = tuple(
        columns
        for columns in gf2_invertible_column_matrices(4)
        if columns[0] == 1
    )
    if len(x_matrices) != 2 or len(y_matrices) != 1344:
        raise RuntimeError("incorrect equal-outer q stabilizer factors")
    answer = []
    for x_columns in x_matrices:
        for y_columns in y_matrices:
            if (
                gf2_apply_linear_map(
                    CONTEXT.action_columns(x_columns, y_columns, 1, 3),
                    Q,
                )
                != Q
            ):
                raise RuntimeError("declared q stabilizer does not fix q")
            px = SHARED.primal_columns(x_columns)
            py = SHARED.primal_columns(y_columns)
            answer.append(
                SHARED.GroupElement(
                    x_columns=tuple(x_columns),
                    y_columns=tuple(y_columns),
                    dual_actions=tuple(
                        tuple(
                            CONTEXT.action_columns(
                                x_columns,
                                y_columns,
                                start,
                                degree,
                            )
                            for start in (0, 1)
                        )
                        for degree in range(1, 6)
                    ),
                    primal_actions=tuple(
                        tuple(
                            CONTEXT.action_columns(
                                px,
                                py,
                                start,
                                degree,
                            )
                            for start in (0, 1)
                        )
                        for degree in range(1, 6)
                    ),
                )
            )
    if len(answer) != 2688:
        raise RuntimeError("q stabilizer does not have order 2688")
    return tuple(answer)


def generator_changes():
    identity_x = gf2_standard_basis(2)
    identity_y = gf2_standard_basis(4)
    return (
        *((x, identity_y) for x in SHARED.fixed_basis_generators(2, 1)),
        *((identity_x, y) for y in SHARED.fixed_basis_generators(4, 1)),
    )


def transform_signature(signature, element):
    return tuple(
        (
            gf2_image_basis(element.dual_actions[degree - 1][0], layer[0]),
            gf2_image_basis(element.dual_actions[degree - 1][1], layer[1]),
        )
        for degree, layer in enumerate(signature, start=1)
    )


def homogeneous_flags(group):
    """Return true homogeneous flag orbits and audit stage counts."""

    e_line, f_line = CONTEXT.q_supports(Q)
    e_spaces = SHARED.subspaces_containing_line(e_line, 3)
    f_spaces = SHARED.subspaces_containing_line(f_line, 6)
    e_index = {space: index for index, space in enumerate(e_spaces)}
    f_index = {space: index for index, space in enumerate(f_spaces)}
    changes = generator_changes()
    e_permutations = []
    f_permutations = []
    for x_columns, y_columns in changes:
        e_action = CONTEXT.action_columns(x_columns, y_columns, 0, 2)
        f_action = CONTEXT.action_columns(x_columns, y_columns, 1, 2)
        e_permutations.append(
            tuple(e_index[gf2_image_basis(e_action, space)] for space in e_spaces)
        )
        f_permutations.append(
            tuple(f_index[gf2_image_basis(f_action, space)] for space in f_spaces)
        )

    f_count = len(f_spaces)
    total = len(e_spaces) * f_count
    seen = bytearray(total)
    pair_representatives = []
    pair_orbit_sizes = collections.Counter()
    for seed in range(total):
        if seen[seed]:
            continue
        seen[seed] = 1
        queue = deque((seed,))
        orbit_size = 0
        while queue:
            current = queue.popleft()
            orbit_size += 1
            e_current, f_current = divmod(current, f_count)
            for e_perm, f_perm in zip(
                e_permutations,
                f_permutations,
                strict=True,
            ):
                image = e_perm[e_current] * f_count + f_perm[f_current]
                if not seen[image]:
                    seen[image] = 1
                    queue.append(image)
        pair_representatives.append(seed)
        pair_orbit_sizes[orbit_size] += 1
    if len(pair_representatives) != 5_136:
        raise RuntimeError("equal-outer quadratic-pair orbit count changed")

    forced_p = gf2_canonical_basis(
        (
            *gf2_tensor_subspace(U, f_line, 8),
            *gf2_tensor_subspace(e_line, U, 2),
        )
    )
    w0 = gf2_tensor_subspace(U, (Q,), 32)
    w1 = gf2_tensor_subspace((Q,), U, 2)
    h5 = gf2_tensor_subspace(w0, U, 2)
    candidate_flags = []
    valid_pairs = 0
    universal_dimensions = collections.Counter()
    p_choice_counts = collections.Counter()
    for seed in pair_representatives:
        e_current, f_current = divmod(seed, f_count)
        e_space = e_spaces[e_current]
        f_space = f_spaces[f_current]
        universal_p = CONTEXT.universal_start0_cubic_basis(e_space, f_space)
        if (
            len(universal_p) < 5
            or not gf2_is_subspace(forced_p, universal_p)
        ):
            continue
        valid_pairs += 1
        universal_dimensions[len(universal_p)] += 1
        p_spaces = SHARED.subspaces_between(forced_p, universal_p, 5)
        p_choice_counts[len(p_spaces)] += 1
        for p_space in p_spaces:
            candidate_flags.append(
                (
                    CONTEXT.h1,
                    (e_space, f_space),
                    (p_space, (Q,)),
                    (w0, w1),
                    (h5, ()),
                )
            )
    if valid_pairs != 89 or len(candidate_flags) != 209:
        raise RuntimeError("equal-outer homogeneous coverage count changed")

    canonical = {
        min(transform_signature(signature, element) for element in group)
        for signature in candidate_flags
    }
    return (
        tuple(sorted(canonical)),
        {
            "raw_quadratic_pairs": total,
            "quadratic_pair_orbits": len(pair_representatives),
            "quadratic_pair_orbit_size_distribution": dict(
                sorted(pair_orbit_sizes.items())
            ),
            "capacity_valid_pair_orbits": valid_pairs,
            "valid_universal_p_dimension_distribution": dict(
                sorted(universal_dimensions.items())
            ),
            "p_choice_count_distribution_over_valid_pairs": dict(
                sorted(p_choice_counts.items())
            ),
            "upper_homogeneous_representatives": len(candidate_flags),
        },
    )


def serialize_signature(signature):
    return [[list(layer[0]), list(layer[1])] for layer in signature]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    started = time.perf_counter()
    group_started = time.perf_counter()
    group = group_elements()
    group_seconds = time.perf_counter() - group_started
    flags_started = time.perf_counter()
    flags, audit = homogeneous_flags(group)
    flag_seconds = time.perf_counter() - flags_started

    stabilizer_distribution = collections.Counter()
    rows = []
    for index, signature in enumerate(flags, start=1):
        stabilizer = tuple(
            element
            for element in group
            if transform_signature(signature, element) == signature
        )
        stabilizer_distribution[len(stabilizer)] += 1
        rows.append(
            {
                "flag_index": index,
                "signature": serialize_signature(signature),
                "graded_stabilizer_order": len(stabilizer),
                "graded_stabilizer_elements": [
                    {
                        "x_columns": list(element.x_columns),
                        "y_columns": list(element.y_columns),
                    }
                    for element in stabilizer
                ],
            }
        )
    result = {
        "schema": "rank2-d31-profile-c-equal-box-v1",
        "status": "verified-computationally",
        "scope": {
            "field": "GF(2)",
            "cartan": [[6, 5], [11, 9]],
            "arrows": list(ARROWS),
            "layers": [[2, 4], [3, 6], [5, 1], [2, 2], [4, 0]],
            "cubic_type": "q=b tensor u tensor b",
            "fixed_cubic_representative": Q,
        },
        "stages": {
            "q_stabilizer_order": len(group),
            **audit,
            "true_homogeneous_flag_orbits": len(flags),
            "graded_stabilizer_order_distribution": {
                str(order): count
                for order, count in sorted(stabilizer_distribution.items())
            },
        },
        "homogeneous_flags": rows,
        "runtime_seconds": {
            "group": group_seconds,
            "homogeneous_flags": flag_seconds,
            "total": time.perf_counter() - started,
        },
    }
    expected_stages = {
        "q_stabilizer_order": 2_688,
        "raw_quadratic_pairs": 7_112_889,
        "quadratic_pair_orbits": 5_136,
        "capacity_valid_pair_orbits": 89,
        "upper_homogeneous_representatives": 209,
        "true_homogeneous_flag_orbits": 174,
    }
    if any(result["stages"][key] != value for key, value in expected_stages.items()):
        raise RuntimeError("the exact equal-outer homogeneous census changed")
    if result["stages"]["graded_stabilizer_order_distribution"] != {
        "8": 13,
        "16": 41,
        "32": 46,
        "48": 2,
        "64": 31,
        "96": 11,
        "128": 6,
        "192": 21,
        "384": 3,
    }:
        raise RuntimeError("the equal-outer stabilizer distribution changed")
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"stages": result["stages"], "runtime_seconds": result["runtime_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
