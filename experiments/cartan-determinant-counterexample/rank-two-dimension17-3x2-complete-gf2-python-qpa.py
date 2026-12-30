#!/usr/bin/env python3
"""Exact GF(2) census of the three dimension-17 direct-(3,2) profiles.

The repository Cartan convention is rows=targets and columns=projective
sources.  A direct right-path presentation of

    C = [[2, 3], [5, 7]]

therefore has three arrows 0->1 and two arrows 1->0.  The planning handoff
labels the same 2-by-3 tensor problem by the opposite starting-vertex
orientation ``(2,3)``.  This program works directly with the target
orientation:

    degree layers by starting vertex:
      (3,2) | (1,5) | (2,1) | (0,1),
    graded quadratic relation dimensions:
      (5,1).

For the default ``(5,1)`` quadratic-relation profile, the program enumerates
15 graded quadratic-pair orbits, compatible cubic quotient-dual spaces,
quartic quotient lines, and the unique possible tail coordinate.  With
``--profile 5-2`` or ``--profile 5-3`` it instead enumerates the next 82 or
150 quadratic pairs, the corresponding two- or three-dimensional quartic
quotients, and exact orbits of all square tails. QPA is used only for
explicitly requested bounded or full screens.

The default selects one quadratic-pair orbit and runs no QPA computation.
Use repeated ``--pair-index`` arguments to select bounded pilots.  The three
promoted full-profile outputs form the durable computation record.
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
import time
from collections import Counter
from importlib.metadata import version
from pathlib import Path
from typing import Iterable, Sequence


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_apply_linear_map,
    gf2_canonical_basis,
    gf2_image_basis,
    gf2_intersection_basis,
    gf2_invertible_column_matrices,
    gf2_nullspace,
    gf2_span,
    gf2_standard_basis,
    gf2_subspaces,
    gf2_tensor_endomorphism_columns,
    gf2_tensor_subspace,
)


X_DIM = 3
Y_DIM = 2
XY_DIM = X_DIM * Y_DIM
YX_DIM = Y_DIM * X_DIM
XYX_DIM = X_DIM * Y_DIM * X_DIM
YXY_DIM = Y_DIM * X_DIM * Y_DIM
XYXY_DIM = X_DIM * Y_DIM * X_DIM * Y_DIM
YXYX_DIM = Y_DIM * X_DIM * Y_DIM * X_DIM

X_NAMES = ("a", "b", "c")
Y_NAMES = ("d", "e")
TARGET_CARTAN = [[2, 3], [5, 7]]
QPA_ROW_PROJECTIVE_CARTAN = [[2, 5], [3, 7]]


def inverse_columns(columns: Sequence[int]) -> tuple[int, ...]:
    """Invert a small GF(2) matrix encoded by its columns."""

    dimension = len(columns)
    answer = []
    for target in gf2_standard_basis(dimension):
        sources = [
            source
            for source in range(1 << dimension)
            if gf2_apply_linear_map(columns, source) == target
        ]
        if len(sources) != 1:
            raise ValueError("columns do not encode an invertible matrix")
        answer.append(sources[0])
    return tuple(answer)


def transpose_columns(columns: Sequence[int]) -> tuple[int, ...]:
    """Transpose a square GF(2) matrix encoded by its columns."""

    dimension = len(columns)
    return tuple(
        sum(((columns[source] >> target) & 1) << source for source in range(dimension))
        for target in range(dimension)
    )


def dual_columns(columns: Sequence[int]) -> tuple[int, ...]:
    """Return inverse-transpose columns for the dual-space action."""

    return transpose_columns(inverse_columns(columns))


def dot(left: int, right: int) -> int:
    return (left & right).bit_count() & 1


def tensor_columns(*factors: Sequence[int]) -> tuple[int, ...]:
    """Tensor any positive number of column-encoded endomorphisms."""

    if not factors:
        raise ValueError("at least one tensor factor is required")
    answer = tuple(factors[0])
    for factor in factors[1:]:
        answer = gf2_tensor_endomorphism_columns(answer, factor)
    return answer


def tensor_space(
    left_basis: Iterable[int],
    right_basis: Iterable[int],
    right_dimension: int,
) -> tuple[int, ...]:
    return gf2_tensor_subspace(left_basis, right_basis, right_dimension)


def mapped_subspaces(
    ambient_basis: Sequence[int],
    dimension: int,
) -> tuple[tuple[int, ...], ...]:
    """Enumerate subspaces of a represented ambient space."""

    source_dimension = len(ambient_basis)
    if dimension > source_dimension:
        return ()
    return tuple(
        gf2_image_basis(ambient_basis, source_subspace)
        for source_subspace in gf2_subspaces(source_dimension, dimension)
    )


def nonzero_lines(ambient_basis: Sequence[int]) -> tuple[tuple[int, ...], ...]:
    return tuple((value,) for value in sorted(gf2_span(ambient_basis) - {0}))


def group_records() -> tuple[dict, ...]:
    """Return GL(X)xGL(Y) actions on every tensor space used below."""

    answer = []
    for x_columns in gf2_invertible_column_matrices(X_DIM):
        for y_columns in gf2_invertible_column_matrices(Y_DIM):
            dual_x = dual_columns(x_columns)
            dual_y = dual_columns(y_columns)
            assert all(
                dot(
                    gf2_apply_linear_map(dual_x, covector),
                    gf2_apply_linear_map(x_columns, vector),
                )
                == dot(covector, vector)
                for covector in gf2_standard_basis(X_DIM)
                for vector in gf2_standard_basis(X_DIM)
            )
            assert all(
                dot(
                    gf2_apply_linear_map(dual_y, covector),
                    gf2_apply_linear_map(y_columns, vector),
                )
                == dot(covector, vector)
                for covector in gf2_standard_basis(Y_DIM)
                for vector in gf2_standard_basis(Y_DIM)
            )
            answer.append(
                {
                    "x": x_columns,
                    "y": y_columns,
                    "xy": tensor_columns(x_columns, y_columns),
                    "yx": tensor_columns(y_columns, x_columns),
                    "dual_xyx": tensor_columns(dual_x, dual_y, dual_x),
                    "dual_yxy": tensor_columns(dual_y, dual_x, dual_y),
                    "dual_yxyx": tensor_columns(
                        dual_y,
                        dual_x,
                        dual_y,
                        dual_x,
                    ),
                }
            )
    assert len(answer) == 1008
    return tuple(answer)


def quadratic_pair_orbits(group: Sequence[dict]) -> tuple[dict, ...]:
    """Enumerate the exact 7+8 quadratic-pair orbits."""

    equation_representatives = (
        ("small_hyperplane_rank_1", 1),
        ("small_hyperplane_rank_2", 1 | (1 << 3)),
    )
    records = []
    for rank_label, equation in equation_representatives:
        small_relations = gf2_nullspace((equation,), XY_DIM)
        hyperplane_stabilizer = tuple(
            element
            for element in group
            if gf2_image_basis(element["xy"], small_relations) == small_relations
        )
        expected_order = 48 if rank_label.endswith("_1") else 24
        assert len(hyperplane_stabilizer) == expected_order

        remaining = set(range(1, 1 << YX_DIM))
        local_records = []
        while remaining:
            representative = min(remaining)
            orbit = {
                gf2_apply_linear_map(element["yx"], representative)
                for element in hyperplane_stabilizer
            }
            pair_stabilizer = tuple(
                element
                for element in hyperplane_stabilizer
                if gf2_apply_linear_map(element["yx"], representative) == representative
            )
            local_records.append(
                {
                    "small_rank_label": rank_label,
                    "small_dual_equation": equation,
                    "small_relation_basis": small_relations,
                    "opposite_relation_generator": representative,
                    "quadratic_pair_orbit_size": len(orbit),
                    "pair_stabilizer": pair_stabilizer,
                }
            )
            remaining.difference_update(orbit)
        expected_count = 7 if rank_label.endswith("_1") else 8
        assert len(local_records) == expected_count
        assert (
            sum(record["quadratic_pair_orbit_size"] for record in local_records)
            == (1 << YX_DIM) - 1
        )
        records.extend(local_records)

    assert len(records) == 15
    for index, record in enumerate(records):
        record["pair_index"] = index
    return tuple(records)


def quadratic_pair_orbits_larger_profiles(
    group: Sequence[dict],
    relation_dimension: int,
) -> tuple[dict, ...]:
    """Enumerate quadratic pairs for opposite relation dimension two or three."""

    equation_representatives = (
        ("small_hyperplane_rank_1", 1),
        ("small_hyperplane_rank_2", 1 | (1 << 3)),
    )
    expected_counts = {
        2: (35, 47, 651),
        3: (62, 88, 1395),
    }
    if relation_dimension not in expected_counts:
        raise ValueError("only opposite relation dimensions two and three")
    expected_rank_one, expected_rank_two, raw_subspace_count = expected_counts[
        relation_dimension
    ]
    records = []
    all_opposite_relations = set(gf2_subspaces(YX_DIM, relation_dimension))
    assert len(all_opposite_relations) == raw_subspace_count
    for rank_label, equation in equation_representatives:
        small_relations = gf2_nullspace((equation,), XY_DIM)
        hyperplane_stabilizer = tuple(
            element
            for element in group
            if gf2_image_basis(element["xy"], small_relations) == small_relations
        )
        expected_order = 48 if rank_label.endswith("_1") else 24
        assert len(hyperplane_stabilizer) == expected_order

        remaining = set(all_opposite_relations)
        local_records = []
        while remaining:
            representative = min(remaining)
            orbit = {
                gf2_image_basis(element["yx"], representative)
                for element in hyperplane_stabilizer
            }
            pair_stabilizer = tuple(
                element
                for element in hyperplane_stabilizer
                if gf2_image_basis(element["yx"], representative) == representative
            )
            local_records.append(
                {
                    "small_rank_label": rank_label,
                    "small_dual_equation": equation,
                    "small_relation_basis": small_relations,
                    "opposite_relation_basis": representative,
                    "quadratic_pair_orbit_size": len(orbit),
                    "pair_stabilizer": pair_stabilizer,
                }
            )
            remaining.difference_update(orbit)
        expected_count = (
            expected_rank_one if rank_label.endswith("_1") else expected_rank_two
        )
        assert len(local_records) == expected_count
        assert (
            sum(record["quadratic_pair_orbit_size"] for record in local_records)
            == raw_subspace_count
        )
        records.extend(local_records)

    assert len(records) == expected_rank_one + expected_rank_two
    for index, record in enumerate(records):
        record["pair_index"] = index
    return tuple(records)


def universal_cubic_duals(pair: dict) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Return universal quotient-dual spaces in XYX and YXY."""

    p = pair["small_dual_equation"]
    q = gf2_nullspace(
        (pair["opposite_relation_generator"],),
        YX_DIM,
    )
    universal_xyx = gf2_intersection_basis(
        tensor_space((p,), gf2_standard_basis(X_DIM), X_DIM),
        tensor_space(gf2_standard_basis(X_DIM), q, YX_DIM),
    )
    universal_yxy = gf2_intersection_basis(
        tensor_space(q, gf2_standard_basis(Y_DIM), Y_DIM),
        tensor_space(gf2_standard_basis(Y_DIM), (p,), XY_DIM),
    )
    return universal_xyx, universal_yxy


def universal_cubic_duals_larger_profiles(
    pair: dict,
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Return universal cubic quotient duals from a relation-space basis."""

    p = pair["small_dual_equation"]
    q = gf2_nullspace(pair["opposite_relation_basis"], YX_DIM)
    universal_xyx = gf2_intersection_basis(
        tensor_space((p,), gf2_standard_basis(X_DIM), X_DIM),
        tensor_space(gf2_standard_basis(X_DIM), q, YX_DIM),
    )
    universal_yxy = gf2_intersection_basis(
        tensor_space(q, gf2_standard_basis(Y_DIM), Y_DIM),
        tensor_space(gf2_standard_basis(Y_DIM), (p,), XY_DIM),
    )
    return universal_xyx, universal_yxy


def compatible_quartic_dual(
    cubic_xyx: Sequence[int],
    cubic_yxy: Sequence[int],
) -> tuple[int, ...]:
    """Return the universal quotient-dual intersection in YXYX."""

    return gf2_intersection_basis(
        tensor_space(cubic_yxy, gf2_standard_basis(X_DIM), X_DIM),
        tensor_space(gf2_standard_basis(Y_DIM), cubic_xyx, XYX_DIM),
    )


def triple_key(
    cubic_xyx: Sequence[int],
    cubic_yxy: Sequence[int],
    quartic: Sequence[int],
) -> tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]:
    return (
        tuple(cubic_xyx),
        tuple(cubic_yxy),
        tuple(quartic),
    )


def transformed_triple(key: tuple, group_element: dict) -> tuple:
    cubic_xyx, cubic_yxy, quartic = key
    return triple_key(
        gf2_image_basis(group_element["dual_xyx"], cubic_xyx),
        gf2_image_basis(group_element["dual_yxy"], cubic_yxy),
        gf2_image_basis(group_element["dual_yxyx"], quartic),
    )


def canonical_triple(key: tuple, pair_stabilizer: Sequence[dict]) -> tuple:
    return min(transformed_triple(key, element) for element in pair_stabilizer)


def tail_gauge_rank(relation_yx: int, quartic_dual: int) -> int:
    """Return the rank of cubic arrow-lift gauge on the one tail coordinate.

    The possible tail is a map from the one-dimensional YX relation line to
    the one-dimensional YXYX quotient.  Hence the gauge image has rank zero
    or one.  We test all coefficients of the linear map without choosing
    quotient representatives.
    """

    # Change an X arrow x_old by an arbitrary XYX cubic.
    for x_old in range(X_DIM):
        for x_1, y_2, x_3 in itertools.product(
            range(X_DIM),
            range(Y_DIM),
            range(X_DIM),
        ):
            coefficient = 0
            for y_0 in range(Y_DIM):
                relation_position = y_0 * X_DIM + x_old
                quartic_position = ((y_0 * X_DIM + x_1) * Y_DIM + y_2) * X_DIM + x_3
                coefficient ^= ((relation_yx >> relation_position) & 1) & (
                    (quartic_dual >> quartic_position) & 1
                )
            if coefficient:
                return 1

    # Change a Y arrow y_old by an arbitrary YXY cubic.
    for y_old in range(Y_DIM):
        for y_0, x_1, y_2 in itertools.product(
            range(Y_DIM),
            range(X_DIM),
            range(Y_DIM),
        ):
            coefficient = 0
            for x_3 in range(X_DIM):
                relation_position = y_old * X_DIM + x_3
                quartic_position = ((y_0 * X_DIM + x_1) * Y_DIM + y_2) * X_DIM + x_3
                coefficient ^= ((relation_yx >> relation_position) & 1) & (
                    (quartic_dual >> quartic_position) & 1
                )
            if coefficient:
                return 1
    return 0


def coordinates_in_basis(value: int, basis: Sequence[int]) -> int:
    """Return coordinates of a vector in a small independent basis."""

    for coordinates in range(1 << len(basis)):
        if gf2_apply_linear_map(basis, coordinates) == value:
            return coordinates
    raise ValueError("the vector does not lie in the supplied basis")


def action_on_invariant_basis(
    ambient_columns: Sequence[int],
    basis: Sequence[int],
) -> tuple[int, ...]:
    """Restrict an ambient action to a stable subspace basis."""

    return tuple(
        coordinates_in_basis(
            gf2_apply_linear_map(ambient_columns, vector),
            basis,
        )
        for vector in basis
    )


def bilinear_tail_value(
    tail: int,
    left: int,
    right: int,
    right_dimension: int,
) -> int:
    """Evaluate a row-major binary bilinear form."""

    answer = 0
    for left_index in range(left.bit_length()):
        if not left >> left_index & 1:
            continue
        row = (tail >> (left_index * right_dimension)) & ((1 << right_dimension) - 1)
        answer ^= dot(row, right)
    return answer


def transform_bilinear_tail(
    tail: int,
    relation_basis: Sequence[int],
    quartic_dual_basis: Sequence[int],
    group_element: dict,
) -> int:
    """Transport a tail under a stabilizer of its relation and quartic spaces."""

    relation_action = action_on_invariant_basis(
        group_element["yx"],
        relation_basis,
    )
    quartic_action = action_on_invariant_basis(
        group_element["dual_yxyx"],
        quartic_dual_basis,
    )
    inverse_relation = inverse_columns(relation_action)
    inverse_quartic = inverse_columns(quartic_action)
    answer = 0
    for relation_index in range(len(relation_basis)):
        relation_preimage = gf2_apply_linear_map(
            inverse_relation,
            1 << relation_index,
        )
        for quartic_index in range(len(quartic_dual_basis)):
            quartic_preimage = gf2_apply_linear_map(
                inverse_quartic,
                1 << quartic_index,
            )
            if bilinear_tail_value(
                tail,
                relation_preimage,
                quartic_preimage,
                len(quartic_dual_basis),
            ):
                answer |= 1 << (
                    relation_index * len(quartic_dual_basis) + quartic_index
                )
    return answer


def tail_arrow_lift_gauge_basis(
    relation_basis: Sequence[int],
    quartic_dual_basis: Sequence[int],
) -> tuple[int, ...]:
    """Return the complete cubic arrow-lift image in Hom(R,A4)."""

    gauge_vectors = []
    quartic_dimension = len(quartic_dual_basis)

    # Change an X arrow x_old by an arbitrary XYX cubic.
    for x_old in range(X_DIM):
        for x_1, y_2, x_3 in itertools.product(
            range(X_DIM),
            range(Y_DIM),
            range(X_DIM),
        ):
            tail = 0
            for relation_index, relation in enumerate(relation_basis):
                for quartic_index, quartic_dual in enumerate(quartic_dual_basis):
                    coefficient = 0
                    for y_0 in range(Y_DIM):
                        relation_position = y_0 * X_DIM + x_old
                        quartic_position = (
                            (y_0 * X_DIM + x_1) * Y_DIM + y_2
                        ) * X_DIM + x_3
                        coefficient ^= ((relation >> relation_position) & 1) & (
                            (quartic_dual >> quartic_position) & 1
                        )
                    if coefficient:
                        tail |= 1 << (
                            relation_index * quartic_dimension + quartic_index
                        )
            gauge_vectors.append(tail)

    # Change a Y arrow y_old by an arbitrary YXY cubic.
    for y_old in range(Y_DIM):
        for y_0, x_1, y_2 in itertools.product(
            range(Y_DIM),
            range(X_DIM),
            range(Y_DIM),
        ):
            tail = 0
            for relation_index, relation in enumerate(relation_basis):
                for quartic_index, quartic_dual in enumerate(quartic_dual_basis):
                    coefficient = 0
                    for x_3 in range(X_DIM):
                        relation_position = y_old * X_DIM + x_3
                        quartic_position = (
                            (y_0 * X_DIM + x_1) * Y_DIM + y_2
                        ) * X_DIM + x_3
                        coefficient ^= ((relation >> relation_position) & 1) & (
                            (quartic_dual >> quartic_position) & 1
                        )
                    if coefficient:
                        tail |= 1 << (
                            relation_index * quartic_dimension + quartic_index
                        )
            gauge_vectors.append(tail)

    return gf2_canonical_basis(gauge_vectors)


def tail_matrix_rows(
    tail: int,
    relation_dimension: int,
    quartic_dimension: int,
) -> list[int]:
    mask = (1 << quartic_dimension) - 1
    return [
        (tail >> (index * quartic_dimension)) & mask
        for index in range(relation_dimension)
    ]


def tail_orbit_records(
    relation_basis: Sequence[int],
    quartic_dual_basis: Sequence[int],
    triple_stabilizer: Sequence[dict],
) -> tuple[tuple[int, ...], list[dict]]:
    """Quotient all tails by arrow lifts and the residual stabilizer."""

    gauge_basis = tail_arrow_lift_gauge_basis(
        relation_basis,
        quartic_dual_basis,
    )
    gauge_span = gf2_span(gauge_basis)
    for element in triple_stabilizer:
        assert {
            transform_bilinear_tail(
                gauge,
                relation_basis,
                quartic_dual_basis,
                element,
            )
            for gauge in gauge_span
        } == gauge_span

    tail_dimension = len(relation_basis) * len(quartic_dual_basis)
    all_tails = set(range(1 << tail_dimension))
    for element in triple_stabilizer:
        assert {
            transform_bilinear_tail(
                tail,
                relation_basis,
                quartic_dual_basis,
                element,
            )
            for tail in all_tails
        } == all_tails
    remaining = set(range(1 << tail_dimension))
    seen = set()
    records = []
    while remaining:
        representative = min(remaining)
        orbit = {
            transform_bilinear_tail(
                representative,
                relation_basis,
                quartic_dual_basis,
                element,
            )
            ^ gauge
            for element in triple_stabilizer
            for gauge in gauge_span
        }
        assert representative in orbit
        assert not seen.intersection(orbit)
        seen.update(orbit)
        rows = tail_matrix_rows(
            representative,
            len(relation_basis),
            len(quartic_dual_basis),
        )
        records.append(
            {
                "tail_bits": representative,
                "tail_matrix_rows": rows,
                "tail_matrix_rank": len(gf2_canonical_basis(rows)),
                "tail_orbit_size_in_raw_tail_space": len(orbit),
            }
        )
        remaining.difference_update(orbit)
    assert seen == all_tails
    return gauge_basis, records


def enumerate_pair_extensions(pair: dict) -> dict:
    """Enumerate cubic/quartic/tail data modulo the pair stabilizer."""

    started = time.monotonic()
    universal_xyx, universal_yxy = universal_cubic_duals(pair)

    # Direct-target layer profile requires dim XYX=2 and dim YXY=1.
    cubic_xyx_spaces = mapped_subspaces(universal_xyx, 2)
    cubic_yxy_spaces = nonzero_lines(universal_yxy)
    raw_keys = []
    quartic_dimension_counts = Counter()
    for cubic_xyx in cubic_xyx_spaces:
        for cubic_yxy in cubic_yxy_spaces:
            quartic_universal = compatible_quartic_dual(
                cubic_xyx,
                cubic_yxy,
            )
            quartic_dimension_counts[len(quartic_universal)] += 1
            for quartic_line in nonzero_lines(quartic_universal):
                raw_keys.append(triple_key(cubic_xyx, cubic_yxy, quartic_line))

    canonical = {canonical_triple(key, pair["pair_stabilizer"]) for key in raw_keys}
    assert len(set(raw_keys)) == len(raw_keys)
    raw_key_set = set(raw_keys)
    rows = []
    for key in sorted(canonical):
        cubic_xyx, cubic_yxy, quartic_line = key
        quartic = quartic_line[0]
        gauge_rank = tail_gauge_rank(
            pair["opposite_relation_generator"],
            quartic,
        )
        orbit = {
            transformed_triple(key, element) for element in pair["pair_stabilizer"]
        }
        assert orbit <= raw_key_set
        assert {
            tail_gauge_rank(
                pair["opposite_relation_generator"],
                transformed[2][0],
            )
            for transformed in orbit
        } == {gauge_rank}
        rows.append(
            {
                "cubic_xyx_dual_basis": list(cubic_xyx),
                "cubic_yxy_dual_basis": list(cubic_yxy),
                "quartic_yxyx_dual_generator": quartic,
                "extension_orbit_size": len(orbit),
                "tail_arrow_lift_gauge_rank": gauge_rank,
                "tail_class_count": 1 if gauge_rank else 2,
                "genuine_nonzero_tail_class_count": 0 if gauge_rank else 1,
            }
        )
    assert sum(row["extension_orbit_size"] for row in rows) == len(raw_keys)

    return {
        "pair_index": pair["pair_index"],
        "small_rank_label": pair["small_rank_label"],
        "small_dual_equation": pair["small_dual_equation"],
        "small_relation_basis": list(pair["small_relation_basis"]),
        "opposite_relation_generator": pair["opposite_relation_generator"],
        "quadratic_pair_orbit_size": pair["quadratic_pair_orbit_size"],
        "pair_stabilizer_order": len(pair["pair_stabilizer"]),
        "universal_cubic_dual_dimensions": [
            len(universal_xyx),
            len(universal_yxy),
        ],
        "raw_cubic_choice_count": (len(cubic_xyx_spaces) * len(cubic_yxy_spaces)),
        "raw_compatible_quartic_line_count": len(raw_keys),
        "quartic_universal_dimension_counts_before_line_choice": {
            str(key): value for key, value in sorted(quartic_dimension_counts.items())
        },
        "extension_orbit_count": len(rows),
        "gauge_rigid_nonzero_tail_orbit_count": sum(
            row["genuine_nonzero_tail_class_count"] for row in rows
        ),
        "tail_gauge_trivial_orbit_count": sum(
            row["tail_arrow_lift_gauge_rank"] == 1 for row in rows
        ),
        "extensions": rows,
        "elapsed_seconds": time.monotonic() - started,
    }


def enumerate_pair_extensions_larger_profiles(
    pair: dict,
    quartic_dimension: int,
) -> dict:
    """Enumerate a larger profile, including all square-tail orbits."""

    started = time.monotonic()
    universal_xyx, universal_yxy = universal_cubic_duals_larger_profiles(pair)
    relation_dimension = len(pair["opposite_relation_basis"])
    assert relation_dimension == quartic_dimension

    cubic_xyx_spaces = mapped_subspaces(universal_xyx, 2)
    cubic_yxy_spaces = nonzero_lines(universal_yxy)
    raw_keys = []
    quartic_dimension_counts = Counter()
    for cubic_xyx in cubic_xyx_spaces:
        for cubic_yxy in cubic_yxy_spaces:
            quartic_universal = compatible_quartic_dual(
                cubic_xyx,
                cubic_yxy,
            )
            quartic_dimension_counts[len(quartic_universal)] += 1
            for quartic_space in mapped_subspaces(
                quartic_universal,
                quartic_dimension,
            ):
                raw_keys.append(triple_key(cubic_xyx, cubic_yxy, quartic_space))

    canonical = {canonical_triple(key, pair["pair_stabilizer"]) for key in raw_keys}
    assert len(set(raw_keys)) == len(raw_keys)
    raw_key_set = set(raw_keys)
    rows = []
    for key in sorted(canonical):
        cubic_xyx, cubic_yxy, quartic_space = key
        orbit = {
            transformed_triple(key, element) for element in pair["pair_stabilizer"]
        }
        assert orbit <= raw_key_set
        triple_stabilizer = tuple(
            element
            for element in pair["pair_stabilizer"]
            if transformed_triple(key, element) == key
        )
        gauge_basis, tail_records = tail_orbit_records(
            pair["opposite_relation_basis"],
            quartic_space,
            triple_stabilizer,
        )
        rows.append(
            {
                "cubic_xyx_dual_basis": list(cubic_xyx),
                "cubic_yxy_dual_basis": list(cubic_yxy),
                "quartic_yxyx_dual_basis": list(quartic_space),
                "extension_orbit_size": len(orbit),
                "triple_stabilizer_order": len(triple_stabilizer),
                "tail_arrow_lift_gauge_basis": list(gauge_basis),
                "tail_arrow_lift_gauge_rank": len(gauge_basis),
                "tail_quotient_dimension_before_stabilizer": (
                    relation_dimension * quartic_dimension - len(gauge_basis)
                ),
                "tail_class_count": len(tail_records),
                "nonzero_tail_class_count": sum(
                    record["tail_bits"] != 0 for record in tail_records
                ),
                "tail_orbits": tail_records,
            }
        )
    assert sum(row["extension_orbit_size"] for row in rows) == len(raw_keys)

    return {
        "pair_index": pair["pair_index"],
        "small_rank_label": pair["small_rank_label"],
        "small_dual_equation": pair["small_dual_equation"],
        "small_relation_basis": list(pair["small_relation_basis"]),
        "opposite_relation_basis": list(pair["opposite_relation_basis"]),
        "quadratic_pair_orbit_size": pair["quadratic_pair_orbit_size"],
        "pair_stabilizer_order": len(pair["pair_stabilizer"]),
        "universal_cubic_dual_dimensions": [
            len(universal_xyx),
            len(universal_yxy),
        ],
        "raw_cubic_choice_count": (len(cubic_xyx_spaces) * len(cubic_yxy_spaces)),
        "raw_compatible_quartic_space_count": len(raw_keys),
        "quartic_universal_dimension_counts_before_space_choice": {
            str(key): value for key, value in sorted(quartic_dimension_counts.items())
        },
        "extension_orbit_count": len(rows),
        "tail_class_count": sum(row["tail_class_count"] for row in rows),
        "nonzero_tail_class_count": sum(
            row["nonzero_tail_class_count"] for row in rows
        ),
        "extensions": rows,
        "elapsed_seconds": time.monotonic() - started,
    }


def alternating_words(
    start: int,
    length: int,
) -> tuple[tuple[str, ...], ...]:
    choices = []
    vertex = start
    for _ in range(length):
        if vertex == 0:
            choices.append(X_NAMES)
            vertex = 1
        else:
            choices.append(Y_NAMES)
            vertex = 0
    return tuple(itertools.product(*choices))


def path_element(generators: dict, word: Sequence[str]):
    answer = generators[word[0]]
    for arrow in word[1:]:
        answer = answer * generators[arrow]
    return answer


def vector_element(generators: dict, words: Sequence[Sequence[str]], bits: int):
    terms = [
        path_element(generators, word)
        for index, word in enumerate(words)
        if bits >> index & 1
    ]
    if not terms:
        raise ValueError("a zero relation vector was supplied")
    answer = terms[0]
    for term in terms[1:]:
        answer = answer + term
    return answer


def transpose_matrix(matrix: Sequence[Sequence[int]]) -> list[list[int]]:
    return [list(row) for row in zip(*matrix, strict=True)]


def simple_resolution_pilot(quotient, max_depth: int) -> list[dict]:
    records = []
    for simple_index, simple in enumerate(quotient.simple_modules()):
        current = simple
        syzygies = []
        recurrence_depth = None
        termination = None
        for depth in range(1, max_depth + 1):
            current = current.first_syzygy()
            syzygies.append(
                {
                    "depth": depth,
                    "dimension_vector": list(current.dimension_vector),
                    "is_zero": current.is_zero,
                    "is_projective": current.is_projective,
                }
            )
            if current.is_zero or current.is_projective:
                termination = depth
                break
            if simple.is_direct_summand_of(current):
                recurrence_depth = depth
                break
        records.append(
            {
                "simple_index": simple_index,
                "termination_depth": termination,
                "root_simple_recurrence_depth": recurrence_depth,
                "syzygies": syzygies,
            }
        )
    return records


def build_qpa_pilot(
    pair: dict,
    extension: dict,
    *,
    use_nonzero_tail: bool,
    max_resolution_depth: int,
) -> dict:
    """Build and check one actual filtered quotient through QPA."""

    import qpa

    started = time.monotonic()
    arrows = [("v0", "v1", name) for name in X_NAMES] + [
        ("v1", "v0", name) for name in Y_NAMES
    ]
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(["v0", "v1"], arrows),
    )
    generators = {name: parent.generator(name) for name in X_NAMES + Y_NAMES}
    xy_words = alternating_words(0, 2)
    yx_words = alternating_words(1, 2)
    xyx_words = alternating_words(0, 3)
    yxy_words = alternating_words(1, 3)
    xyxy_words = alternating_words(0, 4)
    yxyx_words = alternating_words(1, 4)
    assert tuple(
        map(len, (xy_words, yx_words, xyx_words, yxy_words, xyxy_words, yxyx_words))
    ) == (
        XY_DIM,
        YX_DIM,
        XYX_DIM,
        YXY_DIM,
        XYXY_DIM,
        YXYX_DIM,
    )

    relations = [
        vector_element(generators, xy_words, value)
        for value in pair["small_relation_basis"]
    ]
    opposite_relation = vector_element(
        generators,
        yx_words,
        pair["opposite_relation_generator"],
    )
    quartic_dual = extension["quartic_yxyx_dual_generator"]
    tail_position = next(
        index for index in range(YXYX_DIM) if quartic_dual >> index & 1
    )
    if use_nonzero_tail:
        opposite_relation = opposite_relation + path_element(
            generators,
            yxyx_words[tail_position],
        )
    relations.append(opposite_relation)

    cubic_xyx_relations = gf2_nullspace(
        extension["cubic_xyx_dual_basis"],
        XYX_DIM,
    )
    cubic_yxy_relations = gf2_nullspace(
        extension["cubic_yxy_dual_basis"],
        YXY_DIM,
    )
    relations.extend(
        vector_element(generators, xyx_words, value) for value in cubic_xyx_relations
    )
    relations.extend(
        vector_element(generators, yxy_words, value) for value in cubic_yxy_relations
    )

    # The direct-target profile has zero degree-four layer starting at v0.
    relations.extend(path_element(generators, word) for word in xyxy_words)
    relations.extend(
        vector_element(generators, yxyx_words, value)
        for value in gf2_nullspace((quartic_dual,), YXYX_DIM)
    )

    quotient_started = time.monotonic()
    quotient = parent.quotient(relations)
    quotient_seconds = time.monotonic() - quotient_started
    dimension_value = quotient.dimension()
    dimension = int(dimension_value) if dimension_value is not None else None
    raw_cartan = qpa.QuiverAlgebra.from_quotient_algebra(quotient).cartan_matrix()
    repository_cartan = transpose_matrix(raw_cartan)
    assert dimension == 17
    assert raw_cartan == QPA_ROW_PROJECTIVE_CARTAN
    assert repository_cartan == TARGET_CARTAN
    assert quotient.is_admissible
    assert quotient.loewy_length == 5
    reduced = quotient.groebner_basis.completely_reduced_basis()
    inhomogeneous_relations = [
        str(relation)
        for relation in reduced.as_list
        if len({int(path.length) for path, _coefficient in relation.terms}) > 1
    ]
    if use_nonzero_tail:
        assert inhomogeneous_relations

    resolution_started = time.monotonic()
    simple_resolutions = simple_resolution_pilot(
        quotient,
        max_resolution_depth,
    )
    resolution_seconds = time.monotonic() - resolution_started
    any_recurrence = any(
        record["root_simple_recurrence_depth"] is not None
        for record in simple_resolutions
    )
    both_terminate = all(
        record["termination_depth"] is not None for record in simple_resolutions
    )
    if any_recurrence:
        homological_status = "infinite_root_simple_recurrence_certified"
    elif both_terminate:
        homological_status = "finite_global_dimension_candidate"
    else:
        homological_status = "bounded_unresolved"
    return {
        "pair_index": pair["pair_index"],
        "small_rank_label": pair["small_rank_label"],
        "opposite_relation_generator": pair["opposite_relation_generator"],
        "extension": {
            key: value for key, value in extension.items() if key != "tail_orbits"
        },
        "nonzero_tail_used": use_nonzero_tail,
        "relation_count_supplied_to_qpa": len(relations),
        "dimension": dimension,
        "qpa_row_projective_cartan": raw_cartan,
        "repository_cartan": repository_cartan,
        "is_admissible": quotient.is_admissible,
        "loewy_length": quotient.loewy_length,
        "actually_inhomogeneous": bool(inhomogeneous_relations),
        "inhomogeneous_completely_reduced_relations": (inhomogeneous_relations),
        "simple_resolution_pilot": simple_resolutions,
        "homological_status": homological_status,
        "quotient_construction_seconds": quotient_seconds,
        "resolution_seconds": resolution_seconds,
        "elapsed_seconds": time.monotonic() - started,
    }


def primal_representatives_dual_to(
    dual_basis: Sequence[int],
    ambient_dimension: int,
) -> tuple[int, ...]:
    """Choose primal ambient vectors dual to the supplied covector basis."""

    coordinate_columns = []
    primal_positions = []
    for position in range(ambient_dimension):
        column = sum(
            ((covector >> position) & 1) << index
            for index, covector in enumerate(dual_basis)
        )
        if column in gf2_span(coordinate_columns):
            continue
        coordinate_columns.append(column)
        primal_positions.append(position)
        if len(coordinate_columns) == len(dual_basis):
            break
    if len(coordinate_columns) != len(dual_basis):
        raise ValueError("the supplied covectors are dependent")

    representatives = []
    for target_index in range(len(dual_basis)):
        source = next(
            value
            for value in range(1 << len(coordinate_columns))
            if gf2_apply_linear_map(coordinate_columns, value) == 1 << target_index
        )
        representative = 0
        for source_index, position in enumerate(primal_positions):
            if source >> source_index & 1:
                representative |= 1 << position
        representatives.append(representative)
    assert all(
        dot(covector, representative) == (left_index == right_index)
        for left_index, covector in enumerate(dual_basis)
        for right_index, representative in enumerate(representatives)
    )
    return tuple(representatives)


def build_qpa_larger_profile(
    pair: dict,
    extension: dict,
    tail_record: dict,
    *,
    max_resolution_depth: int,
) -> dict:
    """Build one exact larger-profile tail class through QPA."""

    import qpa

    started = time.monotonic()
    arrows = [("v0", "v1", name) for name in X_NAMES] + [
        ("v1", "v0", name) for name in Y_NAMES
    ]
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(["v0", "v1"], arrows),
    )
    generators = {name: parent.generator(name) for name in X_NAMES + Y_NAMES}
    xy_words = alternating_words(0, 2)
    yx_words = alternating_words(1, 2)
    xyx_words = alternating_words(0, 3)
    yxy_words = alternating_words(1, 3)
    xyxy_words = alternating_words(0, 4)
    yxyx_words = alternating_words(1, 4)

    relations = [
        vector_element(generators, xy_words, value)
        for value in pair["small_relation_basis"]
    ]
    quartic_dual_basis = extension["quartic_yxyx_dual_basis"]
    primal_quartic_basis = primal_representatives_dual_to(
        quartic_dual_basis,
        YXYX_DIM,
    )
    tail_rows = tail_record["tail_matrix_rows"]
    for relation_index, relation_bits in enumerate(pair["opposite_relation_basis"]):
        relation = vector_element(generators, yx_words, relation_bits)
        tail_coefficients = tail_rows[relation_index]
        if tail_coefficients:
            tail_path_bits = gf2_apply_linear_map(
                primal_quartic_basis,
                tail_coefficients,
            )
            relation = relation + vector_element(
                generators,
                yxyx_words,
                tail_path_bits,
            )
        relations.append(relation)

    cubic_xyx_relations = gf2_nullspace(
        extension["cubic_xyx_dual_basis"],
        XYX_DIM,
    )
    cubic_yxy_relations = gf2_nullspace(
        extension["cubic_yxy_dual_basis"],
        YXY_DIM,
    )
    relations.extend(
        vector_element(generators, xyx_words, value) for value in cubic_xyx_relations
    )
    relations.extend(
        vector_element(generators, yxy_words, value) for value in cubic_yxy_relations
    )
    relations.extend(path_element(generators, word) for word in xyxy_words)
    relations.extend(
        vector_element(generators, yxyx_words, value)
        for value in gf2_nullspace(
            quartic_dual_basis,
            YXYX_DIM,
        )
    )

    quotient_started = time.monotonic()
    quotient = parent.quotient(relations)
    quotient_seconds = time.monotonic() - quotient_started
    dimension_value = quotient.dimension()
    dimension = int(dimension_value) if dimension_value is not None else None
    raw_cartan = qpa.QuiverAlgebra.from_quotient_algebra(quotient).cartan_matrix()
    repository_cartan = transpose_matrix(raw_cartan)
    assert dimension == 17
    assert raw_cartan == QPA_ROW_PROJECTIVE_CARTAN
    assert repository_cartan == TARGET_CARTAN
    assert quotient.is_admissible
    assert quotient.loewy_length == 5

    reduced = quotient.groebner_basis.completely_reduced_basis()
    inhomogeneous_relations = [
        str(relation)
        for relation in reduced.as_list
        if len({int(path.length) for path, _coefficient in relation.terms}) > 1
    ]
    if tail_record["tail_bits"]:
        assert inhomogeneous_relations

    resolution_started = time.monotonic()
    simple_resolutions = simple_resolution_pilot(
        quotient,
        max_resolution_depth,
    )
    resolution_seconds = time.monotonic() - resolution_started
    any_recurrence = any(
        record["root_simple_recurrence_depth"] is not None
        for record in simple_resolutions
    )
    both_terminate = all(
        record["termination_depth"] is not None for record in simple_resolutions
    )
    if any_recurrence:
        homological_status = "infinite_root_simple_recurrence_certified"
    elif both_terminate:
        homological_status = "finite_global_dimension_candidate"
    else:
        homological_status = "bounded_unresolved"

    return {
        "pair_index": pair["pair_index"],
        "small_rank_label": pair["small_rank_label"],
        "opposite_relation_basis": list(pair["opposite_relation_basis"]),
        "extension": {
            key: value for key, value in extension.items() if key != "tail_orbits"
        },
        "tail_record": tail_record,
        "nonzero_tail_used": bool(tail_record["tail_bits"]),
        "relation_count_supplied_to_qpa": len(relations),
        "dimension": dimension,
        "qpa_row_projective_cartan": raw_cartan,
        "repository_cartan": repository_cartan,
        "is_admissible": quotient.is_admissible,
        "loewy_length": quotient.loewy_length,
        "actually_inhomogeneous": bool(inhomogeneous_relations),
        "inhomogeneous_completely_reduced_relations": (inhomogeneous_relations),
        "simple_resolution_pilot": simple_resolutions,
        "homological_status": homological_status,
        "quotient_construction_seconds": quotient_seconds,
        "resolution_seconds": resolution_seconds,
        "elapsed_seconds": time.monotonic() - started,
    }


def run_larger_profile(
    args: argparse.Namespace,
    group: Sequence[dict],
    started: float,
    relation_dimension: int,
) -> None:
    """Run a larger profile's exact combinatorics and requested QPA screen."""

    pairs = quadratic_pair_orbits_larger_profiles(
        group,
        relation_dimension,
    )
    if args.all_pairs:
        selected_indices = list(range(len(pairs)))
    else:
        selected_indices = args.pair_index or [0]
    if any(index < 0 or index >= len(pairs) for index in selected_indices):
        raise ValueError(f"a pair index lies outside 0,...,{len(pairs) - 1}")
    if len(selected_indices) != len(set(selected_indices)):
        raise ValueError("pair indices must be distinct")

    selected_records = [
        enumerate_pair_extensions_larger_profiles(
            pairs[index],
            relation_dimension,
        )
        for index in selected_indices
    ]
    candidates = []
    for pair_record in selected_records:
        pair = pairs[pair_record["pair_index"]]
        for extension in pair_record["extensions"]:
            for tail_record in extension["tail_orbits"]:
                candidates.append((pair, extension, tail_record))

    pilot_candidates = candidates
    if not args.qpa_all_selected and args.qpa_pilot_tail != "any":
        want_nonzero = args.qpa_pilot_tail == "nonzero"
        pilot_candidates = [
            candidate
            for candidate in candidates
            if bool(candidate[2]["tail_bits"]) == want_nonzero
        ]
    qpa_limit = len(candidates) if args.qpa_all_selected else args.qpa_pilot_count
    qpa_pilots = [
        build_qpa_larger_profile(
            pair,
            extension,
            tail_record,
            max_resolution_depth=args.max_resolution_depth,
        )
        for pair, extension, tail_record in pilot_candidates[:qpa_limit]
    ]
    if args.qpa_all_selected:
        assert len(qpa_pilots) == len(candidates)

    qpa_status_counts = Counter(record["homological_status"] for record in qpa_pilots)
    qpa_tail_status_counts = Counter(
        (
            "nonzero_tail" if record["nonzero_tail_used"] else "zero_tail",
            record["homological_status"],
        )
        for record in qpa_pilots
    )
    layer_one = "(3,2)"
    layer_two = f"(1,{6 - relation_dimension})"
    layer_three = "(2,1)"
    layer_four = f"(0,{relation_dimension})"
    result = {
        "metadata": {
            "scope": (
                "GF(2), dimension 17, repository Cartan [[2,3],[5,7]], "
                "direct arrows (3 from 0 to 1, 2 from 1 to 0), layers "
                f"{layer_one}|{layer_two}|{layer_three}|{layer_four}, "
                "graded quadratic relation dimensions "
                f"(5,{relation_dimension})"
            ),
            "field": "GF(2)",
            "path_convention": "paths multiply left-to-right",
            "module_side": "right modules in QPA screens",
            "engine": f"qpa-rust Python binding {version('qpa-rust')}",
            "command": " ".join(sys.argv),
            "parameterization": (
                "quadratic pair; quotient-dual cubic subspaces H_XYX,H_YXY; "
                f"{relation_dimension}-dimensional quotient-dual quartic "
                "space W_YXYX; all tails R_YX->A4 modulo the full cubic "
                "arrow-lift image and the residual triple stabilizer"
            ),
            "filtered_isomorphism_scope": (
                "exact fixed-target algebra isomorphism classes, using "
                "primitive-idempotent conjugacy, GL(X)xGL(Y), and every "
                "same-endpoint cubic arrow correction"
            ),
        },
        "quadratic_pair_summary": {
            "group_order": len(group),
            "small_rank_one_pair_orbits": sum(
                pair["small_rank_label"].endswith("_1") for pair in pairs
            ),
            "small_rank_two_pair_orbits": sum(
                pair["small_rank_label"].endswith("_2") for pair in pairs
            ),
            "total_pair_orbits": len(pairs),
            "selected_pair_indices": selected_indices,
        },
        "selected_pairs": selected_records,
        "selected_extension_tail_class_count": len(candidates),
        "qpa_screen_summary": {
            "requested_all_selected": args.qpa_all_selected,
            "screened_tail_classes": len(qpa_pilots),
            "status_counts": dict(sorted(qpa_status_counts.items())),
            "tail_status_counts": {
                f"{tail}::{status}": count
                for (tail, status), count in sorted(qpa_tail_status_counts.items())
            },
        },
        "qpa_pilots": qpa_pilots,
        "elapsed_seconds": time.monotonic() - started,
    }
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                "selected_pair_indices": selected_indices,
                "selected_extension_orbits": sum(
                    record["extension_orbit_count"] for record in selected_records
                ),
                "selected_nonzero_tail_classes": sum(
                    record["nonzero_tail_class_count"] for record in selected_records
                ),
                "selected_extension_tail_classes": len(candidates),
                "qpa_pilots": len(qpa_pilots),
                "qpa_status_counts": dict(sorted(qpa_status_counts.items())),
                "elapsed_seconds": result["elapsed_seconds"],
            },
            sort_keys=True,
        )
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument(
        "--profile",
        choices=("5-1", "5-2", "5-3"),
        default="5-1",
        help="graded quadratic-relation profile (default: 5-1)",
    )
    parser.add_argument(
        "--pair-index",
        action="append",
        type=int,
        help=(
            "quadratic-pair index to enumerate; repeat for a bounded sample "
            "(default: index 0)"
        ),
    )
    parser.add_argument(
        "--all-pairs",
        action="store_true",
        help="enumerate every pair for the selected profile",
    )
    parser.add_argument(
        "--qpa-pilot-count",
        default=0,
        type=int,
        help=("build at most this many selected tail classes through QPA"),
    )
    parser.add_argument(
        "--qpa-pilot-tail",
        choices=("any", "zero", "nonzero"),
        default="any",
        help=(
            "restrict bounded QPA pilots by tail type; ignored by the "
            "all-selected screen"
        ),
    )
    parser.add_argument(
        "--qpa-all-selected",
        action="store_true",
        help=(
            "screen every tail class over the selected extension orbits; "
            "use only after an explicit bounded-run decision"
        ),
    )
    parser.add_argument("--max-resolution-depth", default=3, type=int)
    args = parser.parse_args()

    if args.all_pairs and args.pair_index:
        parser.error("--all-pairs and --pair-index are mutually exclusive")
    if args.qpa_pilot_count < 0:
        parser.error("--qpa-pilot-count must be nonnegative")
    if args.qpa_all_selected and args.qpa_pilot_count:
        parser.error("--qpa-all-selected and --qpa-pilot-count are mutually exclusive")
    if args.max_resolution_depth < 1:
        parser.error("--max-resolution-depth must be positive")

    started = time.monotonic()
    assert tail_gauge_rank(1, 1) == 1
    assert len(tail_arrow_lift_gauge_basis((1,), (1,))) == 1
    group = group_records()
    if args.profile in {"5-2", "5-3"}:
        run_larger_profile(
            args,
            group,
            started,
            int(args.profile[-1]),
        )
        return

    pairs = quadratic_pair_orbits(group)
    if args.all_pairs:
        selected_indices = list(range(len(pairs)))
    else:
        selected_indices = args.pair_index or [0]
    if any(index < 0 or index >= len(pairs) for index in selected_indices):
        parser.error("a pair index lies outside 0,...,14")
    if len(selected_indices) != len(set(selected_indices)):
        parser.error("pair indices must be distinct")

    selected_records = [
        enumerate_pair_extensions(pairs[index]) for index in selected_indices
    ]

    candidates = []
    for pair_record in selected_records:
        pair = pairs[pair_record["pair_index"]]
        for extension in pair_record["extensions"]:
            # The zero tail is always one class.
            candidates.append((pair, extension, False))
            # A second, genuine nonzero class exists exactly when the
            # arrow-lift gauge image is zero.
            if extension["genuine_nonzero_tail_class_count"]:
                candidates.append((pair, extension, True))

    qpa_pilots = []
    pilot_candidates = candidates
    if not args.qpa_all_selected and args.qpa_pilot_tail != "any":
        want_nonzero = args.qpa_pilot_tail == "nonzero"
        pilot_candidates = [
            candidate for candidate in candidates if candidate[2] == want_nonzero
        ]
    qpa_limit = len(candidates) if args.qpa_all_selected else args.qpa_pilot_count
    if qpa_limit:
        for pair, extension, nonzero_tail in pilot_candidates[:qpa_limit]:
            qpa_pilots.append(
                build_qpa_pilot(
                    pair,
                    extension,
                    use_nonzero_tail=nonzero_tail,
                    max_resolution_depth=args.max_resolution_depth,
                )
            )
    if args.qpa_all_selected:
        assert len(qpa_pilots) == len(candidates)

    qpa_status_counts = Counter(record["homological_status"] for record in qpa_pilots)
    qpa_tail_status_counts = Counter(
        (
            "nonzero_tail" if record["nonzero_tail_used"] else "zero_tail",
            record["homological_status"],
        )
        for record in qpa_pilots
    )

    result = {
        "metadata": {
            "scope": (
                "GF(2), dimension 17, repository Cartan [[2,3],[5,7]], "
                "direct arrows (3 from 0 to 1, 2 from 1 to 0), layers "
                "(3,2)|(1,5)|(2,1)|(0,1), graded quadratic relation "
                "dimensions (5,1)"
            ),
            "planning_label_correction": (
                "the next-frontier handoff's abstract (2,3) label uses the "
                "opposite starting-vertex orientation; a direct right-path "
                "presentation of the repository target uses (3,2)"
            ),
            "field": "GF(2)",
            "path_convention": "paths multiply left-to-right",
            "module_side": "right modules in QPA pilots",
            "engine": f"qpa-rust Python binding {version('qpa-rust')}",
            "command": " ".join(sys.argv),
            "parameterization": (
                "quadratic pair; quotient-dual cubic subspaces H_XYX,H_YXY; "
                "quotient-dual quartic line W_YXYX inside both factor "
                "intersections; the only filtered tail R_YX->W_YXYX modulo "
                "all cubic arrow-lift changes"
            ),
            "per_pair_raw_upper_bound": (
                "at most 7 choices of the 2-space H_XYX, 3 choices of the "
                "line H_YXY, and 7 compatible quartic lines: at most 147 "
                "raw triples before the pair stabilizer"
            ),
        },
        "quadratic_pair_summary": {
            "group_order": len(group),
            "small_rank_one_pair_orbits": sum(
                pair["small_rank_label"].endswith("_1") for pair in pairs
            ),
            "small_rank_two_pair_orbits": sum(
                pair["small_rank_label"].endswith("_2") for pair in pairs
            ),
            "total_pair_orbits": len(pairs),
            "selected_pair_indices": selected_indices,
        },
        "selected_pairs": selected_records,
        "selected_extension_tail_class_count": len(candidates),
        "qpa_screen_summary": {
            "requested_all_selected": args.qpa_all_selected,
            "screened_tail_classes": len(qpa_pilots),
            "status_counts": dict(sorted(qpa_status_counts.items())),
            "tail_status_counts": {
                f"{tail}::{status}": count
                for (tail, status), count in sorted(qpa_tail_status_counts.items())
            },
        },
        "qpa_pilots": qpa_pilots,
        "elapsed_seconds": time.monotonic() - started,
    }
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                "selected_pair_indices": selected_indices,
                "selected_extension_orbits": sum(
                    record["extension_orbit_count"] for record in selected_records
                ),
                "selected_genuine_tail_orbits": sum(
                    record["gauge_rigid_nonzero_tail_orbit_count"]
                    for record in selected_records
                ),
                "selected_extension_tail_classes": len(candidates),
                "qpa_pilots": len(qpa_pilots),
                "qpa_status_counts": dict(sorted(qpa_status_counts.items())),
                "elapsed_seconds": result["elapsed_seconds"],
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
