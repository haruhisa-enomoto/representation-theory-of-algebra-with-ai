from fractions import Fraction
import random

from subcat.mesh_reciprocity import (
    complementary_basis_profile,
    determinant_bareiss,
    inverse_exact,
    knit_valued_translation_quiver,
    ladder_profile,
    numerical_closure_polynomials,
    unvalued_mesh_matrix,
    validate_valued_translation_quiver,
)


def test_exact_matrix_helpers():
    matrix = [[1, -1], [0, 1]]
    assert determinant_bareiss(matrix) == 1
    assert inverse_exact(matrix) == [
        [Fraction(1), Fraction(1)],
        [Fraction(0), Fraction(1)],
    ]
    assert inverse_exact([[1, 1], [1, 1]]) is None


def test_numerical_and_complementary_forms_agree():
    matrix = [[1, -1], [0, 1]]
    hom = inverse_exact(matrix)
    q_profile, s_profile = numerical_closure_polynomials(hom)
    direct_q, q_singular = complementary_basis_profile(matrix)
    direct_s, s_singular = complementary_basis_profile(
        [list(row) for row in zip(*matrix)]
    )
    assert q_singular == s_singular == 0
    assert q_profile == direct_q
    assert s_profile == direct_s


def test_legacy_mesh_matrix_counts_multiplicity():
    tq = {"n": 2, "arrows": [(0, 1), (0, 1)], "tau": {1: 0}}
    assert unvalued_mesh_matrix(tq) == [[1, -1], [0, 1]]


def test_periodic_a2_profile_is_transpose_invariant():
    matrix = [[2, -1], [-1, 2]]
    assert determinant_bareiss(matrix) == 3
    profile, singular = complementary_basis_profile(matrix)
    assert singular == 0
    assert profile == [1, 2, 1]


def test_valued_translation_validation_and_ladder_reversal():
    tq = {
        "n": 3,
        "vertex_weights": [1, 2, 1],
        "valued_arrows": [(0, 1, 1, 2), (1, 2, 2, 1)],
        "tau": {2: 0},
    }
    assert validate_valued_translation_quiver(tq) == (True, "ok")
    forward, forward_nonterm = ladder_profile(tq)
    backward, backward_nonterm = ladder_profile(tq, reverse=True)
    assert forward_nonterm == backward_nonterm == 0
    assert forward == backward


def test_fixed_seed_knitter_preserves_valued_incidence():
    rng = random.Random(20260717)
    for _ in range(20):
        tq = knit_valued_translation_quiver(rng, 8)
        assert validate_valued_translation_quiver(tq) == (True, "ok")
