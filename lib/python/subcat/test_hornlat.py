"""Unit tests for hornlat lattice invariants on hand-built lattices.

Note: has_left_modular_maximal_chain implements the McNamara-Thomas
supersolvability criterion, valid for GRADED lattices (L_Q is always
graded by size). N5 (ungraded) famously HAS a left-modular maximal
chain — kept here as a documentation test of the subtlety."""
from subcat.hornlat import left_modular_elements, has_left_modular_maximal_chain


def test_boolean_2():
    fam = [0b00, 0b01, 0b10, 0b11]
    assert left_modular_elements(fam) == [0, 1, 2, 3]
    assert has_left_modular_maximal_chain(fam)


def test_pentagon_has_lm_chain():
    # N5: 0 < a < ab < 1 with c incomparable; the long chain is LM
    fam = [0b000, 0b001, 0b011, 0b100, 0b111]
    lm = left_modular_elements(fam)
    assert 3 not in lm                    # c is not left-modular
    assert {0, 1, 2, 4} <= set(lm)        # the long chain is
    assert has_left_modular_maximal_chain(fam)
