"""Verify all the Laurent Cartan identities for cubic bundle and point configurations."""

import sympy as s

G = s.Matrix([[1, 3, 6], [0, 1, 3], [0, 0, 1]])


def data(degrees, b, ranks):
    m = len(degrees)
    r = s.Matrix(list(ranks) + [0] * b)
    d = s.Matrix(list(degrees) + [1] * b)
    u = s.Matrix.hstack(*[s.Matrix([x, x - 3 * a, x - 6 * a]) for x, a in zip(d, r)])
    k = G.inv() * u
    h = s.eye(m + b)
    for i in range(m):
        for j in range(i + 1, m):
            h[i, j] = r[i] * d[j] - r[j] * d[i]
        for j in range(m, m + b):
            h[i, j] = r[i]
    return k, h, r, d


def proper(degrees, b, ranks):
    k, h, r, d = data(degrees, b, ranks)
    hi = h.inv()
    w = hi * r
    slope = (r.T * w)[0]
    if slope != 0:
        return dict(s=slope)
    y = h.T * hi + 9 * r * r.T * hi
    ans = dict(s=slope, y_pole=(h.T * w + r), p_res=k.T * G.T * G.inv() + y * k.T)
    return ans


def complete(degrees, b, ranks):
    """Directly certify both reciprocal inclusions, Laurent-polynomial by interpolation after clearing z."""
    k, h, _, _ = data(degrees, b, ranks)
    n = h.rows
    a = s.zeros(3)
    u = s.zeros(3, n)
    v = s.zeros(n, 3)

    def c(z):
        return s.BlockMatrix(
            [[G, a, z * G, G * k], [G, G, a, u], [a, G, G, u], [v, v, z * k.T * G, h]]
        ).as_explicit()

    def x(v):
        return c(1 / v).T * c(v).inv()

    # P^0, P^1, P^2 and y of each successful proper row are constant;
    # the following exact coefficient check tests all ordinary and proper rows together.
    samples = [s.Integer(1), s.Integer(2)]
    x1, x2 = [x(q) for q in samples]
    m1 = 2 * (x1 - x2)
    m0 = x1 - m1
    assert all(a.is_Integer for a in [*m0, *m1])
    c0, c1 = c(0), c(1) - c(0)
    assert m1 * c0 == c1.T
    assert m0 * c0 + m1 * c1 == c0.T
    assert m0 * c1 == s.zeros(c0.rows)
    return m0.rows


if __name__ == "__main__":
    profiles = [
        ([1, 1, 1], [-2, -1, 0], 12),
        ([1, 1], [-2, 0], 13),
        ([1, 3, 3, 1], [0, 4, 5, 3], 23),
        ([1, 2, 4, 2, 1], [0, 1, 3, 3, 3], 22),
    ]
    # Distinct degree-one line bundles have zero Hom between them. The same
    # matrix formula applies when intermediate degrees coincide.
    for middle_count in range(14):
        degrees = [0] + [1] * middle_count + [2]
        profiles.append(([1] * len(degrees), degrees, 13 - middle_count))
    for ranks, degrees, expected_count in profiles:
        for count in (0, 1, expected_count):
            result = proper(degrees, count, ranks)
            assert result["s"] == 0 and not any(result["y_pole"])
            expected = [(count - expected_count) * rank for rank in ranks] + [0] * count
            assert list(result["p_res"][:, 0]) == expected
        print(
            "Point count",
            expected_count,
            "verified rows",
            complete(degrees, expected_count, ranks),
        )
