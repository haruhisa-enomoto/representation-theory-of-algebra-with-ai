"""Ext tables of three seed families over the rationals, computed with QPA.

One-off research program for the note
threads/self-orthogonal-pathologies/notes/2026-12-05-210102-a-common-top-kronecker-slopes-and-an-exact-check-of-the-trace-gluing.md

Conventions.  QPA right modules, row vectors; a product a*b of paths means a first, then b.
An operator identity AB on a vector space becomes the path "B then A".

1. Pencil seed: vertices s,u,v, arrows a_l: s->u (1<=l<=r), b,c: u->v, relations a_l(c - l b) = 0.
   Member i has one-dimensional spaces, a_i = b = 1, c = i, other a_l = 0.
2. Borel layers: three levels 0,1,2 with arrows z,h,x between consecutive levels and the
   homogenised relations of [h,x] = x.  Member n is the interval [-n,n]: h = diag(-n..n), x the shift,
   z the identity.  The framed version adds a vertex s, an arrow m: s->0 with m h = 0, and sends m
   to the middle basis vector.
3. Four levels of the homogenised enveloping algebra of sl_2, with the simple modules of
   dimensions 1..amax placed on all levels.

Each table lists (dim Hom, dim Ext^1, ..., dim Ext^d) for every ordered pair.
"""
import argparse
import itertools
import json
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


def pencil(r):
    arrows = [("s", "u", f"a{l}") for l in range(1, r + 1)] + [("u", "v", "b"), ("u", "v", "c")]
    P = qpa.PathAlgebra(F, qpa.Quiver(["s", "u", "v"], arrows))
    g = P.generator
    rels = [g(f"a{l}") * g("c") + (g(f"a{l}") * g("b")).scale_left(F.element(-l)) for l in range(1, r + 1)]
    A = P.quotient(rels)
    mods = []
    for i in range(1, r + 1):
        data = [(f"a{l}", [[int(l == i)]]) for l in range(1, r + 1)] + [("b", [[1]]), ("c", [[i]])]
        mods.append(A.module_from_integer_matrices([1, 1, 1], data))
    return A, mods


def borel_layers(nmax, framed):
    verts = (["s"] if framed else []) + ["0", "1", "2"]
    arrows = [(str(i), str(i + 1), f"{n}{i}") for i in (0, 1) for n in "zhx"]
    if framed:
        arrows.append(("s", "0", "m"))
    P = qpa.PathAlgebra(F, qpa.Quiver(verts, arrows))
    g = P.generator

    def pr(a, b, c=1):
        return (g(a + "0") * g(b + "1")).scale_left(F.element(c))

    rels = [pr("z", "h") + pr("h", "z", -1),
            pr("z", "x") + pr("x", "z", -1),
            pr("x", "h") + pr("h", "x", -1) + pr("x", "z", -1)]      # h x - x h = x z as operators
    if framed:
        rels.append(g("m") * g("h0"))
    A = P.quotient(rels)
    mods = []
    for n in range(nmax + 1):
        d = 2 * n + 1
        I = [[int(a == b) for b in range(d)] for a in range(d)]
        H = [[(a - n) if a == b else 0 for b in range(d)] for a in range(d)]
        X = [[int(b == a + 1) for b in range(d)] for a in range(d)]
        data = [(f"{name}{i}", m) for i in (0, 1) for name, m in (("z", I), ("h", H), ("x", X))]
        dims = [d, d, d]
        if framed:
            data.append(("m", [[int(b == n) for b in range(d)]]))
            dims = [1] + dims
        mods.append(A.module_from_integer_matrices(dims, data))
    return A, mods


def sl2_layers(amax):
    arrows = [(str(i), str(i + 1), f"{n}{i}") for i in range(3) for n in "zefh"]
    P = qpa.PathAlgebra(F, qpa.Quiver([str(i) for i in range(4)], arrows))
    g = P.generator
    rels = []
    for i in (0, 1):
        def pr(a, b, c=1):
            return (g(f"{a}{i}") * g(f"{b}{i + 1}")).scale_left(F.element(c))
        rels += [pr("e", "h") + pr("h", "e", -1) + pr("z", "e", -2),      # he - eh = 2ez
                 pr("f", "h") + pr("h", "f", -1) + pr("z", "f", 2),       # hf - fh = -2fz
                 pr("f", "e") + pr("e", "f", -1) + pr("z", "h", -1),      # ef - fe = hz
                 pr("e", "z") + pr("z", "e", -1),
                 pr("f", "z") + pr("z", "f", -1),
                 pr("h", "z") + pr("z", "h", -1)]
    A = P.quotient(rels)
    mods = []
    for a in range(1, amax + 1):
        # column matrices: H v_j = (a-1-2j) v_j, F v_j = v_{j+1}, E v_j = j(a-j) v_{j-1}; rows = transposes
        H = [[(a - 1 - 2 * r) if r == c else 0 for c in range(a)] for r in range(a)]
        Fm = [[int(c == r + 1) for c in range(a)] for r in range(a)]
        Em = [[r * (a - r) if c == r - 1 else 0 for c in range(a)] for r in range(a)]
        I = [[int(r == c) for c in range(a)] for r in range(a)]
        data = [(f"{name}{i}", m) for i in range(3) for name, m in (("z", I), ("e", Em), ("f", Fm), ("h", H))]
        mods.append(A.module_from_integer_matrices([a] * 4, data))
    return A, mods


def show(title, A, mods, maxdeg, record):
    t = ext_table(mods, maxdeg)
    print(f"{title}: algebra dimension {int(A.dimension())}")
    for row in t:
        print("   ", "  ".join("".join(map(str, e)) for e in row))
    record.append({"title": title, "algebra_dimension": int(A.dimension()), "max_degree": maxdeg, "table": t})


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--marks", type=int, default=7)
    ap.add_argument("--intervals", type=int, default=5)
    ap.add_argument("--sl2", type=int, default=5)
    ap.add_argument("--output")
    args = ap.parse_args()
    record = {"engine": "qpa-rust " + version("qpa-rust"), "field": "QQ", "tables": []}
    print(record["engine"], "over QQ; entries are dim Hom, Ext^1, Ext^2, ...")
    show(f"pencil seed, {args.marks} marks", *pencil(args.marks), 3, record["tables"])
    show(f"Borel layers, intervals n=0..{args.intervals}, unframed", *borel_layers(args.intervals, False), 3, record["tables"])
    show(f"Borel layers, intervals n=0..{args.intervals}, framed", *borel_layers(args.intervals, True), 3, record["tables"])
    show(f"sl_2 on four levels, dimensions 1..{args.sl2}", *sl2_layers(args.sl2), 4, record["tables"])
    if args.output:
        with open(args.output, "w") as fh:
            json.dump(record, fh, indent=1, sort_keys=True)
        print("wrote", args.output)


if __name__ == "__main__":
    main()
