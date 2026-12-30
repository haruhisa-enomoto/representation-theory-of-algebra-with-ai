"""Check the top degrees on Mattoo's projection E1 page, using integer arithmetic.

The endpoints are a line bundle of degree t on a smooth rational divisor C.
Its normal bundle has degree n. Distinct middle vertices D_i have no maps.
Multiplicity of each internal edge is its degree-two Ext dimension.
"""
from collections import Counter
from itertools import combinations, product


def line_cohomology(degree):
    return (max(0, degree + 1), max(0, -degree - 1))


def bar_page(restrictions, normal, twist):
    levels = [0, 1, *([2] * 10), 3]
    weights = {(0, 1): 3, (0, 2): 5, (0, 3): 6, (1, 2): 2,
               (1, 3): 3, (2, 3): 1}
    page = Counter()
    # Ext^i_X(j_*L,j_*L) has contributions H^i(O_C), H^{i-1}(N).
    for h in (0, 1):
        page[0, h] += line_cohomology(0)[h]
        page[0, h + 1] += line_cohomology(normal)[h]
    for length in range(1, 5):
        for chain in combinations(range(13), length):
            factor = 1
            for i, j in zip(chain, chain[1:]):
                factor *= weights.get((levels[i], levels[j]), 0)
            left = line_cohomology(restrictions[chain[0]] + normal - twist)
            right = line_cohomology(twist - restrictions[chain[-1]])
            for a, b in product((0, 1), repeat=2):
                q = 1 + a + 2 * (length - 1) + b
                page[-length, q] += factor * left[a] * right[b]
    return {key: size for key, size in page.items() if size}


def check_top(label, restrictions, normal, twist, expected):
    page = bar_page(restrictions, normal, twist)
    top = max(p + q for p, q in page)
    terms = {(p, q): n for (p, q), n in page.items() if p + q == top}
    for p, q in terms:
        for r in range(1, 6):
            assert (p - r, q + r - 1) not in page
            assert (p + r, q - r + 1) not in page
    assert (top, sum(terms.values())) == expected
    print(label, sorted(terms.items()), 'top Hom', expected)


if __name__ == '__main__':
    check_top('line', [38, 19, *([6] * 10), 0], 1, 2, (3, 13680))
    check_top('exceptional', [12, 6, 1, *([2] * 9), 0], -1, 0, (3, 1368))
