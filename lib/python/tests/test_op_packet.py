from subcat.op_packet import (
    TranslationQuiver,
    e1_matrix,
    e1_terms,
    packet_formula_rows,
)


def folded_short_mesh():
    # Chain occurrence word [A,B,C,A,D,C].  It satisfies the mesh axiom but
    # has no positive additive length; it is the smallest warning that the
    # uncorrected half-self formula is not translation-quiver formalism.
    return {
        "n": 4,
        "proj": {0: False, 1: False, 2: False, 3: True},
        "inj": {0: False, 1: True, 2: False, 3: False},
        "tau": {0: 2, 1: 0, 2: 3},
        "mid": {0: [1, 3], 1: [2], 2: [0]},
        "radp": {3: [2]},
    }


def test_self_exit_correction_repairs_folded_short_mesh():
    tq = TranslationQuiver.from_mesh(folded_short_mesh())
    rows = packet_formula_rows(tq)
    assert len(rows) == 1
    row = rows[0]
    assert row["word"] == [0, 1, 2, 0, 3, 2]
    assert (row["q_packet"], row["s_packet"]) == (0, 0)
    assert row["self_crossings"] == 2
    assert row["old_formula_rhs"] == 1
    assert (row["q_self_exits"], row["s_self_exits"]) == (0, 0)
    assert (row["q_corrected_rhs"], row["s_corrected_rhs"]) == (0, 0)


def test_ordered_e1_matrix_agrees_on_folded_short_mesh():
    tq = TranslationQuiver.from_mesh(folded_short_mesh())
    q_matrix = e1_matrix(e1_terms(tq))
    s_matrix = e1_matrix(e1_terms(tq.dual(), original=tq, side="S"))
    assert q_matrix == s_matrix


if __name__ == "__main__":
    test_self_exit_correction_repairs_folded_short_mesh()
    test_ordered_e1_matrix_agrees_on_folded_short_mesh()
    print("op_packet tests OK")
