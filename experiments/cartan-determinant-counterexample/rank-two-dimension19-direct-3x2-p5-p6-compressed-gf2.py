#!/usr/bin/env python3
"""Compressed GF(2) census for dimension-19 direct-(3,2) P5/P6.

The homogeneous stage fixes the pure cubic tensor q to one of its two
exterior-line normal forms, then enumerates only E,F,P satisfying the rigid
normal form and all degree-three/four/five ideal-closure tests.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    equation_rref,
    gf2_canonical_basis,
    gf2_complement_basis,
    gf2_extend_bipartite_left,
    gf2_extend_bipartite_right,
    gf2_full_left_factor_space,
    gf2_full_right_factor_space,
    gf2_image_basis,
    gf2_invertible_column_matrices,
    gf2_intersection_basis,
    gf2_minimal_bipartite_relation_layers,
    gf2_nullspace,
    gf2_primal_representatives_dual_to,
    gf2_span,
    gf2_standard_basis,
    gf2_subspaces,
    gf2_subspaces_inside,
    gf2_tensor,
    gf2_tensor_endomorphism_columns,
    gf2_tensor_subspace,
    gf2_universal_bipartite_next,
    positive_integral_weight,
    relation_support_pattern,
    saorin_guard_sequence,
)


ARROWS = (3, 2)
ARROW_COUNT = sum(ARROWS)
U_DIM = 3
V_DIM = 2
U_NONZERO = tuple(range(1, 1 << U_DIM))
V_NONZERO = tuple(range(1, 1 << V_DIM))
U_BASIS = gf2_standard_basis(U_DIM)
V_BASIS = gf2_standard_basis(V_DIM)


def tensor2(left: int, right: int, right_dimension: int) -> int:
    return gf2_tensor(left, right, right_dimension)


def tensor3(
    first: int,
    second: int,
    third: int,
    second_dimension: int,
    third_dimension: int,
) -> int:
    return gf2_tensor(
        gf2_tensor(first, second, second_dimension),
        third,
        third_dimension,
    )


@lru_cache(maxsize=None)
def all_subspaces(ambient_dimension: int, dimension: int):
    return gf2_subspaces(ambient_dimension, dimension)


@lru_cache(maxsize=None)
def containing_subspaces(
    ambient_dimension: int,
    target_dimension: int,
    forced: tuple[int, ...],
):
    forced = gf2_canonical_basis(forced)
    return tuple(
        space
        for space in all_subspaces(ambient_dimension, target_dimension)
        if gf2_canonical_basis((*space, *forced)) == space
    )


@lru_cache(maxsize=None)
def subspaces_inside_containing(
    ambient: tuple[int, ...],
    target_dimension: int,
    forced: tuple[int, ...],
):
    forced = gf2_canonical_basis(forced)
    return tuple(
        space
        for space in gf2_subspaces_inside(ambient, target_dimension)
        if gf2_canonical_basis((*space, *forced)) == space
    )


def contains(space: tuple[int, ...], vector: int) -> bool:
    return vector in gf2_span(space)


def dot(left: int, right: int) -> int:
    return (left & right).bit_count() & 1


@lru_cache(maxsize=None)
def coordinate_map(basis: tuple[int, ...]):
    answer = {}
    for mask in range(1 << len(basis)):
        value = 0
        for index, row in enumerate(basis):
            if mask >> index & 1:
                value ^= row
        answer[value] = mask
    return answer


def single_basis(index: int) -> int:
    return 1 << index


def concat(left: int, right: int, right_ambient_dimension: int) -> int:
    return gf2_tensor(left, right, right_ambient_dimension)


def pure_data(exterior: str):
    b0 = 1
    b1 = 1 if exterior == "repeated" else 2
    u = 1
    q = tensor3(b0, u, b1, U_DIM, V_DIM)
    return b0, b1, u, q


def enumerate_homogeneous(profile: str, exterior: str):
    if profile == "P6" and exterior != "repeated":
        raise ValueError("the compressed P6 family is repeated-pure only")
    p_dimension = 3 if profile == "P5" else 4
    b0, b1, u, q = pure_data(exterior)
    q_space = (q,)
    started = time.monotonic()
    counts = {
        "a_l_pairs": 0,
        "ef_pairs": 0,
        "cubic_capacity_passes": 0,
        "p_choices": 0,
        "quartic_passes": 0,
        "quintic_passes": 0,
    }
    flags = []
    for a in U_NONZERO:
        forced_e = gf2_canonical_basis(
            (
                tensor2(u, b1, V_DIM),
                tensor2(a, b0, V_DIM),
            )
        )
        e_choices = containing_subspaces(6, 2, forced_e)
        for ell in U_NONZERO:
            counts["a_l_pairs"] += 1
            forced_f = gf2_canonical_basis(
                (
                    tensor2(b0, u, U_DIM),
                    tensor2(b1, ell, U_DIM),
                )
            )
            f_choices = containing_subspaces(6, 3, forced_f)
            p_core = gf2_canonical_basis(
                (
                    tensor3(a, b0, u, V_DIM, U_DIM),
                    tensor3(u, b1, ell, V_DIM, U_DIM),
                )
            )
            w0 = tensor2(a, q, 12)
            w1 = tensor2(q, ell, U_DIM)
            z0 = tensor2(w0, ell, U_DIM)
            for e_space in e_choices:
                for f_space in f_choices:
                    counts["ef_pairs"] += 1
                    universal_p, universal_q = gf2_universal_bipartite_next(
                        (e_space, f_space),
                        ARROWS,
                        2,
                    )
                    if len(universal_p) < p_dimension or not contains(
                        universal_q,
                        q,
                    ):
                        continue
                    counts["cubic_capacity_passes"] += 1
                    for p_space in subspaces_inside_containing(
                        universal_p,
                        p_dimension,
                        p_core,
                    ):
                        counts["p_choices"] += 1
                        universal_w0, universal_w1 = (
                            gf2_universal_bipartite_next(
                                (p_space, q_space),
                                ARROWS,
                                3,
                            )
                        )
                        if not contains(universal_w0, w0) or not contains(
                            universal_w1,
                            w1,
                        ):
                            continue
                        counts["quartic_passes"] += 1
                        if profile == "P5":
                            universal_z0, _universal_z1 = (
                                gf2_universal_bipartite_next(
                                    ((w0,), (w1,)),
                                    ARROWS,
                                    4,
                                )
                            )
                            if not contains(universal_z0, z0):
                                continue
                            counts["quintic_passes"] += 1
                            signature = (
                                (e_space, f_space),
                                (p_space, q_space),
                                ((w0,), (w1,)),
                                ((z0,), ()),
                            )
                        else:
                            signature = (
                                (e_space, f_space),
                                (p_space, q_space),
                                ((w0,), (w1,)),
                            )
                        flags.append(signature)
    elapsed = time.monotonic() - started
    return tuple(flags), counts, elapsed


@lru_cache(maxsize=None)
def tensor_columns(
    left_columns: tuple[int, ...],
    right_columns: tuple[int, ...],
):
    return gf2_tensor_endomorphism_columns(left_columns, right_columns)


def multi_tensor_columns(factors: tuple[tuple[int, ...], ...]):
    answer = factors[0]
    for factor in factors[1:]:
        answer = tensor_columns(answer, factor)
    return answer


@lru_cache(maxsize=None)
def action_columns(
    gu: tuple[int, ...],
    gv: tuple[int, ...],
    start: int,
    degree: int,
):
    factors = []
    vertex = start
    for _ in range(degree):
        factors.append(gu if vertex == 0 else gv)
        vertex = 1 - vertex
    return multi_tensor_columns(tuple(factors))


def transform_signature(signature, gu, gv):
    return tuple(
        (
            gf2_image_basis(
                action_columns(gu, gv, 0, degree),
                h0,
            ),
            gf2_image_basis(
                action_columns(gu, gv, 1, degree),
                h1,
            ),
        )
        for degree, (h0, h1) in enumerate(signature, start=2)
    )


@lru_cache(maxsize=None)
def stabilizer(exterior: str):
    _b0, _b1, _u, q = pure_data(exterior)
    answer = []
    for gu in gf2_invertible_column_matrices(U_DIM):
        for gv in gf2_invertible_column_matrices(V_DIM):
            q_columns = action_columns(gu, gv, 1, 3)
            if gf2_image_basis(q_columns, (q,)) == (q,):
                answer.append((gu, gv))
    return tuple(answer)


def homogeneous_orbits(flags, exterior: str):
    started = time.monotonic()
    group = stabilizer(exterior)
    universe = set(flags)
    remaining = set(universe)
    representatives = []
    orbit_sizes = {}
    transformations = 0
    while remaining:
        seed = min(remaining)
        orbit = {
            transform_signature(seed, gu, gv)
            for gu, gv in group
        }
        transformations += len(group)
        if not orbit <= universe:
            raise RuntimeError("stabilizer moved a flag outside the census")
        representatives.append(min(orbit))
        orbit_sizes[len(orbit)] = orbit_sizes.get(len(orbit), 0) + 1
        remaining.difference_update(orbit)
    return (
        tuple(representatives),
        dict(sorted(orbit_sizes.items())),
        transformations,
        time.monotonic() - started,
    )


def recover_outer_vectors(signature, exterior: str):
    _e_f, (_p, q_space), (w0_space, w1_space), *_rest = signature
    q = q_space[0]
    w0 = w0_space[0]
    w1 = w1_space[0]
    a = next(
        value
        for value in U_NONZERO
        if tensor2(value, q, 12) == w0
    )
    ell = next(
        value
        for value in U_NONZERO
        if tensor2(q, value, U_DIM) == w1
    )
    _b0, _b1, u, expected_q = pure_data(exterior)
    if expected_q != q:
        raise RuntimeError("a representative moved outside the fixed q slice")
    return a, ell, u


def quadratic_gauge_value(
    relation: int,
    relation_start: int,
    lift_vertex: int,
    lift_arrow: int,
    lift_path: int,
    quartic_dual: int,
) -> int:
    """Evaluate one cubic arrow substitution in a quadratic relation."""

    image = 0
    if relation_start == 0:
        for x in range(U_DIM):
            for y in range(V_DIM):
                position = x * V_DIM + y
                if not (relation >> position & 1):
                    continue
                if lift_vertex == 0 and x == lift_arrow:
                    image ^= concat(lift_path, single_basis(y), V_DIM)
                if lift_vertex == 1 and y == lift_arrow:
                    image ^= concat(single_basis(x), lift_path, 12)
    else:
        for y in range(V_DIM):
            for x in range(U_DIM):
                position = y * U_DIM + x
                if not (relation >> position & 1):
                    continue
                if lift_vertex == 1 and y == lift_arrow:
                    image ^= concat(lift_path, single_basis(x), U_DIM)
                if lift_vertex == 0 and x == lift_arrow:
                    image ^= concat(single_basis(y), lift_path, 18)
    return dot(image, quartic_dual)


def cubic_gauge_value(
    relation: int,
    lift_vertex: int,
    lift_arrow: int,
    lift_path: int,
    quintic_dual: int,
) -> int:
    """Evaluate one cubic arrow substitution in a start-zero cubic relation."""

    image = 0
    for x0 in range(U_DIM):
        for y in range(V_DIM):
            for x1 in range(U_DIM):
                position = (x0 * V_DIM + y) * U_DIM + x1
                if not (relation >> position & 1):
                    continue
                if lift_vertex == 0 and x0 == lift_arrow:
                    suffix = tensor2(single_basis(y), single_basis(x1), U_DIM)
                    image ^= concat(lift_path, suffix, V_DIM * U_DIM)
                if lift_vertex == 1 and y == lift_arrow:
                    prefix = concat(single_basis(x0), lift_path, 12)
                    image ^= concat(prefix, single_basis(x1), U_DIM)
                if lift_vertex == 0 and x1 == lift_arrow:
                    prefix = tensor2(single_basis(x0), single_basis(y), V_DIM)
                    image ^= concat(prefix, lift_path, 18)
    return dot(image, quintic_dual)


def p5_overlap_equations(
    r0: tuple[int, ...],
    r1: tuple[int, ...],
    a: int,
    ell: int,
):
    right_r0 = gf2_extend_bipartite_right(r0, ARROWS, 0, 2)
    left_r1 = gf2_extend_bipartite_left(r1, ARROWS, 0, 2)
    overlap = gf2_intersection_basis(right_r0, left_r1)
    r0_coordinates = coordinate_map(r0)
    r1_coordinates = coordinate_map(r1)
    equations = []
    for vector in overlap:
        row = 0
        for x1 in range(U_DIM):
            if not (ell >> x1 & 1):
                continue
            slice_r0 = 0
            for x0 in range(U_DIM):
                for y in range(V_DIM):
                    source = (x0 * V_DIM + y) * U_DIM + x1
                    if vector >> source & 1:
                        slice_r0 ^= 1 << (x0 * V_DIM + y)
            row ^= r0_coordinates[slice_r0]
        for x0 in range(U_DIM):
            if not (a >> x0 & 1):
                continue
            slice_r1 = 0
            for y in range(V_DIM):
                for x1 in range(U_DIM):
                    source = (x0 * V_DIM + y) * U_DIM + x1
                    if vector >> source & 1:
                        slice_r1 ^= 1 << (y * U_DIM + x1)
            row ^= r1_coordinates[slice_r1] << len(r0)
        if row:
            equations.append(row)
    return gf2_canonical_basis(equations), overlap


def tail_complex(profile: str, exterior: str, signature):
    (e_space, f_space), (p_space, q_space), (
        w0_space,
        w1_space,
    ), *rest = signature
    a, ell, _u = recover_outer_vectors(signature, exterior)
    r0 = gf2_nullspace(e_space, 6)
    r1 = gf2_nullspace(f_space, 6)
    if (len(r0), len(r1)) != (4, 3):
        raise RuntimeError("unexpected quadratic relation dimensions")

    p_primal = gf2_primal_representatives_dual_to(p_space, 18)
    q_primal = gf2_primal_representatives_dual_to(q_space, 12)[0]
    w0 = w0_space[0]
    w1 = w1_space[0]

    cmin = ()
    equations = ()
    z0 = None
    if profile == "P5":
        i3 = gf2_nullspace(p_space, 18)
        forced3 = gf2_canonical_basis(
            (
                *gf2_extend_bipartite_right(r0, ARROWS, 0, 2),
                *gf2_extend_bipartite_left(r1, ARROWS, 0, 2),
            )
        )
        cmin = gf2_complement_basis(i3, forced3)
        expected_cmin_dimension = (
            len(
                gf2_universal_bipartite_next(
                    (e_space, f_space),
                    ARROWS,
                    2,
                )[0]
            )
            - len(p_space)
        )
        if len(cmin) != expected_cmin_dimension:
            raise RuntimeError("minimal cubic dimension mismatch")
        equations, _overlap = p5_overlap_equations(r0, r1, a, ell)
        z0 = rest[0][0][0]

    total_dimension = len(r0) + len(r1) + len(cmin)
    equation_rows = tuple(equations)
    admissible_basis = gf2_nullspace(equation_rows, total_dimension)

    gauge_columns = []
    lift_specs = []
    for arrow in range(U_DIM):
        for p_index, p_vector in enumerate(p_primal):
            lift_specs.append((0, arrow, p_vector, p_index))
    for arrow in range(V_DIM):
        lift_specs.append((1, arrow, q_primal, 0))
    for lift_vertex, lift_arrow, lift_path, _path_index in lift_specs:
        column = 0
        for index, relation in enumerate(r0):
            if quadratic_gauge_value(
                relation,
                0,
                lift_vertex,
                lift_arrow,
                lift_path,
                w0,
            ):
                column ^= 1 << index
        for index, relation in enumerate(r1):
            if quadratic_gauge_value(
                relation,
                1,
                lift_vertex,
                lift_arrow,
                lift_path,
                w1,
            ):
                column ^= 1 << (len(r0) + index)
        if profile == "P5":
            for index, relation in enumerate(cmin):
                if cubic_gauge_value(
                    relation,
                    lift_vertex,
                    lift_arrow,
                    lift_path,
                    z0,
                ):
                    column ^= 1 << (len(r0) + len(r1) + index)
        gauge_columns.append(column)
    gauge_basis = gf2_canonical_basis(gauge_columns)
    admissible_span = gf2_span(admissible_basis)
    if any(column not in admissible_span for column in gauge_basis):
        raise RuntimeError("arrow gauge violates tail admissibility")
    quotient_basis = gf2_complement_basis(admissible_basis, gauge_basis)
    return {
        "r0": r0,
        "r1": r1,
        "cmin": cmin,
        "a": a,
        "ell": ell,
        "admissible_basis": admissible_basis,
        "gauge_basis": gauge_basis,
        "admissibility_equation_rank": len(equation_rows),
        "admissible_dimension": len(admissible_basis),
        "gauge_rank": len(gauge_basis),
        "quotient_basis": quotient_basis,
        "quotient_dimension": len(quotient_basis),
        "tail_class_representatives": tuple(sorted(gf2_span(quotient_basis))),
    }


def tail_dimension_summary(profile: str, exterior: str, representatives):
    started = time.monotonic()
    distribution = {}
    admissibility_ranks = {}
    gauge_ranks = {}
    total_classes = 0
    max_dimension = 0
    records = []
    for index, signature in enumerate(representatives):
        complex_data = tail_complex(profile, exterior, signature)
        dimension = complex_data["quotient_dimension"]
        distribution[dimension] = distribution.get(dimension, 0) + 1
        rank = complex_data["admissibility_equation_rank"]
        admissibility_ranks[rank] = admissibility_ranks.get(rank, 0) + 1
        gauge_rank = complex_data["gauge_rank"]
        gauge_ranks[gauge_rank] = gauge_ranks.get(gauge_rank, 0) + 1
        class_count = 1 << dimension
        total_classes += class_count
        max_dimension = max(max_dimension, dimension)
        records.append(
            {
                "homogeneous_representative_index": index,
                "tail_quotient_dimension": dimension,
                "tail_gauge_class_count": class_count,
            }
        )
    return {
        "tail_quotient_dimension_distribution": {
            str(key): value for key, value in sorted(distribution.items())
        },
        "admissibility_equation_rank_distribution": {
            str(key): value
            for key, value in sorted(admissibility_ranks.items())
        },
        "arrow_gauge_rank_distribution": {
            str(key): value for key, value in sorted(gauge_ranks.items())
        },
        "tail_gauge_class_count_over_homogeneous_representatives": total_classes,
        "maximum_tail_quotient_dimension": max_dimension,
        "tail_complex_seconds": time.monotonic() - started,
        "tail_records": records,
    }


@lru_cache(maxsize=None)
def full_homogeneous_signature(signature):
    """Add the arrow layer and, for P6, its terminal degree-five zero."""

    base = (
        (U_BASIS, V_BASIS),
        *signature,
    )
    # P5 already records degree five as (Z0,0); its degree-six universal
    # quotient is zero because one adjacent degree-five side is zero.  P6
    # ends in degree four and needs the explicit first zero layer.
    return (*base, ((), ())) if len(signature) == 3 else base


@lru_cache(maxsize=None)
def homogeneous_minimal_relations(signature):
    full_signature = full_homogeneous_signature(signature)
    return gf2_minimal_bipartite_relation_layers(
        full_signature,
        ARROWS,
    )


def minimal_relation_data(profile: str, signature, complex_data):
    full_signature = full_homogeneous_signature(signature)
    minimal = homogeneous_minimal_relations(signature)
    if minimal[1] != (complex_data["r0"], complex_data["r1"]):
        raise RuntimeError("quadratic relation bases do not match")
    if profile == "P5" and minimal[2][0] != complex_data["cmin"]:
        raise RuntimeError("start-zero minimal cubic basis does not match")
    return full_signature, minimal


def arrow_count_vector(start: int, word: tuple[int, ...]):
    counts = [0] * ARROW_COUNT
    vertex = start
    for arrow_index in word:
        coordinate = arrow_index if vertex == 0 else U_DIM + arrow_index
        counts[coordinate] += 1
        vertex = 1 - vertex
    return tuple(counts)


@lru_cache(maxsize=None)
def relation_support(start: int, degree: int, bits: int):
    return tuple(
        sorted(
            arrow_count_vector(start, word)
            for word_index, word in enumerate(
                bipartite_words(ARROWS, start, degree)
            )
            if bits >> word_index & 1
        )
    )


def filtered_relation_additions(
    profile: str,
    signature,
    complex_data,
    tail_vector: int,
):
    additions = {}
    (e_space, f_space), _pq, (w0_space, w1_space), *rest = signature
    _ = (e_space, f_space)
    w0_primal = gf2_primal_representatives_dual_to(w0_space, 36)[0]
    w1_primal = gf2_primal_representatives_dual_to(w1_space, 36)[0]
    r0_dimension = len(complex_data["r0"])
    r1_dimension = len(complex_data["r1"])
    for index in range(r0_dimension):
        if tail_vector >> index & 1:
            additions[(2, 0, index)] = ((4, w0_primal),)
    for index in range(r1_dimension):
        if tail_vector >> (r0_dimension + index) & 1:
            additions[(2, 1, index)] = ((4, w1_primal),)
    if profile == "P5":
        z0_space = rest[0][0]
        z0_primal = gf2_primal_representatives_dual_to(z0_space, 108)[0]
        offset = r0_dimension + r1_dimension
        for index in range(len(complex_data["cmin"])):
            if tail_vector >> (offset + index) & 1:
                additions[(3, 0, index)] = ((5, z0_primal),)
    return additions


def defining_support_pattern(
    profile: str,
    signature,
    complex_data,
    tail_vector: int,
    relation_data=None,
):
    full_signature, minimal = (
        minimal_relation_data(profile, signature, complex_data)
        if relation_data is None
        else relation_data
    )
    additions = filtered_relation_additions(
        profile,
        signature,
        complex_data,
        tail_vector,
    )
    pattern = []
    for degree in range(2, len(full_signature) + 1):
        for start in (0, 1):
            for relation_index, leading_bits in enumerate(
                minimal[degree - 1][start]
            ):
                support = list(relation_support(start, degree, leading_bits))
                for target_degree, target_bits in additions.get(
                    (degree, start, relation_index),
                    (),
                ):
                    support.extend(
                        relation_support(start, target_degree, target_bits)
                    )
                if len(support) >= 2:
                    pattern.append(tuple(sorted(support)))
    return tuple(sorted(pattern))


@lru_cache(maxsize=None)
def defining_positive_weight(support_pattern):
    rref = equation_rref(support_pattern, ARROW_COUNT)
    return positive_integral_weight(rref, ARROW_COUNT)


def actual_quadratic_kernel(complex_data, tail_vector: int, start: int):
    relation_basis = (
        complex_data["r0"] if start == 0 else complex_data["r1"]
    )
    offset = 0 if start == 0 else len(complex_data["r0"])
    tail_mask = (
        tail_vector >> offset
    ) & ((1 << len(relation_basis)) - 1)
    relations = []
    for coordinates in range(1 << len(relation_basis)):
        if dot(coordinates, tail_mask):
            continue
        relation = 0
        for index, basis_vector in enumerate(relation_basis):
            if coordinates >> index & 1:
                relation ^= basis_vector
        relations.append(relation)
    return gf2_canonical_basis(relations)


def quadratic_self_summand_tests(complex_data, tail_vector: int):
    """Dimensions of the four exact quadratic top-socle intersections."""

    k0 = actual_quadratic_kernel(complex_data, tail_vector, 0)
    k1 = actual_quadratic_kernel(complex_data, tail_vector, 1)
    k0_span = gf2_span(k0)
    k1_span = gf2_span(k1)
    left_x_k0 = gf2_full_left_factor_space(k0_span, U_DIM, V_DIM)
    right_y_k0 = gf2_full_right_factor_space(k0_span, U_DIM, V_DIM)
    left_y_k1 = gf2_full_left_factor_space(k1_span, V_DIM, U_DIM)
    right_x_k1 = gf2_full_right_factor_space(k1_span, V_DIM, U_DIM)
    tests = (
        gf2_intersection_basis(
            k0,
            gf2_tensor_subspace(U_BASIS, left_y_k1, V_DIM),
        ),
        gf2_intersection_basis(
            k1,
            gf2_tensor_subspace(V_BASIS, left_x_k0, U_DIM),
        ),
        gf2_intersection_basis(
            k0,
            gf2_tensor_subspace(right_x_k1, V_BASIS, V_DIM),
        ),
        gf2_intersection_basis(
            k1,
            gf2_tensor_subspace(right_y_k0, U_BASIS, U_DIM),
        ),
    )
    return tuple(len(test) for test in tests)


@lru_cache(maxsize=None)
def functional_extension(
    basis: tuple[int, ...],
    functional_mask: int,
    ambient_dimension: int,
):
    for vector in range(1 << ambient_dimension):
        if all(
            dot(vector, row) == (functional_mask >> index & 1)
            for index, row in enumerate(basis)
        ):
            return vector
    raise RuntimeError("a subspace functional had no ambient extension")


def leading_component_product(
    relation: int,
    start: int,
    component: int,
    outgoing: int,
    opposite: bool,
) -> int:
    answer = 0
    if not opposite and start == 0:
        for y in range(V_DIM):
            if relation >> (component * V_DIM + y) & 1:
                answer ^= 1 << (y * U_DIM + outgoing)
    elif not opposite and start == 1:
        for x in range(U_DIM):
            if relation >> (component * U_DIM + x) & 1:
                answer ^= 1 << (x * V_DIM + outgoing)
    elif opposite and start == 0:
        for x in range(U_DIM):
            if relation >> (x * V_DIM + component) & 1:
                answer ^= 1 << (outgoing * U_DIM + x)
    else:
        for y in range(V_DIM):
            if relation >> (y * U_DIM + component) & 1:
                answer ^= 1 << (outgoing * V_DIM + y)
    return answer


def quartic_component_product(
    quartic_primal: int,
    start: int,
    component: int,
    outgoing: int,
    opposite: bool,
) -> int:
    answer = 0
    if not opposite and start == 0:
        for y0 in range(V_DIM):
            for x1 in range(U_DIM):
                for y1 in range(V_DIM):
                    source = ((component * V_DIM + y0) * U_DIM + x1) * V_DIM + y1
                    if quartic_primal >> source & 1:
                        target = ((y0 * U_DIM + x1) * V_DIM + y1) * U_DIM + outgoing
                        answer ^= 1 << target
    elif not opposite and start == 1:
        for x0 in range(U_DIM):
            for y1 in range(V_DIM):
                for x1 in range(U_DIM):
                    source = ((component * U_DIM + x0) * V_DIM + y1) * U_DIM + x1
                    if quartic_primal >> source & 1:
                        target = ((x0 * V_DIM + y1) * U_DIM + x1) * V_DIM + outgoing
                        answer ^= 1 << target
    elif opposite and start == 0:
        for x0 in range(U_DIM):
            for y0 in range(V_DIM):
                for x1 in range(U_DIM):
                    source = ((x0 * V_DIM + y0) * U_DIM + x1) * V_DIM + component
                    if quartic_primal >> source & 1:
                        target = ((outgoing * U_DIM + x0) * V_DIM + y0) * U_DIM + x1
                        answer ^= 1 << target
    else:
        for y0 in range(V_DIM):
            for x0 in range(U_DIM):
                for y1 in range(V_DIM):
                    source = ((y0 * U_DIM + x0) * V_DIM + y1) * U_DIM + component
                    if quartic_primal >> source & 1:
                        target = ((outgoing * V_DIM + y0) * U_DIM + x0) * V_DIM + y1
                        answer ^= 1 << target
    return answer


def self_summand_kernel_dimension(
    signature,
    complex_data,
    tail_vector: int,
    start: int,
    opposite: bool,
):
    (e_space, f_space), _pq, (w0_space, w1_space), *_rest = signature
    relation_basis = complex_data["r0"] if start == 0 else complex_data["r1"]
    opposite_relations = (
        complex_data["r1"] if start == 0 else complex_data["r0"]
    )
    quotient_dual = f_space if start == 0 else e_space
    w_primal = gf2_primal_representatives_dual_to(
        w0_space if start == 0 else w1_space,
        36,
    )[0]
    opposite_w_dual = w1_space[0] if start == 0 else w0_space[0]
    r0_dimension = len(complex_data["r0"])
    own_tail_mask = (
        tail_vector & ((1 << r0_dimension) - 1)
        if start == 0
        else (tail_vector >> r0_dimension)
        & ((1 << len(complex_data["r1"])) - 1)
    )
    opposite_tail_mask = (
        (tail_vector >> r0_dimension)
        & ((1 << len(complex_data["r1"])) - 1)
        if start == 0
        else tail_vector & ((1 << r0_dimension) - 1)
    )
    opposite_tail_extension = functional_extension(
        opposite_relations,
        opposite_tail_mask,
        6,
    )
    if not opposite:
        component_count = U_DIM if start == 0 else V_DIM
        outgoing_count = component_count
    else:
        component_count = V_DIM if start == 0 else U_DIM
        outgoing_count = component_count
    equation_rows = []
    for component in range(component_count):
        for outgoing in range(outgoing_count):
            leading_values = tuple(
                leading_component_product(
                    relation,
                    start,
                    component,
                    outgoing,
                    opposite,
                )
                for relation in relation_basis
            )
            for dual_vector in quotient_dual:
                row = sum(
                    dot(value, dual_vector) << index
                    for index, value in enumerate(leading_values)
                )
                if row:
                    equation_rows.append(row)
            quartic_product = quartic_component_product(
                w_primal,
                start,
                component,
                outgoing,
                opposite,
            )
            tail_transfer = dot(quartic_product, opposite_w_dual)
            row = 0
            for index, value in enumerate(leading_values):
                coefficient = dot(value, opposite_tail_extension)
                if tail_transfer and (own_tail_mask >> index & 1):
                    coefficient ^= 1
                if coefficient:
                    row ^= 1 << index
            if row:
                equation_rows.append(row)
    kernel = gf2_nullspace(
        gf2_canonical_basis(equation_rows),
        len(relation_basis),
    )
    return len(kernel)


def screen_tail_classes(profile: str, exterior: str, representatives):
    started = time.monotonic()
    category_counts = Counter(
        {
        "path_length_graded": 0,
        "positive_weight_beyond_path_length": 0,
        "quadratic_self_summand": 0,
        "residual_after_defining_weight_and_self_summand": 0,
        }
    )
    nonexclusive_counts = Counter()
    summand_side_counts = Counter(
        {
        "A:S0": 0,
        "A:S1": 0,
        "Aop:S0": 0,
        "Aop:S1": 0,
        }
    )
    total = 0
    raw_total = 0
    support_patterns = set()
    per_homogeneous = []
    residual_records = []
    for index, signature in enumerate(representatives):
        complex_data = tail_complex(profile, exterior, signature)
        relation_data = minimal_relation_data(
            profile,
            signature,
            complex_data,
        )
        translations = gf2_span(complex_data["gauge_basis"])
        local = Counter(
            {
            "path_length_graded": 0,
            "positive_weight_beyond_path_length": 0,
            "quadratic_self_summand": 0,
            "residual_after_defining_weight_and_self_summand": 0,
            }
        )
        expected_raw = 1 << complex_data["admissible_dimension"]
        if (
            len(translations)
            * len(complex_data["tail_class_representatives"])
            != expected_raw
        ):
            raise RuntimeError("tail quotient does not partition admissible tails")
        raw_total += expected_raw
        for tail_vector in complex_data["tail_class_representatives"]:
            total += 1
            raw_vectors = tuple(
                sorted(tail_vector ^ translation for translation in translations)
            )
            weight_hits = []
            test_vectors = []
            for raw_vector in raw_vectors:
                support = defining_support_pattern(
                    profile,
                    signature,
                    complex_data,
                    raw_vector,
                    relation_data,
                )
                support_patterns.add(support)
                weight_hits.append(defining_positive_weight(support))
                test_vectors.append(
                    quadratic_self_summand_tests(complex_data, raw_vector)
                )
            has_weight = any(weight is not None for weight in weight_hits)
            side_hits = tuple(
                label
                for side_index, label in enumerate(
                    ("A:S0", "A:S1", "Aop:S0", "Aop:S1")
                )
                if any(
                    tests[side_index] != 0 for tests in test_vectors
                )
            )
            if has_weight:
                nonexclusive_counts["some_gauge_positive_weight"] += 1
            if side_hits:
                nonexclusive_counts[
                    "some_gauge_quadratic_self_summand"
                ] += 1
                for label in side_hits:
                    summand_side_counts[label] += 1
            if 0 in raw_vectors:
                category = "path_length_graded"
            elif has_weight:
                category = "positive_weight_beyond_path_length"
            elif side_hits:
                category = "quadratic_self_summand"
            else:
                category = "residual_after_defining_weight_and_self_summand"
                residual_records.append(
                    {
                        "homogeneous_representative_index": index,
                        "tail_gauge_representative": tail_vector,
                    }
                )
            category_counts[category] += 1
            local[category] += 1
        per_homogeneous.append(
            {
                "homogeneous_representative_index": index,
                **local,
            }
        )
    return {
        "screen_scope": (
            "one representative of each homogeneous stabilizer orbit; "
            "every admissible tail and every cubic-arrow-lift representative "
            "of each tail gauge class; tail gauge classes are not quotient by "
            "the remaining homogeneous stabilizer"
        ),
        "grading_scope": (
            "strictly positive arrow weights on the complete chosen filtered "
            "defining relation set; recursive Saorin guards require actual "
            "completely reduced QPA relations and are not counted here"
        ),
        "self_summand_scope": (
            "the four exact quadratic top-socle intersections, with a gauge "
            "class hit when any cubic-arrow section makes one nonzero"
        ),
        "screened_tail_gauge_class_count": total,
        "screened_admissible_raw_tail_count": raw_total,
        "distinct_defining_support_pattern_count": len(support_patterns),
        "screen_category_counts": dict(category_counts),
        "screen_nonexclusive_counts": dict(nonexclusive_counts),
        "self_summand_side_hit_counts_nonexclusive": dict(
            summand_side_counts
        ),
        "screen_seconds": time.monotonic() - started,
        "screen_records": per_homogeneous,
        "prefilter_residual_records": residual_records,
    }


@lru_cache(maxsize=None)
def qpa_context():
    import qpa

    names_by_start = (
        tuple(f"x{index}" for index in range(U_DIM)),
        tuple(f"y{index}" for index in range(V_DIM)),
    )
    arrows = [
        ("v0", "v1", name) for name in names_by_start[0]
    ] + [
        ("v1", "v0", name) for name in names_by_start[1]
    ]
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(["v0", "v1"], arrows),
    )
    generators = {
        name: parent.generator(name)
        for names in names_by_start
        for name in names
    }
    return qpa, parent, names_by_start, generators


@lru_cache(maxsize=None)
def qpa_path_element(start: int, word: tuple[int, ...]):
    _qpa, _parent, names_by_start, generators = qpa_context()
    vertex = start
    names = []
    for arrow_index in word:
        names.append(names_by_start[vertex][arrow_index])
        vertex = 1 - vertex
    answer = generators[names[0]]
    for name in names[1:]:
        answer = answer * generators[name]
    return answer


def qpa_relation_element(components):
    terms = []
    for start, degree, bits in components:
        for word_index, word in enumerate(
            bipartite_words(ARROWS, start, degree)
        ):
            if bits >> word_index & 1:
                terms.append(qpa_path_element(start, word))
    if not terms:
        raise RuntimeError("attempted to build a zero QPA relation")
    answer = terms[0]
    for term in terms[1:]:
        answer = answer + term
    return answer


def qpa_filtered_quotient(
    profile: str,
    signature,
    complex_data,
    tail_vector: int,
    relation_data,
):
    qpa, parent, _names_by_start, _generators = qpa_context()
    _ = qpa
    full_signature, minimal = relation_data
    additions = filtered_relation_additions(
        profile,
        signature,
        complex_data,
        tail_vector,
    )
    relations = []
    for degree in range(2, len(full_signature) + 1):
        for start in (0, 1):
            for relation_index, leading_bits in enumerate(
                minimal[degree - 1][start]
            ):
                components = [(start, degree, leading_bits)]
                components.extend(
                    (
                        start,
                        target_degree,
                        target_bits,
                    )
                    for target_degree, target_bits in additions.get(
                        (degree, start, relation_index),
                        (),
                    )
                )
                relations.append(qpa_relation_element(tuple(components)))
    quotient = parent.quotient(relations)
    if quotient.dimension() != "19":
        raise RuntimeError(
            "a screened filtered presentation did not have dimension 19"
        )
    if not quotient.is_admissible:
        raise RuntimeError("a screened filtered presentation is not admissible")
    return quotient


def qpa_reduced_support(
    profile: str,
    signature,
    complex_data,
    tail_vector: int,
    relation_data,
):
    _qpa, _parent, names_by_start, _generators = qpa_context()
    quotient = qpa_filtered_quotient(
        profile,
        signature,
        complex_data,
        tail_vector,
        relation_data,
    )
    reduced = quotient.groebner_basis.completely_reduced_basis()
    names = (*names_by_start[0], *names_by_start[1])
    return relation_support_pattern(reduced.as_list, names)


@lru_cache(maxsize=None)
def reduced_support_category(support_pattern):
    rref = equation_rref(support_pattern, ARROW_COUNT)
    weight = positive_integral_weight(rref, ARROW_COUNT)
    if weight is not None:
        return "qpa_positive_weight"
    guard = saorin_guard_sequence(support_pattern, ARROW_COUNT)
    return (
        "qpa_saorin_guard_only"
        if guard is not None
        else "uncovered_after_qpa_guard"
    )


def qpa_guard_screen(
    profile: str,
    exterior: str,
    representatives,
    residual_records,
):
    """Run actual completely reduced QPA supports on prefilter residuals."""

    started = time.monotonic()
    categories = Counter()
    raw_categories = Counter()
    actual_supports = set()
    raw_checks = 0
    uncovered = []
    records = []
    for record in residual_records:
        index = record["homogeneous_representative_index"]
        signature = representatives[index]
        tail_vector = record["tail_gauge_representative"]
        complex_data = tail_complex(profile, exterior, signature)
        relation_data = minimal_relation_data(
            profile,
            signature,
            complex_data,
        )
        translations = gf2_span(complex_data["gauge_basis"])
        constituent_categories = set()
        local_raw_categories = Counter()
        for translation in translations:
            raw_vector = tail_vector ^ translation
            support = qpa_reduced_support(
                profile,
                signature,
                complex_data,
                raw_vector,
                relation_data,
            )
            actual_supports.add(support)
            category = reduced_support_category(support)
            constituent_categories.add(category)
            raw_categories[category] += 1
            local_raw_categories[category] += 1
            raw_checks += 1
        category = (
            "qpa_positive_weight"
            if "qpa_positive_weight" in constituent_categories
            else "qpa_saorin_guard_only"
            if "qpa_saorin_guard_only" in constituent_categories
            else "uncovered_after_qpa_guard"
        )
        categories[category] += 1
        qpa_record = {
            **record,
            "qpa_gauge_class_category": category,
            "qpa_raw_gauge_representative_categories": dict(
                local_raw_categories
            ),
        }
        records.append(qpa_record)
        if category == "uncovered_after_qpa_guard":
            uncovered.append(record)
    qpa, _parent, _names, _generators = qpa_context()
    qpa_version = getattr(qpa, "__version__", None)
    if qpa_version is None:
        from importlib.metadata import version

        qpa_version = version("qpa-rust")
    return {
        "qpa_scope": (
            "all prefilter-residual tail gauge classes and every cubic-arrow "
            "section in each class; actual QPA completely reduced relations; "
            "not quotient by the remaining homogeneous stabilizer"
        ),
        "qpa_engine": "qpa Python binding",
        "qpa_version": qpa_version,
        "qpa_field": "GF(2)",
        "qpa_presentations_dimension_checked": 19,
        "qpa_prefilter_residual_gauge_class_count": len(residual_records),
        "qpa_raw_gauge_representative_count": raw_checks,
        "qpa_distinct_reduced_support_pattern_count": len(actual_supports),
        "qpa_gauge_class_category_counts": dict(categories),
        "qpa_raw_presentation_category_counts": dict(raw_categories),
        "qpa_uncovered_records": uncovered,
        "qpa_records": records,
        "qpa_seconds": time.monotonic() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", choices=("P5", "P6"), required=True)
    parser.add_argument(
        "--exterior",
        choices=("repeated", "distinct"),
        required=True,
    )
    parser.add_argument("--orbits", action="store_true")
    parser.add_argument("--tails", action="store_true")
    parser.add_argument("--screens", action="store_true")
    parser.add_argument("--qpa-guards", action="store_true")
    args = parser.parse_args()
    flags, stage_counts, enumeration_elapsed = enumerate_homogeneous(
        args.profile,
        args.exterior,
    )
    result = {
        "field": "GF(2)",
        "profile": args.profile,
        "pure_q_exterior": args.exterior,
        "raw_homogeneous_flag_count": len(flags),
        "stage_counts": stage_counts,
        "homogeneous_enumeration_seconds": enumeration_elapsed,
        "stabilizer_order": len(stabilizer(args.exterior)),
    }
    if args.orbits or args.tails or args.screens or args.qpa_guards:
        reps, orbit_sizes, transformations, orbit_elapsed = homogeneous_orbits(
            flags,
            args.exterior,
        )
        result.update(
            {
                "homogeneous_orbit_count": len(reps),
                "orbit_size_distribution": {
                    str(size): count for size, count in orbit_sizes.items()
                },
                "orbit_transformations": transformations,
                "orbit_seconds": orbit_elapsed,
                "representatives": reps,
            }
        )
        if args.tails or args.screens or args.qpa_guards:
            result.update(
                tail_dimension_summary(
                    args.profile,
                    args.exterior,
                    reps,
                )
            )
        if args.screens or args.qpa_guards:
            screen_result = screen_tail_classes(
                args.profile,
                args.exterior,
                reps,
            )
            result.update(screen_result)
            if args.qpa_guards:
                result.update(
                    qpa_guard_screen(
                        args.profile,
                        args.exterior,
                        reps,
                        screen_result["prefilter_residual_records"],
                    )
                )
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
