"""Test of the PowerRel criterion: loop x at vertex 1 with x^n a MINIMAL
relation should give Ext^i(S_1,S_1) != 0 for every i.

Examples over GF(2) (quiver: loop x at 1, a: 1->2, b: 2->1):
  E1: (x^3, x^2 - a b)         x^3 minimal (non-monomial algebra)
  E2: (x^2 - a b, x a, b x)    round-40 variant 2: x^3 in IJ+JI, EC by periodicity
  E3: (x^2 - a b, x a)         x^3 = (xa) b in IJ: not minimal
  E4: (x^3, x^2 - a b, b a)    x^3 minimal, corner fAf = k
"""
import sys
import qpa


def as_int(v):
    v = v() if callable(v) else v
    return int(str(v))


def dim_vec(m):
    dv = m.dimension_vector
    dv = dv() if callable(dv) else dv
    return [int(str(t)) for t in dv]


def build(rel_fn, p=2):
    field = qpa.Field.prime(p)
    quiver = qpa.Quiver.indexed(2, [(1, 1, "x"), (1, 2, "a"), (2, 1, "b")])
    parent = qpa.PathAlgebra(field, quiver)
    x, a, b = (parent.generator(s) for s in "xab")
    return parent.quotient(rel_fn(x, a, b))


EXAMPLES = {
    "E1 (x^3, x^2-ab)": lambda x, a, b: [x * x * x, x * x - a * b],
    "E2 (x^2-ab, xa, bx)": lambda x, a, b: [x * x - a * b, x * a, b * x],
    "E3 (x^2-ab, xa)": lambda x, a, b: [x * x - a * b, x * a],
    "E4 (x^3, x^2-ab, ba)": lambda x, a, b: [x * x * x, x * x - a * b, b * a],
}

N = int(sys.argv[1]) if len(sys.argv) > 1 else 14

for name, rel in EXAMPLES.items():
    try:
        A = build(rel)
        d = as_int(A.dimension)
    except Exception as exc:  # infinite-dimensional or construction failure
        print(f"== {name}: construction failed: {exc}")
        continue
    print(f"== {name}: dim A = {d}")
    simples = A.simple_modules()
    simples = list(simples() if callable(simples) else simples)
    S1 = simples[0]
    M = S1
    ext11, ext12, syz = [], [], [S1]
    for i in range(N + 1):
        t = M.top()
        t = t() if callable(t) else t
        tv = dim_vec(t)
        ext11.append(tv[0])
        ext12.append(tv[1])
        M = M.first_syzygy()
        syz.append(M)
    print("   dim Ext^i(S1,S1), i=0..N:", ext11)
    print("   dim Ext^i(S1,S2), i=0..N:", ext12)
    hits = []
    for p_ in range(len(syz)):
        for q in range(p_ + 1, len(syz)):
            try:
                iso = syz[p_].isomorphic_to(syz[q])
                iso = iso() if callable(iso) else iso
                if bool(iso):
                    hits.append((p_, q))
            except Exception:
                pass
    print("   syzygy isomorphisms (p,q):", hits[:6])
