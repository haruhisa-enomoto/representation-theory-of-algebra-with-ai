"""Tests for exact finite-word Coxeter sorting utilities."""

import pytest

from subcat.coxeter_sorting import (
    right_angled_generators,
    rooted_circuits,
    sorted_supports,
    transport_supports,
)


def test_right_angled_repeated_letter_circuit():
    generators = right_angled_generators(3, {(0, 1), (0, 2)})
    feasible = sorted_supports((0, 1, 2, 0), generators)
    assert (1 << 4) - 1 in feasible
    assert rooted_circuits(feasible, 4) == (((1 << 1) | (1 << 2), 3),)


def test_alternating_a4_sorting_language():
    # x,y,p,q,r,s,a,b = 0,...,7.
    word = (0, 1, 2, 3, 4, 1, 5, 0, 6, 7)
    generators = right_angled_generators(
        8,
        {(0, 2), (0, 3), (0, 4), (0, 5), (1, 3), (1, 4)},
    )
    feasible = sorted_supports(word, generators)
    expected = frozenset(
        support
        for support in range(1 << 10)
        if (not support >> 5 & 1 or support & ((1 << 3) | (1 << 4)))
        and (
            not support >> 7 & 1
            or support & ((1 << 2) | (1 << 3) | (1 << 4) | (1 << 6))
        )
    )
    assert feasible == expected
    assert len(feasible) == 880
    assert rooted_circuits(feasible, 10) == (
        ((1 << 3) | (1 << 4), 5),
        ((1 << 2) | (1 << 3) | (1 << 4) | (1 << 6), 7),
    )


def test_transport_validation():
    assert transport_supports({0, 1, 2, 3}, (1, 0)) == frozenset({0, 1, 2, 3})
    with pytest.raises(ValueError):
        transport_supports({0}, (0, 0))
