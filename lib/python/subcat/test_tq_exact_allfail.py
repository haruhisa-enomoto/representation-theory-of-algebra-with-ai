from subcat.tq_exact_allfail import (
    exact_allfail_until_repeat,
    minimal_shadow_profile,
)


def test_exact_allfail_death():
    model = {"ncw": 2, "tau": {1: 0}, "Z": [1]}
    assert exact_allfail_until_repeat(model, [], 0b10, 1) == (
        "death",
        1,
        1,
        0,
    )


def test_exact_allfail_projective_exit():
    model = {"ncw": 2, "tau": {1: 0}, "Z": [1]}
    assert exact_allfail_until_repeat(model, [(0, 1)], 0b11, 1) == (
        "exit",
        1,
        1,
        0,
    )


def test_exact_allfail_period_two():
    model = {"ncw": 2, "tau": {0: 1, 1: 0}, "Z": [0, 1]}
    assert exact_allfail_until_repeat(
        model, [(0, 1), (1, 0)], 0b11, 0
    ) == ("cycle", 0b11, 3, 2)


def test_exact_allfail_complete_shadow_stops_growth_scope():
    model = {"ncw": 2, "tau": {0: 1, 1: 0}, "Z": [0, 1]}
    assert exact_allfail_until_repeat(
        model,
        [(0, 1), (1, 0)],
        0b11,
        0,
        stop_on_complete_shadow=True,
    ) == ("complete", 0b11, 1, 0)


def test_minimal_shadow_profile():
    assert minimal_shadow_profile([0b011, 0b010, 0b101, 0b101]) == (
        0b010,
        0b101,
    )
