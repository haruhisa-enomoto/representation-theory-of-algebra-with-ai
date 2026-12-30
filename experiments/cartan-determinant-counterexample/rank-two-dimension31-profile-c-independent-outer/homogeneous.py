#!/usr/bin/env python3
"""Exact homogeneous D31 profile-C independent-outer GF(2) census."""

from __future__ import annotations

import argparse
import collections
import itertools
import json
import sys
import time
from collections import deque
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    GF2BipartiteCubicLineContext,
    gf2_apply_linear_map,
    gf2_canonical_basis,
    gf2_complement_basis,
    gf2_image_basis,
    gf2_invertible_column_matrices,
    gf2_is_subspace,
    gf2_nullspace,
    gf2_standard_basis,
    gf2_tensor_subspace,
)


ARROWS = (2, 4)
Q = 2
CONTEXT = GF2BipartiteCubicLineContext(ARROWS)
U = gf2_standard_basis(2)
FULL_QUADRATIC = gf2_standard_basis(8)
ZERO_LAYER = ((), ())

Basis = tuple[int, ...]
Layer = tuple[Basis, Basis]
Signature = tuple[Layer, ...]
Columns = tuple[int, ...]


@dataclass(frozen=True)
class GroupElement:
    x_columns: Columns
    y_columns: Columns
    dual_actions: tuple[Layer, ...]
    primal_actions: tuple[Layer, ...]


def fast_subspaces(n: int, k: int) -> tuple[Basis, ...]:
    """Enumerate binary subspaces by unique reduced-row-echelon matrices."""

    answer = []
    for pivots in itertools.combinations(range(n), k):
        pivot_set = set(pivots)
        free_positions = [
            (row, column)
            for row, pivot in enumerate(pivots)
            for column in range(pivot + 1, n)
            if column not in pivot_set
        ]
        for mask in range(1 << len(free_positions)):
            rows = [1 << pivot for pivot in pivots]
            for bit, (row, column) in enumerate(free_positions):
                if mask >> bit & 1:
                    rows[row] |= 1 << column
            answer.append(gf2_canonical_basis(rows))
    return tuple(sorted(answer))


def subspaces_containing_line(
    line: Basis,
    target_dimension: int,
) -> tuple[Basis, ...]:
    complement = gf2_complement_basis(FULL_QUADRATIC, line)
    quotient_dimension = target_dimension - 1
    if quotient_dimension <= 7 - quotient_dimension:
        abstract = fast_subspaces(7, quotient_dimension)
    else:
        abstract = tuple(
            gf2_nullspace(equations, 7)
            for equations in fast_subspaces(
                7,
                7 - quotient_dimension,
            )
        )
    return tuple(
        gf2_canonical_basis(
            (*line, *gf2_image_basis(complement, subspace))
        )
        for subspace in abstract
    )


def fixed_basis_generators(
    dimension: int,
    fixed_count: int,
) -> tuple[Columns, ...]:
    identity = list(gf2_standard_basis(dimension))
    generators = []
    for index in range(fixed_count, dimension - 1):
        columns = identity.copy()
        columns[index], columns[index + 1] = (
            columns[index + 1],
            columns[index],
        )
        generators.append(tuple(columns))
    if dimension - fixed_count >= 2:
        columns = identity.copy()
        columns[fixed_count] ^= columns[fixed_count + 1]
        generators.append(tuple(columns))
    for fixed in range(fixed_count):
        for target in range(fixed_count, dimension):
            columns = identity.copy()
            columns[target] ^= columns[fixed]
            generators.append(tuple(columns))
    return tuple(generators)


def inverse_columns(columns: Sequence[int]) -> Columns:
    lookup = {
        gf2_apply_linear_map(columns, value): value
        for value in range(1 << len(columns))
    }
    if len(lookup) != 1 << len(columns):
        raise ValueError("matrix is singular")
    return tuple(lookup[1 << index] for index in range(len(columns)))


def transpose_columns(columns: Sequence[int]) -> Columns:
    return tuple(
        sum(
            ((columns[source] >> target) & 1) << source
            for source in range(len(columns))
        )
        for target in range(len(columns))
    )


def primal_columns(dual: Sequence[int]) -> Columns:
    return transpose_columns(inverse_columns(dual))


def group_elements() -> tuple[GroupElement, ...]:
    x_matrices = tuple(
        columns
        for columns in gf2_invertible_column_matrices(2)
        if columns[0] == 1
    )
    y_matrices = tuple(
        columns
        for columns in gf2_invertible_column_matrices(4)
        if columns[0] == 1 and columns[1] == 2
    )
    if len(x_matrices) != 2 or len(y_matrices) != 96:
        raise RuntimeError("incorrect independent-outer q stabilizer factors")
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
            px = primal_columns(x_columns)
            py = primal_columns(y_columns)
            answer.append(
                GroupElement(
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
    if len(answer) != 192:
        raise RuntimeError("q stabilizer does not have order 192")
    return tuple(answer)


def generator_changes() -> tuple[tuple[Columns, Columns], ...]:
    identity_x = gf2_standard_basis(2)
    identity_y = gf2_standard_basis(4)
    return (
        *((x, identity_y) for x in fixed_basis_generators(2, 1)),
        *((identity_x, y) for y in fixed_basis_generators(4, 2)),
    )


def transform_signature(
    signature: Signature,
    element: GroupElement,
) -> Signature:
    return tuple(
        (
            gf2_image_basis(element.dual_actions[degree - 1][0], layer[0]),
            gf2_image_basis(element.dual_actions[degree - 1][1], layer[1]),
        )
        for degree, layer in enumerate(signature, start=1)
    )


def subspaces_between(
    forced: Basis,
    ambient: Basis,
    target_dimension: int,
) -> tuple[Basis, ...]:
    complement = gf2_complement_basis(ambient, forced)
    return tuple(
        gf2_canonical_basis((*forced, *extra))
        for extra in (
            gf2_image_basis(
                complement,
                abstract,
            )
            for abstract in fast_subspaces(
                len(complement),
                target_dimension - len(forced),
            )
        )
    )


def homogeneous_flags(
    group: tuple[GroupElement, ...],
) -> tuple[Signature, ...]:
    e_line, f_line = CONTEXT.q_supports(Q)
    e_spaces = subspaces_containing_line(e_line, 3)
    f_spaces = subspaces_containing_line(f_line, 6)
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
    if total != 7_112_889:
        raise RuntimeError("independent-outer raw quadratic-pair count changed")
    seen = bytearray(total)
    pair_representatives = []
    for seed in range(total):
        if seen[seed]:
            continue
        seen[seed] = 1
        queue = deque((seed,))
        while queue:
            current = queue.popleft()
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
    if len(pair_representatives) != 46_360:
        raise RuntimeError("independent-outer quadratic-pair orbit count changed")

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
        for p_space in subspaces_between(forced_p, universal_p, 5):
            candidate_flags.append(
                (
                    CONTEXT.h1,
                    (e_space, f_space),
                    (p_space, (Q,)),
                    (w0, w1),
                    (h5, ()),
                )
            )
    if valid_pairs != 8 or len(candidate_flags) != 24:
        raise RuntimeError("independent-outer homogeneous coverage count changed")

    canonical = {
        min(transform_signature(signature, element) for element in group)
        for signature in candidate_flags
    }
    return tuple(sorted(canonical))


def serialize_signature(signature: Signature) -> list[list[list[int]]]:
    return [[list(layer[0]), list(layer[1])] for layer in signature]


def run_homogeneous(output: Path) -> None:
    started = time.perf_counter()
    group_started = time.perf_counter()
    group = group_elements()
    group_seconds = time.perf_counter() - group_started
    flag_started = time.perf_counter()
    flags = homogeneous_flags(group)
    if len(flags) != 19:
        raise RuntimeError("independent-outer homogeneous orbit count changed")
    flag_seconds = time.perf_counter() - flag_started
    rows = []
    stabilizer_distribution: collections.Counter[int] = collections.Counter()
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
        "schema": "rank2-d31-profile-c-independent-box-v1",
        "status": "verified-computationally",
        "scope": {
            "field": "GF(2)",
            "cartan": [[6, 5], [11, 9]],
            "arrows": list(ARROWS),
            "layers": [[2, 4], [3, 6], [5, 1], [2, 2], [4, 0]],
            "cubic_type": "q=b tensor u tensor c with b,c independent",
            "fixed_cubic_representative": Q,
        },
        "stages": {
            "q_stabilizer_order": len(group),
            "raw_quadratic_pairs": 7_112_889,
            "quadratic_pair_orbits": 46_360,
            "capacity_valid_pair_orbits": 8,
            "upper_homogeneous_representatives": 24,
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
    expected_stabilizers = {
        "16": 4,
        "32": 6,
        "48": 1,
        "64": 2,
        "96": 5,
        "192": 1,
    }
    if (
        result["stages"]["graded_stabilizer_order_distribution"]
        != expected_stabilizers
    ):
        raise RuntimeError("homogeneous stabilizer distribution changed")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                "stages": result["stages"],
                "runtime_seconds": result["runtime_seconds"],
            },
            indent=2,
        )
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument(
        "--stage",
        choices=("homogeneous",),
        default="homogeneous",
    )
    args = parser.parse_args()
    if args.stage == "homogeneous":
        run_homogeneous(args.output)


if __name__ == "__main__":
    main()
