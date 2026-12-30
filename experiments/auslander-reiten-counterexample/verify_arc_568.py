"""Check a subbimodule filtration in the exact 808-dimensional crossing."""

from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import product
from pathlib import Path
import argparse
from functools import cache
import json

import qpa


def number(x):
    return Fraction(int(x.numerator), int(x.denominator))


def kernel_tables(source):

    data = json.loads(source.read_text())
    names = ["ee", "ep", "pe", "pp"]
    raw = data["A_basis"]
    ab = [tuple(b) for b in data["B_basis"]]
    tb = {tuple(b) for b in data["quotient_basis"]}
    field = qpa.Field.rational()
    point = qpa.PathAlgebra(field, qpa.Quiver(["v"], []))
    path = qpa.PathAlgebra(
        field,
        qpa.Quiver(["e", "p"], [("e", "e", "x"), ("e", "e", "y"), ("e", "p", "m")]),
    )
    x, y, m = [path.generator(a) for a in "xym"]
    alg = path.quotient(
        [x * x, y * y, y * x - (x * y).scale_left(field.element(2)), y * m - x * m]
    )
    basis = alg.canonical_basis_object()
    ba = basis.basis_vectors
    words = [
        "".join(a.name for a in z.representative.terms[0][0].walk_or_vertex())
        for z in ba
    ]
    assert words == raw
    els = dict(zip(words, ba))

    def frozen(x):
        return tuple(map(frozen, x)) if isinstance(x, list) else x

    c2 = list(map(frozen, data["resolution_basis"][2]))
    c3 = list(map(frozen, data["resolution_basis"][3]))
    ds = {(i, j): Fraction(q) for i, j, q in data["differentials"][3]["entries"]}

    def edge(w):
        return ("p" if w == "p" else "e", "p" if w in ("p", "xm", "m") else "e")

    def sides(b):
        a, c = edge(b[0])
        t, d = edge(b[1])
        return a + t, c + d

    def relative_sides(z):
        i, j, a, b = z

        def one(x):
            return ("e", edge(x[2])[1]) if x[0] == "u" else (edge(x[1])[0], "p")

        left_first, right_first = edge(a) if i < 0 else one(a)
        t, d = one(b)
        return left_first + t, right_first + d

    @cache
    def times(a, b):
        return {
            w: number(t)
            for t, w in zip(basis.coefficients(els[a] * els[b]), words)
            if not t.is_zero
        }

    @cache
    def prodB(a, b):
        return {
            (c, d): t * u
            for c, t in times(a[0], b[0]).items()
            for d, u in times(a[1], b[1]).items()
        }

    def oneact(side, i, x, b):
        typ, c, *extra = x
        if typ == "w":
            if side == "right":
                return {x: 1} if b == "p" else {}
            return {("w", a): v for a, v in times(b, c).items()}
        t = extra[0]
        if side == "right":
            return {("u", c, a): v for a, v in times(t, b).items()}
        ret = {}
        for a, v in times(b, c).items():
            if a in ("e", "y"):
                ret["u", a, t] = v
            else:
                assert a in ("x", "xy")
                for w, q in times("x", t).items():
                    ret["u", "y" if a == "xy" else "e", w] = (
                        v * q * Fraction(1, 2 ** (i + int(a == "xy")))
                    )
        return ret

    @cache
    def relative_act(side, z, b):
        i, j, c, d = z
        first = (
            (times(c, b[0]) if side == "right" else times(b[0], c))
            if i < 0
            else oneact(side, i, c, b[0])
        )
        second = oneact(side, j, d, b[1])
        return {
            (i, j, cc, dd): x * y for cc, x in first.items() for dd, y in second.items()
        }

    def rows(mat):
        return [[number(x) for x in v] for v in mat]

    @cache
    def vec(n):
        return point.module_from_matrices([n], [])

    def qq(x):
        x = Fraction(x)
        return field.element(x.numerator, x.denominator)

    def lin(rr, n):
        return vec(len(rr)).homomorphism_to(vec(n), [[[qq(x) for x in r] for r in rr]])

    gb = []
    ep = {}
    pr = {}
    sec = {}
    for ij in product(names, repeat=2):
        ii = [j for j, z in enumerate(c2) if relative_sides(z) == ij]
        jj = [j for j, z in enumerate(c3) if relative_sides(z) == ij]
        if not ii:
            continue
        rel = lin([[ds.get((i, j), 0) for i in ii] for j in jj], len(ii))
        co = rel.cokernel_projection()
        sv = co.left_inverse()
        ids = list(range(len(gb), len(gb) + co.range.dimension))
        gb.extend(ids)
        ep.update({g: ij for g in ids})
        for g, r in zip(ids, rows(sv.underlying_linear_matrix())):
            sec[g] = {c2[t]: a for t, a in zip(ii, r) if a}
        for t, r in zip(ii, rows(co.underlying_linear_matrix())):
            pr[c2[t]] = {g: a for g, a in zip(ids, r) if a}

    @cache
    def ga(side, g, b):
        o = defaultdict(Fraction)
        for u, t in sec[g].items():
            for v, z in relative_act(side, u, b).items():
                for h, c in pr[v].items():
                    o[h] += t * z * c
        return {h: c for h, c in o.items() if c}

    by = defaultdict(list)
    for g in gb:
        if ep[g][1] != "pp":
            by[ep[g]].append(g)
    gens = defaultdict(list)
    tops = {}
    for s, i in product(names, repeat=2):
        gg = by[s, i]
        if not gg:
            continue
        rr = []
        for b in ab:
            if b[0] in ("e", "p") and b[1] in ("e", "p"):
                continue
            a, e = sides(b)
            if a != s:
                continue
            for g in by[e, i]:
                v = ga("left", g, b)
                if v:
                    rr.append([v.get(h, 0) for h in gg])
        if rr:
            co = lin(rr, len(gg)).cokernel_projection()
            ma = (
                rows(co.left_inverse().underlying_linear_matrix())
                if co.range.dimension
                else []
            )
        else:
            ma = [[int(col == row) for col in range(len(gg))] for row in range(len(gg))]
        for j, row in enumerate(ma):
            h = (s, i, j)
            gens[i].append(h)
            tops[h] = {g: z for g, z in zip(gg, row) if z}
    coords = {}
    for a, i in product(names, repeat=2):
        gg = by[a, i]
        if not gg:
            continue
        mon = [(b, h) for h in gens[i] for b in ab if sides(b) == (a, h[0])]
        assert len(gg) == len(mon)
        rr = []
        for b, h in mon:
            vv = defaultdict(Fraction)
            for g, z in tops[h].items():
                for gg0, c in ga("left", g, b).items():
                    vv[gg0] += z * c
            rr.append([vv.get(g, 0) for g in gg])
        inv = lin(rr, len(gg)).left_inverse()
        assert inv is not None
        for g, row in zip(gg, rows(inv.underlying_linear_matrix())):
            coords[g] = {h: c for h, c in zip(mon, row) if c}

    @cache
    def right_on_top(h, b):
        o = defaultdict(Fraction)
        for g, t in tops[h].items():
            for gg, c in ga("right", g, b).items():
                if ep[gg][1] == "pp":
                    continue
                for k, z in coords[gg].items():
                    o[k] += t * c * z
        return {k: c for k, c in o.items() if c}

    def key(h, b):
        return (1, 0, "k", (h, 0), (0, b))

    kdata = {}
    end = {}
    out = {}
    for i, j in product(names, repeat=2):
        for h in gens[i]:
            for b in ab:
                if b in tb and sides(b) == (h[0], j):
                    z = key(h, b)
                    kdata[z] = h, b
                    end[z] = (4 + names.index(i), names.index(j))
    for d, b in product([0, 1], ab):
        a, c = sides(b)
        end[d, d, "b", 0, b] = (4 * d + names.index(a), 4 * d + names.index(c))
    for z, (h, b) in kdata.items():
        for c in ab:
            a, e = sides(c)
            bb = (0, 0, "b", 0, c)
            vals = {key(h, t): n for t, n in prodB(b, c).items() if t in tb}
            if vals:
                out[z, bb] = vals
            bb = (1, 1, "b", 0, c)
            vv = defaultdict(Fraction)
            for h0 in gens[a]:
                for (t, h1), q in right_on_top(h0, c).items():
                    if h1 != h:
                        continue
                    for w, u in prodB(t, b).items():
                        if w in tb:
                            vv[key(h0, w)] += q * u
            vals = {v: a for v, a in vv.items() if a}
            if vals:
                out[bb, z] = vals
    return end, out


def check(source, seventh=False):
    endpoint, products = kernel_tables(source)
    kernel = [v for v in endpoint if v[2] == "k" and v[3][1] == 0 and v[4][0] == 0]
    assert len(kernel) == 104
    slots = {k: i for i, k in enumerate(kernel)}
    field = qpa.Field.rational()
    point = qpa.PathAlgebra(field, qpa.Quiver(["v"], []))

    def coefficient(row):
        return [field.element(a.numerator, a.denominator) for a in row]

    def zero():
        return [Fraction(0)] * len(kernel)

    def key(gen, word):
        return (1, 0, "k", (gen, 0), (0, word))

    g0 = ("ee", "ep", 0)
    g1 = ("ee", "ep", 1)
    hh = ("ep", "ep", 0)
    gee = ("ee", "ee", 0)
    ring = ("e", "x", "y", "xy")
    mark = ("m", "xm")

    def slice(g, a, b):
        return [{key(g, (w, v)): Fraction(1) for v in [t]} for w, t in product(a, b)]

    def right_ideal_slice(gen, fs):
        result = []
        for w in fs:
            result.extend(
                (
                    {key(gen, (w, "x")): Fraction(1), key(gen, (w, "y")): Fraction(-1)},
                    {key(gen, (w, "xy")): Fraction(1)},
                )
            )
        return result

    increments = [
        right_ideal_slice(g0, mark),
        slice(g1, mark, ring),
        slice(g1, ring, mark),
        slice(hh, ring, ("p",)),
        right_ideal_slice(g0, ring),
        slice(g1, ring, ring),
    ]
    assert [len(s) for s in increments] == [4, 8, 8, 4, 8, 16]
    if seventh:
        increments.append(slice(gee, ring, mark) + slice(g0, ring, ("m",)))
    bleft = [a for a in endpoint if a[0:4] == (1, 1, "b", 0)]
    bright = [a for a in endpoint if a[0:4] == (0, 0, "b", 0)]
    assert len(bleft) == len(bright) == 49

    def coordinates(vector):
        z = zero()
        for term, m in vector.items():
            z[slots[term]] = m
        return z

    def action(b, v, left):
        out = defaultdict(Fraction)
        for term, x in v.items():
            for t, coeff in products.get((b, term) if left else (term, b), {}).items():
                out[t] += x * coeff
        return {term: x for term, x in out.items() if x}

    def expected_action(b, gen, cases):
        for (word, axis), output in cases:
            inp = {key(gen, word): Fraction(1)}
            bb = (1, 1, "b", 0, axis)
            assert action(bb, inp, True) == {
                key(g, w): Fraction(k) for g, w, k in output
            }

    e = ("e", "e")
    ep = ("e", "p")
    expected_action(
        None,
        g0,
        [
            ((e, ("x", "p")), [(g0, ("x", "e"), 1)]),
            ((e, ("y", "p")), [(g0, ("y", "e"), 1)]),
            ((e, ("e", "m")), [(gee, ("e", "x"), 2), (gee, ("e", "y"), 1)]),
        ],
    )
    expected_action(
        None,
        g1,
        [
            ((e, ("x", "p")), [(g1, ("x", "e"), 2)]),
            (
                (e, ("y", "p")),
                [(g1, ("y", "e"), -1), (g0, ("e", "x"), 1), (g0, ("e", "y"), -1)],
            ),
            ((e, ("e", "m")), []),
        ],
    )
    expected_action(
        None,
        hh,
        [
            ((ep, ("x", "p")), [(hh, ("x", "p"), 4)]),
            ((ep, ("y", "p")), [(hh, ("y", "p"), 1), (g1, ("e", "m"), -1)]),
            ((ep, ("e", "m")), []),
        ],
    )
    if seventh:
        expected_action(
            None,
            gee,
            [
                ((e, ("e", "x")), [(gee, ("e", "x"), 4)]),
                ((e, ("e", "y")), [(gee, ("e", "y"), 1)]),
            ],
        )
        expected_action(None, g0, [((("e", "m"), ("e", "m")), [(gee, ("e", "xm"), 3)])])
    ambient = point.module_from_matrices([len(kernel)], [])
    rows = []
    out = []
    for j, inc in enumerate(increments):
        rows += inc
        basis = point.module_from_matrices([len(rows)], [])
        inclusion = basis.homomorphism_to(
            ambient, [[coefficient(coordinates(v)) for v in rows]]
        )
        assert inclusion.is_injective
        projection = inclusion.cokernel_projection()
        pmatrix = [[number(z) for z in r] for r in projection.vertex_matrices[0]]
        # Images of previous generators are known to lie in the previous member.
        checks = 0
        for left, actions in ((False, bright), (True, bleft)):
            for b, v in product(actions, inc):
                r = action(b, v, left)
                if r:
                    assert all(term in slots for term in r)
                    z = [
                        sum(x * pmatrix[slots[term]][k] for term, x in r.items())
                        for k in range(projection.range.dimension)
                    ]
                    assert not any(z), (j, b, v, r)
                checks += 1
        out.append(
            {
                "increment": len(inc),
                "submodule_dimension": len(rows),
                "quotient_dimension": projection.range.dimension,
                "products_checked": checks,
                "basis_vectors_in_104_kernel": [
                    [[slots[t], str(v)] for t, v in vec.items()] for vec in inc
                ],
            }
        )
    assert len(rows) == (60 if seventh else 48)
    record = {
        "source": source.name,
        "sha256": sha256(source.read_bytes()).hexdigest(),
        "kernel_basis": [repr(v) for v in kernel],
        "scalar_field": "Q",
        "checked_left_action_identities": 12 if seventh else 9,
        "filtration": out,
        "deleted_kernel_dimension": len(rows),
        "coefficient_dimension": 104 - len(rows),
        "arc_algebra_dimension": 808 - 4 * len(rows),
    }
    return record


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        default=Path("data/auslander-reiten-counterexample/arc-1128.json"),
    )
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--first-six", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    record = check(args.input, not args.first_six)
    if args.check:
        if json.loads(args.output.read_text()) != json.loads(json.dumps(record)):
            raise ValueError("coefficient certificate mismatch")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(record, indent=2) + "\n")
    print(
        "Checked coefficient dimension",
        record["coefficient_dimension"],
        "and algebra dimension",
        record["arc_algebra_dimension"],
    )
