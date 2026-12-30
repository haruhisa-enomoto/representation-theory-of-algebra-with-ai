from subcat.ort_square import (
    four_arm_double_fork_boundaries,
    joint_square_count_at_one,
    joint_square_evaluations,
    joint_square_profile,
    poly_evaluate,
    poly_exact_div,
    poly_mul,
)


ROWS = (
    (("2", "v", "w"), "RR"),
    (("3", "v", "w"), "LR"),
)
COLUMNS = (
    (("v", "w", "5"), "RR"),
    (("v", "w", "4"), "RL"),
)


def test_four_arm_double_fork_boundary_helper():
    assert four_arm_double_fork_boundaries(1, 2, 3, 4) == (
        (
            (("x1", "2", "v", "w"), "RRR"),
            (("z2", "z1", "3", "v", "w"), "LLLR"),
        ),
        (
            (("v", "w", "5", "y1", "y2", "y3", "y4"), "RRRRRR"),
            (("v", "w", "4", "t1", "t2", "t3"), "RLLLL"),
        ),
    )


def test_minimal_double_fork_joint_square_profile():
    profile, compatible = joint_square_profile(ROWS, COLUMNS, ("v", "w"))
    assert compatible == 1776
    assert profile == (
        1,
        6,
        20,
        49,
        99,
        172,
        262,
        355,
        432,
        475,
        473,
        427,
        349,
        257,
        169,
        98,
        49,
        20,
        6,
        1,
    )
    assert joint_square_count_at_one(ROWS, COLUMNS, ("v", "w")) == sum(profile)
    assert joint_square_evaluations(ROWS, COLUMNS, ("v", "w"), (2, 3)) == {
        2: poly_evaluate(profile, 2),
        3: poly_evaluate(profile, 3),
    }


def test_exact_polynomial_division():
    assert poly_exact_div(poly_mul((1, 1), (1, 1, 1)), (1, 1)) == (1, 1, 1)
