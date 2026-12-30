"""Exact Problem A certificate at the second wrapped single-gap boundary.

For B={d} and L=3d+3, the extra top vertex creates a wrapped diamond

    H_2 -> {B,R} -> C.

The source formulas below follow from the exact ladder recurrence.  The
artifact constructs a 70-dimensional ambient presentation over Q(x), then
certifies reversal for all 256 boundary-door modes by exact forward spans.
Finite checks against the defining ladder are independent regressions.

Run from repository root:

    uv run python \
      experiments/op-invariance/tq_problem_a_second_wrapped_single_gap.py

Outputs:

    data/op-invariance/tq_problem_a_second_wrapped_single_gap.json
    results/op-invariance/tq_problem_a_second_wrapped_single_gap.md
"""
from __future__ import annotations

import itertools
import json
import platform
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np
import sympy as sp
from sympy.polys.domains import QQ
from sympy.polys.matrices import DomainMatrix


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments" / "op-invariance"))

from tq_core_allfail_engine import allfail_run
from tq_core_reduction_theorem import build_model
from tq_route_lemmas import door_counts, flip_perm
import tq_problem_a_first_wrapped_single_gap as first_wrapped


P = 1_000_003
X = 2
LETTERS = list(itertools.product((0, 1), repeat=3))
MODES = list(itertools.product((0, 1), repeat=8))
BAR = [LETTERS.index(tuple(reversed(letter))) for letter in LETTERS]
STATES = list(itertools.product((0, 1), repeat=12))
INDEX = {state: i for i, state in enumerate(STATES)}
N = len(STATES)


def source_shadow(d, occupied_mask, source):
    """Return the proposed exact (grounded, shadow) pair."""
    occupied = lambda position: bool(occupied_mask >> position & 1)
    a, b, c, t, r = 1, d + 1, 2 * d + 1, 3 * d + 1, 3 * d + 2
    shadow = {source}
    grounded = False

    if source == a:
        if occupied(b):
            shadow.add(b)
            if occupied(c):
                shadow.add(c)
                if occupied(t):
                    shadow.add(t)
    elif source == b:
        if occupied(0):
            grounded = True
        elif occupied(c):
            shadow.add(c)
            if occupied(t):
                shadow.add(t)
    elif source == c:
        if occupied(d):
            shadow.add(d)
        if occupied(t):
            shadow.add(t)
        if occupied(d) and occupied(t) and occupied(2 * d):
            shadow.add(2 * d)
    elif source == t:
        if occupied(2 * d):
            shadow.add(2 * d)
            if occupied(d - 1):
                shadow.add(d - 1)
    elif source == r:
        if occupied(c):
            shadow.add(c)
            if occupied(d):
                shadow.add(d)
    else:
        for i in range(2, d + 1):
            low, middle, high = i, d + i, 2 * d + i
            if source == low:
                if occupied(middle):
                    shadow.add(middle)
                    if occupied(high):
                        shadow.add(high)
                        if i == 2 and occupied(r):
                            shadow.add(r)
                break
            if source == middle:
                if occupied(i - 1):
                    shadow.add(i - 1)
                if occupied(high):
                    shadow.add(high)
                    if i == 2 and occupied(r):
                        shadow.add(r)
                if (
                    occupied(i - 1)
                    and occupied(high)
                    and occupied(middle - 1)
                ):
                    shadow.add(middle - 1)
                    if i == 2 and occupied(r) and occupied(c):
                        shadow.add(c)
                break
            if source == high:
                if i == 2:
                    if occupied(b):
                        shadow.add(b)
                    if occupied(r):
                        shadow.add(r)
                    if occupied(b) and occupied(r) and occupied(c):
                        shadow.add(c)
                    if occupied(b) and occupied(0):
                        grounded = True
                elif occupied(middle - 1):
                    shadow.add(middle - 1)
                    if occupied(i - 2):
                        shadow.add(i - 2)
                break
    return grounded, shadow


def source_regression(d):
    length = 3 * d + 3
    model = build_model((length,), ())
    arrows = model["borbs"][d - 1]
    z_index = {z: i for i, z in enumerate(model["Z"])}
    bad = 0
    checks = 0
    for source in model["Z"]:
        for occupied_mask in range(1 << length):
            if not (occupied_mask >> source & 1):
                continue
            exited, shadow_mask = allfail_run(
                length,
                model["tau"],
                arrows,
                1,
                occupied_mask,
                source,
                z_index,
            )
            actual_shadow = {
                z
                for z in model["Z"]
                if shadow_mask >> z_index[z] & 1
            }
            predicted_exit, predicted_shadow = source_shadow(
                d, occupied_mask, source
            )
            checks += 1
            if bool(exited) != predicted_exit or (
                not exited and actual_shadow != predicted_shadow
            ):
                bad += 1
    return {"d": d, "source_occupancy_checks": checks, "mismatches": bad}


def l_valid(e_low, u_low, e_middle, u_middle, e_high, u_high):
    return not (e_low and not u_low) or (
        e_middle and (u_middle or (e_high and u_high))
    )


def edges(letter):
    u_low, u_middle, u_high = letter
    out = []
    for state, source in INDEX.items():
        (
            old_low,
            old_u_low,
            old_middle,
            old_u_middle,
            previous_low,
            previous_u_low,
            e_c,
            u_c,
            e_a,
            e_b,
            e_r,
            foot,
        ) = state
        for e_low, e_middle, e_high in itertools.product(
            (0, 1), repeat=3
        ):
            if not l_valid(
                e_low,
                u_low,
                e_middle,
                u_middle,
                e_high,
                u_high,
            ):
                continue
            if e_middle and not u_middle and not (
                (old_low and old_u_low)
                or (e_high and u_high)
                or (
                    old_low
                    and e_high
                    and old_middle
                    and old_u_middle
                )
            ):
                continue
            if e_high and not u_high and not (
                old_middle
                and (
                    old_u_middle
                    or (previous_low and previous_u_low)
                )
            ):
                continue
            target = (
                e_low,
                u_low,
                e_middle,
                u_middle,
                old_low,
                old_u_low,
                e_c,
                u_c,
                e_a,
                e_b,
                e_r,
                foot,
            )
            out.append(
                (
                    source,
                    INDEX[target],
                    X ** (e_low + e_middle + e_high) % P,
                )
            )
    return out


EDGES = [edges(letter) for letter in LETTERS]


def boundary_vectors(mode, weight=X, modulus=P):
    (
        u_a,
        u_b,
        u_c,
        u_t,
        u_low,
        u_middle,
        u_high,
        u_r,
    ) = mode
    start = [0] * N
    finish = [0] * N
    for (
        e_a,
        e_b,
        e_c,
        e_low,
        e_middle,
        e_high,
        e_r,
        foot,
    ) in itertools.product((0, 1), repeat=8):
        valid = not (e_low and not u_low) or (
            e_middle
            and (
                u_middle
                or (
                    e_high
                    and (u_high or (e_r and u_r))
                )
            )
        )
        valid &= not (e_middle and not u_middle) or (
            (e_a and u_a)
            or (e_high and (u_high or (e_r and u_r)))
            or (e_a and e_high and e_b and u_b)
            or (
                e_a
                and e_high
                and e_b
                and e_r
                and e_c
                and u_c
            )
        )
        valid &= not (e_high and not u_high) or (
            (e_b and (foot or u_b))
            or (e_r and u_r)
            or (e_b and e_r and e_c and u_c)
        )
        if not valid:
            continue
        state = (
            e_low,
            u_low,
            e_middle,
            u_middle,
            e_a,
            u_a,
            e_c,
            u_c,
            e_a,
            e_b,
            e_r,
            foot,
        )
        index = INDEX[state]
        start[index] += weight ** (
            e_a
            + e_b
            + e_c
            + e_low
            + e_middle
            + e_high
            + e_r
            + foot
        )
        if modulus is not None:
            start[index] %= modulus

    for state, index in INDEX.items():
        (
            e_low,
            state_u_low,
            e_middle,
            state_u_middle,
            previous_low,
            previous_u_low,
            e_c,
            state_u_c,
            e_a,
            e_b,
            e_r,
            foot,
        ) = state
        if state_u_c != u_c:
            continue
        for e_t in (0, 1):
            valid = not (e_a and not u_a) or (
                e_b
                and (
                    u_b
                    or (
                        e_c
                        and (u_c or (e_t and u_t))
                    )
                )
            )
            valid &= not (e_b and not u_b) or (
                foot
                or (
                    e_c
                    and (u_c or (e_t and u_t))
                )
            )
            valid &= not (e_c and not u_c) or (
                (e_low and state_u_low)
                or (e_t and u_t)
                or (
                    e_low
                    and e_t
                    and e_middle
                    and state_u_middle
                )
            )
            valid &= not (e_t and not u_t) or (
                e_middle
                and (
                    state_u_middle
                    or (previous_low and previous_u_low)
                )
            )
            valid &= not (e_r and not u_r) or (
                e_c
                and (
                    u_c
                    or (e_low and state_u_low)
                )
            )
            if valid:
                finish[index] += weight**e_t
                if modulus is not None:
                    finish[index] %= modulus
    return start, finish


class Basis:
    def __init__(self):
        self.rows = {}

    def add(self, vector):
        vector = list(vector)
        while True:
            pivot = next(
                (i for i, value in enumerate(vector) if value),
                None,
            )
            if pivot is None:
                return False
            if pivot not in self.rows:
                inverse = pow(vector[pivot], P - 2, P)
                self.rows[pivot] = [
                    value * inverse % P for value in vector
                ]
                return True
            coefficient = vector[pivot]
            old = self.rows[pivot]
            vector = [
                (value - coefficient * old_value) % P
                for value, old_value in zip(vector, old)
            ]


def difference_step(vector, generator):
    upper = vector[:N]
    lower = vector[N:]
    upper_out = [0] * N
    lower_out = [0] * N
    for source, target, weight in EDGES[generator]:
        if upper[source]:
            upper_out[target] += upper[source] * weight
            upper_out[target] %= P
    for source, target, weight in EDGES[BAR[generator]]:
        if lower[target]:
            lower_out[source] += lower[target] * weight
            lower_out[source] %= P
    return upper_out + lower_out


def independent_columns_mod(rows):
    basis = Basis()
    columns = []
    for column in range(len(rows[0])):
        if basis.add([row[column] for row in rows]):
            columns.append(column)
    return columns


def difference_basis_mod(mode):
    dual_mode = tuple(reversed(mode))
    start, finish = boundary_vectors(mode)
    dual_start, dual_finish = boundary_vectors(dual_mode)
    initial = start + [(-value) % P for value in dual_finish]
    final = finish + dual_start

    basis = Basis()
    queue = []
    descriptors = []
    if basis.add(initial):
        queue.append(initial)
        descriptors.append(())
    head = 0
    while head < len(queue):
        vector = queue[head]
        word = descriptors[head]
        head += 1
        for generator in range(len(LETTERS)):
            successor = difference_step(vector, generator)
            if basis.add(successor):
                queue.append(successor)
                descriptors.append(word + (generator,))
    return descriptors, queue, final


def difference_certificate_mod(mode):
    descriptors, queue, final = difference_basis_mod(mode)
    annihilates = all(
        sum(value * target for value, target in zip(vector, final)) % P
        == 0
        for vector in queue
    )
    return {
        "mode": list(mode),
        "dimension": len(queue),
        "basis_words": [list(word) for word in descriptors],
        "annihilates": annihilates,
    }


EDGE_DEGREES = [
    [
        (source, target, {1: 0, 2: 1, 4: 2, 8: 3}[weight])
        for source, target, weight in edge_list
    ]
    for edge_list in EDGES
]
EDGES_BY_SOURCE = []
EDGES_BY_TARGET = []
for edge_list in EDGE_DEGREES:
    by_source = {}
    by_target = {}
    for source, target, degree in edge_list:
        by_source.setdefault(source, []).append((target, degree))
        by_target.setdefault(target, []).append((source, degree))
    EDGES_BY_SOURCE.append(by_source)
    EDGES_BY_TARGET.append(by_target)


def sparse_vector(vector):
    return {i: value for i, value in enumerate(vector) if value != 0}


def symbolic_difference_step(vector, generator, x):
    out = {}
    for index, value in vector.items():
        if index < N:
            for target, degree in EDGES_BY_SOURCE[generator].get(
                index, ()
            ):
                out[target] = out.get(target, 0) + value * x**degree
        else:
            target = index - N
            for source, degree in EDGES_BY_TARGET[
                BAR[generator]
            ].get(target, ()):
                output_index = N + source
                out[output_index] = (
                    out.get(output_index, 0) + value * x**degree
                )
    return {index: sp.expand(value) for index, value in out.items()}


def symbolic_difference_data(mode, words, x):
    dual_mode = tuple(reversed(mode))
    start, finish = boundary_vectors(mode, x, None)
    dual_start, dual_finish = boundary_vectors(dual_mode, x, None)
    initial = sparse_vector(start + [-value for value in dual_finish])
    final = sparse_vector(finish + dual_start)
    rows = []
    for word in words:
        row = initial
        for generator in word:
            row = symbolic_difference_step(row, generator, x)
        rows.append(row)
    return rows, final


def domain_matrix_from_sparse_rows(rows, width, domain):
    entries = {
        i: {
            j: domain.from_sympy(value)
            for j, value in row.items()
            if value != 0
        }
        for i, row in enumerate(rows)
    }
    return DomainMatrix.from_dod(
        entries, (len(rows), width), domain
    )


def exact_difference_certificate(mode):
    """Fraction-free exact closure for one boundary mode."""
    words, rows_mod, final_mod = difference_basis_mod(mode)
    pivot_columns = independent_columns_mod(rows_mod)
    assert len(pivot_columns) == len(words)

    x = sp.symbols("x")
    polynomial_ring = QQ.poly_ring(x)
    rows, final = symbolic_difference_data(mode, words, x)
    successors = [
        symbolic_difference_step(row, generator, x)
        for row in rows
        for generator in range(len(LETTERS))
    ]
    span_domain = domain_matrix_from_sparse_rows(
        rows, 2 * N, polynomial_ring
    )
    all_span_rows = list(range(len(rows)))
    pivot_domain = span_domain.extract(
        all_span_rows, pivot_columns
    ).to_dense()
    inverse_numerator, denominator = pivot_domain.inv_den()
    inverse_rows = inverse_numerator.to_dod()
    span_rows = span_domain.to_dod()
    for successor_index, successor in enumerate(successors, start=1):
        successor_row = {
            column: polynomial_ring.from_sympy(value)
            for column, value in successor.items()
            if value != 0
        }
        coordinates = {}
        for pivot_row, pivot_column in enumerate(pivot_columns):
            value = successor_row.get(
                pivot_column, polynomial_ring.zero
            )
            if not value:
                continue
            for coordinate, inverse_value in inverse_rows.get(
                pivot_row, {}
            ).items():
                coordinates[coordinate] = (
                    coordinates.get(coordinate, polynomial_ring.zero)
                    + value * inverse_value
                )
        coordinates = {
            coordinate: value
            for coordinate, value in coordinates.items()
            if value
        }
        right = {}
        for basis_row, coordinate in coordinates.items():
            for column, value in span_rows.get(basis_row, {}).items():
                right[column] = (
                    right.get(column, polynomial_ring.zero)
                    + coordinate * value
                )
        right = {
            column: value for column, value in right.items() if value
        }
        left = {
            column: denominator * value
            for column, value in successor_row.items()
            if denominator * value
        }
        assert left == right
        if successor_index % 64 == 0:
            print(
                "exact mode",
                mode,
                "closures",
                successor_index,
                "/",
                len(successors),
                flush=True,
            )

    final_value = []
    for row in rows:
        value = sum(
            coefficient * final.get(index, 0)
            for index, coefficient in row.items()
        )
        final_value.append(sp.expand(value))
    assert all(value == 0 for value in final_value)
    assert all(
        sum(value * target for value, target in zip(row, final_mod)) % P
        == 0
        for row in rows_mod
    )
    return {
        "mode": list(mode),
        "dimension": len(words),
        "basis_words": [list(word) for word in words],
        "pivot_columns": pivot_columns,
        "pivot_denominator": str(denominator),
        "closure_checks": len(successors),
        "final_annihilation": True,
    }


SECOND_TO_FIRST = [
    (
        state[10],
        first_wrapped.INDEX[state[:10] + (state[11],)],
    )
    for state in STATES
]


def split_boundary_vector(vector):
    sectors = [{}, {}]
    for second_index, value in enumerate(vector):
        if value == 0:
            continue
        e_r, first_index = SECOND_TO_FIRST[second_index]
        sectors[e_r][first_index] = value
    return sectors


def exact_observable_presentation():
    """Extend the certified 60-state quotient by ten exact columns."""
    print("building certified 60-dimensional base quotient", flush=True)
    base = first_wrapped.exact_observable_presentation()
    print("certified base quotient ready", flush=True)
    x = base["x"]
    base_observable = base["observable"]

    numeric_sector_finishes = []
    representative_modes = []
    seen_numeric_finishes = set()
    for mode in MODES:
        _, finish = boundary_vectors(mode)
        sector = split_boundary_vector(finish)[1]
        vector = [0] * first_wrapped.N
        for index, value in sector.items():
            vector[index] = value
        key = tuple(vector)
        if key not in seen_numeric_finishes:
            seen_numeric_finishes.add(key)
            numeric_sector_finishes.append(vector)
            representative_modes.append(mode)

    extension_basis = first_wrapped.Basis()
    for column in first_wrapped.COLUMNS:
        assert extension_basis.add(column)
    queue = []
    extension_descriptors = []
    extension_columns_mod = []
    for mode, vector in zip(
        representative_modes, numeric_sector_finishes
    ):
        if extension_basis.add(vector):
            queue.append(((), mode, vector))
            extension_descriptors.append(((), mode))
            extension_columns_mod.append(vector)
    head = 0
    while head < len(queue):
        word, mode, vector = queue[head]
        head += 1
        for generator, edge_list in enumerate(first_wrapped.EDGES):
            successor = first_wrapped.column_product(edge_list, vector)
            if extension_basis.add(successor):
                descriptor = ((generator,) + word, mode)
                queue.append((*descriptor, successor))
                extension_descriptors.append(descriptor)
                extension_columns_mod.append(successor)
    assert len(extension_columns_mod) == 10

    symbolic_edge_lists = [
        first_wrapped.symbolic_edges(letter, x) for letter in LETTERS
    ]
    exact_finish_cache = {}
    for _, mode in extension_descriptors:
        if mode in exact_finish_cache:
            continue
        _, finish = boundary_vectors(mode, x, None)
        sector = split_boundary_vector(finish)[1]
        exact_finish_cache[mode] = sp.SparseMatrix(
            first_wrapped.N,
            1,
            {(index, 0): value for index, value in sector.items()},
        )
    extension_columns = []
    for word, mode in extension_descriptors:
        column = exact_finish_cache[mode]
        for generator in reversed(word):
            column = first_wrapped.apply_symbolic_column(
                symbolic_edge_lists[generator], column
            )
        extension_columns.append(column)
    extension_matrix = sp.Matrix.hstack(*extension_columns)
    base_coordinates = (
        base["observable_pivot_inverse"]
        * extension_matrix[first_wrapped.PIVOT_ROWS, :]
    ).applyfunc(sp.cancel)
    extension_matrix = (
        extension_matrix - base_observable * base_coordinates
    ).applyfunc(sp.cancel)
    extension_columns = [
        extension_matrix[:, column]
        for column in range(extension_matrix.cols)
    ]
    residual_columns_mod = [
        [
            mod_value(extension_matrix[row, column], x)
            for row in range(extension_matrix.rows)
        ]
        for column in range(extension_matrix.cols)
    ]
    row_basis = first_wrapped.Basis()
    extension_pivot_rows = []
    for row in range(first_wrapped.N):
        if row_basis.add(
            [column[row] for column in residual_columns_mod]
        ):
            extension_pivot_rows.append(row)
        if len(extension_pivot_rows) == len(extension_columns):
            break
    assert len(extension_pivot_rows) == len(extension_columns) == 10
    assert not set(extension_pivot_rows) & set(
        first_wrapped.PIVOT_ROWS
    )
    observable = base_observable.row_join(extension_matrix)
    pivot_rows = (
        first_wrapped.PIVOT_ROWS + extension_pivot_rows
    )
    lower_left = base_observable[extension_pivot_rows, :]
    lower_right = extension_matrix[extension_pivot_rows, :]
    lower_right_inverse = lower_right.inv()
    pivot_inverse = base[
        "observable_pivot_inverse"
    ].row_join(
        sp.zeros(base_observable.cols, extension_matrix.cols)
    ).col_join(
        (
            -lower_right_inverse
            * lower_left
            * base["observable_pivot_inverse"]
        )
        .applyfunc(sp.cancel)
        .row_join(lower_right_inverse)
    )
    determinant = sp.factor(
        base["determinant"] * lower_right.det()
    )

    reduced_70 = []
    for generator, edge_list in enumerate(symbolic_edge_lists):
        new_action = sp.Matrix.hstack(
            *(
                first_wrapped.apply_symbolic_column(edge_list, column)
                for column in extension_columns
            )
        )
        new_coordinates = (
            pivot_inverse * new_action[pivot_rows, :]
        ).applyfunc(sp.cancel)
        assert all(
            sp.cancel(value) == 0
            for value in observable * new_coordinates - new_action
        )
        inherited_coordinates = base["matrices"][generator].col_join(
            sp.zeros(10, base_observable.cols)
        )
        reduced_70.append(
            inherited_coordinates.row_join(new_coordinates)
        )
    reduced = [
        sp.diag(matrix, matrix) for matrix in reduced_70
    ]
    print(
        "certified 70-dimensional ambient quotient; minor",
        determinant,
        flush=True,
    )

    unique_starts = []
    unique_finishes = []
    start_lookup = {}
    finish_lookup = {}
    mode_sector_indices = []
    for mode in MODES:
        start, finish = boundary_vectors(mode, x, None)
        start_sectors = split_boundary_vector(start)
        finish_sectors = split_boundary_vector(finish)
        start_indices = []
        finish_indices = []
        for start_sector, finish_sector in zip(
            start_sectors, finish_sectors
        ):
            start_key = tuple(sorted(start_sector.items()))
            finish_key = tuple(sorted(finish_sector.items()))
            if start_key not in start_lookup:
                start_lookup[start_key] = len(unique_starts)
                unique_starts.append(start_sector)
            if finish_key not in finish_lookup:
                finish_lookup[finish_key] = len(unique_finishes)
                unique_finishes.append(finish_sector)
            start_indices.append(start_lookup[start_key])
            finish_indices.append(finish_lookup[finish_key])
        mode_sector_indices.append((start_indices, finish_indices))

    start_entries = {
        (row, column): value
        for row, vector in enumerate(unique_starts)
        for column, value in vector.items()
    }
    finish_entries = {
        (row, column): value
        for column, vector in enumerate(unique_finishes)
        for row, value in vector.items()
    }
    start_matrix = sp.SparseMatrix(
        len(unique_starts),
        first_wrapped.N,
        start_entries,
    )
    finish_matrix = sp.SparseMatrix(
        first_wrapped.N,
        len(unique_finishes),
        finish_entries,
    )
    lambda_matrix = start_matrix * observable
    finish_pivots = finish_matrix.extract(
        pivot_rows,
        list(range(len(unique_finishes))),
    )
    gamma_matrix = (pivot_inverse * finish_pivots).applyfunc(
        sp.cancel
    )
    fraction_field = QQ.frac_field(x)
    observable_domain = first_wrapped.domain_matrix(
        observable, fraction_field
    )
    gamma_domain = first_wrapped.domain_matrix(
        gamma_matrix, fraction_field
    )
    finish_domain = first_wrapped.domain_matrix(
        finish_matrix, fraction_field
    )
    assert observable_domain.matmul(gamma_domain).sub(
        finish_domain
    ).is_zero_matrix
    print(
        "projected exact boundary sectors:",
        len(unique_starts),
        "starts /",
        len(unique_finishes),
        "finishes",
        flush=True,
    )

    lambdas = []
    gammas = []
    for start_indices, finish_indices in mode_sector_indices:
        lambdas.append(
            lambda_matrix[start_indices[0], :].row_join(
                lambda_matrix[start_indices[1], :]
            )
        )
        gammas.append(
            gamma_matrix[:, finish_indices[0]].col_join(
                gamma_matrix[:, finish_indices[1]]
            )
        )
    return {
        "x": x,
        "matrices": reduced,
        "lambdas": lambdas,
        "gammas": gammas,
        "base_observable_dimension": base_observable.cols,
        "ambient_observable_dimension": observable.cols,
        "observable_dimension": 2 * observable.cols,
        "unique_start_sectors": len(unique_starts),
        "unique_finish_sectors": len(unique_finishes),
        "base_observable_minor": base["determinant"],
        "ambient_observable_minor": determinant,
        "extension_descriptors": [
            {"word": list(word), "mode": list(mode)}
            for word, mode in extension_descriptors
        ],
    }


def mod_value(value, x):
    value = sp.cancel(value.subs(x, X))
    numerator, denominator = value.as_numer_denom()
    return (
        int(numerator) % P
        * pow(int(denominator) % P, P - 2, P)
    ) % P


def mod_matrix(matrix, x):
    return [
        [mod_value(matrix[i, j], x) for j in range(matrix.cols)]
        for i in range(matrix.rows)
    ]


def determinant_mod(matrix):
    matrix = [list(row) for row in matrix]
    determinant = 1
    for column in range(len(matrix)):
        pivot = next(
            row
            for row in range(column, len(matrix))
            if matrix[row][column] % P
        )
        if pivot != column:
            matrix[column], matrix[pivot] = (
                matrix[pivot],
                matrix[column],
            )
            determinant = -determinant
        pivot_value = matrix[column][column] % P
        determinant = determinant * pivot_value % P
        inverse = pow(pivot_value, P - 2, P)
        for row in range(column + 1, len(matrix)):
            coefficient = matrix[row][column] * inverse % P
            if not coefficient:
                continue
            matrix[row] = [
                (value - coefficient * old_value) % P
                for value, old_value in zip(
                    matrix[row], matrix[column]
                )
            ]
    return determinant % P


def span_basis_numpy(initial, matrices):
    class NumpyBasis:
        def __init__(self):
            self.rows = {}

        def add(self, vector):
            vector = np.asarray(vector, dtype=np.int64).copy() % P
            while True:
                nonzero = np.flatnonzero(vector)
                if not len(nonzero):
                    return False
                pivot = int(nonzero[0])
                if pivot not in self.rows:
                    inverse = pow(int(vector[pivot]), P - 2, P)
                    self.rows[pivot] = vector * inverse % P
                    return True
                vector = (
                    vector
                    - int(vector[pivot]) * self.rows[pivot]
                ) % P

    matrices = [
        np.asarray(matrix, dtype=np.int64) for matrix in matrices
    ]
    basis = NumpyBasis()
    queue = []
    words = []
    if basis.add(initial):
        queue.append(np.asarray(initial, dtype=np.int64))
        words.append(())
    head = 0
    while head < len(queue):
        vector = queue[head]
        word = words[head]
        head += 1
        for generator, matrix in enumerate(matrices):
            successor = vector @ matrix % P
            if basis.add(successor):
                queue.append(successor)
                words.append(word + (generator,))
    return words, [vector.tolist() for vector in queue]


def exact_quotient_certificates(presentation):
    x = presentation["x"]
    fraction_field = QQ.frac_field(x)
    matrices = presentation["matrices"]
    lambdas = presentation["lambdas"]
    gammas = presentation["gammas"]
    size = presentation["observable_dimension"]

    domain_matrices = [
        first_wrapped.domain_matrix(matrix, fraction_field)
        for matrix in matrices
    ]
    domain_lambdas = [
        first_wrapped.domain_matrix(row, fraction_field)
        for row in lambdas
    ]
    domain_gammas = [
        first_wrapped.domain_matrix(column, fraction_field)
        for column in gammas
    ]
    mod_matrices = [mod_matrix(matrix, x) for matrix in matrices]
    mod_lambdas = [
        [mod_value(row[0, j], x) for j in range(row.cols)]
        for row in lambdas
    ]
    mod_gammas = [
        [mod_value(column[i, 0], x) for i in range(column.rows)]
        for column in gammas
    ]
    zero_domain = DomainMatrix.zeros(
        (size, size), fraction_field, fmt="dense"
    )
    domain_blocks = []
    mod_blocks = []
    for generator in range(len(LETTERS)):
        domain_blocks.append(
            domain_matrices[generator]
            .hstack(zero_domain)
            .vstack(
                zero_domain.hstack(
                    domain_matrices[BAR[generator]].transpose()
                )
            )
        )
        lower_mod = [
            list(row)
            for row in zip(*mod_matrices[BAR[generator]])
        ]
        mod_blocks.append(
            [
                mod_matrices[generator][i] + [0] * size
                if i < size
                else [0] * size + lower_mod[i - size]
                for i in range(2 * size)
            ]
        )

    records = []
    for mode_index, mode in enumerate(MODES):
        dual_index = MODES.index(tuple(reversed(mode)))
        initial_mod = mod_lambdas[mode_index] + [
            (-value) % P for value in mod_gammas[dual_index]
        ]
        words, rows_mod = span_basis_numpy(
            initial_mod, mod_blocks
        )
        pivot_columns = independent_columns_mod(rows_mod)
        assert len(pivot_columns) == len(words)
        pivot_mod = [
            [row[column] for column in pivot_columns]
            for row in rows_mod
        ]
        determinant_at_2 = determinant_mod(pivot_mod)
        assert determinant_at_2 != 0

        initial_domain = domain_lambdas[mode_index].hstack(
            domain_gammas[dual_index].transpose().neg()
        )
        final_domain = domain_gammas[mode_index].vstack(
            domain_lambdas[dual_index].transpose()
        )
        rows_domain = []
        for word in words:
            row_domain = initial_domain
            for generator in word:
                row_domain = row_domain.matmul(
                    domain_blocks[generator]
                )
            rows_domain.append(row_domain)
        span_domain = DomainMatrix.vstack(*rows_domain)
        pivot_domain = span_domain.extract(
            list(range(len(rows_domain))), pivot_columns
        )
        successors_domain = DomainMatrix.vstack(
            *(
                row.matmul(transition)
                for row in rows_domain
                for transition in domain_blocks
            )
        )
        successor_pivots = successors_domain.extract(
            list(range(successors_domain.shape[0])), pivot_columns
        )
        coordinates = successor_pivots.matmul(pivot_domain.inv())
        assert successors_domain.sub(
            coordinates.matmul(span_domain)
        ).is_zero_matrix
        assert span_domain.matmul(final_domain).is_zero_matrix
        records.append(
            {
                "mode": list(mode),
                "dual_mode": list(reversed(mode)),
                "forward_span_dimension": len(words),
                "basis_words": [list(word) for word in words],
                "pivot_columns": pivot_columns,
                "pivot_certificate": (
                    f"det={determinant_at_2} mod {P} at x={X}"
                ),
                "closure_checks": len(words) * len(LETTERS),
                "final_annihilation": True,
            }
        )
        if (mode_index + 1) % 16 == 0:
            print(
                "exact quotient modes",
                mode_index + 1,
                "dimension census",
                Counter(
                    row["forward_span_dimension"] for row in records
                ),
                flush=True,
            )
    return records


def main():
    started = time.time()
    regressions = []
    for d in (2, 3, 4):
        row = source_regression(d)
        length = 3 * d + 3
        model = build_model((length,), ())
        counts = door_counts(model, model["borbs"][d - 1])
        row["coefficient_cells"] = counts.size
        row["reflection_mismatches"] = int(
            np.count_nonzero(counts != counts[:, flip_perm(length - 1)])
        )
        regressions.append(row)
        print("regression", row, flush=True)

    presentation = exact_observable_presentation()
    records = exact_quotient_certificates(presentation)
    dimension_census = Counter(
        row["forward_span_dimension"] for row in records
    )
    regression = {
        "scope": (
            "all occupied sources, all doors, and all coefficients "
            "for d=2,3,4"
        ),
        "source_occupancy_checks": sum(
            row["source_occupancy_checks"] for row in regressions
        ),
        "source_formula_mismatches": sum(
            row["mismatches"] for row in regressions
        ),
        "coefficient_cells": sum(
            row["coefficient_cells"] for row in regressions
        ),
        "reflection_mismatches": sum(
            row["reflection_mismatches"] for row in regressions
        ),
        "rows": regressions,
    }
    report = {
        "problem": "Problem A, B={d}, L=3d+3",
        "status": "proved/agent",
        "exact_symbolic_certificate": {
            "coefficient_field": "Q(x)",
            "raw_dimension": N,
            "base_observable_dimension": presentation[
                "base_observable_dimension"
            ],
            "ambient_observable_dimension": presentation[
                "ambient_observable_dimension"
            ],
            "two_sector_ambient_dimension": presentation[
                "observable_dimension"
            ],
            "base_observable_minor": str(
                presentation["base_observable_minor"]
            ),
            "ambient_observable_minor": str(
                presentation["ambient_observable_minor"]
            ),
            "extension_descriptors": presentation[
                "extension_descriptors"
            ],
            "unique_start_sectors": presentation[
                "unique_start_sectors"
            ],
            "unique_finish_sectors": presentation[
                "unique_finish_sectors"
            ],
            "boundary_modes": len(records),
            "forward_span_dimension_census": {
                str(dimension): count
                for dimension, count in sorted(
                    dimension_census.items()
                )
            },
            "closure_checks": sum(
                row["closure_checks"] for row in records
            ),
            "equivalence_certificates": records,
        },
        "finite_regression": regression,
        "reproduction": {
            "command": (
                "uv run python experiments/op-invariance/"
                "tq_problem_a_second_wrapped_single_gap.py"
            ),
            "python": platform.python_version(),
            "sympy": sp.__version__,
            "elapsed_seconds": round(time.time() - started, 3),
        },
    }
    data_path = (
        ROOT
        / "data"
        / "op-invariance"
        / "tq_problem_a_second_wrapped_single_gap.json"
    )
    result_path = (
        ROOT
        / "results"
        / "op-invariance"
        / "tq_problem_a_second_wrapped_single_gap.md"
    )
    data_path.write_text(json.dumps(report, indent=2) + "\n")
    result_path.write_text(
        "\n".join(
            [
                "# Problem A: second wrapped single-gap boundary",
                "",
                "- exact status: **proved/agent**",
                f"- raw dimension: {N}",
                "- base / ambient / two-sector dimensions: "
                f"{presentation['base_observable_dimension']} / "
                f"{presentation['ambient_observable_dimension']} / "
                f"{presentation['observable_dimension']}",
                "- ambient minor: "
                f"`{presentation['ambient_observable_minor']}`",
                "- exact forward-span dimension census: "
                f"{dict(sorted(dimension_census.items()))}",
                f"- exact closure checks: "
                f"{report['exact_symbolic_certificate']['closure_checks']}",
                "- finite source-formula regression: "
                f"{regression['source_occupancy_checks']:,} checks, "
                f"{regression['source_formula_mismatches']} mismatches",
                "- finite coefficient reflection regression: "
                f"{regression['coefficient_cells']:,} cells, "
                f"{regression['reflection_mismatches']} mismatches",
                "",
                "The exact forward-span certificates prove all `d>=2`; "
                "the finite regressions are independent sanity checks.",
            ]
        )
        + "\n"
    )
    print("dimension census", dimension_census)
    print("regression", regression)
    print("wrote", data_path)
    print("wrote", result_path)


if __name__ == "__main__":
    main()
