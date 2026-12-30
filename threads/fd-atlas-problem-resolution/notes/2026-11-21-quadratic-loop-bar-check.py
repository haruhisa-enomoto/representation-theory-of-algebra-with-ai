"""Check the HH_1 map in the quadratic-loop family with absolute k-bar chains."""
from fractions import Fraction
from itertools import product


def rank(columns, prime):
    """Column rank by exact elimination over Q (prime=0) or F_p."""
    pivots = {}
    for col in columns:
        row = [v % prime if prime else Fraction(v) for v in col]
        for i in sorted(pivots):
            coeff = row[i]
            if coeff:
                row = [a - coeff * b for a, b in zip(row, pivots[i])]
                if prime:
                    row = [a % prime for a in row]
        i = next((i for i, v in enumerate(row) if v), None)
        if i is not None:
            inv = pow(int(row[i]), -1, prime) if prime else 1 / row[i]
            pivots[i] = [(v * inv) % prime if prime else v * inv for v in row]
    return len(pivots)


def check(prime, linear, constant, c):
    # theta^2=linear*theta+constant, with conjugate linear-theta.
    def mul(a, b):
        return (a[0]*b[0] + constant*a[1]*b[1],
                a[0]*b[1] + a[1]*b[0] + linear*a[1]*b[1])

    def bar(a):
        return a[0] + linear*a[1], -a[1]

    def trace(a):
        return 2*a[0] + linear*a[1]

    left = dict(e='e', f='f', x='e', u='e', v='f', z='e', w='f')
    right = dict(e='e', f='f', x='e', u='f', v='e', z='e', w='f')
    basis = [(g, i) for g in left for i in range(1 if g in ('f', 'w') else 2)]
    b_basis = [t for t in basis if t[0] in ('e', 'x')]

    def prod(first, second):
        g, i = first
        h, j = second
        a, b = (1-i, i), (1-j, j)
        if right[g] != left[h]:
            return {}
        if g in ('e', 'f'):
            result, d = h, mul(a, b)
        elif h in ('e', 'f'):
            result, d = g, mul(a, bar(b) if g == 'x' else b)
        elif (g, h) == ('x', 'x'):
            result, d = 'z', mul(a, bar(b))
        elif (g, h) == ('u', 'v'):
            result, d = 'z', mul(a, b)
        elif (g, h) == ('v', 'u'):
            result, d = 'w', (trace(mul(c, mul(a, b))), 0)
        else:
            return {}
        return {(result, k): val for k, val in enumerate(d) if val}

    # b_A: C_1(A)->C_0(A); projection C_1(A)->C_1(B).
    pairs = list(product(b_basis, repeat=2))
    ba, joint = [], []
    for a, b in product(basis, repeat=2):
        ab, ba_prod = prod(a, b), prod(b, a)
        bd = [ab.get(t, 0)-ba_prod.get(t, 0) for t in basis]
        ba.append(bd)
        joint.append(bd + [int(t == (a, b)) for t in pairs])

    # Include the actual boundaries of B, not just commutators in A.
    b2 = []
    for a, b, d in product(b_basis, repeat=3):
        ab, bd, da = prod(a, b), prod(b, d), prod(d, a)
        col = [ab.get(i, 0)*(j == d) - (i == a)*bd.get(j, 0)
               + da.get(i, 0)*(j == b) for i, j in pairs]
        b2.append(col)
        joint.append([0]*len(basis) + col)
    return rank(joint, prime) - rank(ba, prime) - rank(b2, prime)


if __name__ == '__main__':
    for prime, linear, constant in [(0, 0, 2), (2, 1, 1), (3, 0, 2)]:
        for c, expected in [((1, 0), 1), ((1, 1), 0)]:
            answer = check(prime, linear, constant, c)
            assert answer == expected, (prime, c, answer)
            print(f'characteristic {prime}, c={c}, rank HH_1(q)={answer}')
