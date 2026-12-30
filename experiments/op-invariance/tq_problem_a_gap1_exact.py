"""Exact Problem A theorem for the first nontrivial gap set B={1}.

For a chain of length L, B={1} gives reverse-ladder moves +1 and -2.
The local run calculus is recognized by a 38-state deterministic automaton.
With x marking occupied chain positions and a binary door word u on the
nonprojective positions, its interval boundary value is

    H(u;x) = lambda A_(u_1)...A_(u_(L-1)) beta.

This artifact proves symbolically over Q(x) that the observable submodule has
dimension 8 and carries a symmetric nondegenerate transpose form compatible
with the boundary vectors.  Consequently H(u;x)=H(reverse(u);x) as a
polynomial, which is exactly Problem A for B={1}, coefficient by coefficient.

The finite sanity check compares the run automaton with the defining ladder
recurrence on every (D,U) cell for 3 <= L <= 9.  It is not used as proof of
the all-length identity.

Run from repository root:

    uv run python experiments/op-invariance/tq_problem_a_gap1_exact.py

Outputs:

    data/op-invariance/tq_problem_a_gap1_exact.json
    results/op-invariance/tq_problem_a_gap1_exact.md
"""
from __future__ import annotations

import itertools
import json
from collections import defaultdict
from pathlib import Path

import sympy as sp
from sympy.polys.matrices import DomainMatrix


ROOT = Path(__file__).resolve().parents[2]


# ---------------------------------------------------------------- run law --

def build_states():
    states = [("H", 1), ("H", 2)]
    for bits in itertools.product((0, 1), repeat=6):
        E, pe, po, feed, parity, long_run = bits
        if long_run == 0 and (parity == 1 or E == 1 or po == 1):
            continue
        states.append(("R", bits))
    return states


def transition(state, occupied, entry):
    """One left-to-right cell transition for the exact d=2 run law.

    H records whether the preceding hole has width 1 or at least 2.
    A run state records:

      E       a real entry strictly above the run bottom has appeared;
      pe, po  real-entry parity equal/unequal to the run bottom;
      feed    the preceding width-1 hole feeds the bottom;
      parity  current top parity relative to the bottom;
      long    the run has length at least 2.

    At a run end, the three tests are: some entry covers the run, a long run
    has a real entry above its bottom, and its top is covered.
    """
    if state[0] == "H":
        if occupied == 0:
            return ("H", 2)
        return (
            "R",
            (0, entry, 0, 1 if state[1] == 1 else 0, 0, 0),
        )

    E, pe, po, feed, parity, long_run = state[1]
    if occupied == 1:
        parity2 = 1 - parity
        if entry:
            if parity2 == 0:
                pe = 1
            else:
                po = 1
            E = 1
        return ("R", (E, pe, po, feed, parity2, 1))

    pe_or_feed = pe or feed
    valid = (
        (pe_or_feed or po)
        and (E or not long_run)
        and (pe_or_feed if parity == 0 else po)
    )
    return ("H", 1) if valid else None


def fixed_cell_accepted(L, D, U):
    """Run-law truth for one chain occupancy D and door U."""
    state = ("H", 2)
    if D & 1:
        state = transition(state, 1, 1)  # the projective foot is an entry
    for p in range(1, L):
        occupied = (D >> p) & 1
        entry = occupied and ((U >> (p - 1)) & 1)
        state = transition(state, occupied, int(entry))
        if state is None:
            return False
    return transition(state, 0, 0) is not None


# ---------------------------------------------------------- direct ladder --

def ladder_cell_accepted(L, D, U):
    """Defining exact all-fail recurrence for B={1}.

    The run theorem gives termination by O(L); the generous bound is asserted
    rather than used as the mathematical definition.
    """
    arrows = []
    for p in range(L):
        if p - 1 >= 0:
            arrows.append((p, p - 1))
        if p + 2 < L:
            arrows.append((p, p + 2))
    inn = defaultdict(list)
    for source, target in arrows:
        if (D >> source) & 1 and (D >> target) & 1:
            inn[target].append(source)
    guard = {
        v: v >= 1 and ((D >> (v - 1)) & 1) and bool(inn[v])
        for v in range(L)
        if (D >> v) & 1
    }

    for source in range(1, L):
        if not ((D >> source) & 1):
            continue
        previous2 = {source: 1}
        touched = 1 << (source - 1)
        previous1 = defaultdict(int)
        for u, value in previous2.items():
            for predecessor in inn[u]:
                previous1[predecessor] += value
        if previous1.get(0, 0) > 0:
            continue
        for v in previous1:
            if v >= 1:
                touched |= 1 << (v - 1)

        grounded = False
        for _ in range(8 * L + 16):
            if touched & U:
                grounded = True
                break
            if not previous1:
                break
            current = defaultdict(int)
            for u, value in previous1.items():
                for predecessor in inn[u]:
                    current[predecessor] += value
            for v, value in previous2.items():
                if value and guard.get(v):
                    current[v - 1] -= value
            current = {v: value for v, value in current.items() if value > 0}
            if current.get(0, 0) > 0:
                grounded = True
                break
            for v in current:
                if v >= 1:
                    touched |= 1 << (v - 1)
            previous2, previous1 = dict(previous1), current
        else:
            raise AssertionError("B={1} run exceeded the proved linear bound")

        if not grounded and not (touched & U):
            return False
    return True


def finite_sanity():
    cells = mismatches = 0
    for L in range(3, 10):
        for D in range(1 << L):
            for U in range(1 << (L - 1)):
                cells += 1
                if fixed_cell_accepted(L, D, U) != ladder_cell_accepted(L, D, U):
                    mismatches += 1
    return cells, mismatches


# ------------------------------------------------------- symbolic machine --

def coefficient_matrices():
    states = build_states()
    index = {state: i for i, state in enumerate(states)}
    n = len(states)
    coeff = {
        (door, occupied): sp.zeros(n, n)
        for door in (0, 1)
        for occupied in (0, 1)
    }
    for state in states:
        i = index[state]
        for door in (0, 1):
            for occupied in (0, 1):
                target = transition(state, occupied, door)
                if target is not None:
                    coeff[(door, occupied)][i, index[target]] += 1
    return states, index, coeff


def full_representation():
    x = sp.symbols("x")
    states, index, coeff = coefficient_matrices()
    n = len(states)
    matrices = {
        door: coeff[(door, 0)] + x * coeff[(door, 1)]
        for door in (0, 1)
    }

    start = sp.zeros(1, n)
    initial_hole = ("H", 2)
    start[0, index[initial_hole]] = 1
    start[0, index[transition(initial_hole, 1, 1)]] += x

    finish = sp.zeros(n, 1)
    for state in states:
        if transition(state, 0, 0) is not None:
            finish[index[state], 0] = 1
    return x, states, start, matrices, finish


OBSERVABLE_WORDS = [
    (),
    (0,),
    (1,),
    (0, 0),
    (1, 0),
    (0, 0, 0),
    (1, 0, 0),
    (0, 1, 0),
]
PIVOT_ROWS = [0, 1, 2, 5, 6, 25, 24, 7]


def word_column(word, matrices, finish):
    column = finish
    for letter in reversed(word):
        column = matrices[letter] * column
    return column


def zero_matrix(matrix):
    return all(sp.cancel(entry) == 0 for entry in matrix)


def polynomial_matrix_data(matrix):
    return [
        [str(sp.expand(sp.cancel(matrix[i, j]))) for j in range(matrix.cols)]
        for i in range(matrix.rows)
    ]


def exact_certificate():
    x, states, start, matrices, finish = full_representation()
    C = sp.Matrix.hstack(
        *(word_column(word, matrices, finish) for word in OBSERVABLE_WORDS)
    )
    pivot_minor = C[PIVOT_ROWS, :]
    pivot_det = sp.factor(pivot_minor.det(method="domain-ge"))
    pivot_inverse = pivot_minor.inv()
    assert pivot_det == x**15

    reduced = {}
    for door in (0, 1):
        action = matrices[door] * C
        reduced[door] = sp.simplify(pivot_inverse * action[PIVOT_ROWS, :])
        assert zero_matrix(action - C * reduced[door])

    gamma = sp.simplify(pivot_inverse * finish[PIVOT_ROWS, :])
    lam = sp.simplify(start * C)
    assert zero_matrix(C * gamma - finish)

    variables = sp.symbols("u0:64")
    unknown = sp.Matrix(8, 8, variables)
    equations = []
    for door in (0, 1):
        equations.extend(list(reduced[door].T * unknown - unknown * reduced[door]))
    coefficient_matrix, _ = sp.linear_eq_to_matrix(equations, variables)
    nullspace_rows = (
        DomainMatrix.from_Matrix(coefficient_matrix)
        .to_field()
        .nullspace()
        .to_Matrix()
    )
    assert nullspace_rows.rows == 1
    raw_form = sp.Matrix(8, 8, list(nullspace_rows.row(0)))
    assert zero_matrix(raw_form - raw_form.T)

    raw_boundary = raw_form * gamma
    scale = sp.cancel(raw_boundary[0, 0] / lam[0, 0])
    form = raw_form.applyfunc(lambda entry: sp.cancel(entry / scale))
    assert zero_matrix(form * gamma - lam.T)
    assert zero_matrix(gamma.T * form - lam)
    for door in (0, 1):
        assert zero_matrix(reduced[door].T * form - form * reduced[door])

    form_det = sp.factor(form.det(method="domain-ge"))
    assert form_det == x**31 * (x - 1) * (x + 1) ** 3

    return {
        "states": len(states),
        "observable_words": [list(word) for word in OBSERVABLE_WORDS],
        "pivot_rows": PIVOT_ROWS,
        "observable_minor_determinant": str(pivot_det),
        "intertwiner_dimension": int(nullspace_rows.rows),
        "form_symmetric": True,
        "form_determinant": str(form_det),
        "lambda": polynomial_matrix_data(lam),
        "gamma": polynomial_matrix_data(gamma),
        "B0": polynomial_matrix_data(reduced[0]),
        "B1": polynomial_matrix_data(reduced[1]),
        "U": polynomial_matrix_data(form),
        "identities": [
            "A_s C = C B_s for s=0,1",
            "C gamma = beta",
            "B_s^T U = U B_s for s=0,1",
            "U gamma = lambda^T",
            "gamma^T U = lambda",
        ],
    }


def main():
    cells, mismatches = finite_sanity()
    certificate = exact_certificate()
    report = {
        "theorem": "Problem A holds for every L with B={1}",
        "finite_sanity": {
            "scope": "3 <= L <= 9, every occupancy D and door U",
            "cells": cells,
            "mismatches": mismatches,
        },
        "exact_Qx_certificate": certificate,
    }

    data_path = ROOT / "data" / "op-invariance" / "tq_problem_a_gap1_exact.json"
    result_path = ROOT / "results" / "op-invariance" / "tq_problem_a_gap1_exact.md"
    data_path.write_text(json.dumps(report, indent=2) + "\n")
    result_path.write_text(
        "\n".join(
            [
                "# Exact Problem A theorem for B={1}",
                "",
                "- theorem: all chain lengths and every door word, coefficientwise",
                f"- local run-law sanity: {cells} cells, {mismatches} mismatches",
                f"- full run automaton: {certificate['states']} states",
                "- exact observable dimension: 8",
                f"- observable minor: `{certificate['observable_minor_determinant']}`",
                f"- simultaneous transpose-form dimension: {certificate['intertwiner_dimension']}",
                f"- exact symmetric-form determinant: `{certificate['form_determinant']}`",
                "- boundary compatibility: `U gamma=lambda^T` and `gamma^T U=lambda`",
                "",
                "Verdict: `proved/agent` (local run proof in the linked note; "
                "exact symbolic certificate here).",
            ]
        )
        + "\n"
    )
    print(f"sanity: {cells} cells, {mismatches} mismatches")
    print("observable minor:", certificate["observable_minor_determinant"])
    print("form determinant:", certificate["form_determinant"])
    print("wrote", data_path)
    print("wrote", result_path)


if __name__ == "__main__":
    main()
