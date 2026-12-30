"""Exact symbolic certificate for Problem A at L=2d+3, B={d}.

For d>=3 the single-gap reverse-propagation graph is two diamonds joined by
a generic tail.  The tail occupancy sum is a 2-by-2 boundary matrix.  The
generic 01-block factorization shows that, up to a common scalar shared with
the reversed tail, this matrix pair depends only on the first two and last
two door bits.  This leaves 16 boundary types.

The script constructs the exact two-diamond boundary tensor over Z[x] and
checks its reflection identity for all 16 tail types and all 16 assignments
of the four non-endpoint local door bits.  The degenerate d=2 tail is checked
separately.  A defining-ladder regression checks every door and coefficient
for d=2,...,5; it is a sanity check, not the all-d proof.

Run from repository root:

    uv run python \
      experiments/op-invariance/tq_problem_a_second_branching_strip.py

Outputs:

    data/op-invariance/tq_problem_a_second_branching_strip.json
    results/op-invariance/tq_problem_a_second_branching_strip.md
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
from tq_route_lemmas import door_counts


def generic_edges(x):
    """K[a,b][e,f] weights source occupancy e on a generic edge."""
    return {
        (a, b): sp.Matrix(
            [
                [
                    x**e
                    * int(not (e and not a) or (b and f))
                    for f in (0, 1)
                ]
                for e in (0, 1)
            ]
        )
        for a in (0, 1)
        for b in (0, 1)
    }


def path_matrix(word, edges):
    matrix = sp.eye(2)
    for a, b in zip(word, word[1:]):
        matrix = matrix * edges[a, b]
    return matrix


def local_tensor(doors, x):
    """Two-diamond tensor, rows e_(l2), columns e_(h1).

    doors=(l2,m2,h2,l1,m1,h1).  The h1 weight and its generic source
    condition belong to the tail matrix; the l2 weight and its exceptional
    source condition belong here.
    """
    ua, um2, uh2, ul1, um1, uh1 = doors
    tensor = sp.zeros(2, 2)
    for ea, eh1 in itertools.product((0, 1), repeat=2):
        for em2, eh2, el1, em1, foot in itertools.product(
            (0, 1), repeat=5
        ):
            valid = True
            if ea and not ua:
                valid &= bool(em2 and (um2 or (eh2 and uh2)))
            if em2 and not um2:
                valid &= bool(
                    (eh2 and uh2)
                    or (el1 and ul1)
                    or (eh2 and el1 and em1 and um1)
                )
            if eh2 and not uh2:
                valid &= bool(em1 and (um1 or foot))
            if el1 and not ul1:
                valid &= bool(em1 and (um1 or (eh1 and uh1)))
            if em1 and not um1:
                valid &= bool(foot or (eh1 and uh1))
            if valid:
                tensor[ea, eh1] += x ** (
                    ea + em2 + eh2 + el1 + em1 + foot
                )
    return tensor


def contraction(tail, tensor):
    return sp.expand(
        sum(
            tail[eh1, ea] * tensor[ea, eh1]
            for eh1, ea in itertools.product((0, 1), repeat=2)
        )
    )


def reflected_contraction(reversed_tail, reversed_tensor):
    return sp.expand(
        sum(
            reversed_tail[ea, eh1] * reversed_tensor[eh1, ea]
            for ea, eh1 in itertools.product((0, 1), repeat=2)
        )
    )


def matrix_strings(matrix):
    return [
        [str(sp.factor(matrix[i, j])) for j in range(matrix.cols)]
        for i in range(matrix.rows)
    ]


def exact_certificate():
    x = sp.symbols("x")
    edges = generic_edges(x)
    tensors = {
        doors: local_tensor(doors, x)
        for doors in itertools.product((0, 1), repeat=6)
    }

    boundary_rows = []
    identity_checks = 0
    for boundary in itertools.product((0, 1), repeat=4):
        tail = path_matrix(boundary, edges)
        reversed_tail = path_matrix(boundary[::-1], edges)
        boundary_rows.append(
            {
                "boundary_bits": list(boundary),
                "forward": matrix_strings(tail),
                "reverse": matrix_strings(reversed_tail),
            }
        )
        for middle_doors in itertools.product((0, 1), repeat=4):
            # boundary=(h1,next_to_h1,previous_to_l2,l2)
            doors = (boundary[-1],) + middle_doors + (boundary[0],)
            reversed_doors = doors[::-1]
            lhs = contraction(tail, tensors[doors])
            rhs = reflected_contraction(
                reversed_tail, tensors[reversed_doors]
            )
            assert sp.expand(lhs - rhs) == 0
            identity_checks += 1

    # At d=2 the common tail is just the edge h1 -> l2, so the first
    # two and last two boundary windows overlap.
    degenerate_checks = 0
    for boundary in itertools.product((0, 1), repeat=2):
        tail = path_matrix(boundary, edges)
        reversed_tail = path_matrix(boundary[::-1], edges)
        for middle_doors in itertools.product((0, 1), repeat=4):
            doors = (boundary[-1],) + middle_doors + (boundary[0],)
            reversed_doors = doors[::-1]
            lhs = contraction(tail, tensors[doors])
            rhs = reflected_contraction(
                reversed_tail, tensors[reversed_doors]
            )
            assert sp.expand(lhs - rhs) == 0
            degenerate_checks += 1

    return {
        "coefficient_domain": "Z[x]",
        "tail_boundary_types": 16,
        "two_diamond_identity_checks": identity_checks,
        "degenerate_d2_identity_checks": degenerate_checks,
        "boundary_matrix_pairs": boundary_rows,
    }


def flip_mask(mask, length):
    out = 0
    for position in range(1, length):
        if mask >> (position - 1) & 1:
            out |= 1 << (length - position - 1)
    return out


def finite_regression():
    coefficient_cells = 0
    mismatches = 0
    rows = []
    for d in range(2, 6):
        length = 2 * d + 3
        model = build_model((length,), ())
        counts = door_counts(model, model["borbs"][d - 1])
        row_cells = 0
        row_bad = 0
        for door in range(1 << (length - 1)):
            reflected = flip_mask(door, length)
            for size in range(length + 1):
                row_cells += 1
                if counts[size, door] != counts[size, reflected]:
                    row_bad += 1
        coefficient_cells += row_cells
        mismatches += row_bad
        rows.append(
            {
                "d": d,
                "L": length,
                "coefficient_cells": row_cells,
                "mismatches": row_bad,
            }
        )
    return {
        "scope": "every door and coefficient for d=2,...,5, L=2d+3",
        "coefficient_cells": coefficient_cells,
        "mismatches": mismatches,
        "rows": rows,
    }


def main():
    exact = exact_certificate()
    regression = finite_regression()
    report = {
        "problem": "Problem A, B={d}, L=2d+3",
        "status": "proved/agent",
        "exact_symbolic_certificate": exact,
        "finite_regression": regression,
        "reproduction": {
            "command": (
                "uv run python experiments/op-invariance/"
                "tq_problem_a_second_branching_strip.py"
            ),
            "python": platform.python_version(),
            "sympy": sp.__version__,
        },
    }

    data_path = (
        ROOT
        / "data"
        / "op-invariance"
        / "tq_problem_a_second_branching_strip.json"
    )
    result_path = (
        ROOT
        / "results"
        / "op-invariance"
        / "tq_problem_a_second_branching_strip.md"
    )
    data_path.write_text(json.dumps(report, indent=2) + "\n")
    result_path.write_text(
        "\n".join(
            [
                "# Problem A on the second branching strip",
                "",
                "- exact status: **proved/agent**",
                "- coefficient domain: `Z[x]`",
                "- generic-tail boundary types: "
                f"{exact['tail_boundary_types']}",
                "- exact two-diamond identities: "
                f"{exact['two_diamond_identity_checks']}",
                "- exact degenerate `d=2` identities: "
                f"{exact['degenerate_d2_identity_checks']}",
                "- finite defining-ladder regression: "
                f"{regression['coefficient_cells']:,} coefficient cells, "
                f"{regression['mismatches']} mismatches",
                "",
                "The finite regression is only a sanity check.  The all-`d` "
                "proof is the generic-tail normal form plus the exact "
                "two-diamond tensor identity.",
            ]
        )
        + "\n"
    )
    print(
        "exact:",
        exact["two_diamond_identity_checks"],
        "two-diamond identities;",
        exact["degenerate_d2_identity_checks"],
        "degenerate identities",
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
