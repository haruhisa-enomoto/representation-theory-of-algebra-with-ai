"""Determinant strata and the Laurent syzygy return for the four-axis class space.

All calculations are exact. Two rational QPA samples select proposed Laurent
matrices; the polynomial identities and unit pivots prove them over Z[t,t^-1].
Run from the repository with uv run python verify_return_class_strata.py.
"""

from pathlib import Path
import sys, json
from fractions import Fraction
from collections import defaultdict
from functools import cache
from importlib.metadata import version
import numpy as np
import qpa
from sympy import Matrix
from sympy.polys.domains import QQ
from sympy.polys.matrices import DomainMatrix

root = next(
    p
    for p in Path(__file__).resolve().parents
    if (p / "lib/four_axis_integral_qpa.py").is_file()
)
sys.path.insert(0, str(root))
from lib.four_axis_integral_qpa import generator_models, realize
from lib.four_axis_qpa import four_axis


def drop(src, el):
    d, aa = src
    keep = [i for i in range(len(d)) if i != el]
    return [d[i] for i in keep], [
        {
            (keep.index(i), keep.index(j)): v
            for (i, j), v in a.items()
            if i != el and j != el
        }
        for a in aa
    ]


n, s = generator_models()
K = s[13]
Y = drop(K, 6)
GY = drop(K, 8)


def model(axis, t):
    ms = [K, Y, GY]
    off = [0, 9, 17]
    tops = [off[j] + k for j in range(3) for k in range(3)]
    keep = tops + [x for x in range(25) if x not in tops and x != 8]
    coefficients = {9 + 5: 1, 9 + axis: t, 17 + axis: 1}
    aa = [{} for _ in range(4)]
    for j, (d, arr) in enumerate(ms):
        for h, ar in enumerate(arr):
            for (i, b), v in ar.items():
                i += off[j]
                b += off[j]
                entries = (
                    [(z, -w) for z, w in coefficients.items()] if b == 8 else [(b, 1)]
                )
                for z, w in entries:
                    key = (keep.index(i), keep.index(z))
                    aa[h][key] = aa[h].get(key, 0) + v * w
    return [0] * 24, aa


terms = [
    [[3, 0], [4, 0], [5, 0], [6, 0], [14, 4], [15, 4]],
    [
        [0, 31],
        [0, 32],
        [0, 36],
        [0, 38],
        [7, 31],
        [7, 32],
        [8, 31],
        [8, 32],
        [13, 90],
        [13, 92],
        [13, 93],
        [14, 242],
        [14, 244],
        [15, 241],
        [15, 245],
    ],
]
zero = ()
one = (((0, 0), 1),)


@cache
def plus(a, b):
    d = dict(a)
    for i, v in b:
        d[i] = d.get(i, 0) + v
        if not d[i]:
            del d[i]
    return tuple(sorted(d.items()))


@cache
def negative(a):
    return tuple((i, -v) for i, v in a)


@cache
def product(a, b):
    if not a or not b:
        return zero
    if a == one:
        return b
    if b == one:
        return a
    if len(a) == 1:
        d, v = a[0]
        return tuple(((d[0] + i[0], d[1] + i[1]), v * c) for i, c in b)
    out = zero
    for i, c in a:
        out = plus(out, product(((i, c),), b))
    return out


def scalar(i):
    return (((0, 0), i),) if i else zero


def unit(p):
    return len(p) == 1 and abs(p[0][1]) == 1


def matrix_product(a, b):
    by = defaultdict(list)
    for (k, j), v in b.items():
        by[k].append((j, v))
    out = {}
    for (i, k), u in a.items():
        for j, v in by[k]:
            q = (i, j)
            z = plus(out.get(q, zero), product(u, v))
            if z:
                out[q] = z
            elif q in out:
                del out[q]
    return out


def rows(m):
    out = defaultdict(dict)
    for (i, j), v in m.items():
        out[i][j] = v
    return list(out.values())


def rank(m, wanted=None):
    if wanted == 0:
        return 0
    pending = sorted(m, key=len)
    pivots = {}
    while pending:
        again = []
        last = len(pivots)
        for orig in pending:
            r = orig.copy()
            while r:
                p = min(
                    (pivots[k] for k in r if k in pivots),
                    key=lambda x: x[0],
                    default=None,
                )
                if p is None:
                    break
                order, k, w = p
                c = negative(r[k])
                for j, x in w.items():
                    q = plus(r.get(j, zero), product(c, x))
                    if q:
                        r[j] = q
                    else:
                        r.pop(j, None)
            if not r:
                continue
            k = next((k for k, v in r.items() if unit(v)), None)
            if k is None:
                again.append(r)
            else:
                degree, c = r[k][0]
                if degree != (0, 0) or c != 1:
                    r = {j: product((((-degree[0], -degree[1]), c),), v) for j, v in r.items()}
                pivots[k] = (len(pivots), k, r)
                if len(pivots) == wanted:
                    return wanted
        if again and last == len(pivots):
            raise ArithmeticError(
                (
                    last,
                    wanted,
                    len(again),
                    [
                        (i, [(j, str(v)[:80]) for j, v in list(r.items())[:4]])
                        for i, r in enumerate(again[:3])
                    ],
                )
            )
        pending = again
    return len(pivots)


def hom_equations(s, t):
    n, aa = s
    m, bb = t
    out = defaultdict(dict)

    def add(eq, k, v):
        r = out[eq]
        v = plus(r.get(k, zero), v)
        if v:
            r[k] = v
        else:
            r.pop(k, None)

    for h in range(4):
        for (i, k), u in aa[h].items():
            for j in range(m):
                add((h, i, j), k * m + j, u)
        for (k, j), v in bb[h].items():
            for i in range(n):
                add((h, i, j), i * m + k, negative(v))
    return [r for r in out.values() if r]


def as_mat(x):
    return np.array(
        [[Fraction(int(c.numerator), int(c.denominator)) for c in row] for row in x],
        dtype=object,
    )


def stat(t, axis=4, partner=None):
    a = four_axis(field=qpa.Field.rational())
    m = model(axis, t)
    other = model(axis, partner) if partner is not None else m
    g = other[0], other[1][2:] + other[1][:2]
    os = [realize(a, x) for x in s[:14] + [m, g]]
    k = os[0].top()
    u = k
    data = {}
    for step, pair in enumerate(terms):
        dom = qpa.MatrixModule.direct_sum([os[i] for i, j in pair])
        fs = [
            p.compose(os[i].hom_basis_to(u)[j])
            for p, (i, j) in zip(dom.direct_sum_projections(), pair)
        ]
        f = fs[0]
        for b in fs[1:]:
            f = f.add(b)
        inc = f.kernel_inclusion()
        kernel = inc.source
        assert all(
            x.hom_dimension_to(u)
            == sum(x.hom_dimension_to(os[i]) for i, j in pair)
            - x.hom_dimension_to(kernel)
            for x in os
        )
        data[f"f{step}"] = as_mat(f.underlying_linear_matrix())
        data[f"i{step}"] = as_mat(inc.underlying_linear_matrix())
        for h, ar in enumerate(kernel.arrow_matrices):
            data[f"a{step}{h}"] = as_mat(ar)
        u = kernel
    ls = [as_mat(f.underlying_linear_matrix()) for f in k.hom_basis_to(u)]
    rs = [as_mat(f.underlying_linear_matrix()) for f in u.hom_basis_to(k)]
    for idx, (i, j) in enumerate([(18, 33), (39, 25)]):
        data[f"l{idx}"] = ls[i]
        data[f"r{idx}"] = rs[j]
    return data


def lift(a, b):
    """Propose an integral Laurent monomial from values at (1,1) and (2,3)."""
    if not a and not b:
        return zero
    for d in (-1, 0, 1):
        for e in (-1, 0, 1):
            if a.denominator == 1 and b == a * Fraction(2) ** d * Fraction(3) ** e:
                return (((d, e), int(a)),)
    raise ArithmeticError((a, b))


def model_poly(m1, m2):
    d, aa = m1
    _, bb = m2
    return len(d), [
        {
            k: lift(Fraction(p.get(k, 0)), Fraction(q.get(k, 0)))
            for k in set(p) | set(q)
            if p.get(k, 0) or q.get(k, 0)
        }
        for p, q in zip(aa, bb)
    ]


def interp(a, b):
    assert a.shape == b.shape
    return {
        tuple(ij): lift(a[tuple(ij)], b[tuple(ij)])
        for ij in np.argwhere((a != 0) | (b != 0))
    }


def sum_mod(ms):
    n = 0
    ar = [{} for _ in range(4)]
    for d, aa in ms:
        for h, arr in enumerate(aa):
            ar[h].update({(i + n, j + n): v for (i, j), v in arr.items()})
        n += d
    return n, ar


def checkmor(s, f, t):
    for aa, bb in zip(s[1], t[1]):
        assert matrix_product(aa, f) == matrix_product(f, bb)


def tor(axis=4, independent=False):
    # QPA is used for basis selection only. Every interpolated map and differential
    # below has its polynomial identities checked independently of the sample points.
    first = stat(1, axis)
    second = stat(2, axis, 3 if independent else 2)
    P = {k: interp(a, second[k]) for k, a in first.items()}
    os = [model_poly(m, m) for m in s[:14]]
    e = model_poly(model(axis, 1), model(axis, 2))
    other = model_poly(model(axis, 1), model(axis, 3)) if independent else e
    os += [e, (other[0], other[1][2:] + other[1][:2])]
    sim = (1, [{} for h in range(4)])
    last = sim
    fam = s[:14] + [model(axis, 1)]
    fam = fam + [(fam[-1][0], fam[-1][1][2:] + fam[-1][1][:2])]
    alg = four_axis(field=qpa.Field.rational())
    test = [realize(alg, m) for m in fam]
    h = {}
    for i, src in enumerate(os):
        for j in {j for pair in terms for j, h in pair}:
            tgt = os[j]
            h[i, j] = src[0] * tgt[0] - rank(hom_equations(src, tgt))
            assert h[i, j] == test[i].hom_dimension_to(test[j])
    last_h = [src[0] - rank(hom_equations(src, sim)) for src in os]
    records = []
    for step, pair in enumerate(terms):
        kernel = (first[f"i{step}"].shape[0], [P[f"a{step}{h}"] for h in range(4)])
        sub, quot = P[f"i{step}"], P[f"f{step}"]
        dom = sum_mod([os[i] for i, j in pair])
        checkmor(kernel, sub, dom)
        checkmor(dom, quot, last)
        assert not matrix_product(sub, quot)
        assert rank(rows(sub), kernel[0]) == kernel[0]
        assert rank(rows(quot), last[0]) == last[0]
        assert dom[0] == kernel[0] + last[0]
        UU = realize(
            alg,
            (
                [0] * kernel[0],
                [{k: sum(v for e, v in x) for k, x in aa.items()} for aa in kernel[1]],
            ),
        )
        for i, src in enumerate(os):
            expected = test[i].hom_dimension_to(UU)
            eq = hom_equations(src, kernel)
            assert sum(h[i, j] for j, pos in pair) - expected == last_h[i]
            last_h[i] = expected
            desired = src[0] * kernel[0] - expected
            assert rank(eq) == desired, (step, i, desired)
        records.append(
            dict(
                target_dimension=last[0],
                kernel_dimension=kernel[0],
                domain_dimension=dom[0],
                Hom_into_kernel=list(last_h),
            )
        )
        last = kernel
    for i in range(2):
        u, v = P[f"l{i}"], P[f"r{i}"]
        checkmor(sim, u, last)
        checkmor(last, v, sim)
        for j in range(2):
            assert matrix_product(u, P[f"r{j}"]) == ({(0, 0): one} if i == j else {})
    return dict(steps=records, split_k_copies=2)


def graded_coords(axis, t):
    m = model(axis, t)
    d = K[0] + Y[0] + ([(v + 2) % 3 for v in GY[0]] if axis == 4 else GY[0])
    top = [0, 1, 2, 9, 10, 11, 17, 18, 19]
    keep = top + [x for x in range(25) if x not in top and x != 8]
    m = ([d[i] for i in keep], m[1])
    # j=2, t=0, with the adjusted gY-top shift; j=1 all parameter values.
    for h, ar in enumerate(m[1]):
        for (i, j), v in ar.items():
            assert not v or (m[0][j] - m[0][i]) % 3 == [1, 1, 2, 2][h]
    g = ([(-v) % 3 for v in m[0]], m[1][2:] + m[1][:2])
    return [x for i, x in enumerate(s[:14]) if i != 2] + [m, g]


def graded_determinant(axis, parameter, independent=False):
    a = graded_coords(axis, parameter)
    b = graded_coords(axis, 2 * parameter)
    if independent:
        b[-1] = graded_coords(axis, 3 * parameter)[-1]
    poly = [model_poly(x, y) for x, y in zip(a, b)]
    omega = QQ.cyclotomic_field(3)
    z = omega.unit
    ev = []
    for (d, _), src in zip(a, poly):
        row = []
        for (e, _), tgt in zip(a, poly):
            eqs = hom_equations(src, tgt)
            separates = [[] for _ in range(3)]
            for eq in eqs:
                shifts = {(e[j % len(e)] - d[j // len(e)]) % 3 for j in eq}
                assert len(shifts) == 1
                separates[shifts.pop()].append(eq)
            dims = [
                sum((j - i) % 3 == h for i in d for j in e) - rank(separates[h])
                for h in range(3)
            ]
            row.append(sum((v * z**h for h, v in enumerate(dims)), omega.zero))
        ev.append(row)
    return int(omega.to_sympy(DomainMatrix(ev, (len(ev), len(ev)), omega).det()))


from lib.four_axis_cubic_qpa import integral_hom_dimension


def glue(ms, src, dst):
    d = []
    aa = [{} for i in range(4)]
    for dd, ar in ms:
        off = len(d)
        d.extend(dd)
        for h, arr in enumerate(ar):
            for (i, j), v in arr.items():
                key = (off + i, dst if off + j == src else off + j)
                aa[h][key] = aa[h].get(key, 0) + (-v if off + j == src else v)
    assert d[src] == d[dst]
    return drop((d, aa), src)


def one_sided():
    v = glue([K, Y], 8, 9 + 5)
    ms = [m for i, m in enumerate(s[:14]) if i != 2] + [GY, v]
    F = QQ.cyclotomic_field(3)
    w = F.unit
    ev = [
        [
            sum((integral_hom_dimension(a, b, j) * w**j for j in range(3)), F.zero)
            for b in ms
        ]
        for a in ms
    ]
    return int(F.to_sympy(DomainMatrix(ev, (len(ms), len(ms)), F).det()))


def weights_and_coordinates():
    # Matrix entries here are from the already certified integral Hom model.
    from lib.four_axis_integral_qpa import equations, integral_rank

    point = ([0], [{} for _ in range(4)])
    fixed = s[:14] + [Y, GY, point]
    hom = []
    for x in fixed:
        row = []
        for y in fixed:
            v, eq = equations(x, y)
            row.append(v - integral_rank(eq))
        hom.append(row)
    H = Matrix(hom)
    data = []
    for base, Q in [
        (list(range(14)), [13, 14, 15]),
        (list(range(14)) + [15], [13, 14]),
        (list(range(14)) + [14, 15], [13]),
    ]:
        C = H.extract(base, base)
        c = Matrix([sum(H[i, j] for j in Q) - H[i, 16] for i in base])
        w = C.inv() * c
        const = (
            1
            + sum(H[i, j] for i in Q for j in Q)
            - sum(H[i, 16] for i in Q)
            - sum(w[j] * sum(H[i, x] for i in Q) for j, x in enumerate(base))
        )
        data.append(
            dict(
                base=base,
                base_determinant=int(C.det()),
                weights=list(map(int, w)),
                constant=int(const),
            )
        )
    assert [x["constant"] for x in data] == [-1, 0, 1]
    return data


def parameter_surface(axis):
    """Test the endomorphism-space ranks on both axes and their complement."""
    old = [model_poly(m, m) for m in s[:14]]
    reference = None
    for t, u in ((0, 0), (1, 0), (0, 1), (1, 1)):
        first = model_poly(model(axis, t), model(axis, 2*t))
        second = model_poly(model(axis, u), model(axis, 3*u))
        models = old + [first, (second[0], second[1][2:] + second[1][:2])]
        dimensions = {(i, j): src[0]*dst[0] - rank(hom_equations(src, dst))
                      for i, src in enumerate(models) for j, dst in enumerate(models)
                      if i >= len(old) or j >= len(old)}
        if reference is None:
            reference = dimensions
        assert dimensions == reference
    return {"nonconstant_Hom_blocks": len(reference),
            "sum_of_their_dimensions": sum(reference.values()), "strata": 4}


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--independent-parameters", action="store_true")
    if parser.parse_args().independent_parameters:
        recurrence = tor(independent=True)
        cubic = graded_determinant(3, 1, independent=True)
        assert cubic == 28
        print(json.dumps({"Laurent_variables": 2, "paired_cubic": cubic,
                          "constant_Hom_profiles": [parameter_surface(axis) for axis in (3, 4)],
                          "returns": recurrence}, indent=1))
        raise SystemExit
    bounds = [
        graded_determinant(3, 1),
        graded_determinant(3, 0),
        graded_determinant(4, 0),
        one_sided(),
    ]
    assert bounds == [28, 28, 10, 2]
    print(
        json.dumps(
            dict(
                qpa_rust=version("qpa-rust"),
                weight_rows=weights_and_coordinates(),
                pair_and_boundary_cubic_evaluations=bounds,
                Laurent_return=tor(4),
            ),
            indent=1,
        )
    )
