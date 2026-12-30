"""Tests for the Horn/Rust fast path, pinned against the brute-force lattice."""

import qpa
import pytest

from subcat.qpa_horn import (
    RUST_PROFILE_BIN,
    closed_family_from_rules,
    fac_horn_rules,
    profile_from_rules,
    profiles,
    sub_horn_rules,
)
from subcat.qpa_lattice import Closure, enumerate_ind, profile

P = 3


def truncated(vertices, arrows, loewy):
    quiver = qpa.Quiver(vertices, arrows)
    return qpa.QuotientAlgebra.truncated(qpa.Field.prime(P), quiver, loewy)


CASES = [
    ("peak A3", ["v1", "v2", "v3"],
     [("v1", "v2", "a"), ("v3", "v2", "b")], 2, 4),
    ("A3 linear hereditary", ["v1", "v2", "v3"],
     [("v1", "v2", "a"), ("v2", "v3", "b")], 3, 4),
    ("A3 linear rad^2", ["v1", "v2", "v3"],
     [("v1", "v2", "a"), ("v2", "v3", "b")], 2, 4),
    ("Lambda(2,3)", ["v0", "v1"],
     [("v0", "v1", "a"), ("v1", "v0", "b")], 3, 3),
    ("Lambda(3,2)", ["v0", "v1", "v2"],
     [("v0", "v1", "a"), ("v1", "v2", "b"), ("v2", "v0", "c")], 2, 2),
    ("2-cycle + pendant", ["v0", "v1", "p"],
     [("v0", "v1", "a"), ("v1", "v0", "b"), ("p", "v0", "c")], 2, 4),
]


def build(case):
    _, vertices, arrows, loewy, bound = case
    inds, stabilized = enumerate_ind(truncated(vertices, arrows, loewy), bound)
    assert stabilized
    return Closure(inds, P)


@pytest.mark.parametrize("case", CASES, ids=[c[0] for c in CASES])
def test_horn_family_matches_brute_force(case):
    closure = build(case)
    lq, ls = closure.families()
    brute_q = {sum(1 << i for i in C) for C in lq}
    brute_s = {sum(1 << i for i in C) for C in ls}
    assert closed_family_from_rules(closure.n, fac_horn_rules(closure)) == brute_q
    assert closed_family_from_rules(closure.n, sub_horn_rules(closure)) == brute_s


@pytest.mark.parametrize("case", CASES, ids=[c[0] for c in CASES])
def test_python_and_rust_profiles_agree_with_brute_force(case):
    closure = build(case)
    lq, ls = closure.families()
    expected_q, expected_s = profile(lq), profile(ls)

    rules_q, rules_s = fac_horn_rules(closure), sub_horn_rules(closure)
    assert profile_from_rules(closure.n, rules_q, algo="shannon") == expected_q
    assert profile_from_rules(closure.n, rules_s, algo="shannon") == expected_s
    assert profile_from_rules(closure.n, rules_q, force_python=True) == expected_q
    assert profile_from_rules(closure.n, rules_s, force_python=True) == expected_s

    if RUST_PROFILE_BIN.exists():
        got_q, got_s = profiles(closure)
        assert got_q == expected_q
        assert got_s == expected_s


def test_peak_a3_fixture():
    """The recorded regression: 24, not the 26 of the single-module criterion."""
    closure = build(CASES[0])
    assert closure.n == 6
    q, s = profiles(closure) if RUST_PROFILE_BIN.exists() else (
        profile_from_rules(closure.n, fac_horn_rules(closure), force_python=True),
        profile_from_rules(closure.n, sub_horn_rules(closure), force_python=True))
    assert sum(q) == 24
    assert sum(s) == 24
    # the collective-generation rule is present: some premise has two sources
    assert any(premise.bit_count() >= 2
               for premises in fac_horn_rules(closure) for premise in premises)


def test_premises_never_contain_their_target():
    closure = build(CASES[1])
    for target, premises in enumerate(fac_horn_rules(closure)):
        assert all(not premise >> target & 1 for premise in premises)
    for target, premises in enumerate(sub_horn_rules(closure)):
        assert all(not premise >> target & 1 for premise in premises)


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__]))
