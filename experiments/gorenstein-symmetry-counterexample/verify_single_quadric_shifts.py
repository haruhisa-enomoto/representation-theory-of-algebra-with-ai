"""Cartan certificates for one more point or universal fibre in six shifts."""

import argparse
import json
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import comb
from pathlib import Path

import flint
from flint import fmpq, fmpq_mat


RULINGS = ((-1, -1), (-1, 0), (0, -1), (0, 0))
BEILINSON = fmpq_mat(
    [[comb(3 + j - i, 3) if j >= i else 0 for j in range(4)] for i in range(4)]
)
POINT_EXT = {
    ("k", "k"): (0, (1, 3, 3, 1)),
    ("k", "K"): (-1, (1, 3, 8, 9, 3)),
    ("K", "k"): (0, (3, 9, 8, 3, 1)),
    ("K", "K"): (-1, (3, 10, 27, 27, 10, 3)),
}


def sign(degree):
    return -1 if degree % 2 else 1


def cutoff(first, dims, last):
    return sum(sign(last - i) * v for i, v in enumerate(dims, first) if i <= last)


def proper_entry(x, y, sheet, meets):
    a, xshift, line = x
    b, yshift, target = y
    degree = 4 * sheet + yshift - xshift
    if a == b == "D":
        if sheet:
            return 0
        return max(0, target[0] - line[0] + 1) * max(0, target[1] - line[1] + 1)
    if a != "D" and b != "D":
        return cutoff(*POINT_EXT[a, b], degree) if sheet == 0 else 0
    # For these shifts a mixed proper entry can only depend on the
    # incidence sigma^{-1}(p) in D in addition to p in D.
    incident = sheet == 0 or (meets and sheet == (-1 if a == "D" else 1))
    if not incident:
        return 0
    point = b if a == "D" else a
    first, dims = (0, (1, 1)) if point == "k" else (-1, (1, 4, 3))
    if a != "D":
        first = 3 - (first + len(dims) - 1)
        dims = dims[::-1]
    return cutoff(first, dims, degree)


def blocks(additions, meets):
    marks = (
        [("D", 0, ab) for ab in RULINGS]
        + [
            ("k", 0, ()),
            ("K", 0, ()),
        ]
        + [(point, shift, ()) for point, shift in additions]
    )

    def pairing(old, label):
        kind, degree, line = label
        if kind == "D":
            return (line[0] - old + 1) * (line[1] - old + 1)
        return sign(degree) * (1 if kind == "k" else 2)

    mixed = fmpq_mat([[pairing(old, x) for x in marks] for old in range(-3, 1)])
    coords = BEILINSON.inv() * mixed
    size = 16 + len(marks)
    coeff = {i: fmpq_mat(size, size) for i in (-1, 0, 1)}

    def put(degree, row, col, block):
        for i in range(block.nrows()):
            for j in range(block.ncols()):
                coeff[degree][row + i, col + j] = block[i, j]

    for i in range(4):
        put(0, 4 * i, 4 * i, BEILINSON)
        put(int(i == 0), 4 * i, 4 * ((i - 1) % 4), BEILINSON)
    put(0, 0, 16, mixed)
    put(1, 16, 12, coords.transpose() * BEILINSON)
    for degree in coeff:
        proper = fmpq_mat(
            [[proper_entry(x, y, degree, meets) for y in marks] for x in marks]
        )
        put(degree, 16, 16, proper)
    return coeff


def integral_at(matrix, prime):
    for value in matrix.entries():
        den = int(value.denominator)
        while den % prime == 0:
            den //= prime
        if den != 1:
            return False
    return True


def test(additions, meets):
    c = blocks(additions, meets)

    def evaluate(z):
        return c[-1] / z + c[0] + c[1] * z

    @cache
    def comparisons(value):
        z = fmpq(value)
        m, dual = evaluate(z), evaluate(1 / z).transpose()
        if not m.det():
            raise ValueError("Unexpected singular evaluation")
        return m.inv() * dual, dual * m.inv()

    for prime in (7, 11, 13, 5, 3, 2):
        good = [integral_at(m, prime) for m in comparisons(prime)]
        if good == [False, False]:
            return {"obstructed_at": prime}
    # Interpolate potential Laurent coefficients; prove the answer by
    # multiplying the reconstructed comparison back into C in both orders.
    powers = tuple(range(-2, 3))
    values = (2, 3, 5, 7, 11)
    inv = fmpq_mat([[fmpq(x) ** n for n in powers] for x in values]).inv()
    size = c[0].nrows()
    zero = fmpq_mat(size, size)
    for side in (0, 1):
        coef = {
            n: sum(
                (inv[i, j] * comparisons(x)[side] for j, x in enumerate(values)), zero
            )
            for i, n in enumerate(powers)
        }
        assert all(v.denominator == 1 for m in coef.values() for v in m.entries())
        for n in range(-3, 4):
            terms = [(m, coef[n - i]) for i, m in c.items() if n - i in coef]
            actual = sum((a * b if side == 0 else b * a for a, b in terms), zero)
            assert actual == c.get(-n, zero).transpose(), (additions, meets, side, n)
    return {"integral_laurent": True}


def verify():
    rows = []
    for meets, point, shift in product(
        (False, True), ("k", "K"), (-3, -2, -1, 1, 2, 3)
    ):
        rows.append(
            dict(
                previous_point_on_quadric=meets,
                label=point,
                shift=shift,
                **test([(point, shift)], meets),
            )
        )
    passes = [
        (r["previous_point_on_quadric"], r["label"], r["shift"])
        for r in rows
        if r.get("integral_laurent")
    ]
    assert passes == [(False, "k", -3), (True, "k", -3), (True, "k", 2), (True, "K", 1)]
    return {"python_flint": flint.__version__, "cases": rows}


def verify_translate_completions():
    # Both translates of the original punctual marks occur in every case.
    # This makes the two original injective targets marked.
    optional = list(product(("k", "K"), (-3, -2, -1, 1, 3)))
    summaries = []
    for meets in (False, True):
        specializations = Counter()
        for count in range(len(optional) + 1):
            for choice in combinations(optional, count):
                extra = [("k", 2), ("K", 2), *choice]
                result = test(extra, meets)
                assert "obstructed_at" in result, (meets, extra)
                specializations[result["obstructed_at"]] += 1
        assert sum(specializations.values()) == 1024
        summaries.append(
            dict(
                previous_point_on_quadric=meets,
                rejected_at_return_value=dict(sorted(specializations.items())),
            )
        )
    return {
        "python_flint": flint.__version__,
        "required": [["k", 2], ["K", 2]],
        "optional": optional,
        "strata": summaries,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    parser.add_argument("--both-translates", action="store_true")
    args = parser.parse_args()
    result = (
        json.dumps(
            verify_translate_completions() if args.both_translates else verify(),
            indent=2,
        )
        + "\n"
    )
    if args.output:
        args.output.write_text(result)
    else:
        print(result, end="")
