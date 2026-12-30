"""Fixture tests for search.py against hand-verified and literature values.

1. A_5 quiver 1->2->3->4->5 (arrows a,b,c,d), I = (ab, cd):
   pd S_1 = 2 with Ext^2(S_1,S_3) = 1; pd S_3 = 2 with Ext^2(S_3,S_5) = 1;
   finite global dimension; no chain of length 2 (adjacent relations do not
   overlap in an arrow).
2. Green--Zacharia example (CLMS arXiv:2509.05135v2 lines 1179-1188):
   arrows a: x->y, b: y->x, I = (aba).  Ext^*(S_x,S_y) infinite; all other
   pairs finite; algebra admissible (dim 7); infinite + and co+ hold with
   witness pair (x, y) in both orientations (paths a and b).
3. Two disjoint relations on a 3-cycle with a chord... (cross-checks of
   Peirce and admissibility edge cases).
"""

from search import (
    MonomialAlgebra,
    Quiver,
    analyze,
    ext_dims,
    ext_infinite_targets,
    is_admissible,
    peirce_nonzero,
)


def test_a5():
    # vertices 0..4, arrows: 0:a(0->1) 1:b(1->2) 2:c(2->3) 3:d(3->4)
    Q = Quiver(5, ((0, 1), (1, 2), (2, 3), (3, 4)))
    alg = MonomialAlgebra(Q, ((0, 1), (2, 3)))  # ab, cd
    assert alg.check_valid() is None
    assert is_admissible(alg)
    v = analyze(alg)
    assert not v.gldim_infinite, "A_5/(ab,cd) has finite gldim"
    d0 = ext_dims(alg, 0, 6)
    assert d0[2] == {2: 1}, f"Ext^2(S_0,-) wrong: {d0[2]}"
    assert d0[3] == {}, f"no 3-chain from 0 expected: {d0[3]}"
    d2 = ext_dims(alg, 2, 6)
    assert d2[2] == {4: 1}, f"Ext^2(S_2,-) wrong: {d2[2]}"
    print("A_5 fixture ok")


def test_green_zacharia():
    # vertices: 0 = x, 1 = y; arrows 0:a(0->1), 1:b(1->0); relation aba
    Q = Quiver(2, ((0, 1), (1, 0)))
    alg = MonomialAlgebra(Q, ((0, 1, 0),))
    assert alg.check_valid() is None
    assert is_admissible(alg), "kQ/(aba) is finite dimensional"
    p = peirce_nonzero(alg)
    assert p[0][1] and p[1][0] and p[0][0] and p[1][1]
    t0 = ext_infinite_targets(alg, 0)
    t1 = ext_infinite_targets(alg, 1)
    assert t0 == {1}, f"Ext-infinite targets from x: {t0}"
    assert t1 == set(), f"S_y has pd <= 1: {t1}"
    d = ext_dims(alg, 0, 12)
    for n in range(2, 13):
        assert d[n] == {1: 1}, f"dim Ext^{n}(S_x,S_y)=1 expected, got {d[n]}"
    v = analyze(alg)
    assert v.gldim_infinite
    assert v.coplus_infinite and v.coplus_witness == (0, 1)
    assert v.plus_infinite and v.plus_witness == (0, 1)
    assert not v.tauHC_counterexample and not v.tauHan_counterexample
    print("Green-Zacharia fixture ok")


def test_two_loops_style_cycle():
    # 3-cycle quiver 0->1->2->0 with all length-2 relations: radical square
    # zero with an oriented cycle: every simple has pd infinite, and every
    # diagonal pair is Ext-infinite with period 3 endpoints.
    Q = Quiver(3, ((0, 1), (1, 2), (2, 0)))
    rels = ((0, 1), (1, 2), (2, 0))
    alg = MonomialAlgebra(Q, rels)
    assert alg.check_valid() is None
    assert is_admissible(alg)
    v = analyze(alg)
    assert v.gldim_infinite
    # rad^2 = 0 on a cycle: Ext^n(S_i, S_{i+n mod 3}) = 1: every vertex is an
    # Ext-infinite target of every start (n runs through all residues)
    for x in range(3):
        assert ext_infinite_targets(alg, x) == {0, 1, 2}
    assert v.coplus_infinite and v.plus_infinite
    print("3-cycle rad^2=0 fixture ok")


if __name__ == "__main__":
    test_a5()
    test_green_zacharia()
    test_two_loops_style_cycle()
    print("all fixtures ok")
