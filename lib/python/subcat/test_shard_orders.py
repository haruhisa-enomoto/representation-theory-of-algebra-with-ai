"""Tests for subcat.shard_orders: kappa-order construction of shard orders.

Cross-validates the owner's kappa-order description (Enomoto 2201.00595)
against the label-based core-label-set construction, and checks Whitney
vectors against W-Eulerian numbers / recorded thread data.
"""

from subcat.shard_orders import (
    clo_relations_via_labels,
    extended_kappa,
    kappa_order_relations,
    shard_poset,
    weak_order,
)
from subcat.sperner import ranks_and_whitney, strongly_sperner_report


def _whitney_from_rankvec(rank):
    w = [0] * (max(rank) + 1)
    for r in rank:
        w[r] += 1
    return w


def test_group_sizes_and_whitney():
    expected = {
        "A2": (6, [1, 4, 1]),
        "A3": (24, [1, 11, 11, 1]),
        "B3": (48, [1, 23, 23, 1]),
        "D4": (192, [1, 44, 102, 44, 1]),
    }
    for g, (size, whit) in expected.items():
        P = shard_poset(g)
        assert P["m"] == size, (g, P["m"])
        assert _whitney_from_rankvec(P["rank"]) == whit, g


def test_kappa_equals_label_clo():
    # Enomoto 2201.00595: for finite Coxeter weak order the kappa order
    # coincides with the core label order. Verify on A2, A3, B3, D4.
    for g in ("A2", "A3", "B3", "D4"):
        W = weak_order(g)
        k_rels = set(kappa_order_relations(W))
        c_rels = set(clo_relations_via_labels(W))
        assert k_rels == c_rels, (g, len(k_rels), len(c_rels))


def test_shard_poset_graded_matches_cjr_rank():
    for g in ("A2", "A3", "B3"):
        P = shard_poset(g)
        rank, whitney, graded = ranks_and_whitney(P["m"], P["relations"])
        assert graded, g
        assert rank == P["rank"], g


def test_bitset_covers_match_reference():
    # kappa_order_covers (bitset route, built for H4 scale) must reproduce
    # the cover reduction of the full relation list; D4 count 694 also
    # matches the archived pre-reset value (data/wide_d4_shard_nmp.json).
    from subcat.shard_orders import kappa_order_covers
    from subcat.sperner import cover_reduction

    expected_counts = {"A3": 56, "B3": 126, "D4": 694}
    for g, cnt in expected_counts.items():
        W = weak_order(g)
        exk = extended_kappa(W)
        covs_ref = set(cover_reduction(W["m"], kappa_order_relations(W, exk)))
        covs_new, _ = kappa_order_covers(W, exk)
        assert set(covs_new) == covs_ref, g
        assert len(covs_ref) == cnt, (g, len(covs_ref))


def test_psi_a3_strongly_sperner():
    # Psi(S4) (= thread's Psi(A3)): SBD known (skeleton + 8 B1, gamma=(1,8)),
    # so d_k must equal cumulative sorted Whitney sums (11, 22, 23, 24).
    P = shard_poset("A3")
    rep = strongly_sperner_report(P["m"], P["relations"])
    assert rep["whitney"] == [1, 11, 11, 1]
    assert rep["strongly_sperner"]
    assert [r["d_k"] for r in rep["rows"]] == [11, 22, 23, 24]
