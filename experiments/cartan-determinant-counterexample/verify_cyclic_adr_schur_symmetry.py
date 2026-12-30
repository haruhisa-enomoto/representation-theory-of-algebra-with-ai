"""Polynomial arithmetic for the Schur complements of the cyclic Zeng ADR hosts."""

from collections import Counter
from itertools import combinations, product

from sympy import Matrix, Poly, QQ, Rational, gcd_list, symbols


r = symbols("r")
vertices = tuple(product(range(4), range(1, 5)))


def cartan_entry(source, target):
    i, a = source
    j, b = target
    identity = int(i == j and a >= b)
    return identity + sum(
        (2 + r) * int((j + degree) % 4 == i)
        + int((j + 2 * degree) % 4 == i)
        for degree in range(max(1, b - a), b)
    )


def fingerprint_counts(fingerprints):
    counts = Counter()
    for first, second in combinations(fingerprints, 2):
        differences = [
            left - right
            for left, right in zip(fingerprints[first], fingerprints[second])
        ]
        polynomial = Poly(gcd_list(differences), r, domain=QQ)
        counts[polynomial.monic().as_expr()] += 1
    return counts


def show(deleted):
    remaining = tuple(x for x in vertices if x != deleted)

    def schur(x, y):
        return cartan_entry(x, y) - cartan_entry(x, deleted) * cartan_entry(deleted, y)

    fingerprints = {
        x: [
            schur(x, x),
            sum(schur(x, y) for y in remaining),
            sum(schur(y, x) for y in remaining),
        ]
        for x in remaining
    }
    print("deleted", deleted, "first fingerprint", fingerprint_counts(fingerprints))
    if deleted == (0, 1):
        anchor = (0, 2)
        for x in remaining:
            if x == anchor:
                continue
            diffs = [a - b for a, b in zip(fingerprints[anchor], fingerprints[x])]
            common = Poly(gcd_list(diffs), r, domain=QQ)
            assert common and not any(root >= 0 for root in common.ground_roots())
        for x in remaining:
            fingerprints[x].append(schur(x, anchor))

    counts = fingerprint_counts(fingerprints)
    print("final fingerprint", counts)
    for divisor in counts:
        polynomial = Poly(divisor, r, domain=QQ)
        assert polynomial and all(c >= 0 for c in polynomial.all_coeffs())
        assert polynomial.eval(0) > 0

    base = Matrix([[schur(x, y) for y in remaining] for x in remaining]).subs(r, 0)
    coefficients = (-base).charpoly().all_coeffs()
    assert all(c > 0 for c in coefficients)
    print("r=0 coefficients of det(tI+S), descending", coefficients)
    if deleted == (0, 2):
        third = Matrix([[schur(x, y) for y in remaining] for x in remaining]).subs(r, 3)
        pencil = (-third).charpoly().as_poly()
        values = [pencil.eval(t) for t in (0, Rational(1, 2), 1)]
        assert values == [1, Rational(-66891081, 32768), 799432]
        print("r=3 pencil at 0, 1/2 and 1", values)


if __name__ == "__main__":
    show((0, 1))
    show((0, 2))
