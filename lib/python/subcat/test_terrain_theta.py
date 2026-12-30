from collections import Counter
from itertools import combinations

import sympy as sp

from subcat.terrain_theta import (
    core_decoration_series,
    expected_normalized_weights,
    genus_one_dcycle_count,
    genus_one_reduced_scheme_count,
    genus_one_slot_count,
    normalized_weight_census,
    one_cycle_cores,
    one_cycle_theta_core_count,
    primitive_genus_one_dcycle_count,
    primitive_genus_one_slot_count,
    primitive_two_theta_core_count,
    stable_aggregate_numerator,
    theta_insertion_slot_census,
    theta_insertion_slot_count,
    word_restrictions,
)


def test_minimal_core_channel_formulas() -> None:
    b = sp.Symbol("b")
    w = 1 / (1 - 2 * b)
    z = b**2 * w

    triangle = frozenset(combinations(range(3), 2))
    assert sp.cancel(core_decoration_series(triangle, 3, b) - w**3 * (1 + z)) == 0

    profiles = Counter()
    for core in one_cycle_cores(4):
        missing = next(edge for edge in combinations(range(4), 2) if edge not in core)
        kind = "boundary" if missing in {(0, 1), (2, 3)} else "diagonal"
        profiles[(kind, sp.factor(core_decoration_series(core, 4, b)))] += 1
    assert profiles == Counter(
        {
            ("diagonal", sp.factor(w**5 * (1 + z) ** 2)): 2,
            ("boundary", sp.factor(w**5 * (1 + 2 * z))): 2,
        }
    )


def test_stable_normalized_theta_table() -> None:
    b = sp.Symbol("b")
    for core_size in (7, 9):
        cores = one_cycle_cores(core_size)
        assert len(cores) == 2 * core_size**2 - 6 * core_size - 2
        assert normalized_weight_census(
            core_size, b
        ) == expected_normalized_weights(core_size, b)
        cross_counts = Counter(
            len(word_restrictions(core, core_size)[2]) for core in cores
        )
        assert cross_counts == Counter({0: len(cores) - 2, 1: 2})


def test_normalized_table_sums_to_quadratic_numerator() -> None:
    b = sp.Symbol("b")
    for core_size in (7, 10):
        table_sum = sum(
            weight * multiplicity
            for weight, multiplicity in expected_normalized_weights(
                core_size, b
            ).items()
        )
        assert sp.cancel(
            table_sum - stable_aggregate_numerator(core_size, b)
        ) == 0


def test_positive_genus_one_coefficient_formula() -> None:
    assert [genus_one_reduced_scheme_count(size) for size in range(12)] == [
        4,
        1,
        6,
        8,
        8,
        7,
        6,
        6,
        8,
        13,
        22,
        36,
    ]
    assert [genus_one_slot_count(size) for size in range(8)] == [
        1,
        12,
        87,
        498,
        2493,
        11496,
        50323,
        213054,
    ]
    assert [genus_one_dcycle_count(size) for size in range(4, 13)] == [
        4,
        73,
        902,
        9459,
        90860,
        827756,
        7285652,
        62628698,
        529371964,
    ]


def test_primitive_positive_genus_one_coefficient_formula() -> None:
    assert [primitive_genus_one_slot_count(size) for size in range(8)] == [
        1,
        10,
        64,
        336,
        1584,
        7008,
        29824,
        123904,
    ]
    assert [
        primitive_genus_one_dcycle_count(size) for size in range(4, 13)
    ] == [
        4,
        65,
        744,
        7388,
        68120,
        601111,
        5157340,
        43415338,
        360621756,
    ]


def test_primitive_two_theta_core_formula() -> None:
    assert [
        one_cycle_theta_core_count(size) for size in range(4, 13)
    ] == [4, 17, 34, 54, 78, 106, 138, 174, 214]
    assert [
        theta_insertion_slot_census(size) for size in range(4, 13)
    ] == [40, 220, 516, 932, 1508, 2268, 3236, 4436, 5892]
    assert [
        theta_insertion_slot_count(size) for size in range(4, 13)
    ] == [40, 220, 516, 932, 1508, 2268, 3236, 4436, 5892]
    assert [
        primitive_two_theta_core_count(size) for size in range(7, 16)
    ] == [
        160,
        1560,
        7164,
        22140,
        54420,
        115660,
        222188,
        396012,
        665940,
    ]
