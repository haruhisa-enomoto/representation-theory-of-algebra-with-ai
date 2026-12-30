"""Small exact Cartan tests for the return cover of the all-shifted triple."""

import argparse
import json
from pathlib import Path

import sympy as sp


def truncation(point, h, weights, t):
    others = [w - weights[point] for j, w in enumerate(weights) if j != point]
    layers = [
        sum(t ** (i * others[0] + (n - i) * others[1]) for i in range(n + 1))
        for n in range(h)
    ]
    hmat = sp.Matrix(h, h, lambda i, j: sum(layers[max(0, i - j) : i + 1]))
    dual = sp.Matrix(
        [
            sum(
                t ** (-i * others[0] - (n - i) * others[1])
                for n in range(a + 1)
                for i in range(n + 1)
            )
            for a in range(h)
        ]
    )
    fiber = sp.Matrix([t ** ((2 - k) * weights[point]) for k in range(3)])
    return hmat, fiber * dual.T, dual[-1]


def old(weights, t):
    v = [t**w for w in weights]
    p = sum(v)
    h2 = sum(v[i] * v[j] for i in range(3) for j in range(i, 3))
    return sp.Matrix([[1, p, h2], [0, 1, p], [0, 0, 1]])


def blocks(heights, weights, t):
    hmat = []
    u = []
    for j, h in enumerate(heights):
        part, fiber, _ = truncation(j, h, weights, t)
        hmat.append(part)
        u.append(fiber)
    return sp.diag(*hmat), sp.Matrix.hstack(*u)


def full(heights, weights, t, z):
    # Primitive labels in each sheet: F's three, B's three, then each tower.
    counts = [6 + sum(sheet) for sheet in heights]
    starts = [sum(counts[:s]) for s in range(len(counts))]
    c = sp.zeros(sum(counts))
    b = old(weights, t)
    bstar = old(weights, 1 / t).T
    for s, sheet in enumerate(heights):
        a = starts[s]
        n = starts[(s + 1) % len(counts)]
        m = sum(sheet)
        f, nf = slice(a, a + 3), slice(n, n + 3)
        duplicate = slice(a + 3, a + 6)
        e = slice(a + 6, a + 6 + m)
        h, u = blocks(sheet, weights, t)
        _, ud = blocks(sheet, weights, 1 / t)
        c[f, f] += b
        c[f, nf] += z * bstar
        c[f, duplicate] += b
        c[duplicate, nf] += z * bstar
        c[duplicate, duplicate] += b
        c[f, e] += u
        c[e, nf] += z * ud.T
        c[e, e] += h
    return c


def reduced(heights, t, z):
    counts = [3 + h for h in heights]
    c = sp.zeros(sum(counts))
    for s, h in enumerate(heights):
        a = sum(counts[:s])
        n = sum(counts[: (s + 1) % len(counts)])
        b = slice(a, a + 3)
        e = slice(a + 3, a + 3 + h)
        hs, us = blocks([h], [0, 1, 1], t)
        _, ud = blocks([h], [0, 1, 1], 1 / t)
        c[b, b] = old([0, 1, 1], t)
        c[b, e] = us
        c[e, e] = hs
        c[e, slice(n, n + 3)] = z * ud.T
    return c


def primitive_tests():
    records = []
    weights = [0, 1, 1]
    for heights in [[1], [2], [1, 2], [1, 2, 3]]:
        t = sp.Rational(3, 2)
        z = sp.Integer(-2)
        usq = (1 - t) ** 2
        c = reduced(heights, t, z)
        star = reduced(heights, 1 / t, 1 / z).T
        rhs_left = c.inv() * star
        rhs_right = star * c.inv()
        denom = 1 - z ** len(heights) * usq ** len(heights) * sp.prod(
            truncation(0, h, weights, t)[2] for h in heights
        )
        values = []
        pos = 0
        for b, h in enumerate(heights):
            jet = slice(pos + 3, pos + 3 + h)
            label = pos + 3
            hb, u = blocks([h], weights, t)
            hd, ud = blocks([h], weights, 1 / t)
            ds = u[0, :]
            dd = ud[0, :].T
            left = (ds * rhs_left[jet, label])[0]
            right = (rhs_right[label, jet] * dd)[0]
            predicted_left = (ds * hb.inv() * hd.T)[0, 0] - usq * ds[-1] * ds[0]
            predicted_right = hd.T[0, -1] - usq * dd[0] * ds[-1]
            assert left * denom == predicted_left
            assert right * denom == predicted_right
            values.append(
                dict(sheet=b, shortest_jet=label, left=str(left), right=str(right))
            )
            pos += 3 + h
        records.append(
            dict(
                heights=heights,
                t=str(t),
                z=str(z),
                denominator=str(denom),
                values=values,
            )
        )
    return records


def calculate():
    z = sp.Symbol("z")
    records = []
    for heights, weights in [
        ([[1]], [0, 1, 1]),
        ([[2]], [0, 1, 1]),
        ([[1, 2], [2, 1]], [0, 1, 3]),
    ]:
        for t in [sp.Integer(2), sp.Rational(3, 2)]:
            periods = len(heights)
            predicted = sp.S.One
            for j in range(len(heights[0])):
                ej = sp.prod(
                    1 - t ** (w - weights[j]) for k, w in enumerate(weights) if k != j
                )
                jets = sp.prod(truncation(j, row[j], weights, t)[2] for row in heights)
                predicted *= 1 - z**periods * ej**periods * jets
            predicted = sp.Poly(predicted, z)
            # The bound below is independent of the proposed factorization:
            # only three columns per sheet contain a crossing factor.
            degree_bound = 3 * periods
            observations = []
            for k in range(degree_bound + 1):
                actual = full(heights, weights, t, k).det(method="domain-ge")
                assert actual == predicted.eval(k), (heights, t, k, actual, predicted)
                observations.append(str(actual))
            records.append(
                dict(
                    heights=heights,
                    weights=weights,
                    t=str(t),
                    polynomial=str(predicted.as_expr()),
                    values_at_successive_integers=observations,
                )
            )
    return dict(determinants=records, primitive_cycles=primitive_tests())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    data = calculate()
    render = json.dumps(data, indent=2) + "\n"
    if args.output:
        args.output.write_text(render)
    if args.verify:
        assert data == json.loads(args.verify.read_text())
    if not args.output and not args.verify:
        print(render, end="")


if __name__ == "__main__":
    main()
