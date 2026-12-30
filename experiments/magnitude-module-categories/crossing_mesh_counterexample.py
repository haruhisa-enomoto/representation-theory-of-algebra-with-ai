#!/usr/bin/env python3
"""Refute one sentence of `lem:crossing-meshes` in the magnitude paper.

`paper/magnitude-conjecture/main.tex` states, at the third sentence of
`lem:crossing-meshes` and again inside its proof, that a mesh whose two
translation endpoints lie on opposite sides of the deletion contains exactly
one crossing arrow.  That is false.

What the proof establishes is weaker and sufficient: for `M` in `B` admitting
an arrow into `H`, additivity of `[-:E]` on the almost split sequence starting
at `M` forces exactly one arrow *out of `M`* to be crossing.  A mesh from `M`
in `B` to `Z` in `H` also contains the arrows `Y -> Z` for every middle summand
`Y` in `B`, and each of those crosses too.

This script exhibits the failure for `A = k(1->2->3->4)`, which is basic and
representation-directed, at every primitive idempotent, so the standing
hypotheses of Section 6 hold and every `d_X` is 0 or 1.  It also checks that
the numerical conclusion `r = z - (p-1)` is untouched, by verifying that the
number of crossing arrows equals the number of opposite-side meshes: the
bijection holds under the assignment the proof actually uses, which sends a
crossing arrow to the mesh at its `B`-endpoint.

Run from the repository root.  Exit status 0 means the counterexample and the
surviving bijection count were both reproduced.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))

import qpa  # noqa: E402
from ar_knitting_qpa import knit_indecomposables  # noqa: E402


def summands(module) -> list:
    return [] if module.is_zero else [s for s in module.decompose() if not s.is_zero]


def main() -> int:
    field = qpa.Field.prime(5)
    quiver = qpa.Quiver(
        ["v1", "v2", "v3", "v4"],
        [("v1", "v2", "a"), ("v2", "v3", "b"), ("v3", "v4", "c")],
    )
    algebra = qpa.PathAlgebra(field, quiver)

    result = knit_indecomposables(algebra)
    assert result.exhausted, "AR knitting did not terminate; no completeness certificate"
    modules = list(result.modules)
    assert len(modules) == 10, f"N(A) = {len(modules)}, expected 10 (type A_4)"

    nonprojective = [m for m in modules if not m.is_projective]
    projectives = list(algebra.indecomposable_projectives())

    witnesses = 0
    for vertex in range(4):
        def d(module, vertex=vertex) -> int:
            return tuple(module.dimension_vector)[vertex]

        # Every arrow of the AR quiver, once: the middle summands of each mesh
        # give the arrows into a nonprojective, and the summands of a radical
        # give the arrows into a projective.
        arrows = []
        for target in nonprojective:
            _, epi = target.almost_split_sequence()
            arrows += [(source, target) for source in summands(epi.source)]
        for target in projectives:
            arrows += [(source, target) for source in summands(target.radical())]

        crossing = [(u, v) for (u, v) in arrows if (d(u) == 0) != (d(v) == 0)]

        opposite_meshes = 0
        for target in nonprojective:
            mono, epi = target.almost_split_sequence()
            source = mono.source
            if (d(source) == 0) == (d(target) == 0):
                continue
            opposite_meshes += 1
            inside = 0
            for middle in summands(epi.source):
                inside += (d(source) == 0) != (d(middle) == 0)
                inside += (d(middle) == 0) != (d(target) == 0)
            assert inside >= 1, "an opposite-side mesh with no crossing arrow"
            if inside > 1:
                witnesses += 1
                print(
                    f"e_{vertex + 1}: mesh {tuple(source.dimension_vector)}"
                    f" => {tuple(target.dimension_vector)} contains {inside}"
                    " crossing arrows"
                )

        # The count the lemma actually needs is untouched.
        assert len(crossing) == opposite_meshes, (
            f"e_{vertex + 1}: z = {len(crossing)} crossing arrows but "
            f"{opposite_meshes} opposite-side meshes; the bijection fails"
        )

    assert witnesses > 0, "no mesh with two crossing arrows found"
    print(
        f"{witnesses} meshes with more than one crossing arrow;"
        " the bijection count z survives at every idempotent"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
