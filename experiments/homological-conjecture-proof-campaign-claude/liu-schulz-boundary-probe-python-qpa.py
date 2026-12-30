"""Liu-Schulz probe: the ed=1 boundary family over the 8-dim symmetric algebra.

R = Q<x,y,z>/(x^2, y^2, z^2, yx-q.xy, zy-q.yz, xz-q.zx), q = 2.
Scan cyclic right modules M_u = R/uR for u = x + a.y + b.z:
  - syzygy orbit dimensions (bounded aperiodic family expected)
  - Ext^i(M_u, M_u) for i = 1..6  (Liu-Schulz: ed = 1)
  - stable vs projective-factoring Hom dims (the Ext^1 mechanism)
"""
from fractions import Fraction

import qpa


def dim_of(m):
    d = m.dimension
    d = d() if callable(d) else d
    return int(str(d))


def ext_dim(X, Y):
    e = X.ext1(Y)
    ed = e.dimension() if callable(e.dimension) else e.dimension
    return int(str(ed))


def build_R(q):
    field = qpa.Field.rational()
    quiver = qpa.Quiver.indexed(1, [(1, 1, "x"), (1, 1, "y"), (1, 1, "z")])
    parent = qpa.PathAlgebra(field, quiver)
    x, y, z = (parent.generator(n) for n in "xyz")
    qs = field.element(q.numerator, q.denominator)
    def qmul(p):
        return p.scale_left(qs)
    R = parent.quotient([
        x * x, y * y, z * z,
        y * x - qmul(x * y),
        z * y - qmul(y * z),
        x * z - qmul(z * x),
    ])
    return R, field, [R.element(x), R.element(y), R.element(z)]


def unit_element(P, xs):
    cands = []
    for b in P.basis_elements():
        try:
            acts = [b.act_by_quotient_element(t) for t in xs]
            if all(not a.is_zero for a in acts):
                cands.append(b)
        except Exception:
            continue
    return cands


def probe(a, b, P, R, unit, xs):
    x_el = unit.act_by_quotient_element(xs[0])
    y_el = unit.act_by_quotient_element(xs[1])
    z_el = unit.act_by_quotient_element(xs[2])
    u = x_el
    for coef, el in ((a, y_el), (b, z_el)):
        if coef:
            s = el
            for _ in range(coef - 1):
                s = s.add(el)
            u = u.add(s)
    phi = u.hom_from_projective()
    M = phi.cokernel()
    dims = [dim_of(M)]
    S = M
    for _ in range(6):
        S = S.first_syzygy()
        dims.append(dim_of(S))
    exts = []
    X = M
    for i in range(1, 7):
        exts.append(ext_dim(X, M))
        X = X.first_syzygy()
    hom_all = len(M.first_syzygy().hom_basis_to(M))
    hom_proj = len(M.first_syzygy().hom_factoring_through_projectives_to(M))
    return dims, exts, hom_all, hom_proj


if __name__ == "__main__":
    q = Fraction(2)
    R, field, xs = build_R(q)
    print("dim R =", R.dimension())
    QA = qpa.QuiverAlgebra.from_quotient_algebra(R)
    sym = QA.is_symmetric_algebra
    print("symmetric:", sym() if callable(sym) else sym)
    P = R.indecomposable_projectives()[0]
    print("dim P =", dim_of(P))
    cands = unit_element(P, xs)
    print("unit candidates:", len(cands))
    unit = cands[0]
    for (a, b) in [(1, 0), (2, 0), (1, 1), (2, 1), (3, 2)]:
        dims, exts, h, hp = probe(a, b, P, R, unit, xs)
        print(f"u=x+{a}y+{b}z: syzdims={dims} ext1..6={exts} "
              f"hom(OM,M)={h} projfact={hp} stable={h-hp}")
