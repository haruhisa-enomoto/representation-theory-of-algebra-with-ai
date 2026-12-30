"""Four-phase Beilinson Cartan comparisons for the split Segre quadric."""

import argparse

import json
from math import comb
from pathlib import Path

import sympy as sp


RECTANGLE = [(-1, -1), (-1, 0), (0, -1), (0, 0)]


def compare(g, j, h):
    residual = sp.eye(4) - j * h.inv() * j.T * g
    coxeter = g.inv() * g.T
    obstruction = residual**4 * (residual * coxeter * j + j * h.inv() * h.T)
    passes = [obstruction[:, i] == sp.zeros(4, 1) for i in range(h.rows)]
    return residual, passes


def verify():
    g = sp.Matrix(4, 4, lambda i, j: comb(3 + j - i, 3) if j >= i else 0)
    u = sp.Matrix(
        [
            [(a - old + 1) * (b - old + 1) for a, b in RECTANGLE] + [1, 2]
            for old in [-3, -2, -1, 0]
        ]
    )
    j = g.inv() * u
    h = sp.Matrix(
        [
            [max(0, c - a + 1) * max(0, d - b + 1) for c, d in RECTANGLE] + [1, 3]
            for a, b in RECTANGLE
        ]
        + [[0] * 4 + [1, 2], [0] * 4 + [3, 7]]
    )
    results = {}
    z = sp.Symbol("z")
    for shifted in (False, True):
        if shifted:
            j = j.row_join(-j[:, 4])
            h = h.row_join(sp.eye(6)[:, 5]).col_join(sp.Matrix([[0] * 6 + [1]]))
        p, right = compare(g, j, h)
        _, left = compare(g.T, j, h.T)
        data = dict(
            right_column_passes=right,
            opposite_column_passes=left,
            residual_rank=p.rank(),
            residual_characteristic=sp.factor(p.charpoly(z).as_expr()).__str__(),
        )
        if shifted:
            assert right == [True] * 6 + [False]
            assert left == [False] * 6 + [True]
        else:
            assert right == left == [True] * 6
            assert (
                p.rank() == 4 and sp.expand(p.charpoly(z).as_expr() - (z - 1) ** 4) == 0
            )
        results["additional_shift_three" if shifted else "rectangle"] = data
    j = g.inv() * u
    j = j.row_join(j[:, 4]).row_join(-j[:, 4]).row_join(-j[:, 4])
    # Three more point shifts, in the order -2, -1, 3. Their entries
    # are alternating Ext dimensions through degree zero.
    phased = h[:6, :6].row_join(sp.Matrix([[0, 0, 0]] * 5 + [[0, 0, 1]]))
    phased = phased.col_join(
        sp.Matrix(
            [
                [1, 1, 1, 1, 1, 3, 1, 2, 0],
                [0, 0, 0, 0, 2, 6, 0, 1, 0],
                [0, 0, 0, 0, 0, 0, 0, 0, 1],
            ]
        )
    )
    tests = []
    for gg, hh in [(g, phased), (g.T, phased.T)]:
        tests.append(compare(gg, j, hh)[1])
        assert hh.det() in (-1, 1)
        transform = sp.eye(4) - j * hh.inv() * j.T * gg
        assert sp.expand(transform.charpoly(z).as_expr() - (z - 1) ** 4) == 0
    assert tests[0] == [False] * 4 + [True, True, True, False, False]
    assert tests[1] == [False] * 4 + [True, True, False, False, True]
    results["three_more_point_shifts"] = dict(
        shifts=[-2, -1, 3], right=tests[0], opposite=tests[1]
    )
    return dict(
        field="Q",
        sympy=sp.__version__,
        base_quadric="P1xP1",
        rectangle=RECTANGLE,
        comparisons=results,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    data = json.dumps(verify(), indent=2) + "\n"
    if args.output:
        args.output.write_text(data)
    else:
        print(data, end="")
