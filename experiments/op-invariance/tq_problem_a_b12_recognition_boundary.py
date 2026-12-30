"""Problem A with B={1,2}: exact-duality conditional on a 22-state recognizer.

The pair alphabet is:

    A = unoccupied (the door bit is irrelevant),
    B = occupied without a door,
    C = occupied with a door.

For the interval ladder with reverse moves +1,+2,-2,-3, exhaustive residual
learning produces the 22-state DFA below.  This artifact has two logically
separate parts.

1. BOUNDED RECOGNITION EVIDENCE.  Using the defining clipped recurrence, it
   compares the DFA with every occupancy/door word through length 13.  Door
   sets are handled as bitsets, so this is the closed stratum of 89,478,485
   pair words, not sampling.  It also checks all 45 canonical prefix rewrites
   at the stronger future-shadow-antichain level for every tail occupancy of
   length at most 7.  These remain bounded evidence for the recognition
   lemma.

2. EXACT CONDITIONAL DUALITY.  Summing the DFA's B/C choice with weight x
   gives two 22-dimensional door-letter matrices.  Over Q(x), the observable
   submodule has dimension 20.  The artifact constructs an exact symmetric
   Hankel form U satisfying

       B_s^T U = U B_s,
       U gamma = lambda^T,
       gamma^T U = lambda.

   Therefore the DFA's Problem-A boundary series is invariant under door-word
   reversal for all lengths and all coefficients.  This part is exact; its
   application to the defining ladder is conditional only on the unproved
   all-length 22-state recognition lemma.

Run from repository root (several minutes):

    uv run python \
      experiments/op-invariance/tq_problem_a_b12_recognition_boundary.py

Outputs:

    data/op-invariance/tq_problem_a_b12_recognition_boundary.json
    results/op-invariance/tq_problem_a_b12_recognition_boundary.md
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
DIFFS = (2, 3)
MAX_LENGTH = 13
REWRITE_TAIL = 7


# -------------------------------------------------------- defining ladder --

def interval_shadows(length, occupancy, cap_factor=8):
    occupied = [i for i in range(length) if occupancy >> i & 1]
    occupied_set = set(occupied)
    incoming = {}
    for j in occupied:
        neighbors = set()
        for d in DIFFS:
            for u in (j - d, j + d - 1):
                if 0 <= u < length and u in occupied_set:
                    neighbors.add(u)
        incoming[j] = sorted(neighbors)

    cap = cap_factor * (length + 1) + 16
    shadows = []
    for source in occupied:
        previous2 = {source: 1}
        touched = 1 << source
        previous1 = {}
        for u in incoming[source]:
            previous1[u] = previous1.get(u, 0) + 1
        for u in previous1:
            touched |= 1 << u

        for _ in range(cap):
            if not previous1:
                break
            theta = {}
            for j, value in previous1.items():
                for u in incoming[j]:
                    theta[u] = theta.get(u, 0) + value
            shadow = {}
            for j, value in previous2.items():
                target = j - 1
                if target in occupied_set and incoming[j]:
                    shadow[target] = shadow.get(target, 0) + value
            current = {}
            for u in set(theta) | set(shadow):
                value = theta.get(u, 0) - shadow.get(u, 0)
                if value > 0:
                    current[u] = value
                    touched |= 1 << u
            previous2, previous1 = previous1, current
        shadows.append(touched)
    return shadows


def hit_bitsets(length):
    """hit[W] has bit S set exactly when S intersects W."""
    all_sets = (1 << (1 << length)) - 1
    full_mask = (1 << length) - 1
    subset_bits = [0] * (1 << length)
    subset_bits[0] = 1
    for mask in range(1, 1 << length):
        bit = mask & -mask
        old = subset_bits[mask ^ bit]
        subset_bits[mask] = old | (old << bit)
    return [
        all_sets ^ subset_bits[full_mask ^ W]
        for W in range(1 << length)
    ]


def ladder_acceptance_bitset(length, occupancy, hit, cap_factor=8):
    accepted = (1 << (1 << length)) - 1
    for shadow in interval_shadows(length, occupancy, cap_factor):
        accepted &= hit[shadow]
    return accepted


# ----------------------------------------------------------- candidate DFA --

TRANSITIONS = [
    [0, 0, 1, 2],
    [3, 3, 5, 7],
    [4, 4, 6, 8],
    [9, 9, 12, 13],
    [10, 10, 8, 8],
    [3, 3, 14, 8],
    [11, 11, 15, 8],
    [4, 4, 15, 8],
    [4, 4, 8, 8],
    [9, 9, 9, 9],
    [0, 0, 2, 2],
    [9, 9, 18, 13],
    [16, 16, 5, 8],
    [4, 4, 19, 8],
    [16, 16, 14, 8],
    [17, 17, 8, 8],
    [9, 9, 14, 8],
    [9, 9, 8, 8],
    [17, 17, 21, 8],
    [20, 20, 8, 8],
    [9, 9, 13, 13],
    [11, 11, 8, 8],
]
ACCEPTING = {0, 2, 4, 7, 8, 10, 13}

CANONICAL_WORDS = [
    "",
    "B",
    "C",
    "BA",
    "CA",
    "BB",
    "CB",
    "BC",
    "CC",
    "BAA",
    "CAA",
    "CBA",
    "BAB",
    "BAC",
    "BBB",
    "CBB",
    "BABA",
    "CBBA",
    "CBAB",
    "BACB",
    "BACBA",
    "CBABB",
]


def door_one_bitset(length, position):
    """Bits indexed by S subset [0,length): select those containing position."""
    block = 1 << position
    period = block << 1
    out = 0
    unit = (1 << block) - 1
    for start in range(block, 1 << length, period):
        out |= unit << start
    return out


def dfa_acceptance_bitset(length, occupancy):
    all_sets = (1 << (1 << length)) - 1
    state_masks = [0] * 22
    state_masks[0] = all_sets
    for position in range(length):
        one = door_one_bitset(length, position)
        zero = all_sets ^ one
        occupied = (occupancy >> position) & 1
        next_masks = [0] * 22
        for state, mask in enumerate(state_masks):
            if not mask:
                continue
            for door, selector in ((0, zero), (1, one)):
                symbol = 2 * occupied + door
                target = TRANSITIONS[state][symbol]
                next_masks[target] |= mask & selector
        state_masks = next_masks
    accepted = 0
    for state in ACCEPTING:
        accepted |= state_masks[state]
    return accepted


def bounded_language_check():
    rows = pair_words = mismatches = cap_changes = 0
    per_length = []
    for length in range(MAX_LENGTH + 1):
        hit = hit_bitsets(length)
        bad = changed = 0
        for occupancy in range(1 << length):
            ladder = ladder_acceptance_bitset(length, occupancy, hit, 8)
            doubled = ladder_acceptance_bitset(length, occupancy, hit, 16)
            predicted = dfa_acceptance_bitset(length, occupancy)
            rows += 1
            pair_words += 1 << length
            if ladder != predicted:
                bad += 1
            if ladder != doubled:
                changed += 1
        mismatches += bad
        cap_changes += changed
        per_length.append(
            {
                "length": length,
                "occupancy_rows": 1 << length,
                "pair_words": 1 << (2 * length),
                "dfa_mismatching_rows": bad,
                "cap_doubling_changed_rows": changed,
            }
        )
    return {
        "scope": f"all pair words of length <= {MAX_LENGTH}",
        "occupancy_rows": rows,
        "pair_words": pair_words,
        "dfa_mismatching_rows": mismatches,
        "cap_doubling_changed_rows": cap_changes,
        "per_length": per_length,
    }


# ----------------------------------------------- stronger rewrite profile --

LETTERS = "ABC"


def prefix_data(word):
    occupancy = sum(1 << i for i, a in enumerate(word) if a != "A")
    doors = sum(1 << i for i, a in enumerate(word) if a == "C")
    return len(word), occupancy, doors


def future_profile(prefix, tail_length, tail_occupancy):
    prefix_length, prefix_occupancy, prefix_doors = prefix_data(prefix)
    length = prefix_length + tail_length
    occupancy = prefix_occupancy | (tail_occupancy << prefix_length)
    shadows = interval_shadows(length, occupancy)
    future = []
    for shadow in shadows:
        if shadow & prefix_doors:
            continue
        future.append(
            (shadow >> prefix_length) & ((1 << tail_length) - 1)
        )
    return frozenset(
        W
        for W in future
        if not any(V != W and (V & W) == V for V in future)
    )


def canonical_rewrites():
    rules = []
    for state, word in enumerate(CANONICAL_WORDS):
        for letter_index, letter in enumerate(LETTERS):
            transition_column = (0, 2, 3)[letter_index]
            target = CANONICAL_WORDS[TRANSITIONS[state][transition_column]]
            if word + letter != target:
                rules.append((word + letter, target))
    return rules


def rewrite_profile_check():
    rules = canonical_rewrites()
    bad = []
    cells = 0
    for left, right in rules:
        for tail_length in range(REWRITE_TAIL + 1):
            for occupancy in range(1 << tail_length):
                cells += 1
                if (
                    future_profile(left, tail_length, occupancy)
                    != future_profile(right, tail_length, occupancy)
                ):
                    bad.append(
                        {
                            "left": left,
                            "right": right,
                            "tail_length": tail_length,
                            "tail_occupancy": occupancy,
                        }
                    )
                    break
            if bad and bad[-1]["left"] == left and bad[-1]["right"] == right:
                break
    return {
        "rules": len(rules),
        "tail_scope": f"all occupancies of length <= {REWRITE_TAIL}",
        "profile_cells": cells,
        "failing_rules": bad,
        "rule_list": [{"left": left, "right": right} for left, right in rules],
    }


# ------------------------------------------------ exact conditional module --

OBSERVABLE_WORDS = [
    (),
    (0,),
    (1,),
    (0, 0),
    (1, 0),
    (0, 1),
    (0, 0, 0),
    (1, 0, 0),
    (0, 1, 0),
    (1, 1, 0),
    (0, 0, 0, 0),
    (1, 0, 0, 0),
    (0, 1, 0, 0),
    (1, 1, 0, 0),
    (0, 0, 1, 0),
    (1, 0, 1, 0),
    (0, 1, 1, 0),
    (0, 0, 0, 0, 0),
    (1, 0, 0, 0, 0),
    (0, 0, 1, 0, 0),
]
PIVOT_ROWS = [0, 4, 1, 2, 5, 3, 6, 7, 8, 10, 11, 12, 13, 15, 14, 17, 18, 19, 16, 20]


def weighted_matrices(x):
    matrices = {}
    for door in (0, 1):
        matrix = sp.zeros(22, 22)
        for state in range(22):
            for occupied in (0, 1):
                symbol = 2 * occupied + door
                matrix[state, TRANSITIONS[state][symbol]] += x**occupied
        matrices[door] = matrix
    return matrices


def word_column(word, matrices, finish):
    column = finish
    for door in reversed(word):
        column = matrices[door] * column
    return column


def zero_matrix(matrix):
    return all(sp.cancel(entry) == 0 for entry in matrix)


def matrix_data(matrix):
    return [
        [str(sp.expand(sp.cancel(matrix[i, j]))) for j in range(matrix.cols)]
        for i in range(matrix.rows)
    ]


def exact_conditional_certificate():
    x = sp.symbols("x")
    matrices = weighted_matrices(x)
    finish = sp.Matrix([int(state in ACCEPTING) for state in range(22)])

    # Fix a door at the projective foot and sum over its absence/presence.
    start = sp.zeros(1, 22)
    start[0, 0] = 1
    start = start * matrices[1]

    C = sp.Matrix.hstack(
        *(
            word_column(word, matrices, finish)
            for word in OBSERVABLE_WORDS
        )
    )
    pivot_minor = C[PIVOT_ROWS, :]
    pivot_det = sp.factor(pivot_minor.det(method="domain-ge"))
    assert pivot_det == -4 * x**48 * (x + 1)
    pivot_inverse = pivot_minor.inv()

    reduced = {}
    for door in (0, 1):
        action = matrices[door] * C
        reduced[door] = sp.simplify(
            pivot_inverse * action[PIVOT_ROWS, :]
        )
        assert zero_matrix(action - C * reduced[door])

    gamma = sp.simplify(pivot_inverse * finish[PIVOT_ROWS, :])
    lam = sp.simplify(start * C)
    assert zero_matrix(C * gamma - finish)

    def reverse_row(word):
        row = start
        for door in reversed(word):
            row = row * matrices[door]
        return row

    reverse_rows = sp.Matrix.vstack(
        *(reverse_row(word) for word in OBSERVABLE_WORDS)
    )
    form = sp.simplify(reverse_rows * C)
    assert zero_matrix(form - form.T)
    assert zero_matrix(form * gamma - lam.T)
    assert zero_matrix(gamma.T * form - lam)
    for door in (0, 1):
        assert zero_matrix(
            reduced[door].T * form - form * reduced[door]
        )

    rank_at_2 = form.subs(x, 2).rank()
    assert rank_at_2 == 19
    return {
        "status": "proved conditional on the 22-state recognition lemma",
        "dfa_states": 22,
        "observable_dimension": 20,
        "observable_words": [list(word) for word in OBSERVABLE_WORDS],
        "pivot_rows": PIVOT_ROWS,
        "observable_minor_determinant": str(pivot_det),
        "hankel_form_symmetric": True,
        "hankel_form_rank_at_x_2": rank_at_2,
        "identities": [
            "A_s C = C B_s for s=0,1",
            "C gamma = beta",
            "B_s^T U = U B_s for s=0,1",
            "U gamma = lambda^T",
            "gamma^T U = lambda",
        ],
        "lambda": matrix_data(lam),
        "gamma": matrix_data(gamma),
        "B0": matrix_data(reduced[0]),
        "B1": matrix_data(reduced[1]),
        "U": matrix_data(form),
    }


def main():
    bounded = bounded_language_check()
    rewrites = rewrite_profile_check()
    conditional = exact_conditional_certificate()
    report = {
        "problem": "Problem A, B={1,2}",
        "recognition_status": "open",
        "bounded_recognition": bounded,
        "future_profile_rewrites": rewrites,
        "exact_conditional_duality": conditional,
    }

    data_path = (
        ROOT
        / "data"
        / "op-invariance"
        / "tq_problem_a_b12_recognition_boundary.json"
    )
    result_path = (
        ROOT
        / "results"
        / "op-invariance"
        / "tq_problem_a_b12_recognition_boundary.md"
    )
    data_path.write_text(json.dumps(report, indent=2) + "\n")
    result_path.write_text(
        "\n".join(
            [
                "# Problem A B={1,2}: recognition boundary",
                "",
                "- recognition lemma: **open**",
                f"- bounded language: {bounded['pair_words']:,} pair words "
                f"through length {MAX_LENGTH}; "
                f"{bounded['dfa_mismatching_rows']} mismatching occupancy rows",
                f"- cap doubling: {bounded['cap_doubling_changed_rows']} "
                "changed occupancy rows",
                f"- prefix rewrites: {rewrites['rules']} rules, "
                f"{rewrites['profile_cells']:,} future-profile cells, "
                f"{len(rewrites['failing_rules'])} failing rules",
                "- exact conditional module: 20-dimensional over `Q(x)`",
                f"- observable minor: "
                f"`{conditional['observable_minor_determinant']}`",
                "- exact symmetric Hankel form satisfies both generator "
                "intertwinings and both boundary identities",
                f"- form rank at `x=2`: "
                f"{conditional['hankel_form_rank_at_x_2']}/20",
                "",
                "Verdict: the exact transpose-duality half is proved for the "
                "candidate DFA.  Problem A for `B={1,2}` remains open exactly "
                "at the all-length 22-state recognition lemma.",
            ]
        )
        + "\n"
    )
    print(
        "bounded:",
        bounded["pair_words"],
        "pair words;",
        bounded["dfa_mismatching_rows"],
        "bad rows;",
        bounded["cap_doubling_changed_rows"],
        "cap changes",
    )
    print(
        "rewrites:",
        rewrites["rules"],
        "rules;",
        len(rewrites["failing_rules"]),
        "failures",
    )
    print(
        "conditional:",
        conditional["observable_dimension"],
        "dimensions; minor",
        conditional["observable_minor_determinant"],
    )
    print("wrote", data_path)
    print("wrote", result_path)


if __name__ == "__main__":
    main()
