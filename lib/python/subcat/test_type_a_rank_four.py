from fractions import Fraction
from math import comb

import pytest

from subcat.type_a_rank_four import (
    FOURIER_SCALE,
    binary_subsequence_counts,
    bipartite_rank_four_defect,
    negative_phase_mask,
    rank_four_defect_cross,
    rank_four_subsequence_kernel,
    scaled_fourier_terms,
    scaled_phase_gap,
    scaled_single_break_gaps,
    second_extremal_candidate_gap,
    walsh_transform,
)


def test_fourier_support_counts_and_signs() -> None:
    n = 9
    terms = list(scaled_fourier_terms(n))
    by_degree = {
        degree: [
            coefficient for support, coefficient in terms if len(support) == degree
        ]
        for degree in (2, 4, 6)
    }
    assert {degree: len(values) for degree, values in by_degree.items()} == {
        2: comb(8, 2),
        4: comb(8, 4),
        6: comb(8, 6),
    }
    assert all(value > 0 for value in by_degree[2])
    assert all(value < 0 for value in by_degree[4])
    assert all(value > 0 for value in by_degree[6])


def test_phase_masks_and_known_one_break_gaps() -> None:
    assert negative_phase_mask((2, 3, 1)) == 0b11100
    assert scaled_single_break_gaps(4) == [20 * FOURIER_SCALE, 20 * FOURIER_SCALE]
    assert scaled_phase_gap((1, 2)) == 20 * FOURIER_SCALE
    assert scaled_phase_gap((2, 2)) == 67 * FOURIER_SCALE


def test_second_extremal_candidate_values() -> None:
    assert second_extremal_candidate_gap(4) == 20
    assert second_extremal_candidate_gap(5) == 67
    assert second_extremal_candidate_gap(10) == 2878
    assert second_extremal_candidate_gap(20) == 88206
    assert isinstance(second_extremal_candidate_gap(7), Fraction)


def test_validation_and_walsh_transform() -> None:
    with pytest.raises(ValueError):
        negative_phase_mask(())
    with pytest.raises(ValueError):
        negative_phase_mask((1, 0))
    with pytest.raises(ValueError):
        second_extremal_candidate_gap(3)
    with pytest.raises(ValueError):
        walsh_transform([1, 2, 3])
    assert walsh_transform([1, 2, 3, 4]) == [10, -2, -4, 0]


def test_rank_four_subsequence_and_cross_kernels() -> None:
    kernel = rank_four_subsequence_kernel()
    assert len(kernel) == sum(2**length for length in range(2, 9))
    assert [
        sum(value for word, value in kernel.items() if len(word) == length)
        for length in range(2, 9)
    ] == [6, 326, 3636, 16598, 37086, 40592, 17496]
    assert all(
        kernel[word] == kernel[tuple(-letter for letter in word)] for word in kernel
    )

    counts = binary_subsequence_counts((1, -1, 1), order=2)
    assert counts[()] == 1
    assert counts[(1,)] == 2
    assert counts[(1, -1)] == 1
    assert counts[(1, 1)] == 1

    expected_gap_cross = {(1, 1): 51, (1, 2): 194, (2, 1): 194, (2, 2): 558}
    for (left, right), expected in expected_gap_cross.items():
        defect_cross = rank_four_defect_cross((1,), left, right)
        bipartite_cross = (
            bipartite_rank_four_defect(left + 1 + right)
            - bipartite_rank_four_defect(left + 1)
            - bipartite_rank_four_defect(1 + right)
            + bipartite_rank_four_defect(1)
        )
        assert bipartite_cross.denominator == 1
        assert defect_cross - bipartite_cross.numerator == expected
