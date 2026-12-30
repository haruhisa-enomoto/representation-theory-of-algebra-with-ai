"""Compare Boolean conditioning against direct truth-table enumeration."""
import random
from math import comb

import pytest
from subcat.horn_count import horn_rank_profile


def test_random_truth_tables():
    rng = random.Random(12)
    for n in range(10):
        for _ in range(25):
            rules = [[] for _ in range(n)]
            for __ in range(2 * n):
                rules[rng.randrange(n)].append(rng.randrange(1 << n))
            expected = [0] * (n + 1)
            for mask in range(1 << n):
                if all(mask >> t & 1 or all(p & ~mask for p in premises)
                       for t, premises in enumerate(rules)):
                    expected[mask.bit_count()] += 1
            assert horn_rank_profile(n, rules) == expected


def test_large_free_and_forced_components():
    rules = [[] for _ in range(80)]
    rules[0] = [0]
    rules[1] = [1]
    assert horn_rank_profile(80, rules) == [0, 0] + [comb(78, i) for i in range(79)]


def test_input_validation():
    for n, rules in [(-1, []), (2, [[]]), (1, [[2]]), (1, [[-1]])]:
        with pytest.raises(ValueError):
            horn_rank_profile(n, rules)
