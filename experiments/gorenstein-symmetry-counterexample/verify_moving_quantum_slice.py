"""All simple-mark corrections for one quantum point and its adjacent pair."""

import argparse
import importlib.metadata
import json
from pathlib import Path

import qpa
import sympy as sp


# Write vertices as multiples of d=(1,1). Then v=(1,0)=4d and v+d=5d.
def full(t, points, simples):
    def perm(step):
        return sp.Matrix(6, 6, lambda i, j: int((i - j) % 6 == step % 6))

    n = len(points) + len(simples)
    one = sp.eye(6)
    c = (one + t * perm(4)) * (one + t * perm(1)) ** 2

    def upper(s):
        p = (one + s * perm(4)) * (one + s * perm(1))
        return sp.Matrix.hstack(
            *([p[:, g] for g, a in points] + [one[:, j] for j in simples])
        )

    a = upper(t)
    b = sp.zeros(n)
    for i, (g, mu) in enumerate(points):
        for j, (h, lam) in enumerate(points):
            for shift, degree, want in [
                (0, 0, mu == lam),
                (4, 1, mu == lam + 2),
                (1, 1, True),
                (5, 2, True),
            ]:
                if want and (g - h) % 6 == shift:
                    b[i, j] += t**degree
        for j, k in enumerate(simples, len(points)):
            b[i, j] = int(g == k)
            b[j, i] = t**2 * int((k - g) % 6 == 5)
    for i in range(len(points), n):
        b[i, i] = 1
    return c.row_join(a).col_join((t**3 * upper(1 / t).T).row_join(b))


def witness(m, q):
    for j in range(6, m.cols):
        for i in range(m.rows):
            x = m[i, j]
            if int(sp.denom(x)).bit_count() != 1:
                return [i, j, str(x)]
    return None


def chk(points, simples):
    t = sp.Rational(2)
    a, b = full(t, points, simples), full(1 / t, points, simples)
    return witness(a.inv() * b.T, 2), witness(a.T.inv() * b, 2)


def native_algebra():
    steps = {"x": 4, "y": 1, "z": 1}
    arrows = [
        (str(i), str((i + k) % 6), f"{a}{i}")
        for i in range(6)
        for a, k in steps.items()
    ]
    quiver = qpa.Quiver([str(i) for i in range(6)], arrows)
    path = qpa.PathAlgebra(qpa.Field.rational(), quiver)

    def word(i, a, b):
        return path.element(quiver.path([f"{a}{i}", f"{b}{(i + steps[a]) % 6}"]))

    relations = []
    for i in range(6):
        relations.extend(word(i, a, a) for a in steps)
        for a, b in [("x", "y"), ("y", "z"), ("z", "x")]:
            relations.append(
                word(i, a, b) + word(i, b, a).scale_left(path.field.element(2))
            )
    return path.quotient(relations)


def native_checks():
    r = native_algebra()
    ps, simples = r.indecomposable_projectives(), r.simple_modules()
    assert int(r.dimension()) == 48

    def point(g, slope):
        top = ps[g].minimal_generating_set()[0]
        y, z = [top.act_by(r.path(r.quiver.path([f"{a}{g}"]))) for a in "yz"]
        if slope == "infinity":
            relation = z
        else:
            lam = sp.Rational(slope)
            relation = y.add(
                z.scale_left(r.field.element(int(sp.numer(lam)), int(sp.denom(lam))))
            )
        return ps[g].subrepresentation_inclusion([relation]).cokernel()

    base = point(0, 1)
    successor = point(1, sp.Rational(1, 2))
    assert base.first_syzygy().isomorphic_to(successor)

    def stable(u, v):
        return u.hom_dimension_to(v) - len(u.hom_factoring_through_projectives_to(v))

    for exponent in range(-4, 5):
        for g in range(6):
            source = point(g, sp.Rational(2) ** exponent)
            wanted = int((exponent, g) in [(0, 0), (2, 4), (-1, 1), (1, 5)])
            assert stable(source, base) == wanted
            assert source.first_syzygy().isomorphic_to(
                point((g + 1) % 6, sp.Rational(2) ** (exponent - 1))
            )
    for slope in (0, "infinity"):
        for g in range(6):
            fixed = point(g, slope)
            assert stable(fixed, base) == stable(base, fixed) == 0
    for n in range(6):
        omega = point(n, sp.Rational(2) ** (-n))
        cosyzygy = point((-n) % 6, sp.Rational(2) ** n)
        assert [stable(omega, s) for s in simples] == [int(j == n) for j in range(6)]
        assert [stable(s, cosyzygy) for s in simples] == [
            int((j + n) % 6 == 5) for j in range(6)
        ]

    def degree(j):
        return {(j + h) % 6: d for h, d in [(0, 0), (4, 1), (1, 1), (5, 2)]}

    entries = [(base, degree(0)), (successor, degree(1))] + [
        (s, {i: 0}) for i, s in enumerate(simples)
    ]
    expected = full(sp.Rational(2), [(0, 0), (1, -1)], list(range(6)))
    for i, (u, ud) in enumerate(entries, 6):
        for j, (v, vd) in enumerate(entries, 6):
            groups = {}
            homs = u.hom_basis_to(v)
            for k in ud.keys() & vd.keys():
                cols = [sp.Rational(str(f.vertex_matrices[k][0][0])) for f in homs]
                if any(cols):
                    groups.setdefault(vd[k] - ud[k], []).append(cols)
            value = sum(
                sp.Rational(2) ** delta * sp.Matrix(rows).rank()
                for delta, rows in groups.items()
            )
            assert value == expected[i, j]
    all_modules = ps + [e[0] for e in entries]
    assert full(sp.Rational(1), [(0, 0), (1, -1)], list(range(6))) == sp.Matrix(
        [[a.hom_dimension_to(b) for b in all_modules] for a in all_modules]
    )


def run():
    native_checks()
    cases = {}
    for label, points in [
        ("one_point", [(0, 0)]),
        ("point_and_its_syzygy", [(0, 0), (1, -1)]),
    ]:
        all_witnesses = []
        for mask in range(64):
            simples = [j for j in range(6) if mask & (1 << j)]
            a, b = chk(points, simples)
            assert a is not None and b is not None
            all_witnesses.append([a, b])
        cases[label] = all_witnesses
    return {
        "field": "Q",
        "parameter_q": 2,
        "qpa_rust": importlib.metadata.version("qpa-rust"),
        "sympy": sp.__version__,
        "old_vertices": "g in Z/6, y,z add 1, x adds 4; paths in traversal order",
        "order": "old projectives, then U(0,1), then U(1,1/2) if selected, then selected simples in ascending order",
        "mask": "row index is simple mask, bit j selects S_j",
        "witness": "each [right,opposite] pair gives [full row,full column,reduced rational of graded Cartan transition at 2]",
        "both_infinite": 128,
        "cases": cases,
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    g = p.add_mutually_exclusive_group()
    g.add_argument("--output", type=Path)
    g.add_argument("--verify", type=Path)
    args = p.parse_args()
    result = run()
    if args.output:
        args.output.write_text(json.dumps(result, separators=(",", ":")) + "\n")
    elif args.verify:
        assert result == json.loads(args.verify.read_text())
        print(
            "Verified both infinite regular dimensions for all 128 moving-point/simple corrections."
        )
    else:
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
