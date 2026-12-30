#!/usr/bin/env python3
"""Verify the non-degenerate example added to the magnitude paper.

The running example of `paper/magnitude-conjecture/main.tex` is the linear
quiver of type A_3, where every multiplicity `d_X = [X : E]` is 0 or 1.  The
manuscript adds a second, non-degenerate example: for the quiver

    1 --a--> 4 <--b-- 2,   3 --c--> 4

and `e = e_4`, some indecomposable module has `d_X = 2`.

This script recomputes the indecomposables with QPA and asserts that exactly
one of them has multiplicity 2 at vertex 4, that its dimension vector is
(1,1,1,2), and that no indecomposable has multiplicity 3 or more.  Run from
the repository root.  Exit status 0 means every asserted number matched.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))

import qpa  # noqa: E402
from ar_knitting_qpa import knit_indecomposables  # noqa: E402


def dim_vector(module) -> tuple[int, ...]:
    return tuple(module.dimension_vector)


def main() -> int:
    field = qpa.Field.prime(5)
    quiver = qpa.Quiver(
        ["v1", "v2", "v3", "v4"],
        [("v1", "v4", "a"), ("v2", "v4", "b"), ("v3", "v4", "c")],
    )
    algebra = qpa.PathAlgebra(field, quiver)

    result = knit_indecomposables(algebra)
    assert result.exhausted, "AR knitting did not terminate; no completeness certificate"
    modules = list(result.modules)
    vectors = sorted(dim_vector(m) for m in modules)

    assert len(modules) == 12, f"N(A) = {len(modules)}, expected 12 (type D_4)"
    print(f"indecomposables: {len(vectors)}")
    for v in vectors:
        print("   ", v)

    # d_X is the multiplicity of the simple at vertex 4, i.e. the fourth entry.
    high = [v for v in vectors if v[3] >= 2]
    assert high == [(1, 1, 1, 2)], f"unexpected multiplicities at vertex 4: {high}"
    assert max(v[3] for v in vectors) == 2, "some d_X exceeds 2"

    witness = [m for m in modules if dim_vector(m) == (1, 1, 1, 2)]
    assert len(witness) == 1, "the witness is not unique up to isomorphism"

    print("witness (1,1,1,2): the unique indecomposable with d_X = 2")
    print("all asserted numbers of the non-degenerate example verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
