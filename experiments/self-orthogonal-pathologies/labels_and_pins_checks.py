"""Three exact checks for the label-and-pin reading of the trace gluing, with QPA over the rationals.

One-off research program for the note
threads/self-orthogonal-pathologies/notes/2026-12-05-215314-the-trace-gluing-as-two-layers-of-a-pencil-of-deformed-preprojective-algebras.md

Conventions.  QPA right modules, row vectors; a product a*b of paths means a first, then b.
An operator identity AB on a vector space becomes the path "B then A".  Operators are written
below as column matrices and transposed when they are passed to QPA.

1. Twisted labels.  The algebra k[x]/(x^2) on two vertices 0,1 with arrows al, be: 0 -> 1 and
   relations  al x = x al,  be x = q x be.  The module W(kappa) has one-dimensional spaces,
   x = 0, al = 1, be = kappa.
2. Two layers of the pencil of deformed preprojective algebras of the Kronecker quiver.
   Vertices (v,l) for v = 0,1 and l = 0,1.  Arrows x1,x2: (0,l) -> (1,l), reverse arrows
   t1,t2: (1,0) -> (0,1), and label arrows a_v, b_v: (v,0) -> (v,1) which commute with x1,x2,
   subject to
        t1 x1 + t2 x2 = -a_0   at vertex 0,        x1 t1 + x2 t2 = -b_1   at vertex 1.
   The arrows a_0 and b_1 are eliminated.  For the preprojective module P_n of dimension vector
   (n,n+1) and the preinjective module I_n of dimension vector (n+1,n) the lifted module has the
   same Kronecker module on both layers, scalar label arrows (a,b) proportional to
   (dim at 1, dim at 0), and explicit reverse arrows.
3. On the source space of the lifted P_n the operators e = t1 x2, f = t2 x1, h = t1 x1 - t2 x2
   are tested against the relations of sl_2.

Each Ext table lists (dim Hom, dim Ext^1, ..., dim Ext^d) for every ordered pair.
"""
import argparse
import json
from fractions import Fraction
from importlib.metadata import version

import qpa

F = qpa.Field.rational()


def ext_row(x, y, maxdeg):
    row = [int(x.hom_dimension_to(y))]
    syz = x
    for _ in range(maxdeg):
        if syz.is_zero:
            row.append(0)
            continue
        row.append(int(syz.ext1(y).dimension))
        syz = syz.first_syzygy()
    return row


def ext_table(mods, maxdeg):
    return [[ext_row(x, y, maxdeg) for y in mods] for x in mods]


def show(names, table):
    for name, row in zip(names, table):
        print("   ", name.ljust(7), "  ".join("".join(map(str, e)) if max(e) < 10 else str(e) for e in row))


def transpose(m):
    return [list(r) for r in zip(*m)]


# ---------------------------------------------------------------- 1. twisted labels

def twisted_label_algebra(q):
    P = qpa.PathAlgebra(F, qpa.Quiver(["0", "1"], [("0", "0", "x0"), ("1", "1", "x1"), ("0", "1", "al"), ("0", "1", "be")]))
    g = P.generator
    rels = [g("x0") * g("x0"), g("x1") * g("x1"),
            g("x0") * g("al") + (g("al") * g("x1")).scale_left(F.element(-1)),
            g("x0") * g("be") + (g("be") * g("x1")).scale_left(F.element(-q))]
    return P.quotient(rels)


def twisted_label_prediction(q, kappas, maxdeg):
    """Kernel and cokernel of kappa - kappa' sigma on Ext^i(k,k) = k, where sigma acts by q^i.

    The test in degree i is kappa' = kappa q^i for the ordered pair (W(kappa), W(kappa')).
    """
    table = []
    for k in kappas:
        row = []
        for kp in kappas:
            hit = [Fraction(kp) == Fraction(k) * Fraction(q) ** i for i in range(maxdeg + 1)]
            row.append([int(hit[n]) + (int(hit[n - 1]) if n else 0) for n in range(maxdeg + 1)])
        table.append(row)
    return table


def twisted_labels(q, kappas, maxdeg, record):
    A = twisted_label_algebra(q)
    mods = [A.module_from_integer_matrices([1, 1], [("x0", [[0]]), ("x1", [[0]]), ("al", [[1]]), ("be", [[k]])])
            for k in kappas]
    table = ext_table(mods, maxdeg)
    expected = twisted_label_prediction(q, kappas, maxdeg)
    names = [f"k={k}" for k in kappas]
    print(f"twisted labels on k[x]/(x^2), q={q}: algebra dimension {int(A.dimension())}, "
          f"agrees with the eigenvalue rule: {table == expected}")
    show(names, table)
    assert table == expected
    record.append({"q": q, "kappas": kappas, "algebra_dimension": int(A.dimension()), "max_degree": maxdeg,
                   "table": table, "agrees_with_eigenvalue_rule": True})


# ---------------------------------------------------------------- 2. two layers of the Kronecker pencil

def kronecker_two_layers():
    verts = ["p0", "p1", "q0", "q1"]
    arrows = [("p0", "p1", "x1"), ("p0", "p1", "x2"), ("q0", "q1", "y1"), ("q0", "q1", "y2"),
              ("p1", "q0", "t1"), ("p1", "q0", "t2"), ("p1", "q1", "a1"), ("p0", "q0", "b0")]
    P = qpa.PathAlgebra(F, qpa.Quiver(verts, arrows))
    g = P.generator
    minus = F.element(-1)
    a0 = (g("x1") * g("t1") + g("x2") * g("t2")).scale_left(minus)
    b1 = (g("t1") * g("y1") + g("t2") * g("y2")).scale_left(minus)
    rels = []
    for i in "12":
        rels.append(a0 * g("y" + i) + (g("x" + i) * g("a1")).scale_left(minus))      # y_i a_0 = a_1 x_i
        rels.append(g("b0") * g("y" + i) + (g("x" + i) * b1).scale_left(minus))      # y_i b_0 = b_1 x_i
    return P.quotient(rels)


def lifted_data(kind, n):
    """Column matrices x1, x2, t1, t2 and the label scalars (a, b) of the lifted P_n or I_n."""
    if kind == "P":        # spaces k^n -> k^(n+1); e_i -> f_(i-1) and e_i -> f_i for i = 1..n
        d0, d1, a, b = n, n + 1, n + 1, n
        x1 = [[int(r == c) for c in range(d0)] for r in range(d1)]
        x2 = [[int(r == c + 1) for c in range(d0)] for r in range(d1)]
        t1 = [[(c - n) if r == c else 0 for c in range(d1)] for r in range(d0)]       # f_j -> (j-n) e_(j+1)
        t2 = [[(-c) if c == r + 1 else 0 for c in range(d1)] for r in range(d0)]      # f_j -> -j e_j
    else:                  # spaces k^(n+1) -> k^n; e_i -> f_i and e_i -> f_(i+1) for i = 0..n
        d0, d1, a, b = n + 1, n, n, n + 1
        x1 = [[int(c == r + 1) for c in range(d0)] for r in range(d1)]
        x2 = [[int(c == r) for c in range(d0)] for r in range(d1)]
        t1 = [[(-(c + 1)) if r == c + 1 else 0 for c in range(d1)] for r in range(d0)]    # f_j -> -j e_j
        t2 = [[(c - n) if r == c else 0 for c in range(d1)] for r in range(d0)]           # f_j -> (j-1-n) e_(j-1)
    return d0, d1, x1, x2, t1, t2, a, b


def mmul(a, b, rows, mid, cols):
    """Product of a (rows x mid) and b (mid x cols); the sizes are explicit because some are zero."""
    return [[sum(Fraction(a[i][k]) * b[k][j] for k in range(mid)) for j in range(cols)] for i in range(rows)]


def madd(a, b, s=1):
    return [[a[i][j] + s * b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def scalar(d, s):
    return [[s * int(r == c) for c in range(d)] for r in range(d)]


def lifted_module(A, kind, n):
    d0, d1, x1, x2, t1, t2, a, b = lifted_data(kind, n)
    # the deformed preprojective relations, exactly
    assert madd(mmul(t1, x1, d0, d1, d0), mmul(t2, x2, d0, d1, d0)) == scalar(d0, -a)
    assert madd(mmul(x1, t1, d1, d0, d1), mmul(x2, t2, d1, d0, d1)) == scalar(d1, -b)
    data = [("x1", x1), ("x2", x2), ("y1", x1), ("y2", x2), ("t1", t1), ("t2", t2), ("a1", scalar(d1, a)), ("b0", scalar(d0, b))]
    data = [(name, transpose(m)) for name, m in data if m and m[0]]
    return A.module_from_integer_matrices([d0, d1, d0, d1], data)


def kronecker_hom_ext(x, y):
    """(dim Hom, dim Ext^1) between preprojective and preinjective Kronecker modules."""
    (kx, m), (ky, n) = x, y
    if kx == "P" and ky == "P":
        return max(n - m + 1, 0), max(m - n - 1, 0)
    if kx == "I" and ky == "I":
        return max(m - n + 1, 0), max(n - m - 1, 0)
    if kx == "P" and ky == "I":
        return m + n, 0
    return 0, m + n + 2


def reflection_prediction(labels, maxdeg):
    table = []
    for x in labels:
        row = []
        for y in labels:
            entry = [0] * (maxdeg + 1)
            if x == y:
                entry[0] = 1
            else:
                hom, ext = kronecker_hom_ext(y, x)       # reversed pair
                entry[2], entry[1] = hom, ext
            row.append(entry)
        table.append(row)
    return table


def two_layers(nmax, maxdeg, record):
    A = kronecker_two_layers()
    labels = [("P", n) for n in range(nmax + 1)] + [("I", n) for n in range(nmax + 1)]
    mods = [lifted_module(A, kind, n) for kind, n in labels]
    table = ext_table(mods, maxdeg)
    expected = reflection_prediction(labels, maxdeg)
    gldim = A.global_dimension_bounded(10)
    print(f"two layers of the Kronecker pencil: algebra dimension {int(A.dimension())}, global dimension {gldim}, "
          f"agrees with the reflection formula: {table == expected}")
    show([f"{k}{n}" for k, n in labels], table)
    assert table == expected
    record.update({"algebra_dimension": int(A.dimension()), "global_dimension": int(gldim), "max_degree": maxdeg,
                   "modules": [f"{k}{n}" for k, n in labels], "table": table, "agrees_with_reflection_formula": True})


# ---------------------------------------------------------------- 3. sl_2 on the source space

def sl2_check(nmax, record):
    for n in range(1, nmax + 1):
        d0, d1, x1, x2, t1, t2, a, b = lifted_data("P", n)
        e, f = mmul(t1, x2, d0, d1, d0), mmul(t2, x1, d0, d1, d0)
        h = madd(mmul(t1, x1, d0, d1, d0), mmul(t2, x2, d0, d1, d0), -1)
        hbar = a - b
        sq = lambda u, v: mmul(u, v, n, n, n)
        relations = (madd(sq(e, f), sq(f, e), -1) == [[hbar * v for v in r] for r in h]
                     and madd(sq(h, e), sq(e, h), -1) == [[2 * hbar * v for v in r] for r in e]
                     and madd(sq(h, f), sq(f, h), -1) == [[-2 * hbar * v for v in r] for r in f])
        casimir = madd(madd(sq(e, f), sq(f, e)), [[v / 2 for v in r] for r in sq(h, h)])
        weights = [h[i][i] for i in range(n)]
        diagonal = all(h[i][j] == 0 for i in range(n) for j in range(n) if i != j)
        is_scalar = casimir == scalar(n, Fraction(n * n - 1, 2))
        # the weights are distinct, e raises each weight vector to a nonzero multiple of the next one
        # and f lowers it back, so the n-dimensional module is simple
        chain = all(e[i + 1][i] != 0 for i in range(n - 1)) and all(f[i][i + 1] != 0 for i in range(n - 1))
        print(f"    sl_2 on the source space of P{n}: relations {relations}, weights {[str(w) for w in weights]}, "
              f"Casimir (n^2-1)/2: {is_scalar}, single chain: {chain}")
        assert relations and diagonal and is_scalar and chain and weights == [2 * i - (n - 1) for i in range(n)]
        record.append({"n": n, "relations": True, "weights": [int(w) for w in weights],
                       "casimir": str(Fraction(n * n - 1, 2)), "single_chain": True})


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--nmax", type=int, default=4, help="largest index of the Kronecker modules")
    ap.add_argument("--output")
    args = ap.parse_args()
    record = {"engine": "qpa-rust " + version("qpa-rust"), "field": "QQ", "twisted_labels": [], "two_layers": {}, "sl2": []}
    print(record["engine"], "over QQ; entries are dim Hom, Ext^1, Ext^2, ...")
    twisted_labels(2, [1, 2, 4, 3, 5, 7], 6, record["twisted_labels"])
    twisted_labels(1, [1, 2, 3], 6, record["twisted_labels"])
    twisted_labels(-1, [1, 2, 3], 6, record["twisted_labels"])
    two_layers(args.nmax, 4, record["two_layers"])
    sl2_check(args.nmax, record["sl2"])
    if args.output:
        with open(args.output, "w") as fh:
            json.dump(record, fh, indent=1, sort_keys=True)
        print("wrote", args.output)


if __name__ == "__main__":
    main()
