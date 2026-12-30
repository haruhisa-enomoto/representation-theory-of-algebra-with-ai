"""Calibration tests for subcat.thinreps against stored census values.

Sources of expected values:
  * pretorsion-partner LEDGER row 9 (PT counts A2 17, A3 linear 155,
    A3 fork 163, A3 rad^2 91, A4 linear/one-flip/alternating
    2073/2297/2441; torsion 5/14/42) and row 18 (im phi 15/14/13 and
    52/46/43).
  * image-closed data/image-closed/li_small_census.json (|L_I| values:
    A3 linear 56, A3 sink 64, A4 linear 608, A4 sink3 784, A4 zigzag
    880, nakayama_lin_n3_r2 28, nakayama_lin_n4_r2 100, nakayama_cyc_n3_r2
    45).
  * ORT |L_Q(A_n hereditary)| = (n+1)!.
"""

from subcat.thinreps import (
    ThinAlgebra,
    cyclic_nakayama,
    line_algebra,
    orientation_classes,
)


def counts(word, max_run=None, name="t"):
    return ThinAlgebra(line_algebra(name, word, max_run=max_run)).pretorsion_count()


def test_hereditary_type_a_counts():
    expected = {
        "R": (17, 5, 5, 6),
        "RR": (155, 14, 15, 24),
        "RL": (163, 14, 14, 24),
        "RRR": (2073, 42, 52, 120),
        "RRL": (2297, 42, 46, 120),
        "RLR": (2441, 42, 43, 120),
    }
    for word, (pt, tors, imphi, lq) in expected.items():
        r = counts(word)
        assert (r["PT"], r["torsion"], r["im_phi"], r["LQ"]) == (pt, tors, imphi, lq), (
            word,
            r,
        )


def test_li_counts_match_image_closed_census():
    assert counts("RR")["middles"] == 56
    assert counts("RL")["middles"] == 64
    assert counts("RRR")["middles"] == 608
    assert counts("RRL")["middles"] == 784
    assert counts("RLR")["middles"] == 880


def test_nakayama_truncations():
    r = counts("RR", max_run=2)
    assert r["PT"] == 91 and r["middles"] == 28 and r["LQ"] == 18
    a4r2 = ThinAlgebra(line_algebra("n4r2", "RRR", max_run=2))
    assert len(a4r2.enumerate_LI()) == 100


def test_cyclic_nakayama():
    c32 = ThinAlgebra(cyclic_nakayama("c32", 3, 2))
    assert len(c32.enumerate_LI()) == 45
    # op-invariance sanity: the cyclic Nakayama is iso to its opposite
    # (reverse the cycle), so PT is intrinsically self-consistent here.
    r = c32.pretorsion_count()
    assert r["PT"] == len(c32.pretorsion_pairs(strict_reject=False))


def test_orientation_classes():
    # source and sink orientations are opposite, not isomorphic: 3 classes at n=3
    assert len(orientation_classes(3)) == 3
    assert len(orientation_classes(4)) == 4
    assert len(orientation_classes(5)) == 10


def test_strict_and_relaxed_agree_on_calibration_cases():
    for word, mr in [("RR", None), ("RL", None), ("RR", 2)]:
        A = ThinAlgebra(line_algebra("t", word, max_run=mr))
        assert len(A.pretorsion_pairs(strict_reject=True)) == len(
            A.pretorsion_pairs(strict_reject=False)
        )
