"""Finite rational relative resolution for the seven-dimensional one-point extension."""

import argparse
from collections import defaultdict
from itertools import product
from importlib.metadata import version
import json
from pathlib import Path
import platform

import qpa
from sympy import Rational, SparseMatrix


def encode(m):
    return {
        "shape": list(m.shape),
        "entries": [
            [int(i), int(j), str(v)] for (i, j), v in sorted(m.todok().items())
        ],
    }


def build():
    k = qpa.Field.rational()
    path = qpa.PathAlgebra(
        k, qpa.Quiver(["e", "p"], [("e", "e", "x"), ("e", "e", "y"), ("e", "p", "m")])
    )
    x, y, m = [path.generator(a) for a in ("x", "y", "m")]
    A = path.quotient(
        [x * x, y * y, y * x - (x * y).scale_left(k.element(2)), y * m - x * m]
    )
    ab = list(A.canonical_basis())

    def word(path_value):
        return "".join(step.name for step in path_value.walk_or_vertex())

    aw = [word(v.representative.terms[0][0]) for v in ab]
    el = dict(zip(aw, ab))
    assert set(aw) == {"e", "p", "x", "y", "m", "xm", "xy"}
    left = {a: v.representative.terms[0][0].source for a, v in el.items()}
    right = {a: v.representative.terms[0][0].target for a, v in el.items()}
    old = [a for a in aw if left[a] == "e"]
    ae = [a for a in aw if right[a] == "e"]
    ap = [a for a in aw if right[a] == "p"]

    def terms(value):
        return {
            word(p): Rational(int(c.numerator), int(c.denominator))
            for p, c in value.representative.terms
        }

    def columns(basis, target, action):
        slots = {b: i for i, b in enumerate(target)}
        entries = {}
        for j, b in enumerate(basis):
            for a, c in action(b).items():
                if c:
                    entries[slots[a], j] = c
        return SparseMatrix(len(target), len(basis), entries)

    def U():
        return [("u", a, b) for a in ("e", "y") for b in old]

    def W(n):
        return [("w", a) for a in (ap if n == 0 else ae)]

    def one(n):
        return U() + W(n)

    def image(n, entry):
        kind, a, *tail = entry
        ans = defaultdict(int)
        if n == 0:
            return terms(el[a] * el[tail[0]]) if kind == "u" else {a: 1}
        if kind == "u":
            b = tail[0]
            if a == "e":
                ans["u", "y", b] += 1
            for v, c in terms(el["y"] * el[b]).items():
                ans["u", a, v] += (-1) ** n * c
        else:
            b = (
                el["m"]
                if n == 1
                else el["y"] - el["x"].scale_left(k.element((-2) ** (n - 2)))
            )
            for v, c in terms(el[a] * b).items():
                ans["w", v] += c
            # xy=(1/2)yx and x v_i = 2^(-i) v_i x.
            gen, power, scalar = {
                "e": ("e", 0, 1),
                "y": ("y", 0, 1),
                "x": ("e", 1, 1),
                "xy": ("y", 1, Rational(1, 2)),
            }[a]
            b = "xm" if power else "m"
            ans["u", gen, b] += (-1) ** n * scalar * Rational(1, 2) ** ((n - 1) * power)
        return ans

    def b_value(c):
        return terms(el[c[1]] * el["y"] * el[c[2]]) if c[0] == "u" else {}

    def t_value(c):
        return terms(el[c[1]] * el["xm"]) if c[0] == "w" else {}

    B = list(product(aw, repeat=2))
    removed = ("p", "p")

    def ends(c):
        return (left[c[0]], left[c[1]]), (right[c[0]], right[c[1]])

    quotient = [c for c in B if ends(c)[1] != removed]

    def basis(n):
        collapsed = [(-1, n, a, v) for a in aw for v in U()]
        mixed = [
            (i, n - i, c, d) for i in range(n + 1) for c in one(i) for d in W(n - i)
        ]
        return collapsed + mixed

    def reduced(n, entry):
        i, j, c, d = entry
        out = defaultdict(int)
        if n == 0:
            aa = {c: 1} if i < 0 else image(0, c)
            return {
                (a, b): u * v for a, u in aa.items() for b, v in image(0, d).items()
            }
        if i < 0:
            return {(-1, j - 1, c, v): a for v, a in image(j, d).items()}
        if i > 0:
            for v, a in image(i, c).items():
                out[i - 1, j, v, d] += a
        if j > 0:
            for v, a in image(j, d).items():
                if v[0] == "w":
                    out[i, j - 1, c, v] += (-1) ** i * a
                elif i == 0:
                    for b, h in image(0, c).items():
                        out[-1, j - 1, b, v] += a * h
        return out

    def lift3(entry):
        i, j, c, d = entry
        if (i, j) != (1, 2):
            return {}
        return {
            (a, b): v * w for a, v in b_value(c).items() for b, w in t_value(d).items()
        }

    def top4(entry):
        i, j, c, d = entry
        if (i, j) != (2, 2):
            return {}
        return {
            (a, b): v * w for a, v in t_value(c).items() for b, w in t_value(d).items()
        }

    def simple_end(n, entry):
        t, a, *b = entry
        if t == "u":
            return "e", right[b[0]]
        return left[a], "p"

    def endpoints(entry):
        i, j, c, d = entry
        a, b = (left[c], right[c]) if i < 0 else simple_end(i, c)
        f, g = simple_end(j, d)
        return (a, f), (b, g)

    one_d = [
        columns(one(i), aw if i == 0 else one(i - 1), lambda c, i=i: image(i, c))
        for i in range(5)
    ]
    assert all(
        one_d[i - 1] * one_d[i] == SparseMatrix.zeros(one_d[i - 1].rows, one_d[i].cols)
        for i in range(1, 5)
    )
    d = [
        columns(basis(i), B if i == 0 else basis(i - 1), lambda c, i=i: reduced(i, c))
        for i in range(5)
    ]
    assert all(
        d[i - 1] * d[i] == SparseMatrix.zeros(d[i - 1].rows, d[i].cols)
        for i in range(1, 5)
    )
    lift = columns(basis(3), B, lift3)
    top = columns(basis(4), B, top4)
    assert lift * d[4] == top and any(top.todok().values())
    qrows = [B.index(b) for b in quotient]
    cocycle = lift[qrows, :]
    assert cocycle * d[4] == SparseMatrix.zeros(len(quotient), len(basis(4)))

    # Each column has definite left/right endpoint. The QPA vector-space
    # images of those independent blocks give the exact rank.
    line = qpa.PathAlgebra(k, qpa.Quiver(["v"], []))

    def block_ranks(m, src, tgt):
        ans = {}
        for v in set(src):
            rows = [i for i, a in enumerate(tgt) if a == v]
            cols = [j for j, a in enumerate(src) if a == v]
            if not rows:
                assert not m[:, cols].todok()
                ans[v] = 0
                continue
            assert not m[[i for i in range(m.rows) if i not in rows], cols].todok()
            block = m.extract(rows, cols)
            so = line.module_from_matrices([len(cols)], [])
            ta = line.module_from_matrices([len(rows)], [])
            mat = [
                [
                    k.element(int(block[i, j].p), int(block[i, j].q))
                    for i in range(len(rows))
                ]
                for j in range(len(cols))
            ]
            ans[v] = so.homomorphism_to(ta, [mat]).image_module().dimension
        return ans

    dims = [len(basis(i)) for i in range(5)]
    ranks = []
    prev = [ends(b) for b in B]
    for n in range(5):
        source = [endpoints(c) for c in basis(n)]
        ranks.append(block_ranks(d[n], source, prev))
        prev = source
    sums = [sum(row.values()) for row in ranks]
    assert sums[0] == 49 and all(sums[i] + sums[i + 1] == dims[i] for i in range(4))
    g_dim = sums[2]
    g_left = sum(v for (left_end, _), v in ranks[2].items() if left_end != removed)
    g_corner = sum(
        v
        for (left_end, right_end), v in ranks[2].items()
        if left_end != removed and right_end != removed
    )
    assert (g_dim, g_left, g_corner) == (112, 112, 72)
    q_dim = len(quotient)
    q_corner = sum(ends(c)[0] != removed for c in quotient)
    j_dim = g_dim + q_dim
    r12 = 2 * sum(ends(c)[0] != removed for c in B)
    diag = [98, q_corner, 98, q_corner]
    off = [r12, 196, 2 * g_left, g_corner + q_corner, 2 * g_left]
    assert sum(diag) + sum(off) == 1128
    return {
        "field": "Q",
        "qpa_rust": version("qpa-rust"),
        "sympy": version("sympy"),
        "python": platform.python_version(),
        "A_basis": aw,
        "old": old,
        "Ae": ae,
        "Ap": ap,
        "convention": "left modules; paths in traversal order; matrices act on columns",
        "B_basis": B,
        "quotient_basis": quotient,
        "resolution_basis": [basis(i) for i in range(5)],
        "differentials": [encode(m) for m in d],
        "lift": encode(lift),
        "top_class": encode(top),
        "three_cocycle": encode(cocycle),
        "relative_dimensions": dims,
        "ranks": sums,
        "G": g_dim,
        "J": j_dim,
        "G_left": g_left,
        "G_corner": g_corner,
        "parent": 294 + 98 + 196 + 4 * g_dim + j_dim,
        "corner_diagonal": diag,
        "corner_off_diagonal": off,
        "corner_dimension": sum(diag) + sum(off),
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    record = build()
    if args.check:
        old = json.loads(args.output.read_text())
        for key in ("qpa_rust", "sympy", "python"):
            old.pop(key)
            record.pop(key)
        if old != json.loads(json.dumps(record)):
            raise ValueError("finite certificate mismatch")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(record, indent=2) + "\n")
    print(
        "Verified relative ranks",
        record["ranks"],
        "and corner dimension",
        record["corner_dimension"],
    )
