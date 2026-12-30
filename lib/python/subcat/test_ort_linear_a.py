"""Tests for ort_linear_a: dictionaries agree with the sorting-word ORT maps."""

from itertools import permutations

from subcat.ort_linear_a import (
    alpha_of_u,
    beta_of_w,
    ort_slots,
    sink_first_order,
    sorting_positions,
)


def interval_index(n):
    names = [(a, b) for a in range(1, n + 1) for b in range(a, n + 1)]
    return {ab: i for i, ab in enumerate(names)}, names


def test_beta_dictionary_matches_sorting_words():
    for n in (2, 3, 4):
        iidx, names = interval_index(n)
        order = sink_first_order(n, "R" * (n - 1))
        slots = ort_slots(n, order)
        allpos = set(slots)
        for w in permutations(range(1, n + 2)):
            support = allpos - sorting_positions(w, order)
            intervals = {slots[p] for p in support}
            beta = beta_of_w(w, n)
            predicted = {
                (a, b)
                for a in range(1, n + 1)
                for b in range(a, beta[a] + 1)
            }
            assert intervals == predicted, (n, w)


def test_alpha_dictionary_matches_sorting_words():
    for n in (2, 3, 4):
        iidx, names = interval_index(n)
        order = sink_first_order(n, "L" * (n - 1))
        slots = ort_slots(n, order)
        allpos = set(slots)
        for u in permutations(range(1, n + 2)):
            support = allpos - sorting_positions(u, order)
            intervals = {slots[p] for p in support}
            alpha = alpha_of_u(u, n)
            predicted = {
                (a, d)
                for d in range(1, n + 1)
                for a in range(alpha[d - 1], d + 1)
            }
            assert intervals == predicted, (n, u)


def test_codes_are_bijective():
    for n in (2, 3, 4):
        betas = {tuple(beta_of_w(w, n).values()) for w in permutations(range(1, n + 2))}
        alphas = {tuple(alpha_of_u(u, n)) for u in permutations(range(1, n + 2))}
        import math

        assert len(betas) == math.factorial(n + 1)
        assert len(alphas) == math.factorial(n + 1)
