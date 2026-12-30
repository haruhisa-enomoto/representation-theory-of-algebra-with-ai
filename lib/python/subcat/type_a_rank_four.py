"""Exact scaled Fourier kernel for rank-four image closure in oriented type A.

The formulas are Claim 64 of the type-A pretorsion-combinatorics thread.
Every returned Fourier coefficient is multiplied by ``FOURIER_SCALE=7680``.
The constant term is omitted because orientation gaps do not use it.
"""

from __future__ import annotations

from functools import lru_cache
from fractions import Fraction
from itertools import combinations, product
from math import comb
from typing import Iterable, Iterator, Sequence

from subcat.type_a_image_closure import (
    interval_modules,
    requirement_support,
    root_requirements,
)


FOURIER_SCALE = 7680


def quadratic_kernel(p: int, e: int, q: int) -> int:
    """Return the integral polynomial P_2(p,e,q)."""
    return (
        186 * p**4
        + 250 * p**3 * e
        + 575 * p**3 * q
        + 2944 * p**3
        + 820 * p**2 * e**2
        + 700 * p**2 * e * q
        + 3150 * p**2 * e
        + 820 * p**2 * q**2
        + 7175 * p**2 * q
        + 14506 * p**2
        + 420 * p * e**3
        + 1170 * p * e**2 * q
        + 5480 * p * e**2
        + 700 * p * e * q**2
        + 5950 * p * e * q
        + 12920 * p * e
        + 575 * p * q**3
        + 7175 * p * q**2
        + 27840 * p * q
        + 25564 * p
        + 390 * e**4
        + 420 * e**3 * q
        + 1740 * e**3
        + 820 * e**2 * q**2
        + 5480 * e**2 * q
        + 7410 * e**2
        + 250 * e * q**3
        + 3150 * e * q**2
        + 12920 * e * q
        + 11580 * e
        + 186 * q**4
        + 2944 * q**3
        + 14506 * q**2
        + 25564 * q
        + 11520
    )


def quartic_kernel(p: int, r: int, s: int, t: int, q: int) -> int:
    """Return the integral polynomial P_4(p,r,s,t,q)."""
    return (
        22 * p * p
        + 18 * p * r
        + 66 * p * s
        + 66 * p * t
        + 75 * p * q
        + 374 * p
        + 54 * r * r
        + 12 * r * s
        + 108 * r * t
        + 66 * r * q
        + 258 * r
        + 78 * s * s
        + 12 * s * t
        + 66 * s * q
        + 426 * s
        + 54 * t * t
        + 18 * t * q
        + 258 * t
        + 22 * q * q
        + 374 * q
        + 1056
    )


def scaled_fourier_terms(n: int) -> Iterator[tuple[tuple[int, ...], int]]:
    """Yield nonconstant supports and their scaled rank-four coefficients."""
    arrows = range(1, n)
    for i, j in combinations(arrows, 2):
        coefficient = i * (n - j) * quadratic_kernel(i - 1, j - i - 1, n - 1 - j)
        yield (i, j), coefficient
    for i, j, k, ell in combinations(arrows, 4):
        gaps = i - 1, j - i - 1, k - j - 1, ell - k - 1, n - 1 - ell
        yield (i, j, k, ell), -20 * i * (n - ell) * quartic_kernel(*gaps)
    for support in combinations(arrows, 6):
        yield support, 720 * support[0] * (n - support[-1])


def alternating_gap_contribution(support: Sequence[int], coefficient: int) -> int:
    """Return the scaled gap contribution when the y-character is negative."""
    return -2 * coefficient * (-1) ** sum(support)


def negative_phase_mask(lengths: Sequence[int]) -> int:
    """Encode the negative phases of a +,-,+,... deviation run word."""
    if not lengths or any(length <= 0 for length in lengths):
        raise ValueError(
            "phase lengths must be a nonempty sequence of positive integers"
        )
    mask = 0
    position = 1
    for phase, length in enumerate(lengths):
        if phase % 2:
            for arrow in range(position, position + length):
                mask |= 1 << (arrow - 1)
        position += length
    return mask


def scaled_phase_gap(lengths: Sequence[int]) -> int:
    """Return 7680 times F_4(y)-F_4(bip) for the given deviation phases."""
    y_mask = negative_phase_mask(lengths)
    n = sum(lengths) + 1
    return sum(
        alternating_gap_contribution(support, coefficient)
        for support, coefficient in scaled_fourier_terms(n)
        if (y_mask & sum(1 << (position - 1) for position in support)).bit_count() % 2
    )


def scaled_single_break_gaps(n: int) -> list[int]:
    """Return all one-break gaps, ordered by the break position."""
    arrow_count = n - 1
    if arrow_count < 2:
        return []
    difference = [0] * (arrow_count + 1)
    for support, coefficient in scaled_fourier_terms(n):
        contribution = alternating_gap_contribution(support, coefficient)
        for left, right in zip(support[0::2], support[1::2], strict=True):
            difference[left] += contribution
            difference[right] -= contribution
    gaps = []
    current = 0
    for break_position in range(1, arrow_count):
        current += difference[break_position]
        gaps.append(current)
    return gaps


def second_extremal_candidate_gap(n: int) -> Fraction:
    """Return Claim 72's conjectural unscaled first nonzero rank-four gap."""
    if n < 4:
        raise ValueError("the rank-four second gap starts at n=4")
    if n % 2 == 0:
        half = (n - 2) // 2
        return Fraction(
            half * (half + 1) * (93 * half**3 + 537 * half**2 + 718 * half - 148),
            120,
        )
    half = (n - 3) // 2
    return Fraction(
        half * (93 * half**4 + 855 * half**3 + 2765 * half**2 + 3285 * half + 1042),
        120,
    )


def walsh_transform(values: Iterable[int]) -> list[int]:
    """Return the unnormalized Walsh transform of an integral coefficient list."""
    out = list(values)
    if len(out) == 0 or len(out) & (len(out) - 1):
        raise ValueError("Walsh input length must be a positive power of two")
    step = 1
    while step < len(out):
        for start in range(0, len(out), 2 * step):
            for offset in range(step):
                left, right = start + offset, start + offset + step
                x, y = out[left], out[right]
                out[left], out[right] = x + y, x - y
        step *= 2
    return out


def _boundary_set(module: tuple[int, int], n: int) -> frozenset[int]:
    a, b = module
    return frozenset(([a - 1] if a > 1 else []) + ([b] if b < n else []))


def _word_cover_masks(
    word: str, modules: tuple[tuple[int, int], ...]
) -> tuple[list[int], list[list[int]]]:
    requirements: list[int] = []
    supports: list[list[int]] = []
    for root in modules:
        universe = root_requirements(root, word)
        bit = {item: 1 << index for index, item in enumerate(sorted(universe))}
        requirements.append((1 << len(universe)) - 1)
        supports.append(
            [
                sum(bit[item] for item in requirement_support(module, root, word))
                for module in modules
            ]
        )
    return requirements, supports


def _is_bad_four_set(
    chosen: tuple[int, int, int, int],
    requirements: list[int],
    supports: list[list[int]],
) -> bool:
    chosen_set = set(chosen)
    for root, universe in enumerate(requirements):
        if root in chosen_set:
            continue
        covered = 0
        for premise in chosen:
            covered |= supports[root][premise]
        if covered == universe:
            return True
    return False


@lru_cache(maxsize=1)
def _rank_four_subsequence_kernel_items() -> tuple[tuple[tuple[int, ...], int], ...]:
    """Compute Claim 65's exact full-boundary kernel in rank four."""
    items: list[tuple[tuple[int, ...], int]] = []
    expected_sums = (6, 326, 3636, 16598, 37086, 40592, 17496)
    for length, expected_sum in zip(range(2, 9), expected_sums, strict=True):
        n = length + 1
        modules = interval_modules(n)
        full_boundary = frozenset(range(1, length + 1))
        boundaries = [_boundary_set(module, n) for module in modules]
        candidates = [
            chosen
            for chosen in combinations(range(len(modules)), 4)
            if frozenset().union(*(boundaries[index] for index in chosen))
            == full_boundary
        ]
        row_sum = 0
        values: dict[tuple[int, ...], int] = {}
        for mask in range(1 << length):
            word = "".join("R" if mask >> index & 1 else "L" for index in range(length))
            requirements, supports = _word_cover_masks(word, modules)
            value = sum(
                _is_bad_four_set(chosen, requirements, supports)
                for chosen in candidates
            )
            signs = tuple(-1 if mask >> index & 1 else 1 for index in range(length))
            values[signs] = value
            row_sum += value
        assert row_sum == expected_sum
        assert all(
            values[word] == values[tuple(-letter for letter in word)] for word in values
        )
        items.extend(values.items())
    return tuple(items)


def rank_four_subsequence_kernel() -> dict[tuple[int, ...], int]:
    """Return the nonnegative rank-four boundary kernel ``K_(4,m)``."""
    return dict(_rank_four_subsequence_kernel_items())


def binary_subsequence_counts(
    word: Sequence[int], order: int = 6
) -> dict[tuple[int, ...], int]:
    """Count every binary scattered subword through the requested order."""
    counts: dict[tuple[int, ...], int] = {(): 1}
    for letter in word:
        if letter not in (-1, 1):
            raise ValueError("binary words must use signs -1 and 1")
        previous = counts.copy()
        for pattern, value in previous.items():
            if len(pattern) < order:
                extended = pattern + (letter,)
                counts[extended] = counts.get(extended, 0) + value
    return counts


def _alternating_ending(length: int, last: int) -> tuple[int, ...]:
    return tuple(last * (-1) ** (length - 1 - index) for index in range(length))


def _alternating_starting(length: int, first: int) -> tuple[int, ...]:
    return tuple(first * (-1) ** index for index in range(length))


def _small_subsequences(word: tuple[int, ...], length: int):
    for positions in combinations(range(len(word)), length):
        yield tuple(word[position] for position in positions)


@lru_cache(maxsize=None)
def _rank_four_contracted_cross_kernel_items(
    left: int, right: int, first: int, last: int
) -> tuple[tuple[tuple[int, ...], int], ...]:
    if left not in (1, 2) or right not in (1, 2):
        raise ValueError("endpoint parity representatives must have length one or two")
    if first not in (-1, 1) or last not in (-1, 1):
        raise ValueError("endpoint signs must be -1 or 1")
    kernel = rank_four_subsequence_kernel()
    prefix = _alternating_ending(left, first)
    suffix = _alternating_starting(right, last)
    out: list[tuple[tuple[int, ...], int]] = []
    for middle_length in range(7):
        for middle in product((-1, 1), repeat=middle_length):
            value = 0
            for left_length in range(1, left + 1):
                for p in _small_subsequences(prefix, left_length):
                    for right_length in range(1, right + 1):
                        for q in _small_subsequences(suffix, right_length):
                            value += kernel.get(p + middle + q, 0)
            out.append((middle, value))
    assert all(value >= 0 for _, value in out)
    return tuple(out)


def rank_four_contracted_cross_kernel(
    left: int, right: int, first: int, last: int
) -> dict[tuple[int, ...], int]:
    """Contract ``K_(4,m)`` against two nonempty endpoint factors."""
    return dict(_rank_four_contracted_cross_kernel_items(left, right, first, last))


def rank_four_defect_cross(word: Sequence[int], left: int, right: int) -> int:
    """Evaluate Claim 74's two-sided ``F_4`` cross statistic exactly."""
    signs = tuple(word)
    if not signs:
        raise ValueError("the interior word must be nonempty")
    weights = rank_four_contracted_cross_kernel(left, right, signs[0], signs[-1])
    counts = binary_subsequence_counts(signs)
    return sum(weight * counts.get(pattern, 0) for pattern, weight in weights.items())


def bipartite_rank_four_coefficient(n: int) -> Fraction:
    """Return Claim 64's bipartite coefficient ``[q^4]R_I``."""
    if n < 1:
        raise ValueError("the path rank must be positive")
    if n % 2 == 0:
        half = n // 2
        return Fraction(
            half
            * (half - 1)
            * (
                1173 * half**6
                + 7745 * half**5
                + 15788 * half**4
                - 641 * half**3
                - 25589 * half**2
                + 864 * half
                + 6516
            ),
            5040,
        )
    half = (n - 1) // 2
    return Fraction(
        half
        * (half + 1)
        * (
            1173 * half**6
            + 10091 * half**5
            + 29165 * half**4
            + 21249 * half**3
            - 22712 * half**2
            - 4322 * half
            + 3156
        ),
        5040,
    )


def bipartite_rank_four_defect(arrow_count: int) -> Fraction:
    """Return ``F_4`` for a bipartite word of the given arrow length."""
    if arrow_count < 0:
        raise ValueError("the arrow count must be nonnegative")
    n = arrow_count + 1
    module_count = n * (n + 1) // 2
    return Fraction(comb(module_count, 4)) - bipartite_rank_four_coefficient(n)
