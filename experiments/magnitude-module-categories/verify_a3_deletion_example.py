#!/usr/bin/env python3
"""Verify every number asserted by the worked example in the magnitude paper.

The manuscript `paper/magnitude-conjecture/main.tex` carries one example
through Sections 3 and 4: `A = kQ` for the linear quiver

    1 --a--> 2 --b--> 3

with no relations, `e = e_2`, `E = S_2`, and `B = A/Ae_2A`.  The example
asserts the counts `N(A)`, `n(A)`, `m(A)`, `a(A)`, `sigma(A)`, the drawn
Auslander-Reiten quiver with its translation, the objects of
the factor category `Q` with their multiplicities `d_X`, the extreme objects
`P` and `I`, the tau-projective objects of `Q`, the counts entering
`eps(Q)`, and that the index poset `T` is a two-element antichain.

This script recomputes all of them with QPA and asserts each one, so that a
later edit to the example cannot silently disagree with the algebra.  Run from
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


def summands(module) -> list:
    if module.is_zero:
        return []
    return [s for s in module.decompose() if not s.is_zero]


def main() -> int:
    field = qpa.Field.prime(5)
    quiver = qpa.Quiver(["v1", "v2", "v3"], [("v1", "v2", "a"), ("v2", "v3", "b")])
    algebra = qpa.PathAlgebra(field, quiver)

    result = knit_indecomposables(algebra)
    assert result.exhausted, "AR knitting did not terminate; no completeness certificate"
    modules = list(result.modules)

    assert len(modules) == 6, f"N(A) = {len(modules)}, expected 6"
    assert sorted(dim_vector(m) for m in modules) == [
        (0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 0, 0), (1, 1, 0), (1, 1, 1)
    ]

    projectives = [m for m in modules if m.is_projective]
    nonprojectives = [m for m in modules if not m.is_projective]
    assert len(projectives) == 3, f"n(A) = {len(projectives)}, expected 3"
    assert len(nonprojectives) == 3, f"m(A) = {len(nonprojectives)}, expected 3"

    # Arrow occurrences of the AR quiver: the indecomposable middle summands of
    # every mesh, plus the arrows into projectives.  The latter carry no mesh
    # and are the indecomposable summands of the radicals of the projectives.
    arrows = 0
    for module in nonprojectives:
        _, epi = module.almost_split_sequence()
        arrows += len(summands(epi.source))
    entering_projectives = sum(
        len(summands(p.radical())) for p in algebra.indecomposable_projectives()
    )
    arrows += entering_projectives
    assert entering_projectives == 2, f"{entering_projectives} arrows enter a projective, expected 2"
    assert arrows == 6, f"a(A) = {arrows}, expected 6"

    surplus = 2 * len(nonprojectives) - arrows
    assert surplus == 0, f"sigma(A) = {surplus}, expected 0"

    # The diagram drawn in the example: the six arrows and the translation.
    drawn_arrows = {
        ((0, 0, 1), (0, 1, 1)),
        ((0, 1, 1), (1, 1, 1)),
        ((0, 1, 1), (0, 1, 0)),
        ((1, 1, 1), (1, 1, 0)),
        ((0, 1, 0), (1, 1, 0)),
        ((1, 1, 0), (1, 0, 0)),
    }
    computed_arrows = set()
    for module in nonprojectives:
        _, epi = module.almost_split_sequence()
        for s in summands(epi.source):
            computed_arrows.add((dim_vector(s), dim_vector(module)))
    for projective in algebra.indecomposable_projectives():
        for s in summands(projective.radical()):
            computed_arrows.add((dim_vector(s), dim_vector(projective)))
    assert computed_arrows == drawn_arrows, (
        f"the drawn Auslander-Reiten quiver disagrees: {computed_arrows ^ drawn_arrows}"
    )

    drawn_translation = {
        (0, 1, 0): (0, 0, 1),
        (1, 1, 0): (0, 1, 1),
        (1, 0, 0): (0, 1, 0),
    }
    computed_translation = {
        dim_vector(m): dim_vector(m.almost_split_sequence()[0].source)
        for m in nonprojectives
    }
    assert computed_translation == drawn_translation, (
        f"the drawn translation disagrees: {computed_translation}"
    )

    # H is the set of indecomposables having E = S_2 as a composition factor;
    # its complement is ind(mod B).
    calH = [m for m in modules if m.dimension_vector[1] > 0]
    calB = [m for m in modules if m.dimension_vector[1] == 0]
    assert sorted(dim_vector(m) for m in calH) == [
        (0, 1, 0), (0, 1, 1), (1, 1, 0), (1, 1, 1)
    ]
    assert len(calB) == 2, f"|ind(mod B)| = {len(calB)}, expected 2 (B semisimple of rank 2)"
    assert all(m.dimension_vector[1] == 1 for m in calH), "some d_X differs from 1"

    proj_at_E = algebra.indecomposable_projectives()[1]
    inj_at_E = algebra.indecomposable_injectives()[1]
    assert dim_vector(proj_at_E) == (0, 1, 1), f"P = {dim_vector(proj_at_E)}, expected (0,1,1)"
    assert dim_vector(inj_at_E) == (1, 1, 0), f"I = {dim_vector(inj_at_E)}, expected (1,1,0)"

    # An object of H is tau-projective in Q when it is projective in mod A or
    # its ambient translate leaves H.
    tau_projectives = []
    for module in calH:
        if module.is_projective:
            tau_projectives.append(module)
        elif module.almost_split_sequence()[0].source.dimension_vector[1] == 0:
            tau_projectives.append(module)
    assert sorted(dim_vector(m) for m in tau_projectives) == [
        (0, 1, 0), (0, 1, 1), (1, 1, 1)
    ]
    assert len(tau_projectives) == 3, "p = |tau-projectives of Q| should be 3"

    arrows_Q = 0
    meshes_Q = 0
    for module in nonprojectives:
        if module.dimension_vector[1] == 0:
            continue
        mono, epi = module.almost_split_sequence()
        arrows_Q += sum(1 for s in summands(epi.source) if s.dimension_vector[1] > 0)
        if mono.source.dimension_vector[1] > 0:
            meshes_Q += 1
    for projective in algebra.indecomposable_projectives():
        if projective.dimension_vector[1] == 0:
            continue
        arrows_Q += sum(
            1 for s in summands(projective.radical()) if s.dimension_vector[1] > 0
        )
    assert len(calH) == 4, f"v(Q) = {len(calH)}, expected 4"
    assert arrows_Q == 4, f"a(Q) = {arrows_Q}, expected 4"
    assert meshes_Q == 1, f"number of meshes of Q = {meshes_Q}, expected 1"
    excess = len(calH) - arrows_Q + meshes_Q - 1
    assert excess == 0, f"eps(Q) = {excess}, expected 0"

    # T indexes the tau-projective objects other than P, and is an antichain
    # exactly when no nonzero morphism runs between them.
    others = [m for m in tau_projectives if dim_vector(m) != dim_vector(proj_at_E)]
    assert len(others) == 2, f"|T| = {len(others)}, expected 2"
    for source in others:
        for target in others:
            if dim_vector(source) == dim_vector(target):
                continue
            assert not source.hom_basis_to(target), (
                f"Hom({dim_vector(source)}, {dim_vector(target)}) is nonzero; T is not an antichain"
            )

    # B is semisimple, so its AR quiver has no arrows and no meshes: c = r = 0.
    assert surplus == excess, (
        f"deletion identity failed: sigma(A) - sigma(B) = {surplus} but eps(Q) + c - r = {excess}"
    )

    print("all asserted numbers of the worked example verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
