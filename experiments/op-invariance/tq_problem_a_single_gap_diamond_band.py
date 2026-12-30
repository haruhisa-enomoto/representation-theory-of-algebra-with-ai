"""Uniform exact certificate for the single-gap diamond band.

For B={d}, put q=2d+1 and L=q+r.  When 1<=r<=d, reverse propagation is a
chain of r diamonds joined by a nonbranching tail.  Exact mesh cancellation
reduces every source to a radius-two Boolean condition.

This script builds the resulting weighted door automaton:

* 257 raw states (a start state and 256 Boolean boundary states);
* eight letters, one for each door triple (u_L,u_M,u_H);
* five tail finishes (four generic boundary types and the degenerate
  two-letter tail).

Over Q(x), its observable module has dimension 11.  The script constructs
the exact reduction and exact simulation intertwiners to prove

    F_pq(g_1...g_r)
      = F_qp(reverse(g_r)...reverse(g_1))

for all words and all four tail types, together with the degenerate-tail
identity.  This proves exact Problem A for every d>=2 and L<=3d+1 when
combined with the earlier nonbranching theorem.

Run from repository root:

    uv run python \
      experiments/op-invariance/tq_problem_a_single_gap_diamond_band.py

Outputs:

    data/op-invariance/tq_problem_a_single_gap_diamond_band.json
    results/op-invariance/tq_problem_a_single_gap_diamond_band.md
"""
from __future__ import annotations

import itertools
import json
import platform
import sys
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments" / "op-invariance"))

from tq_core_reduction_theorem import build_model
from tq_route_lemmas import door_counts, flip_perm


LETTERS = list(itertools.product((0, 1), repeat=3))
LETTER_INDEX = {letter: i for i, letter in enumerate(LETTERS)}
BAR_INDEX = [LETTER_INDEX[tuple(reversed(letter))] for letter in LETTERS]
STATES = list(itertools.product((0, 1), repeat=8))
STATE_INDEX = {state: i for i, state in enumerate(STATES)}
START = len(STATES)
RAW_DIMENSION = START + 1
MODULUS = 1_000_003

# Discovered deterministically modulo MODULUS at x=2, then certified exactly.
OBSERVABLE_DESCRIPTORS = [
    ((), 0),
    ((), 1),
    ((), 2),
    ((), 3),
    ((0,), 0),
    ((1,), 0),
    ((2,), 0),
    ((0,), 2),
    ((2,), 2),
    ((0, 0), 0),
    ((0, 0), 2),
]
OBSERVABLE_PIVOT_ROWS = [
    0,
    2,
    44,
    46,
    176,
    178,
    192,
    194,
    236,
    238,
    256,
]
MODES = [(0, 0), (0, 1), (1, 0), (1, 1), "degenerate"]
MODE_DUAL = [0, 2, 1, 3, 4]


def l_condition(e_l, u_l, e_m, u_m, e_h, u_h):
    return not (e_l and not u_l) or (
        e_m and (u_m or (e_h and u_h))
    )


def raw_edges(letter, x):
    """Sparse row-to-column edges for one door-triple letter.

    A normal state is

      (e_L,u_L,e_M,u_M,e_Lprev,u_Lprev,e_H1,u_H1).

    The first transition sums the foot and the first cell, omitting the H1
    occupancy weight because that endpoint belongs to the generic tail.
    Later transitions implement the radius-two diamond conditions.
    """
    u_l, u_m, u_h = letter
    edges = []

    for e_l, e_m, e_h, foot in itertools.product((0, 1), repeat=4):
        if not l_condition(e_l, u_l, e_m, u_m, e_h, u_h):
            continue
        if e_m and not u_m and not (foot or (e_h and u_h)):
            continue
        target = (
            e_l,
            u_l,
            e_m,
            u_m,
            foot,
            1,
            e_h,
            u_h,
        )
        edges.append(
            (
                START,
                STATE_INDEX[target],
                x ** (e_l + e_m + foot),
            )
        )

    for state, source in STATE_INDEX.items():
        (
            e_l_old,
            u_l_old,
            e_m_old,
            u_m_old,
            e_l_prev,
            u_l_prev,
            e_h1,
            u_h1,
        ) = state
        for e_l, e_m, e_h in itertools.product((0, 1), repeat=3):
            if not l_condition(e_l, u_l, e_m, u_m, e_h, u_h):
                continue
            if e_m and not u_m and not (
                (e_l_old and u_l_old)
                or (e_h and u_h)
                or (
                    e_l_old
                    and e_h
                    and e_m_old
                    and u_m_old
                )
            ):
                continue
            if e_h and not u_h and not (
                e_m_old
                and (
                    u_m_old
                    or (e_l_prev and u_l_prev)
                )
            ):
                continue
            target = (
                e_l,
                u_l,
                e_m,
                u_m,
                e_l_old,
                u_l_old,
                e_h1,
                u_h1,
            )
            edges.append(
                (
                    source,
                    STATE_INDEX[target],
                    x ** (e_l + e_m + e_h),
                )
            )
    return edges


def apply_column(edges, vector):
    out = [sp.S.Zero] * RAW_DIMENSION
    for source, target, value in edges:
        if vector[target] != 0:
            out[source] += value * vector[target]
    return sp.Matrix(out)


def generic_edge_matrices(x):
    return {
        (a, b): [
            [
                x**e * int(not (e and not a) or (b and f))
                for f in (0, 1)
            ]
            for e in (0, 1)
        ]
        for a in (0, 1)
        for b in (0, 1)
    }


def matrix2_product(left, right):
    return [
        [
            sum(left[i][k] * right[k][j] for k in (0, 1))
            for j in (0, 1)
        ]
        for i in (0, 1)
    ]


def tail_matrix(word, generic_edges):
    out = [[sp.S.One, sp.S.Zero], [sp.S.Zero, sp.S.One]]
    for a, b in zip(word, word[1:]):
        out = matrix2_product(out, generic_edges[a, b])
    return out


def raw_finishes(x):
    generic_edges = generic_edge_matrices(x)
    finishes = []
    for mode in MODES:
        vector = [sp.S.Zero] * RAW_DIMENSION
        for state, index in STATE_INDEX.items():
            e_l, u_l, _, _, _, _, e_h1, u_h1 = state
            word = (
                (u_h1, u_l)
                if mode == "degenerate"
                else (u_h1, mode[0], mode[1], u_l)
            )
            vector[index] = tail_matrix(
                word, generic_edges
            )[e_h1][e_l]
        finishes.append(sp.Matrix(vector))
    return finishes


def zero_matrix(matrix):
    return all(sp.cancel(entry) == 0 for entry in matrix)


def matrix_strings(matrix):
    return [
        [str(sp.factor(matrix[i, j])) for j in range(matrix.cols)]
        for i in range(matrix.rows)
    ]


def exact_reduction():
    x = sp.symbols("x")
    edges = [raw_edges(letter, x) for letter in LETTERS]
    finishes = raw_finishes(x)

    columns = []
    for word, mode in OBSERVABLE_DESCRIPTORS:
        vector = finishes[mode]
        for generator in reversed(word):
            vector = apply_column(edges[generator], vector)
        columns.append(vector)
    observable = sp.Matrix.hstack(*columns)
    pivot = observable[OBSERVABLE_PIVOT_ROWS, :]
    determinant = sp.factor(pivot.det(method="domain-ge"))
    assert determinant == (
        -x**24 * (x + 1) * (x**2 + x + 1) ** 5
    )
    pivot_inverse = pivot.inv()

    reduced = []
    for generator_edges in edges:
        action = sp.Matrix.hstack(
            *(
                apply_column(generator_edges, observable[:, j])
                for j in range(observable.cols)
            )
        )
        matrix = sp.simplify(
            pivot_inverse * action[OBSERVABLE_PIVOT_ROWS, :]
        )
        assert zero_matrix(action - observable * matrix)
        reduced.append(matrix)

    gammas = []
    for finish in finishes:
        gamma = sp.simplify(
            pivot_inverse * finish[OBSERVABLE_PIVOT_ROWS, :]
        )
        assert zero_matrix(observable * gamma - finish)
        gammas.append(gamma)
    lam = observable[START, :]

    return {
        "x": x,
        "raw_edges": edges,
        "observable": observable,
        "matrices": reduced,
        "gammas": gammas,
        "lambda": lam,
        "observable_minor": determinant,
    }


def mod_value(value, x):
    value = sp.cancel(value.subs(x, 2))
    numerator, denominator = value.as_numer_denom()
    return (
        int(numerator) % MODULUS
        * pow(int(denominator) % MODULUS, MODULUS - 2, MODULUS)
    ) % MODULUS


def mod_matrix(matrix, x):
    return [
        [mod_value(matrix[i, j], x) for j in range(matrix.cols)]
        for i in range(matrix.rows)
    ]


def row_product_mod(row, matrix):
    return [
        sum(row[k] * matrix[k][j] for k in range(len(row))) % MODULUS
        for j in range(len(matrix[0]))
    ]


class ModBasis:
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
                inverse = pow(
                    vector[pivot], MODULUS - 2, MODULUS
                )
                self.rows[pivot] = [
                    value * inverse % MODULUS for value in vector
                ]
                return True
            coefficient = vector[pivot]
            old = self.rows[pivot]
            vector = [
                (value - coefficient * old_value) % MODULUS
                for value, old_value in zip(vector, old)
            ]


def discover_forward_basis(initial, transitions):
    basis = ModBasis()
    assert basis.add(initial)
    queue = [((), initial)]
    descriptors = [()]
    vectors = [initial]
    while queue:
        word, row = queue.pop(0)
        for generator, matrix in enumerate(transitions):
            successor = row_product_mod(row, matrix)
            if basis.add(successor):
                new_word = word + (generator,)
                descriptors.append(new_word)
                vectors.append(successor)
                queue.append((new_word, successor))
    return descriptors, vectors


def independent_columns_mod(rows):
    if not rows:
        return []
    basis = ModBasis()
    pivots = []
    for column in range(len(rows[0])):
        vector = [row[column] for row in rows]
        if basis.add(vector):
            pivots.append(column)
    return pivots


def exact_word_row(initial, transitions, word):
    row = initial
    for generator in word:
        row = row * transitions[generator]
    return row


def exact_simulation_certificates(reduction):
    x = reduction["x"]
    matrices = reduction["matrices"]
    gammas = reduction["gammas"]
    lam = reduction["lambda"]
    mod_transitions = [mod_matrix(matrix, x) for matrix in matrices]
    initial_mod = [
        mod_value(lam[0, j], x) for j in range(lam.cols)
    ]
    descriptors, _ = discover_forward_basis(
        initial_mod, mod_transitions
    )
    assert len(descriptors) == matrices[0].rows

    reachable_rows = [
        exact_word_row(lam, matrices, word)
        for word in descriptors
    ]
    reachable = sp.Matrix.vstack(*reachable_rows)
    reachable_determinant = sp.factor(
        reachable.det(method="domain-ge")
    )
    assert reachable_determinant != 0
    reachable_inverse = reachable.inv()

    records = []
    for mode, dual_mode in enumerate(MODE_DUAL):
        reverse_transitions = [
            matrices[BAR_INDEX[generator]].T
            for generator in range(len(LETTERS))
        ]
        reflected_rows = [
            exact_word_row(
                gammas[dual_mode].T,
                reverse_transitions,
                word,
            )
            for word in descriptors
        ]
        reflected = sp.Matrix.vstack(*reflected_rows)
        simulation = (reachable_inverse * reflected).applyfunc(
            sp.cancel
        )

        assert zero_matrix(lam * simulation - gammas[dual_mode].T)
        assert zero_matrix(simulation * lam.T - gammas[mode])
        for generator in range(len(LETTERS)):
            assert zero_matrix(
                matrices[generator] * simulation
                - simulation
                * matrices[BAR_INDEX[generator]].T
            )

        records.append(
            {
                "mode": str(MODES[mode]),
                "dual_mode": str(MODES[dual_mode]),
                "reachable_dimension": len(descriptors),
                "reachable_basis_words": [
                    list(word) for word in descriptors
                ],
                "reachable_determinant": str(
                    reachable_determinant
                ),
                "generator_intertwinings": len(LETTERS),
                "left_boundary_identity": True,
                "right_boundary_identity": True,
                "simulation_matrix": matrix_strings(simulation),
            }
        )
    return records


def finite_regression():
    rows = []
    total_cells = 0
    total_bad = 0
    for d, r in ((3, 3), (4, 4)):
        length = 2 * d + 1 + r
        model = build_model((length,), ())
        counts = door_counts(model, model["borbs"][d - 1])
        permutation = flip_perm(length - 1)
        cells = 0
        bad = 0
        for door in range(1 << (length - 1)):
            reflected = int(permutation[door])
            for size in range(length + 1):
                cells += 1
                if counts[size, door] != counts[size, reflected]:
                    bad += 1
        rows.append(
            {
                "d": d,
                "r": r,
                "L": length,
                "coefficient_cells": cells,
                "mismatches": bad,
            }
        )
        total_cells += cells
        total_bad += bad
    return {
        "scope": "all doors and coefficients at (d,r)=(3,3),(4,4)",
        "coefficient_cells": total_cells,
        "mismatches": total_bad,
        "rows": rows,
    }


def main():
    reduction = exact_reduction()
    equivalences = exact_simulation_certificates(reduction)
    regression = finite_regression()

    exact = {
        "coefficient_field": "Q(x)",
        "raw_dimension": RAW_DIMENSION,
        "alphabet": [list(letter) for letter in LETTERS],
        "letter_involution": BAR_INDEX,
        "observable_dimension": reduction["observable"].cols,
        "observable_descriptors": [
            {"word": list(word), "mode": mode}
            for word, mode in OBSERVABLE_DESCRIPTORS
        ],
        "observable_pivot_rows": OBSERVABLE_PIVOT_ROWS,
        "observable_minor_determinant": str(
            reduction["observable_minor"]
        ),
        "equivalence_certificates": equivalences,
        "lambda": matrix_strings(reduction["lambda"]),
        "gammas": [
            matrix_strings(gamma) for gamma in reduction["gammas"]
        ],
        "reduced_matrices": [
            matrix_strings(matrix)
            for matrix in reduction["matrices"]
        ],
    }
    report = {
        "problem": "Problem A, B={d}, diamond band L<=3d+1",
        "status": "proved/agent",
        "exact_symbolic_certificate": exact,
        "finite_regression": regression,
        "reproduction": {
            "command": (
                "uv run python experiments/op-invariance/"
                "tq_problem_a_single_gap_diamond_band.py"
            ),
            "python": platform.python_version(),
            "sympy": sp.__version__,
        },
    }

    data_path = (
        ROOT
        / "data"
        / "op-invariance"
        / "tq_problem_a_single_gap_diamond_band.json"
    )
    result_path = (
        ROOT
        / "results"
        / "op-invariance"
        / "tq_problem_a_single_gap_diamond_band.md"
    )
    data_path.write_text(json.dumps(report, indent=2) + "\n")
    result_path.write_text(
        "\n".join(
            [
                "# Problem A: uniform single-gap diamond band",
                "",
                "- exact status: **proved/agent**",
                f"- raw / observable dimensions: "
                f"{RAW_DIMENSION} / {exact['observable_dimension']}",
                "- observable minor: "
                f"`{exact['observable_minor_determinant']}`",
                "- exact reversal certificates: "
                + ", ".join(
                    str(row["reachable_dimension"])
                    for row in equivalences
                )
                + " dimensional simulation spans",
                "- finite defining-ladder regression: "
                f"{regression['coefficient_cells']:,} coefficient cells, "
                f"{regression['mismatches']} mismatches",
                "",
                "The exact automaton and simulation certificates prove "
                "all diamond-chain lengths.  The finite regression is only "
                "a sanity check.",
            ]
        )
        + "\n"
    )
    print(
        "exact observable module:",
        exact["observable_dimension"],
        "dimensions; minor",
        exact["observable_minor_determinant"],
    )
    print(
        "simulation spans:",
        [row["reachable_dimension"] for row in equivalences],
    )
    print(
        "regression:",
        regression["coefficient_cells"],
        "coefficient cells;",
        regression["mismatches"],
        "mismatches",
    )
    print("wrote", data_path)
    print("wrote", result_path)


if __name__ == "__main__":
    main()
