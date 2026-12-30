"""Tests for subcat.sperner: two independent d_k algorithms + brute force.

Run: uv run pytest lib/python/subcat/test_sperner.py -q
"""

import random

from subcat.sperner import (
    cover_reduction,
    dk_bruteforce,
    dk_flow,
    dk_product_matching,
    ranks_and_whitney,
    strict_closure_bitsets,
    strongly_sperner_report,
    symmetric_linkage_cut_certificate,
    verify_k_family,
)


def chain_covers(n):
    return [(i, i + 1) for i in range(n - 1)]


def boolean_covers(nbits):
    cov = []
    for m in range(1 << nbits):
        for i in range(nbits):
            if not (m >> i) & 1:
                cov.append((m, m | (1 << i)))
    return cov


def test_chain():
    n = 5
    for k in range(1, 7):
        assert dk_flow(n, chain_covers(n), k) == min(k, n)
    rep = strongly_sperner_report(n, chain_covers(n))
    assert rep["strongly_sperner"] and rep["whitney"] == [1] * 5


def test_boolean_b3_b4():
    for nbits, whitney in [(3, [1, 3, 3, 1]), (4, [1, 4, 6, 4, 1])]:
        n = 1 << nbits
        rep = strongly_sperner_report(n, boolean_covers(nbits))
        assert rep["graded"] and rep["whitney"] == whitney
        assert rep["strongly_sperner"]
        srt = sorted(whitney, reverse=True)
        for row in rep["rows"]:
            # Boolean lattices have SCDs: d_k equals the bound exactly
            assert row["d_k"] == sum(srt[: row["k"]])


def test_antichain():
    assert dk_flow(6, [], 1) == 6
    assert dk_product_matching(6, [], 1)[0] == 6


def test_engineered_failure():
    # x1..x4 < y1; x5 < y1..y5 is NOT what we build; instead:
    # elements 0..4 = x1..x5 (rank 0), 5..9 = y1..y5 (rank 1)
    # covers: xi < y1 for i in 1..4, and x5 < yj for all j
    covers = [(i, 5) for i in range(4)] + [(4, 5 + j) for j in range(5)]
    rank, whitney, graded = ranks_and_whitney(10, covers)
    assert graded and whitney == [5, 5]
    rep = strongly_sperner_report(10, covers)
    assert not rep["strongly_sperner"]
    f = rep["failures"][0]
    assert f["k"] == 1 and f["d_k"] == 8 and f["bound"] == 5
    assert verify_k_family(10, covers, f["family"]) == 8
    # d_2 = 10: two antichains cover everything (height 2)
    assert dk_flow(10, covers, 2) == 10


def test_symmetric_linkage_cut_certificate():
    # The rank-symmetric (1,3,4,3,1) lattice from the wide-Sperner
    # adjacent-matching obstruction.  Removing a and w cuts every path from
    # rank 1 to rank 3; the eight remaining active vertices form two
    # antichains, one above the seven-element 2-Sperner bound.
    covers = [
        (0, 1), (0, 2), (0, 3),
        (1, 4), (1, 5), (2, 6), (3, 7),
        (5, 8), (4, 9), (6, 10), (7, 10),
        (8, 11), (9, 11), (10, 11),
    ]
    cert = symmetric_linkage_cut_certificate(12, covers, i=1, cut=[1, 10])
    assert cert["k"] == 2
    assert cert["cut_size"] == 2 and cert["endpoint_size"] == 3
    assert cert["family_size"] == 8 and cert["bound"] == 7
    assert cert["excess"] == 1 and cert["is_counterexample"]
    assert verify_k_family(12, covers, cert["family"]) == 8


def test_dual_chain_certificate():
    nbits = 3
    n = 1 << nbits
    covers = boolean_covers(nbits)
    below = strict_closure_bitsets(n, covers)
    for k in (1, 2):
        dk, chains = dk_flow(n, covers, k, return_chains=True)
        # disjointness
        seen = set()
        excess = 0
        for c in chains:
            for v in c:
                assert v not in seen
                seen.add(v)
            # chain check: consecutive strictly comparable
            for a, b in zip(c, c[1:]):
                assert (below[b] >> a) & 1
            excess += max(len(c) - k, 0)
        assert dk == n - excess


def test_cross_algorithms_random():
    rng = random.Random(20260711)
    for trial in range(40):
        n = rng.randint(1, 9)
        rels = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.3:
                    rels.append((i, j))
        for k in (1, 2, 3):
            a = dk_flow(n, rels, k)
            b, fam = dk_product_matching(n, rels, k)
            c = dk_bruteforce(n, rels, k)
            assert a == b == c, (n, rels, k, a, b, c)
            assert verify_k_family(n, rels, fam) == b


def test_cover_reduction_strips_transitive():
    # 0<1<2 plus the transitive edge (0,2)
    covs = cover_reduction(3, [(0, 1), (1, 2), (0, 2)])
    assert covs == [(0, 1), (1, 2)]
    rank, whitney, graded = ranks_and_whitney(3, [(0, 1), (1, 2), (0, 2)])
    assert graded and whitney == [1, 1, 1]
