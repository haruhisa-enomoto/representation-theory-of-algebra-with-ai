"""Compute the full four-loop, simple-spectrum binary-pencil table over Z."""

from fractions import Fraction
from itertools import combinations_with_replacement, permutations, product
from math import gcd


def determinant_terms():
    upper = list(combinations_with_replacement(range(4), 2))
    terms = {}
    for perm in permutations(range(4)):
        indices = tuple(sorted(upper.index(tuple(sorted((i, j))))
                               for i, j in enumerate(perm)))
        inversions = sum(perm[i] > perm[j] for i in range(4) for j in range(i + 1, 4))
        terms[indices] = terms.get(indices, 0) + (-1)**inversions
    return [(indices, s) for indices, s in terms.items() if s]


def coefficients(colors, terms):
    # A slot is zero (0), X (1), or Y (2). Each surviving monomial has total degree 4.
    coeff = [0] * 5
    for (i, j, k, l), s in terms:
        u, v, w, t = colors[i], colors[j], colors[k], colors[l]
        if u and v and w and t:
            coeff[u + v + w + t - 4] += s
    return coeff


def invariants(coeff):
    a, b, c, d, e = coeff
    i = 12*a*e - 3*b*d + c*c
    j = 72*a*c*e + 9*b*c*d - 27*a*d*d - 27*b*b*e - 2*c**3
    quotient, remainder = divmod(4*i**3 - j*j, 27)
    assert not remainder
    return i**3, quotient


def good_ratios():
    terms = determinant_terms()
    result = {}
    separable = 0
    for colors in product(range(3), repeat=10):
        numerator, delta = invariants(coefficients(colors, terms))
        if not delta:
            continue
        separable += 1
        ratio = Fraction(numerator, delta)
        scale = abs(delta) // ratio.denominator
        result[ratio] = gcd(result.get(ratio, 0), scale)
    return result, separable


def verify_orbits(expected, expected_count):
    """Independent check with symmetry orbits, integer specialization and resultants."""
    from sympy import Matrix, Poly, symbols

    positions = list(combinations_with_replacement(range(4), 2))
    maps = [tuple(positions.index(tuple(sorted((perm[i], perm[j]))))
                  for i, j in positions) for perm in permutations(range(4))]
    unseen = set(product(range(3), repeat=10))
    verified, count, orbits = {}, 0, 0
    t = symbols("t")
    samples = range(6)
    while unseen:
        colors = next(iter(unseen))
        orbit = {tuple(colors[i] for i in perm) for perm in maps}
        orbit |= {tuple(3 - x if x else 0 for x in table) for table in orbit}
        unseen.difference_update(orbit)
        orbits += 1
        # The affine chart X=s*T+1, Y=T has full degree when F(s,1) is nonzero.
        def value(x, y):
            m = Matrix.zeros(4)
            for (i, j), c in zip(positions, colors):
                m[i, j] = m[j, i] = (0, x, y)[c]
            return int(m.det(method="domain-ge"))
        slope = next((s for s in samples if value(s, 1)), None)
        if slope is None:
            continue
        # Interpolation in the Newton binomial basis at T=0,...,4.
        values = [value(slope*k+1, k) for k in range(5)]
        basis, expr = 1, 0
        for k in range(5):
            expr += values[0]*basis
            values = [b-a for a, b in zip(values, values[1:])]
            basis = basis*(t-k)/(k+1)
        poly = Poly(expr.expand(), t)
        delta = int(poly.discriminant())
        if not delta:
            continue
        a, b, c, d, e = map(int, poly.all_coeffs())
        inv = 12*a*e - 3*b*d + c*c
        ratio = Fraction(inv**3, delta)
        scale = abs(delta)//ratio.denominator
        verified[ratio] = gcd(verified.get(ratio, 0), scale)
        count += len(orbit)
    assert verified == expected and count == expected_count
    print("independent orbit/interpolation/resultant check:", orbits, "orbits, agreement")


if __name__ == "__main__":
    table, separable = good_ratios()
    import sys
    if "--verify" in sys.argv:
        verify_orbits(table, separable)
    assert len(table) == 81 and separable == 11904
    print("colored tables:", 3**10, "separable over Q:", separable,
          "distinct rational invariants:", len(table))
    print("invariant : gcd of integral scales")
    for ratio, scale in sorted(table.items()):
        print(ratio, scale)
    def invariant(t):
        return Fraction((t*t-t+1)**3, t*t*(t-1)**2)
    first = next(t for t in range(2, 1000) if invariant(t) not in table)
    print("first excluded integer cross-ratio >= 2:", first, invariant(first))
    primes = [2, 3, 5, 7, 11]
    for p in primes:
        residues = sorted({r.numerator * pow(r.denominator, -1, p) % p
                           for r, scale in table.items() if scale*r.denominator % p})
        print("characteristic", p, "good residues:", residues)
    assert first == 6 and invariant(first) == Fraction(29791, 900)
