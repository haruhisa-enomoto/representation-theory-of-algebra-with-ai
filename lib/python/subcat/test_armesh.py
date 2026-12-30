"""Unit test for chain_strata on a synthetic mesh: hereditary A3 line
(knitting order P3=0, P2=1, P1=2, S2=3, I2=4, I1=5), hand-checked in
bh-campaign note 2026-07-12-1910 sec. 4."""
from subcat.armesh import chain_strata


def test_a3_line_strata():
    mesh = {
        "n": 6,
        "lens": {0: 1, 1: 2, 2: 3, 3: 1, 4: 2, 5: 1},
        "proj": {0: True, 1: True, 2: True, 3: False, 4: False, 5: False},
        "inj": {0: False, 1: False, 2: True, 4: False, 3: False, 5: True},
        "tau": {3: 0, 4: 1, 5: 3},
        "mid": {3: [1], 4: [2, 3], 5: [4]},
        "radp": {0: [], 1: [0], 2: [1]},
    }
    s = chain_strata(mesh)
    assert [len(s[k]) for k in ("bad", "pp", "int_epi", "int_mono")] == \
        [1, 0, 1, 0]
    assert s["bad"] == [(1, 0, 1)]          # (P2, P3, P2): tau S2 = P3
    assert s["int_epi"] == [(2, 1, 3)]      # (P1, P2, S2)
    assert sorted(s["d_y"].values()) == [0, 1, 1]
    assert sorted(s["d_P"].values()) == [0, 1, 1]
