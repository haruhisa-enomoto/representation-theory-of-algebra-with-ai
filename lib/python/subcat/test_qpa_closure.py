"""GAP-free tests for subcat.qpa_closure on hand-built hom data.

Model: A2 quiver 1 -> 2 over GF(p).  ind = {S1 (idx 0), S2 (idx 1),
P1 = [1,2] (idx 2)}, dims (1, 1, 2).  Nonzero homs (right modules):
  id maps on each; P1 ->> S1 (top), S2 >-> P1 (socle).
Expected: L_Q = {∅, {S1}, {S2}, {S1,S2}, {S1,P1}, all} (6 = |W(A2)|),
profile [1,2,2,1] on both sides.
"""
from __future__ import annotations

from subcat.qpa_closure import (Basis, closure_families, horn_profiles,
                                minimal_masks)


def a2_img():
    img = {}
    # hom m -> z rows: for each hom, dims[m] rows of width dims[z]
    img[(0, 0)] = [(1,)]                     # id S1
    img[(1, 1)] = [(1,)]                     # id S2
    img[(2, 2)] = [(1, 0), (0, 1)]           # id P1
    img[(2, 0)] = [(1,), (0,)]               # P1 ->> S1
    img[(1, 2)] = [(0, 1)]                   # S2 >-> P1
    return img, [1, 1, 2]


def test_closure_families_a2():
    img, dims = a2_img()
    LQ, LS = closure_families(3, dims, img)
    assert len(LQ) == 6 and len(LS) == 6
    # S1 = quotient of P1: any Q-closed set containing P1 contains S1
    assert all(0 in C for C in LQ if 2 in C)
    # S2 = submodule of P1: any S-closed set containing P1 contains S2
    assert all(1 in C for C in LS if 2 in C)
    prof = [0] * 4
    for C in LQ:
        prof[len(C)] += 1
    assert prof == [1, 2, 2, 1]


def test_horn_profiles_match_gf2_and_gf3():
    img, dims = a2_img()
    for p in (2, 3):
        pq, ps = horn_profiles(p, img, dims)
        assert pq == [1, 2, 2, 1] == ps, (p, pq, ps)


def test_basis_gf3():
    b = Basis(3, 3)
    assert b.add([1, 2, 0])
    assert b.add([0, 1, 1])
    assert not b.add([1, 0, 1])  # = row1 - 2*row2 mod 3 -> dependent
    assert b.rank() == 2


def test_minimal_masks():
    # width 2; contributor 0 gives e1, contributor 1 gives e2,
    # contributor 2 gives both
    contribs = [(0, [(1, 0)]), (1, [(0, 1)]), (2, [(1, 0), (0, 1)])]
    masks = sorted(minimal_masks(2, 2, contribs))
    assert masks == [0b011, 0b100]
