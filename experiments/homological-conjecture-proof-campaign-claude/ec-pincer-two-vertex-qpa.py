"""EC pincer test (round-37 spec): two-vertex loop algebras over GF(2).

Variant 1: I = (x^2 - ab, ba, xa, bx)   -- corner fAf = k        (expect stratifying)
Variant 2: I = (x^2 - ab, xa, bx)       -- corner fAf = k[t]/t^2 (expect NOT stratifying)

For each: dims Ext^i(S_1, S_1) and Ext^i(S_1, S_2) for i <= 12 via tops of
minimal syzygies (dim Ext^i(S,T) = [top Omega^i S : T]); syzygy periodicity
check via isomorphic_to.
"""
import qpa


def as_int(v):
    v = v() if callable(v) else v
    return int(str(v))


def dim_vec(m):
    dv = m.dimension_vector
    dv = dv() if callable(dv) else dv
    return [int(str(t)) for t in dv]


def build(with_ba_zero):
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver.indexed(2, [(1, 1, "x"), (1, 2, "a"), (2, 1, "b")])
    parent = qpa.PathAlgebra(field, quiver)
    x = parent.generator("x")
    a = parent.generator("a")
    b = parent.generator("b")
    rels = [x * x - a * b, x * a, b * x]
    if with_ba_zero:
        rels.append(b * a)
    return parent.quotient(rels)


for name, ba_zero in [("variant-1 (ba=0)", True), ("variant-2 (ba free)", False)]:
    A = build(ba_zero)
    print(f"== {name}: dim A = {as_int(A.dimension)}")
    simples = A.simple_modules()
    simples = simples() if callable(simples) else simples
    simples = list(simples)
    print("   simple dim vectors:", [dim_vec(s) for s in simples])
    S1 = simples[0]
    M = S1
    syz = [S1]
    print("   i : dimvec(Omega^i S1) : top -> (Ext^i(S1,S1), Ext^i(S1,S2))")
    for i in range(13):
        t = M.top()
        t = t() if callable(t) else t
        tv = dim_vec(t)
        print(f"   {i:2d} : {dim_vec(M)} : top {tv}")
        M = M.first_syzygy()
        syz.append(M)
    # periodicity scan: Omega^p S1 ~ Omega^q S1 ?
    hits = []
    for p in range(len(syz)):
        for q in range(p + 1, len(syz)):
            try:
                iso = syz[p].isomorphic_to(syz[q])
                iso = iso() if callable(iso) else iso
                if bool(iso):
                    hits.append((p, q))
            except Exception:
                pass
    print("   syzygy isomorphisms (p,q):", hits[:8])
