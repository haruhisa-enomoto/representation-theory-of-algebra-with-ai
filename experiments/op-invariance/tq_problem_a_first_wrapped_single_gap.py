"""Exact Problem A certificate at the first wrapped single-gap boundary.

For B={d} and L=3d+2, the top diamond identifies l_(d+1)=m_1 and
m_(d+1)=h_1.  Exact mesh cancellation leaves four special boundary-source
conditions and d-1 ordinary diamond cells.

This artifact constructs the exact weighted automaton over Q(x), proves its
60-dimensional observable presentation, and certifies reversal for all 16
boundary door modes by exact forward-span identities.  A separate finite
regression compares the boundary source formulas with the defining ladder.

Run from repository root:

    uv run python \
      experiments/op-invariance/tq_problem_a_first_wrapped_single_gap.py

Outputs:

    data/op-invariance/tq_problem_a_first_wrapped_single_gap.json
    results/op-invariance/tq_problem_a_first_wrapped_single_gap.md
"""
from __future__ import annotations

import itertools
import json
import platform
import sys
from pathlib import Path

import numpy as np
import sympy as sp
from sympy.polys.domains import QQ
from sympy.polys.matrices import DomainMatrix


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments" / "op-invariance"))

from tq_core_reduction_theorem import build_model
from tq_route_lemmas import door_counts

P = 1_000_003
X = 2
BASE = list(itertools.product((0, 1), repeat=8))
PERSISTENT = list(itertools.product((0, 1), repeat=3))
STATES = [state + persistent for persistent in PERSISTENT for state in BASE]
INDEX = {state: i for i, state in enumerate(STATES)}
N = len(STATES)
LETTERS = list(itertools.product((0, 1), repeat=3))
MODES = list(itertools.product((0, 1), repeat=4))
BAR = [LETTERS.index(tuple(reversed(letter))) for letter in LETTERS]


def l_valid(e_l, u_l, e_m, u_m, e_h, u_h):
    return not (e_l and not u_l) or (
        e_m and (u_m or (e_h and u_h))
    )


def edges(letter):
    u_l, u_m, u_h = letter
    out = []
    for state, source in INDEX.items():
        (
            old_l,
            old_ul,
            old_m,
            old_um,
            previous_l,
            previous_ul,
            h1,
            uh1,
            a,
            b,
            foot,
        ) = state
        for e_l, e_m, e_h in itertools.product((0, 1), repeat=3):
            if not l_valid(e_l, u_l, e_m, u_m, e_h, u_h):
                continue
            if e_m and not u_m and not (
                (old_l and old_ul)
                or (e_h and u_h)
                or (old_l and e_h and old_m and old_um)
            ):
                continue
            if e_h and not u_h and not (
                old_m and (old_um or (previous_l and previous_ul))
            ):
                continue
            target_state = (
                e_l,
                u_l,
                e_m,
                u_m,
                old_l,
                old_ul,
                h1,
                uh1,
                a,
                b,
                foot,
            )
            out.append(
                (
                    source,
                    INDEX[target_state],
                    X ** (e_l + e_m + e_h) % P,
                )
            )
    return out


EDGES = [edges(letter) for letter in LETTERS]


def starts_and_finishes():
    starts = []
    finishes = []
    for u_a, u_b, u_c, u_t in MODES:
        start = [0] * N
        finish = [0] * N
        for e_a, e_b, e_c, foot in itertools.product((0, 1), repeat=4):
            state = (
                e_a,
                u_a,
                e_b,
                u_b,
                foot,
                1,
                e_c,
                u_c,
                e_a,
                e_b,
                foot,
            )
            index = INDEX[state]
            start[index] += X ** (e_a + e_b + e_c + foot)
            start[index] %= P
        for state, index in INDEX.items():
            (
                e_l,
                u_l,
                e_m,
                u_m,
                e_l_prev,
                u_l_prev,
                e_c,
                u_c_state,
                e_a,
                e_b,
                foot,
            ) = state
            if u_c_state != u_c:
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
                    (e_l and u_l)
                    or (e_t and u_t)
                    or (e_l and e_t and e_m and u_m)
                )
                valid &= not (e_t and not u_t) or (
                    e_m
                    and (
                        u_m
                        or (e_l_prev and u_l_prev)
                    )
                )
                if valid:
                    finish[index] += X**e_t
                    finish[index] %= P
        starts.append(start)
        finishes.append(finish)
    return starts, finishes


STARTS, FINISHES = starts_and_finishes()


def column_product(edge_list, vector):
    out = [0] * N
    for source, target, value in edge_list:
        if vector[target]:
            out[source] += value * vector[target]
            out[source] %= P
    return out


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


def observable_basis():
    basis = Basis()
    queue = []
    vectors = []
    descriptors = []
    for mode, vector in enumerate(FINISHES):
        if basis.add(vector):
            queue.append(((), mode, vector))
            vectors.append(vector)
            descriptors.append(((), mode))
    while queue:
        word, mode, vector = queue.pop(0)
        for generator, edge_list in enumerate(EDGES):
            successor = column_product(edge_list, vector)
            if basis.add(successor):
                descriptor = ((generator,) + word, mode)
                queue.append((*descriptor, successor))
                vectors.append(successor)
                descriptors.append(descriptor)
    return descriptors, vectors


DESCRIPTORS, COLUMNS = observable_basis()


def independent_rows():
    basis = Basis()
    rows = []
    for index in range(N):
        if basis.add([column[index] for column in COLUMNS]):
            rows.append(index)
    return rows


PIVOT_ROWS = independent_rows()


def invert(matrix):
    n = len(matrix)
    work = [
        list(row) + [int(i == j) for j in range(n)]
        for i, row in enumerate(matrix)
    ]
    for column in range(n):
        pivot = next(
            row
            for row in range(column, n)
            if work[row][column]
        )
        work[column], work[pivot] = work[pivot], work[column]
        inverse = pow(work[column][column], P - 2, P)
        work[column] = [
            value * inverse % P for value in work[column]
        ]
        for row in range(n):
            if row == column or not work[row][column]:
                continue
            coefficient = work[row][column]
            work[row] = [
                (value - coefficient * old) % P
                for value, old in zip(work[row], work[column])
            ]
    return [row[n:] for row in work]


def matrix_product(left, right):
    return [
        [
            sum(
                left[i][k] * right[k][j]
                for k in range(len(right))
            )
            % P
            for j in range(len(right[0]))
        ]
        for i in range(len(left))
    ]


PIVOT = [
    [COLUMNS[column][row] for column in range(len(COLUMNS))]
    for row in PIVOT_ROWS
]
PIVOT_INVERSE = invert(PIVOT)


def reduced_matrices():
    matrices = []
    for edge_list in EDGES:
        by_source = {}
        for source, target, value in edge_list:
            by_source.setdefault(source, []).append((target, value))
        action = []
        for row in PIVOT_ROWS:
            outgoing = by_source.get(row, [])
            action.append(
                [
                    sum(
                        value * COLUMNS[column][target]
                        for target, value in outgoing
                    )
                    % P
                    for column in range(len(COLUMNS))
                ]
            )
        matrices.append(matrix_product(PIVOT_INVERSE, action))
    return matrices


MATRICES = reduced_matrices()
LAMBDAS = [
    [
        sum(
            start[index] * COLUMNS[column][index]
            for index in range(N)
        )
        % P
        for column in range(len(COLUMNS))
    ]
    for start in STARTS
]
GAMMAS = [
    [int(column == mode) for column in range(len(COLUMNS))]
    for mode in range(len(MODES))
]


def row_product(vector, matrix):
    return [
        sum(
            vector[k] * matrix[k][j]
            for k in range(len(vector))
        )
        % P
        for j in range(len(matrix[0]))
    ]


def span_basis(starts, matrices):
    basis = Basis()
    queue = []
    descriptors = []
    vectors = []
    for tag, vector in starts:
        if basis.add(vector):
            queue.append((tag, (), vector))
            descriptors.append((tag, ()))
            vectors.append(vector)
    while queue:
        tag, word, vector = queue.pop(0)
        for generator, matrix in enumerate(matrices):
            successor = row_product(vector, matrix)
            if basis.add(successor):
                new_word = word + (generator,)
                queue.append((tag, new_word, successor))
                descriptors.append((tag, new_word))
                vectors.append(successor)
    return descriptors, vectors


def symbolic_edges(letter, x):
    u_l, u_m, u_h = letter
    out = []
    for state, source in INDEX.items():
        (
            old_l,
            old_ul,
            old_m,
            old_um,
            previous_l,
            previous_ul,
            h1,
            uh1,
            a,
            b,
            foot,
        ) = state
        for e_l, e_m, e_h in itertools.product((0, 1), repeat=3):
            if not l_valid(e_l, u_l, e_m, u_m, e_h, u_h):
                continue
            if e_m and not u_m and not (
                (old_l and old_ul)
                or (e_h and u_h)
                or (old_l and e_h and old_m and old_um)
            ):
                continue
            if e_h and not u_h and not (
                old_m and (old_um or (previous_l and previous_ul))
            ):
                continue
            target_state = (
                e_l,
                u_l,
                e_m,
                u_m,
                old_l,
                old_ul,
                h1,
                uh1,
                a,
                b,
                foot,
            )
            out.append(
                (
                    source,
                    INDEX[target_state],
                    x ** (e_l + e_m + e_h),
                )
            )
    return out


def symbolic_starts_and_finishes(x):
    starts = []
    finishes = []
    for u_a, u_b, u_c, u_t in MODES:
        start = [sp.S.Zero] * N
        finish = [sp.S.Zero] * N
        for e_a, e_b, e_c, foot in itertools.product(
            (0, 1), repeat=4
        ):
            state = (
                e_a,
                u_a,
                e_b,
                u_b,
                foot,
                1,
                e_c,
                u_c,
                e_a,
                e_b,
                foot,
            )
            start[INDEX[state]] += x ** (e_a + e_b + e_c + foot)
        for state, index in INDEX.items():
            (
                e_l,
                u_l,
                e_m,
                u_m,
                e_l_prev,
                u_l_prev,
                e_c,
                u_c_state,
                e_a,
                e_b,
                foot,
            ) = state
            if u_c_state != u_c:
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
                    (e_l and u_l)
                    or (e_t and u_t)
                    or (e_l and e_t and e_m and u_m)
                )
                valid &= not (e_t and not u_t) or (
                    e_m
                    and (
                        u_m
                        or (e_l_prev and u_l_prev)
                    )
                )
                if valid:
                    finish[index] += x**e_t
        starts.append(sp.Matrix([start]))
        finishes.append(sp.Matrix(finish))
    return starts, finishes


def apply_symbolic_column(edge_list, vector):
    out = [sp.S.Zero] * N
    for source, target, value in edge_list:
        if vector[target] != 0:
            out[source] += value * vector[target]
    return sp.Matrix(out)


def exact_descriptor_column(
    descriptor, finishes, symbolic_edge_lists
):
    word, mode = descriptor
    vector = finishes[mode]
    for generator in reversed(word):
        vector = apply_symbolic_column(
            symbolic_edge_lists[generator], vector
        )
    return vector


def domain_matrix(matrix, domain):
    """Convert to a specified domain without costly domain rediscovery."""
    return DomainMatrix.from_list(
        [
            [domain.from_sympy(matrix[i, j]) for j in range(matrix.cols)]
            for i in range(matrix.rows)
        ],
        domain,
    )


def zero_polynomial_matrix(matrix, x):
    for entry in matrix:
        if entry == 0:
            continue
        if not sp.Poly(sp.expand(entry), x).is_zero:
            return False
    return True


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


def independent_columns_mod(rows):
    basis = Basis()
    pivots = []
    for column in range(len(rows[0])):
        vector = [row[column] for row in rows]
        if basis.add(vector):
            pivots.append(column)
    return pivots


def determinant_mod(matrix):
    matrix = [list(row) for row in matrix]
    determinant = 1
    for column in range(len(matrix)):
        pivot = next(
            row
            for row in range(column, len(matrix))
            if matrix[row][column]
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


def exact_observable_presentation():
    x = sp.symbols("x")
    edge_lists = [symbolic_edges(letter, x) for letter in LETTERS]
    starts, finishes = symbolic_starts_and_finishes(x)
    columns = [
        exact_descriptor_column(descriptor, finishes, edge_lists)
        for descriptor in DESCRIPTORS
    ]
    observable = sp.Matrix.hstack(*columns)
    pivot = observable[PIVOT_ROWS, :]
    determinant = sp.factor(pivot.det(method="domain-ge"))
    expected = (
        -x**96
        * (x + 1) ** 26
        * (x**2 + 1) ** 8
        * (x**2 + x + 1) ** 12
        * (x**3 + 2 * x**2 + x + 1) ** 2
    )
    assert determinant == expected
    pivot_inverse = pivot.inv()

    reduced = []
    closure_checks = 0
    for edge_list in edge_lists:
        action = sp.Matrix.hstack(
            *(
                apply_symbolic_column(edge_list, observable[:, column])
                for column in range(observable.cols)
            )
        )
        rational_matrix = (
            pivot_inverse * action[PIVOT_ROWS, :]
        ).applyfunc(sp.cancel)
        matrix = (determinant * rational_matrix).applyfunc(sp.cancel)
        assert all(
            entry.as_numer_denom()[1] == 1 for entry in matrix
        )
        assert zero_polynomial_matrix(
            determinant * action - observable * matrix, x
        )
        closure_checks += observable.cols
        reduced.append(rational_matrix)

    lambdas = [start * observable for start in starts]
    gammas = []
    for mode in range(len(MODES)):
        gamma = sp.zeros(observable.cols, 1)
        gamma[mode, 0] = 1
        assert observable * gamma == finishes[mode]
        gammas.append(gamma)
    return {
        "x": x,
        "observable": observable,
        "observable_pivot_inverse": pivot_inverse,
        "matrices": reduced,
        "lambdas": lambdas,
        "gammas": gammas,
        "determinant": determinant,
        "generator_common_denominator": determinant,
        "closure_checks": closure_checks,
    }


def exact_equivalence_certificates(presentation):
    x = presentation["x"]
    fraction_field = QQ.frac_field(x)
    matrices = presentation["matrices"]
    lambdas = presentation["lambdas"]
    gammas = presentation["gammas"]
    domain_matrices = [
        domain_matrix(matrix, fraction_field) for matrix in matrices
    ]
    domain_lambdas = [
        domain_matrix(row, fraction_field) for row in lambdas
    ]
    domain_gammas = [
        domain_matrix(column, fraction_field) for column in gammas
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

    records = []
    for mode, boundary in enumerate(MODES):
        dual = MODES.index(tuple(reversed(boundary)))
        size = len(COLUMNS)
        mod_blocks = []
        domain_blocks = []
        zero_domain = DomainMatrix.zeros(
            (size, size), fraction_field, fmt="dense"
        )
        for generator in range(len(LETTERS)):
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
            domain_blocks.append(
                domain_matrices[generator]
                .hstack(zero_domain)
                .vstack(
                    zero_domain.hstack(
                        domain_matrices[BAR[generator]].transpose()
                    )
                )
            )

        initial_mod = mod_lambdas[mode] + [
            (-value) % P for value in mod_gammas[dual]
        ]
        descriptors, rows_mod = span_basis(
            [(mode, initial_mod)], mod_blocks
        )
        words = [word for _, word in descriptors]
        pivot_columns = independent_columns_mod(rows_mod)
        assert len(pivot_columns) == len(words)

        initial_domain = domain_lambdas[mode].hstack(
            domain_gammas[dual].transpose().neg()
        )
        final_domain = domain_gammas[mode].vstack(
            domain_lambdas[dual].transpose()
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
        pivot_mod = [
            [rows_mod[i][column] for column in pivot_columns]
            for i in range(len(rows_mod))
        ]
        determinant_at_2 = determinant_mod(pivot_mod)
        assert determinant_at_2 != 0
        successors_domain = DomainMatrix.vstack(
            *(
                row_domain.matmul(transition_domain)
                for row_domain in rows_domain
                for transition_domain in domain_blocks
            )
        )
        successor_pivots_domain = successors_domain.extract(
            list(range(successors_domain.shape[0])), pivot_columns
        )
        coordinates_domain = successor_pivots_domain.matmul(
            pivot_domain.inv()
        )
        assert successors_domain.sub(
            coordinates_domain.matmul(span_domain)
        ).is_zero_matrix
        assert span_domain.matmul(final_domain).is_zero_matrix
        closure_checks = len(rows_domain) * len(domain_blocks)
        records.append(
            {
                "mode": list(boundary),
                "dual_mode": list(reversed(boundary)),
                "forward_span_dimension": len(words),
                "basis_words": [list(word) for word in words],
                "pivot_columns": pivot_columns,
                "pivot_certificate": (
                    f"det={determinant_at_2} mod {P} at x={X}"
                ),
                "closure_checks": closure_checks,
                "final_annihilation": True,
            }
        )
        print(
            "certified boundary mode",
            boundary,
            "with forward span",
            len(words),
            flush=True,
        )
    return records


def wrapped_formula_counts(d):
    length = 3 * d + 2
    all_doors = np.arange(1 << (length - 1), dtype=np.uint64)
    counts = np.zeros(
        (length + 1, 1 << (length - 1)), dtype=np.int64
    )

    def hit(positions):
        mask = sum(1 << (position - 1) for position in positions)
        return (all_doors & mask) != 0

    for occupied_mask in range(1 << length):
        occupied = lambda position: bool(
            occupied_mask >> position & 1
        )
        valid = np.ones(1 << (length - 1), dtype=bool)
        a, b, c, t = 1, d + 1, 2 * d + 1, 3 * d + 1

        if occupied(a):
            shadow = {a}
            if occupied(b):
                shadow.add(b)
                if occupied(c):
                    shadow.add(c)
                    if occupied(t):
                        shadow.add(t)
            valid &= hit(shadow)
        if occupied(b) and not occupied(0):
            shadow = {b}
            if occupied(c):
                shadow.add(c)
                if occupied(t):
                    shadow.add(t)
            valid &= hit(shadow)
        if occupied(c):
            shadow = {c}
            if occupied(d):
                shadow.add(d)
            if occupied(t):
                shadow.add(t)
            if (
                occupied(d)
                and occupied(t)
                and occupied(2 * d)
            ):
                shadow.add(2 * d)
            valid &= hit(shadow)
        if occupied(t):
            shadow = {t}
            if occupied(2 * d):
                shadow.add(2 * d)
                if occupied(d - 1):
                    shadow.add(d - 1)
            valid &= hit(shadow)

        for i in range(2, d + 1):
            l_i, m_i, h_i = i, d + i, 2 * d + i
            if occupied(l_i):
                shadow = {l_i}
                if occupied(m_i):
                    shadow.add(m_i)
                    if occupied(h_i):
                        shadow.add(h_i)
                valid &= hit(shadow)
            if occupied(m_i):
                shadow = {m_i}
                if occupied(i - 1):
                    shadow.add(i - 1)
                if occupied(h_i):
                    shadow.add(h_i)
                if (
                    occupied(i - 1)
                    and occupied(h_i)
                    and occupied(m_i - 1)
                ):
                    shadow.add(m_i - 1)
                valid &= hit(shadow)
            if occupied(h_i):
                if i == 2 and occupied(m_i - 1) and occupied(0):
                    continue
                shadow = {h_i}
                if occupied(m_i - 1):
                    shadow.add(m_i - 1)
                    if i > 2 and occupied(i - 2):
                        shadow.add(i - 2)
                valid &= hit(shadow)

        counts[occupied_mask.bit_count()] += valid
    return counts


def finite_regression():
    rows = []
    total_cells = 0
    total_bad = 0
    for d in (2, 3, 4):
        length = 3 * d + 2
        model = build_model((length,), ())
        direct = door_counts(model, model["borbs"][d - 1])
        formula = wrapped_formula_counts(d)
        bad = int(np.count_nonzero(direct != formula))
        cells = direct.size
        rows.append(
            {
                "d": d,
                "L": length,
                "coefficient_cells": cells,
                "formula_mismatches": bad,
            }
        )
        total_cells += cells
        total_bad += bad
    return {
        "scope": "all doors and coefficients for d=2,3,4",
        "coefficient_cells": total_cells,
        "formula_mismatches": total_bad,
        "rows": rows,
    }


def main():
    presentation = exact_observable_presentation()
    print(
        "certified observable presentation:",
        len(DESCRIPTORS),
        "dimensions",
        flush=True,
    )
    equivalences = exact_equivalence_certificates(presentation)
    regression = finite_regression()
    report = {
        "problem": "Problem A, B={d}, L=3d+2",
        "status": "proved/agent",
        "exact_symbolic_certificate": {
            "coefficient_field": "Q(x)",
            "raw_dimension": N,
            "observable_dimension": len(DESCRIPTORS),
            "observable_descriptors": [
                {"word": list(word), "mode": mode}
                for word, mode in DESCRIPTORS
            ],
            "observable_pivot_rows": PIVOT_ROWS,
            "observable_minor_determinant": str(
                presentation["determinant"]
            ),
            "generator_common_denominator": str(
                presentation["generator_common_denominator"]
            ),
            "observable_closure_checks": presentation[
                "closure_checks"
            ],
            "equivalence_certificates": equivalences,
        },
        "finite_regression": regression,
        "reproduction": {
            "command": (
                "uv run python experiments/op-invariance/"
                "tq_problem_a_first_wrapped_single_gap.py"
            ),
            "python": platform.python_version(),
            "sympy": sp.__version__,
        },
    }

    data_path = (
        ROOT
        / "data"
        / "op-invariance"
        / "tq_problem_a_first_wrapped_single_gap.json"
    )
    result_path = (
        ROOT
        / "results"
        / "op-invariance"
        / "tq_problem_a_first_wrapped_single_gap.md"
    )
    data_path.write_text(json.dumps(report, indent=2) + "\n")
    dimensions = [
        row["forward_span_dimension"] for row in equivalences
    ]
    result_path.write_text(
        "\n".join(
            [
                "# Problem A: first wrapped single-gap boundary",
                "",
                "- exact status: **proved/agent**",
                f"- raw / observable dimensions: "
                f"{N} / {len(DESCRIPTORS)}",
                "- observable minor: "
                f"`{presentation['determinant']}`",
                f"- exact observable closure checks: "
                f"{presentation['closure_checks']}",
                f"- reversal forward-span dimensions: {dimensions}",
                "- finite defining-ladder/formula regression: "
                f"{regression['coefficient_cells']:,} cells, "
                f"{regression['formula_mismatches']} mismatches",
                "",
                "The exact forward-span certificates prove all `d>=2`; "
                "the finite regression is only a sanity check.",
            ]
        )
        + "\n"
    )
    print(
        "observable:",
        len(DESCRIPTORS),
        "dimensions; minor",
        presentation["determinant"],
    )
    print(
        "equivalence spans:",
        [
            row["forward_span_dimension"]
            for row in equivalences
        ],
    )
    print(
        "regression:",
        regression["coefficient_cells"],
        "cells;",
        regression["formula_mismatches"],
        "mismatches",
    )
    print("wrote", data_path)
    print("wrote", result_path)


if __name__ == "__main__":
    main()
