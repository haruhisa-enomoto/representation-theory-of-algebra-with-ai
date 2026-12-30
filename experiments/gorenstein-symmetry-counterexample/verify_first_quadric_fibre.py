"""Exterior DG ranks and graded Cartan tests for the first fibre on a quadric."""

import argparse
import json
from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from math import comb
from pathlib import Path

import flint
from flint import fmpq, fmpq_mat


BIVECTORS = (0b011, 0b101, 0b110)
KINDS = ("k", "K", "X")
SHIFTS = (-3, -2, -1, 1, 2, 3)


@cache
def point_model(kind):
    """Cohomological shifts of point summands and differential bivectors."""
    if kind == "k":
        return (0,), ()
    if kind == "K":
        return (0, 0, 0, 1), tuple((i, 3, b) for i, b in enumerate(BIVECTORS))
    if kind == "X":
        upper = [(3 * i + j, 9 + i, b) for i in range(3) for j, b in enumerate(BIVECTORS)]
        lower = [(9 + i, 12, b) for i, b in enumerate(BIVECTORS)]
        return (0,) * 9 + (1,) * 3 + (2,), tuple(upper + lower)
    raise ValueError(kind)


def wedge_sign(left, right):
    if left & right:
        return 0
    inversions = sum(
        (right & ((1 << i) - 1)).bit_count() for i in range(3) if left & (1 << i)
    )
    return sign(inversions)


def differential(source, target, degree):
    source_shifts, source_d = point_model(source)
    target_shifts, target_d = point_model(target)
    for i, a in enumerate(source_shifts):
        for j, b in enumerate(target_shifts):
            for mask in range(8):
                if mask.bit_count() != degree + b - a:
                    continue
                column = defaultdict(int)
                for start, end, bivector in target_d:
                    if start == j:
                        column[i, end, mask | bivector] += wedge_sign(bivector, mask)
                for start, end, bivector in source_d:
                    if end == i:
                        column[start, j, mask | bivector] -= sign(degree) * wedge_sign(mask, bivector)
                yield {row: value for row, value in column.items() if value}


def sparse_rank(columns):
    pivots = {}
    for column in columns:
        while column:
            pivot = min(column)
            value = column[pivot]
            if pivot not in pivots:
                pivots[pivot] = {row: Fraction(entry, value) for row, entry in column.items()}
                break
            for row, entry in pivots[pivot].items():
                reduced = column.get(row, 0) - value * entry
                if reduced:
                    column[row] = reduced
                else:
                    column.pop(row, None)
    return len(pivots)


@cache
def differential_size(source, target, degree):
    columns = list(differential(source, target, degree))
    return len(columns), sparse_rank(columns)


@cache
def point_ext(source, target):
    source_shifts = point_model(source)[0]
    target_shifts = point_model(target)[0]
    first = min(source_shifts) - max(target_shifts)
    last = 3 + max(source_shifts) - min(target_shifts)
    dims = []
    for degree in range(first, last + 1):
        width, outgoing = differential_size(source, target, degree)
        incoming = differential_size(source, target, degree - 1)[1]
        dims.append(width - outgoing - incoming)
    return first, dims


def top_bivector_rank(source, target):
    """Rank of Hom(source,k) times Hom(k,target[2]) modulo boundaries."""
    columns = list(differential(source, target, 1))
    boundary_rank = differential_size(source, target, 1)[1]
    for i, a in enumerate(point_model(source)[0]):
        for j, b in enumerate(point_model(target)[0]):
            if a == b == 0:
                columns.extend({(i, j, bivector): 1} for bivector in BIVECTORS)
    return sparse_rank(columns) - boundary_rank


def divisor_ext(point):
    # The Cartier resolution contributes dimensions 1,1 for each punctual
    # cohomology summand. Its spectral sequence has only two columns.
    shifts = point_model(point)[0]
    first = -max(shifts)
    dims = [sum(0 <= n + d <= 1 for d in shifts) for n in range(first, 2)]
    return first, dims


def sign(degree):
    return -1 if degree % 2 else 1


RULINGS = ((-1, -1), (-1, 0), (0, -1), (0, 0))
BEILINSON = fmpq_mat(
    [[comb(3 + j - i, 3) if j >= i else 0 for j in range(4)] for i in range(4)]
)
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
        return cutoff(*point_ext(a, b), degree) if sheet == 0 else 0
    # For these shifts a mixed proper entry can only depend on the
    # incidence sigma^{-1}(p) in D in addition to p in D.
    incident = sheet == 0 or (meets and sheet == (-1 if a == "D" else 1))
    if not incident:
        return 0
    point = b if a == "D" else a
    first, dims = divisor_ext(point)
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
        return sign(degree) * sum(sign(d) for d in point_model(kind)[0])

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
            witnesses = []
            for matrix in comparisons(prime):
                for i in range(matrix.nrows()):
                    for j in range(matrix.ncols()):
                        val = matrix[i, j]
                        if not integral_at(fmpq_mat([[val]]), prime):
                            witnesses.append({"row": i, "column": j, "value": str(val)})
                            break
                    else:
                        continue
                    break
            return {"obstructed_at": prime, "left_and_right_witnesses": witnesses}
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


def verify_fibre_determinant(additions, meets):
    # z^size clears all negative determinant powers. The resulting polynomials
    # have degree at most 2*size, so these distinct rational values suffice.
    coeff = blocks(additions, meets)
    size = coeff[0].nrows()
    for n in range(1, 2 * size + 2):
        z = fmpq(n)
        value = coeff[-1] / z + coeff[0] + z * coeff[1]
        assert value.det() == (z - 1) ** 4
    return "(z-1)^4"


def isolated_pole_counts():
    # Reconstruct (z-1)^4 times each comparison, then multiply back exactly.
    coeff = blocks([("X", 0)], False)
    zero = fmpq_mat(coeff[0].nrows(), coeff[0].ncols())
    powers = range(-2, 7)
    values = range(2, 2 + len(powers))
    vandermonde = fmpq_mat([[fmpq(x) ** n for n in powers] for x in values])
    inverse = vandermonde.inv()
    sampled = []
    for n in values:
        z = fmpq(n)
        regular = coeff[-1] / z + coeff[0] + z * coeff[1]
        dual = (z * coeff[-1] + coeff[0] + coeff[1] / z).transpose()
        sampled.append((regular.inv() * dual, dual * regular.inv()))
    failures = []
    for side in (0, 1):
        poly = {
            k: sum((inverse[i, j] * (n - 1) ** 4 * sampled[j][side]
                    for j, n in enumerate(values)), zero)
            for i, k in enumerate(powers)
        }
        assert all(v.denominator == 1 for m in poly.values() for v in m.entries())
        for k in range(-3, 8):
            summands = [(a, poly[k - i]) for i, a in coeff.items() if k - i in poly]
            actual = sum((a * b if side == 0 else b * a for a, b in summands), zero)
            expected = sum((sign(i) * comb(4, i) * coeff.get(i - k, zero).transpose()
                            for i in range(5)), zero)
            assert actual == expected
        # Multiplying by z^2 does not change the order at 1.
        derivatives = [
            sum((comb(n + 2, order) * m for n, m in poly.items() if n + 2 >= order), zero)
            for order in range(4)
        ]
        failed = [(i, j) for i in range(zero.nrows()) for j in range(zero.ncols())
                  if any(m[i, j] for m in derivatives)]
        failures.append({"entry_count": len(failed),
                         "affected_rows": sorted({i for i, _ in failed}),
                         "affected_columns": sorted({j for _, j in failed})})
    assert [s["entry_count"] for s in failures] == [16, 112]
    return failures


def generate():
    ranks = {}
    tables = {}
    for source, target in product(KINDS, repeat=2):
        first, dims = point_ext(source, target)
        rank = top_bivector_rank(source, target)
        assert rank == dims[2 - first], (source, target)
        label = source + "→" + target
        ranks[label] = rank
        tables[label] = {"first_degree": first, "dimensions": dims}

    rows = []
    for meets in (False, True):
        choices = [[("X", 0)]]
        choices.extend([[("X", shift)] for shift in SHIFTS])
        choices.extend([[("X", 0), (x, shift)] for x, shift in product(KINDS, SHIFTS)])
        for choice in choices:
            result = test(choice, meets)
            if result.get("integral_laurent") or choice == [("X", 0)]:
                result["determinant"] = verify_fibre_determinant(choice, meets)
            rows.append(
                {"previous_point_on_quadric": meets, "added_labels": choice, **result}
            )

    passing = [
        (row["previous_point_on_quadric"], row["added_labels"])
        for row in rows if row.get("integral_laurent")
    ]
    assert passing == [(True, [("X", 0)]),
                       (True, [("X", 0), ("k", -3)]),
                       (True, [("X", 0), ("k", 2)]),
                       (True, [("X", 0), ("K", 1)])]
    return {
        "coefficient_field": "Q",
        "python_flint": flint.__version__,
        "mark_order": ["four ruling bundles", "k", "K", "additional labels"],
        "cartan_convention": "rows are sources; star is transpose and z -> z^(-1)",
        "proper_deck": "sigma[4]; p is free and D contains p",
        "point_ext": tables,
        "top_bivector_composition_ranks": ranks,
        "isolated_incidence_poles_for_X": isolated_pole_counts(),
        "cases": rows,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    result = json.dumps(generate(), indent=2, ensure_ascii=False) + "\n"
    if args.verify:
        if json.loads(result) != json.loads(args.verify.read_text()):
            raise SystemExit("Stored certificate disagrees with the recomputed calculation.")
        print(f"Verified {args.verify}")
    if args.output:
        args.output.write_text(result)
    elif not args.verify:
        print(result, end="")


if __name__ == "__main__":
    main()
