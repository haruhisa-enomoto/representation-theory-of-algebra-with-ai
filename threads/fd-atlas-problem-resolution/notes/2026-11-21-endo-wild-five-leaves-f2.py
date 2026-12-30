"""Check the five-leaf functor by full Hom equations over F2 (Python 3)."""

# Five different irreducibles: T+1, T²+T+1, T³+T+1, T³+T²+1, T⁴+T+1.
POLYNOMIALS = (0b11, 0b111, 0b1011, 0b1101, 0b10011)


def five_leaves(pair):
    x, y = pair  # Endomorphisms are given by columns encoded as bit sets.
    n = len(x)
    size = n * (2 + sum(f.bit_length() - 1 for f in POLYNOMIALS))
    b, h = [0] * size, [0] * size
    offset = 2 * n
    for leaf, f in enumerate(POLYNOMIALS):
        degree = f.bit_length() - 1
        for j in range(n):
            unit = 1 << j
            marked = (unit, unit << n, unit | (unit << n),
                      unit | (x[j] << n), unit | (y[j] << n))
            start = offset + degree * j
            h[start] = marked[leaf]  # constant coefficient functional
            for i in range(degree):
                product = 1 << (i + 1)
                if product & (1 << degree):
                    product ^= f
                b[start + i] = product << start
        offset += degree * n
    assert not any(apply(b, column) or apply(h, column) for column in h)
    return b, h


def apply(columns, vector):
    result = 0
    while vector:
        bit = vector & -vector
        result ^= columns[bit.bit_length() - 1]
        vector ^= bit
    return result


def hom_dimension(source, target):
    # Unknown entries g[i,j] have bit number i + m*j; impose gA = Bg.
    n, m = len(source[0]), len(target[0])
    pivots = {}
    for a, b in zip(source, target):
        for j in range(n):
            for i in range(m):
                row = 0
                for k in range(n):
                    if a[j] >> k & 1:
                        row ^= 1 << (m * k + i)
                for k in range(m):
                    if b[k] >> i & 1:
                        row ^= 1 << (m * j + k)
                while row:
                    pivot = row.bit_length() - 1
                    if pivot not in pivots:
                        pivots[pivot] = row
                        break
                    row ^= pivots[pivot]
    return n * m - len(pivots)


if __name__ == "__main__":
    modules = [([0], [0]), ([1], [0]), ([0, 1], [0, 0]),
               ([0, 1], [2, 0])]
    images = [five_leaves(module) for module in modules]
    for i, source in enumerate(modules):
        dims = [hom_dimension(source, target) for target in modules]
        assert dims == [hom_dimension(images[i], target) for target in images]
        print(*dims)
