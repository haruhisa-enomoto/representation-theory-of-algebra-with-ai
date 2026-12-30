"""Tests for subcat.repcensus: generic census engine + BGP reflection
generation, calibrated against ORT, thinreps, and the image-closed census."""

from subcat.repcensus import RepAlgebra, cyclic_nakayama_general, d4, dynkin_indecs
from subcat.thinreps import ThinAlgebra, line_algebra


def test_d4_ort_and_li():
    A = d4("D4_III", "III")
    LQ, LS, LI = A.scan()
    assert len(LQ) == 192 and len(LS) == 192  # |W(D4)|, ORT
    assert len(LI) == 2816
    B = d4("D4_IIO", "IIO")
    _, _, LIB = B.scan()
    assert len(LIB) == 2128


def test_reflection_generation_matches_handcoded_d4():
    arrows = [(1, 0), (2, 0), (0, 3)]
    inds = dynkin_indecs(arrows, 4, 12)
    A = RepAlgebra("D4r", arrows, inds)
    LQ, _, LI = A.scan()
    assert len(LQ) == 192 and len(LI) == 2128


def test_reflection_generation_type_a_matches_thin():
    # A3 zigzag via reflections vs thin engine
    arrows = [(0, 1), (2, 1)]
    inds = dynkin_indecs(arrows, 3, 6)
    A = RepAlgebra("A3r", arrows, inds)
    LQ, LS, LI = A.scan()
    T = ThinAlgebra(line_algebra("A3_RL", "RL"))
    assert (len(LQ), len(LS), len(LI)) == (
        len(T.enumerate_LQ()), len(T.enumerate_LS()), len(T.enumerate_LI()))


def test_nonthin_cyclic_theorem_r():
    A = cyclic_nakayama_general("c2_3", 2, 3)
    LQ, LS, LI = A.scan()
    assert len(LQ) == 16 == len(LS)  # (k+1)^n, Theorem R
    assert A.rank_poly(LQ) == [1, 2, 3, 4, 3, 2, 1]  # ([4]_q)^2
    assert len(LI) == 28


def test_thin_cyclic_agrees_with_thinreps():
    from subcat.thinreps import cyclic_nakayama
    A = cyclic_nakayama_general("c3_2", 3, 2)
    _, _, LI = A.scan()
    T = ThinAlgebra(cyclic_nakayama("c3_2t", 3, 2))
    assert len(LI) == len(T.enumerate_LI()) == 45
