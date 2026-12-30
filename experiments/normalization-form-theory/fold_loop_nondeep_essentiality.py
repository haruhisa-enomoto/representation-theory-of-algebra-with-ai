#!/usr/bin/env python3
"""Exact affine-D4 audit for a folded loop meeting a bridge.

Products are written left-to-right.  If ``r`` is the loop at the base of a
folded carrier, ``a`` its first cycle arrow, and ``g`` a bridge arrow leaving
the base, the nonzero products ``rr``, ``ra``, and ``rg`` give the outgoing
occurrence below.  The incoming occurrence is its orientation dual.

The script checks the affine Cartan certificate and enumerates the complete
source/sink factorization conditions.  The human proof discharges those
conditions because the three displayed arms are distinct quiver arrows.
"""

from __future__ import annotations

from pathlib import Path
import sys


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.normalization_form.exact_cleaving import (
    cleaving_conditions,
    verify_affine_tree,
)  # noqa: E402


VERTICES = ("r0", "base", "r1", "cycle", "external")
NULL_ROOT = {"r0": 1, "base": 2, "r1": 1, "cycle": 1, "external": 1}

OUTGOING = (
    ("r0", "base", ("r",)),
    ("base", "r1", ("r",)),
    ("base", "cycle", ("a",)),
    ("base", "external", ("g",)),
)

INCOMING = (
    ("r1", "base", ("r",)),
    ("cycle", "base", ("d",)),
    ("external", "base", ("g",)),
    ("base", "r0", ("r",)),
)


def labelled_edges(
    arrows: tuple[tuple[str, str, tuple[str, ...]], ...],
) -> tuple[tuple[str, str, str], ...]:
    return tuple((source, target, word[0]) for source, target, word in arrows)


def main() -> None:
    verify_affine_tree(VERTICES, OUTGOING, NULL_ROOT)
    verify_affine_tree(VERTICES, INCOMING, NULL_ROOT)

    outgoing_conditions = cleaving_conditions(labelled_edges(OUTGOING))
    incoming_conditions = cleaving_conditions(labelled_edges(INCOMING))

    assert outgoing_conditions == (
        ("left", ("a",), "g"),
        ("left", ("a",), "r"),
        ("left", ("g",), "a"),
        ("left", ("g",), "r"),
        ("left", ("r",), "a"),
        ("left", ("r",), "g"),
    )
    assert incoming_conditions == (
        ("right", ("d",), "g"),
        ("right", ("d",), "r"),
        ("right", ("g",), "d"),
        ("right", ("g",), "r"),
        ("right", ("r",), "d"),
        ("right", ("r",), "g"),
    )

    print("fold-loop outgoing and incoming affine-D4 certificates: OK")
    print("outgoing factor conditions:", outgoing_conditions)
    print("incoming factor conditions:", incoming_conditions)


if __name__ == "__main__":
    main()
