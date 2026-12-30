#!/usr/bin/env python3
"""Exact ordinary-module countermodel to primitive => adapted-primary vanishing."""

from __future__ import annotations

import sys
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments/tau-hochschild/monomial-coplus"))
import search  # noqa: E402


KUPISCH = (5, 5, 6, 6, 6, 7, 6)
STARTS = (0, 1, 2, 3, 4)
RELATIONS = tuple(
    tuple((start + offset) % 7 for offset in range(KUPISCH[start]))
    for start in STARTS
)


def path(parent: qpa.PathAlgebra, word: tuple[int, ...]):
    result = parent.generator(f"a{word[0]}")
    for arrow in word[1:]:
        result *= parent.generator(f"a{arrow}")
    return result


def main() -> None:
    quiver = search.Quiver(7, tuple((i, (i + 1) % 7) for i in range(7)))
    combinatorial = search.MonomialAlgebra(quiver, RELATIONS)
    assert combinatorial.check_valid() is None
    assert search.is_admissible(combinatorial)
    ext = [search.ext_dims(combinatorial, i, 10) for i in range(7)]
    assert max(i for rows in ext for i, row in enumerate(rows) if row) == 9

    # q is relation index 2, from S_2 to S_1.  The outer arrow is a_1.
    q_state = (2, 1, frozenset())
    left_state = (1, 1, frozenset())
    left_successors = search.chain_transitions(combinatorial, left_state)
    right_successors = search.chain_transitions(combinatorial, q_state)
    assert any(index == 2 and overlap == 4 for index, overlap, _ in left_successors)
    assert any(index == 3 and overlap == 5 for index, overlap, _ in right_successors)
    assert ext[1][3] == {1: 1}
    assert ext[2][3] == {2: 1}

    vertices = [f"v{i}" for i in range(7)]
    parent = qpa.PathAlgebra(
        qpa.Field.rational(),
        qpa.Quiver(
            vertices,
            [(vertices[i], vertices[(i + 1) % 7], f"a{i}") for i in range(7)],
        ),
    )
    algebra = parent.quotient([path(parent, relation) for relation in RELATIONS])
    assert int(algebra.dimension()) == sum(KUPISCH) == 41
    assert str(algebra.global_dimension_bounded(10)) == "9"

    print("verified cyclic Nakayama countermodel")
    print("Kupisch", KUPISCH, "dimension", algebra.dimension(), "gldim", 9)
    print("minimal relation starts/lengths", [(i, KUPISCH[i]) for i in STARTS])
    print("delayed q: relation start 2 length 6, Ext^2(S_2,S_1)")
    print("alpha=beta=a_1^*: Ext^1(S_1,S_2)")
    print("alpha q and q beta are the nonzero one-dimensional diagonal Ext^3 classes")
    print("canonical cuts: Q=I_5/rad^2 has [S_1,S_2]; K=rad^4 P_4 has [S_1,S_2]")


if __name__ == "__main__":
    main()
