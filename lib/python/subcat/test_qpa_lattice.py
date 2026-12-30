"""Tests for the QPA-backed closure lattices."""

import qpa
import pytest

from subcat.qpa_lattice import (
    Closure,
    enumerate_ind,
    enumerate_ind_by_knitting,
    hom_matrix,
    intersect_spans,
    profile,
    rref,
    spans_everything,
)

P = 3


def truncated(vertices, arrows, loewy):
    quiver = qpa.Quiver(vertices, arrows)
    return qpa.QuotientAlgebra.truncated(qpa.Field.prime(P), quiver, loewy)


def peak_a3():
    """1 -> 2 <- 3, hereditary."""
    return truncated(["v1", "v2", "v3"],
                     [("v1", "v2", "a"), ("v3", "v2", "b")], 2)


def test_rref_and_span():
    assert rref([[1, 2], [2, 4]], 2, P) == [[1, 2]]
    assert rref([[0, 0]], 2, P) == []
    assert spans_everything([[1, 0], [0, 1]], 2, P)
    assert not spans_everything([[1, 1], [2, 2]], 2, P)


def test_intersect_spans():
    # <(1,0,0),(0,1,0)> cap <(0,1,0),(0,0,1)> = <(0,1,0)>
    a = [[1, 0, 0], [0, 1, 0]]
    b = [[0, 1, 0], [0, 0, 1]]
    assert rref(intersect_spans(a, b, 3, P), 3, P) == [[0, 1, 0]]
    assert intersect_spans([[1, 0]], [[0, 1]], 2, P) == []
    assert intersect_spans([], [[0, 1]], 2, P) == []


def test_peak_a3_collective_generation_fixture():
    """The recorded regression: 24 states, not the 26 of the wrong criterion.

    `M[1,2] + M[2,3] ->> M[1,3]` is a quotient of a direct sum but of neither
    summand alone, so testing single-module quotients overcounts.
    """
    inds, stabilized = enumerate_ind(peak_a3(), 4)
    assert stabilized
    assert len(inds) == 6
    closure = Closure(inds, P)
    lq, ls = closure.families()
    assert len(lq) == 24
    assert len(ls) == 24

    def naive_closed(subset):
        return not any(
            xi not in subset
            and any(closure.in_fac(frozenset([yi]), xi) for yi in subset)
            for xi in range(closure.n))

    naive = sum(1 for c in closure.all_subsets() if naive_closed(frozenset(c)))
    assert naive == 26


def test_nakayama_self_injective_profiles():
    """`Lambda(2,3)`: cyclic quiver on two vertices, `rad^3 = 0`."""
    algebra = truncated(["v0", "v1"],
                        [("v0", "v1", "a0"), ("v1", "v0", "a1")], 3)
    inds, stabilized = enumerate_ind(algebra, 3)
    assert stabilized
    assert len(inds) == 6
    lq, ls = Closure(inds, P).families()
    assert profile(lq) == [1, 2, 3, 4, 3, 2, 1]
    assert profile(ls) == profile(lq)


def test_hom_matrix_is_unitriangular_for_a_directed_algebra():
    """`k(1 -> 2)`: Hom dims are 1 on the diagonal and the order is acyclic."""
    algebra = truncated(["v1", "v2"], [("v1", "v2", "a")], 2)
    inds, _ = enumerate_ind(algebra, 3)
    assert len(inds) == 3
    H = hom_matrix(inds)
    assert all(H[i][i] == 1 for i in range(3))
    strict = {(i, j) for i in range(3) for j in range(3) if i != j and H[i][j]}
    assert not any((j, i) in strict for (i, j) in strict), "must be directed"


def test_empty_family_is_closed_on_both_sides():
    inds, _ = enumerate_ind(peak_a3(), 4)
    closure = Closure(inds, P)
    assert closure.is_quotient_closed(frozenset())
    assert closure.is_sub_closed(frozenset())
    everything = frozenset(range(closure.n))
    assert closure.is_quotient_closed(everything)
    assert closure.is_sub_closed(everything)


# Only algebras where the brute-force reference is itself cheap.  The reference
# calls `all_indec_modules_of_length_at_most` twice (at `bound` and `bound + 1`)
# and that is exponential in the bound -- which is exactly why knitting exists.
# Larger agreement checks belong in a benchmark, not the test suite.
KNITTING_CASES = [
    ("peak A3", ["v1", "v2", "v3"],
     [("v1", "v2", "a"), ("v3", "v2", "b")], 2, 3),
    ("A3 linear hereditary", ["v1", "v2", "v3"],
     [("v1", "v2", "a"), ("v2", "v3", "b")], 3, 3),
    ("Lambda(3,3)", [f"v{i}" for i in range(3)],
     [(f"v{i}", f"v{(i+1) % 3}", f"a{i}") for i in range(3)], 3, 3),
    ("3 vertices 4 arrows rad^2", ["v0", "v1", "v2"],
     [("v0", "v1", "a"), ("v0", "v2", "b"), ("v1", "v2", "c"),
      ("v2", "v0", "d")], 2, 4),
]


@pytest.mark.parametrize("case", KNITTING_CASES, ids=[c[0] for c in KNITTING_CASES])
def test_knitting_matches_brute_force_enumeration(case):
    """Knitting must find exactly the indecomposables, and nothing else."""
    _, vertices, arrows, loewy, bound = case
    algebra = truncated(vertices, arrows, loewy)
    brute, stabilized = enumerate_ind(algebra, bound)
    assert stabilized
    knitted, complete = enumerate_ind_by_knitting(algebra)
    assert complete
    assert len(knitted) == len(brute)
    assert all(any(k.isomorphic_to(b) for k in knitted) for b in brute)
    assert all(any(b.isomorphic_to(k) for b in brute) for k in knitted)


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__]))


