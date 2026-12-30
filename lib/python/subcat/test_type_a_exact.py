from subcat.type_a_exact import (
    Production,
    TypeAIntervalCategory,
    closed_family,
    rank_profile,
    restrict_productions,
)


def profile(category, objects, side):
    productions = (
        category.deflation_productions
        if side == "deflation"
        else category.inflation_productions
    )
    restricted = restrict_productions(productions, objects)
    return rank_profile(closed_family(objects, restricted), len(objects))


def test_a2_nonsplit_sequence_and_ambient_profiles():
    category = TypeAIntervalCategory(2, "R")
    simple_1 = category.index[(1, 1)]
    projective = category.index[(1, 2)]
    simple_2 = category.index[(2, 2)]

    assert Production(
        frozenset({projective}), simple_1, (0, 0, 1)
    ) in category.deflation_productions
    assert Production(
        frozenset({projective}), simple_2, (1, 0, 0)
    ) in category.inflation_productions

    objects = frozenset(range(category.indecomposable_count))
    assert profile(category, objects, "deflation") == (1, 2, 2, 1)
    assert profile(category, objects, "inflation") == (1, 2, 2, 1)


def test_zigzag_junction_class_profile():
    category = TypeAIntervalCategory(3, "RL")
    objects = frozenset(
        category.index[name]
        for name in ((1, 2), (1, 3), (2, 2), (2, 3))
    )
    assert profile(category, objects, "deflation") == (1, 4, 5, 3, 1)
    assert profile(category, objects, "inflation") == (1, 4, 5, 3, 1)


def test_vector_duality_swaps_all_productions():
    for orientation in ("R", "RR", "RL", "RRR", "RRL", "RLR"):
        opposite = "".join("L" if direction == "R" else "R"
                           for direction in orientation)
        category = TypeAIntervalCategory(len(orientation) + 1, orientation)
        dual = TypeAIntervalCategory(len(orientation) + 1, opposite)
        assert category.deflation_productions == dual.inflation_productions
        assert category.inflation_productions == dual.deflation_productions
